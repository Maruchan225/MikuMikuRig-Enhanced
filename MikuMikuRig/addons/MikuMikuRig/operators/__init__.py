from bpy_extras.anim_utils import animdata_get_channelbag_for_assigned_slot


def has_keyframes_for_property(obj, data_path):
    if not obj.animation_data:
        return False
    channelbag = animdata_get_channelbag_for_assigned_slot(obj.animation_data)
    if channelbag is None:
        return False
    paths = {data_path, data_path.replace("'", '"')}
    return any(curve.data_path in paths and curve.keyframe_points for curve in channelbag.fcurves)
