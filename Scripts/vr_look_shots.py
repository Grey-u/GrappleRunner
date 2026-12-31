# vr_look_shots.py - takes the same view with the full look and the VR look, to compare them (31 Dec 2026)
# exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/vr_look_shots.py").read())
import unreal
PERF_SHOTS = True
PERF = [("full look", [], []), ("VR look", ["gr.VrLook 1"], ["gr.VrLook 0"]), ("VR look, clouds with fewer samples", ["gr.VrLook 1", "r.VolumetricCloud.ViewRaySampleMaxCount 128"], ["gr.VrLook 0", "r.VolumetricCloud.ViewRaySampleMaxCount 768"])]
exec(open(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Scripts/perf_test.py").read())
