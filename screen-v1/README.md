# Screen v1: shell, yoke and the whole deck in one model

The screen for the Pi 400 cyberdeck, built in one assembly with the latest parts: the case v2 with the clip-on cover (`../pi400-case-v2`) and the swivel arm (`../swivel-arm-v1`), placed where they really go. The BTT HDMI7 panel sits in a faceted shell in the style of the first concept sketch. The shell is one piece with a cable bay at its left end and a small second screen above it (a Waveshare ESP32-S3-Touch-AMOLED-2.16 in its own case); a small yoke bolted to that end holds the arm's friction-joint tongue.

![Open pose](sc1_open_front.png)

## Parts to print

| File | Part | Print on | Notes |
|---|---|---|---|
| `sc1_screen_front.stl` | Front shell, 243.9 x 122: lip, window, panel pocket, port opening, button slots, cable bay with an insert boss at its far end and the cable exit notch, second screen pocket with its window and 3 button holes | its front face | no supports: pockets and bay open upward, the windows and edge chamfers are 45°, the three holes in the bay's end wall have teardrop roofs, the second screen's button holes are squares turned 45° |
| `sc1_screen_back.stl` | Back cover over panel, bay and second screen, with the 4 panel posts and a 4.2 mm pocket for the second screen's back | its outer (back) face | small bridges over the counterbores only |
| `sc1_yoke.stl` | Yoke: inner cheek and fork block, 42 mm tall | its bottom (cheek and block are one plane) | elbow bore and all inserts have teardrop roofs; the nut pocket is a hexagon with a vertex up |
| `sc1_yoke_cheek.stl` | Loose outer cheek | its inner face (counterbores face up) | flat plate |
| `sc1_button_plunger.stl` | Button cap (plunger) for the main panel | its collar | **not used in v0.1**, do not print: the caps press on the buttons all the time, v0.2 will fix that |
| `sc1_second_screen_button.stl` | Button cap (plunger) for the second screen, a square turned 45° | its collar | **not used in v0.1**, do not print, for the same reason |

The STLs are already laid on these faces. The thumb wheel and pivot sleeve are the ones from `../swivel-arm-v1`.

## Hardware

- 11 x M3 heat-set inserts: 7 in the front shell's back face (6 around the panel, 1 in the bay's boss, for the back cover), 2 in the yoke cheek's mounting face, 2 in the fork block.
- 7 x M3 x 8 socket cap: back cover to front shell.
- 2 x M3 x 8 socket cap: shell to yoke, from inside the cable bay.
- 2 x M3 x 6 socket cap: loose cheek to fork block.
- 4 x M3 x 6 socket cap: panel to the back cover's posts, into the panel's 4 threaded standoffs. The panel measures 11 mm from its front glass to the ends of its standoffs (`panelT`), so the posts are 5.9 mm long and end exactly on the standoffs; the counterbore leaves 3 mm under the head, so an M3 x 6 goes 3 mm into the thread (an M3 x 8 only if the thread is at least 5 mm deep).
- 1 x M3 x 35 or M3 x 40 socket cap + 1 x M3 nut: elbow bolt. The nut sits in a pocket in the yoke's mounting face; a clearance hole in the bay wall behind it lets a longer bolt poke into the bay.
- 2 TPU discs: `../swivel-arm-v1/fj_tpu_disc_x2.stl`. They are in the model as `TpuDiscInner` and `TpuDiscOuter` (Ø36 x 2 with 3 Ø3 x 1.5 pins in the tongue's key holes), between the tongue and each cheek with 0.4 mm play.
- Waveshare ESP32-S3-Touch-AMOLED-2.16 in its own white case (46 x 46 x 22.5) and a USB-A to USB-C cable with an ordinary straight USB-C plug. The plug goes in from below and points down into the bay, and the HDMI plug passes behind it, nearer to the back cover. Plug this cable in before the HDMI cable, because both plugs sit in the same corner.
- HDMI cable and the panel's own USB-C cable (it comes with the panel), both with ordinary straight plugs: the bay is sized for a 30 mm plug plus a bend of about 20 mm radius in a 4 mm cable (the thin HDMI cable measured 3.81 mm, the USB 3.7 mm).

## Style

The deck follows one design language, written down in `../README.md`: 45° clipped corners instead of round ones, a chamfer on every visible outer edge, octagons for the grips, and black and yellow as the two colours.

## How it works

- **One assembly:** `ref/case_v2.step` (Base and Cover only, no Pi 400 model) and `ref/swivel_arm_v1.step` are inserted, the arm turned and moved into the deck with the swivel arm's local-to-world rule (x = -177.2 + y, y = 21.7 - x, z = z + 60). The screen is modelled with the arm upright: elbow axis along X at y 21.7, z 135 (`pivZ` = `shoulderZ` + `aL`).
- **Shell:** the panel frame is 188 x 122 x 26 (`shL`, `shH`, `shT`), and the shell runs on to the left over the cable bay to `hoodX0`, 243.9 mm in all. Its corners are clipped 14 mm (`shCh`), except the bottom-left one, which stays square where the yoke is bolted on. The elbow axis runs through the shell's mid-thickness, 17 mm above its bottom edge (`pivH`); that keeps the folded screen inside the case outline. The front shell is 19.5 deep with solid margins around the BTT's 166 x 101 pocket (`scrL`, `scrW`); the 2.6 mm lip (`lipT`) and the 155 x 87 window (`openL`, `openW`, 6 mm clipped corners) are the BTT's. The back cover (`backT` 6.5) carries the BTT's 4 posts at ±77.5, ±45 (`postX`, `postZ`), 6 mm tall (`postH`), so the PCB sits 10.9 mm behind the lip as in the BTT enclosure (`panT`).
- **Panel turned 180°:** the BTT's ports (on the right end when its buttons are on top) now face left, toward the arm, and its three buttons are on the bottom edge. Turn the picture back in the Pi's display settings (rotate 180°) and rotate the touch input with it.
- **Buttons:** the design has 6 button plungers, 3 for the panel and 3 for the second screen, which are not used in v0.1. The bottom margin is 10.5 mm, so the panel's buttons are meant to be pressed through plungers: 4.8 x 2.8 shafts in the BTT's 5.2 x 3.2 slots (`btnL`, `btnW`, 0.2 mm play `btnClr`), sticking out 0.8 mm (`btnProud`). A collar inside keeps each plunger from falling out (`collarT`). The panel holds them in.
- **Cable bay (was the spine):** the shell is one piece now. Its left end is a bay 52.9 mm wide inside, with 3 mm walls (`hoodWall`), from the panel frame's left end (`xL` = `cheekInX` + `bay`, `bay` 60) to 1 mm inboard of the case's left face (`hoodX0` = `caseX` + `hoodClr`, so it clears the pod when the screen lies flat). The bay's top corner follows the 14 mm clip. The back cover closes panel and bay together, held by 7 screws in all, 60 to 95 mm apart: the 6 around the panel and one into a boss at the bay's far end (`BayBoss3`). The panel's lower-left screw (`LidInsert3`, at x -95) sits right at the bay wall, so its insert has its own boss (`LidInsert3Boss`) reaching down to the front wall. The bay's top-left corner over the second screen has no screw; there is no room for one around the module. The plugs go straight out through the port opening in the panel frame (`PortOpening`, 42 mm tall), and the cables bend down inside the bay: from the panel's edge to the bay's end wall there are 63.9 mm, enough for a 30 mm plug and a bend of up to about 30 mm radius. They leave through a notch 24 x 6 mm (`exitL`, `exitW`) in the bay floor at the back, next to the elbow. The notch is open toward the back cover, so the cables are laid in with the cover off and the plugs never have to pass through a hole. Making the bay 60 mm also moved the screen 20 mm to the right: the panel's centre is now at x -2.8, centred over the case (-1).
- **Panel buttons:** the BTT panel's three buttons stick out of its bottom edge, so the panel pocket's floor has one 0.4 mm deep slide-in section under all three (`PanelBtnSlide`, `panBtnSlotH`, 27.4 mm wide), from 1 mm in front of the buttons to the back.
- **Panel flat cables:** two flat cables stick out of the panel's top edge, 12-32 mm and 68-98 mm from the port end of the panel pocket (seen from the back, the HDMI side is on the right). The pocket's top wall has a 0.8 mm deep slot over each, 0.5 mm wider per side, running the pocket's whole depth so the panel slides in from the back (`PanelCableSlot1`/`2`, `fpc1A`-`fpc2B`, `fpcH`, `fpcClr`).
- **Second screen:** the upper part of the bay is solid now and holds a Waveshare ESP32-S3-Touch-AMOLED-2.16 in its own case, as the Clawdmeter case does (see Credits): a 46.4 mm square pocket with 6 mm rounded corners (`esW`, `esR`, 0.2 mm play around the 46 mm case with its 5.8 mm corners), centred in the bay (`esX`) and as high as the shell's clipped top-left corner allows (`esZ1`, 7.5 mm under the top edge). In front a 1 mm lip (`esLip`) with a 42 mm window (`esWin`, 3 mm corner clips `esWinCh`, 0.6 mm chamfer) rests on the module's glass margin, so the whole 39 mm display shows and the finger reaches its edges. The module goes in from the back; the back cover's 4.2 mm pocket holds it against the lip with 0.2 mm play (the cover is 2.3 mm thick there). Its three buttons on top (Ø5.3, 10 mm apart, 9.6 mm behind the case front: `esBtnP`, `esBtnY`) are meant to be pressed through yellow plungers in the shell's top edge (not used in v0.1): square shafts turned 45° so the holes print without support, with a collar in a recess under the top wall that keeps them from falling out. The module's buttons stick out of its case top by 0.5 mm (`esBtnUp`), so the pocket's top wall has a 6.1 mm wide, 0.8 mm deep slide-in slot behind each button (`SecondScreenBtnSlide1`-`3`, `esBtnSlotW`, `esBtnSlotH`), and the plungers' collars sit 0.3 mm above the pocket top so they rest on the buttons with 0.4 mm of travel in their recess. A 14 x 9 opening in the pocket floor (`esUsbY`, 8.6 mm behind the case front) lets the USB-C plug through into the bay below. The bay now ends 2 mm under the pocket (z 184.1); the HDMI plug's top is at about 180.
- **Yoke:** the arm's tongue runs between two cheeks 12.8 mm apart (`zc`), 5 mm thick (`ck`). Their outline is a 42 mm square around the elbow axis (`cheekS`) with 8 mm clips (`cheekClip`), plus a 10 mm fork block in front (`blockT`) that joins them. The tongue only ever swings through the back (from below to above when the screen folds flat), so the block in front never gets in its way, and it also stops the screen from tipping forward more than about 20° past the arm. The yoke is now just the inner cheek and the block; the outer cheek is a loose plate screwed to the block. The inner cheek's flat face sits against the bay's end wall and is held by 2 M3 from inside the bay into inserts in the cheek (`ymY1`, `ymY2`, `ymZ`: y 15 and 25, z 147). The elbow nut sits in a pocket in that same face (vertex up), so the shell captures it.
- **Cables outside (worked out, not yet built):** from the bay's notch the cables run to the arm and down past the pod into the case's rear opening. Two loops of slack are needed, by my calculation from the axis positions: about 45 mm at the elbow (screen upright to folded flat) and about 70 mm at the shoulder (arm 30° back to folded forward). A clip on the arm just above the pod would separate the two loops. Neither the clip nor the way into the case is modelled yet.

## Assembly

1. Heat-set the inserts: 7 in the front shell's back face, 2 in the yoke cheek's mounting face, 2 in the fork block.
2. Put the M3 nut into the pocket in the yoke's mounting face. Hold the yoke against the bay's end wall and screw it on with 2 M3 x 8 from inside the bay.
3. Leave the button slots in the bottom edge and the button holes in the top edge empty, because v0.1 does not use the button plungers. Push the second screen into its pocket from the back (display forward, buttons up) and plug its USB-C cable in through the floor opening, before the HDMI cable goes in. Lay the panel in (ports to the left), plug its cables in through the port opening, bend them down in the bay and lay them into the floor notch.
4. Screw the panel to the back cover's posts, then the back cover to the front shell with 7 M3 x 8.
5. Elbow: sleeve into the tongue's bore, a TPU disc on each side, tongue between the cheeks, loose cheek on with 2 M3 x 6. Push the elbow bolt (head pressed into the thumb wheel) through into the nut and tighten until the screen holds.

## Checked

- **Volumes:** every cut and boss matched its computed volume. One-piece shell: bay cavity -99,344 mm³ against -99,346; 3 bosses +2,488 against +2,488; their inserts -238 against -238; exit notch -432 against -432; the bay wall's 3 holes with teardrops -87; back cover screws -413 against about -415. Yoke: nut pocket -48, mount inserts with teardrops -169. Earlier: window, pocket, port opening, button slots and collars, posts and post holes, cheeks, block, bore and plungers.
- **Fit, upright:** no interference between the shell, back cover, yoke, loose cheek and plungers, nor with the arm, sleeve, thumb wheel, pod, knob and case.
- **Dummy cables in the bay:** a 30 x 11 x 21 mm HDMI plug and a 25 x 8 x 12 mm USB plug in the port opening, each with a 4 mm cable bending down at 20 mm radius and leaving through the notch: no contact with the shell, the bosses or each other.
- **Fewer cover screws:** 9 cover screws became 7: a bay boss 6 mm from the panel's lower-left screw (their counterbores overlapped) and the screw next to the second screen (21.5 mm from its neighbour) are gone. Their inserts and counterbores are filled again (back cover +275 mm³, two holes of about 137). The panel's lower-left insert had relied on the removed boss for its wall; its new boss gives it a full 1.2 mm wall all round (119.9 of 119.9 mm³ checked with a probe ring).
- **Poses** (arm lean / screen tilt in degrees, negative is back), screen and yoke against the arm, pod and case: clear at 0/0, -10/-5 (open), -30/0, 0/-90, 0/-180, 45/-90, 90/-150 and 90/-180 (tablet: screen face up at z 39-91, y -74.3 to 51.7; the -74.3 is the yoke's block, as before). Tilting forward, +15 is clear; the tongue meets the fork block at about +20 to +25: that is the stop.
- **Second screen:** pocket -39,258 mm³ against -39,258; window -1,746 against -1,746; its chamfer -29 against -29; USB-C opening -252 against -252; button holes and recesses -513 against -513; top insert -79; back cover pocket -8,913 against -8,913; the bay ending under the pocket +44,187 against +44,188. Each plunger 152.8 mm³ as computed. A dummy module (46 x 46 x 22.5, R5.8) with a 90° USB-C plug, and the dummy HDMI and USB plugs and cables, touch neither the shell, the back cover, the plungers nor each other; all poses above stay clear with the plungers in. That check used a dummy plug that points sideways. The finished deck uses a straight plug instead, which was not checked in the model but fits.
- **Case and pod level:** the case is inserted again from a fresh `ref/case_v2.step` with its bottom at z 2, level with the pod (it was 3 mm higher); the pod's bumper pocket is cut here too. Pod and case don't touch, and all poses above stay clear. In tablet pose the screen's back is now 15.7 mm above the cover.
- **Not checked in the model:** the real module and its buttons' travel, the TPU discs (not modelled), the real plugs, the cables outside the screen and their loops, and the screen's weight against the friction joint.
- **Built deck:** one complete deck has been built and works. The button plungers press on the buttons all the time, so v0.1 leaves them out. The screen hangs down a bit, so the arm has to become thicker.

## Open points

- The cables outside the screen: a clip on the arm just above the pod, the loops at elbow and shoulder, and the way into the case's rear opening.
- Style details from the concept are not in yet: LED groove, visor, vents. The bay's flat front (about 50 x 116 mm next to the window) is the place for a surface pattern.
- In the open pose the screen sits high (bottom edge 80 mm above the cover). Leaning the arm further back with the worm lowers it. A larger `pivH` would also lower it, but then the folded screen sticks out past the case's front edge.

## Files

| File | What |
|---|---|
| `cyberdeck_screen_v1.sc` | Design, in the upright pose. Parameters as named above; `xL` (shell left end) = `cheekInX` + `bay`, `pX`, `pZ` (panel centre), `yF` (front face), `ySplit` (front/back split). |
| `ref/case_v2.step` | Base and Cover from `../pi400-case-v2/pi400_cyberdeck_base_v2.sc` |
| `ref/swivel_arm_v1.step` | Pod, arm, axle, worm, shaft, cap, knob, thumb wheel and sleeve from `../swivel-arm-v1/swivel_arm_v1.sc`, in its local frame |
| `sc1_open_front.png` | Open pose (arm 10° back, screen 5° further back) from the front left |
| `sc1_open_back.png` | Open pose from behind: back cover over panel and bay, yoke, loose cheek, pod |
| `sc1_tablet.png` | Tablet pose: arm folded forward, screen face up over the keyboard |
| `sc1_cable_bay.png` | The bay from behind with the back cover hidden: dummy second screen, plugs and cables in (the dummy USB-C plug of the second screen still points sideways, the real one is straight) |
| `sc1_level_bottom.png` | Underside at the pod: case and pod bottoms level, the pod's bumper pocket next to the case's |
| `sc1_second_screen.png` | The screen's left end in the open pose: second screen window next to the main one |

The renders show the one-piece shell with the cable bay and the second screen's window (no module modelled in them). Some of them still show the button plungers, which v0.1 does not use.

## Credits

The second screen's pocket, lip and window follow the measurements of the **Clawdmeter Case - desk buddy for Claude Code** by Juppi on MakerWorld (https://makerworld.com/de/models/3116911), licensed CC BY. No geometry of it is copied into this design; its file is not part of this folder.

SolidCraft doesn't keep the print faces in the saved file; set them again with `body.print_face` before re-exporting laid-flat STLs. The poses in the renders were added as temporary moves and removed again; the checks ran as dry runs.
