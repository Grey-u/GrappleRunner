"""
sunlance_skin.py  -  the surfaces of the Sunlance: black armour worn to bare metal at the edges, gunmetal, rubber, bronze, solar ink, light
"""
import bpy
from gearskin import surface
def skins():
    out = {}
    # black with a little blue in it. The paint is rubbed off on the corners and chipped near them
    out["armour"] = surface("armour", (.0075, .0090, .0125), 0., .36, wear=(.34, .36, .39), wear_r=.0016, wear_rough=.30, grain=900, bump=.10, scratch=.55, mottling=.35, chips=.675)
    out["dark"] = surface("dark", (.016, .018, .022), .6, .50, wear=(.20, .21, .23), wear_r=.0008, grain=900, bump=.05, mottling=.3)
    out["steel"] = surface("steel", (.16, .17, .19), 1., .36, brushed=.10, wear=(.50, .52, .55), wear_r=.0008, grain=700, bump=.04, mottling=.3)
    out["bronze"] = surface("bronze", (.36, .19, .075), 1., .34, brushed=.06, wear=(.72, .46, .22), wear_r=.0008, grain=700, bump=.04, mottling=.3)
    # clean satin blue-grey, graphite for what you touch, and near-black for what sits behind
    out["plate"] = surface("plate", (.74, .755, .78), 0., .34, wear=(.34, .36, .40), wear_r=.0006, wear_rough=.34, grain=1300, bump=.05, scratch=.12, mottling=.05, grime=(.10, .11, .13), grime_amt=.45, spread=.05)      # white ceramic (Grey, 1 Jan)
    out["light"] = surface("light", (.030, .033, .040), .15, .46, wear=(.12, .13, .15), wear_r=.0007, grain=1300, bump=.06, scratch=.15, mottling=.1, grime_amt=.4, spread=.05)      # graphite, for what you touch
    out["inner"] = surface("inner", (.012, .013, .017), .5, .46, wear=(.07, .075, .085), wear_r=.0006, grain=1000, bump=.04, scratch=.1, mottling=.15, spread=.05)
    out["rubber"] = surface("rubber", (.018, .018, .020), 0., .72, grain=1400, bump=.35, scratch=0, mottling=.3)
    # ---- solar ink: nearly black, each cell a slightly different blue, hair-thin silver lines. The edges are where it glows
    m = out["ink"] = bpy.data.materials.new("ink"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    def nd(k, **kw):
        n = N.new("ShaderNode" + k)
        for a, v in kw.items(): setattr(n, a, v)
        return n
    def M(op, a, b=0.):
        n = nd("Math", operation=op)
        for s, v in zip(n.inputs, (a, b)):
            if isinstance(v, (int, float)): s.default_value = v
            else: L.new(v, s)
        return n.outputs[0]
    def R(v, *r):
        n = nd("MapRange"); L.new(v, n.inputs[0])
        for s, x in zip(n.inputs[1:], r): s.default_value = x
        return n.outputs[0]
    def mix(f, a, b):
        n = nd("Mix", data_type="RGBA"); L.new(f, n.inputs[0])
        for i, v in ((6, a), (7, b)):
            if isinstance(v, tuple): n.inputs[i].default_value = (*v, 1)
            else: L.new(v, n.inputs[i])
        return n.outputs[2]
    a = nd("VertexColor", layer_name="Cell"); s = nd("SeparateColor"); L.new(a.outputs[0], s.inputs[0]); shade, mid = s.outputs[0], s.outputs[1]
    q = nd("SeparateXYZ"); L.new(nd("TexCoord").outputs["Object"], q.inputs[0]); line = M("ABSOLUTE", M("SUBTRACT", M("FRACT", M("MULTIPLY", M("ADD", q.outputs[2], M("MULTIPLY", q.outputs[0], .25)), 760.)), .5)); bus = M("MULTIPLY", R(line, .10, .05, 0, 1), R(mid, .15, .35, 0, 1))
    col = mix(shade, (.004, .010, .040), (.008, .035, .105)); col = mix(M("MULTIPLY", bus, .55), col, (.30, .36, .42)); L.new(col, p.inputs["Base Color"]); L.new(R(shade, 0, 1, .10, .22), p.inputs["Roughness"]); p.inputs["Metallic"].default_value = .3
    g = nd("Math", operation="ADD"); g.name = "GlowOut"; L.new(M("MULTIPLY", R(mid, .26, .02, 0, 1), M("ADD", .30, M("MULTIPLY", shade, .7))), g.inputs[0]); g.inputs[1].default_value = 0.
    L.new(g.outputs[0], p.inputs["Emission Strength"]); p.inputs["Emission Color"].default_value = (.02, .25, 1, 1)
    m = out["glow"] = bpy.data.materials.new("glow"); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]; p.inputs["Base Color"].default_value = (.01, .05, .15, 1); p.inputs["Emission Color"].default_value = (.015, .20, 1, 1); p.inputs["Emission Strength"].default_value = 6
    return out
