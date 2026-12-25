"""
gearskin.py  -  the surfaces of the hip gear
================================================================================
Each material is a recipe: a base colour, how rough and how metallic it is, then what use has
done to it: corners rubbed bright, dirt in the corners, soft smudges, fine scratches.
Colour rule: no orange anywhere (only gas pick-ups may be orange).
"""
import bpy

def surface(name, colour, metal, rough, crease=0, brushed=0, wear=None, wear_r=.0010, wear_rough=.28, grime=(.012, .010, .008), grime_amt=.75, spread=.10,
            grain=600, bump=.05, bump_mm=.15, scratch=.35, mottling=.25, chips=None, glow=None, braid=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; N, L = t.nodes, t.links; p = N["Principled BSDF"]
    def node(kind, **kw):
        n = N.new(kind)
        for k, v in kw.items(): setattr(n, k, v)
        return n
    def math_(op, a, b, clamp=False):
        n = node("ShaderNodeMath", operation=op, use_clamp=clamp)
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L.new(v, n.inputs[i])
        return n.outputs[0]
    def remap(v, a, b, c=0., d=1.):
        n = node("ShaderNodeMapRange"); L.new(v, n.inputs[0])
        for i, x in enumerate((a, b, c, d)): n.inputs[i + 1].default_value = x
        return n.outputs[0]
    def mix(f, a, b):
        n = node("ShaderNodeMix", data_type="RGBA"); L.new(f, n.inputs[0])
        for i, v in ((6, a), (7, b)):
            if isinstance(v, tuple): n.inputs[i].default_value = (*v, 1)
            else: L.new(v, n.inputs[i])
        return n.outputs[2]
    co = node("ShaderNodeTexCoord").outputs["Object"]
    def noise(scale, detail=4, stretch=None):
        n = node("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = detail; src = co
        if stretch:
            q = node("ShaderNodeMapping"); q.inputs["Scale"].default_value = stretch; q.inputs["Rotation"].default_value = (.5, .7, .3); L.new(co, q.inputs[0]); src = q.outputs[0]
        L.new(src, n.inputs["Vector"]); return n.outputs[0]
    p.inputs["Metallic"].default_value = metal
    if glow:
        p.inputs["Base Color"].default_value = (.02, .025, .02, 1); p.inputs["Roughness"].default_value = .15
        p.inputs["Emission Color"].default_value = (*glow, 1); p.inputs["Emission Strength"].default_value = .55; return m
    broad, mid, fine = noise(22, 5), noise(110, 5), noise(grain, 3)
    col = mix(remap(broad, .3, .7), tuple(c * (1 - mottling) for c in colour), tuple(min(1, c * (1 + mottling)) for c in colour))
    r = math_("ADD", math_("MULTIPLY", broad, .6), math_("MULTIPLY", mid, .4)); r = remap(r, .35, .65, rough - spread, rough + spread)
    if brushed:                                         # the faint parallel lines a grinding belt leaves
        q = noise(14, 3, (1.5, 46, 46)); r = math_("ADD", r, math_("MULTIPLY", remap(q, .3, .7, -1, 1), brushed))
    if scratch:                                         # long thin scratches, two directions
        s = math_("MAXIMUM", remap(noise(60, 2, (40, 1, 40)), .66, .72), remap(noise(60, 2, (1, 45, 30)), .68, .74))
        s = math_("MULTIPLY", s, math_("MULTIPLY", remap(broad, .45, .6), scratch)); r = math_("ADD", r, math_("MULTIPLY", s, .22))
    if wear:                                            # corners rubbed back to bare metal
        bv = node("ShaderNodeBevel", samples=6); bv.inputs["Radius"].default_value = wear_r; g = node("ShaderNodeNewGeometry")
        d = node("ShaderNodeVectorMath", operation="DOT_PRODUCT"); L.new(bv.outputs[0], d.inputs[0]); L.new(g.outputs["Normal"], d.inputs[1])
        e = remap(d.outputs["Value"], .996, .93); e = math_("MULTIPLY", e, remap(math_("ADD", math_("MULTIPLY", mid, .5), math_("MULTIPLY", broad, .5)), .43, .56))
        if chips:                                       # paint chips: patches where enamel has gone
            near = node("ShaderNodeBevel", samples=6); near.inputs["Radius"].default_value = .006; d2 = node("ShaderNodeVectorMath", operation="DOT_PRODUCT"); L.new(near.outputs[0], d2.inputs[0]); L.new(g.outputs["Normal"], d2.inputs[1])
            edge = remap(d2.outputs["Value"], .999, .90, 0, .16)      # chips gather near edges, where things get knocked
            c = remap(math_("ADD", math_("ADD", math_("MULTIPLY", noise(190, 7), .75), math_("MULTIPLY", broad, .25)), edge), chips, chips + .010); e = math_("MAXIMUM", e, c)
            L.new(math_("MULTIPLY", e, 1.0, True), p.inputs["Metallic"])
        col = mix(e, col, wear); f = node("ShaderNodeMix", data_type="FLOAT"); L.new(e, f.inputs[0]); L.new(r, f.inputs[2]); f.inputs[3].default_value = wear_rough; r = f.outputs[0]
    if grime_amt:                                       # oil and dust gathered in corners
        ao = node("ShaderNodeAmbientOcclusion", samples=6); ao.inputs["Distance"].default_value = .009
        k = math_("MULTIPLY", remap(ao.outputs["AO"], .72, .30), math_("MULTIPLY", remap(mid, .3, .6, .45, 1), grime_amt)); col = mix(k, col, grime); r = math_("ADD", r, math_("MULTIPLY", k, .25))
    L.new(col, p.inputs["Base Color"]); L.new(math_("MINIMUM", math_("MAXIMUM", r, .08), .95), p.inputs["Roughness"])
    height = math_("ADD", math_("MULTIPLY", fine, .6), math_("MULTIPLY", mid, .4))
    if crease:                                          # leather: a pebbled skin with worn, darker creases
        v = node("ShaderNodeTexVoronoi", feature="DISTANCE_TO_EDGE"); v.inputs["Scale"].default_value = 520; L.new(co, v.inputs["Vector"]); cell = remap(v.outputs["Distance"], 0, .14)
        long = remap(noise(38, 7, (1, 1, 5)), .485, .505); long2 = remap(noise(38, 7, (1, 1, 5)), .505, .525, 1, 0); fold = math_("MULTIPLY", long, long2)
        col = mix(math_("MULTIPLY", fold, .55), col, (.028, .013, .007)); col = mix(math_("MULTIPLY", remap(broad, .52, .72), .7), col, (.045, .022, .012)); L.new(col, p.inputs["Base Color"])
        height = math_("SUBTRACT", math_("ADD", math_("MULTIPLY", cell, .55), math_("MULTIPLY", mid, .5)), math_("MULTIPLY", fold, .8))
    b = node("ShaderNodeBump"); b.inputs["Strength"].default_value = bump; b.inputs["Distance"].default_value = bump_mm / 1000
    L.new(height, b.inputs["Height"]); L.new(b.outputs[0], p.inputs["Normal"]); return m

def make():
    return {
        "steel": surface("steel", (.33, .335, .34), 1, .33, brushed=.035, wear=(.70, .70, .69), wear_rough=.20, spread=.045, bump=.10, mottling=.12),
        "black": surface("black", (.045, .047, .052), 1, .42, wear=(.40, .40, .41), wear_rough=.27, spread=.10, bump=.30, bump_mm=.12, grain=900),
        "brass": surface("brass", (.52, .36, .155), 1, .32, wear=(.86, .69, .38), wear_rough=.18, grime=(.03, .022, .012), spread=.10, bump=.10),
        "leather": surface("leather", (.105, .050, .025), 0, .56, crease=1, wear=(.26, .155, .088), wear_r=.003, wear_rough=.44, spread=.13, grain=420, bump=.75, bump_mm=.5, mottling=.35),
        "thread": surface("thread", (.42, .34, .23), 0, .8, grime_amt=.5, scratch=0),
        "enamel": surface("enamel", (.60, .555, .44), 0, .30, wear=(.36, .355, .35), wear_r=.0016, wear_rough=.36, chips=.665, spread=.09, mottling=.08, grime=(.06, .042, .025), bump=.10),
        "ivory": surface("ivory", (.74, .69, .56), 0, .35, grime_amt=.4, scratch=0),
        "cable": surface("cable", (.33, .335, .34), 1, .38, wear=(.62, .62, .61), wear_rough=.25, spread=.08, bump=.5, bump_mm=.3, grain=1400, scratch=0),
        "hose": surface("hose", (.030, .031, .033), .0, .62, wear=(.085, .085, .087), wear_rough=.5, spread=.08, grain=1500, bump=.6, bump_mm=.3, scratch=0),
        "cells": surface("cells", (0, 0, 0), 0, .2, glow=(.62, .95, .80)),
    }
