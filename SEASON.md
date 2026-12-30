# The season: seven lamps

**This page gives away every ending.** It's the working plan for the episodes that aren't built yet, so that anybody can pick it up from here.

| | | |
|---|---|---|
| 1 | The Island With Knees | made |
| 2 | The Market Under the Tide | made |
| 3 | The Jinni Who Wouldn't Come Out | made |
| 4 | The City That Whispers | made |
| 5 | The Captain Who Wasn't Lost | made |
| 6 | The Garden of Borrowed Shadows | planned below |
| 7 | The Shortest Way | planned below |

## What it's all about

The lamps were never lost. **Each one went to somebody sitting alone in the dark.** Nobody says so before the seventh episode. A player may well notice earlier, and that's better.

Each voyage has one place, one trick, one friend who comes to visit afterwards, and one new thing the goat eats. Six to ten minutes. It starts from the living town and ends with one more light in the lighthouse.

- The most important moment is always something you *do*.
- People talk while you walk. The controls are only taken away for a few seconds at a time.
- Clever tries work, and somebody remarks on them. Nobody is ever really punished.
- Nobody should have to ask "where do I go?"
- Everybody stays plain: a good shape, two or three flat colours, a scarf or a cap or a turban. No badges, no patterns.

The goat has eaten a map. Then he eats a bubble (2), a thimble (3), an echo (4), a compass (5) and his own shadow (6). In the seventh he's asleep, because he's finally full.

## 3. The Jinni Who Wouldn't Come Out · الجنّي الذي لا يخرج

Made. It's described in [PLAN.md](PLAN.md). What came out differently from the first idea: the bottle is on Daoud's shelf in the old yard and not on a windowsill, and he doesn't come out because he's cross. He comes out, sees thirty people, and goes back in. What gets him out for good is that they all sit down and wait.

**Afterwards** the bottle stays on the shelf with its door open. By day you can knock, and he comes. At dusk he walks down to the fig tree like anybody else and sits on the red cushion. The third lamp was in the bottle with him.

## 4. The City That Whispers · المدينة الهامسة

**Begins:** the carpet from the market is restless at sunset.

Made. Ten parts, about sixteen minutes if you listen to everybody and twelve if you don't.

- Out on the water you pass four boats full of people shouting at each other about nothing. They come out to sea to do it.
- Slippers for you, socks for the goat. If anything goes *clink*, everybody holds still and is furniture. Tamra is a teapot. That's the one rule, and you use it all night.
- Three children: Nagham, who has a drum she's never heard; Nadim, who can't sneeze; Hams, who is small and says what he thinks. Over the roofs, past a man who listens for a living, across the square under dust sheets while somebody counts them.
- The goat eats an echo out of the well. It's nineteen years old and it says *good morning*. He gives it back when he's asked to say aah.
- Up through the grass, over the chin, past a sneeze, to a spring that tastes of salt. **It isn't a spring.**
- In his ear you breathe in for as long as you dare. The first time it goes in at one ear and out at the *other*. So you ask him quietly, and he says yes. He's awake.
- He's been lying still so as not to wake *them*. Warda, who said good morning on the first day and never spoke again, says it again.
- Then the goat pulls the hats off the bells by a loose thread, from a flying carpet.

**Afterwards** he lives in our bay, with his feet in the sea. At sunrise he says good morning, and the street says it back. His name is Mishmish, which is Apricot. The lamp was in his hand: somebody your size put it there, the night he lay down.

## 5. The Captain Who Wasn't Lost · القبطان الذي لم يَضِع

**Begins:** a bottle in the sand by the well, with a letter in it. "Day 14,611. Calm. No land in sight."

Made. Nine parts, about ten minutes. It's described in [PLAN.md](PLAN.md). What came out differently from the first idea: his crew don't throw water past the windows. Mawja, who's small and has never seen the sea, plays it on a sieve full of chickpeas, and everybody else rocks the ship. The big moment isn't the haul. It's him coming on deck, and it isn't blue.

- He did wonder. About the camels.
- He borrowed the compass from a lady, the night he sailed. She laughed at his hat.
- It only ever pointed at the hill. The lighthouse is behind the hill. When the goat brings the compass up again it points at Sitti, and she says it never would point north. Nobody explains that. The seventh episode can use it.

**Afterwards** the ship's moored in the little bay east of the quay with her plank down. You can go aboard. The lamp was in his cabin, where nobody was to know that he'd been sitting up.

## 6. The Garden of Borrowed Shadows · حديقة الظلال المُعارة

**Begins:** the door that stands by itself in the desert is open.

- Pale and quiet. Only what's in shadow has been painted; the rest is bare paper, and you can't stand on paper. **The goat carries the lamp, so when he moves, the ground moves.** The goat button changes which of you you're steering.
- The people here are shadows without anybody in front of them. They're the ones people outgrew: Jiddo as a boy, still playing tag. The Sultan at six. Sitti at the wheel of a ship.
- The goat has eaten his own shadow, and is very pleased with himself.
- If you take the lamp home it gets dark here. So they come home with you, by its light.

**Afterwards** Jiddo's shadow is a boy's, and runs ahead of him. Simsima's wears a crown.

## 7. The Shortest Way · أقصر طريق

**Begins:** the goat points at home. At Sitti's door.

- The seventh lamp came back the same night they all blew away, and sat with her. She didn't like to say.
- She has kept the light for forty years, so she's the one person in Port Marjan who has never *seen* it from the sea.
- All season people have been building something on the beach, and nobody would say who it was for. It's a small ship called *The Rose*, and it's for her. Nobody liked to ask her. She knew. She lives in a lighthouse.
- Go round and knock. Everybody takes a turn at the light, for one night.
- You sail out, the three of you. Then: **"Turn *round.*"**
- Nothing impresses her. It's been a joke since the first minute. The last picture is her face.
  "So *that's* what it looks like."
- The goat's asleep. He's full.

Then the names, and after that the town is yours for as long as you like. If there's ever a second season, it's the world that comes to *her*: you can see that light from a long way off.

## How an episode is made

- `game/src/season.js` runs it. Write `game/src/epN.js` and raise `MADE`.
- It exports `invite(G)`, which says where in the town it begins (`at`, `label`, `says`, `hint`, `tick`), and `parts`, a list of `async (G, resumed) => …`. Each part has to be able to set itself up from nothing, because that's how you stop in the middle and carry on tomorrow. The first one gives back the controls (`G.lock(true)` came before it) and opens the iris.
- `troupe.js` borrows people from their evening. `put` stands them somewhere, `walk` sends them, `chat` lets them talk while everybody goes on walking, `each` runs every frame until you call what it returns, `when` does something once. `done` gives them back.
- Say what to do, always: `G.aim('Climb up to his *nose*', place, { way })` the moment she can move, and `G.aim()` when it's done. A `thing` with `pri: 2` or more speaks for itself, with `aim: '…'` if its button isn't plain enough. Then `node tests/guide.cjs 13 0 9` has to finish the episode knowing nothing else.
- End with `season.home(n, lines, …)`, which lights the lamp.
- `?ch=9` starts episode two, `?ch=10` episode three, and so on. Write the steps for `tests/tale.cjs` as you go (`tests/tale4.js` is the pattern) and look at the strip of pictures: nothing else shows so quickly that somebody has their back to you. `&part=2` begins at the third part, `&manual` lets a script turn the clock.
- Things that stand between the lens and what matters can be made to melt: `defines: { NEAR: 2 }` in `paint.js`, within two metres.
- A camera has to look for room before it stands anywhere: `roomy` in `stalls.js` tries a few directions and takes the freest. Check every picture in an upright phone shape as well.

## Where it stopped

Five are made and finished. The sixth is begun and put away on the branch `episode-six`: its garden, the first scenes and its own plan (`EPISODE-SIX.md`) are there, and none of it is in the game. It hasn't got a guide yet.

## Still to do

**In the town**
- Umm Thamaniya's stall at the harbour steps, some evenings. Idris telling everybody about the bite he had. The goat hiccupping a bubble now and then.
- The ship on the beach growing by one stage with every lamp.
- A rumour that starts with Simsima and comes back bigger than she told it.
- The day it rains, when everybody runs *out*.
- Shade cloths over the stair street. A procession with lamps.

**Things that aren't right yet**
- On a phone held upright the rooms show a lot of ceiling and floor.
- The goat can stand on the small fountain's flower.
- There's a thin line along the crest of the great dune.
- The big slide can't end in the sea.
- Now and then somebody's feet are a few centimetres inside a kerb.
- Once, in a test, a single picture had the whole sea flash white. It hasn't been seen since and isn't explained. The sweep of the lighthouse beam is the first thing to look at.

**Not tried**
- A real phone. Everything has only been played on a computer, and in a window the shape of a phone.
- Nobody has *listened*. The sound has been measured, not heard.
- Whether somebody who isn't a machine finds the guide clear. The test that only follows the guide has finished all five voyages, wide and upright.
- `tests/play.cjs` stops after the first voyage. Episode four has `tests/tale.cjs`, which could play the others too if somebody wrote down the steps. Episodes two and three were played through by other scripts, a part at a time and in long stretches, wide and upright, once with a player who does everything and once with one who never touches anything.
