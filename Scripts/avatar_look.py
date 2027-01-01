# =====================================================================================
#  avatar_look.py  -  sculpts stylised faces and photographs them, for the digital-skin look
# =====================================================================================
#  Bigger eyes, slim nose, sharp jaw, small chin: by moving Epic's 79 face handles. Smoother skin, new hair.
#  Works on copies in memory. It saves NOTHING into Content. Photos: Saved/avatar/look.
#  Runs inside unreal_helper.py. Lines starting with # are notes.
# =====================================================================================
import os, time, json, array, traceback
import unreal
ROOT = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir()) + "avatar/"; OUT = ROOT + "look/"; os.makedirs(OUT, exist_ok=True)
CAST = json.load(open(ROOT + "marks/cast.json"))
LOG = open(OUT + "log.txt", "a", encoding="utf-8")
def say(t): unreal.log("LOOK: " + str(t)); LOG.write(time.strftime("%H:%M:%S ") + str(t) + "\n"); LOG.flush()
def wait(s):
    end = time.time() + s
    while time.time() < end: yield
TEMPLATE = json.load(open(ROOT + "face_points.json"))
def match(p):                                       # for each handle of the reference face, the number of the same handle on this face
    c = [[v.x, v.y, v.z] for v in p]; A = [list(q) for q in TEMPLATE]; out = {}
    def stat(a): m = [sum(q[i] for q in a) / len(a) for i in range(3)]; return m, [(sum((q[i] - m[i]) ** 2 for q in a) / len(a)) ** .5 for i in range(3)]
    (ma, da), (mc, dc) = stat(A), stat(c); A = [[(q[i] - ma[i]) / da[i] * dc[i] + mc[i] for i in range(3)] for q in A]
    for turn in range(8):                           # pair up the nearest points, slide and stretch the reference on to them, and pair again
        pairs = sorted((sum((x - y) ** 2 for x, y in zip(a, b)), i, j) for i, a in enumerate(A) for j, b in enumerate(c)); ui, uj, out = set(), set(), {}
        for d, i, j in pairs:
            if i not in ui and j not in uj: ui.add(i); uj.add(j); out[i] = j
        X, Y = [A[i] for i in out], [c[out[i]] for i in out]
        for k in range(3):
            mx, my = sum(q[k] for q in X) / len(X), sum(q[k] for q in Y) / len(Y); sc = sum((q[k] - mx) * (t[k] - my) for q, t in zip(X, Y)) / max(sum((q[k] - mx) ** 2 for q in X), 1e-6)
            for q in A: q[k] = (q[k] - mx) * sc + my
    return out
def sculpt(p, k):                                   # p = the face handles. Returns how far each one moves (cm)
    c = [[v.x, v.y, v.z] for v in p]; n = [list(v) for v in c]; top = lambda i: c[i][2]
    for up, lo, out, inn, brow, lids in ((44, 53, 22, 33, (10, 77, 78), (51, 52)), (35, 37, 18, 19, (26, 24, 25), (20, 36))):
        cx, cz = (c[out][0] + c[inn][0]) / 2, (c[out][2] + c[inn][2]) / 2
        for i in (up, lo, out, inn) + lids:
            n[i][0] = cx + (c[i][0] - cx) * (1 + .20 * k); n[i][2] = cz + (c[i][2] - cz) * (1 + (.50 if i != out and i != inn else 0) * k)
        n[out][2] += .18 * k                                                         # outer corner a little higher
        for j, i in enumerate(brow): n[i][2] += (.30, .15, .42)[j] * k
    for i in (67, 45): n[i][0] = c[i][0] * (1 - .26 * k)                             # nostrils
    for i in (70, 74, 57, 40): n[i][0] = c[i][0] * (1 - .16 * k)                     # bridge of the nose
    for i in (64, 65): n[i][2] += .15 * k
    for i in (1, 28, 68, 46): n[i][0] = c[i][0] * (1 - .10 * k); n[i][2] += .35 * k  # jaw corners in and up
    for i in (2, 29): n[i][0] = c[i][0] * (1 - .12 * k); n[i][1] -= .25 * k          # hollow under the cheekbone
    for i in (58, 41, 66, 23): n[i][0] = c[i][0] * (1 + .03 * k); n[i][1] += .12 * k # cheekbones out
    for i in (3, 30, 63, 43): n[i][0] = c[i][0] * (1 - .16 * k)                      # narrow chin
    for i in (11, 17): n[i][0] = c[i][0] * (1 - .05 * k)
    return [unreal.Vector(n[i][0] - c[i][0], n[i][1] - c[i][1], n[i][2] - c[i][2]) for i in range(len(c))]

def job():
    eal = unreal.EditorAssetLibrary; V = unreal.Vector; M = unreal.MathLibrary; RL = unreal.RenderingLibrary
    mh = unreal.get_editor_subsystem(unreal.MetaHumanCharacterEditorSubsystem); act = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    for c in ("Editor.AsyncAssetCompilationMaxConcurrency 2", "Editor.AsyncTextureCompilationMaxConcurrency 2", "Editor.AsyncSkinnedAssetCompilationMaxConcurrency 1"): unreal.SystemLibrary.execute_console_command(None, c)
    unreal.EditorLoadingAndSavingUtils.new_blank_map(False); yield
    lamps = []
    for where, power, size, colour in CAST["lamps"]:
        l = act.spawn_actor_from_class(unreal.RectLight, V(*where), M.find_look_at_rotation(V(*where), V(0, 0, 145))); c = l.get_component_by_class(unreal.RectLightComponent); lamps.append(c)
        c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_editor_property("intensity_units", unreal.LightUnits.CANDELAS); c.set_intensity(power); c.set_source_width(size); c.set_source_height(size); c.set_light_color(unreal.LinearColor(*colour, 1))
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    cam = act.spawn_actor_from_class(unreal.SceneCapture2D, V(0, 200, 150)); k = cam.get_component_by_class(unreal.SceneCaptureComponent2D); k.set_editor_property("always_persist_rendering_state", True)
    presets = {p.split("/")[-1].split(".")[0]: p for p in eal.list_assets("/MetaHumanCharacter/Optional/Presets", recursive=True, include_folder=False)}; first = True
    for w in CAST["who"]:
        if os.path.exists(OUT + w["tag"] + ".json"): continue
        actor = hero = None
        def attempt(what, f):
            try: f(); say("  ok: " + what)
            except Exception as e: say("  NOT done: %s (%s)" % (what, str(e)[:300]))
        try:
            say("%s from %s" % (w["tag"], w["face"])); hero = eal.duplicate_asset(presets[w["face"]], "/Game/_LookTest/" + w["tag"] + "_%d" % int(time.time())); yield
            if not mh.try_add_object_to_edit(hero): raise RuntimeError("could not open")
            yield
            def shape():
                first_p = mh.get_face_landmarks(hero); m = match(first_p); idx = [m[i] for i in range(len(TEMPLATE)) if i in m]; keys = [i for i in range(len(TEMPLATE)) if i in m]
                ref = [first_p[m.get(i, 0)] for i in range(len(TEMPLATE))]; want = [r + d for r, d in zip(ref, sculpt(ref, w.get("k", 1.0)))]
                for turn in range(4):                                       # Epic only goes part of the way each time, so ask again for what is missing
                    now = mh.get_face_landmarks(hero); mh.translate_face_landmarks(hero, idx, [(want[i] - now[m[i]]) * 1.4 for i in keys])
                mh.commit_face_state(hero); q = mh.get_face_landmarks(hero); g = lambda L, i: L[m[i]]
                say("  eye opening %.2f -> %.2f cm, wished %.2f; nose width %.2f -> %.2f" % (g(first_p, 44).z - g(first_p, 53).z, g(q, 44).z - g(q, 53).z, want[44].z - want[53].z, g(first_p, 45).x - g(first_p, 67).x, g(q, 45).x - g(q, 67).x))
            attempt("face sculpted", shape); yield
            def eyes():
                e = hero.eyes_settings
                for s in (e.eye_left, e.eye_right): s.iris.primary_color_u, s.iris.primary_color_v = .5, .9
                mh.commit_eyes_settings(hero, e)
            attempt("light eyes", eyes); yield
            def hair():
                col = mh.get_preview_collection(hero); got = col.try_add_item_from_wardrobe_item("Hair", eal.load_asset("/MetaHumanCharacter/Optional/Grooms/Bindings/Hair/WI_%s.WI_%s" % (w["hair"], w["hair"]))); ok, key = got if isinstance(got, tuple) else (got is not None, got)
                if not ok: raise RuntimeError("refused")
                col.default_instance.set_single_slot_selection("Hair", key); mh.on_edit_preview_collection(hero)
            attempt("hair " + w["hair"], hair); yield
            mh.assemble_for_preview(hero); yield
            def colour():
                col = mh.get_preview_collection(hero); ins = col.default_instance; sel = [s for s in ins.get_slot_selection_data()] if hasattr(ins, "get_slot_selection_data") else []
                say("  slots: %s; can: %s" % (sel[:2], [x for x in dir(ins) if "param" in x or "slot" in x]))
            attempt("look at hair colour controls", colour)
            actor = mh.spawn_meta_human_actor(hero, True); yield
            actor.set_actor_location(V(0, 0, 0), False, False); yield from wait(75 if first else 30); first = False
            spots = {}; grooms = list(actor.get_components_by_class(unreal.GroomComponent))
            def dye(g):
                for i in range(g.get_num_materials()):
                    m = g.get_material(i); mid = g.create_dynamic_material_instance(i, m)
                    if i == 0 and w is CAST["who"][0]: say("  hair colours: %s" % [str(n) for n in unreal.MaterialEditingLibrary.get_vector_parameter_names(m)]); say("  hair numbers: %s" % [str(n) for n in unreal.MaterialEditingLibrary.get_scalar_parameter_names(m)][40:])
                    for a, b in (("hairMelanin", w.get("melanin", .12)), ("hairRedness", 0.), ("OmbreMelanin", w.get("endmelanin", .25)), ("OmbreRedness", 0.), ("Ombre", 1.), ("OmbreIntensity", 1.), ("OmbreShift", w.get("shift", .45)), ("OmbreContrast", .6), ("HighlightsMelanin", .05), ("Highlights", 0.)): mid.set_scalar_parameter_value(a, b)
                    for a, b in (("hairDye", w["dye"][0]), ("HairDye", w["dye"][0]), ("OmbrehairDye", w["dye"][1]), ("HighlightshairDye", w["dye"][1]), ("RegionhairDye", w["dye"][0])): mid.set_vector_parameter_value(a, unreal.LinearColor(*b, 1))
            for g in grooms:
                n = g.get_name().lower()
                if "hair" in n: attempt("hair dyed", lambda: dye(g))
                if "beard" in n or "mustache" in n: g.set_visibility(False)
            for c in lamps[2:4]: c.set_light_color(unreal.LinearColor(*w["rim"], 1))
            for m in actor.get_components_by_class(unreal.SkeletalMeshComponent):
                for b in ["FACIAL_L_Eye", "FACIAL_R_Eye", "FACIAL_L_Ear1", "FACIAL_R_Ear1", "FACIAL_C_NoseTip", "head", "neck_01", "spine_05", "clavicle_l", "clavicle_r", "upperarm_l", "upperarm_r", "lowerarm_l", "lowerarm_r", "hand_l", "hand_r", "middle_01_l", "middle_01_r", "pelvis"]:
                    if b not in spots and m.does_socket_exist(b): p = m.get_socket_location(b); spots[b] = (p.x, p.y, p.z)
            eye = spots["FACIAL_R_Eye"][2]
            C, F = unreal.SceneCaptureSource, unreal.TextureRenderTargetFormat
            for view, cm, lk, fov in (("head", (-58, 76, 1), (-2, 3.5, -2.0), 19.0), ("body", (-95, 175, -18), (0, 2, -34), 32.0)):
                where = V(cm[0], cm[1], eye + cm[2]); cam.set_actor_location_and_rotation(where, M.find_look_at_rotation(where, V(lk[0], lk[1], eye + lk[2])), False, False); k.set_editor_property("fov_angle", fov)
                for tag, src, fmt, W, H, n in (("photo", C.SCS_FINAL_COLOR_LDR, F.RTF_RGBA8_SRGB, 1600, 2000, 50), ("hairdepth", C.SCS_SCENE_DEPTH, F.RTF_RGBA16F, 1600, 2000, 6), ("skin", C.SCS_BASE_COLOR, F.RTF_RGBA8, 1600, 2000, 4), ("depth", C.SCS_SCENE_DEPTH, F.RTF_RGBA16F, 800, 1000, 4)):
                    for g in grooms:
                        if "hair" in g.get_name().lower(): g.set_visibility(tag in ("photo", "hairdepth"))
                    rt = RL.create_render_target2d(world, W, H, fmt); k.set_editor_property("capture_source", src); k.set_editor_property("texture_target", rt)
                    for _ in range(n): k.capture_scene(); yield
                    if "depth" in tag: array.array("f", [p.r for p in RL.read_render_target_raw(world, rt, False)]).tofile(open(OUT + "%s_%s_%s.raw" % (w["tag"], view, tag), "wb"))
                    else: RL.export_render_target(world, rt, OUT, "%s_%s_%s.png" % (w["tag"], view, tag))
                    yield
                r = cam.get_actor_rotation(); json.dump(dict(spots=spots, cam=(where.x, where.y, where.z), rot=(r.roll, r.pitch, r.yaw), fov=fov), open(OUT + "%s_%s.json" % (w["tag"], view), "w"))
            open(OUT + w["tag"] + ".json", "w").write("{}"); say("photographed " + w["tag"])
        except Exception: say("SKIPPED %s\n%s" % (w["tag"], traceback.format_exc()))
        finally:
            if actor: act.destroy_actor(actor)
            if hero and mh.is_object_added_for_editing(hero): mh.remove_object_to_edit(hero)
        unreal.SystemLibrary.collect_garbage(); yield from wait(1)
    say("LOOK DONE"); LOG.close()
