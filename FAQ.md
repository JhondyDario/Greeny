# Greeny Achievements — Technical FAQ

Answers to the questions we get most often on Discord and in forums. For step-by-step guides, see the
[documentation](https://jhondydario.github.io/Greeny/docs/en/).

## How much RAM does it use?

Very little. The part that runs in the background, while you play, uses **about 1.6 MB** of system memory in
total (code plus memory). It takes nothing from the game's own memory.

- The **Greeny app** only uses memory while it is open, like any other homebrew app.
- The **Tesla overlay** only uses memory while Tesla is open.

There is no noticeable effect on performance or battery. Greeny only reads a few values a few times per
second.

## Is Greeny open source?

Not fully. **Greeny is free, with open integration formats.** The core is closed to protect fair rankings: if
the achievement definitions and the code were public, faking achievements would be trivial. What is open:

- the **file formats** any homebrew can read to show Greeny achievements ([INTEGRATIONS.md](INTEGRATIONS.md));
- the **Tesla overlay**, open source under GPL-2.0 (its source ships with every release);
- the list of **third-party components** we use ([THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)).

- the **[Greeny SDK](sdk/)**, MIT licensed, so homebrew and ports can add their own achievements.

### Why isn't it fully open yet?

- **Fair rankings come first.** Greeny has public rankings and profiles. While the project is this young, the
  checks that stop fake achievements are still being built. Publishing all the code now would make cheating
  much easier before those checks are ready, and the rankings would stop meaning anything.
- **It is a new, one-person project.** Opening a project well (clear license, contribution rules, review of every
  file) takes time. We would rather do it right than rush it.
- **The achievement definitions are the community's work.** Each game takes hours of research. They stay
  protected so nobody can copy the whole catalog and publish it as their own.

### Will it be opened in the future?

That is the plan, step by step: first the **SDK** (already open, MIT), then more of Greeny as the anti-cheat checks
and the community grow. The achievement definitions, the name and the artwork will stay protected.

### Can I contribute now?

Yes, and you don't need the source code for most of it: test new games, find the values for new achievements,
report achievements that don't work, suggest ideas, translate, or build an integration
([INTEGRATIONS.md](INTEGRATIONS.md)). Join us on [Discord](https://discord.gg/4KU8C9bEHy).

## Does it track achievements in homebrew (.nro) games?

Yes, if the game supports it. With the **[Greeny SDK](sdk/)** (one C file, MIT) a homebrew game or port reports
what happens and Greeny shows the achievements as for any other game. The first one is the Switch port of
sm64ex ([example](sdk/ejemplos/sm64ex)). These achievements show with a **Port** tag and don't add points to
the global ranking.

If you make homebrew and want achievements, tell us on [Discord](https://discord.gg/4KU8C9bEHy).

## Does Greeny read my saved games?

Yes, since version 1.0.8. That is how stamp achievements work: what you did years ago counts too. See the next question.

## What is the Album?

Greeny has two kinds of achievements:

- **Live achievements (LA)** pop while you play, the moment you do it. They give you points and raise your level.
- **Stamp achievements (SA)** are the ones in your own saved games, no cheating. Every time the game saves, Greeny reads your save
  and sticks a stamp in your Album for everything you have already done, even if it was years ago. Most games bring the official achievements
  they have on Steam, PlayStation or Xbox, plus some made by Greeny.

Stamps have their own ranking and also raise your level. The ones you get playing with Greeny on your console count there; the ones you already had
stay in your Album as *from before*.

Greeny only **reads** the save. It never writes to it and never uploads it. While you play, it reads the save without opening it, so it doesn't get in the game's way.

## Why did an achievement give me no points?

If you already met a goal before Greeny started watching (for example, you already had 99 lives), you still get
the achievement and its pop-up. It is marked as *already had*, though, and gives **no points** and does not
count for rankings.

## Does it work on emulators (Ryubing, Eden, Citron…)?

On Windows, with **Eden**, **Citron**, **Citron Neo**, **Ryubing** and **Kenji-NX**: a separate program shows the live achievements over the game and has a panel to check them.
Eden and Citron also get stamps. The steps are in [emulators/](emulators/). Other emulators have not been tested.

Points earned on an emulator are kept apart and have their own ranking.

## Does it work on Switch 2?

Greeny runs wherever **Atmosphère** runs. Today that means the original Switch family (Switch, Switch Lite,
OLED). When homebrew becomes possible on Switch 2, we will look into it.

## Online achievements?

It is planned: achievements for playing online that are compatible with fan-made alternative online services. There is no date
yet; announcements will be on Discord and on the website.

## Is it safe? Can my console get banned?

Greeny does not modify your games or your saves: it only **reads** a few values while you play. The usual
custom firmware advice still applies, as it does for any homebrew:

- use **emuMMC**,
- keep your custom firmware **offline from Nintendo's servers**,
- only download Greeny from the
  [official releases](https://github.com/JhondyDario/Greeny/releases/latest).

## Which games are supported?

The full, always up-to-date list is on the website's
[Games](https://jhondydario.github.io/Greeny/#/juegos) page. Each game shows its status: *Not started*,
*Testing*, *Playable* or *Perfect*. New games arrive through the catalog, with no app update needed.

## A game has achievements but none unlock

Achievements are made for **one version of each game**. If yours is different, Greeny tells you when the
game starts ("Achievements off"). Update the game to the version shown on its page on the website.

If the version matches and something still does not unlock, report the achievement from the app or the
website. We look at every report.

## I want my homebrew or launcher to show Greeny achievements

Read **[INTEGRATIONS.md](INTEGRATIONS.md)**. It lists the files you can read and what credit to give.
