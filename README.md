# The Goat Who Ate the Map  ·  الجدي الذي أكل الخريطة

A small sea adventure, fifteen or twenty minutes long, and then a town you can go on living in for as long as you like: knock on doors, drink tea, creep in, play tag, sit under the tree in the evening. Round the town there is a whole country to walk out into: dunes to slide down, palm gardens, a well, a camp, a ship a very long way from any sea. The story, the people, the pictures and the music are all original. It is set in an old Arabian tale that never happened, and drawn the way 1970s television cartoons were: ink over soft paint. It uses nothing from any show.

## Play it

The game is the `game/` folder. It needs a web server, because browsers won't load modules from a double-clicked file:

    cd game && python3 -m http.server 8000      then open http://localhost:8000

| | keyboard and mouse | touch | gamepad |
|---|---|---|---|
| walk | WASD or arrows | left thumb | left stick |
| look | drag the mouse | right thumb | right stick |
| jump | Space | round button | A |
| talk, do, knock, sit, slide, feed him | E | the button that appears | X or B |
| the goat: call, hop on, hop off | Q | goat button | Y |
| flying | same as walking; Space beats the Rukh's wings | left thumb; round button | left stick; A |

It remembers which chapter you reached. `?ch=1` to `?ch=7` at the end of the address starts at a chapter, and `?ch=8` in the town, on an ordinary morning; `?ch=9` starts the second voyage, `?ch=10` the third, `?ch=11` the fourth and `?ch=12` the fifth; `?low` uses the lighter phone settings.

The second voyage begins in the living town, once the first lamp is home. Look for the man who fishes in his sleep, by the big steps, and sit down with him. Or stand still for a moment: the goat knows the way.

The third begins after that, on the shelf outside Daoud's house in the old yard, where a bottle is snoring.

The fourth begins in the market, where a carpet pulls at its post at sunset. The fifth begins at the well outside the wall, with a green bottle somebody's thrown into the sand.

## What is where

- `art/` makes everything you see. `town.py`, `skyline.py` (the plain houses behind it, the palace and the desert), `pocket.py` (the walled old town), `island.py`, `hill.py` (the mosque, the tea place, the way up to the palace), `homes.py` and `rooms.py` (the inside of every house), `land.py` (the shape of the dunes and the beach, and the long shadows on them) and `outside.py` (everything that stands out there), `giant.py` and `hush.py` (somebody very large, and the city on him), `hushed.py` (who lives in it), `farhim.py` (him from a long way off), `boats.py`, `people.py`, `rukh.py` and `treats.py` build the models in Blender (`pip install bpy numpy pillow`, then `python3 town.py`). `paint.py` paints the skies, the brush marks and the nine kinds of floor. After changing the town, the old town or what stands outside, run `land.py` last: it needs to know what throws a shadow. `npm install` once in `art/` for the tool that shrinks the models. `art/blend/` holds Blender files you can open. Each script also packs its model, squeezed with gzip and written as text, into `game/assets/*.model.json`, which is what the game loads. After rebuilding one, run `python3 sizes.py` so the loading bar knows its new size.
- `game/src/story.js` is the whole story, in order, with every line of dialogue. `folk.js` has what the townspeople say, and the party on the quay. `caravan.js` is the camels on the dunes.
- `pocket.js` is life inside the walls, by day and by night. `chase.js` is the first five minutes, `footsteps.js` the two games of only moving when nobody is looking (the map on the jetty, the captain's oranges), `atsea.js` the voyage, `aerie.js` the giant bird. `appetite.js` is what the goat can eat and what it does to him; `player.js` is how it feels to walk, ride, swim and float; `flight.js` is flying.
- **The town after the voyage.** `days.js` is everybody's timetable and `life.js` makes them keep to it, on foot (`ways.js` finds the way). `doors.js`, `visits.js` and `coming.js` are knocking, creeping in, and people running home because you knocked; `indoors.js` and `rooms.js` are the rooms and what you can touch in them; `talk.js` is what people say at home and `street.js` what they say outside. `passing.js` is greetings and sitting down, `crowd.js` is people taking up room, `line.js` the line for bread at sunrise, `tag.js` the children's game, `doves.js` the doves. `circle.js` is the evening under the tree, `tales.js` the story told there, `climb.js` and `chairs.js` the night you all go and fetch the Sultan. `mornings.js` is waking up. `hours.js` is what each hour sounds like.
- **Outside the town.** `land.js` knows how high the sand is anywhere. `outside.js` is the palms, the gardens, the camp, the ship, and the footprints you leave. `wander.js` is what there is to do out there: sliding, the fire, the roof with two cushions, the door with no house, and how the desert brings you home when you have walked far enough. `trays.js` is what happens to Shukri's tea trays every other afternoon.
- **The season.** There are seven lamps, and each one is a voyage. Five are made. The plan for the other two, with how to build one and what's still wrong or untested, is in [SEASON.md](SEASON.md), which gives away every ending. `season.js` keeps count, puts them on the title page and lets a new voyage begin in the town. `troupe.js` borrows people from their ordinary day and gives them back afterwards, and `friends.js` is whoever came home with you and stayed.
- **The second voyage**, *The Market Under the Tide*, is `ep2.js`, from the first step down to the walk home. `tide.js` sends the sea out and brings it back. `stalls.js` is the market and its seven bargains, `umm.js` the lady who runs it and `arm.js` each of her eight arms. `deep.js` is walking about under the water. `rug.js` is a carpet that swims and `rod.js` a fishing rod.
- **The third**, *The Jinni Who Wouldn't Come Out*, is `ep3.js`. `sill.js` is a shelf in the old yard, and `ledge.js` the same shelf when you're as big as a thimble. `bottle.js` is the house on it, `qandil.js` the gentleman inside and `shades.js` the pictures his lamp throws on the wall. `puss.js` is a cat when you're that small. `roll.js` takes the whole thing down the stairs, `sheet.js` hangs a bedsheet between two poles and `humps.js` puts a camel on it.
- **The fourth**, *The City That Whispers*, is `ep4.js`. `giant.js` is the gentleman it stands on: a skin you can walk about on, a face, a hand, and a chest that goes up and down. `hush.js` is who lives there, and what they wear so as not to be heard. `bay.js` is where he went afterwards.
- **The fifth**, *The Captain Who Wasn't Lost*, is `ep5.js`. `chickpea.js` is the ship, on sand, in the air and on water, with its chains. `berth.js` is where she's moored now, and what her crew have to say about living next to a real sea. `art/chickpea.py` and `art/crew.py` build them.
- **Simsima.** `bird.js` is how the hoopoe flies, sits and changes her mind, and `birdtalk.js` everything she says. She turns up on the first morning in the town. `loose.js` is oranges, pots and baskets that roll, `yard.js` and `harbour.js` what goes on where the ships are.
- `game/src/paint.js` and `sea.js` are the painted look. `sound.js` plays all the music and noises live.
- `tests/play.cjs` plays the game from Begin to the last scene by itself (needs Playwright); `node tests/play.cjs 3 5` does only chapters 3 and 4, and `LAZY=1` plays somebody who just stands there. `tale.cjs 4` plays a whole voyage the same way (`tale.cjs 4 2 5` does only its third to sixth parts, `FILM=3` leaves a strip of pictures, `PHONE=1` is an upright window, `RUN=1` somebody who doesn't stop to listen, `SOUND=1` makes every noise as well); what to do is written in `tale4.js` and `tale5.js`. `touch.cjs` plays with real finger events, `listen.cjs` measures every tune and noise, `wander.cjs` runs about the old town at random looking for holes to fall into, `hand.cjs` lets you play one decision at a time from the command line. `live.cjs 7 2` lives in the town for two days, doing whatever the dice say, and complains if anybody gets stuck. `rooms.cjs` goes into every inside there is with the stick held down the whole time, `crowd.cjs` runs at everybody in the street, and `bodies.cjs` looks for anybody standing in a pillar. `ways.cjs` paces the town out again; run it after moving a wall. `open.cjs` walks, jumps, drops and swims to every place that can be reached, half a metre at a time, and complains about any it can't get back from. `dune.cjs` spends an afternoon with the trays, has tea on the roof, and calls at the camp twice.

No image-generating AI was used for any picture.

Made with three.js, three-mesh-bvh, meshoptimizer's decoder and, for older browsers, fflate (all MIT, licences in `game/lib/`), and the fonts Rakkas and Baloo Bhaijaan 2 (SIL Open Font License).
