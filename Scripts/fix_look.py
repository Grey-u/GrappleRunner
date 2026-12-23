# =====================================================================================
#  fix_look.py  -  makes corrected copies of three broken materials
#  Run in the editor's Python box (full path + Enter), or let run_all.py do it.
# =====================================================================================
#  WHAT IT FIXES (found in the logs on 23 Dec 2026)
#   1. The ODM gear on your hips was plain placeholder grey. Its material (M_ODMGear_PBR) has
#      three texture boxes set to the wrong kind ("Grayscale" for pictures that hold plain
#      numbers), so Unreal refused to compile it. This builds a correct one: M_GR_ODMGear.
#   2. The vine materials (stem and leaf) are missing the "Used with Spline Meshes" switch. In
#      the editor Unreal flips it by itself; in a finished game the vines would be grey. This
#      makes copies with the switch on: M_GR_VineStem and M_GR_VineLeaf.
#  IT ONLY ADDS. Your originals are not touched. The copies go in /Game/GrappleRunner/Look,
#  and the game uses them by itself if they're there. Running it twice is safe.
# =====================================================================================
import unreal

eal = unreal.EditorAssetLibrary
mel = unreal.MaterialEditingLibrary
tools = unreal.AssetToolsHelpers.get_asset_tools()
LOOK = "/Game/GrappleRunner/Look"
HARNESS = "/Game/GrappleRunner/Harness"
VINES = "/Game/GrappleRunner/Vines"


def log(m):
    unreal.log("FIXLOOK: " + m)


# ---------------------------------------------------------------- 1. the ODM gear
def make_gear():
    path = LOOK + "/M_GR_ODMGear"
    if eal.does_asset_exist(path):
        log("M_GR_ODMGear is already there")
        return
    mat = tools.create_asset("M_GR_ODMGear", LOOK, unreal.Material, unreal.MaterialFactoryNew())
    S, P = unreal.MaterialSamplerType, unreal.MaterialProperty
    parts = [
        ("BaseColor", S.SAMPLERTYPE_COLOR, "RGB", P.MP_BASE_COLOR),
        ("Normal", S.SAMPLERTYPE_NORMAL, "RGB", P.MP_NORMAL),
        ("Metallic", S.SAMPLERTYPE_LINEAR_GRAYSCALE, "R", P.MP_METALLIC),
        ("Roughness", S.SAMPLERTYPE_LINEAR_GRAYSCALE, "R", P.MP_ROUGHNESS),
        ("AO", S.SAMPLERTYPE_LINEAR_GRAYSCALE, "R", P.MP_AMBIENT_OCCLUSION),
    ]
    for i, (name, kind, out, slot) in enumerate(parts):
        tex = unreal.load_asset("%s/snk_texture_%s" % (HARNESS, name))
        if not tex:
            log("missing texture " + name)
            continue
        node = mel.create_material_expression(mat, unreal.MaterialExpressionTextureSample, -400, i * 260)
        node.set_editor_property("texture", tex)
        node.set_editor_property("sampler_type", kind)     # must match how the picture is stored
        mel.connect_material_property(node, out, slot)
    mel.recompile_material(mat)
    eal.save_asset(path)
    log("made M_GR_ODMGear")


# ---------------------------------------------------------------- 2. the vines
def make_vines():
    for old, new in (("M_VineStem", "M_GR_VineStem"), ("M_VineLeaf", "M_GR_VineLeaf")):
        path = LOOK + "/" + new
        if not eal.does_asset_exist(path):
            if not eal.does_asset_exist(VINES + "/" + old):
                log("missing " + old)
                continue
            eal.duplicate_asset(VINES + "/" + old, path)
        mat = unreal.load_asset(path)
        for flag in ("used_with_spline_meshes", "used_with_nanite"):
            try:
                mat.set_editor_property(flag, True)
            except Exception as e:
                log("%s: could not set %s (%s)" % (new, flag, e))
        mel.recompile_material(mat)
        eal.save_asset(path)
        log("made " + new)


make_gear()
make_vines()
log("DONE")
