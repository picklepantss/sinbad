# The season: seven lamps

**This page gives away every ending.** It's the working plan for the episodes that aren't built yet, so that anybody can pick it up from here.

| | | |
|---|---|---|
| 1 | The Island With Knees | made |
| 2 | The Market Under the Tide | made |
| 3 | The Jinni Who Wouldn't Come Out | planned below |
| 4 | The City That Whispers | planned below |
| 5 | The Captain Who Wasn't Lost | planned below |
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

**Begins:** the bottle you brought home from the market is on a windowsill in the evening, glowing a little and snoring.

- Everybody rubs it. Nobody has ever *knocked*.
- The goat eats a thimble, and the two of you are thimble-sized. (Nothing in the game hands him one yet. Nasrin the weaver would have one.) The table top is a landscape, and there's a cat's eye at the glass as big as a door.
- Inside is a palace, and a jinni in slippers who grows and shrinks with how he feels. He thinks he's been forgotten.
  "They tell your story every week." "...Do they get it *right?*" "There's a bit with a camel." "There was no *camel.*"
- He won't come out, so the bottle has to go. **Run inside it, like a wheel,** and roll it through the town at ankle height, past feet and cats and down the steps, to the fig tree where people are sitting.
- Dunya is telling his story, and telling it wrong. He can't bear it. He comes out to correct her.
- Hers is better. He keeps the camel.

**Afterwards** he's at the tea place in the evenings. The third lamp was in the bottle with him.

## 4. The City That Whispers · المدينة الهامسة

**Begins:** the carpet from the market is restless at sunset.

- You fly there at dusk. The streets are padded, the bells are stuffed with wool, and everybody whispers, because there's a giant asleep under them. His profile *is* the skyline.
- Three children sneak out of their windows and fall in behind you, in a line. This is the sneaking episode: waiting, signalling, holding a gate for each other, over the wall and through the laundry.
- The goat eats an echo. After that you can put a bleat wherever you like, and the hush-guards go and look at it.
- You reach his ear, and **you shout.**
- He's been awake for years. He's been lying still so as not to disturb *them*.
- The noise comes back to the city all at once.

**Afterwards** there's a new hill beyond our dunes, with a nose, and his feet in the sea. The lamp was with him.

## 5. The Captain Who Wasn't Lost · القبطان الذي لم يَضِع

**Begins:** the ship that's stranded out in the desert has moved. There's a keel track in the sand, and it goes to the foot of the great dune.

- Captain Dalil won't ask the way. His crew love him, so they throw buckets of water past the windows and rock the lamps.
- He borrowed Sitti's compass forty years ago.
- The goat eats the compass. Now he's a magnet: pots follow him, then anchors, and he tows the ship up the great dune.
- "...Which way?" He asks the goat first. It's easier.
- **The ship goes over the top and surfs down into the sea.** "I wasn't *lost.* The *sea* was."

**Afterwards** there's another sail in the harbour. The lamp was in his cabin, where nobody was to know that he'd been sitting up.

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
- End with `season.home(n, lines, …)`, which lights the lamp.
- `?ch=9` starts episode two, `?ch=10` episode three, and so on. `&part=2` begins at the third part, `&manual` lets a script turn the clock.
- Things that stand between the lens and what matters can be made to melt: `defines: { NEAR: 2 }` in `paint.js`, within two metres.
- A camera has to look for room before it stands anywhere: `roomy` in `stalls.js` tries a few directions and takes the freest. Check every picture in an upright phone shape as well.

## Still to do

**In the town**
- Umm Thamaniya's stall at the harbour steps, some evenings. Idris telling everybody about the bite he had. The goat hiccupping a bubble now and then.
- The bottle snoring on the windowsill at home, and the carpet beside it. Episodes three and four begin with them, and neither is there yet.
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
- `tests/play.cjs` stops after the first voyage. Episode two was played through by other scripts, a part at a time and once in one go from the last bargain to the end.
