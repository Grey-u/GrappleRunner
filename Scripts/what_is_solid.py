# what_is_solid.py - lists every solid thing near the start of the endless run, with its size, so invisible walls can't hide.
# The list goes to Saved/Tests/solid.txt.
import unreal
_f = open(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Saved/Tests/solid.txt", "w")
for _a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
    for _c in _a.get_components_by_class(unreal.StaticMeshComponent):
        _m = _c.static_mesh
        if not _m: continue
        _o, _e, _r = unreal.SystemLibrary.get_component_bounds(_c); _on = _c.get_collision_enabled() != unreal.CollisionEnabled.NO_COLLISION
        if _on or _a.get_actor_label().startswith("Mist"): _f.write("%s | %s | %s | centre %.0f %.0f %.0f | half %.0f %.0f %.0f | solid %s | seen %s hidden %s | %s\n" % (_a.get_actor_label(), _a.get_name(), _m.get_name(), _o.x, _o.y, _o.z, _e.x, _e.y, _e.z, _on, _c.is_visible(), _a.get_editor_property("hidden"), _c.get_material(0).get_name() if _c.get_material(0) else None))
_f.write("DONE\n"); _f.close()
