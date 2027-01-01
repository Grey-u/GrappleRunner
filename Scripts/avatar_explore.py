# looks at what the avatars are made of: materials, pictures, poses, and the shape of the body. Changes nothing
import os, time, json, array, traceback
import unreal
OUT = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir()) + "claude/explore/"; os.makedirs(OUT, exist_ok=True)
F = open(OUT + "facts.txt", "w", encoding="utf-8")
def say(t): F.write(str(t) + "\n"); F.flush()
def wait(s):
    e = time.time() + s
    while time.time() < e: yield
def job():
    eal = unreal.EditorAssetLibrary; ME = unreal.MaterialEditingLibrary
    mh = unreal.get_editor_subsystem(unreal.MetaHumanCharacterEditorSubsystem); act = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    reg = unreal.AssetRegistryHelpers.get_asset_registry()
    for root in ("/MetaHumanCharacter", "/MetaHumanCoreTech", "/Game/MetaHumans", "/MetaHuman"):
        try: a = [d for d in reg.get_assets_by_path(root, recursive=True)]
        except Exception: a = []
        say("== %s: %d assets" % (root, len(a))); say("ANIMS " + str([str(d.package_name) for d in a if "Anim" in str(d.asset_class_path.asset_name)][:80])); say("CLOTHES " + str([str(d.package_name) for d in a if any(k in str(d.package_name) for k in ("Cloth", "Garment", "Outfit"))][:40])); say("SKINMATS " + str([str(d.package_name) for d in a if "Material" in str(d.asset_class_path.asset_name) and any(k in str(d.package_name).lower() for k in ("skin", "head", "body", "face"))][:60]))
    say("geometry tools: " + str([x for x in dir(unreal) if x.startswith("GeometryScript_")][:60]))
    unreal.EditorLoadingAndSavingUtils.new_blank_map(False); yield
    for face in ("Sunita", "Mikel"):
        p = next(q for q in eal.list_assets("/MetaHumanCharacter/Optional/Presets", recursive=True, include_folder=False) if q.split("/")[-1].split(".")[0] == face)
        hero = eal.duplicate_asset(p, "/Game/_LookTest/x_%s_%d" % (face, time.time())); mh.try_add_object_to_edit(hero); yield
        mh.assemble_for_preview(hero); yield
        a = mh.spawn_meta_human_actor(hero, True); a.set_actor_location(unreal.Vector(0, 0, 0), False, False); yield from wait(40)
        try:
            for c in a.get_components_by_class(unreal.MeshComponent):
                say("\n#### %s / %s (%s) visible %s" % (face, c.get_name(), c.get_class().get_name(), c.is_visible()))
                for i in range(c.get_num_materials()):
                    m = c.get_material(i)
                    if not m: say("  slot %d empty" % i); continue
                    say("  slot %d: %s base %s" % (i, m.get_path_name(), m.get_base_material().get_path_name()))
                    if face == "Sunita" and not isinstance(c, unreal.GroomComponent):
                        b = m.get_base_material(); say("     shading %s blend %s" % (b.get_editor_property("shading_model"), b.get_editor_property("blend_mode")))
                        for n in ME.get_texture_parameter_names(m):
                            try: t = m.get_texture_parameter_value(n) if hasattr(m, "get_texture_parameter_value") else m.k2_get_texture_parameter_value(n)
                            except Exception:
                                try: t = m.k2_get_texture_parameter_value(n)
                                except Exception as e: t = e
                            say("     tex %s = %s %s" % (n, t.get_path_name() if isinstance(t, unreal.Texture) else t, (t.blueprint_get_size_x(), t.blueprint_get_size_y()) if isinstance(t, unreal.Texture2D) else ""))
                        say("     numbers " + str([str(n) for n in ME.get_scalar_parameter_names(m)][:150])); say("     colours " + str([str(n) for n in ME.get_vector_parameter_names(m)][:60])); say("     switches " + str([str(n) for n in ME.get_static_switch_parameter_names(m)][:60]))
            # the shape of every mesh as plain numbers, so clothes can be made to fit
            for c in a.get_components_by_class(unreal.SkeletalMeshComponent):
                try:
                    dm = unreal.DynamicMesh(); o = unreal.GeometryScriptCopyMeshFromComponentOptions(); r = unreal.GeometryScript_SceneUtils.copy_mesh_from_component(c, dm, o, True)
                    vs = unreal.GeometryScript_MeshQueries.get_all_vertex_positions(dm, False); vs = vs[0] if isinstance(vs, tuple) else vs; L = unreal.GeometryScript_List.convert_vector_list_to_array(vs)
                    ts = unreal.GeometryScript_MeshQueries.get_all_triangle_indices(dm, False); ts = ts[0] if isinstance(ts, tuple) else ts; T = unreal.GeometryScript_List.convert_triangle_list_to_array(ts)
                    n = "%s_%s" % (face, c.get_name()); array.array("f", [q for v in L for q in (v.x, v.y, v.z)]).tofile(open(OUT + n + "_v.raw", "wb")); array.array("i", [q for t in T for q in (t.x, t.y, t.z)]).tofile(open(OUT + n + "_t.raw", "wb")); say("shape %s: %d points %d triangles" % (n, len(L), len(T)))
                except Exception: say("shape of %s failed: %s" % (c.get_name(), traceback.format_exc()[-400:]))
                b = {}
                for i in range(c.get_num_bones()):
                    nm = c.get_bone_name(i)
                    if not str(nm).startswith("FACIAL"): q = c.get_socket_location(nm); b[str(nm)] = (q.x, q.y, q.z)
                json.dump(b, open(OUT + "%s_%s_bones.json" % (face, c.get_name()), "w"))
                yield
        except Exception: say(traceback.format_exc())
        act.destroy_actor(a); mh.remove_object_to_edit(hero); yield
    say("EXPLORED"); F.close()
