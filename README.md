# PCB Heart Gift Project

A Valentine's-style heart-shaped PCB gift with a decorative 3D-printed case, animated LEDs, and two selectable DFPlayer Mini audio tracks.

## Features

- Heart-shaped PCB with dual LED controls
- MicroPython firmware for an RP2040-class board
- DFPlayer Mini audio playback over UART
- Two audio tracks selectable with a button
- Pulsing LED animation from a second button
- STEP, STL, 3MF, DXF, and Gerber manufacturing files

## Project Files

| File | Description |
| --- | --- |
| `main.py` | MicroPython firmware for the controller, LEDs, buttons, and DFPlayer |
| `Heart_Gift_PCB_Gerber_Files.zip` | PCB Gerber, drill, assembly, and pick-and-place files |
| `heart_outline.dxf` | 2D heart outline |
| `heart_case_bottom.step` | Parametric bottom case model |
| `heart_case_bottom.stl` | Sliced/printable bottom case mesh |
| `heart_case_lid.step` | Parametric lid model |
| `heart_case_lid.stl` | Sliced/printable lid mesh |
| `Heart_Case_Qidi_Q2_Print_File.3mf` | Prepared Qidi Q2 3MF print file |

## Firmware Behavior

On startup, the firmware:

1. Initializes UART 0 at 9600 baud
2. Configures the DFPlayer Mini
3. Sets the playback volume to 30
4. Plays track 1

The buttons use active-low inputs with internal pull-ups:

| Input | GPIO | Action |
| --- | --- | --- |
| Button 0 | GP2 | Runs the LED pulse animation three times |
| Button 1 | GP29 | Cycles between tracks 1 and 2 |

The left and right LEDs are connected to GP3 and GP4 and controlled with 16-bit PWM.

## DFPlayer Setup

The firmware sends DFPlayer commands using UART 0:

- TX: GP0
- RX: GP1
- Baud rate: 9600

Place audio files on a FAT32-formatted microSD card and name or number them so tracks 1 and 2 are addressable by the DFPlayer. The firmware plays track 1 at startup and switches to tracks 1 and 2 when button 1 is pressed.

Connect the DFPlayer's TX to GP1, RX to GP0, and ensure that all devices share a common ground. Use only a compatible logic level and supply arrangement for the controller and DFPlayer.

## Installation

1. Install MicroPython on a compatible RP2040 board.
2. Copy `main.py` to the board as the startup file.
3. Build or order the PCB from `Heart_Gift_PCB_Gerber_Files.zip`.
4. Prepare tracks 1 and 2 on a DFPlayer microSD card.
5. Assemble the PCB, DFPlayer, LEDs, and buttons.
6. Print the case from the STL files or open the 3MF file in your slicer.

## Manufacturing

The Gerber ZIP contains separate copper, solder mask, silkscreen, profile, paste, drill, assembly, and bill-of-materials-style output files in folders produced for PCB fabrication. Upload the Gerber ZIP directly to a compatible PCB manufacturer and confirm the final board dimensions and component placement before ordering.

The STEP files are the recommended source for modifying the case. Use the STL or 3MF file for slicing and printing.
