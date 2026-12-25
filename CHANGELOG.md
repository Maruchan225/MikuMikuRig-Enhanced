# Changelog

## 5.3.0 · 2026-12-24

Maruchan225 adapted the local 5.1.1 port to [XiaoFFGel's 5.2.6 package](https://github.com/XiaoFFGel/MikuMikuRig/tree/0958aa1987a29b709a12e2c0e20a22490f231b46). The Blender 5.3 addon lives in `MikuMikuRig/`. Earlier versions are available in the [repository history](https://github.com/Maruchan225/MikuMikuRig-Enhanced/tree/c9584cbda2e3042c36d4013e8c596483733d980a).

- Load the bundled metarig relative to the installed addon and validate bone mappings before generation.
- Preserve the UMA 2.8.2 control layout while keeping the new Rigify limb options for standalone rigs.
- Keep the assigned action slot when moving baked VMD animation to NLA.

Tested on Blender 5.3.0 with Rigify, UMA 2.8.2 and [MMD Tools Enhanced 4.5.15](https://github.com/Maruchan225/Blender-MMD-Tools-Enhanced#installation).

## Attribution

- [MikuMikuRig](https://github.com/XiaoFFGel/MikuMikuRig) by XiaoFFGel, including the legacy tools derived from the original MMR by Xiao Weilian Bojue.
- [BoneAnimCopy](https://github.com/kumopult/blender_BoneAnimCopy) by kumopult.
- [MMD Tools](https://github.com/MMD-Blender/blender_mmd_tools) by MMD-Blender contributors.
- [Addon framework](MikuMikuRig/LICENSE-framework.txt) by ZHU Xinyu, under the MIT License.
