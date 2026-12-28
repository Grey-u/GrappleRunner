# =====================================================================================
#  fix_materials.py  -  puts the right material back on every model of ours
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/fix_materials.py").read())
# =====================================================================================
#  WHY: Unreal 5.8's importer left our models on its grey grid placeholder, and the old scripts
#  changed a COPY of the material list, so nothing stuck. This sets each slot directly, saves it,
#  then reads it back. The result is in Saved/showcase/materials.txt.
# =====================================================================================
import unreal
P_ = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()); L_ = open(P_ + "Saved/showcase/materials.txt", "w"); E_ = unreal.EditorAssetLibrary
S_, O_, H_ = "/Game/GrappleRunner/SolidRocks/", "/Game/GrappleRunner/Overgrown/", "/Game/GrappleRunner/Halfsong/"
U_ = dict(TowerRoots="MI_GR_GiantRoot", TowerLeaves="M_GR_IvyTower", Portal="MI_GR_OldStone", PortalSteps="MI_GR_OldStone", PortalGlyphs="M_GR_Signs", PortalRoots="MI_GR_PortalRoot", PortalLeaves="M_GR_Ivy")
def grid(m): return (not m) or "WorldGrid" in m.get_path_name() or "DefaultMaterial" in m.get_path_name()
for path in E_.list_assets("/Game/GrappleRunner", recursive=True):
    n = path.split("/")[-1].split(".")[0]
    if not n.startswith(("SM_", "SK_")): continue
    a = unreal.load_asset(path)
    if isinstance(a, unreal.StaticMesh):
        bad = [i for i in range(len(a.static_materials)) if grid(a.get_material(i))]; want = None
        if path.startswith(S_): want = S_ + ("MI_GR_SolidRock_Bark" if "Roots" in n else "MI_GR_SolidRock_Mountain" if "Crag" in n else "MI_GR_SolidRock_Cliff")
        elif path.startswith(O_): want = O_ + U_.get(n.replace("SM_GR_", ""), "M_GR_Ivy")
        if bad and want:
            for i in bad: a.set_material(i, unreal.load_asset(want))
            E_.save_loaded_asset(a)
        L_.write("%s  %s\n" % (n, "was grid, now " + str(a.get_material(0).get_name()) if bad and want else ("STILL GRID" if bad else "ok")))
    elif isinstance(a, unreal.SkeletalMesh):
        ms = list(a.get_editor_property("materials")); new = []; ch = 0; f = path.rsplit("/", 1)[0] + "/"
        for s in ms:
            sn, m = str(s.get_editor_property("material_slot_name")), s.get_editor_property("material_interface")
            if grid(m):
                base = n.replace("SK_GR_", "").replace("SK_", ""); tries = [f + sn, f + "M_" + base + ("_Core" if "Core" in sn else "_Eye" if "Eye" in sn else ""), f + "M_" + base, f + "M_" + n + ("_Core" if "Core" in sn else "_Eye" if "Eye" in sn else ""), f + "M_" + n]
                hit = next((t for t in tries if E_.does_asset_exist(t)), None)
                if hit: s = unreal.SkeletalMaterial(material_interface=unreal.load_asset(hit), material_slot_name=sn); ch += 1
                else: L_.write("%s: slot %s has nothing to use\n" % (n, sn))
            new.append(s)
        if ch: a.set_editor_property("materials", new); E_.save_loaded_asset(a)
        L_.write("%s  %d fixed: %s\n" % (n, ch, [s.get_editor_property("material_interface").get_name() if s.get_editor_property("material_interface") else None for s in a.get_editor_property("materials")]))
L_.write("DONE\n"); L_.close(); unreal.log("MATERIALS DONE")
