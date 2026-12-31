"""Bug creatures for the cooties story (2026-11-19): chunky Roblox-style bugs built from bevelled parts.

Styles (all face +y at yaw 0, base at z = 0, kid-sized so `scale` sets the size the same way turkeys do):
  beetle      a kid turned into a beetle: green shell, big cartoon eyes      ("beetle:#ef4444" adds a cap in that colour)
  ladybug     red shell with black dots                                       ("ladybug:sash" adds the mayor's sash)
  firefly     dark body, glowing yellow tail, flapping wings (fly it with "z")
  cootie      the small cootie bug that spreads it (green, big eyes); scale 0.3-0.5 for swarms
  queen       the Cootie Queen: crowned, angry face, purple-spotted, big wings; use scale 3.5-4.5
  dog         a friendly brown dog with floppy ears and a red collar (scale 0.8)
  cat         an orange tabby cat, pointy ears, green eyes, tail up (scale 0.6-0.8); "cat:sash" adds the
              mayor's sash, "cat:crown" a gold crown, "cat:sash:crown" both
  bogeyman    tall shadowy bogeyman: glowing yellow eyes, toothy grin, long claws ("bogeyman:reach" arms
              forward); about 6.5 tall at scale 1
  snowman     a kid turned into a snowman: three blocky snowballs, stick arms, coal eyes wide with fright, carrot
              nose ("snowman:#3b82f6" = that scarf colour, the kid's own; default red); about 5.4 tall at scale 1
  shadow      a kid's shadow come to life: solid black blocky kid with glowing white eyes and swinging legs
              ("shadow:girl" adds pigtails); about 5.2 tall at scale 1, same as the kids
  seal        a friendly grey seal sitting up; its front flippers clap when the plan gives "clap": [["w2", "w9"]]
              ("seal:ball" balances a red ball on its nose); about 4 tall at scale 1
  nose        a kid's nose that grows when they lie (2026-12-30): a long rounded nose, base at the origin, pointing
              +y ("nose:#8d5524" = skin colour). Put it on the kid's face, ~4.3 up (z_keys), a little in front of
              them, then grow it with "scale_keys" (about 0.3 = a normal nose, 3+ = a huge one)
  gatekeeper  the maze's stone giant ("gatekeeper[:reach|:wide][:red]"); use scale 3.5-4.5

Wing pivots are empties named "bugwing_L/R"; sets.prop() keyframes their flap along the prop's path.
Used through the turkey/creature system: plan beat "turkeys": [{"id": "q", "style": "queen", "scale": 4, ...}].
"""
import math

import proplib

STYLES = ("beetle", "ladybug", "firefly", "cootie", "queen", "dog", "cat", "gatekeeper", "bogeyman", "snowman",
          "shadow", "seal", "nose")


def _eyes(k, x0, y, z, r=0.32, angry=False):
    for sx in (-1, 1):
        k.sphere(r, (sx * x0, y, z), "#ffffff", scale=(1, 0.55, 1.15), rough=0.3)
        k.sphere(r * 0.48, (sx * x0 * 0.92, y + r * 0.42, z - r * 0.15), "#111111", scale=(1, 0.5, 1), rough=0.2)
        k.sphere(r * 0.14, (sx * x0 * 0.86, y + r * 0.62, z), "#ffffff", rough=0.2)           # catch-light
        if angry:
            k.box((r * 2.2, 0.18, 0.2), (sx * x0, y + 0.05, z + r * 1.25), "#111111", rot=(0, sx * 22, 0), bevel=0.05)


def _legs(k, color, n=3, half_w=1.1, ys=(0.9, 0.0, -0.9), z=0.75, thick=0.22, reach=0.9):
    for sx in (-1, 1):
        for y in ys[:n]:
            k.box((reach, thick, thick), (sx * (half_w + reach / 2 - 0.1), y, z), color, rot=(0, sx * -20, 0), bevel=0.06)
            k.box((thick, thick, z + 0.1), (sx * (half_w + reach - 0.15), y, (z + 0.1) / 2), color, bevel=0.06)


def _antennae(k, x0, y, z, color, tip, length=1.1):
    for sx in (-1, 1):
        k.box((0.1, 0.1, length), (sx * x0, y + 0.25, z + length / 2), color, rot=(-25, sx * 20, 0), bevel=0.03)
        k.sphere(0.16, (sx * (x0 + 0.2), y + 0.55, z + length * 0.95), tip)


def _wings(k, x0, y, z, L, W, color="#dff6ff", emit=0.35, tilt=20):
    """Two wing pivots (bugwing_L / bugwing_R) at the back; each holds a translucent-looking pane + a vein."""
    import bpy
    for sx, nm in ((-1, "L"), (1, "R")):
        piv = bpy.data.objects.new("bugwing_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * x0, y, z)
        piv["side"] = sx
        w = k.sphere(1.0, (0, 0, 0), color, scale=(L / 2, W / 2, 0.05), emit=emit, rough=0.2)   # oval wing
        v = k.box((L * 0.85, 0.08, 0.07), (0, 0, 0), "#7dd3fc", bevel=0.02)                     # vein
        for o in (w, v):
            o.parent = piv
            o.location = (sx * L / 2, -W * 0.3, 0.0 if o is w else 0.05)
            o.rotation_euler = (0, 0, math.radians(sx * -tilt))


def beetle(k, cap=None, shell="#2fa84f", dots=None):
    dark = "#14532d" if not dots else "#111111"
    k.box((2.3, 3.0, 0.6), (0, -0.1, 0.75), "#1f2937", bevel=0.2)                          # belly
    k.sphere(1.45, (0, -0.25, 1.35), shell, scale=(0.95, 1.2, 0.62), rough=0.25)           # shell
    k.box((0.09, 3.2, 0.12), (0, -0.25, 2.25), dark, rot=(0, 0, 0), bevel=0.02)             # wing-case split
    if dots:
        for (x, y) in ((-0.7, 0.4), (0.7, 0.4), (-0.85, -0.7), (0.85, -0.7), (-0.4, -1.5), (0.4, -1.5), (0, 0.9)):
            k.sphere(0.28, (x, y - 0.25, 2.0 - 0.15 * abs(x)), "#111111", scale=(1, 1, 0.45), rough=0.3)
    k.box((1.5, 1.2, 1.15), (0, 1.7, 1.3), "#1f2937", bevel=0.3)                            # head
    _eyes(k, 0.42, 2.25, 1.55, r=0.3)
    k.box((0.5, 0.1, 0.12), (0, 2.32, 0.95), "#111111", bevel=0.03)                         # mouth
    _antennae(k, 0.35, 1.9, 1.85, "#111111", "#111111")
    _legs(k, "#111111", half_w=1.0, ys=(0.8, -0.1, -1.0), z=0.7)
    if cap:                                                                                 # the kid's cap
        k.box((1.3, 1.2, 0.45), (0, 1.65, 2.05), cap, bevel=0.15)
        k.box((1.2, 0.8, 0.12), (0, 2.4, 1.86), cap, bevel=0.04)


def ladybug(k, sash=False):
    beetle(k, shell="#e11d2e", dots=True)
    if sash:
        k.box((0.35, 0.12, 2.6), (0, 0.5, 1.75), "#facc15", rot=(55, 0, 90), bevel=0.04)


def firefly(k):
    k.box((1.3, 1.4, 1.1), (0, 0.4, 1.5), "#3f2a1d", bevel=0.3)                             # thorax
    k.box((1.15, 1.8, 1.0), (0, -1.1, 1.35), "#fde047", emit=3.0, bevel=0.35)               # glowing tail
    k.box((1.1, 1.0, 1.0), (0, 1.5, 1.6), "#1f2937", bevel=0.3)                             # head
    k.box((1.25, 0.5, 0.25), (0, 1.3, 2.15), "#ef4444", bevel=0.08)                         # red head shield
    _eyes(k, 0.32, 2.0, 1.65, r=0.26)
    _antennae(k, 0.25, 1.6, 2.0, "#111111", "#111111", length=1.0)
    _legs(k, "#111111", half_w=0.6, ys=(0.7, 0.2, -0.3), z=0.85, thick=0.16, reach=0.6)
    _wings(k, 0.35, 0.2, 2.1, 2.3, 1.3)


def cootie(k):
    k.sphere(1.0, (0, -0.1, 1.15), "#5fd13f", scale=(1.0, 1.2, 0.85), rough=0.4)            # round body
    for (x, y, z) in ((-0.55, -0.6, 1.7), (0.6, -0.2, 1.8), (0.0, -1.1, 1.3), (0.7, -0.9, 1.1)):
        k.sphere(0.22, (x, y, z), "#3c9a2a", scale=(1, 1, 0.5), rough=0.4)
    k.sphere(0.75, (0, 1.05, 1.4), "#7ee05a", rough=0.4)                                     # head
    _eyes(k, 0.3, 1.62, 1.55, r=0.3)
    k.box((0.45, 0.1, 0.1), (0, 1.78, 1.05), "#14532d", bevel=0.03)
    _antennae(k, 0.3, 1.05, 2.0, "#14532d", "#a3e635", length=0.9)
    _legs(k, "#14532d", half_w=0.85, ys=(0.6, -0.1, -0.8), z=0.6, thick=0.17, reach=0.7)


def queen(k):
    body, spot, dark = "#4fbf35", "#7c3aed", "#14532d"
    k.sphere(1.3, (0, -1.4, 1.5), body, scale=(1.0, 1.35, 0.8), rough=0.35)                 # abdomen
    k.box((2.1, 1.6, 1.6), (0, 0.4, 1.7), body, bevel=0.4)                                   # thorax
    for (x, y, z) in ((-0.7, -1.2, 2.3), (0.75, -1.8, 2.1), (0.1, -2.5, 1.8), (-0.9, -2.2, 1.3), (0.9, -0.7, 2.2)):
        k.sphere(0.3, (x, y, z), spot, scale=(1, 1, 0.5), rough=0.3)
    k.box((2.0, 1.7, 1.7), (0, 1.75, 2.35), "#5fd13f", bevel=0.45)                           # big head
    _eyes(k, 0.48, 2.6, 2.55, r=0.38, angry=True)
    k.box((1.0, 0.12, 0.2), (0, 2.66, 1.85), "#111111", bevel=0.04)                          # frown
    for sx in (-1, 1):                                                                       # mandibles
        k.box((0.25, 0.8, 0.25), (sx * 0.45, 2.75, 1.55), dark, rot=(0, 0, sx * 25), bevel=0.08)
    gold = "#facc15"
    k.box((1.5, 1.2, 0.3), (0, 1.75, 3.35), gold, bevel=0.08)                                # crown band
    for i, x in enumerate((-0.55, 0.0, 0.55)):
        k.cyl(0.22, 0.6, (x, 1.75 + (0.35 if i == 1 else 0.0), 3.75), gold, r2=0.02, sides=4, bevel=0.0)
        k.sphere(0.1, (x, 2.3, 3.4), ("#ef4444", "#3b82f6", "#ef4444")[i])
    _antennae(k, 0.55, 1.75, 3.3, dark, "#a3e635", length=1.3)
    _legs(k, dark, half_w=1.0, ys=(0.9, 0.0, -0.9), z=1.0, thick=0.3, reach=1.2)
    _wings(k, 0.6, -0.2, 2.6, 3.2, 1.8, color="#e9d5ff", emit=0.4, tilt=25)


def dog(k, coat="#c58a50"):
    k.box((1.3, 2.6, 1.2), (0, 0, 1.55), coat, bevel=0.3)                                  # body
    k.box((1.15, 1.1, 1.05), (0, 1.55, 2.35), coat, bevel=0.3)                             # head
    k.box((0.7, 0.7, 0.5), (0, 2.25, 2.15), "#e8c79c", bevel=0.18)                         # snout
    k.sphere(0.16, (0, 2.62, 2.3), "#111111", rough=0.3)                                   # nose
    k.box((0.4, 0.04, 0.12), (0, 2.6, 1.98), "#7f1d1d", bevel=0.03)                        # mouth
    k.box((0.3, 0.15, 0.32), (0, 2.5, 1.8), "#f472b6", bevel=0.08)                         # tongue
    for sx in (-1, 1):
        k.sphere(0.13, (sx * 0.3, 2.1, 2.6), "#111111", rough=0.2)                         # eyes
        k.sphere(0.04, (sx * 0.27, 2.21, 2.65), "#ffffff", rough=0.2)
        k.box((0.3, 0.45, 0.7), (sx * 0.62, 1.4, 2.5), "#7c4a24", rot=(0, sx * -15, 0), bevel=0.1)   # floppy ears
        for y in (0.9, -0.9):
            k.box((0.38, 0.38, 1.0), (sx * 0.4, y, 0.5), coat, bevel=0.1)                  # legs
            k.box((0.42, 0.5, 0.18), (sx * 0.4, y + 0.08, 0.09), "#e8c79c", bevel=0.06)    # paws
    k.box((0.22, 0.9, 0.22), (0, -1.6, 2.2), coat, rot=(-40, 0, 0), bevel=0.08)            # tail
    k.box((1.2, 0.2, 0.25), (0, 1.0, 2.0), "#ef4444", bevel=0.06)                          # collar


def cat(k, sash=False, crown=False):
    coat, stripe, cream = "#f39a2b", "#c2641a", "#fde7c4"
    k.box((1.1, 2.3, 1.05), (0, 0, 1.45), coat, bevel=0.32)                                  # body
    for y in (0.55, -0.15, -0.85):
        k.box((1.14, 0.22, 0.4), (0, y, 1.9), stripe, bevel=0.08)                           # back stripes
    k.box((0.8, 0.9, 0.5), (0, 0.55, 1.05), cream, bevel=0.2)                                # belly
    k.box((1.25, 1.1, 1.05), (0, 1.35, 2.35), coat, bevel=0.32)                             # head
    k.box((0.55, 0.3, 0.35), (0, 1.95, 2.1), cream, bevel=0.12)                             # muzzle
    k.sphere(0.09, (0, 2.12, 2.25), "#f472b6", rough=0.3)                                   # nose
    k.box((0.36, 0.04, 0.08), (0, 2.1, 2.02), "#7c2d12", bevel=0.02)                        # mouth
    for sx in (-1, 1):
        k.sphere(0.17, (sx * 0.32, 1.88, 2.52), "#22c55e", scale=(1, 0.5, 1.15), rough=0.25)    # green eyes
        k.box((0.08, 0.05, 0.26), (sx * 0.32, 1.98, 2.52), "#111111", bevel=0.02)          # slit pupils
        k.sphere(0.04, (sx * 0.28, 1.99, 2.6), "#ffffff", rough=0.2)
        k.cyl(0.28, 0.55, (sx * 0.38, 1.3, 3.05), coat, r2=0.02, sides=4, bevel=0.0)        # pointy ears
        k.cyl(0.14, 0.3, (sx * 0.38, 1.4, 3.0), "#f9a8d4", r2=0.01, sides=4, bevel=0.0)
        for i in range(2):                                                                  # whiskers
            k.box((0.55, 0.03, 0.03), (sx * 0.5, 2.05, 2.12 + i * 0.1), "#ffffff", rot=(0, sx * (8 - 16 * i), 0), bevel=0.0)
        for y in (0.75, -0.75):
            k.box((0.32, 0.32, 0.95), (sx * 0.35, y, 0.48), coat, bevel=0.1)                # legs
            k.box((0.36, 0.42, 0.16), (sx * 0.35, y + 0.06, 0.08), cream, bevel=0.06)       # paws
    k.box((0.24, 0.24, 1.5), (0, -1.25, 2.3), coat, rot=(-20, 0, 0), bevel=0.1)             # tail up
    k.box((0.26, 0.26, 0.45), (0, -1.5, 3.05), stripe, rot=(20, 0, 0), bevel=0.1)            # tail tip
    if sash:
        k.box((1.2, 0.35, 1.15), (0, 0.6, 1.5), "#dc2626", rot=(0, 35, 0), bevel=0.06)      # mayor's sash
        k.box((0.3, 0.38, 0.3), (0.15, 0.82, 1.5), "#facc15", bevel=0.05)                   # gold badge
    if crown:
        gold = "#facc15"
        k.box((0.95, 0.75, 0.25), (0, 1.3, 3.0), gold, bevel=0.04)                           # crown band
        for x in (-0.33, 0.0, 0.33):
            k.cyl(0.14, 0.4, (x, 1.62, 3.3), gold, r2=0.02, sides=4, bevel=0.0)
        k.sphere(0.09, (0, 1.68, 3.05), "#ef4444")


def gatekeeper(k, pose="down", red=False):
    """The maze's Gatekeeper (2026-11-20): a hunched stone giant, mossy, heavy brow, glowing eyes (cyan, or red when
    it hunts), a big nose (it sniffs) and arms so long the fists hang by its ankles. Kid-sized like the other
    creatures: about 7.3 tall at scale 1, so scale 3.5-4.5 makes it 26-33 studs (the maze walls are 36).
    pose: "down" (arms hanging), "reach" (both arms straight forward, hands open), "wide" (arms out to the sides,
    wall to wall). Build variants and swap them with show/hide to change pose or eye colour."""
    import bpy
    st, st2, moss = "#a2a6aa", "#b3b6b8", "#4f9a3f"
    eye = "#ff2a2a" if red else "#5ef2ff"
    dark = eye                                                         # cracks glow with the eyes (reads at night)
    for sx in (-1, 1):                                                                    # legs + feet
        k.box((1.2, 1.3, 2.4), (sx * 0.8, -0.1, 1.3), st, rough=0.9, bevel=0.12)
        k.box((1.5, 1.9, 0.6), (sx * 0.8, 0.15, 0.3), st2, rough=0.9, bevel=0.12)
        k.box((0.7, 0.12, 0.07), (sx * 0.8, 0.56, 1.6), dark, emit=2.5, rough=0.9, bevel=0.0)       # knee crack
    k.box((2.9, 1.5, 0.9), (0, -0.1, 2.9), st2, rough=0.9, bevel=0.15)                   # hips
    k.box((3.8, 2.1, 2.9), (0, 0.1, 4.7), st, rot=(10, 0, 0), rough=0.9, bevel=0.2)       # hunched torso
    k.box((1.6, 0.12, 0.08), (0.6, 1.2, 4.2), dark, rot=(10, 0, 20), emit=2.5, rough=0.9, bevel=0.0)    # cracks
    k.box((0.08, 0.12, 1.0), (-0.9, 1.2, 5.2), dark, rot=(10, 12, 0), emit=2.5, rough=0.9, bevel=0.0)
    for sx in (-1, 1):                                                                    # mossy shoulders
        k.box((1.5, 1.9, 0.5), (sx * 1.6, 0.0, 6.25), moss, rough=0.95, bevel=0.15)
    k.box((2.2, 2.0, 1.8), (0, 0.75, 6.8), st2, rough=0.9, bevel=0.2)                     # head
    k.box((2.4, 0.7, 0.55), (0, 1.75, 7.35), st, rough=0.9, bevel=0.12)                   # heavy brow
    for sx in (-1, 1):
        k.box((0.6, 0.12, 0.3), (sx * 0.5, 1.78, 6.95), eye, emit=9.0, rough=0.4, bevel=0.03)   # glowing eyes
    k.box((0.55, 0.7, 0.75), (0, 1.95, 6.55), st, rough=0.9, bevel=0.12)                  # big nose
    k.box((1.3, 0.12, 0.14), (0, 1.77, 6.0), "#2b2f36", rough=0.9, bevel=0.0)                  # stone mouth slit
    k.box((1.2, 1.4, 0.4), (0.2, 0.6, 7.85), moss, rough=0.95, bevel=0.12)                # moss on its head
    for sx, nm in ((-1, "L"), (1, "R")):                                                  # long arms on pivots
        piv = bpy.data.objects.new("gk_arm_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * 2.35, 0.2, 6.0)
        parts = [k.box((1.1, 1.1, 2.8), (0, 0, -1.4), st, rough=0.9, bevel=0.12),        # upper arm
                 k.box((1.2, 1.2, 2.6), (0, 0.05, -4.0), st2, rough=0.9, bevel=0.12),     # forearm
                 k.box((1.6, 1.4, 1.3), (0, 0.1, -5.9), st, rough=0.9, bevel=0.15),       # big hand
                 k.box((0.35, 0.4, 0.8), (-0.5, 0.55, -6.7), st2, rough=0.9, bevel=0.06),  # fingers
                 k.box((0.35, 0.4, 0.8), (0.0, 0.6, -6.75), st2, rough=0.9, bevel=0.06),
                 k.box((0.35, 0.4, 0.8), (0.5, 0.55, -6.7), st2, rough=0.9, bevel=0.06),
                 k.box((0.6, 0.12, 0.07), (0.1, 0.6, -2.6), dark, emit=2.5, rough=0.9, bevel=0.0)]    # elbow crack
        for o in parts:
            loc = o.location.copy()
            o.parent = piv
            o.location = loc
        if pose == "reach":
            piv.rotation_euler = (math.radians(95), 0, math.radians(sx * 6))
        elif pose == "wide":
            piv.rotation_euler = (math.radians(-15), math.radians(sx * 95), 0)
        else:
            piv.rotation_euler = (math.radians(6), math.radians(sx * 6), 0)


def bogeyman(k, reach=False):
    """The Bogeyman (2026-12-13): tall, thin and hunched, made of shadow (dark purple so it still reads at night),
    with a ragged cloak, messy spiky hair, glowing yellow eyes and a wide grin of white teeth. Long arms with claws
    hang to its knees ("reach" holds them straight forward to grab). Faces +y, about 6.5 tall at scale 1."""
    import bpy
    body, cloak, dark = "#2e2645", "#3b2f5c", "#15111f"
    eye, teeth = "#ffd21f", "#f5f5f4"
    for sx in (-1, 1):                                                                     # thin legs
        k.box((0.5, 0.55, 2.6), (sx * 0.45, 0, 1.3), body, rough=0.9, bevel=0.1)
        k.box((0.7, 1.0, 0.3), (sx * 0.45, 0.2, 0.15), dark, rough=0.9, bevel=0.08)
    k.box((2.2, 1.2, 2.4), (0, 0.15, 3.7), cloak, rot=(12, 0, 0), rough=0.95, bevel=0.15)    # hunched cloak body
    for i, x in enumerate((-0.9, -0.45, 0.0, 0.45, 0.9)):                                  # ragged cloak hem
        k.box((0.42, 1.1, 0.5 + 0.25 * (i % 2)), (x, 0.0, 2.35 - 0.12 * (i % 2)), cloak, rough=0.95, bevel=0.05)
    k.box((1.7, 1.5, 1.5), (0, 0.75, 5.4), body, rough=0.85, bevel=0.2)                    # head
    for i, (x, z, r) in enumerate(((-0.6, 6.25, 25), (-0.2, 6.4, 8), (0.25, 6.35, -10), (0.65, 6.2, -28))):
        k.box((0.35, 0.35, 0.9), (x, 0.7, z), dark, rot=(0, r, 0), rough=0.9, bevel=0.05)    # spiky hair
    for sx in (-1, 1):
        k.box((0.42, 0.1, 0.32), (sx * 0.38, 1.52, 5.65), eye, emit=10.0, rough=0.4, bevel=0.03)   # glowing eyes
    k.box((1.2, 0.1, 0.42), (0, 1.51, 5.0), dark, rough=0.9, bevel=0.03)                   # grin
    for i in range(6):                                                                     # teeth
        k.box((0.13, 0.08, 0.17), (-0.5 + i * 0.2, 1.55, 5.13 if i % 2 else 4.88), teeth, emit=0.6, rough=0.4,
              bevel=0.0)
    for sx, nm in ((-1, "L"), (1, "R")):                                                   # long arms on pivots
        piv = bpy.data.objects.new("bg_arm_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * 1.25, 0.3, 4.7)
        parts = [k.box((0.42, 0.42, 3.4), (0, 0, -1.7), body, rough=0.9, bevel=0.08)]
        for f in (-0.18, 0.0, 0.18):                                                       # claws
            parts.append(k.box((0.09, 0.12, 0.55), (f, 0.1, -3.65), teeth, emit=0.4, rough=0.4, bevel=0.0))
        for o in parts:
            loc = o.location.copy()
            o.parent = piv
            o.location = loc
        if reach:
            piv.rotation_euler = (math.radians(95), 0, math.radians(sx * 8))
        else:
            piv.rotation_euler = (math.radians(8), math.radians(sx * 8), 0)


def snowman(k, scarf="#d8262c"):
    """A kid turned into a snowman (2026-12-23): kid-sized blocky snowballs, a scarf in the kid's colour, stick
    arms raised a little, big round coal eyes (frightened), carrot nose, small open mouth. Faces +y."""
    white, coal, stick, carrot = "#f4f8ff", "#151515", "#6b4226", "#ff7a1a"
    k.box((2.4, 2.4, 2.2), (0, 0, 1.1), white, rough=0.6, bevel=0.25)
    k.box((1.8, 1.8, 1.7), (0, 0, 3.0), white, rough=0.6, bevel=0.22)
    k.box((1.5, 1.5, 1.4), (0, 0, 4.55), white, rough=0.6, bevel=0.2)
    k.box((1.95, 1.95, 0.32), (0, 0, 3.86), scarf, rough=0.7, bevel=0.06)
    k.box((0.45, 0.2, 1.1), (0.55, 0.95, 3.4), scarf, rough=0.7, bevel=0.05, rot=(0, 10, 0))   # scarf tail
    for z in (1.4, 2.6, 3.2):                                                       # coal buttons
        k.box((0.22, 0.12, 0.22), (0, 1.22 if z < 2 else 0.92, z), coal, bevel=0.03)
    for sx in (-1, 1):
        k.box((0.36, 0.1, 0.42), (sx * 0.33, 0.78, 4.8), coal, rough=0.4, bevel=0.06)       # wide eyes
        k.box((0.12, 0.11, 0.12), (sx * 0.33 + 0.06, 0.82, 4.88), white, emit=0.8, bevel=0.0)  # eye shine
        k.box((0.12, 0.12, 1.6), (sx * 1.45, 0, 3.4), stick, rough=0.9, bevel=0.02, rot=(0, sx * -55, 0))
    k.cyl(0.13, 0.75, (0, 1.1, 4.45), carrot, rot=(-90, 0, 0), r2=0.02, sides=8, bevel=0.0)
    k.box((0.36, 0.1, 0.22), (0, 0.78, 4.12), coal, bevel=0.04)                             # little "o" mouth


def _pivot(k, name, loc, side):
    import bpy
    piv = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(piv)
    piv.parent = k.root
    piv.location = loc
    piv["side"] = side
    return piv


def _adopt(piv, parts):
    for o in parts:
        loc = o.location.copy()
        o.parent = piv
        o.location = (loc[0] - piv.location[0], loc[1] - piv.location[1], loc[2] - piv.location[2])


def shadow(k, girl=False):
    """A kid's shadow come to life (2026-12-29): a solid black blocky kid (very dark blue-grey so it still reads
    at night) with two small glowing white eyes. Legs hang on "walkleg_L/R" pivots that swing while it walks.
    Faces +y, about 5.2 tall at scale 1 (kid size)."""
    ink, edge = "#0d0d14", "#1c1b2b"
    for sx, nm in ((-1, "L"), (1, "R")):
        piv = _pivot(k, "walkleg_" + nm, (sx * 0.5, 0, 2.0), sx)
        _adopt(piv, [k.box((0.95, 1.0, 2.0), (sx * 0.5, 0, 1.0), ink, rough=0.95, bevel=0.08)])
    k.box((2.0, 1.0, 2.0), (0, 0, 3.0), ink, rough=0.95, bevel=0.1)                         # torso
    for sx in (-1, 1):
        k.box((0.95, 0.95, 2.0), (sx * 1.5, 0, 3.0), edge, rough=0.95, bevel=0.1)            # arms
        k.box((0.26, 0.08, 0.3), (sx * 0.28, 0.66, 4.72), "#ffffff", emit=6.0, rough=0.4, bevel=0.03)   # eyes
    k.box((1.25, 1.2, 1.2), (0, 0, 4.6), ink, rough=0.95, bevel=0.3)                         # head
    if girl:
        for sx in (-1, 1):
            k.sphere(0.36, (sx * 0.85, -0.1, 4.95), edge, rough=0.95)                       # pigtail buns
            k.box((0.32, 0.32, 0.9), (sx * 0.95, -0.15, 4.4), edge, rough=0.95, bevel=0.1)   # pigtails
    else:
        for i, (x, r) in enumerate(((-0.4, 20), (0.0, 0), (0.4, -20))):
            k.box((0.4, 0.5, 0.45), (x, -0.05, 5.3), edge, rot=(0, r, 0), rough=0.95, bevel=0.1)   # messy hair


def seal(k, ball=False):
    """A friendly grey seal sitting up on its tail (2026-12-29): plump rounded body, pale belly, big shiny eyes,
    whiskers, black nose. The front flippers hang on "sealflip_L/R" pivots; sets.prop() swings them together in
    front of its chest to clap during the plan's "clap" times. Faces +y, about 4 tall at scale 1."""
    grey, belly, dark = "#7d8796", "#c9d1dc", "#3b4250"
    k.box((2.0, 1.9, 2.2), (0, -0.1, 1.1), grey, rough=0.45, bevel=0.6)                      # lower body
    k.box((1.7, 1.6, 1.6), (0, 0.05, 2.5), grey, rough=0.45, bevel=0.55)                     # chest
    k.box((1.2, 0.5, 2.4), (0, 0.75, 1.75), belly, rough=0.5, bevel=0.22)                    # pale belly
    k.sphere(0.78, (0, 0.25, 3.55), grey, scale=(1.0, 0.95, 0.9), rough=0.4)                 # head
    k.sphere(0.4, (0, 0.85, 3.35), belly, scale=(1.1, 0.8, 0.7), rough=0.45)                 # muzzle
    k.sphere(0.14, (0, 1.15, 3.5), "#111111", scale=(1.3, 0.8, 0.9), rough=0.2)              # nose
    k.box((0.3, 0.05, 0.05), (0, 1.12, 3.18), dark, bevel=0.01)                              # smile
    for sx in (-1, 1):
        k.sphere(0.2, (sx * 0.34, 0.86, 3.82), "#111111", scale=(1, 0.6, 1.1), rough=0.15)   # big eyes
        k.sphere(0.06, (sx * 0.3, 0.97, 3.9), "#ffffff", rough=0.1)
        for i in range(3):                                                                  # whiskers
            k.box((0.55, 0.025, 0.025), (sx * 0.5, 1.0, 3.3 + i * 0.07), "#e5e7eb",
                  rot=(0, sx * (10 - 10 * i), 0), bevel=0.0)
        k.box((0.9, 0.6, 0.18), (sx * 0.55, -1.25, 0.09), dark, rot=(0, 0, sx * 25), bevel=0.08)   # tail flippers
        piv = _pivot(k, "sealflip_" + ("L" if sx < 0 else "R"), (sx * 0.85, 0.35, 2.35), sx)
        f = k.box((1.15, 0.22, 0.5), (sx * (0.85 + 0.55), 0.35, 2.2), dark, rot=(0, sx * 20, 0), rough=0.4,
                  bevel=0.1)
        _adopt(piv, [f])
    if ball:
        k.sphere(0.45, (0, 1.05, 4.0), "#ef4444", rough=0.3)
        k.box((0.92, 0.1, 0.12), (0, 1.05, 4.0), "#ffffff", bevel=0.02)


def nose(k, skin="#c68642"):
    """A long rounded nose that points +y from its base at the origin (used for lie-growing noses)."""
    k.sphere(0.5, (0, 0.9, 0), skin, scale=(1.0, 1.8, 1.0), rough=0.6)
    k.sphere(0.34, (0, 1.75, 0), "#e5604f", rough=0.5)


def build(style_spec, loc=(0, 0, 0), yaw=0.0, scale=1.0):
    style, _, arg = str(style_spec).partition(":")
    k = proplib.Kit("bug_" + style)
    if style == "beetle":
        beetle(k, cap=arg or None)
    elif style == "ladybug":
        ladybug(k, sash=(arg == "sash"))
    elif style == "firefly":
        firefly(k)
    elif style == "cootie":
        cootie(k)
    elif style == "queen":
        queen(k)
    elif style == "dog":
        dog(k)
    elif style == "cat":
        cat(k, sash="sash" in arg.split(":"), crown="crown" in arg.split(":"))
    elif style == "bogeyman":
        bogeyman(k, reach="reach" in arg.split(":"))
    elif style == "snowman":                         # "snowman" or "snowman:#3b82f6" (scarf colour)
        snowman(k, scarf=arg or "#d8262c")
    elif style == "shadow":
        shadow(k, girl="girl" in arg.split(":"))
    elif style == "seal":
        seal(k, ball="ball" in arg.split(":"))
    elif style == "nose":
        nose(k, skin=arg or "#c68642")
    elif style == "gatekeeper":                      # "gatekeeper", "gatekeeper:reach", "gatekeeper:wide:red"
        opts = arg.split(":") if arg else []
        gatekeeper(k, pose=next((o for o in opts if o in ("down", "reach", "wide")), "down"), red="red" in opts)
    else:
        raise ValueError("unknown creature style %r" % style_spec)
    k.root.location = loc
    k.root.rotation_euler = (0, 0, math.radians(yaw))
    k.root.scale = (scale, scale, scale)
    return k.root


def is_bug(style_spec):
    return str(style_spec).partition(":")[0] in STYLES
