# =====================================================================================
#  cheek_photos.py  -  photographs faces with their shape, so cheek designs can be laid on them
# =====================================================================================
#  For each face: the photo, the plain skin colour, the surface direction and the distance of every point.
#  Scripts/cheek_marks.py draws the designs. Epic's skin ignores decals, so the final marks get painted into the skin picture itself.
#  No Epic sign-in needed (preview skin). It works in a blank level and saves NOTHING into Content.
#  Settings come from Saved/avatar/marks/settings.json, photos go to Saved/avatar/cheeks. Run it again and it carries on.
#  Lines starting with # are notes.
# =====================================================================================
import os, time, json, traceback
import unreal
ROOT = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir()) + "avatar/"
OUT, MARKS = ROOT + "cheeks/", ROOT + "marks/"
os.makedirs(OUT, exist_ok=True)
SET = json.load(open(MARKS + "settings.json"))      # who wears what, which way up, how big, how bright
LOG = open(OUT + "log.txt", "a", encoding="utf-8")
def say(t):
    unreal.log("CHEEK: " + str(t)); LOG.write(time.strftime("%H:%M:%S ") + str(t) + "\n"); LOG.flush()
def wait(s):
    end = time.time() + s
    while time.time() < end: yield

def job():
    reg = unreal.AssetRegistryHelpers.get_asset_registry()
    while reg.is_loading_assets(): yield
    yield from wait(5)
    eal = unreal.EditorAssetLibrary; V, R = unreal.Vector, unreal.Rotator; M = unreal.MathLibrary
    mh = unreal.get_editor_subsystem(unreal.MetaHumanCharacterEditorSubsystem); act = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    todo = [w for w in SET["who"] if not os.path.exists(OUT + w["tag"] + ".json")][:SET.get("batch", 4)]
    say("to photograph: %d" % len(todo))
    if not todo: say("CHEEKS ALL DONE"); return
    for c in ("Editor.AsyncAssetCompilationMaxConcurrency 2", "Editor.AsyncTextureCompilationMaxConcurrency 2", "Editor.AsyncSkinnedAssetCompilationMaxConcurrency 1"):
        unreal.SystemLibrary.execute_console_command(None, c)
    unreal.EditorLoadingAndSavingUtils.new_blank_map(False); yield
    # three lamps: warm main light raking across the cheek, weak cool fill, bright rim behind the head
    for where, power, size, colour in SET["lamps"]:
        l = act.spawn_actor_from_class(unreal.RectLight, V(*where), M.find_look_at_rotation(V(*where), V(0, 0, 145))); c = l.get_component_by_class(unreal.RectLightComponent)
        c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_editor_property("intensity_units", unreal.LightUnits.CANDELAS); c.set_intensity(power); c.set_source_width(size); c.set_source_height(size); c.set_light_color(unreal.LinearColor(*colour, 1))
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    cam = act.spawn_actor_from_class(unreal.SceneCapture2D, V(0, 200, 150)); k = cam.get_component_by_class(unreal.SceneCaptureComponent2D)
    k.set_editor_property("capture_source", unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR); k.set_editor_property("always_persist_rendering_state", True)
    first = True
    for w in todo:
        actor = None; who = eal.load_asset(next(p for p in eal.list_assets("/MetaHumanCharacter/Optional/Presets", recursive=True, include_folder=False) if p.split("/")[-1].split(".")[0] == w["face"]))
        try:
            if not mh.try_add_object_to_edit(who): raise RuntimeError("could not open")
            yield
            mh.assemble_for_preview(who); yield
            actor = mh.spawn_meta_human_actor(who, True); yield
            actor.set_actor_location(V(0, 0, 0), False, False)
            yield from wait(75 if first else 25); first = False
            top, spots = 0, {}
            for m in actor.get_components_by_class(unreal.SkeletalMeshComponent):
                if m.does_socket_exist("head"): top = max(top, m.get_socket_location("head").z)
                for b in ("FACIAL_L_Eye", "FACIAL_R_Eye", "FACIAL_L_Ear1", "FACIAL_R_Ear1", "FACIAL_R_CheekOuter1", "FACIAL_L_CheekOuter1", "FACIAL_R_Jawline1", "FACIAL_L_Jawline1", "FACIAL_C_NoseTip"):
                    if b not in spots and m.does_socket_exist(b): p = m.get_socket_location(b); spots[b] = (round(p.x, 1), round(p.y, 1), round(p.z, 1))
            eye = spots.get("FACIAL_R_Eye", (0, 0, top + 8))[2]; say("%s as %s: eye height %.1f, %s" % (w["face"], w["tag"], eye, spots))
            cx, cy, cz = SET["cam"]; look = SET["look"]; where = V(cx, cy, eye + cz)
            cam.set_actor_location_and_rotation(where, M.find_look_at_rotation(where, V(look[0], look[1], eye + look[2])), False, False); k.set_editor_property("fov_angle", SET["fov"])
            C, F = unreal.SceneCaptureSource, unreal.TextureRenderTargetFormat
            # the photo, then the same picture as plain skin colour, as surface direction, and as distance
            for tag, src, fmt, W, H, n in (("photo", C.SCS_FINAL_COLOR_LDR, F.RTF_RGBA8_SRGB, 1600, 2000, 40), ("skin", C.SCS_BASE_COLOR, F.RTF_RGBA8, 1600, 2000, 4), ("normal", C.SCS_NORMAL, F.RTF_RGBA16F, 400, 500, 4), ("depth", C.SCS_SCENE_DEPTH, F.RTF_RGBA16F, 800, 1000, 4)):
                rt = unreal.RenderingLibrary.create_render_target2d(world, W, H, fmt); k.set_editor_property("capture_source", src); k.set_editor_property("texture_target", rt)
                for _ in range(n): k.capture_scene(); yield
                if fmt == F.RTF_RGBA16F:
                    px = unreal.RenderingLibrary.read_render_target_raw(world, rt, False)
                    import array
                    if px is None: say("no numbers for " + tag); continue
                    array.array("f", [v for p in px for v in ((p.r,) if tag == "depth" else (p.r, p.g, p.b))]).tofile(open(OUT + w["tag"] + "_" + tag + ".raw", "wb")); del px
                else: unreal.RenderingLibrary.export_render_target(world, rt, OUT, w["tag"] + "_" + tag + ".png")
                yield
            r = cam.get_actor_rotation(); json.dump(dict(spots=spots, cam=(where.x, where.y, where.z), rot=(r.roll, r.pitch, r.yaw), fov=SET["fov"]), open(OUT + w["tag"] + ".json", "w"))
            say("photographed " + w["tag"])
        except Exception as e: say("SKIPPED %s: %s" % (w["tag"], traceback.format_exc()))
        finally:
            if actor: act.destroy_actor(actor)
            if mh.is_object_added_for_editing(who): mh.remove_object_to_edit(who)
        unreal.SystemLibrary.collect_garbage(); yield from wait(1)
    say("batch finished")

_w = job(); _h = None; _b = False
def _t(_dt):
    global _b
    if _b: return
    _b = True
    try: next(_w)
    except StopIteration: unreal.unregister_slate_post_tick_callback(_h); LOG.close(); unreal.SystemLibrary.quit_editor()
    except Exception: say("FAILED\n" + traceback.format_exc()); unreal.unregister_slate_post_tick_callback(_h); unreal.SystemLibrary.quit_editor()
    finally: _b = False
_h = unreal.register_slate_post_tick_callback(_t)
