# Greeny for emulators

The same achievements as on the Switch, in **Eden**, **Citron**, **Citron Neo**, **Ryubing** and **Kenji-NX** on Windows. It is a separate program, `greeny.exe`, that runs next to the emulator. It never changes the game or your save file.

<img src="../docs/img/pc_logro.webp" alt="An achievement unlocked in Mario Kart 8 Deluxe on Eden">

> Ryubing is the project that continues Ryujinx.

## Download

Get `greeny-pc-vX.Y.Z.zip` from the [releases page](https://github.com/JhondyDario/Greeny/releases). `greeny-x.y.z.zip` is the one for the console.

## Set up

1. Unzip the folder anywhere.
2. Open `greeny.exe` and press the green button at the bottom left. The first time, choose your emulator's program. You can add more than one: the arrow next to the button lets you choose which to open.
3. Start a game. It connects by itself.

Greeny turns the emulator's connection (the **GDB Stub**) on for you, and turns it off when you close the emulator.
Before the first change it keeps a copy of the emulator's settings next to them, ending in `.greeny`.

Did you open the emulator yourself? The green button says **Connect**: it closes the emulator and opens it again, connected.

To do it by hand, turn on the GDB Stub and open Greeny before the game:

| Emulator | Where | Port |
|---|---|---|
| Eden, Citron, Citron Neo | Emulation > Configure > General > Debug > Enable GDB Stub | 6543 |
| Ryubing, Kenji-NX | Options > Settings > Debug > Enable GDB Stub | 55555 |

With the GDB Stub on and Greeny closed, games stay black. Open Greeny or turn it off.

## What you get

| | Eden, Citron, Citron Neo | Ryubing, Kenji-NX |
|---|---|---|
| Live achievements, with notice and sound | Yes | Yes |
| Panel over the game (F1, or L + down + R3) | Yes | Yes (Kenji-NX 2.0.5: F1 only) |
| Stamps, read from your save file | Yes | No |
| Your Greeny account | Yes | Yes |

- The Greeny window has your games, the game finder, the Album, rankings, the community, missions, the Shop, alerts and your profile. A short introduction opens the first time, and you can skip it.
- It works with a controller, the keyboard or the mouse, in English, Spanish, French, Polish, Brazilian Portuguese, Russian and Simplified Chinese.
- Emulator points are kept apart from console points and have their own ranking.
- Stamps earned on an emulator go to your account too, apart from the console ones: they are counted, but give no points, because a save file on a PC is easy to edit.

| | |
|---|---|
| <img src="../docs/img/pc_panel.webp" alt="Greeny's panel open over Mario Kart 8 Deluxe in Eden"> | <img src="../docs/img/pc_logros.webp" alt="Achievement grid of Super Smash Bros. Ultimate in Greeny for Windows"> |
| Press F1 to see what you have and what is left without leaving the game. | Every achievement, with your progress. |
| <img src="../docs/img/pc_estampillas.webp" alt="Stamps of Super Smash Bros. Ultimate in Greeny for Windows"> | <img src="../docs/img/pc_juego.webp" alt="Mario Kart 8 Deluxe page in Greeny for Windows, with what comes next and your screenshots"> |
| Stamps read from your save. | Each game, with what comes next and your screenshots. |
| <img src="../docs/img/pc_comunidad.webp" alt="Community goals in Greeny for Windows"> | <img src="../docs/img/pc_rincon.webp" alt="My Room at night in Greeny for Windows"> |
| Community goals that give coins to everyone. | My Room, on your PC too. |

## Full screen

Notices and the panel show in a window or in borderless full screen. In **exclusive** full screen Windows does not let another program draw on top: the achievement is saved and the sound plays, but you will not see it.

## Another emulator

If it has a GDB Stub, add its port and name to `emuladores.txt`.

## Something fails

Open an issue and attach `greeny.log`.
