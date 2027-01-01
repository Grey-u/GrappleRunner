# =====================================================================================
#  make_cook_list.py  -  tells the standalone game which models, sounds and effects to include (1 Jan 2027)
# =====================================================================================
#  Run by Scripts/Night_Run.bat, without opening the editor. It reads Saved/Tests/loaded.txt (what the game really loaded
#  while it was testing itself) and Scripts/cook_extra.txt (names found in the code), and saves one small file that points at
#  all of them: Content/GrappleRunner/CookList/DA_CookList. See GRCookList.h for why it's needed.
# =====================================================================================
import unreal, os, traceback
P = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()); out = open(P + "Saved/Tests/cook_list.txt", "w")
try:
    names = set()
    for f in ("Saved/Tests/loaded.txt", "Scripts/cook_extra.txt"):
        if os.path.exists(P + f): names |= {l.strip().split(".")[0] for l in open(P + f, encoding="utf-8-sig", errors="ignore") if l.strip().startswith("/Game/")}
    eal = unreal.EditorAssetLibrary; things = []; missing = []
    for n in sorted(names):
        if "/ThirdParty/" in n or "/FirstPersonRifleAnimations/" in n: continue      # the old rifles are not part of the game any more
        if "/GrappleRunner/Avatar" in n or "/Maps/" in n or n.endswith("/") or "/CookList/" in n: continue      # the avatar is another job, still being made
        a = eal.load_asset(n) if eal.does_asset_exist(n) else None
        if isinstance(a, unreal.AnimBlueprint): things.append(a.generated_class())      # what moves the rifle's arms. The game only needs the finished class, not the drawing of it
        elif a and not isinstance(a, (unreal.World, unreal.Blueprint)): things.append(a)
        elif not a: missing.append(n)
    d = "/Game/GrappleRunner/CookList/DA_CookList"
    asset = eal.load_asset(d) if eal.does_asset_exist(d) else None
    if not asset:
        fac = unreal.DataAssetFactory(); fac.set_editor_property("data_asset_class", unreal.GRCookList)
        asset = unreal.AssetToolsHelpers.get_asset_tools().create_asset("DA_CookList", "/Game/GrappleRunner/CookList", unreal.GRCookList, fac)
    asset.set_editor_property("things", things); eal.save_loaded_asset(asset, False)
    out.write("%d things listed\nnot found:\n%s\nDONE\n" % (len(things), "\n".join(missing)))
except Exception: out.write(traceback.format_exc())
out.close()
