# =====================================================================================
#  look_inventory.py  -  READ-ONLY report on the open level for the look pass
#  Run in the editor's Python box. Changes nothing. Writes Saved/look_inventory.txt:
#  which meshes the scenery uses (and how many), the sky/fog/light actors, and the
#  settings ("parameters") the sky and grass materials let us change.
# =====================================================================================
import unreal

asub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
mel = unreal.MaterialEditingLibrary
out = []
counts = {}

for a in asub.get_all_level_actors():
    cls = a.get_class().get_name()
    if cls in ("DirectionalLight", "SkyLight", "ExponentialHeightFog", "SkyAtmosphere", "VolumetricCloud", "PostProcessVolume", "GRDayNight"):
        out.append("SKY/LIGHT ACTOR %s  label=%s  loc=%s" % (cls, a.get_actor_label(), a.get_actor_location()))
    for c in a.get_components_by_class(unreal.StaticMeshComponent):
        m = c.get_editor_property("static_mesh")
        if not m:
            continue
        p = m.get_path_name().split(".")[0]
        n = c.get_instance_count() if isinstance(c, unreal.InstancedStaticMeshComponent) else 1
        key = (cls if cls == "GRStylizedNature" else "level", p)
        counts[key] = counts.get(key, 0) + n
        if "Skydome" in p or "Sky" in p.split("/")[-1]:
            b = a.get_actor_bounds(False)
            out.append("SKY MESH %s on %s scale=%s extent=%s mat=%s" % (p, a.get_actor_label(), a.get_actor_scale3d(), b[1], [x.get_path_name() for x in c.get_materials()]))

out.append("\n== MESH USE (owner, mesh, count) ==")
for (owner, p), n in sorted(counts.items(), key=lambda kv: -kv[1]):
    out.append("%-16s %6d  %s" % (owner, n, p))

def params(path):
    m = unreal.load_asset(path)
    if not m:
        return "%s: NOT FOUND" % path
    base = m
    try:
        return "%s\n   textures=%s\n   vectors=%s\n   scalars=%s" % (path, mel.get_texture_parameter_names(base), mel.get_vector_parameter_names(base), mel.get_scalar_parameter_names(base))
    except Exception as e:
        return "%s: %s" % (path, e)

out.append("\n== MATERIAL PARAMETERS ==")
for p in ["/Game/Brushify/Materials/Sky/M_SkyHDR", "/Game/Brushify/Materials/Sky/MI_SkyHDR_Inst",
          "/Game/KiteDemo/Environments/Foliage/Grass/FieldGrass/M_FieldGrass_Inst_01",
          "/Game/KiteDemo/Environments/Foliage/Grass/FieldGrass/M_FieldGrass_01"]:
    out.append(params(p))

ar = unreal.AssetRegistryHelpers.get_asset_registry()
out.append("\n== EUROPEAN BEECH / OTHER TREES ==")
for d in ["/Game/EuropeanBeech", "/Game/KiteDemo/Environments/Trees"]:
    for ad in ar.get_assets_by_path(d, True):
        if str(ad.asset_class_path.asset_name) == "StaticMesh":
            out.append(str(ad.package_name))

path = unreal.Paths.project_saved_dir() + "look_inventory.txt"
with open(path, "w") as f:
    f.write("\n".join(out))
unreal.log("LOOK INVENTORY written to " + path)
