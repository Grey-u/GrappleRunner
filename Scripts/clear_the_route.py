# =====================================================================================
#  clear_the_route.py  -  moves mountains out of the flight path (31 Dec 2026)
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/clear_the_route.py").read())
# =====================================================================================
#  WHY: a 166 m mountain stood on top of the start island, so every endless run began by hitting it.
#  This only touches L_EndlessRun (the new copy). Any solid rock wider than 30 m whose side comes
#  within 45 m of the middle of the route is moved sideways until it doesn't. Nothing is deleted.
# =====================================================================================
import unreal
_f = open(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Saved/Tests/cleared.txt", "w")
_l = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); _u = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
if "L_EndlessRun" in _u.get_editor_world().get_path_name():
    for _a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
        _back = _a.get_actor_label().startswith("Backdrop_")            # scenery islands (Blueprints), meant to be looked at from far away
        if not _back and (not isinstance(_a, unreal.StaticMeshActor) or not _a.static_mesh_component.static_mesh or _a.static_mesh_component.get_collision_enabled() == unreal.CollisionEnabled.NO_COLLISION): continue
        _o, _e = _a.get_actor_bounds(True); _need = (12000 if _back else 4500) + _e.y
        if max(_e.x, _e.y) > 1500 and _e.z > 1500 and abs(_o.y) < _need:
            _to = (_need if _o.y >= 0 else -_need) - _o.y; _a.modify(); _p = _a.get_actor_location(); _a.set_actor_location(unreal.Vector(_p.x, _p.y + _to, _p.z), False, True); _f.write("%s (%s) moved %.0f m sideways\n" % (_a.get_actor_label(), _a.get_class().get_name(), _to / 100))
    _l.save_current_level(); _f.write("SAVED\n")
else: _f.write("wrong level, nothing changed\n")
_f.close()
