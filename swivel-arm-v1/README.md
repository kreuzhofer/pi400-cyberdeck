# Swivel arm v1: worm-drive pod and friction-joint arm

The screen arm's shoulder for the Pi 400 cyberdeck. The worm drive, tested in earlier prints, sits hidden in a faceted pod that bolts to the left wall of the keyboard case (`../pi400-case-v2`). The worm wheel and the arm are one printed part. As in the concept sketch, the arm ends in the friction joint's tongue, also tested earlier, and the fork becomes a yoke on the screen (`../screen-v1`).

![Pod and arm](swivel_arm_v1_iso.png)

## Parts to print

| File | Part | Print on | Notes |
|---|---|---|---|
| `sa1_pod_shell.stl` | Pod shell: outboard wall, worm pocket, shaft bushings, wheel cavity, a 20 x 10 x 1 mm bumper pocket in the bottom (`bumpL`, `bumpW`, `bumpD`, the same as the case's) | its outboard face | no supports: everything rises straight up; the shaft holes have 45° teardrop roofs |
| `sa1_pod_lid.stl` | Pod lid: mounting face with the 3 case inserts, blind axle shoulder pocket, slot lip | its outer (yellow) face, the one against the case | small bridges over the 4 counterbores only |
| `sa1_axle.stl` | Wheel axle: the v3 printed axle without its head, 43.3 mm long | its flat | replaces the test print `wd3_printed_axle` |
| `sa1_worm_shaft.stl` | Worm shaft: the v3 j88 (1-dot) shaft with its thin end 4.5 mm shorter and an M3 insert hole in that end | its flat | replaces the test print `wd2_worm_shaft_v3_j88_1dot`; the insert hole has a 45° roof cut flat at 2.5 mm |
| `sa1_worm.stl` | Worm: the worm of the v2 test print (`wd2_worm`) as one body, with a Ø24 x 2 mm disc at its rear end (`wormDiscT`) in place of the thread's last 2 mm, 0.4 mm chamfer on the bed edge (`wormDiscCh`), hex bore through | the disc, standing upright | the thread grows straight off the disc instead of flaring out from a 0.3 mm stub; the wheel never reaches the last 2 mm, so the mesh is unchanged. Replaces the test print `wd2_worm` |
| `sa1_shaft_cap.stl` | Rear cap for the worm shaft, Ø15 x 4.5 | its inner face | counterbore faces up, no bridges |
| `sa1_swing_arm.stl` | Worm wheel + arm + friction-joint tongue | its case-side face (wheel face, arm and tongue are flush) | no supports: the arm steps down to the tongue away from the bed |
| `sa1_worm_knob.stl` | Worm knob: same hub, hex bore and M3 counterbore as `wd2_knob`, with a faceted grip: an octagon 28 mm across the flats (`knobAF`), a 3 mm wide, 1.2 mm deep V-groove in the middle of every flat (`gripW`, `gripD`), and a 1 mm chamfer on both ends (`gripCh`) | its outer (end) face | replaces the test knob `wd2_knob`; the grooves are vertical when printed |
| `sa1_thumb_wheel.stl` | Elbow thumb wheel: the same octagon grip, 32 mm across the flats (`wheelAF`), 10.5 thick, holds the elbow bolt's head | its inner face (head pocket faces up) | replaces the friction-joint test's M6 wheel; sits on the yoke's outer cheek |
| `sa1_pivot_sleeve.stl` | Pivot sleeve Ø6.2 / Ø3.4 x 8: carries the tongue's Ø6.4 bore on the M3 screw | an end face | tiny part: use a brim or print several |

**Style pass:** the knob and the thumb wheel had round lobes that did not match the faceted rest of the deck; they are now chamfered octagons with V-grooves (same across-flats size, so the fits and clearances are unchanged). The pod shell's outboard face, the pod lid's case-side face and the arm's tongue edges got the deck's 1 mm edge chamfer (`edgeCh`). The tongue's disc stays round: it turns inside the yoke and is hidden there.

The STLs are already laid on these faces. Reused unchanged from the friction joint test: the 2 TPU discs `fj_tpu_disc_x2.stl` (the file holds one disc, print it twice; their pins go into the tongue's key holes).

## Hardware

- 2 x 608 bearings (in the wheel, as in v3)
- 9 x M3 heat-set inserts: 3 in the lid's mounting face (Ø4.1 holes through the 6.5 mm lid), 4 in the pod shell for the lid (Ø4.1 x 6), 1 in the worm shaft's rear end (Ø4.1 x 7), 1 in its knob end (Ø4.1 x 6)
- 1 x M3 x 8 socket cap: knob to worm shaft (2.8 mm under the counterbore + 5.2 into the 6 mm deep insert hole, so nothing longer; the counterbore is 2 mm deep, so the head stands about 1 mm proud)
- 1 x M3 x 8 socket cap: shaft cap to worm shaft (1.4 mm under the counterbore + 6.6 into the insert)
- 3 x M3 x 12 socket cap: case to pod, from inside the Pi pocket (6.9 mm wall, 5.1 mm into the insert; the tip stays inside the lid)
- 4 x M3 x 8 socket cap: lid to shell (3.2 mm under the counterbore + 4.8 into the insert)
- Elbow: 1 x M3 x 40 socket cap and 1 x M3 nut, with the nut in a pocket in the yoke's mounting face and the head pressed into the thumb wheel. The yoke's own inserts and screws are listed in `../screen-v1/README.md`.

No M6 parts: everything is M3.

## How it works

- **Pod:** 76 x 96 x 47 mm, the case's style: 45° clipped top corners, faceted lower corners, yellow lid on a dark shell. The wheel axis is Y (across the case wall), the worm runs front to back under the wheel with the knob on the pod's front face. All the v3 fits are kept: the shell's outboard wall holds the axle's ribbed end (Ø8.2, `axHole`) with a boss on the bearing's inner race, the lid holds the shoulder in the Ø12 D-hole (`hsHole`, flat 3.6 above the axis, `hsFlat`; axle flat side up), the worm sits between thrust walls at ±22 with the Ø9.3 and Ø12.5 shaft holes (`bushL`, `bushR`).
- **Arm slot:** the arm (24 x 14 mm, `armW`, `armT`) leaves the pod through a slot in the top with 0.5 mm each side (`slotGap`). The slot covers the arm's travel from folded forward 90° (`armFwd`, screen flat over the keyboard) to leaning back 60° (`armBack`), with 0.75 mm at the ends (`slotClr`). The inboard side of the slot is the shell, the outboard side is a lip on the lid, so only a 15 mm strip of the wheel shows.
- **Wheel + arm + tongue in one part:** the 14 mm arm beam runs from the wheel rim to just outside the pod (`blkZ0` = 43, the pod's largest radius is 41.2). There it steps down to the friction joint's 8 mm tongue (`tongueT`), flush with the case-side face, with a round r20 end (`jR`) at the elbow, 75 mm from the shoulder axis (`aL`, as in the concept sketch; was 88 with the fork on the arm). The tongue has the test tongue's Ø6.4 bore for the pivot sleeve and three Ø3.3 holes at r12, 120° apart (`keyHole`, `keyR`), for the TPU discs' pins. So the discs turn with the arm and slip against the yoke's cheeks. The wheel face, arm and tongue are flush, so the part prints flat without supports.
- **Elbow, M3 only:** Ø3.4 bores (`boltD`), an M3 nut pocket 5.7 across the flats and 2.6 deep (`nutAF`, `headDepth`), and the thumb wheel (`wheelAF`, `wheelT`, `wheelHeadD`, `wheelHeadDepth`). With the 10.5 mm wheel and the yoke of `../screen-v1`, the bolt is an M3 x 35 or M3 x 40 (its nut sits in the yoke's mounting face, and a longer bolt pokes into the screen's cable bay). The tongue turns on the Ø6.2 sleeve (`sleeveOD`), not on the thread.
- **Yoke on the screen (next):** the fork moves to the screen, as in the concept: inner cheek, neck and outer cheek around the tongue. Cheek gap 12.8 mm (`zc` = tongue 4 + TPU 2 + 0.4 play, as the test), cheeks 5 mm (`ck`). With the tongue flush with the arm's case-side face, the yoke spans y -2.4 to 20.4 (`yokeOut` = -2.4 is the outer cheek's outer face, where the thumb wheel sits). With the wheel that's y -12.9 to 20.4, all inside the pod's own width. A Ø48.5 envelope for the yoke's swept cheeks (hexagons 42 across the flats, `cheekAF`) clears the pod, knob and shaft cap upright, folded forward 90° and leaning back 60°, and its lowest point stays 7.8 mm above the arm's thick part. The yoke can print standing on its screen face, both cheeks rising straight up, with M3 inserts in that face and the screws going in from inside the screen.
- **Worm shaft can't be pulled out:** in the v3 test, pulling the knob pulled the whole shaft out, because nothing held its rear end. Now a cap (`capD` 15, `capT` 4.5) is screwed into the shaft's rear end with an M3 into a heat-set insert. It sits in a Ø16 recess in the shell's rear wall, flush with the outside, with a 45° roof toward +Y. The knob holds the front end against the front wall and the cap holds the rear end, with 0.2 mm (`capPlay`) between the cap and the recess floor. The shaft's thin end is 4.5 mm shorter to make room for the cap, which leaves 5.3 mm of journal in the rear wall. The worm itself still sits between its thrust walls, so this play doesn't reach the arm.
- **Knobs:** the worm knob and the elbow thumb wheel share one grip style that matches the deck's 45° clipped corners. Each is a hexagon with clipped corners (12 facets), a 3 mm wide, 2 mm deep groove down the middle of each flat for grip, and a 0.8 mm chamfer around the face that sits on the bed. The worm knob keeps the old knob's size (Ø30 x 17.5 grip on a Ø16 hub) and takes its hub, hex bore and M3 counterbore unchanged (built as the new outline minus the old knob's inner void, `KnobVoid`). Both print on an end face, so the grooves run straight up and need no support. The grip outlines are computed in the build script; `knobAF` and `wheelAF` record their sizes.
- **Captive axle:** both axle holes are blind. The shell keeps a 1.5 mm floor under the ribbed end (`axFloor`) and the lid a 2 mm floor over the shoulder (`lidFloor`), with 0.1 mm play at each end (`axPlay`). The axle goes in before the lid and is trapped between them. It can't be pulled out, and neither outer face has a hole.
- **Mounting, knob to the front:** the lid's outer face sits against the case's left wall and the shell's face is outboard. That way the worm's knob (local +X) points to the front of the deck, toward the user. In the deck the wheel axis is at z = 60 (`worldZ0`), x = -177.2 and y = 21.7 (`podYS` in the case file). The pod's rear face lines up with the start of the case's rear corner chamfer, and its bottom is level with the case's bottom (both at z 2): case and pod stand on the same self-adhesive bumpers. Local to world: x_w = -177.2 + y, y_w = 21.7 - x, z_w = z + 60. Three inserts in the lid's mounting face at local x = -20, 0, 20 and z = -47.5 (`mountX`, `mountZ1` = `mountZw` - `worldZ0`) match the case's screws at y = 41.7, 21.7, 1.7. The ±20 spacing keeps them clear of the lid screws' counterbores at x ±27.

## Assembly

1. Heat-set the inserts: 3 in the lid's mounting face, 4 in the shell's lid face.
2. Heat-set an insert into each end of the worm shaft. Put the worm into the shell's pocket and push the shaft through from the front (the knob side), thin end first. Fit the knob and screw it on with an M3 x 8, then screw the cap onto the rear end with an M3 x 8.
3. Press the 608s into the wheel. Slide the wheel-arm part into the shell from the open side, arm through the slot.
4. Push the axle through the bearings, **flat side up**, until the ribbed end is pressed into the blind hole in the shell. Put the lid on: its D-pocket goes over the shoulder. Screw the lid down.
5. Elbow (yoke from `../screen-v1`): put the sleeve into the tongue's bore and a TPU disc on each side, with the pins in the key holes. Slide the tongue between the yoke's cheeks, push the M3 x 40 (head pressed into the thumb wheel) through from the outer cheek into the captive nut, and tighten the wheel until the joint holds the screen.
6. Screw the pod to the case with 3 x M3 x 12 from inside the Pi pocket.

## Checked

- **Fit:** no interference between shell, lid, wheel-arm, the new axle and the v3 worm, shaft and knob, except the intended ones: the axle's crush ribs in the Ø8.2 hole (1.4 mm³) The worm's tube, thread and end disc are now one body (`Worm`); the disc touches nothing but the shaft's hex (see below).
- **Travel:** the arm with its tongue, the thumb wheel, the sleeve and the yoke envelope clear the shell, lid, new worm knob, worm shaft and cap upright, folded forward 90° and leaning back 60°. The worm mesh is clean at 84° (a whole number of teeth; the static check can't turn the worm).
- **Holes:** the shaft holes' teardrop roofs, the case and lid inserts and every counterbore cut exactly the computed volume; positions checked with the cylinder list.
- **Worm shaft and cap:** checked against the real j88 shaft (`ref/wd2_worm_shaft_v3_j88.step`): no interference with the shell or the cap. The overlap the check shows with the worm and knob hex bores isn't real: the shaft's hex is turned 30° so a flat lies on the bed, and the reference worm and knob aren't.
- **Not checked:** the pod together with the case in one model, and the screen side (yoke, screen shell, cable bay, screen weight). `aL` = 75 follows the concept sketch's open and tablet poses; check it again once the yoke and the screen shell exist.

## Next

The screen shell and the yoke are designed in `../screen-v1`, in one model with the case v2 and this arm.

## Files

| File | What |
|---|---|
| `swivel_arm_v1.sc` | Design. Pod parameters `rIn`, `podW`, `podLowW`, `podTop`, `topCh`, `zStep`, `zBot`, `botCh`, `yIn`, `inT`, `yLid`, `lidT`; arm `armW`, `armT`, `armY1`, `aL`, `beamZ0`, `blkZ0`; slot `slotGap`, `slotClr`, `armFwd`, `armBack`; tongue `tongueT`, `jR`, `keyR`, `keyHole`, `sleeveOD`; elbow and yoke `boltD`, `nutAF`, `headDepth`, `ck`, `zc`, `cheekAF`, `forkMid`, `yokeOut`, `wheelAF`, `wheelT`. The v3 mechanics are imported as reference bodies (component `WD3Mechanics`); the `Wheel` body is hidden because it is merged into `SwingArm`. |
| `ref/wd3_mechanics.step` | The v3 wheel, worm, shaft, knob and axle, exported from the v3 worm drive test (its shaft is a simplified model and stays hidden) |
| `ref/wd2_worm_shaft_v3_j88.step` | The printed j88 worm shaft, exported from the worm shaft v3 test; `SA1WormShaft` is built from it |
| `section_worm_shaft_cap.png` | Section through the worm shaft axis, seen from above (rear on the left): cap in the rear-wall recess, insert hole in the shaft end, worm, knob |
| `swivel_arm_v1_iso.png` | Outboard view of pod and arm: tongue at the elbow with the thumb wheel where the yoke goes, grooved worm knob at the front |
| `swivel_arm_v1_mount_face.png` | The lid's mounting face with the 3 case inserts, knob on the left (front) |
| `section_pod_y4.png` | Section at y = 4 looking from the outboard side (knob on the left): worm under the wheel, arm through the slot (rendered with the old fork on the arm) |

Everything follows its parameters except the slot outline: `ArmSlotSk` and `LipSlotSk` use numbers worked out from `armW`, `slotClr`, `armFwd` and `armBack`, so redraw both after changing those. SolidCraft doesn't keep the print faces in the saved file (its "Keep print faces" preference is off); set them again with `body.print_face` before re-exporting laid-flat STLs.
