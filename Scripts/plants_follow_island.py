# =====================================================================================
#  plants_follow_island.py  -  puts the plants back on the island that was moved off the start (31 Dec 2026)
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/plants_follow_island.py").read())
# =====================================================================================
#  WHY: clear_the_route.py moved the island "Backdrop_30" sideways, but its grass, trees and stones belong to a
#  different actor (StylizedNature), so they stayed floating over the start.
#  WHAT IT DOES: finds the plants that sat on the island's old spot and slides them the same distance. Then it looks for
#  other plants near the start with no ground under them, and only LISTS those. Only touches L_EndlessRun.
# =====================================================================================
import unreal
_f = open(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Saved/Tests/plants.txt", "w")
_l = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); _w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
def _main():
    if "L_EndlessRun" not in _w.get_path_name(): _f.write("wrong level, nothing changed\n"); return
    acts = unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()
    isle = [a for a in acts if a.get_actor_label() == "Backdrop_30"][0]; o, e = isle.get_actor_bounds(True)
    old = -2717.0; by = o.y - old                                   # where its middle was before, and how far it went
    _f.write("island middle now (%.0f, %.0f, %.0f) m, half size (%.0f, %.0f, %.0f), it moved %.1f m\n" % (o.x/100, o.y/100, o.z/100, e.x/100, e.y/100, e.z/100, by/100))
    if abs(by) < 1000: _f.write("the island has not moved, nothing to do\n"); return
    moved = 0; lost = {}
    for a in acts:
        if a.get_class().get_name() != "GRStylizedNature": continue
        for c in a.get_components_by_class(unreal.InstancedStaticMeshComponent):
            n = c.get_instance_count(); hit = 0
            for i in range(n):
                t = c.get_instance_transform(i, True); t = t[1] if isinstance(t, tuple) else t; p = t.translation
                if abs(p.x - o.x) < e.x + 200 and abs(p.y - old) < e.y + 200 and p.z > 2500:
                    t.translation = unreal.Vector(p.x, p.y + by, p.z)
                    if not moved: a.modify(); c.modify()
                    c.update_instance_transform(i, t, True, False, True); moved += 1; hit += 1
                elif abs(p.x) < 15000 and abs(p.y) < 15000 and i % 4 == 0:      # every 4th is enough to spot a floating patch
                    g = unreal.SystemLibrary.line_trace_single(_w, unreal.Vector(p.x, p.y, p.z + 150), unreal.Vector(p.x, p.y, p.z - 400), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, True, [a], unreal.DrawDebugTrace.NONE, True)
                    if g is None: k = (round(p.x/2000)*20, round(p.y/2000)*20, round(p.z/1000)*10); lost[k] = lost.get(k, 0) + 1
            if hit: c.set_editor_property("cast_shadow", c.get_editor_property("cast_shadow"))   # makes it redraw
    _f.write("moved %d plants and stones with the island\n" % moved)
    _f.write("others with no ground under them, by place (m): %s\n" % sorted(lost.items(), key=lambda q: -q[1])[:20])
    if moved: _l.save_current_level(); _f.write("SAVED\n")
try: _main()
except Exception:
    import traceback; _f.write(traceback.format_exc())
_f.close()
