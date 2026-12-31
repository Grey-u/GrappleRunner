# perf_vr_steps.py - switches expensive graphics off one on top of the other, to find the cheapest set that still looks good (31 Dec 2026)
# exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/perf_vr_steps.py").read())
import unreal
PERF_SHOTS = True      # also save a screenshot of each step (Saved/Screenshots)
PERF = [
    ("0 as it is", [], []),
    ("1 no Lumen", ["r.DynamicGlobalIlluminationMethod 0", "r.ReflectionMethod 2"], []),
    ("2 + old shadow maps", ["r.Shadow.Virtual.Enable 0", "r.Shadow.CSM.MaxCascades 3", "r.Shadow.MaxCSMResolution 2048"], []),
    ("3 + no foggy light beams", ["r.VolumetricFog 0"], []),
    ("4 + lighter clouds", ["r.VolumetricCloud.ViewRaySampleMaxCount 96", "r.VolumetricCloud.Shadow.ViewRaySampleMaxCount 16", "r.VolumetricRenderTarget.Mode 3"], []),
    ("5 + simple edge smoothing", ["r.AntiAliasingMethod 2"], []),
    ("6 + fewer screen effects", ["sg.PostProcessQuality 1", "r.SSR.Quality 0", "r.DistanceFieldAO 0"], []),
    ("7 + picture at 80 percent", ["r.ScreenPercentage 80"], []),
    ("8 + picture at 70 percent", ["r.ScreenPercentage 70"], []),
    ("9 all of it, clouds off", ["r.VolumetricCloud 0"], ["r.VolumetricCloud 1", "r.ScreenPercentage 100", "sg.PostProcessQuality 3", "r.SSR.Quality 3", "r.DistanceFieldAO 1", "r.AntiAliasingMethod 4", "r.VolumetricFog 1",
        "r.Shadow.Virtual.Enable 1", "r.DynamicGlobalIlluminationMethod 1", "r.ReflectionMethod 1", "r.VolumetricRenderTarget.Mode 0", "r.VolumetricCloud.ViewRaySampleMaxCount 768"])]
exec(open(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Scripts/perf_test.py").read())
