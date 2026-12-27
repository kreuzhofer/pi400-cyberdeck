# Pi 400 case v2: clip-on top frame

The keyboard case, second version. The top frame (cover) now clips onto the base instead of being screwed down as in v1 (v1 is not in this repo).

![Case](v2_case.png)

## Changes from v1

- **No screws.** All 8 M3 heat-set insert holes in the base and the matching screw holes in the cover are gone (suppressed in the timeline).
- **4 snap clips**, two on the front edge and two on the rear edge, at x = ±122 mm (`clipX`):
  - **Tab:** a short 12 x 1.2 mm spring tab (`clipW`, `clipT`) hangs 7 mm down (`tabL`) from the cover's outer edge and sits flush in a recess in the base's outer wall (0.2 mm behind, 0.3 mm each side). The same short tab is used front and rear, so nothing long sticks out to snap off.
  - **Hook and notch:** at the bottom of the tab, a 0.9 mm hook (`hookIn`, 1 mm high) snaps into a notch in the back of the recess, with 0.1 mm play (`clipCl`). Its lower edge has a lead-in chamfer of `hookIn` - 0.1 = 0.8 mm, so the tab springs out as you press the cover down.
  - **Deeper hooks (was 0.5 mm):** in a PLA print the rear and front-right clips held well, but the front-left one held only weakly. The hooks are one nozzle width (0.4 mm) deeper on all four clips now, so small print differences still leave enough grip. Hook and notch both follow `hookIn`.
  - **Removal:** pry the bottom of the tab outwards with a fingernail or a flat screwdriver.
- **No printed feet.** The six 5 mm standoffs under the base are gone, so the whole underside is one flat face and the base prints flat on the bed without supports. In their place are six 20 x 10 x 1 mm pockets (`bumpL`, `bumpW`, `bumpD`, at `bumpX`/`bumpY`) for self-adhesive rubber bumpers. The gap to the table (for the LED glow) is now the bumper height minus 1 mm, so taller bumpers (3-5 mm) keep more of the glow.
- **Rear port opening narrowed** from 260 to 200 mm (`portW`), i.e. 30 mm less on each side. The Pi 400's port strip in the model spans x = ±98.8, so 1.2 mm is left at each end. The rear clips sit in the solid wall just outside the opening.

- **Thicker outer wall (8.2 mm, `wallT`, was 7).** In the first print the outer rim broke off along the front: between the LED groove and the Pi 400 pocket there was only a 1.3 mm web (about 3 perimeters) that held the rim on. The wall is now 1.2 mm thicker, so that web is 2.5 mm all around. The pocket stays the same; the base and cover each grow by 2.4 mm in X and Y. The LED groove and the cover's front notch now follow the outer edge (`Wo`, `Do`, `ledIn`, `ledW`, `notchD`) instead of fixed coordinates, so they move with the wall.
- **Front wall 0.7 mm thicker again (`frontX`), front only.** At the front clips the clip notch left only 0.5 mm between itself and the LED groove. The front face moves out by `frontX` while the groove and the pocket stay put, so that gap is 0.5 + `frontX` - (`hookIn` - 0.5) = 1.2 mm (3 perimeters). `frontX` went from 0.7 to 1.1 mm together with the deeper hooks, to keep the 1.2 mm, and the front edge gives a little more hand rest. `yF` (= `Do/2 + frontX`) is the front face's distance from the centre; the base outline, cover profile, front notch, front clips and clip test cut all use it. Raise `frontX` for more hand rest.
- **Rear wall unchanged (`rearX` = 0).** The rear clips sit high in the tall rear wall, about 15 mm above the LED groove, so they don't need the extra material. `rearX` (with `yR` = `Do/2 + rearX`, used by the base outline, cover profile, rear clips and rear port window) is there if the rear wall should ever get thicker.
- **Left wall 2 mm thicker (`leftX`), left only, for the swivel-arm pod** (`../swivel-arm-v1/`). The left face moves out to `xL` = `Wo/2 + leftX` (base outline and the cover's left half use it); the pocket and the LED groove stay put, so the left wall is now 10.2 mm with 4.5 mm outside the groove. The pod bolts to it with **3 M3 socket-cap screws from inside the pocket** (`PodScrewFront/Mid/Rear`), Ø3.4 through the wall with a Ø6.5 x 3.3 mm counterbore on the pocket side (`podCbD`, `podCbDepth`), so the heads sit below the pocket wall and 6.9 mm of wall is clamped. Screws at y = `podYS` ± `podScrDY` and `podYS` (1.7, 21.7, 41.7) and z = `podScrZ` (12.5, 10.5 above the base's bottom). One low row because the top slopes down to 13.8 mm at the front and the LED groove runs 3.5 mm deep along it: the counterbores clear the pocket floor by 4.75 mm and the groove by at least 4.8 mm. Holes and counterbores have 45° teardrop roofs (they are horizontal when the base prints). Screw length M3 x 12 (6.9 mm wall + 5 mm into the pod's insert). Outer size 305.4 x 140.5 mm.
- **Level with the pod (`footH` 2, was 5).** The base's bottom now sits at z 2, level with the swivel-arm pod's bottom, so case and pod stand on the same self-adhesive bumpers whatever their height (the pod has a bumper pocket of its own). The pod screw row stays at z 12.5, so it is now 3 mm higher in the base (10.5 above its bottom instead of 7.5); nothing else in the base changes, and the cover is unchanged.
- **Top edges chamfered (`edgeCh` = 1 mm).** All 20 edges of the cover's top face, the outer outline (with the front notch and the clipped corners) and the keyboard window, have a 1 mm chamfer, the deck-wide edge treatment (see `../README.md`). The cover's rim is only 2.5 mm tall, so 1 mm is the most that still leaves a straight edge.
- **LED wire slot moved under the GPIO.** The old Ø3 wire hole at x = -110 ended in solid wall once the port opening was narrowed, and it was at the wrong end anyway. It is now a 6 x 3 mm slot (`wireL` x `wireD`) at x = +62 (`wireX`), straight under the Pi 400's GPIO slot. It runs from the rear LED groove up into the floor of the port opening, so the strip's wires (5 V, GND, data) come up right behind the GPIO header. A single Dupont plug fits through.

## Files

| File | What |
|---|---|
| `pi400_base_v2.stl` | Base |
| `pi400_cover_v2.stl` | Top frame with the 4 clips |
| `pi400_clip_test_base.stl` / `pi400_clip_test_cover.stl` | Clip test piece: a 24 mm slice of base and cover around the front-right clip |
| `pi400_cyberdeck_base_v2.sc` | Design; clip parameters `clipX`, `clipW`, `clipT`, `tabL`, `clipGap`, `clipSide`, `hookIn`, `hookH`, `clipCl` |

## Print the test piece first

The two test pieces print in about 30 minutes. Press them together the way the cover goes on:

- **Too stiff or the tab cracks:** reduce `hookIn` (e.g. 0.7), or `clipT` (e.g. 1.0), or make the tab longer (`tabL` 8; the front wall allows up to about 8.5). With the 0.9 mm hook the tab bends about twice as far as before, which is a lot for plain PLA: print the test piece first.
- **Too loose:** increase `hookIn` (e.g. 1.1), or reduce `clipCl` to 0. Raise `frontX` by the same amount, or the front notches get closer to the LED groove.
- **Tab doesn't slide into the recess:** increase `clipGap` or `clipSide`.

## Printing

- **Base:** flat underside on the bed, no supports. The only overhangs are short bridges: the bumper pockets (10 mm), the LED groove (3.2 mm) and the clip notch roofs (0.6 mm).
- **Cover:** top face on the bed (use "place on face" in the slicer; the top is sloped). The tabs then point up and the hooks' catch faces are only 0.9 mm overhangs.
- PETG or PLA+ is better than plain PLA for the clips.

## Checked

No interference between cover, base and a CAD model of the Pi 400, also with the 0.9 mm hooks (the full case and the clip test piece). Behind the front notches the wall is solid for 1.2 mm before the LED groove starts (probed in 0.1 mm slices at x = 122). The Pi 400 model is a third-party file and is not part of this repo; no geometry of the case depends on it. The pocket follows `piL`, `piW`, `piHf`, `piHr` and `clr`.

## Renders

- `v2_case.png`: base and cover together, with the 3 pod screw holes in the left wall and the LED wire slot at the rear.
- `v2_bottom_bumpers.png`: underside with the six bumper pockets.
- `v2_clip_test_piece.png`: the test piece assembled; the tab ends in the recess with its hook in the notch. (Rendered before the wall changes.)
