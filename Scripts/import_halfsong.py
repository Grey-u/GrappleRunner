# =====================================================================================
#  import_halfsong.py  -  brings Halfsong, the floor 10 dragon, into Unreal
#  Run in the editor's Python box:
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/import_halfsong.py").read())
# =====================================================================================
#  WHAT IT DOES
#   1. brings in the dragon (about 96,000 triangles, 255 joints, 4 materials)
#   2. brings in his nine animations
#   3. builds his four materials: Hide, Hard (scales, bone, horn, bell), Wings, Hair
#   4. makes three lighter copies (LODs) that Unreal swaps in when he is further away
#  IT ONLY ADDS. Everything lands in /Game/GrappleRunner/Halfsong. To undo it, delete that folder.
#  STATUS: written on 27 Dec 2026, NOT yet run in Unreal.
# =====================================================================================
import unreal

PROJ = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
SRC, D = PROJ + "Art/Models/Dragons/Halfsong_Unreal/", "/Game/GrappleRunner/Halfsong"
eal, mel = unreal.EditorAssetLibrary, unreal.MaterialEditingLibrary
tools = unreal.AssetToolsHelpers.get_asset_tools()
S, P = unreal.MaterialSamplerType, unreal.MaterialProperty

def log(m): unreal.log("HALFSONG: " + m)

def bring(file, folder, name, options=None):
    """Import one file. If the file is missing it says so and carries on."""
    if not unreal.Paths.file_exists(SRC + file):
        unreal.log_warning("HALFSONG: missing " + SRC + file); return None
    t = unreal.AssetImportTask()
    t.filename, t.destination_path, t.destination_name = SRC + file, folder, name
    t.automated, t.replace_existing, t.save = True, True, True
    if options: t.options = options
    tools.import_asset_tasks([t])
    return unreal.load_asset(folder + "/" + name)

def picture(name):
    """BC = colour, N = bumps, R = roughness."""
    tex = bring("Textures/%s.png" % name, D + "/Textures", name)
    if tex:
        tex.set_editor_property("srgb", name.endswith("_BC"))
        if name.endswith("_N"):
            tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_NORMALMAP)
            tex.set_editor_property("flip_green_channel", True)     # Blender and Unreal disagree about which way is up in a bump picture
        if name.endswith("_R"): tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_MASKS)
        eal.save_loaded_asset(tex)
    return tex

def material(name, bc, nr, rough, rmap=None, hair=False):
    path = D + "/" + name
    m = unreal.load_asset(path) if eal.does_asset_exist(path) else tools.create_asset(name, D, unreal.Material, unreal.MaterialFactoryNew())
    mel.delete_all_material_expressions(m)
    m.set_editor_property("used_with_skeletal_mesh", True)
    def sample(tex, y, kind):
        n = mel.create_material_expression(m, unreal.MaterialExpressionTextureSample, -600, y)
        n.set_editor_property("texture", tex); n.set_editor_property("sampler_type", kind); return n
    b, c = picture(bc), picture(nr)
    if hair:                                                        # hair is cut out of the ribbon by the picture, seen from both sides, and lets light through
        m.set_editor_property("blend_mode", unreal.BlendMode.BLEND_MASKED); m.set_editor_property("two_sided", True)
        m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE); m.set_editor_property("dithered_lod_transition", True)
    if b:
        s = sample(b, 0, S.SAMPLERTYPE_COLOR); mel.connect_material_property(s, "RGB", P.MP_BASE_COLOR)
        if hair: mel.connect_material_property(s, "A", P.MP_OPACITY_MASK); mel.connect_material_property(s, "RGB", P.MP_SUBSURFACE_COLOR)
    if c: mel.connect_material_property(sample(c, 300, S.SAMPLERTYPE_NORMAL), "RGB", P.MP_NORMAL)
    r = picture(rmap) if rmap else None
    if r: mel.connect_material_property(sample(r, 600, S.SAMPLERTYPE_MASKS), "R", P.MP_ROUGHNESS)
    else:
        k = mel.create_material_expression(m, unreal.MaterialExpressionConstant, -400, 600); k.set_editor_property("r", rough); mel.connect_material_property(k, "", P.MP_ROUGHNESS)
    mel.recompile_material(m); eal.save_loaded_asset(m); return m

def run():
    ui = unreal.FbxImportUI()
    ui.import_mesh, ui.import_as_skeletal, ui.import_animations, ui.import_materials, ui.import_textures = True, True, False, False, False
    ui.create_physics_asset = True                                  # needed later so hooks and blades can hit him
    ui.skeletal_mesh_import_data.set_editor_property("normal_import_method", unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS)
    mesh = bring("SK_Halfsong.fbx", D, "SK_Halfsong", ui)
    if not mesh or not isinstance(mesh, unreal.SkeletalMesh): log("the dragon did not come in; stopping"); return
    M = {"Hide": material("M_Halfsong_Hide", "T_Halfsong_Hide_BC", "T_Halfsong_Hide_N", .62), "Hard": material("M_Halfsong_Hard", "T_Halfsong_Hard_BC", "T_Halfsong_Hard_N", .30, "T_Halfsong_Hard_R"),
         "Wings": material("M_Halfsong_Wings", "T_Halfsong_Wings_BC", "T_Halfsong_Wings_N", .48), "Hair": material("M_Halfsong_Hair", "T_Halfsong_Hair_BC", "T_Halfsong_Hair_N", .45, hair=True)}
    slots = mesh.get_editor_property("materials")
    for s in slots:
        n = str(s.get_editor_property("material_slot_name"))
        for k, m in M.items():
            if k in n: s.set_editor_property("material_interface", m)
    mesh.set_editor_property("materials", slots)
    try:                                                            # lighter copies for when he is far away
        unreal.get_editor_subsystem(unreal.SkeletalMeshEditorSubsystem).regenerate_lod(mesh, 4, True, False)
    except Exception as e: unreal.log_warning("HALFSONG: could not make the lighter copies: %s" % e)
    eal.save_loaded_asset(mesh)
    for a in ("Idle_Coil", "Roar", "Strike", "Gallop", "Swim", "Loop", "Corkscrew", "CoilDown", "Showreel"):
        ui = unreal.FbxImportUI()
        ui.import_mesh, ui.import_animations, ui.import_materials, ui.import_textures = False, True, False, False
        ui.mesh_type_to_import = unreal.FBXImportType.FBXIT_ANIMATION
        ui.skeleton = mesh.get_editor_property("skeleton")
        q = bring("A_Halfsong_%s.fbx" % a, D + "/Animations", "A_Halfsong_" + a, ui)
        if q and a in ("Strike", "Loop", "Corkscrew", "CoilDown"):  # in these he really travels, and Unreal should move him with the animation
            q.set_editor_property("enable_root_motion", True); eal.save_loaded_asset(q)
        log("%s %s" % (a, "in" if q else "MISSING"))
    # his sounds, played at the right moment of the right animation
    for snd, anim, at in (("Roar", "Roar", .1), ("Strike", "Strike", .1), ("HalfSong", None, 0)):
        w = bring("Sounds/S_Halfsong_%s.wav" % snd, D + "/Sounds", "S_Halfsong_" + snd)
        seq = unreal.load_asset(D + "/Animations/A_Halfsong_%s" % anim) if anim else None
        if w and seq:
            try:
                lib = unreal.AnimationLibrary
                if "Sound" not in [str(t) for t in lib.get_animation_notify_track_names(seq)]: lib.add_animation_notify_track(seq, "Sound")
                n = lib.add_animation_notify_event(seq, "Sound", at, unreal.AnimNotify_PlaySound); n.set_editor_property("sound", w); eal.save_loaded_asset(seq)
            except Exception as e: unreal.log_warning("HALFSONG: could not tie the %s sound to its animation: %s" % (snd, e))
    log("DONE - everything is in " + D)

run()
