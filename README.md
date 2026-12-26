# RATRACK

**A modular 16U, 19-inch rack built from 2020 extrusion.** The current reference is the Fusion-based F03.5 core. It uses 22 straight cuts, a single printed corner bracket design and four replaceable feet. Panels are optional.

[Assembly guide in German](core/AUFBAU.md) · [Download STEP](core/RATRACK.step) · [Fusion source](core/fusion/RATRACK.py) · [BOM](core/BOM.html) · [Drill guides](core/jigs) · [Printable parts](core/print)

![Open 16U RATRACK frame with four rail posts and two side crossmembers](core/frame.png)

## Choose a rack

| Project | Format | Frame | Status |
|---|---|---|---|
| RATRACK | 19 inch, 16U | 2020 I-type slot 5 | F03.5 prototype |
| RATRACK Max | Larger cabinets | Dual-slot 4040, two slots per face | Planned |
| RATRACK Mini | 10 inch | To be selected | Planned |

Max and Mini have no released dimensions or build files. [F04.2 side panels](panels) are a separate enclosure study for the standard frame only.

## Build the reference

The aluminium frame measures 530 × 630 × 760 mm. Allow 558 × 630 × 771 mm with feet. Four Penn Elcom R0863/2MM-16 strips provide 500 mm between mounting planes. Download the BOM and open it locally for supplier links. Check current prices before ordering.

**No tested load rating.** The frame has no integrated anti-tip device. Provide suitable independent restraint before using slide-out equipment. Confirm joint fit on offcuts before drilling a full set.

Run the Fusion source as a Python script in Autodesk Fusion. It creates a new design. The STEP and generator use simplified commercial part envelopes. Use the actual profile and hardware drawings to confirm threads, lip engagement and clearances. Never machine an extrusion from its schematic section.

The reference uses RackDepth 630, FrontAxis 80, RearInset 83 and PostLength 720 in mm. BraceLength is derived. The extrusion layout follows these parameters. Hardware, rear brackets, jigs and panels are sized for the reference build. Regenerate and verify these before using other sizes. Run python core/check.py from the repository root to check the print meshes and jig centres.

## History and rights

The [previous SolidWorks design](https://github.com/NekolasxD/RATRACK/tree/aa7027dcfcf8b100e2ec08fc31df3b14fb0e7919) remains available for comparison. The cad and docs directories at the root and their regression scripts cover that earlier generation. Do not mix their drilling dimensions with F03.5.

[Contributing](CONTRIBUTING.md) · [Public data policy](PRIVACY.md) · [Licensing review](docs/licensing-review.md)

RATRACK is independent of Voron Design. The repository has no project-wide open-source licence yet. Third-party designs retain their own terms.
