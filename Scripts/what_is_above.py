# what_is_above.py - lists everything hanging over the start of the endless run (31 Dec 2026)
# exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/what_is_above.py").read())
# It only looks. It changes nothing. The list goes to Saved/Tests/above.txt.
import unreal
_p = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Saved/Tests/above.txt"; _r = []
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).load_level("/Game/GrappleRunner/Maps/L_EndlessRun")
for _a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
    for _c in _a.get_components_by_class(unreal.StaticMeshComponent):
        if not _c.static_mesh: continue
        _o, _e, _s = unreal.SystemLibrary.get_component_bounds(_c)
        # does its box cover a 40 m circle round the start, higher than your head?
        if abs(_o.x) < _e.x + 4000 and abs(_o.y) < _e.y + 4000 and _o.z + _e.z > 400:
            _m = _c.get_material(0)
            _r.append((_o.z - _e.z, "%s / %s / %s | mesh %s | material %s | middle (%.0f, %.0f, %.0f) m | half size (%.0f, %.0f, %.0f) m | visible %s" % (_a.get_actor_label(), _a.get_class().get_name(), _c.get_name(), _c.static_mesh.get_name(), _m.get_name() if _m else "-", _o.x / 100, _o.y / 100, _o.z / 100, _e.x / 100, _e.y / 100, _e.z / 100, _c.is_visible())))
open(_p, "w").write("\n".join(t for _, t in sorted(_r, key=lambda q: q[0])) + "\nEND\n")
