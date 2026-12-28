# make_grass_green.py - makes and SAVES the green meadow grass the game looks for (it was only ever kept in memory, so it was lost each time Unreal closed)
import unreal
_l = unreal.MaterialEditingLibrary; _d = "/Game/GrappleRunner/Look"; _n = "MI_GR_FieldGrass_Lush"; _e = unreal.EditorAssetLibrary
_g = unreal.load_asset(_d + "/" + _n) if _e.does_asset_exist(_d + "/" + _n) else unreal.AssetToolsHelpers.get_asset_tools().create_asset(_n, _d, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
_l.set_material_instance_parent(_g, unreal.load_asset("/Game/KiteDemo/Environments/Foliage/Grass/FieldGrass/M_FieldGrass_Inst_01"))
for _k, _c in (("GrassTipColor", (.058, .118, .026)), ("GrassDeadColor", (.038, .078, .018)), ("SubsurfaceColorTint", (.050, .105, .020)), ("SSS", (.034, .080, .014)), ("SSS_Bottom", (.016, .034, .008))): _l.set_material_instance_vector_parameter_value(_g, _k, unreal.LinearColor(*_c, 1))
for _k, _v in (("SpecularAmount", .15), ("Roughness", .85)): _l.set_material_instance_scalar_parameter_value(_g, _k, _v)
_l.update_material_instance(_g); _e.save_loaded_asset(_g); open(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Saved/showcase/grass.txt", "w").write("saved %s" % _e.does_asset_exist(_d + "/" + _n))
