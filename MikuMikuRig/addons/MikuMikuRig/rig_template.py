from pathlib import Path

import addon_utils
import bpy


TEMPLATE_PATH = Path(__file__).with_name('operators') / 'MMR_Rig.blend'
TEMPLATE_NAME = 'MMR_Rig_relative'


def ensure_rigify():
    if 'rigify_generate' in dir(bpy.ops.pose):
        return
    for module in addon_utils.modules():
        if module.__name__.rsplit('.', 1)[-1].lower() == 'rigify':
            addon_utils.enable(module.__name__, default_set=True)
            if 'rigify_generate' in dir(bpy.ops.pose):
                return
    raise RuntimeError('Enable Rigify in Blender Preferences to generate this controller.')


def append_mmr_metarig(context):
    if not TEMPLATE_PATH.is_file():
        raise RuntimeError(f'MikuMikuRig template is missing: {TEMPLATE_PATH}')
    with bpy.data.libraries.load(str(TEMPLATE_PATH), link=False) as (source, target):
        if TEMPLATE_NAME not in source.objects:
            raise RuntimeError(f'{TEMPLATE_NAME} is missing from {TEMPLATE_PATH.name}.')
        target.objects = [TEMPLATE_NAME]
    metarig = target.objects[0]
    if metarig is None:
        raise RuntimeError(f'Blender could not append {TEMPLATE_NAME}.')
    context.collection.objects.link(metarig)
    return metarig


def append_metarig(context):
    '''Preserve the controller layout expected by UMA 2.8.2.'''
    metarig = append_mmr_metarig(context)
    # The 5.2.6 template enables ten additional Rigify bones for native MMR rigs.
    for side in ('L', 'R'):
        arm = metarig.pose.bones[f'upper_arm.{side}'].rigify_parameters
        leg = metarig.pose.bones[f'thigh.{side}'].rigify_parameters
        arm.make_ik_wrist_pivot = False
        leg.extra_toe_roll = False
        arm.limb_uniform_scale = leg.limb_uniform_scale = False
    return metarig
