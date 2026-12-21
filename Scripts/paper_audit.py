# =====================================================================================
#  paper_audit.py  -  finds every "paper" rock/cliff/cave mesh in the project
#  Run in the editor's Python box. By default it only REPORTS (Saved/paper_audit.txt).
# =====================================================================================
#  "PAPER" = not solid all round: a scanned cliff face with no back, a flat card, or any
#  shell with holes. Grey's rule (20 Dec 2026): none of those may be used.
#  The test: in a closed solid every edge is shared by exactly two faces. If more than a
#  tiny fraction of edges belong to only one face, the mesh has open holes = paper.
#  Flat slabs (one side under 5% of the longest) also count as paper.
#
#  QUARANTINE (off by default): set QUARANTINE = True below to MOVE every paper mesh into
#  /Game/_Quarantine_PaperMeshes. Moving is reversible (move them back); Unreal fixes the
#  references. Deleting for good is a separate step Grey does herself after checking.
# =====================================================================================
import unreal

QUARANTINE = False
ROCKY = ("rock", "cliff", "stone", "boulder", "cave", "crag", "stalag", "slab", "mountain", "island",
         "scree", "megascans", "fab/", "root", "ruin", "column", "wall", "arch")
SKIP = ("fern", "foliage", "grass", "flower", "leaf", "leaves", "tree", "beech", "bush", "vine", "ivy",
        "cloud", "butterfly", "/engine/", "debris", "_lod", "sky")

ar = unreal.AssetRegistryHelpers.get_asset_registry()
asub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
out = []

def open_ratio(mesh):
    try:
        md = mesh.get_static_mesh_description(0)
        n = md.get_edge_count()
        if n <= 0:
            return None
        step = max(1, n // 20000)
        bnd = cnt = 0
        for i in range(0, n, step):
            try:
                e = unreal.EdgeID(i)
            except Exception:
                e = unreal.EdgeID(id_value=i)
            if not md.is_edge_valid(e):
                continue
            cnt += 1
            if md.get_num_edge_connected_polygons(e) < 2:
                bnd += 1
        return bnd / float(max(cnt, 1))
    except Exception:
        return None

# what the open level and the endless spawner actually use
used = {}
for a in asub.get_all_level_actors():
    for c in a.get_components_by_class(unreal.StaticMeshComponent):
        m = c.get_editor_property("static_mesh")
        if m:
            p = m.get_path_name().split(".")[0]
            used[p] = used.get(p, 0) + (c.get_instance_count() if isinstance(c, unreal.InstancedStaticMeshComponent) else 1)
try:
    cdo = unreal.get_default_object(unreal.GREndlessSpawner)
    for prop in ("cave_meshes", "rock_meshes", "root_meshes", "ruin_meshes"):
        for sp in cdo.get_editor_property(prop):
            used.setdefault(str(sp).split(".")[0].replace("'", ""), 0)
except Exception as e:
    out.append("(endless spawner lists not read: %s)" % e)

paper, solid, unknown = [], [], []
for ad in ar.get_assets_by_path("/Game", True):
    if str(ad.asset_class_path.asset_name) != "StaticMesh":
        continue
    path = str(ad.package_name)
    low = path.lower()
    if any(k in low for k in SKIP) or not any(k in low for k in ROCKY):
        continue
    if "/_quarantine" in low:
        continue
    mesh = unreal.load_asset(path)
    if not mesh:
        continue
    bb = mesh.get_bounding_box()
    ext = sorted([abs(bb.max.x - bb.min.x), abs(bb.max.y - bb.min.y), abs(bb.max.z - bb.min.z)])
    slab = ext[2] > 100 and ext[0] / max(ext[2], 1) < 0.05
    ratio = open_ratio(mesh)
    tag = "USED x%d" % used[path] if path in used else ""
    line = "%-90s open=%s %s %s" % (path, "?" if ratio is None else "%.4f" % ratio, "SLAB" if slab else "", tag)
    if slab or (ratio is not None and ratio > 0.002):
        paper.append(line)
    elif ratio is None:
        unknown.append(line)
    else:
        solid.append(line)

out.append("== PAPER (%d) - open shells / flat slabs ==" % len(paper))
out += sorted(paper, key=lambda l: ("USED" not in l, l))
out.append("\n== SOLID (%d) ==" % len(solid))
out += sorted(solid)
out.append("\n== COULD NOT TEST (%d) ==" % len(unknown))
out += sorted(unknown)

if QUARANTINE:
    moved = 0
    for line in paper:
        p = line.split()[0]
        name = p.split("/")[-1]
        if unreal.EditorAssetLibrary.rename_asset(p, "/Game/_Quarantine_PaperMeshes/" + name):
            moved += 1
    out.append("\nQUARANTINED %d paper meshes into /Game/_Quarantine_PaperMeshes" % moved)

path = unreal.Paths.project_saved_dir() + "paper_audit.txt"
with open(path, "w") as f:
    f.write("\n".join(out))
unreal.log("PAPER AUDIT: %d paper, %d solid, %d untested -> %s" % (len(paper), len(solid), len(unknown), path))
