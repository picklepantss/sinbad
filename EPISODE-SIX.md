# Episode six, unfinished

This branch holds the start of The Garden of Borrowed Shadows. The game on `main` doesn't use any of it.

**There**
- `art/garden.py`: the garden's models. `game/src/garden.js`: the place, its shadows and its pop-up flowers. It looked right in its first picture; it has been changed since and not looked at again.
- `game/src/onpaper.js`: the rules (steering the goat, riding a shadow, falling through the paper). Never tried.
- `game/src/ep6.js`: the first two scenes of nine, tag and the door. The first scene starts; its test hung, and the second has never been run.
- `tests/tale6.js`: the test for those two.

**Known to be wrong**
- The chase in the first scene (`RUN`) goes straight through the palace. It has to go round.
- The first scene opens on the bottle shop beside the gate, and the shadow can’t be seen.

**To switch it on**: set `MADE = 6` in `game/src/season.js`, or open `?ch=13`.

---

# Episode 6 design (The Garden of Borrowed Shadows) — decided 2026-12-30
RULE: garden is bare paper + pencil. Only what's in shadow has been painted, and only that can be stood on. The goat ate his own shadow -> weightless, floats a bit, walks on paper. He carries the lamp on his horns, so when he moves the ground moves. Goat button = steer him / steer her. He stays where you leave him.
YOU RIDE THE SHADOW: Tamra keeps her place (u,v) in a caster's shadow when the lamp moves, so she's swept along. Under a tree is always shade (refuge). Jumping over paper allowed; landing on paper = rrrip, pops out at the last safe place.
POP-UP: flowers/grass/fish stand up like a pop-up book when a shadow passes over them, fold flat to pencil when it goes.
FRIEND: the voice behind the lone door (wander.js DOOR: "…Nobody.") IS Nobody: a shadow that doesn't know whose it is. He sat behind the door in the dark with the lamp, holding it so the others would be *there*. In the end: goat has no shadow, Nobody has nobody -> he becomes the goat's shadow (stays so in the free town for ever).
SHADES = people outgrown: Jiddo as a boy (tag; "I haven't been It for sixty years"), the Sultan at six (wants to be BIG), Sitti at the wheel, young captain, her name Jouri (= damask rose; ep7 ship The Rose). Simsima's wears a crown (she was a princess a year).
PARTS
0 tag: at the gate a boy's shadow with no boy tags you; chase it 170 m over the dunes, ride or run, to the lone door (30,-216); it slides in underneath
1 door: Knock. "…Nobody." Opens. White. Goat's shadow falls in ahead of him, he eats it (noodle). She steps, foot goes through. Rule. Goat takes lamp from the stand, everything swings. First steering: he goes behind the door, door's shadow falls INTO the garden: a path.
2 sundial: gnomon's shadow is the hand; stand on it, run the goat round, she sweeps from six to twelve; chimes; "You'll make it *Thursday.*"
3 the Sultan at six on a white wall: lamp near = he's enormous. "I'm BIG!" lifts her over on his hand.
4 stripes: cypress avenue, a moth leads the goat to and fro, stripes sway, hop and tag the boy.
5 paper sea: toy ship in the goat's mouth, lamp behind it: a ship's shadow sails ahead with everybody on it. Steer. He nibbles the mast. Captain Jouri: "I'm going to see everything. And then I'm going to see what home looks like from the *sea.*"
6 old tree: goat lies down, lamp low: the WHOLE garden is painted, everything pops up. "If it goes, it gets dark." "We're used to it." "Come home." "Whose?" "Yours."
7 walk home over the dunes at night, long shadows behind; fig tree circle: bring lamp near Jiddo, the Sultan, Simsima: shadows slip in. Nobody left over -> goat. 
8 gallery: "Six." "Who had it?" "*Nobody.*" The young captain's shadow stands behind Sitti at a wheel. "Did she ever *go?*" "…Drink your tea."
AFTERWARDS: goat's shadow is Nobody; Jiddo's is a boy's and runs ahead; Simsima's wears a crown; Sultan's is six.
TECH: garden.js: casters {x,z,r,len,kind profile}, max ~14 in uniforms, same formula in CPU (dark(x,z), (u,v) anchor) and GLSL (ground plane, props' lit side, instanced pop-ups' scale). Ground.bound clamps her. No shadow maps in there. Shade = existing rig, flat ink material, shear matrix: lies on the ground away from lamp, can sit up (angle) to talk.
