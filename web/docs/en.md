# Getting started {empezar}
> Install Greeny, check that it works and get your first achievement.

## What Greeny is {que-es}
Greeny adds achievements to the games on your Switch. While you play it watches what happens and, when you reach a goal, a pop-up shows with its sound. It also reads your saves and recognizes what you had already done. It also works on a PC, with an emulator: see [On an emulator](#emulador).

- **It only watches.** It doesn't change your games or your saves.
- **It's free.** One person makes it, with help from the players.
- **It works offline.** What you earn is kept on the SD card and uploaded when you're back online.

## What you need {requisitos}
- A Switch with **Atmosphère**.
- An SD card with a few free megabytes.
- Your own games. Greeny doesn't include any.
- The account and the Tesla overlay are optional.

## Install {instalar}
1. Download `greeny-x.y.z.zip` from the website or from GitHub.
2. Copy everything in it to the root of the SD card. If it asks, choose to replace.
3. **Turn the console off and on again.** Sleep mode isn't enough: the part that watches your games starts with the console.
4. Open **Greeny** from the homebrew menu.

! The first time, Greeny checks the installation with you and tells you if anything is missing.

## Your first achievement {primer-logro}
1. In Greeny, open the menu with {L} and go to **Find games** to see which ones have achievements.
2. Check that your version of the game is the one its page asks for. Live achievements need it.
3. Open the game as usual. You don't have to leave Greeny open.
4. Play. The pop-up shows the moment you reach the goal.
5. When the game saves, Greeny looks at your save and sticks the stamps you've earned.

## App buttons {botones}
The buttons that work on each screen are always shown at the bottom. These are the ones in **My games**:

| Button | What it does |
|---|---|
| {L} | Opens the menu |
| {R} | Goes into My Room, Greeny's room |
| {ZL} | Your notifications |
| {ZR} | Your profile and quick settings: account, volume, brightness and airplane mode |
| {X} | Filters the games |
| {Y} | Game details |
| {-} | Changes the view: carousel, grid or list |

## Update {actualizar}
Greeny tells you when there's a new version. You can also look for it in **Help → Check for updates**: it downloads and installs by itself.

If the version changes the achievement system, the app will ask you to turn the console off and on.

# The two kinds of achievements {logros}
> Live and stamp: what they are, when they show and what each one gives.

On the website and in the app you'll see them shortened: **LA** is Live Achievements and **SA** is Stamp Achievements.

## Live achievements {en-vivo}
![You collect 100 coins and the pop-up shows right then](img/en/vivo.jpg 440x265)
They show **while you play**, the instant you reach the goal: collecting 100 coins, beating a boss, clearing a level without falling.

- They give **points** (they raise your level) and **coins** for the Shop.
- They count for the live achievement ranking.
- They need **the exact version** of the game shown on its page.

## Stamp achievements {de-estampilla}
![Greeny reads the save when the game saves and sticks the stamp](img/en/estampilla.jpg 440x265)
They come from **your save**. Every time the game saves, Greeny reads it and sticks a stamp in your Album for each thing you've already done, even if it was years ago.

- Many games have the same achievements here as on Steam, PlayStation or Xbox.
- The ones you get playing with Greeny give **points** for your level. They don't give coins.
- They have their own ranking.
- They almost never depend on the game's version.

## How they differ {diferencias}
| | Live | Stamp |
|---|---|---|
| When they show | Right away, while you play | Seconds after the game saves |
| Where they come from | What happens on screen | Your save |
| Game version | The exact one | Almost always any |
| They give | Points and coins | Points |
| Count what you did before | No | Yes, as “from before” |

A game can have one kind, the other or both.

## Why an achievement came without points {sin-puntos}
Because the goal **was already met** when Greeny started watching. If you open a save that already has 99 lives, the 99 lives achievement shows and stays on your list, but without points or ranking: Greeny didn't see how you got it.

Stamps work the same way: what you already had goes in your Album as **“from before”**.

! A “from before” achievement can't be turned into one with points. That keeps the ranking fair for everyone.

# The Album and the stamps {estampillas}
> How and when Greeny reads your saves.

## When they're added {cuando}
- **While you play.** A few seconds after the game saves, Greeny reads the save and shows you the new stamps. If there are more than three, the rest come together in one pop-up.
- **Many come out live.** If the game saves on its own, like when you finish a level, reach a checkpoint or enter an area, the pop-up shows right there, without closing the game. It sounds like an achievement of its medal. If the game only saves by hand, save it yourself and wait a few seconds.
- **When you complete a game's Album**, a gold stamp shows with the platinum sound.
- **When you close the game.** It checks again, in case something was left.
- **When the console is idle.** If you stay on the HOME Menu, it slowly checks the games it has never looked at. What you had already done goes in as “from before”, with a single pop-up that tells you how many there are.

Save your game to get them: Greeny only sees what was saved.

! If the console shut down right while Greeny was reading a save, it stops checking while you play and the stamps come when you close the game. To let it try again, delete `config/greeny/live_save.txt` from the SD card.

## It's safe for your saves {seguro}
Greeny **never writes** to a save and never uploads it. While you play, it reads the save without opening it, so it doesn't get in the game's way. It only keeps the list of stamps.

## “From before” and the ones that count {de-antes}
- **From before:** it was already in your save when Greeny saw it for the first time. It stays in your Album, without points or ranking.
- **New:** you got it playing with Greeny. It gives 5 to 50 points depending on how rare it is.

If many appear at once in very little time, only the ones that can really be earned by playing count: 4, plus one for every 3 minutes of play. The rest stay as “from before”. That way copying someone else's save is useless.

## What the colors mean {color-estampillas}
A stamp's color tells you how hard it is and how many points it gives.

| Color | Difficulty | Points |
|---|---|---|
| Green | Easy | up to 10 |
| Blue | Normal | 11 to 20 |
| Pink | Hard | 21 to 30 |
| Gold | Extreme | over 30 |

You can see only the ones of one difficulty: in the app, press {Y} inside a game's stamps; on the website, use the color buttons on its page.

## Finding games in the Album {filtros-album}
In the app, press {X} to open the filters: games where you already have stamps, where you have none, complete ones, by type, the ones on your console, and the order. Press {Y} to search by name.

The website has the same filters in **Album → Games with stamps**.

## Turning stamps off {apagar-estampillas}
In **Options → In-game** you can turn off the save check. The ones you already have stay.

# Points, level and rewards {puntos}
> What each thing you earn is for.

## What each thing gives {que-da}
| What you do | Points | Coins |
|---|---|---|
| Live achievement | The achievement's | 5 |
| New stamp | 5 to 50 | — |
| Level up | — | 25 |
| Earn a badge | — | 30 |
| Greeny's missions | — | Depends on the mission |

## Levels {niveles}
Points raise your level. Each level asks for 50 more points than the one before: 50 for the first, 100 for the second, 150 for the third. The first ones come fast and the high ones take work.

## Bronze, silver and gold {bronce-plata-oro}
An achievement's color comes from its points: bronze up to 10, silver up to 25 and gold above that.

## Platinum {platino}
You get a game's platinum when you have **all its live achievements** or **all its stamps**. It shows on your profile.

## Coins and the Shop {monedas}
Coins are spent in the **Shop**: color themes, music, profile pictures, phrases and cards for the achievement pop-up. You only earn them by playing: they can't be bought with money.

## Rankings {rankings}
There are separate rankings so everyone compares like with like:

- **Live achievements:** worldwide, by country and among friends.
- **Stamps:** the same, with the stamps you got playing with Greeny.
- **Ports and homebrew:** they're separate and don't add to the worldwide ranking.
- **Emulator:** live achievements and stamps from the PC each have their own.

# Games and versions {juegos}
> What each game's status means and why the version matters.

## The statuses {estados}
| Status | What it means |
|---|---|
| Perfect | The whole list was tested |
| Playable | You can play and earn achievements; some may still need checking |
| Testing | It has achievements, but they may fail or change |
| Not started | No achievements yet |
| Not playable | It was tried and it can't be done for now |

## Why the version matters {version}
Live achievements look at numbers inside the game. When the game is updated, those numbers move. That's why each game works with **one exact version**.

If yours is another one, **“Achievements off”** shows when you open the game, and the game's page tells you which version you need. Stamps don't usually have this problem.

## Ask for a game {pedir}
In the app, in **Support → Request a whole game**. What you ask for also shows on Greeny's Discord, so others can vote for it, and you get a notification when it's reviewed.

If you own that game, you can help make its achievements: see [Make achievements](#buscador).

## Ports and homebrew {ports}
A port has achievements if it was made with Greeny's SDK. The ones that are ready can be downloaded from **greeny-ports**, on GitHub. Commercial games use your own copy.

- Put each port in its own folder: `sdmc:/switch/sm64/sm64.nro`. No spaces or parentheses in the names.
- Open it by holding {R} while launching a game, or with a forwarder. **Achievements don't work when it's opened from the console's Album.**
- If you move the folder, delete the forwarder and create it again.

# Account and privacy {cuenta}
> It's optional. It gives you a profile, rankings and friends.

## Create the account and link the console {vincular}
1. Create your account on the website, in **Create account**.
2. On the console, press {ZR} and choose to link. A QR code and a 6-letter code show.
3. Scan the QR code with your phone, or type the code on the website, in **Settings → Console**.

## Upload your achievements {sincronizar}
With the console linked, Greeny uploads what's new by itself when you open the app with internet. To do it by hand: **Options → Account → Sync now**.

If you played offline, nothing is lost.

## Who can see your profile {privacidad}
In **Options → Account → Who sees your profile** you choose between everyone, people you follow or nobody. The rest see a lock.

## What data is uploaded {datos}
Your username, the achievements and stamps you get, and your play time. Your saves aren't uploaded. There are no ads, nothing is sold and you can delete your account whenever you want.

# Tesla {tesla}
> See your achievements without leaving the game. It's optional.

## Install and open {abrir-tesla}
Greeny comes with its own overlay. To use it you need **Tesla** (or a menu that works with its overlays) on the console.

With a game open, press {L} + down + {R3} and choose **Greeny**.

## What you can see {ver-tesla}
- The game's achievement list, the missing ones first, with their progress.
- The game's stamps. Press {X} to switch between live achievements and stamps, if the game has both.
- Quick settings for the pop-ups.
- The **Value finder**, if you turned it on.

# On an emulator {emulador}
> Greeny on Windows, with Eden, Citron, Citron Neo, Ryubing or Kenji-NX.

## Set it up {emu-preparar}
It is a separate program, `greeny.exe`, that runs next to the emulator.

![F1 shows your achievements over the game, without leaving it](img/en/panel.jpg 440x248)

1. Extract `greeny-pc-vX.Y.Z.zip` to any folder.
2. Open **greeny.exe** and press the green button at the bottom left. The first time, choose your emulator's program. Greeny turns the connection on for you and turns it off when you close the emulator.
3. Start a game. It connects by itself.

! Prefer to do it by hand? Turn on the **GDB Stub**. In Eden and Citron: **Emulation → Configure → General → Debug**, port 6543. In Ryubing and Kenji-NX: **Options → Settings → Debug**, port 55555. With it on, games stay black until you open Greeny.

## What works on each {emu-trae}
| | Eden, Citron, Citron Neo | Ryubing, Kenji-NX |
|---|---|---|
| Live achievements, with pop-up and sound | Yes | Yes |
| Panel over the game: F1, or {L} + down + {R3} | Yes | Yes (Kenji-NX 2.0.5: F1) |
| Stamps from your save | Yes | No |
| Your Greeny account | Yes | Yes |

Other emulators have not been tested.

## Points and rankings {emu-puntos}
Emulator points are kept apart from console points and have their own ranking. So do emulator stamps: they are counted but give no points, because a save on a PC is easy to edit.

## I can't see the pop-ups {emu-aviso}
Play in a window or in borderless full screen. In **exclusive** full screen, Windows doesn't let another program draw on top: the achievement is saved and you hear it, but you don't see it.

# Make achievements with the finder {buscador}
> Help make a game's achievements. You don't need to know how to code.

## How it works {idea}
Everything you see in a game (coins, lives, the level) is a number stored in memory. To make an achievement we need to know **where** that number is. The finder locates it by elimination: you tell it what the number is now, you change it in the game, you tell it the new one, and so on until very few places are left.

! Use it offline. The finder only reads memory; it never changes it.

## Turn it on {encender}
1. In the app: **Help → Make achievements with us**.
2. Press {Y} to turn the finder on.
3. Open the game and then Tesla: {L} + down + {R3}.
4. Go to **Greeny → Value finder**.

![The finder opens in Tesla, on top of the game](img/en/abrir.jpg 440x274)

## Find a number {encontrar}
![Enter the number you see on screen](img/en/numero.jpg 440x273)
1. Pick a number you can **see and change** whenever you want, like coins.
2. In **Type**, leave **Unknown number** if you're not sure, or `u32`, which is the most common.
3. In **Number you see**, enter what's on screen and press **Start over**.
4. Go back to the game and make it change: grab a coin.
5. Enter the new number and press **It's this number now**.
6. Repeat steps 4 and 5 until there are **12 candidates or fewer**.

To enter the number quickly:

| Button | Changes by |
|---|---|
| D-pad | 1 |
| {L} {R} | 10 |
| {ZL} {ZR} | 100 |
| Right stick | 1,000 |
| {Y} {X} | 1,000,000 |

## If you can't see the number {sin-numero}
A health or energy bar doesn't show its number. Use **What did the number do?** and just answer if it **changed**, **didn't change**, **went up** or **went down** since the last step.

## Things that happen only once {antes-despues}
For “beat the boss” or “opened the door” use the **Before and after** type:

1. Before it happens, press **Snapshot of before**. It keeps how the memory looks.
2. Play a little without it happening and choose **Nothing new**. Do it several times: it removes a huge number of candidates.
3. Make it happen and choose **It happened**.
4. If you can go back (loading the save from before), choose **Back to before**.

## Find pointers {punteros}
The place where the number is changes every time you open the game. A **pointer** is a fixed path that always leads to it. Several in a row make a **chain**:

```
main+0x1A2B3C0 -> 0x10 -> 0x58
```

It reads like this: “start at the game, follow this way, and here's the number”.

When there are few candidates left, press **Find pointers**. It takes a few minutes: you can keep playing and come back later.

## Check chains {comprobar}
A chain can work today by chance and fail tomorrow. **Check chains** tells you which ones are really good, and that's why you have to close the game first.

1. **Close the game completely** and open it again.
2. Load your save and get to **where the number can be seen**. On the main menu, the number may not exist yet.
3. Open the finder and enter in **Number you see** the number **as it is now**. It's probably not the same as before.
4. Press **Check chains**.

### What the result means
| Color and message | What to do |
|---|---|
| Green: “3 of 8 chains give the number!” | Done! Those are kept and uploaded by themselves when you open Greeny |
| Blue: “5 of 8 chains can be read” | They lead somewhere, but the number doesn't match. Change it in the game and check again |
| Red: “0 of 8 chains give the number” | Load your save, where the number can be seen, and repeat. If it's still 0, find pointers again |

With **Before and after** the message changes: “3 of 8 chains say it happened” is good if it already happened; “they're as before” is good if it hasn't happened yet.

! Do it two or three times, closing the game each time. A chain that survives three launches is almost always good.

## The finder's colors {colores}
| Color | What it means |
|---|---|
| Yellow | Working, or keep filtering |
| Blue | There are chains: they still need checking |
| Green | Finished |
| Red | 0 left, or there was an error |
| Orange | You canceled the step; what you had is still saved |

## If it gets to 0 {cero}
- The number you entered wasn't the one at that moment. The previous candidates are kept: fix it and repeat.
- It wasn't that type. Start over with **Unknown number**, or try `f32`, which is for numbers with decimals.
- The game stores something else: 100 coins can be “1 life and 0 coins”, and a time can be in frames.
- Try on the screen where the game **keeps** that number, like the map or the pause menu.

## Send what you found {enviar}
When the check comes out green, it's queued and uploaded when you open Greeny with internet. You can also go to **Help → Make achievements with us** and press {A}: write what it was (for example, “coins”) and send it.

If your find is useful, you get a notification, Greeny points and the **Tracker** badge.

# Troubleshooting {problemas}
> First of all: Help → Diagnostics.

## No achievement shows {no-sale}
1. Open **Help → Diagnostics**. If anything is red, it tells you right there how to fix it.
2. Did you turn the console off and on after installing? Sleep mode isn't enough.
3. Check if the game has achievements in **Find games**.
4. Compare your version of the game with the one its page asks for.
5. Check that pop-ups are on in **Options → In-game**, and that you didn't turn Greeny off for that game.

## “Achievements off” shows {desactivados}
Your version of the game isn't the one the achievements use. Update the game to the version on its page. If yours is newer than Greeny's, tell us in Support: the achievements have to be prepared for that version.

## No stamps show {no-estampillas}
- **Save** the game and wait a few seconds.
- If nothing shows up, close the game and wait on the HOME Menu: Greeny checks it again there.
- Check on its page that the game has stamps.
- If you use several console users, play with the one that has the save.

## My achievements aren't uploaded {no-suben}
Check that the console is linked, that there's internet and that airplane mode is off. Then press **Options → Account → Sync now**: if something fails, it tells you what.

## An achievement doesn't work {reportar}
In **Support → Report a broken achievement**, choose the game and the achievement. They're all reviewed and you get a notification in the app when it's fixed.

# For developers {dev}
> Add achievements to your homebrew or show Greeny's in your project.

## Achievements in your game or port {sdk}
**Greeny's SDK** is a single C file, `greeny.h`, under the MIT license. Your game says what happens and Greeny does the rest:

```
greeny_begin("0500000000000001");
greeny_stat("stars", save.stars);
greeny_event("secret_room");
greeny_end();
```

If Greeny isn't installed, every call does nothing. The full guide is on GitHub, in the `sdk` folder.

## Show the achievements in your menu or launcher {integrar}
Greeny leaves text files in `sdmc:/config/greeny/` that any homebrew can **read**:

| File | What's in it |
|---|---|
| `unlocked/<ID>.txt` | The achievements earned |
| `progress/<ID>.txt` | The progress of the missing ones |
| `info/<ID>.txt` | Names, descriptions and points |
| `played/<ID>.txt` | The last time it was opened |

We only ask you to show **“Achievements by Greeny”** and not to write to those files. The details are in `INTEGRATIONS.md`, on GitHub.

# Frequently asked questions {preguntas}
> What people ask us the most.

## Can I get banned? {ban}
Greeny doesn't change your games, but the risk is in using custom firmware, with or without Greeny. Use **emuMMC** and don't connect that console to Nintendo's servers.

## Does it slow the game down? {rendimiento}
No. It looks at a few numbers a few times per second. It uses about 1.6 MB of system memory and none of the game's.

## Do I need Tesla? {necesito-tesla}
No. Pop-ups show anyway. Tesla is only for seeing the list without leaving the game and for the finder.

## Can I use my old save? {partida-vieja}
Yes. Live achievements count from when Greeny is installed; what you had already done goes in the Album as “from before” stamps.

## Is it open source? {codigo}
In part. The SDK is MIT and the Tesla overlay is GPL-2.0. The rest is closed so the ranking stays fair.

## Does it work on emulators? {emuladores}
Yes, on Windows, with Eden, Citron, Citron Neo, Ryubing and Kenji-NX. The steps are in [On an emulator](#emulador).

## Does it work on Switch 2? {switch2}
It works where Atmosphère works, which today is the first Switch family: standard, Lite and OLED.
