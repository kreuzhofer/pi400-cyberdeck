# Pi 400 Cyberdeck

A 3D-printed cyberdeck around the Raspberry Pi 400 keyboard computer: a faceted keyboard case, a worm-drive arm that lifts and folds the screen, and a 7 inch touch screen on a friction elbow with a small second screen beside it.

| Open | Folded flat |
|---|---|
| ![The deck with its screen up](images/open.png) | ![The screen folded flat over the keyboard](images/folded.png) |

> **Version 0.1, work in progress.** All parts are designed and can be printed, but some things are still being worked on, and parts may change. See [What is still open](#what-is-still-open) before you print the whole deck.

## Build it

1. Read the **[build manual (PDF)](build-manual/cyberdeck-build-manual.pdf)**: 35 illustrated steps, with every part, insert and screw.
2. Buy the [parts](#parts-to-buy) and the [screws and inserts](#screws-and-inserts).
3. Print the small clip test piece first, then the [printed parts](#printing).
4. Follow the manual, chapter by chapter: swivel arm, keyboard case, screen, then joining them.

## What is in this repo

| Path | What |
|---|---|
| [`build-manual`](build-manual/README.md) | The build manual as PDF, and the files it is generated from |
| [`pi400-cyberdeck-bambu-studio.3mf`](pi400-cyberdeck-bambu-studio.3mf) | Bambu Studio project with all parts laid out on 7 plates. Skip the 6 button caps on plate 5, see [Printing](#printing) |
| [`pi400-cyberdeck.step`](pi400-cyberdeck.step) | The whole deck as one STEP file, for any CAD program |
| [`pi400-case-v2`](pi400-case-v2/README.md) | Keyboard case: base and clip-on top frame |
| [`swivel-arm-v1`](swivel-arm-v1/README.md) | Shoulder: worm-drive pod on the case's left wall, worm wheel and arm in one part |
| [`screen-v1`](screen-v1/README.md) | Screen shell with a cable bay and the second screen, the yoke, and the whole deck in one design |

The three part folders each hold the SolidCraft design (`.sc`), the STL files, already laid flat for printing, and a README with details, sizes and checks. The version numbers in the folder names count the versions of that part; the deck as a whole is v0.1.

## Parts to buy

The links open Amazon searches, so check the sizes in the table before you order.

The amzo.me links are affiliate links. As an Amazon Associate I earn from qualifying purchases.

| Count | Part |
|---|---|
| 1 | [Raspberry Pi 400](https://amzo.me/raspi400) with power supply |
| 1 | [microSD card](https://amzo.me/sd64micro), 64 GB |
| 1 | [BTT HDMI7 touch screen](https://amzo.me/btthdmi7) (7 inch, 11 mm thick with its 4 threaded M3 standoffs). Its USB-C cable for touch and power comes with it |
| 1 | [Waveshare ESP32-S3-Touch-AMOLED-2.16](https://amzo.me/esp32amoled216) in its own case (46 x 46 x 22.5 mm), the second screen |
| 2 | [608 bearing](https://amzo.me/608bearing) (8 x 22 x 7 mm) |
| 1 | [Thin HDMI to micro HDMI cable](https://amzo.me/thinmicrohdmi) (about 4 mm), panel to **micro HDMI** on the Pi 400, plug no longer than 30 mm |
| 1 | [USB-A to USB-C cable](https://amzo.me/usbatousbc) with an ordinary straight USB-C plug, for the second screen. The USB-A end goes into the Pi 400 |
| 7 | [Self-adhesive rubber bumpers](https://amzo.me/rubberfeet), all the same height, for 20 x 10 mm pockets 1 mm deep |
| 1 | [LED filament](https://amzo.me/ledfilament), optional, for a groove 3.2 mm wide and 3.5 mm deep |

## Screws and inserts

The case itself has no screws (its cover clips on); everything below is for the arm and the screen. Socket cap screws throughout.

| Part | Count | Where |
|---|---|---|
| [M3 heat-set insert](https://amzo.me/m3insert) (Ø4.1 hole) | 20 | arm 9: pod lid's mounting face 3, pod shell for the lid 4, worm shaft 2 (one in each end). Screen 11: front shell's back face 7, yoke cheek's mounting face 2, fork block 2 |
| [M3 x 6](https://amzo.me/m3screws) | 2 | loose cheek to the fork block (plus 4 for the panel, below) |
| [M3 x 8](https://amzo.me/m3screws) | 15 | screen back cover to front shell 7, shell to yoke 2 (from inside the cable bay), pod lid to shell 4, worm shaft cap 1, worm knob 1 |
| [M3 x 12](https://amzo.me/m3screws) | 3 | case to pod, from inside the Pi 400 pocket |
| [M3 x 35 or M3 x 40](https://amzo.me/m3screws) | 1 | elbow bolt, its head pressed into the thumb wheel |
| [M3 nut](https://amzo.me/m3screws) | 1 | elbow, in the pocket in the yoke's mounting face |
| [M3 x 6 for the panel](https://amzo.me/m3screws) | 4 | BTT panel to the back cover's posts, into the panel's threaded standoffs: 3 mm through the post end, 3 mm into the thread (an M3 x 8 only if the thread is at least 5 mm deep) |

Other hardware: 2 x 608 bearings in the worm wheel. The 2 TPU pads of the elbow are printed (`swivel-arm-v1/fj_tpu_disc_x2.stl`). Per-part lists with screw depths are in each folder's README.

## Tools and material

| What | For |
|---|---|
| [TPU filament](https://amzo.me/sunlutpu) | the 2 friction pads of the elbow |
| [NobuFil PLA-X CF](https://amzo.me/nobuplaxcf) | the black parts in the video |
| [Bambu Lab H2D](https://amzo.me/bambulabh2d) | the printer used for all parts |
| [80W soldering iron kit](https://amzo.me/80wsolder) | setting the heat-set inserts |
| [Soldering iron tips for threaded inserts](https://amzo.me/ruthextips) | M3 tip for the inserts |
| [Dremel 220 WorkStation](https://amzo.me/dremel220) | optional, as a press that keeps the soldering iron straight |
| [Printable adapter](https://www.printables.com/model/405918-heat-set-insert-press-hakko-fx888-dremel-workstati) | holds the soldering iron in the Dremel 220 |
| [Hex driver set](https://amzo.me/werahexkit) | 2.5 mm for the screw heads |
| [Mini electric screwdriver](https://amzo.me/strebitominielectric) | optional, for turning the screws in |

## Printing

Printed on a Bambu Lab H2D, 0.4 mm nozzle, 0.2 mm layers.

- **3 perimeters (wall loops)** on every part.
- **No supports.** The STL files already lie on the right face.
- **The 2 friction pads must be TPU.** `swivel-arm-v1/fj_tpu_disc_x2.stl` holds one pad, so print it twice. In the Bambu Studio project they are alone on plate 7: **choose a TPU filament for that plate**, because the project has a PLA profile there.
- **Do not print the 6 button caps** (`sc1_button_plunger.stl` and `sc1_second_screen_button.stl` in `screen-v1`, 3 of each). They are left out in version 0.1 because they press on the buttons all the time. The Bambu Studio project still contains them on plate 5, so delete or skip these 6 small parts there.
- PETG or PLA+ is better than plain PLA for the case cover, because its clips have to bend.
- Print the clip test piece first (`pi400_clip_test_base.stl` and `pi400_clip_test_cover.stl` in `pi400-case-v2`, about 30 minutes).

The manual lists every part you have to print, with its picture, colour and count.

## Design language

All parts follow the same rules, so the deck looks like one machine and not a pile of parts:

- **Corners:** 45° clipped corners, never round ones. The clip grows with the part: the screen (with its cable bay) 14 mm, the case 10 mm, the yoke cheeks 8 mm, windows 6 mm; the pod's outline is an octagon of its own.
- **Edges:** every visible outer edge gets a 45° chamfer: 1.5 mm on the screen's front face, 1 mm everywhere else (the screen's back, the case cover, pod, arm, knobs). Where two parts meet, both chamfers together make a small V-groove that hides the joint.
- **Grips:** octagons with a V-groove in every flat (worm knob, elbow thumb wheel), not round lobes.
- **Round only where it has to be:** bores, axles, the worm and its wheel, and the arm's tongue disc that turns hidden inside the yoke.
- **Colour:** black and yellow. Black: the screen's front shell, the yoke, the case cover, the pod shell, the arm and the worm. Yellow: the screen's back cover, the case base, the pod lid, the knobs and thumb wheel, the loose cheek, the button caps (not used in v0.1), the worm shaft and its cap, the main axle and the elbow's TPU pads.

## What is still open

One complete deck has been built with the manual, and it works. These points are still open:

- **Button caps:** the 6 printed caps for the buttons of both screens are left out in version 0.1, because they press on the buttons all the time. Version 0.2 will fix that.
- **Arm:** it has to become thicker, because the screen hangs down a bit.
- **Screen case:** it should become lighter.
- **Cables between the screen and the case:** they still need proper management, because there is no clip or channel for them yet. For now, leave loops and tie them to the arm, as in step 4.7 of the manual.
- **Details from the concept** such as a visor, vents and an LED groove in the screen are not designed yet.

## Changing the design

- The designs are parametric SolidCraft files. The sizes that matter are named parameters, explained in each folder's README.
- After changing the case or the arm, update them in the screen assembly (`screen-v1/ref`), then rebuild the manual with one command, see [`build-manual`](build-manual/README.md).

## Credits

- The keyboard case was designed around the [Raspberry Pi 400 (US layout) model](https://grabcad.com/library/raspberry-pi-400-us-layout-1) by David Kim on GrabCAD. The model itself is not in this repo, and you don't need it to change the case.
- The second screen's pocket follows the measurements of the [Clawdmeter Case](https://makerworld.com/de/models/3116911) by Juppi on MakerWorld (CC BY). None of its geometry is in this repo.

## License

[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). You may print, change, share and sell it, as long as you credit Crosslink, link to this repo and say what you changed.
