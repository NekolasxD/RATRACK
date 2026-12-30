# RATRACK

A modular **19-inch, 16U equipment rack** built from 2020 aluminium profiles. The core uses 22 straight cuts, a single corner bracket design and four replaceable feet. Panels are optional.

[**Core + door assembly manual · Deutsch · PDF**](core/RATRACK.pdf) · [STEP assembly](core/RATRACK.step) · [Fusion generator](core/fusion/RATRACK.py) · [Parts and prices](core/BOM.html)

![Assembled RATRACK prototype](core/frame.png)

## Core and door workshop files

[Cutting and drilling sheets (DE)](core/Werkstatt.pdf) · [Cut list](core/Zuschnitt.csv) · [Door prints](panels/print)

The optional F04.2 door adds two 760 mm uprights and two 490 mm crossbars. Use guide T for the uprights. Insert six extra nuts into the front left core post before closing the frame. The STEP assembly and priced BOM cover the core. Door hardware is provisional.

## Optional Inside41 Lite brackets

[Single STL](core/print/Inside41/Inside41.stl) · [OrcaSlicer plate for 36 brackets](core/print/Inside41/Inside41-ABS.3mf) · [STEP, source and ABS profile](core/print/Inside41)

Inside41 uses the same M4 × 10 screws and hole positions as Inside46. Align the holes with the slot centre. Print one sample first. The thinner ribs have no verified load rating. The assembly manual and core model still use Inside46.

On a Voron 2.4 350 with a 0.4 mm nozzle and ABS limited to 12 mm³/s, OrcaSlicer estimated 3 h 34 min and 80 g for 36 Inside41 brackets, compared with 6 h 51 min and 212 g for Inside46. These are slicer estimates. Check the machine macros and material settings before printing.

## Build a core

1. Read the [assembly manual](core/RATRACK.pdf) or [text version](core/AUFBAU.md). Check the [parts list](core/BOM.html) locally in a browser. Prices are estimates for Germany.
2. Print the [drill guides](core/jigs) and test the profile connection on offcuts. Check actual screw heads, tool access and thread engagement before cutting a complete set.
3. Print 36 [Inside46 brackets](core/print/Inside46.stl) and four [Foot120 feet](core/print/Foot120.stl). Follow the assembly sequence, especially the order of the sliding nuts.
4. Square the frame and verify all four rack strips before adding [side panels](panels).

**Prototype without a tested load rating.** The core has no integral anti-tip restraint. Secure it appropriately before using slide-out equipment. The design has not been physically qualified.

## Dimensions

| Feature | Reference build |
|---|---|
| Frame, width × depth × height | 530 × 630 × 760 mm |
| With feet | 558 × 630 × 771 mm |
| Rack strips | 4 × Penn Elcom R0863/2MM-16 |
| Front to rear mounting planes | 500 mm |
| Profile | 2020 I-type slot 5 |
| Core revision | F03.5 |
| Optional side panels | F04.2 |

## Change the model

Run [RATRACK.py](core/fusion/RATRACK.py) as a Python script in Autodesk Fusion. The generator creates a new design. The STEP and the generator use simplified purchased parts. Never machine the schematic profile section.

Default values in mm are RackDepth 630, FrontAxis 80, RearInset 83 and PostLength 720. BraceLength is derived. The extrusion layout follows these parameters. Hardware, rear brackets, jigs, illustrations and panels are specific to the reference build. Review their positions and regenerate the drawings after changes.

## RATRACK family

| Project | Format | Status |
|---|---|---|
| RATRACK | 19 inch, 2020 | Current prototype |
| RATRACK Max | Larger cabinets with dual-slot 4040, two slots per face | Planned |
| RATRACK Mini | 10 inch | Planned |

Max and Mini have no released dimensions or build files.

[Contributing](CONTRIBUTING.md) · [Manual sources](core/manual) · [Public data policy](PRIVACY.md)

RATRACK is independent of Voron Design. Project-wide licensing is pending. Third-party designs retain their own terms.
