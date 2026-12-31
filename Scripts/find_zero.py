# find_zero.py - finds what makes Unreal log "non-invertible matrix" every frame: something squashed flat, at an impossible place, or not a number
import unreal, math
_f = open(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Saved/Tests/zero.txt", "w")
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).load_level("/Game/GrappleRunner/Maps/L_EndlessRun")
def _bad(s, p): return min(abs(s.x), abs(s.y), abs(s.z)) < 1e-4 or not all(math.isfinite(q) for q in (s.x, s.y, s.z, p.x, p.y, p.z)) or max(abs(p.x), abs(p.y), abs(p.z)) > 1e8
_n = 0
for _a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
    for _c in _a.get_components_by_class(unreal.SceneComponent):
        if _bad(_c.get_world_scale(), _c.get_world_location()): _f.write("%s / %s (%s) scale %s at %s\n" % (_a.get_actor_label(), _c.get_name(), _c.get_class().get_name(), _c.get_world_scale(), _c.get_world_location()))
        if isinstance(_c, unreal.InstancedStaticMeshComponent):
            for _i in range(_c.get_instance_count()):
                _t = _c.get_instance_transform(_i, True); _t = _t[1] if isinstance(_t, tuple) else _t; _n += 1
                if _bad(_t.scale3d, _t.translation): _f.write("%s / %s / %s number %d scale %s at %s\n" % (_a.get_actor_label(), _c.get_name(), _c.static_mesh.get_name(), _i, _t.scale3d, _t.translation))
_f.write("checked %d plants, END\n" % _n); _f.close()
