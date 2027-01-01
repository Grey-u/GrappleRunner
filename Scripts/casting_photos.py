# =====================================================================================
#  casting_photos.py  -  photographs Epic's ready-made people, so Grey can pick the base avatar
# =====================================================================================
#  No Epic sign-in needed. It uses the preview skin, so the final avatar will have finer skin.
#  It works in a blank level and saves NOTHING into Content.
#  Photos go to Saved/avatar/casting. Run it again and it carries on where it stopped.
#  Lines starting with # are notes.
# =====================================================================================
import os, time, traceback
import unreal

ONLY = []            # names to photograph, for example ["Cameron", "Zuri"]. Empty = everybody
BATCH = 4            # people per start of Unreal. 2a_Casting_Photos.bat starts it again until everybody is done, so memory never fills up
SETTLE = 25          # seconds to let skin and hair finish preparing, per person (the first gets longer)

OUT = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir()) + "avatar/casting/"
os.makedirs(OUT, exist_ok=True)
LOG = open(OUT + "log.txt", "a", encoding="utf-8")
def say(t):
    unreal.log("CASTING: " + str(t)); LOG.write(time.strftime("%H:%M:%S ") + str(t) + "\n"); LOG.flush()
def wait(s):
    end = time.time() + s
    while time.time() < end: yield

def job():
    reg = unreal.AssetRegistryHelpers.get_asset_registry()
    while reg.is_loading_assets(): yield
    yield from wait(5)
    eal = unreal.EditorAssetLibrary; V, R = unreal.Vector, unreal.Rotator; M = unreal.MathLibrary
    mh = unreal.get_editor_subsystem(unreal.MetaHumanCharacterEditorSubsystem)
    act = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    people = []
    for p in eal.list_assets("/MetaHumanCharacter/Optional/Presets", recursive=True, include_folder=False):
        n = p.split("/")[-1].split(".")[0]
        if ONLY and n not in ONLY: continue
        if os.path.exists(OUT + n + "_face.png"): continue
        a = eal.load_asset(p)
        if isinstance(a, unreal.MetaHumanCharacter): people.append((n, a))
    say("to photograph: %d" % len(people))
    if not people:
        say("ALL DONE"); return
    for c in ("Editor.AsyncAssetCompilationMaxConcurrency 2", "Editor.AsyncTextureCompilationMaxConcurrency 2", "Editor.AsyncSkinnedAssetCompilationMaxConcurrency 1"):
        unreal.SystemLibrary.execute_console_command(None, c)             # prepare fewer pictures at once: slower, much less memory
    people = people[:BATCH]
    unreal.EditorLoadingAndSavingUtils.new_blank_map(False); yield
    # three soft lamps: warm main light, weak cool fill, bright rim behind the head
    for where, power, size, colour in (((-140, 230, 260), 34, 90, (1, .93, .84)), ((220, 190, 150), 9, 160, (.8, .9, 1)), ((90, -210, 240), 36, 60, (.85, .93, 1))):
        l = act.spawn_actor_from_class(unreal.RectLight, V(*where), M.find_look_at_rotation(V(*where), V(0, 0, 140))); c = l.get_component_by_class(unreal.RectLightComponent)
        c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_editor_property("intensity_units", unreal.LightUnits.CANDELAS); c.set_intensity(power); c.set_source_width(size); c.set_source_height(size); c.set_light_color(unreal.LinearColor(*colour, 1))
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    cam = act.spawn_actor_from_class(unreal.SceneCapture2D, V(0, 200, 150)); k = cam.get_component_by_class(unreal.SceneCaptureComponent2D)
    k.set_editor_property("capture_source", unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR); k.set_editor_property("always_persist_rendering_state", True)
    first = True
    for n, who in people:
        actor = None
        try:
            if not mh.try_add_object_to_edit(who): raise RuntimeError("could not open")
            yield
            mh.assemble_for_preview(who); yield
            actor = mh.spawn_meta_human_actor(who, True); yield
            if not actor: raise RuntimeError("no actor came back")
            actor.set_actor_location(V(0, 0, 0), False, False)
            yield from wait(90 if first else SETTLE); first = False
            # the top of the bare head, from the meshes only (hair would push it up)
            top = 0
            for m in actor.get_components_by_class(unreal.SkeletalMeshComponent):
                if m.does_socket_exist("head"): top = max(top, m.get_socket_location("head").z)
            eye = top + 8 if top > 100 else 162
            say("%s: head bone at %.0f cm" % (n, top))
            for tag, where, look, fov, w, h in (("face", (28, 92, eye), (0, 4, eye - 1), 27, 1000, 1200), ("body", (90, 430, 110), (0, 0, 92), 28, 800, 1300)):
                cam.set_actor_location_and_rotation(V(*where), M.find_look_at_rotation(V(*where), V(*look)), False, False)
                rt = unreal.RenderingLibrary.create_render_target2d(world, w, h, unreal.TextureRenderTargetFormat.RTF_RGBA8_SRGB)
                k.set_editor_property("texture_target", rt); k.set_editor_property("fov_angle", fov)
                for _ in range(14): k.capture_scene(); yield
                unreal.RenderingLibrary.export_render_target(world, rt, OUT, "%s_%s.png" % (n, tag)); yield
            say("photographed " + n)
        except Exception as e: say("SKIPPED %s: %s" % (n, e))
        finally:
            if actor: act.destroy_actor(actor)
            if mh.is_object_added_for_editing(who): mh.remove_object_to_edit(who)
        unreal.SystemLibrary.collect_garbage(); yield from wait(1)
    say("batch finished")

_cwork = job(); _chandle = None; _cbusy = False
def _ctick(_dt):
    global _cbusy                       # Unreal can call us again while it is busy. If so, ignore that call
    if _cbusy: return
    _cbusy = True
    try: next(_cwork)
    except StopIteration: unreal.unregister_slate_post_tick_callback(_chandle); LOG.close(); unreal.SystemLibrary.quit_editor()      # finished: close Unreal
    except Exception:
        say("FAILED\n" + traceback.format_exc()); unreal.unregister_slate_post_tick_callback(_chandle); unreal.SystemLibrary.quit_editor()
    finally: _cbusy = False
_chandle = unreal.register_slate_post_tick_callback(_ctick)
