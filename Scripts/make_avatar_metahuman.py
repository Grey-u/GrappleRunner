# =====================================================================================
#  make_avatar_metahuman.py  -  builds the player avatar as a MetaHuman, by script
# =====================================================================================
#  Start it with Tools/2_Make_Avatar.bat.
#
#  WHAT A METAHUMAN IS: Epic's realistic human. Scanned skin, real strands of hair, a full
#  skeleton with fingers and a face that can act. Free, and made for Unreal.
#
#  WHAT THIS DOES, in order
#    1. copies one of Epic's ready-made faces to start from
#    2. sets the body, skin and eyes from the numbers in HERO below
#    3. puts on hair
#    4. asks Epic's servers for the face bones and the detailed skin (needs your Epic sign-in)
#    5. builds the finished character
#    6. photographs it in an empty, unsaved level, so we can judge it before it goes in the game
#
#  WHAT IT DOESN'T DO: it doesn't change your levels or swap the player's body.
#  Everything lands in Content/GrappleRunner/Avatar. To undo it all, delete that folder.
#  STATUS: first run in Unreal 31 Dec 2026.
#  Lines starting with # are notes.
# =====================================================================================
import json, os, time, traceback
import unreal

# ---------------------------------------------------------------- change the hero here
# 31 Dec 2026: Grey scrapped the character design dossier. This is ONE plain base avatar, used for everybody for now.
# Named characters (Nova first) come later, each made from a copy of this one.
HERO = {
    "name": "MH_BaseAvatar",
    "faces": ["Cameron", "Mateo", "Bo", "Trey"],     # ready-made faces to try, first one found wins
    "height_cm": 175.0,
    # None = leave it as the starting person has it. Or a number from 0 to 1.
    "masculine_feminine": None,     # 0 = masculine, 1 = feminine
    "fat": None,
    "muscularity": 0.50,            # fit enough to swing on ropes all day
    "skin": None,                   # (light 0..1 dark, redness 0..1). None = keep the starting face's own skin
    "eyes": None,                   # (0 warm .. 1 cool-ish hue, 0 dark .. 1 light). None = keep
    # words to look for in the hair names, best first: short and simple, so a harness or helmet fits over it.
    # The full list is written to options.json
    "hair": ["S_Casual", "S_Messy", "S_Clean", "BuzzCut"],
}
FOLDER = "/Game/GrappleRunner/Avatar"
OUT = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir()) + "avatar/"
os.makedirs(OUT, exist_ok=True)
for old in ("DONE.txt", "FAILED.txt"):
    if os.path.exists(OUT + old): os.remove(OUT + old)
LOG = open(OUT + "avatar_log.txt", "w", encoding="utf-8")

def say(text):
    unreal.log("AVATAR: " + str(text)); LOG.write(time.strftime("%H:%M:%S ") + str(text) + "\n"); LOG.flush()

eal = unreal.EditorAssetLibrary

def names_in(folder, word=""):
    try: return [a for a in eal.list_assets(folder, recursive=True, include_folder=False) if word.lower() in a.lower()]
    except Exception: return []

def short(path): return path.split("/")[-1].split(".")[0]

def attempt(label, fn):
    """Try something optional. If it fails, say so and carry on with the rest."""
    try: fn(); say("ok: " + label); return True
    except Exception as e: say("SKIPPED %s: %s" % (label, e)); return False

def wait(seconds):
    end = time.time() + seconds
    while time.time() < end: yield

def job():
    """The whole build. Each 'yield' hands control back to Unreal for a moment so it doesn't freeze."""
    reg = unreal.AssetRegistryHelpers.get_asset_registry()
    while reg.is_loading_assets(): yield
    yield from wait(5)
    mh = unreal.get_editor_subsystem(unreal.MetaHumanCharacterEditorSubsystem)
    if not mh: raise RuntimeError("MetaHuman Creator is not switched on")

    # ---- what Epic's library has, written down so we can choose better next time
    presets = [p for p in names_in("/MetaHumanCharacter/Optional/Presets") if isinstance(eal.load_asset(p), unreal.MetaHumanCharacter)]
    grooms = names_in("/MetaHumanCharacter/Optional/Grooms/Bindings", "WI_"); clothes = names_in("/MetaHumanCharacter/Optional/Clothing", "WI_")
    with open(OUT + "options.json", "w", encoding="utf-8") as f: json.dump({"faces": [short(p) for p in presets], "hair_and_beards": grooms, "clothes": clothes}, f, indent=1)
    say("library: %d faces, %d hair items, %d clothes" % (len(presets), len(grooms), len(clothes)))
    if not presets: raise RuntimeError("No ready-made faces found: is MetaHuman Creator Core Data installed?")

    # ---- 1. the starting face, copied under a new name (never on top of an older avatar)
    name, n = HERO["name"], 1
    while eal.does_asset_exist("%s/%s" % (FOLDER, name)): n += 1; name = "%s_%d" % (HERO["name"], n)
    start = next((p for want in HERO["faces"] for p in presets if short(p).lower() == want.lower()), presets[0])
    hero = eal.duplicate_asset(start, "%s/%s" % (FOLDER, name))
    if not hero: raise RuntimeError("could not copy the starting face " + start)
    say("starting from the face '%s', saved as %s" % (short(start), name)); yield
    if not mh.try_add_object_to_edit(hero): raise RuntimeError("could not open the avatar for editing")
    try:
        # ---- 2. body, skin, eyes
        def body():
            c = {str(k.name): k for k in mh.get_body_constraints(hero)}; say("body sliders: " + ", ".join(sorted(c)))
            def put(key, v, exact=False):
                if v is None: return                                    # None = leave it alone
                if key in c: k = c[key]; k.is_active = True; k.target_measurement = v if exact else k.min_measurement + (k.max_measurement - k.min_measurement) * v
                else: say("no body slider called " + key)
            put("Height", HERO["height_cm"], True); put("Masculine/Feminine", HERO["masculine_feminine"]); put("Fat", HERO["fat"]); put("Muscularity", HERO["muscularity"])
            mh.set_body_constraints(hero, list(c.values())); mh.commit_body_state(hero)
        attempt("body shape", body); yield
        def skin():
            s = hero.skin_settings
            if HERO["skin"]: s.skin.u, s.skin.v = HERO["skin"]
            mh.commit_skin_settings(hero, s)
        if HERO["skin"]: attempt("skin", skin); yield
        def eyes():
            e = hero.eyes_settings
            for side in (e.eye_left, e.eye_right): side.iris.primary_color_u, side.iris.primary_color_v = HERO["eyes"]
            mh.commit_eyes_settings(hero, e)
        if HERO["eyes"]: attempt("eyes", eyes); yield
        def landmarks():                                                  # the face's handles, saved so the next pass can shape it to the character sheet
            with open(OUT + "face_points.json", "w") as f: json.dump([[p.x, p.y, p.z] for p in mh.get_face_landmarks(hero)], f)
        attempt("face points written down", landmarks); yield

        # ---- 3. hair
        hair_items = [g for g in grooms if "/hair/" in g.lower()]
        pick = next((g for w in HERO["hair"] for g in hair_items if w.lower() in short(g).lower()), None)
        def hair():
            col = mh.get_preview_collection(hero); got = col.try_add_item_from_wardrobe_item("Hair", eal.load_asset(pick)); ok, key = got if isinstance(got, tuple) else (got is not None, got)
            if not ok: raise RuntimeError("Unreal refused this hair")
            col.default_instance.set_single_slot_selection("Hair", key); mh.on_edit_preview_collection(hero)
        if pick: attempt("hair: " + short(pick), hair)
        else: say("no hair matched; keeping the starting face's own. See options.json for the names")
        eal.save_loaded_asset(hero); yield

        # ---- 4. Epic's servers: face bones, then detailed skin (2K pictures: right for VR)
        # Epic's sign-in page lasts 10 minutes, so ask up to 6 times (about an hour) before giving up
        rig = unreal.MetaHumanCharacterAutoRiggingRequestParams(); rig.rig_type = unreal.MetaHumanRigType.JOINTS_ONLY; rig.blocking = True; rig.report_progress = False
        tex = unreal.MetaHumanCharacterTextureRequestParams(); tex.blocking = True; tex.report_progress = False
        ready = False
        for go in range(1, 7):
            say("asking Epic for the face skeleton, try %d of 6. If a browser opens, sign in there yourself" % go); yield
            mh.request_auto_rigging(hero, rig); yield
            say("asking Epic for the detailed skin"); yield
            mh.request_texture_sources(hero, tex); yield
            ready = mh.can_build_meta_human(hero, True)
            if ready: break
            say("Epic did not finish: probably not signed in yet"); yield from wait(3)
        eal.save_loaded_asset(hero)
        if not ready: raise RuntimeError("Epic's servers did not finish the face bones or the skin. Usually this means you aren't signed in to Epic. Sign in, then run me again")

        # ---- 5. build the finished character, in the lighter version made for games
        b = unreal.MetaHumanCharacterEditorBuildParameters(); b.pipeline_type = unreal.MetaHumanDefaultPipelineType.OPTIMIZED; b.pipeline_quality = unreal.MetaHumanQualityLevel.HIGH
        b.absolute_build_path = FOLDER + "/Built"; b.common_folder_path = FOLDER + "/Built/Common"
        say("building"); yield
        mh.build_meta_human(hero, b); yield
        eal.save_directory(FOLDER, only_if_is_dirty=True, recursive=True)
    finally:
        if mh.is_object_added_for_editing(hero): mh.remove_object_to_edit(hero)
    bp = next((a for a in names_in(FOLDER + "/Built") if short(a).startswith("BP_" + name)), None)
    if not bp: raise RuntimeError("the build finished but no BP_%s was made" % name)
    say("built " + bp); yield

    # ---- 6. photographs, in a blank level that is never saved
    unreal.EditorLoadingAndSavingUtils.new_blank_map(False); yield
    act = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); V, R = unreal.Vector, unreal.Rotator
    act.spawn_actor_from_class(eal.load_asset(bp).generated_class(), V(0, 0, 0))
    mathlib = unreal.MathLibrary
    for where, power, size, colour in (((-140, 230, 260), 60, 90, (1, .93, .84)), ((220, 190, 150), 14, 160, (.8, .9, 1)), ((90, -210, 240), 70, 60, (.85, .93, 1))):
        l = act.spawn_actor_from_class(unreal.RectLight, V(*where), mathlib.find_look_at_rotation(V(*where), V(0, 0, 140))); c = l.get_component_by_class(unreal.RectLightComponent)
        c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_editor_property("intensity_units", unreal.LightUnits.CANDELAS); c.set_intensity(power); c.set_source_width(size); c.set_source_height(size); c.set_light_color(unreal.LinearColor(*colour, 1))
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(); H = HERO["height_cm"]; shots = []
    for tag, where, look, fov, w, h in (("face", (0, 95, H - 11), (0, 0, H - 13), 28, 1200, 1400), ("face_side", (92, 22, H - 11), (0, 0, H - 13), 28, 1200, 1400), ("body", (70, 420, 110), (0, 0, H / 2), 30, 1100, 1700), ("back", (-60, -420, 120), (0, 0, H / 2), 30, 1100, 1700)):
        cam = act.spawn_actor_from_class(unreal.SceneCapture2D, V(*where), mathlib.find_look_at_rotation(V(*where), V(*look))); k = cam.get_component_by_class(unreal.SceneCaptureComponent2D)
        rt = unreal.RenderingLibrary.create_render_target2d(world, w, h, unreal.TextureRenderTargetFormat.RTF_RGBA8_SRGB)
        k.set_editor_property("texture_target", rt); k.set_editor_property("capture_source", unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR); k.set_editor_property("fov_angle", fov); k.set_editor_property("always_persist_rendering_state", True); shots.append((tag, k, rt))
    say("waiting for Unreal to prepare the skin and hair materials (up to 4 minutes)")
    yield from wait(240)
    for tag, k, rt in shots:
        for _ in range(12): k.capture_scene(); yield                       # several goes, so the lighting settles
        unreal.RenderingLibrary.export_render_target(world, rt, OUT, "avatar_%s.png" % tag); say("photo: " + tag); yield
    with open(OUT + "DONE.txt", "w") as f: f.write("%s\n%s\n" % (time.ctime(), bp))
    say("DONE")

# ---------------------------------------------------------------- run it a slice at a time
_work = job(); _handle = None; _busy = False
def _tick(_dt):
    # While Unreal works on something long it can call us again before we have finished. If so, ignore that call.
    global _busy
    if _busy: return
    _busy = True
    try: next(_work)
    except StopIteration: unreal.unregister_slate_post_tick_callback(_handle); LOG.close()
    except Exception:
        say("FAILED\n" + traceback.format_exc())
        with open(OUT + "FAILED.txt", "w") as f: f.write(traceback.format_exc())
        unreal.unregister_slate_post_tick_callback(_handle); LOG.close()
    finally: _busy = False
_handle = unreal.register_slate_post_tick_callback(_tick)
