# showcase_4_measure.py - measures the tower's surface so roots can be modelled to fit it, and checks Halfsong's materials.
# It fires invisible rays at the tower from all round, writes Saved/showcase/tower.json, then closes Unreal so the code can be rebuilt.
import unreal, json, math
PROJ = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()); OUT = PROJ + "Saved/showcase/"
asub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); W = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(); V = unreal.Vector
tower = [a for a in asub.get_all_level_actors() if a.get_actor_label().startswith("Tower Dusk")]; skip = [a for a in asub.get_all_level_actors() if a not in tower]
for a in tower: a.static_mesh_component.static_mesh.get_editor_property("body_setup").set_editor_property("collision_trace_flag", unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE); a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS); a.static_mesh_component.set_collision_profile_name("BlockAll")
def ray(a, b):
    h = unreal.SystemLibrary.line_trace_single(W, a, b, unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, True, skip, unreal.DrawDebugTrace.NONE, True)
    t = h.to_tuple() if h else None
    return [round(t[5].x), round(t[5].y), round(t[5].z), round(t[7].x, 2), round(t[7].y, 2), round(t[7].z, 2)] if t and t[0] else None
TX, TY = 62000, 0; side = []; top = []
for zi in range(120):
    z = 3300 + zi * 330; row = []
    for ai in range(96): a = ai / 96 * 2 * math.pi; row.append(ray(V(TX + math.cos(a) * 26000, TY + math.sin(a) * 26000, z), V(TX, TY, z)))
    side.append(row)
for i in range(-60, 61):
    for j in range(-60, 61):
        z = 50000
        for _ in range(4):
            q = ray(V(TX + i * 230, TY + j * 230, z), V(TX + i * 230, TY + j * 230, 3400))
            if not q: break
            if q[5] > .75: top.append(q)
            z = q[2] - 60
info = {}
for a in asub.get_all_level_actors():
    if a.get_actor_label() == "Halfsong":
        c = a.skeletal_mesh_component; s = c.get_editor_property("skeletal_mesh_asset") if hasattr(c, "skeletal_mesh_asset") else None
        info = {"slots": [str(n) for n in c.get_material_slot_names()], "mats": [str(c.get_material(i).get_path_name()) if c.get_material(i) else None for i in range(c.get_num_materials())]}
g, _x = None, None
json.dump(dict(side=side, top=top, halfsong=info, tower=[a.get_actor_label() for a in tower]), open(OUT + "tower.json", "w")); unreal.log("MEASURED")
unreal.SystemLibrary.quit_editor()
