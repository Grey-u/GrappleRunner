# prepare_jan1.py - run without opening the editor (Tools/0j_Prepare.bat), 1 Jan 2027
#  1. brings in the Shard (the stone bird that flies at you), nothing else
#  2. checks again which files on the "unused" list nothing in the project needs, and writes Saved/_claude/to_move.json. Moves nothing.
import unreal, os, json, re, glob, traceback
P = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()); out = open(P + "Saved/Tests/prepare.txt", "w")
def say(*a): out.write(" ".join(str(x) for x in a) + "\n"); out.flush()
try:
    code = open(P + "Scripts/import_plants_enemies.py", encoding="utf-8").read()
    exec(code[:code.index('PL, EN = "/Game/')], globals())          # only its tools
    EN = "/Game/GrappleRunner/Enemies"
    if not unreal.EditorAssetLibrary.does_asset_exist(EN + "/Shards/SK_Shard"):
        moving(SRC + "Shards/SK_Shard.fbx", EN + "/Shards", "SK_Shard", painted(SRC + "Shards/", EN + "/Shards", "Shard", bones=True))
        unreal.EditorAssetLibrary.save_directory(EN + "/Shards")
    say("SHARD", unreal.EditorAssetLibrary.list_assets(EN + "/Shards"))
except Exception: say("IMPORT FAILED", traceback.format_exc())
try:
    ar = unreal.AssetRegistryHelpers.get_asset_registry(); ar.search_all_assets(True)
    U = set(json.load(open(P + "Saved/_claude/unused_assets.json")))
    OK = ("KiteDemo", "Brushify", "EuropeanBeech", "InfinityBladeGrassLands", "PN_Fern", "PN_Pandanus", "PN_Banana", "MayuOrbs", "Free_Spells", "ArtOfShader", "StyleHex_Studio")   # NOT ParagonProps: the Bright Wall needs it
    M = {a for a in U if a.split("/")[2] in OK}
    # anything named in the code or the scripts stays, even if no level points at it
    named = set()
    for f in glob.glob(P + "Source/**/*.*", recursive=True) + glob.glob(P + "Scripts/*.*") + glob.glob(P + "Config/*.ini"):
        try: named |= set(re.findall(r"/Game/[A-Za-z0-9_/\-]+", open(f, encoding="utf-8", errors="ignore").read()))
        except Exception: pass
    keep = {a for a in M if a in named}; M -= keep
    opt = unreal.AssetRegistryDependencyOptions(include_soft_package_references=True, include_hard_package_references=True, include_searchable_names=False, include_soft_management_references=False, include_hard_management_references=False)
    refs = {a: [str(r) for r in (ar.get_referencers(a, opt) or [])] for a in M}
    while True:                                                        # a file stays if anything outside the list uses it
        bad = {a for a in M if any(r not in M and r != a and r.startswith("/Game/") for r in refs[a])}
        if not bad: break
        M -= bad; keep |= bad
    say("KEEP AFTER ALL", len(keep), sorted(keep)[:40]); say("MOVE", len(M)); json.dump(sorted(M), open(P + "Saved/_claude/to_move.json", "w"))
except Exception: say("CHECK FAILED", traceback.format_exc())
say("DONE"); out.close()
