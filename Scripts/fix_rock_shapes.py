# =====================================================================================
#  fix_rock_shapes.py  -  what you can touch now matches what you can see
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/fix_rock_shapes.py").read())
# =====================================================================================
#  WHY: for drawing, Unreal uses the full rock. For touching (hooks, feet, planting grass) it uses a
#  simplified copy, and by default that copy is very rough. So grass grew on thin air at the edges
#  and hooks could stick just off the stone. This asks for a much closer copy.
#  It also makes the meadow grass a little greener.
# =====================================================================================
import unreal
_o = open(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Saved/showcase/shapes.txt", "w")
_s = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
for _p in unreal.EditorAssetLibrary.list_assets("/Game/GrappleRunner/SolidRocks") + ["/Game/GrappleRunner/Overgrown/SM_GR_Portal", "/Game/GrappleRunner/Overgrown/SM_GR_PortalSteps"]:
    _m = unreal.load_asset(_p)
    if not isinstance(_m, unreal.StaticMesh): continue
    _was = _m.get_num_triangles(0); _n = _m.get_editor_property("nanite_settings")
    for _k, _v in (("fallback_target", getattr(unreal, "NaniteFallbackTarget", None) and unreal.NaniteFallbackTarget.PERCENT_TRIANGLES), ("fallback_percent_triangles", .08 if "Cave_" in _p or "Portal" in _p else 1.0), ("fallback_relative_error", 0.0)):
        try: _v is not None and _n.set_editor_property(_k, _v)
        except Exception as e: _o.write("skip %s: %s\n" % (_k, str(e)[:100]))
    if _s: _s.set_nanite_settings(_m, _n, True)
    else: _m.set_editor_property("nanite_settings", _n)
    unreal.EditorAssetLibrary.save_loaded_asset(_m); _o.write("%s: %d -> %d triangles to touch\n" % (_m.get_name(), _was, _m.get_num_triangles(0))); _o.flush()
_g = unreal.load_asset("/Game/GrappleRunner/Look/MI_GR_FieldGrass_Lush")
if _g:
    for _k, _c in (("GrassTipColor", (.050, .118, .022)), ("GrassDeadColor", (.034, .078, .016)), ("SubsurfaceColorTint", (.045, .105, .018)), ("SSS", (.030, .080, .012))): unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(_g, _k, unreal.LinearColor(*_c, 1))
    unreal.MaterialEditingLibrary.update_material_instance(_g); unreal.EditorAssetLibrary.save_loaded_asset(_g)
_o.write("grass %s\nDONE\n" % bool(_g)); _o.close()
