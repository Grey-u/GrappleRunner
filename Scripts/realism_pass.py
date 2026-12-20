# =====================================================================================
#  realism_pass.py  -  first "Kung Fu Panda realism" look pass on the OPEN level
#  Run inside the Unreal editor: type this file's full path into the Python box at the
#  bottom of the editor and press Enter.
# =====================================================================================
#  WHAT THIS IS (plain English)
#  The design bible (20 Dec 2026) locks the scenery style to believable, painterly realism.
#  The islands looked cheap because three styles fought each other (anime grass, painted
#  grass, photoreal rock) under flat white light. This script does the first pass in one go:
#   1. SWAPS the cartoon StyleHex grass for Kite Demo's photoreal field grass (same spots),
#      and HIDES the cartoon flowers/bushes/pebbles, Infinity Blade painted grass and the lime
#      "painterly" trees (SM_GR_Tree_*, SM_GR_LeafBush_*). Nothing in Content/ is touched.
#   2. HIDES the floating glow orbs (GlowOrb_*) and their lights.
#   3. REMOVES the toon / anime / outline post-process materials from the camera.
#   4. LIGHT: a low, warm late-afternoon sun from the side (long shadows, god rays), blue
#      depth fog with a warm glow towards the sun, volumetric haze. Light and atmosphere are
#      what make "Kung Fu Panda realism" read as real.
#      The day/night clock drives the sun in Play, so it is set to a slow late afternoon.
#   5. Turns off the white debug text in the corner and the unfinished real arms on the
#      blades (back to the hands that grip properly) for this editor session.
#
#  NOTHING IS SAVED. Every change lives only in the open level. To undo all of it: close
#  the level without saving. To keep it: File > Save Current Level (Ctrl+S).
#
#  HOW TO READ THIS: lines starting with # are notes for humans. "def" makes a reusable
#  recipe. try_set() changes a setting and quietly skips it if this Unreal version names
#  it differently, so one wrong name can't stop the whole pass.
# =====================================================================================
import unreal

asub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
report = []

def log(msg):
    report.append(msg)
    unreal.log("REALISM: " + msg)

def try_set(obj, names, value):
    """Set the first property name that exists. Returns True if one worked."""
    for n in names:
        try:
            obj.set_editor_property(n, value)
            return True
        except Exception:
            pass
    return False

actors = asub.get_all_level_actors()

# ---- 1. hide the cartoon scenery (meshes whose asset path has one of these words) ----
# (Infinity Blade ruins stay: they are stone with history; only its painted plants go)
CARTOON = ["StyleHex", "Env_Plains_Flora", "/Stylized/", "SM_GR_Tree", "SM_GR_LeafBush", "Genshin"]
# Photoreal field grass from Epic's Kite Demo (a scenery kit the design bible keeps).
REAL_GRASS = "/Game/KiteDemo/Environments/Foliage/Grass/FieldGrass/SM_FieldGrass_01"
real_grass = unreal.load_asset(REAL_GRASS)

def mesh_height(m):
    b = m.get_bounding_box()
    return max(1.0, b.max.z - b.min.z)

hidden_actors, hidden_parts, hidden_instances, swapped = 0, 0, 0, 0
for a in actors:
    cls = a.get_class().get_name()
    if cls == "GRStylizedNature":
        # The anime grass carpet lives inside this one actor, one instanced set per kind.
        # Grass sets: swap the cartoon blades for real field grass, keeping every spot it was
        # planted on and resizing each clump to the real grass's own height (~knee high).
        # Flowers, bushes, pebbles and cartoon trees: hidden.
        a.set_actor_hidden_in_game(False)
        a.set_is_temporarily_hidden_in_editor(False)
        for c in a.get_components_by_class(unreal.InstancedStaticMeshComponent):
            m = c.get_editor_property("static_mesh")
            name = m.get_name().lower() if m else ""
            if real_grass and "grass" in name:
                ratio = mesh_height(m) / mesh_height(real_grass)   # old clump height / new clump height
                ts = []
                for i in range(c.get_instance_count()):
                    t = c.get_instance_transform(i, False)
                    if t is None:
                        continue
                    s = t.scale3d
                    k = max(0.6, min(1.6, ratio * s.z))           # same height as before, within sane limits
                    t.scale3d = unreal.Vector(k, k, k)
                    ts.append(t)
                c.set_editor_property("static_mesh", real_grass)
                if ts:
                    c.batch_update_instances_transforms(0, ts, False, True, True)
                c.set_visibility(True, True)
                c.set_hidden_in_game(False, True)
                swapped += c.get_instance_count()
            else:
                c.set_visibility(False, True)
                c.set_hidden_in_game(True, True)
                hidden_instances += c.get_instance_count()
        hidden_actors += 1
        continue
    for c in a.get_components_by_class(unreal.StaticMeshComponent):
        mesh = c.get_editor_property("static_mesh")
        if not mesh:
            continue
        path = mesh.get_path_name()
        if any(k in path for k in CARTOON):
            c.set_visibility(False, True)        # gone from the editor view
            c.set_hidden_in_game(True, True)     # and from Play
            hidden_parts += 1
            if isinstance(c, unreal.InstancedStaticMeshComponent):
                hidden_instances += c.get_instance_count()
log("cartoon scenery: %d grass clumps swapped to real field grass, %d mesh parts + %d instances hidden" % (swapped, hidden_parts, hidden_instances))

# ---- 2. hide the floating glow orbs and the lights sitting on them ----
orbs = [a for a in actors if a.get_actor_label().startswith("GlowOrb_")]
orb_spots = [o.get_actor_location() for o in orbs]
for o in orbs:
    o.set_actor_hidden_in_game(True)
    o.set_is_temporarily_hidden_in_editor(True)
orb_lights = 0
for a in actors:
    if isinstance(a, unreal.PointLight):
        p = a.get_actor_location()
        if any((p - s).length() < 300.0 for s in orb_spots):   # within 3 m of an orb
            a.get_component_by_class(unreal.PointLightComponent).set_visibility(False, True)
            orb_lights += 1
log("glow orbs hidden: %d orbs, %d lights" % (len(orbs), orb_lights))

# ---- 3. take the toon / anime / outline filters off the camera ----
TOON_WORDS = ["Toon", "Anime", "Outline", "Genshin", "Painterly", "Stylize"]
removed = 0
for a in actors:
    if not isinstance(a, unreal.PostProcessVolume):
        continue
    s = a.get_editor_property("settings")
    wb = s.get_editor_property("weighted_blendables")
    keep = []
    for x in wb.get_editor_property("array"):
        obj = x.get_editor_property("object")
        if obj and any(w.lower() in obj.get_name().lower() for w in TOON_WORDS):
            removed += 1
        else:
            keep.append(x)
    wb.set_editor_property("array", keep)
    s.set_editor_property("weighted_blendables", wb)
    # natural colour: no boosted saturation from the anime pass
    try_set(s, ["override_color_saturation"], True)
    try_set(s, ["color_saturation"], unreal.Vector4(1.0, 1.0, 1.0, 1.0))
    # a little bloom so the sun glows, like film
    try_set(s, ["override_bloom_intensity"], True)
    try_set(s, ["bloom_intensity"], 0.6)
    # Eyes that adapt: darker inside caves, bright outside (wider exposure range, in EV),
    # higher-quality Lumen bounce light and reflections (light bouncing off rock and water),
    # and a faint vignette (calmer edges in VR).
    try_set(s, ["override_auto_exposure_min_brightness"], True)
    try_set(s, ["auto_exposure_min_brightness"], -1.0)
    try_set(s, ["override_auto_exposure_max_brightness"], True)
    try_set(s, ["auto_exposure_max_brightness"], 14.0)
    try_set(s, ["override_lumen_final_gather_quality"], True)
    try_set(s, ["lumen_final_gather_quality"], 2.0)
    try_set(s, ["override_lumen_scene_lighting_quality"], True)
    try_set(s, ["lumen_scene_lighting_quality"], 2.0)
    try_set(s, ["override_lumen_reflection_quality"], True)
    try_set(s, ["lumen_reflection_quality"], 1.5)
    try_set(s, ["override_vignette_intensity"], True)
    try_set(s, ["vignette_intensity"], 0.25)
    a.set_editor_property("settings", s)
log("toon/anime camera filters removed: %d; exposure, Lumen quality and vignette set" % removed)

# ---- 4. light and atmosphere ----
suns = [a for a in actors if isinstance(a, unreal.DirectionalLight)]
if suns:
    sun = suns[0]
    # low sun (18 degrees above the horizon) from the side: long shadows, shapes read clearly
    sun.set_actor_rotation(unreal.Rotator(roll=0.0, pitch=-18.0, yaw=135.0), False)
    sc = sun.get_component_by_class(unreal.DirectionalLightComponent)
    try_set(sc, ["use_temperature"], True)
    try_set(sc, ["temperature"], 4600.0)          # warm late-afternoon light (white = 6500)
    try_set(sc, ["intensity"], 9.0)
    try_set(sc, ["enable_light_shaft_bloom"], True)   # god rays through the trees
    try_set(sc, ["bloom_scale"], 0.25)
    try_set(sc, ["atmosphere_sun_light"], True)
    for extra in suns[1:]:
        # two suns = two sets of shadows = fake-looking; keep only one
        extra.get_component_by_class(unreal.DirectionalLightComponent).set_visibility(False, True)
    log("sun: low and warm (%d extra sun(s) switched off)" % (len(suns) - 1))
else:
    log("no sun found - lighting step skipped")

fogs = [a for a in actors if isinstance(a, unreal.ExponentialHeightFog)]
for f in fogs:
    fc = f.get_component_by_class(unreal.ExponentialHeightFogComponent)
    try_set(fc, ["fog_density"], 0.012)
    try_set(fc, ["fog_height_falloff"], 0.06)
    try_set(fc, ["start_distance"], 1200.0)                     # near things stay crisp
    # cool blue depth (things far away go blue, like real air) ...
    try_set(fc, ["fog_inscattering_luminance", "fog_inscattering_color"], unreal.LinearColor(0.32, 0.45, 0.65, 1.0))
    # ... and a warm glow in the fog towards the sun
    try_set(fc, ["directional_inscattering_luminance", "directional_inscattering_color"], unreal.LinearColor(1.0, 0.72, 0.45, 1.0))
    try_set(fc, ["directional_inscattering_exponent"], 6.0)
    try_set(fc, ["enable_volumetric_fog", "volumetric_fog"], True)  # haze you can see light shafts in
    try_set(fc, ["volumetric_fog_scattering_distribution"], 0.7)
for f in fogs[1:]:
    f.get_component_by_class(unreal.ExponentialHeightFogComponent).set_visibility(False, True)
log("fog: blue depth + warm sun glow + haze (%d fog actor(s), extras off)" % len(fogs))

# The day/night clock (GRDayNight) drives the sun and fog every frame in Play, so the lines
# above only show in the editor. In Play: start at late afternoon (warm, long shadows), keep
# the sun low all day, and let the clock move slowly so a 3-minute run stays golden.
# The clock is spawned when Play starts (it isn't placed in the level), so set the class
# defaults it is spawned from, plus any copy that is placed in the level.
def golden_clock(obj):
    a1 = try_set(obj, ["start_at"], 0.46)       # 0 dawn, 0.3 noon, 0.6 dusk
    a2 = try_set(obj, ["highest_sun"], 28.0)    # degrees: never a flat overhead sun
    a3 = try_set(obj, ["match_minutes"], 40.0)  # a slow day: the light barely changes in a run
    return a1 and a2 and a3
try:
    ok = golden_clock(unreal.get_default_object(unreal.GRDayNight))
    for a in actors:
        if a.get_class().get_name() == "GRDayNight":
            golden_clock(a)
    log("day/night clock: starts late afternoon, low sun, slow day: %s" % ok)
except Exception as e:
    log("day/night clock: skipped (%s)" % e)

for a in actors:
    if isinstance(a, unreal.SkyLight):
        a.get_component_by_class(unreal.SkyLightComponent).recapture_sky()   # re-read the new sky colours
log("sky light recaptured")

# ---- 5. tidy the view for this editor session (class defaults, not saved) ----
try:
    rig_cdo = unreal.get_default_object(unreal.GrappleRig)
    try_set(rig_cdo, ["b_show_debug_hud", "show_debug_hud"], False)
    for a in actors:
        if a.get_class().get_name() == "GrappleRig":
            try_set(a, ["b_show_debug_hud", "show_debug_hud"], False)
    log("debug text off")
except Exception as e:
    log("debug text: skipped (%s)" % e)
try:
    ars_cdo = unreal.get_default_object(unreal.GRArsenal)
    ok = try_set(ars_cdo, ["b_real_arms_on_blades", "real_arms_on_blades"], False)
    log("real arms on blades off (old gripping hands back): %s" % ok)
except Exception as e:
    log("arms: skipped (%s)" % e)

# the yellow/white help text in the corner is printed by the weapons and the spawner;
# this hides all on-screen debug lines (type it again in the console to bring them back)
unreal.SystemLibrary.execute_console_command(None, "DisableAllScreenMessages")
log("corner help text hidden")

unreal.log("REALISM: DONE - " + " | ".join(report))
