# =====================================================================================
#  arms_probe.py  -  READ-ONLY: run in the editor's Python box WHILE Play is running
#  (blades out). Measures where the arm bones and the hands really are compared with the
#  blade grips, and lists the arm model's bone names, into Saved/arms_probe.txt.
#  Changes nothing.
# =====================================================================================
import unreal

out = []
world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
if not world:
    out.append("NO PLAY WORLD - press Play first")
else:
    eyes = None
    for rig in unreal.GameplayStatics.get_all_actors_of_class(world, unreal.GrappleRig):
        cam = rig.get_component_by_class(unreal.CameraComponent)
        if cam:
            eyes = cam.get_world_location()
            out.append("EYES %s rot %s" % (eyes, cam.get_world_rotation()))
    owners = list(unreal.GameplayStatics.get_all_actors_of_class(world, unreal.GRArsenal)) + list(unreal.GameplayStatics.get_all_actors_of_class(world, unreal.GrappleRig))
    for ars in owners:
        try:
            out.append("ARSENAL real_arms=%s" % ars.get_editor_property("b_real_arms_on_blades"))
        except Exception:
            out.append("RIG (player body)")
        for c in ars.get_components_by_class(unreal.PrimitiveComponent):
            vis = c.is_visible() and not c.get_editor_property("hidden_in_game")
            loc = c.get_world_location()
            rel = (loc - eyes) if eyes else loc
            extra = ""
            if isinstance(c, unreal.StaticMeshComponent) and c.get_editor_property("static_mesh"):
                extra = c.get_editor_property("static_mesh").get_name()
            if isinstance(c, unreal.SkinnedMeshComponent):
                sk = c.get_editor_property("skinned_asset") if hasattr(c, "get_editor_property") else None
                extra = sk.get_name() if sk else "?"
            out.append("COMP %-28s %-26s vis=%s  from-eyes=(%.0f, %.0f, %.0f)  %s" % (c.get_name(), c.get_class().get_name(), vis, rel.x, rel.y, rel.z, extra))
            if isinstance(c, unreal.PoseableMeshComponent) or (isinstance(c, unreal.SkinnedMeshComponent) and vis):
                n = c.get_num_bones()
                names = [str(c.get_bone_name(i)) for i in range(n)]
                out.append("   bones(%d): %s" % (n, ", ".join(names)))
                for b in ["clavicle_r", "upperarm_r", "lowerarm_r", "hand_r", "middle_01_r", "clavicle_l", "upperarm_l", "lowerarm_l", "hand_l", "index_metacarpal_r", "spine_03", "neck_01"]:
                    if b in names:
                        p = c.get_socket_location(b)
                        r = (p - eyes) if eyes else p
                        out.append("   %-20s from-eyes=(%.0f, %.0f, %.0f)" % (b, r.x, r.y, r.z))

path = unreal.Paths.project_saved_dir() + "arms_probe.txt"
with open(path, "w") as f:
    f.write("\n".join(out))
unreal.log("ARMS PROBE written to " + path)
