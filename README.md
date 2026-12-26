<div align="center">

<img src="web/img/logo.png" alt="Greeny Achievements" width="380">

**Achievements for the games you already play on your Nintendo Switch.**<br>
Pop-ups while you play, a profile, rankings with friends, and a small green friend who lives in the app.

[Download](https://github.com/JhondyDario/Greeny/releases/latest) ·
[Website](https://jhondydario.github.io/Greeny/) ·
[Games](https://jhondydario.github.io/Greeny/#/juegos) ·
[Documentation](https://jhondydario.github.io/Greeny/#/docs) ·
[Discord](https://discord.gg/4KU8C9bEHy)

[![Version](https://img.shields.io/github/v/release/JhondyDario/Greeny?label=version&color=2FA63B)](https://github.com/JhondyDario/Greeny/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/JhondyDario/Greeny/total?color=2FA63B)](https://github.com/JhondyDario/Greeny/releases)
[![Discord](https://img.shields.io/badge/discord-join-5865F2)](https://discord.gg/4KU8C9bEHy)

<img src="docs/img/wonder_achievement.gif" alt="An achievement unlocking in Super Mario Bros. Wonder" width="49%"> <img src="docs/img/smash_achievement.gif" alt="An achievement unlocking in Super Smash Bros. Ultimate" width="49%">

</div>

## What makes it different

**Achievements you can trust.** Greeny follows the game while you play and unlocks each achievement the moment you
earn it, not by guessing later. Every game shows its real state: *Perfect* (the full list was tested), *Testing*,
or *Not available*, so you always know what you are getting. Ports never add points to the global ranking.

**Your old saves count** (coming in 1.0.8). Close a game and Greeny reads your save, then adds a stamp to your *Album* for everything you
have already done, even if it was years ago. Hollow Knight, The Witcher 3, Hades, Stardew Valley, Sonic Frontiers and 45 more
bring their official achievements; Super Mario Odyssey, both Zeldas, Metroid Dread and 24 more have their
own. So do 16 ports, read from their saves on the SD card. 4434 stamp achievements in 95 games, with their own ranking.

**Made with players.** Something didn't unlock? Report it from the app or the website. When it gets fixed, you get a
notice. Testers on Discord try new games before anyone else.

**A catalog that keeps growing.** 23 games are *Perfect* today, with 863 achievements between them, and 137 more
are on the way. Every game has at least 31 achievements: real goals from the game, plus a few for how you play it
(sessions, hours, coming back).

**Greeny, your pet.** Open *My Room* and Greeny is there: celebrating your achievements, handing out missions,
taking a walk, dancing to your music, or asleep if you haven't visited in a while. Missions and daily visits give coins
for the shop: themes, music, profile photos and phrases.

<p align="center"><img src="docs/img/my_room.webp" alt="Greeny celebrating in My Room" width="80%"></p>

## Games

<table>
<tr valign="top"><td>

| Switch | |
|---|--:|
| Super Mario 3D World + Bowser's Fury | 76 |
| Mario Kart 8 Deluxe | 54 |
| Super Smash Bros. Ultimate | 44 |
| Mighty Morphin Power Rangers: Rita's Rewind | 44 |
| Overcooked! 2 | 38 |
| Mario Strikers: Battle League | 38 |
| TMNT: Shredder's Revenge | 37 |
| Super Mario Bros. Wonder | 35 |
| Dragon Ball FighterZ | 35 |
| Super Mario Party Jamboree | 34 |
| Luigi's Mansion 3 | 34 |
| Mario Tennis Aces | 34 |
| Nintendo Switch Sports | 31 |
| MARVEL Cosmic Invasion | 31 |

</td><td>

| Ports | |
|---|--:|
| Super Mario 64 | 46 |
| Super Metroid | 33 |
| Celeste Classic | 32 |
| Sonic Mania | 32 |
| Zelda: A Link to the Past | 31 |
| Cave Story | 31 |
| Perfect Dark | 31 |
| Mega Man X | 31 |
| Doom | 31 |

</td></tr>
</table>

The [Games page](https://jhondydario.github.io/Greeny/#/juegos) has the full catalog and the state of each game.

## Install

1. Download `greeny-x.y.z.zip` from [Releases](https://github.com/JhondyDario/Greeny/releases/latest).
2. Extract it to the root of your SD card.
3. Restart the console and open **Greeny** from the homebrew menu.

Needs a Switch running Atmosphère. After that, the app updates itself.

<details>
<summary><b>More from the app</b></summary>

<br>

| | |
|---|---|
| <img src="docs/img/app_achievements.jpg" alt="Achievement grid for a game"> | <img src="docs/img/app_game.jpg" alt="Game page with rankings and comments"> |
| Every achievement, with its medal, points and progress. | World, country and friends rankings, plus comments. |
| <img src="docs/img/tesla_in_game.jpg" alt="Greeny in Tesla over a game"> | <img src="docs/img/app_profile.jpg" alt="Player profile"> |
| Check your progress mid-game with the Tesla overlay (optional). | Your profile: level, points, badges and friend code. |
| <img src="docs/img/jamboree_achievement.gif" alt="An achievement unlocking in Super Mario Party Jamboree"> | <img src="docs/img/sm64_port_achievement.gif" alt="An achievement unlocking in the Super Mario 64 port"> |
| Super Mario Party Jamboree. | The Super Mario 64 port. |

English, Spanish, French, Portuguese, Russian, Simplified Chinese and Polish, achievements included.

</details>

## Ports and homebrew

Make a homebrew game or a port? Add one C file, [`greeny.h`](sdk/greeny.h) (MIT), report what happens
(`greeny_stat("stars", 70)`, `greeny_event("boss_beaten")`), and tell us which achievements you want. Your players get
the same pop-ups, profile and app as retail games. Guide: [Greeny SDK](sdk/).

Ready-made ports with Greeny: [greeny-ports](https://github.com/JhondyDario/greeny-ports) (Cave Story, Celeste
Classic, Sonic Mania, Super Metroid, Zelda: A Link to the Past, Perfect Dark, Mega Man X, Doom) and
[greeny-sm64](https://github.com/JhondyDario/greeny-sm64). Commercial games use your own copy.

## Questions

<details>
<summary><b>Does Greeny change my games or saves?</b></summary>

No. It only watches what happens while you play. In the background it uses about 1.5 MB of system memory and
nothing from the game.
</details>

<details>
<summary><b>Do I need an account?</b></summary>

No. You only need one for the online profile, rankings, comments and friends.
</details>

<details>
<summary><b>Is it safe to play online?</b></summary>

Greeny works offline and online. Any console with custom firmware risks a ban on Nintendo's online services, with or
without Greeny. Many players keep homebrew on a separate emuMMC.
</details>

<details>
<summary><b>Is Greeny open source?</b></summary>

Partly. The core stays closed so the rankings stay fair. The [SDK](sdk/) is MIT, the Tesla overlay is GPL-2.0, and
any homebrew can read Greeny's data ([INTEGRATIONS.md](INTEGRATIONS.md)). Details in the [Technical FAQ](FAQ.md).
</details>

<details>
<summary><b>What's next?</b></summary>

Achievements from save files, many more games, group achievements with friends, hardcore achievements, emulator and
PC port support, and achievements for fan-made online services.
</details>

## Support

Greeny is free and made by one person. A star, a share or a report on Discord already helps.
If you want to donate, write your Greeny username in the note and you'll get the donor badge on your profile
(it's only a badge, no gameplay advantage).

<a href="https://www.paypal.com/donate/?hosted_button_id=B82PT4TEHBG3G"><img src="https://img.shields.io/badge/donate-PayPal-00457C" alt="Donate with PayPal"></a>

## License

Free for personal use. © Jhondy, all rights reserved; see [LICENSE](LICENSE). The SDK is MIT, the Tesla overlay is
GPL-2.0, and third-party components are listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

<sub>Greeny is a fan project, not affiliated with or endorsed by Nintendo. All trademarks belong to their owners.</sub>
