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
#   (The corner text and the blade arms used to be changed here too. Both are now right in the
#   game itself, 23 Dec.)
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

# (The day/night clock drives the sun in Play. Its late-afternoon settings used to be set here,
# for this editor session only, so they were lost every time Unreal closed. Since 23 Dec they
# are the game's own defaults: see GRDayNight.h.)

for a in actors:
    if isinstance(a, unreal.SkyLight):
        a.get_component_by_class(unreal.SkyLightComponent).recapture_sky()   # re-read the new sky colours
log("sky light recaptured")

# ---- 5. (nothing) ----
# This step used to hide the corner text and switch the new arms OFF ("old gripping hands back").
# Since 23 Dec the text is off in the game itself, and the new arms are fixed, so they stay on.

unreal.log("REALISM: DONE - " + " | ".join(report))
