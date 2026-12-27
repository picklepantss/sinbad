// What people say at home.
//   name mood: words      (a `!` after the mood brings the camera in close; whoever isn't in the room skips their line)
//   > name @spot act secs     > goat eat     > sound knock     > wait 1.2
// greet  at the door, when you knock        visit  what happens if you knock        alone  what they do when nobody's looking
// give   what gives you away                caught  what happens then               ask    when you ask them to the tree
// look   things in the room                 again   the next time, and the next      tale   their first evening under the lamps
export const TALK = {
yunus: {
  none: `T dry: He’ll be out with the tray. He’s *always* out with the tray.`,
  greet: `yunus glad: Tamra! *And* the goat. In, in. Mind the pots, they stack.`,
  visit: `> yunus @host sitTea
yunus happy: Forty pots. My grandfather’s, my father’s, and thirty-eight I couldn’t say no to.
T wonder: Which one’s the best?
yunus proud: The next one.
> yunus pour 2.4
yunus calm: You see the flag in the window? Blue means *good morning, brother.* Yusuf looks for it with his glass, wherever he is.
T wonder: Does he send one back?
yunus proud: A red one. It means *your tea is terrible.*
yunus happy!: Eleven years. He’s never missed a morning.`,
  alone: `> yunus @alone pour
yunus sly: Nobody at the window. Nobody at the door. *Hello,* beautiful.
> sound pour
yunus happy: Ahhh. Black as a boot.
yunus worry: Forty pots of tea in this house. If my father could see me, he’d…
yunus calm: …He’d ask for a cup.`,
  give: `> goat sneeze`,
  caught: `yunus shock: *Tea!* This is *tea!*
T dry: It’s black.
yunus worry: It’s very *strong* tea.
T think: It smells like c—
yunus shock!: Don’t *say* it. The pots can hear you.
T sly: Can I try some?
> yunus pour 1.8
T ow: *Eugh.*
yunus glad: You see? *Tea.* Now you know why I sell the other thing.`,
  ask: `yunus happy: I’m there every night! With the tray.
T calm: No. I mean to *sit.*
yunus wonder!: …Nobody’s ever asked the *tea* to sit.`,
  look: { l_pots: ['Count the pots', `T think: Thirty-eight, thirty-nine, forty. …Forty-*one.*
yunus worry: Don’t count them.`], l_coffee: ['Look behind the pots', `T wonder: This one’s still warm. And it isn’t tea.
yunus dry: That one’s resting.`], l_flag: ['Look at the flag', `T calm: Blue. You can see it from right out past the reef.`], son: ['Say hello to the parrot', `T happy: Hello! Who’s this?
yunus proud: That’s my son.
T dry: He’s a *parrot.*
yunus happy: He’s adopted.`] },
  empty: `T calm: Forty teapots, and every one of them asleep.`,
  home: `yunus glad: Ah! *Good.* I’d have had nobody to pour for.`,
  again: [`yunus happy: Sit, sit. This one’s nearly cool.
T wonder: When did you pour it?
yunus dry: Tuesday.`, `yunus sly: If anybody asks, it’s tea.
T dry: Nobody’s asking.
yunus worry: That’s how it *starts.*`],
  asleep: `yunus sleep: …no, no, sit, sit… the pot’s never empty… it’s only resting…`,
  bye: `yunus happy: Come back when it’s cooler! The *tea,* I mean!`,
  tale: `yunus wonder: I’m sitting down.
T glad: You’re sitting *down!*
yunus happy!: So *this* is what it tastes like.`,
},
safiya: {
  none: `T calm: She’s gone to look at the sea. She does that.`,
  greet: `safiya calm: Oh, it’s *you,* love. It’s open. It’s always open.`,
  visit: `> safiya @host sitTea
safiya happy: I’d just made a pot. I always make too much.
T wonder: There’s two cups out already.
safiya calm: So there are.
T worry: Is somebody coming?
safiya calm!: No, love. That one’s Harun’s. I put it out in the mornings before I’ve properly woken up. And then it seems rude to put it *away.*
> safiya pour 2.4
safiya happy: Here. You have it. It’s eleven years since anybody used it.
T worry: I’ll be careful.
safiya happy: It’s a cup, Tamra. It *likes* a bit of trouble.`,
  alone: `> safiya @alone sitTea
safiya happy: …and Halima’s youngest has lost a tooth. She sold it to Salim.
safiya dry: And they’ve put lemons up again. You’d have had something to say about *that.*
safiya calm: You’ve let it go cold. You always did.
> wait 1.2
safiya calm: …Well. That’s all my news. What’s yours?
> wait 1.6`,
  give: ``,
  caught: `safiya calm!: You can come in, love. He doesn’t mind.
T worry: I didn’t mean to listen.
safiya happy: Somebody ought to. *He* never did.
> safiya pour 2.2
safiya calm: Here. Have his. It’ll only go cold again.
T calm: What was he like?
safiya sly: Late.`,
  ask: `safiya worry: Oh, I don’t go out in the evenings.
T wonder: Why not?
safiya think: …Do you know, I’ve forgotten.
safiya happy!: I’ll bring *both* cups.`,
  look: { l_coat: ['Look at the coats', `T calm: It’s hung there so long, it’s kept the shape of him.`], l_cups: ['Look at the cups', `T calm: Two cups. One’s got a chip in it, from being used. The other one’s perfect.`], l_shoes: ['Look at the shoes', `T wonder: Two pairs. And somebody’s *polished* the big ones.`] },
  empty: `T wonder: Two coats. Two cups. Two pairs of shoes by the chest.`,
  home: `safiya wonder: Oh. How *nice.*
T worry: I didn’t touch anything.
safiya happy!: No, no. It’s only… it’s a long time since I came home and there was somebody *in.*`,
  again: [`safiya happy: I’ve put *three* cups out.
T wonder: Who’s the third one for?
safiya sly: I’m waiting to find out.`, `safiya calm: I told Harun about you. He’d have liked the goat.
T happy: *Everybody* likes the goat.
safiya dry: I said he’d have liked him. I didn’t say he’d have let him in.`],
  asleep: `safiya sleep: …you’ve got *all* the blanket…`,
  bye: `safiya happy: Leave the cup! It wants washing *properly* now. Isn’t that nice?`,
  tale: `safiya calm: I brought both cups. Out of habit.
safiya happy: …It’s a good habit. Who’s got an empty hand?
zaman worry: I have. I’ve *two.*
safiya sly!: Then you’d better sit *here.*`,
},
idris: {
  none: `T dry: He’ll be fishing. Or asleep. It’s the same stick.`,
  greet: `idris sleepy: Mm? …Oh. Come in. Mind the boat.
T wonder: Mind the *what?*`,
  visit: `> idris @host sitTea
T shock: You’ve got a *boat* in your *house!*
idris proud: Built her myself. For Nawal. Indoors, because of the rain.
T think: How will you get it *out?*
idris calm: …
nawal dry: He measured the boat. He measured the door. He just never *introduced* them.
idris sleepy!: I’ve been asleep for two years, so that nobody would ask me that.
T sly: You could knock down the wall.
idris worry: That’s the wall that’s holding up *Safiya.*`,
  greetOf: { nawal: `nawal glad: Come in! Mind the boat!
T wonder: Mind the *what?*` },
  visitOf: { nawal: `nawal proud: He made her for me. Every plank. She’s called the *Nawal.*
T wonder: How do you get her out?
nawal dry: We’re not allowed to ask him that. He goes to sleep.` },
  alone: `> idris @alone tug
idris shock: Hard over! *Hard over!* Mind the *stove!*
> sound wave
idris glad: *HA!* Is that all you’ve got? I’ve had worse weather out of a *kettle!*
idris proud: Land to starboard! …No. No, that’s the cupboard. Steady as she goes.
nawal glad: *WAVE,* Grandpa!
idris glad: I *see* her! Hold on to the *soup!*
> sound wave`,
  aloneOf: { nawal: `> nawal @nawal sit
nawal calm: Captain’s log. Day four hundred. Still in the front room.
nawal dry: The crew’s asleep. The crew’s *always* asleep.
nawal sly: I’ve worked out how to get her out. You just take off the *roof.*
> wait 1
nawal calm: …I’m not going to tell him. He likes *looking.*` },
  give: `> goat bleat`,
  caught: `idris sleep: …zzz.
T dry: You were *awake.*
idris sleep: No I wasn’t.
T dry: You were *shouting.*
idris sleepy: I shout in my sleep.
T sly: You said *mind the stove.*
idris proud!: …Did you *see* that wave?
T glad: It was *enormous!*
idris happy: Then get in, before the next one. And bring the goat. We need ballast.`,
  caughtOf: { nawal: `nawal shock: You didn’t hear that.
> if 3
T glad: You take off the *ROOF!*
> else
T wonder: Hear *what?*
nawal sly: …How to get her *out.* You just take off the roof.
T glad: You take off the *ROOF!*
> end
nawal cross: *Shhh!*
T wonder: Why don’t you *tell* him?
nawal calm!: Because then she’d just be a boat. Now she’s a *secret.*` },
  ask: `idris sleepy: I’ll only fall asleep.
T happy: You can fall asleep *there.*
idris happy!: …That’s the nicest invitation I’ve ever had.`,
  askOf: { nawal: `nawal worry: Grandpa’ll only fall asleep.
T happy: He can fall asleep *there.*
nawal happy!: …I’ll bring his blanket.` },
  look: { l_boat: ['Look at the boat', `T wonder: She’s beautiful. She’s the only boat in the harbour that’s never been *wet.*`], l_door: ['Measure the door', `T think: The boat’s *this* wide. And the door’s… *oh* dear.`], l_net: ['Look at the net', `T think: That’s a reef knot. That’s a bowline. That’s…
nawal proud: That’s my *shoelace.*`] },
  empty: `T shock: There’s a *boat* in here.`,
  home: `idris sleepy: …Is it raining in? …No. It’s a girl. Morning.`,
  again: [`nawal glad: I’ve thought of it! We wait for a *flood!*
idris proud: That’s my girl.`, `idris sleepy: I’ve measured it again.
T wonder: And?
idris calm: The door’s the same. I’d hoped.`],
  asleep: `idris shock: …goats first… then the women and children…`,
  tuck: `idris sleep: …’s that you, Nawal? …mind the *stove*…`,
  bye: `idris happy: If you see a bigger door, bring it back with you!`,
  tale: `idris sleep: …zzz…
T happy: He got nearly to the *end.*
nawal proud: That’s the furthest he’s *ever* been.`,
},
khan: {
  none: `T calm: She’ll be down at the trough, with the wool.`,
  greet: `nasrin glad: Shoes *off!* It’s *all* carpet.
nuri glad: Shoes *off!* It’s *all* carpet.`,
  visit: `> nasrin @host sitTea
nasrin happy: I make them, he sells them, and of an evening I have to *ask* him for one to sit on.
nuri dry: You get a good price.
nasrin dry: I got *you.*
T wonder: What’s underneath all the carpets?
nasrin think: Carpets.
T wonder: And under *those?*
nuri worry: We’ve never liked to look.
> nasrin pour 2.2
nasrin calm!: There’s one knot wrong in every single one, you know. I do it on purpose. So that they’ll know it’s *allowed.*`,
  greetOf: { nuri: `nuri glad: In, in! Shoes *off!* It’s *all* carpet.` },
  visitOf: { nuri: `> nuri @host sitTea
nuri happy: Sit anywhere you like. Not *there.* He’s asleep.
T wonder: *Who* is?
nuri calm: The runner. He had a late night. There was *sand* in his fringe.
T sly: How does a carpet get sand in its fringe?
nuri worry: Wind.
T dry: Through a shut window.
nuri sad: …It was a *very* good wind.
T wonder: Would you ever sell him?
nuri shock: Four people asked, only *this* week! I told them he’d got moths.
T calm: *Has* he?
nuri worry: No. But he *heard* me. He’s not been the right shape since.
T happy: I think he’s the best one in the whole *harbour.*
> sound flutter
nuri happy!: …There. Did you see that? He’s gone all *flat.*` },
  alone: `> nuri @alone fuss
nuri happy: There. That’s your tangles out. Who’s a *handsome* runner?
nuri calm: Did you fly today? …No. No, of course not. Carpets don’t.
nuri sly: But if you *did.* Was it nice?
> wait 1.2
nuri sad: …Only I’d worry, you see.`,
  aloneLead: 'nuri',
  aloneOf: { nasrin: `> nasrin @loom weave
nasrin calm: Red. Red. Blue. Red…
nasrin sly: …and *green.* Where nobody’ll look.
nasrin happy: There. Now you’re one of *ours.*` },
  give: `> goat chew`,
  caught: `nuri shock: How long have you *been* there?
T glad: You *know!* You *know* it can fly!
nuri worry!: *Shhh!* It thinks I don’t. It’s so *proud* of getting away with it.
T calm: …I won’t tell.
nuri happy: Nor me.`,
  caughtOf: { nasrin: `nasrin shock: *You* never saw that green one.
T sly: What green one?
nasrin happy!: Oh, you’ll *do.* …There’s a wrong one in every carpet I make. It’s so they’ll know it’s allowed.` },
  ask: `nuri worry: Can I bring a friend? It’s rather shy.
T dry: It’s a *carpet.*
nasrin happy: It likes a story. It *is* one.`,
  look: { l_loom: ['Look at the loom', `T wonder: It’s the *harbour!* There’s the lighthouse. There’s Sitti. And there’s… is that a *hole?*
nasrin dry: That’s your goat.`], l_pile: ['Look under one', `T think: Carpet. Carpet. Carpet. …Somebody’s slipper.`], l_rolls: ['Look in the corner', `T worry: They’re all standing in the corner. I hope nobody’s *cross* with them.`] },
  empty: `T calm: It’s so *soft* in here. I can’t even hear myself being quiet.`,
  home: `nasrin shock: *Shoes!*
T glad: They’re *off!*
nasrin happy: Then you live here.`,
  again: [`nuri proud: It’s been *very* well behaved today.
T dry: It’s on the ceiling.
nuri calm: I’ve got my back to it.`, `nasrin calm: Hold this end. No. *That* end. Now walk away from me for about a week.`],
  asleep: `nuri sleep: …it’s flying… no it isn’t… yes it *is*…`,
  bye: `nasrin happy: You’ve left your shoes! …No. Those are mine. Go on.`,
  tale: `nuri worry: I’ve brought the shy one. It’s under the bench. Nobody *look.*
nasrin happy!: …It’s come closer.`,
},
ghali: {
  none: `T calm: He’ll be down with the nets. You can hear him coming. *Step,* knock. *Step,* knock.`,
  greet: `ghali calm: Who’s that? Friend, foe or fish?
T glad: Friend!
ghali dry: Pity. I’m hungry.
faraj worry: Is it dusty out? Don’t bring any *in.*`,
  greetOf: { faraj: `faraj worry: Hold still. …No. Nothing. Come in, quick, before there’s a *breeze.*` },
  visit: `> ghali @host sitTea
T wonder: Why’ve you got *five* legs?
ghali proud: One’s for walking. One’s for dancing. One’s for rain. That one’s for weddings.
T wonder: And that one?
ghali dry: That’s a chair leg. It was dark.
T calm: What happened to the *real* one?
ghali sly: Which would you like? Shark, storm, or sultan?
T glad: *All* of them!
ghali calm!: …I fell off a ladder. Picking dates.
T worry: Oh.
ghali dry: So now you know why there’s the *others.*`,
  visitOf: { faraj: `> faraj @host sitTea
faraj worry: You haven’t brought any *flowers?* People do. It’s always meant kindly.
T calm: Only a goat.
faraj happy: Oh, good. I’m all right with goats. …*Ah*— …*ahh*— …no.
T think: Is it always just about to happen?
faraj sad: Eleven years. I’ve never once finished a *sentence* in this house.
T wonder: Why do you sell *spice,* then?
faraj calm!: It was my mother’s stall. She could tell you the weather by the cinnamon. I thought, if I stood there long enough…
faraj happy: I can do *drizzle.*` },
  alone: `> ghali @alone gaze
ghali calm: Wind’s gone round. Bring her in, lads. Gently. *Gently…*
> sound drip
ghali happy: There she is. Home. And not a man lost.
> wait 1.2
ghali sad: …Not *this* time.`,
  aloneOf: { faraj: `> faraj @faraj sell
faraj worry: Cinnamon. …Nothing. Ginger. …Nothing. Pepper…
faraj sneeze: Ah… *ahhh*…
faraj calm: …No.
faraj worry: It’s going to be the *chair,* isn’t it. I’m going to be allergic to the *chair.*` },
  give: `> goat drink`,
  caught: `T shock: Fulful! *Don’t* drink that!
ghali dry: That’s the Indian Ocean he’s got there.
T worry: He’ll stop at the *edge.*
ghali calm!: I can’t sleep unless one foot’s wet. Forty years at sea, and then they put you in a *room.*
T wonder: Does the ship go all the way round?
ghali happy: She does if you blow.
> sound wind
T happy: …There she *goes.*`,
  caughtOf: { faraj: `faraj shock: Don’t move! What have you got on you?
T worry: Nothing! Only a goat!
faraj sneeze!: …*TCHOO!*
faraj glad: It’s the *GOAT!* Eleven years! It’s the *goat!* Oh, thank heaven. I thought it was the *cumin.*` },
  ask: `ghali dry: It’s the leg. It doesn’t care for stairs.
T calm: It isn’t the leg.
ghali sad: …No. It isn’t the leg. I’ve told all mine, you see. They’ve *had* all my stories.
T happy: *I* haven’t.
ghali proud!: …I’ll wear the one for weddings.`,
  askOf: { faraj: `faraj shock: Under a *tree?* With *leaves* on?
faraj sad: I’d go off just when she got to the *quiet* bit.
T glad: Then you’d be *in* it!
faraj wonder!: …In the *story?*
faraj happy: I’ll bring a large handkerchief.` },
  look: { l_legs: ['Look at the legs', `T think: Walking. Dancing. Rain. Chair. …The gold one’s got a *ribbon* on.`], l_sea: ['Look at the sea', `T happy: It’s a basin. It’s got a ship in it. It’s got a *tide.*`], l_spice: ['Look in the jars', `T think: Cumin. Pepper. Cumin. *P*—
T sneeze: …*pepper.*`] },
  empty: `T wonder: This half smells of pepper. And *this* half smells of low tide.`,
  home: `faraj worry: You haven’t touched any— *ah*— ahh— …no. It’s gone.
ghali calm: Permission to come aboard?
T dry: It’s *your* house.
ghali happy: So it is. Granted.`,
  again: [`ghali happy: So there we were. Forty foot of shark, and only the one leg between us.
T dry: It was a *ladder.*
ghali proud: It was a very *high* ladder.`, `faraj happy: I’ve moved the cumin up a shelf. I feel *much* better.
T think: That’s ginger.
faraj worry: …I feel a *bit* better.`],
  asleep: `faraj sleep: …ah… ahh… *ahhh*… …no…`,
  bye: `ghali happy: Fair winds! And shut that door, there’s a draught on the ocean!`,
  tale: `ghali proud: So there I was. Up a palm tree. In a *storm.* With a *sultan.*
T glad: And the *shark!*
ghali happy!: I was *coming* to the shark.`,
},
halima: {
  none: `T calm: She’ll be at the oven. Follow your nose.`,
  greet: `halima happy: Tamra! In you come. *Not* the goat.
T calm: He’ll be good.
halima dry: He’ll be *full.*`,
  greetOf: { anis: `anis worry: *Shhh.* She’s asleep. She’s been up since yesterday.
zuzu glad: *TAMRA!*
anis sad: …She *was* asleep.`, zuzu: `zuzu glad: *TAMRA!* It’s *Tamra!* It’s Tamra and the *GOAT!*` },
  visit: `> halima @host sitTea
halima happy: Sit. Eat that. It’s only yesterday’s, but it’s got more to *say.*
zuzu glad: This is my *ship!* The sacks are the front, and Anis is the crew!
anis dry: I’ve been the crew since *lunch.*
T wonder: Who’s the loaf on the end for?
halima calm: That’s the first one. The first one’s for the night watchman. He knocks, I wake up, he gets his loaf.
T wonder: Every day?
halima calm!: Twenty years. And we’ve never had a talk that was longer than a loaf.
T sly: You *like* him.
halima cross: I like him to be *punctual.*`,
  visitOf: { anis: `> anis @host sit
anis sleepy: Have the crust. She says the crust’s for people who are *growing.*
zuzu proud: I’ve grown since *breakfast.*
T wonder: Do you want to be a baker too?
anis worry: Nobody’s asked me that.
zuzu sly: He wants to go on a *SHIP.*
anis shock!: I *told* you that in the *flour store!*
T calm: Ships need bread.
anis wonder: …They *do,* don’t they?`, zuzu: `zuzu glad: I’m in *charge!*
T wonder: Of what?
zuzu proud: The *sacks.*` },
  alone: `> halima @alone show
halima worry: Good morning, Masud. …No. *Morning,* Masud! …No. You’re not selling him a *fish.*
halima think: Good morning, Masud. Cold out. You might… sit down. Just for a minute. If you like.
> wait 1.2
halima sad: …And what does he say? He says *nothing,* because he’s a sack of *flour,* you silly woman.`,
  aloneOf: { anis: `> anis @host sit
anis calm: Day one. We cast off at dawn. Cargo, bread.
anis happy: Day two. No land in sight. Somebody’s eaten the cargo.
zuzu glad: *I* ate the cargo!
> wait .8
anis worry: Day three. …Who’s going to get up and light the *oven?*`, zuzu: `> zuzu @zuzu hop
zuzu proud: I’m the *captain,* and you’re all under arrest.
zuzu cross: You’re a *loaf.* Loaves don’t answer back.
zuzu calm: …All right. *You* can be the cook.` },
  give: `> goat chew`,
  caught: `halima shock: I was talking to the *flour.*
T calm: What did it say?
halima dry: It’s thinking it over.
> if 2
T happy: It was the *second* one. *“Sit down. If you like.”* That was the good one.
halima worry!: …Was it?
T glad: *I’d* have sat down.
> else
T calm: You could just ask him to sit *down.*
halima worry!: …Is it *that* plain?
T dry: You called a sack *Masud.*
> end
halima happy: Get away with you. …Have a loaf.`,
  caughtOf: { anis: `anis shock: How long’ve you been *there?*
> if 2
T calm: Since day two.
> else
T calm: Since day *one.*
> end
anis worry: Don’t tell Mum.
T wonder: Do ships have *ovens?*
anis wonder!: …The *big* ones do.`, zuzu: `zuzu glad: *TAMRA!* You’re under *ARREST!*
T wonder: What for?
zuzu think: …*Shoes.*` },
  ask: `halima worry: At *night?* I’m up before the cockerel!
T sly: Masud goes, sometimes.
halima calm: …
halima happy!: I’ll bring a few loaves. *Somebody* might be hungry.`,
  askOf: { anis: `anis worry: She’s up before the *cockerel.*
T sly: Masud goes, sometimes.
anis calm: …
anis sly!: I’ll wake her.`, zuzu: `zuzu glad: Is it *late?* Is it *REALLY* late?
T sly: It’s after *bedtime.*
zuzu shock!: I’ll get *everybody!*` },
  look: { l_oven: ['Look in the oven', `T happy: It’s like looking at a very small *sunset.*`], l_ship: ['Go aboard', `T proud: Permission to come aboard!
zuzu glad: *DENIED!*
T wonder: The flag’s got a loaf on it.
halima dry: We’re a *bread* family. Even the pirates.`], l_loaf: ['Look at the shelf', `T wonder: There’s one on the end with a cloth over it, all on its own.`] },
  empty: `T happy: It smells of *tomorrow* in here.`,
  home: `halima dry: You’ve let the goat in.
T shock: How did you *know?*
halima dry: There were nine loaves on that shelf.`,
  again: [`halima happy: He said *“thank you”* this morning.
T wonder: Doesn’t he always?
halima proud: Not *twice.*`, `halima calm: You’re just in time to be too early. Sit down. It’s rising.`],
  asleep: `halima sleep: …five more minutes, Masud… there’s a good man…`,
  bye: `halima happy: Take that one! It’s *burnt,* it’s good for you!`,
  tale: `masud calm: …Good evening.
halima shock: It’s *evening.* I’ve never *seen* you in the evening.
masud worry: Is it all right?
halima happy!: It’s… sit down. If you like.
zuzu glad: She *PRACTISED* that!`,
  tale1: `halima happy: I was going to go at the end of the song.
T dry: There wasn’t a song.
halima sly!: I *know.*`,
},
salim: {
  none: `T happy: Shukri’ll be cooking, up at the tea place. You can smell it from *here.*`,
  greet: `shukri glad: Is it somebody hungry? Come in! …And if it isn’t, come in *anyway,* and we’ll see to that.
salim happy: It’s Tamra! Come in, there’s only *six* of everything.`,
  visit: `> shukri @host sit
shukri happy: Sit! That’s lunch.
T shock: That’s *six* lunches!
shukri proud: It’s *one* lunch. It’s got a lot to say.
salim happy: I bring home whatever didn’t sell, and he cooks it until it’s *sorry.*
T wonder: What’s in the big pot?
shukri calm: Patience. And an onion.
> T eat 2.2
shukri worry!: Is it good? …Don’t tell me. …*Tell* me.
T glad: It’sh the besht thing I’ve *ever* eaten!
shukri glad: With her mouth full! *That’s* how you know.`,
  greetOf: { salim: `salim happy: Tamra! Come in! He’s still up at the kettle. I’m only allowed to *look* at things.` },
  visitOf: { salim: `> salim @host sit
salim calm: He’ll be back for the late pot. I’m under orders not to lift a lid.
T sly: Have you lifted one?
salim worry: …Two.
T wonder: Doesn’t he mind you living upstairs from your lunch?
salim happy!: The other way round. I moved in *because* of the lunch. That was nine years ago. I only came about a *cabbage.*` },
  alone: `> shukri @alone twirl
shukri happy: And a *one,* and a *two,* and mind the lentils…
> sound drum
shukri glad: …and a *turn,* and a *turn,* and round we go…
> sound drum
shukri proud: …and *nobody* sees.`,
  aloneOf: { salim: `> salim @alone sniff
salim calm: I’m not lifting it. I’m only *leaning.*
salim sly: …That isn’t lifting, either. That’s looking round the *edge.*
salim glad: Oh, that’s *lovely.* Oh, you *beauty.*
> wait .8
salim worry: …He’ll *know.* He always knows.` },
  give: `> goat bleat`,
  caught: `shukri shock: I was *stirring.*
T glad: You were *dancing!*
shukri worry: That was *stirring.*
T dry: The pot’s over *there.*
shukri dry: It’s a very long spoon.
T happy: You’re *good.* You’re like a *feather.*
shukri proud!: …I’ve always been light. It’s only the *rest* of me that hasn’t heard.`,
  caughtOf: { salim: `salim shock: The lid *fell.*
T dry: *Up?*
salim worry: It’s very light.
T wonder: Does he mind?
salim happy!: He *counts.* He says it’s how he knows I’m home.` },
  ask: `shukri worry: Is there food?
T calm: I don’t think so.
shukri shock: Then how’s anybody *surviving?*
shukri proud!: Leave it with me.`,
  askOf: { salim: `salim think: He won’t go anywhere there isn’t a kitchen.
T calm: There’s no food there at *all.*
salim glad!: …Say *that* to him. Say it *slowly.*` },
  look: { l_pots: ['Look in the big pot', `T wonder: It’s looking *back.*`], l_fruit: ['Look at the melons', `T sly: That’s the melon he wouldn’t sell! …It’s got a *friend* now.`] },
  empty: `T happy: Even the *door* smells of onions.`,
  home: `shukri shock: You haven’t *eaten!*
T wonder: How can you tell?
shukri worry: You’re still standing *up.*`,
  again: [`shukri happy: Try this. It’s new. It’s an old one, but I’ve *argued* with it.`, `salim calm: Two dates, or one date and some advice?
T sly: Some advice.
salim dry: Have the two dates.`],
  asleep: `shukri sleep: …little more salt… bit more… no… that’s the *sea*…`,
  bye: `shukri worry: Take some for the road! You might be out for *minutes!*`,
  tale: `shukri proud: *Nobody’s* hungry.
T glad: Nobody *could* be! There’s five puddings!
shukri think: …There *were* five puddings.
> goat chew`,
},
layla: {
  none: `T calm: She’ll be down at the lamp stall.`,
  greet: `layla calm: Is it broken, or are you visiting?
T happy: Visiting.
layla glad: Oh, *good.*`,
  visit: `> layla @host sitTea
layla happy: That one’s too nice to sell. So’s that one. That one’s *awful,* so I can’t sell that either. It’d be hurt.
T wonder: Why’s the one in the window not lit?
layla calm: Ah. That one.
> layla pour 2.2
layla calm!: The night the lighthouse went dark, I put a lamp in my window for the seven of them. And I thought, no. I’ll light it when they’re *all* home.
T proud: One’s home already.
layla happy: I know. I’ve put the oil in.`,
  alone: `> layla @alone polish
layla calm: One home. Six to go.
layla worry: I’ve trimmed your wick again. I know. It’s the fourth time. It isn’t *nerves.*
> wait 1
layla sad: …What if they *like* it, where they are?`,
  give: `> sound chimes`,
  caught: `layla shock: Oh! You nearly had *nine* of them down.
> if 3
T calm: They don’t.
layla wonder: Don’t what?
T calm!: Like it where they are. The first one wanted to come *home.*
> else
T wonder: Who are you *talking* to?
layla worry: The one you brought me. …I wondered if the others *like* it, where they are.
T calm!: They *don’t.* She wanted to come *home.*
> end
layla happy: …Did she say so?
T dry: She’s a *lamp.* She *glowed* it.`,
  ask: `layla worry: Sit under *other* people’s lamps? All evening?
T sly: There’s a whole tree of them. Some of them are *crooked.*
layla shock!: *Crooked?* …I’ll get my pliers.`,
  look: { l_dark: ['Look at the dark one', `T calm: The wick’s trimmed. The glass is clean. It’s only *waiting.*`], l_bench: ['Look at the bench', `T wonder: It’s a lamp with nothing on. You can see its *ribs.*`], l_lamps: ['Look up', `T happy: It’s like standing under a lot of small *moons.*
layla dry: Don’t tell them. They’re bad enough.`] },
  empty: `T wonder: Twenty-seven lamps. And *one* that’s not lit.`,
  home: `layla happy: You’ve kept them company! They *sulk* when they’re left.`,
  again: [`layla happy: I sold one today. I cried, and he gave it back.`, `layla sly: Siraj says the wick was damp again.
T dry: It hasn’t rained since *spring.*
layla happy: No. It hasn’t, has it?`],
  asleep: `layla sleep: …bit to the left… no, *your* left… you’re a *lamp*…`,
  bye: `layla happy: Walk home on the bright side!`,
  tale: `layla calm: I straightened eleven of them. And then I stopped.
T wonder: Why?
layla happy!: The crooked ones looked *happier.*`,
},
badr: {
  none: `T calm: He’ll be up with his brass rings. Or having tea with them.`,
  greet: `badr calm: Enter, enter. And shut the day out behind you.`,
  visit: `> badr @host sitTea
T wonder: It’s *night* in here.
badr proud: It is always night in here. I had it painted.
T think: But it’s the *afternoon.*
badr dry: That is a rumour. It gets in under the door.
badr calm: Look up. That one, there. It has no name. Nobody has ever got round to it.
T wonder: Can *I?*
badr worry: It is a serious business. One must consider the—
T glad: *Pepper!* After Fulful!
badr think!: …Pepper.
badr proud: It will be in the book. It will *annoy* people.`,
  alone: `> badr @alone stargaze
badr calm: Subject one has the bread. Subject two is laughing again.
badr think: A small one has fallen over. …It has got up. It is laughing *too.*
badr sad: They look very bright. From here.
> wait 1.2
badr calm: Conclusion. One cannot see what it is *like,* from here.`,
  give: `> goat nose`,
  caught: `badr shock!: A new *planet!* It’s *enormous!* It has *eyelashes!*
T glad: It’s *Fulful!*
badr cross: …That was very nearly my best work.
T wonder: Who’s *subject one?*
badr worry: Nobody. The baker.
T calm: You could just go *down* there.
badr sad: Stars are easier. They never ask you to sit.
T happy: *I’m* asking you to sit.`,
  ask: `badr worry: At night? But that is when I *work.*
T sly: The sky’s better from under the tree.
badr cross: It is *exactly* the same sky.
badr calm!: …But I suppose one ought to check.`,
  look: { l_scope: ['Look along it', `T wonder: There’s nothing *in* it. It’s only a *tube.*
badr proud: Precisely. It keeps out everything *else.*
T wonder: I can see… a chimney. Somebody’s *washing.* …The *moon!* …No. It’s a cheese.`], l_sky: ['Look at the stars', `T think: He’s joined them up with string. That one’s a goat. That one’s a *better* goat.`], l_sphere: ['Turn the brass thing', `> sound whirr
T happy: That’s *us,* in the middle. We’re a *bead.*`] },
  empty: `T wonder: It’s the middle of the day. And in here it’s the middle of the *night.*`,
  home: `badr worry: Did anything happen in the sky while I was out?
T calm: Somebody’s left a moth in it.
badr proud: *That* is a comet.`,
  again: [`badr proud: Four thousand and thirteen.
T wonder: Stars?
badr calm: Steps. To the tea place and back. I have started *going.*`, `badr calm: Pepper is very bright this week.
T happy: He’s had a big breakfast.`],
  asleep: `badr sleep: …four thousand and eleven… four thousand and twelve… good evening, madam… four thousand and thirteen…`,
  woken: `badr cross: It is the middle of the *night!*
T dry: It’s *noon.*
badr sleepy: That is what I *said.*`,
  tuck: `badr sleepy: …is it dark yet?…
T calm: *Not yet.*
badr sleep: …good…`,
  bye: `badr shock: Quickly! You’re letting the *sun* in!`,
  tale: `badr calm: It *is* the same sky.
T sly: I told you.
badr happy!: It isn’t, though. You can hear people *breathing* in it.`,
},
yasin: {
  none: `T calm: He’ll be at the mosque. Or on the step, under a cat.`,
  greet: `yasin happy: Peace be upon you, Tamra. And upon whoever’s eating my doorstep.`,
  visit: `> yasin @host sitTea
yasin happy: Sit wherever the cats aren’t.
T wonder: Have you read *all* of those?
yasin calm: All but one.
T wonder: Which one?
yasin dry: There’s a cat on it.
T think: Couldn’t you *move* him?
> yasin pour 2.2
yasin happy!: I could. But he’s so *sure.* …The book will wait. And I’ve learned a great deal from the cat.`,
  alone: `> yasin @alone teach
yasin calm: Page one. *On patience.*
yasin worry: …No, don’t get up. It gets better. There’s a *camel* in it.
yasin calm: Page *two.* A man once waited forty years for a…
yasin sad: And there goes the ginger one. Eleven years, and nobody’s ever stayed for page three.`,
  give: `> goat sit`,
  caught: `yasin wonder!: Well, now. *Somebody’s* stayed for page three.
T worry: He *ate* page two.
yasin think: …Did he?
yasin happy: Do you know, it was always the weak one.
T wonder: How does it end?
yasin calm!: It says that if you wait long enough, somebody comes in.`,
  ask: `yasin happy: I should like that very much. Would I have to *speak?*
T calm: No. You’d only have to listen.
yasin glad!: Oh, how *restful.*`,
  look: { l_books: ['Look at the gap', `T happy: There’s a hole in the books. It’s exactly one cat *long.*`], l_milk: ['Count the saucers', `T think: Five saucers. *Three* cats.
yasin calm: You never know who’s coming.`] },
  empty: `T calm: He’s left the book open. As if it was only going to be a *minute.*`,
  home: `yasin happy: Ah, there *are* five of you.
T wonder: Five?
yasin calm: I’m counting the goat.`,
  again: [`yasin glad: The ginger one stayed for *two and a half!*
T happy: That’s nearly *three!*`, `yasin calm: I asked the cat what he thinks about all day.
T wonder: What did he say?
yasin happy: He asked me the same.`],
  asleep: `yasin sleep: …page three…`,
  bye: `yasin happy: Go safely. Mind the cat. …And the *other* cat.`,
  tale: `yasin wonder: Nobody’s *left.*
T calm: Left where?
yasin glad!: *Here!* We’re well past page three, and nobody’s *left!*`,
},
huda: {
  none: `T calm: She’ll be off catching somebody.`,
  knock: 'soft',
  greet: `huda happy: *Thank* you. The last one *knocked.*
tariq sleepy: Shh, shh, shh. …Oh. It’s you. Come in on your *toes.*`,
  greetOf: { tariq: `tariq sleepy: Shh, shh, shh. …Oh. It’s you. Come in on your *toes.*` },
  visit: `> huda @host sitTea
huda calm: Everybody in this town was born into these two hands. I caught Nuri. I caught Daoud, he was *enormous.* I caught *you.*
T wonder: What was I like?
huda dry: Loud. With a fistful of somebody’s beard.
T shock: *Whose?*
huda sly: The water-carrier’s. He’d only come about the *jars.*
tariq sleepy: She sleeps right through now. We bang a drum. It’s *wonderful.* I’ve got a headache.
huda happy!: Do you want to hold her?
T worry: What if I *drop* her?
huda calm: Nobody ever has. Your arms already know how.
> T cradle 3.2
T happy: …She’s looking at me as if I’m *late.*`,
  visitOf: { tariq: `> tariq @host sit
tariq sleepy: She’s out catching somebody. Sit down. I’ve not slept, but I’ve sort of *leaned.*
T wonder: What’s it like?
tariq happy!: It’s like carrying a very small loud king about. And then she holds on to your thumb, and you think, *well. All right, then.*` },
  alone: `> huda @alone rock
huda calm: …and *that’s* Halima’s oven door. You’ll like her. She came out backwards.
huda happy: And that’s the porter, going by. Nine pounds. And he *apologised.*
huda calm: You don’t have to be anybody yet. You take your time. *I’m* not keeping a list.
huda sly: …I *am* keeping a list. But you’re on it already.`,
  aloneOf: { tariq: `> tariq @alone rock
tariq calm: …nine, and *ten.* That’s all your toes. I count them every day. There’s always ten.
tariq sleepy: I’d a whole song for you. It’s gone. It had a… *goat* in it.
> wait 1
tariq happy: Don’t you go growing, now. Not while I’m at *work.*` },
  give: `bulbul glad: *GOAT!*`,
  caught: `huda calm: I heard you on the second stone. You’ve a good quiet foot.
T worry: Sorry. I should’ve knocked.
huda shock: *Never* knock! It’s the only house in town where creeping in is good *manners.*
huda happy!: Here. You take this end of her.
> T cradle 3
T happy: …She’s looking at me as if I’m *late.*`,
  caughtOf: { tariq: `tariq shock: Shh! You’ll *wake* me.
T wonder: Are you *asleep?*
tariq sleepy: Nearly. It’s the closest I’ve been all week.
T calm: What happens to the goat?
tariq happy!: No idea. *You* have a go.
> T cradle 3
T happy: …She’s looking at me as if I’m *late.*` },
  ask: `huda dry: Out? With *two* of them, and a husband?
T happy: Bring them all!
tariq worry: Will there be *drums?*
huda happy!: Then we’re coming.`,
  askOf: { tariq: `tariq worry: Will there be *drums?*
T calm: I don’t think so.
tariq sad: She only sleeps with the *drum.*
T glad: Then bring the *drum!*
tariq happy!: …Huda’ll pack for a *week.*` },
  look: { l_cradle: ['Look in the cradle', `T calm: She’s frowning. She’s dreaming about something *difficult.*`], l_wash: ['Look at the washing', `T wonder: Who’s *that* small?`], l_jars: ['Look at the jars', `T think: Fennel, for wind. Mint, for wind. Aniseed. For wind. …It’s a very *windy* house.`] },
  empty: `T calm: The cradle’s still rocking.`,
  home: `huda calm: Good. Somebody in. Hold these.
T wonder: What are they?
huda dry: Slippers. They *start out* in twos. That’s all anybody knows about them.`,
  again: [`huda happy: Bulbul said a word this morning.
T glad: What word?
huda dry: *“Goat.”* I’d been hoping for *“mother.”*`, `tariq happy: I slept for four *hours!* I’d forgotten there was a *middle!*`],
  asleep: `tariq sleep: …boom… boom… boom… there’s a good girl…`,
  tuck: `huda sleep: …whose is this one?…
T calm: *It’s Tamra.*
huda sleep: …*loud*… fistful of beard…`,
  bye: `huda calm: *Quietly!* …Oh, that was *very* good.`,
  tale: `huda calm: She’s asleep.
huda calm: He’s asleep.
tariq sleep: …zzz…
huda happy!: …*He’s* asleep. I’m going to sit here and do nothing at *all.*`,
},
siraj: {
  none: `T calm: He’ll be out with the pole.`,
  greet: `siraj calm: Come in. Mind the… well. *Everything.* I don’t keep a light on.`,
  visit: `> siraj @host sitTea
T wonder: You light *two hundred* lamps.
siraj proud: Two hundred and four.
T wonder: And you haven’t got *one?*
siraj calm: By the time I’ve hung my pole up, love, I’m full of it up to *here.*
> siraj pour 2.2
siraj happy: You sit a minute. Your eyes start to find things.
T wonder: I can see… the *window.* The whole square’s lit up.
siraj calm!: That’s the thing about a lamp. You never see your own. You see *other* people’s.`,
  alone: `> siraj @alone sitEdge
siraj calm: Evening, small one. No, no, don’t get up.
siraj happy: Two hundred and four. She did the west side. We start at the middle one, so as to start *together.*
siraj sly: …I went slowly on the first lamp. I said the wick was damp.
> wait 1.2
siraj calm: It wasn’t damp.`,
  give: `> goat bump`,
  caught: `> if 3
T sly: The wick wasn’t *damp.*
> else
T wonder: Who are you *talking* to?
> end
siraj shock: Who’s *there?*
T calm: Tamra.
siraj worry: How long have you been stood in the *dark?*
T dry: I don’t know. It’s *dark.*
> if 3
siraj worry!: …You won’t tell Layla.
> else
siraj worry!: …I told Layla my wick was *damp.* I only wanted to go *slowly.*
> end
T calm: She said hers was damp *too.*
siraj wonder: …*Was* it?
T dry: It’s been dry since *spring,* Siraj.`,
  ask: `siraj worry: Under *my* lamps? It’d be like a cook eating out.
T sly: Layla might be there.
siraj calm: …
siraj happy!: I could just see if they’re *straight.*`,
  look: { l_jar: ['Look in the jar', `T wonder: There’s a *firefly* in it. The lid’s off. He could go, if he liked.`], l_poles: ['Look at the poles', `T think: A long one. A longer one. And a *very* long one, for the ones that think they’ve got away.`], l_bed: ['Look at the bed', `T calm: It’s made so neatly. You could post a *letter* in it.`] },
  empty: `T calm: Two hundred lamps out there. And not one in here.`,
  home: `siraj shock: Who’s that? …No, don’t say. *Tamra.* You breathe like somebody who’s about to ask something.`,
  again: [`siraj happy: Two hundred and *five.*
T wonder: There’s a new one?
siraj sly: No. I did the middle one twice.`, `siraj calm: Somebody waved at me last night. From right across the harbour.
T sly: *Somebody.*
siraj happy: I waved back.`],
  asleep: `siraj sleep: …sixty-one… sixty-two… oh, you’ve got a *moth*… sixty-three…`,
  tuck: `siraj sleep: …leave one on… for the others…`,
  bye: `siraj calm: Mind how you go. It’ll be bright out.`,
  tale: `siraj calm: I’ve never seen them from *underneath.*
layla sly: Some of them are crooked.
siraj happy!: …The wicks were damp.`,
  tale1: `siraj calm: I’ve never seen them from *underneath.*
siraj happy!: …I’m rather *good.*`,
},
hanan: {
  none: `T calm: She’ll be on the mat. With *homework.*`,
  greet: `hanan calm: *Feet.*
T calm: Wiped.
hanan sly: *Goat’s* feet.
T worry: …*All* of them?`,
  greetOf: { karim: `karim glad: She’s out! Come in! *Quick!*` },
  visit: `> hanan @host sitTea
hanan happy: Sit, sit. I’m not the teacher in *here.* In here I’m only tall.
T wonder: Is that where they go? The things you take off us?
hanan calm: Everything goes back at the end of the year. With a label on.
karim dry: Four of those are *mine.*
T think: Five balls, one boat, a kite…
hanan worry: The frog went back *early.*
> hanan pour 2.2
hanan calm!: I was the worst one in the class, you know. I had a *catapult.* My teacher took it off me, and gave it back the day I became one.
T wonder: Where is it now?
hanan sly: Where you’ll never find it.`,
  visitOf: { karim: `karim worry: She’s not in. I’m not *looking* in the chest.
T sly: Your hand’s in it.
karim dry: It’s looking on its *own.*` },
  alone: `> hanan @alone cheer
> tops
hanan glad: Go *on,* the red one! *Go* on!
hanan cross: No *bumping,* blue. I shall send you outside.
hanan proud: *Five* at once! Karim’s only ever done four.
hanan worry: …I must never tell him that.`,
  aloneOf: { karim: `> karim [-.95,1.25,3.3] fuss
karim calm: I’m not *opening* it. I’m only seeing if it’s *shut.*
karim worry: …It’s shut.
karim sly: I’ll just see if it’s *very* shut.` },
  give: `> goat bleat`,
  caught: `hanan shock: I was *marking.*
T glad: You had *five* going!
hanan worry: I was marking the… *floor.*
karim glad: Auntie! That’s *my* one!
hanan dry: It’s evidence.
T sly: I bet I can do *six.*
hanan calm: You most certainly cannot.
hanan proud!: …Shut the door.`,
  caughtOf: { karim: `karim shock: I was *dusting!*
T dry: With your whole *arm?*
karim sad: It’s my top. The red one. I only wanted to see if he was *all right.*
T calm!: Is he?
karim wonder: …He’s got a label. “*Karim. Till the end of the year.*” She’s drawn a *face* on it.` },
  ask: `hanan worry: I’ve got slates to mark.
T calm: All the children’ll be there.
hanan dry: That’s why I *wanted* the slates.
hanan happy!: …What’s the story about?`,
  askOf: { karim: `karim glad: Is it *late?*
T sly: It’s *very* late.
karim worry: Will Auntie be there?
T calm: She might.
karim happy!: …I’ll sit behind somebody *big.*` },
  look: { l_chest: ['Look in the chest', `T glad: My *boat!* I thought the *sea* had that!`], l_wall: ['Look at the drawings', `T proud: That goat’s one of mine. You can tell by the *expression.*`], l_slate: ['Look at the slates', `T sly: Sami’s spelled “elephant” by *drawing* one.`] },
  empty: `T calm: It’s very quiet, for somewhere with that many *toys* in it.`,
  home: `hanan dry: I see. And did you learn anything?
T sly: The chest’s not locked.
hanan calm: It never is. *That’s* the lesson.`,
  again: [`hanan calm: What’s seven sevens?
T worry: I’m only *visiting!*
hanan sly: That’s what they all say.`, `karim proud: Auntie gave me one back.
hanan calm: On *loan.*`],
  asleep: `hanan sleep: …one at a time… *hands*… yes, the goat…`,
  bye: `hanan calm: Tomorrow! On the mat! With a *clean* goat!`,
  tale: `hanan calm: Somebody has put a frog in my bag.
karim glad: You said you *missed* it!
hanan happy!: …I did say that.`,
},
sabir: {
  none: `T calm: He’ll be up at the well. Or down from it.`,
  other: true,
  greet: `sabir glad: Over *here!*
T wonder: I knocked on *that* one.
sabir worry: I know. I’m always behind the other one.`,
  visit: `> sabir @host sitTea
T wonder: Why’ve you got *two* front doors?
sabir calm: That one was my neighbour’s. I was carrying it for him. And then he moved.
T wonder: And all the jars?
sabir proud: That’s Monday. That’s Tuesday. That one’s for tears, but it’s mostly got *rice* in.
T wonder: And who’s *that?*
> sabir pour 2.2
sabir happy!: That’s His Majesty. He’s a fish. Thirty years I’ve been carrying water up that hill, and he’s the only one who ever *lived* in it.
T happy: Hello, Your Majesty.
sabir worry: He doesn’t know he’s a fish. We’ve never brought it *up.*`,
  alone: `> sabir @alone show
sabir happy: *Oh, the well is deep, and the rope is long…*
> sound sing
sabir glad: *…and the bucket comes up with the moon in…*
> sound sing
sabir calm: That’s the new verse. …You don’t like it.
sabir worry: No, no. I can tell. You’ve gone round the other way.`,
  give: `> goat drink`,
  caught: `T glad: That’s *lovely!*
sabir shock: *Oh!* …It’s only for him. Water-carriers don’t sing. You need the breath for the hill.
T wonder: Does it make the hill any shorter?
sabir think: …
sabir wonder!: Do you know, I’ve never *tried* it on the hill.`,
  ask: `sabir worry: I’d have to bring him. He doesn’t like being left.
T happy: Bring him!
sabir glad!: The *both* of us? *Out?* In the *evening?*`,
  look: { l_fish: ['Look at the fish', `T calm: Round he goes. He always looks as if he’s just *remembered* something.`], l_doors: ['Look at the doors', `T think: One’s for going out. And one’s for coming in *again.*`], l_jars: ['Listen to a jar', `T wonder: You can hear the *well.*`] },
  empty: `T calm: It’s cool in here. Everything’s *listening.*`,
  home: `sabir shock: Which door did you use?
T calm: That one.
sabir glad: Then *I’ll* use this one!`,
  again: [`sabir glad: I sang it on the hill!
T glad: Was it *shorter?*
sabir happy: No. But I got to the end of the *song.*`, `sabir worry: He’s been looking at the window all day.
T wonder: The *fish?*
sabir calm: I’ve turned him round. Now he can see the door.`],
  asleep: `sabir sleep: …and the bucket… comes up… with the *moon* in…`,
  bye: `sabir happy: Not that one! The other… no. Yes. *That* one.`,
  tale: `sabir worry: I’m going to do it. I’m going to do *one verse.*
T glad: *Oh, the well is deep…*
sabir happy!: *…and the rope is long…*
> sound sing`,
},
tower: {
  none: `T think: Nobody in. That’s odd. There’s usually *one* of them.`,
  greet: `masud sleepy: …Is it night?
T calm: It’s the afternoon.
masud calm: Then come in. I’ve got an hour before I’m any use.`,
  greetOf: { porter: `porter calm: It’s open. Mind the parcels. They’re other people’s.` },
  visit: `> masud @host sitTea
T wonder: There’s *two* coats.
masud calm: That’s the porter’s. He has it nights, I have it days. Same room, same bed. It’s always *warm.*
T wonder: What’s he like?
masud think: I’ve never met him.
T shock: You *live* with him!
masud happy: He leaves me drawings. That’s a house: the roof’s mended. That’s a cat. That means there’s a cat.
masud worry: And I leave him letters. He’s never said a *word* about them.
T think!: …Masud. I don’t think he can *read.*
masud shock: …*Nine years.*`,
  visitOf: { porter: `> porter @host sitTea
T wonder: Who does the drawings?
porter proud: Me. For the other fellow. He has the place days.
T wonder: What does *he* leave *you?*
porter worry: Worms. Rows and rows of little worms.
T calm: …That’s *writing.*
porter sad!: I know it is. I’ve just never liked to say. I keep them all. I look at them when I can’t sleep. They look… *kind.*
T calm: That one says *“there’s soup.”* That one says *“I hope the hill was short today.”*
porter wonder: …He asked about the *hill?*` },
  alone: `> masud @alone write
masud think: *Dear friend.* …Too much. *Dear porter.* …That’s his *job.*
masud calm: *Dear coat.*
masud happy: *Dear coat. There’s soup. I hope the hill was short today.*`,
  aloneOf: { porter: `> porter @alone write
porter think: A line. Another line. Two ears…
porter calm: That’s a cat. No. That’s… *that’s* a cat.
porter happy: He’ll like that.` },
  give: `> goat bump`,
  caught: `masud shock: *Halt!* Who goes… oh.
> if 2
T sly: Who’s *“Dear coat”?*
> else
T wonder: Who are you *writing* to?
> end
masud worry: The porter. We share. I’ve never met him.
T shock: You *live* with him!
masud calm: He’s out when I’m in. He leaves me drawings. I leave him letters. He’s never once written *back.*
T think!: Masud… I don’t think he can *read.*
masud shock: …*Nine years.*`,
  caughtOf: { porter: `porter shock: *Oof.* I nearly dropped it.
T calm: Dropped what?
porter calm: …The chalk.
T wonder: Is it for Masud?
porter sad!: He leaves me worms. I know they’re not worms. I know it’s writing. I’ve just never liked to *say.*
T calm: That one says *“I hope the hill was short today.”*
porter wonder: …He asked about the *hill?*` },
  ask: `masud worry: I start when everybody stops.
T happy: Then come *before* everybody stops.
masud calm: …Does Halima go?
T sly: She *might.*
masud happy!: I’ll polish the lamp.`,
  askOf: { porter: `porter wonder: To *sit?* All evening?
T happy: All evening!
porter worry: …What do I *carry?*
T calm: Nothing.
porter calm!: I’ll bring a basket. Just to be on the safe side.` },
  look: { l_coats: ['Look at the coats', `T wonder: A big coat and a *bigger* coat.`], l_notes: ['Look at the drawings', `T calm: A sun. A house. A cat. A goat. And a man, waving.`], l_parcels: ['Look at the parcels', `T dry: *“This way up.”* …It isn’t.`] },
  empty: `T think: One bed. Two coats.`,
  home: `masud calm: Who goes there?
T calm: I’m already *here.*
masud think: …Then who came in?
T dry: You did.
masud happy: All’s well.`,
  again: [`masud happy: I drew him one. It took me all morning.
T wonder: What is it?
masud worry: It’s a *hill.* …It’s meant to be a *short* one.`, `masud calm: Nothing happened last night. I was there for *all* of it.`],
  asleep: `masud sleep: …two o’clock… and all’s well… three o’clock… and *mostly*…`,
  asleepOf: { porter: `porter sleep: …smaller baskets… and inside of *those*… smaller baskets…` },
  tuck: `masud sleep: …all’s well?…
T calm: *All’s well.*
porter sleep: …put it down there… that’s heavy… no… that’s a *cloud*…`,
  bye: `masud calm: All’s *well!*`,
  tale: `porter wonder: …You’re the *coat.*
masud wonder: You’re the *cat!* There’s a cat! *There’s a cat!*
porter happy: There *was* a cat.
masud happy!: …I hope the hill was short today.
porter happy: It was, today.`,
},
zaman: {
  none: `T calm: He’ll be with the clocks. The *other* clocks.`,
  greet: `zaman glad: You’re *exactly* on time!
T wonder: For what?
zaman proud: I’ll find out.`,
  visit: `> zaman @host sitTea
zaman happy: Tea! It’s always teatime. You only have to look at the right clock.
T wonder: Which one’s the *real* time?
zaman think: The sundial says it’s early. The sand says it’s nearly over. The candle says it depends how hard you *breathe.*
T wonder: And the elephant?
zaman sad: The elephant and I aren’t speaking.
> zaman pour 2.2
zaman calm!: My wife used to set them. Every evening. And when it went quiet, I couldn’t remember which one had been *right.* So I kept them all going.
T calm: Which one did *she* like?
zaman happy: The plate.`,
  alone: `> zaman @alone listen2
zaman calm: Good evening. Good morning. Good *night.* …Good Thursday.
zaman worry: Not all at once, please. One at a *time.* That’s the whole *idea.*
> hush
zaman calm: …
> wait 1.6
zaman happy: There. *Just* there.`,
  give: `> sound chime`,
  caught: `zaman shock: You’re *early!*
T worry: For what?
zaman worry: I don’t *know!* I hadn’t *decided!*
T wonder: What were you doing?
zaman calm: Stopping them. Just for a breath. The best time there is, is the bit in between.
T calm: What happens in it?
zaman happy!: Nothing. *Listen.*
> hush
> wait 2.2
T calm: …Oh, *yes.*`,
  ask: `zaman worry: What *time?*
T calm: When it gets dark.
zaman wonder!: You mean… you just *look?* At the *sky?*`,
  look: { l_clocks: ['Ask the elephant', `T wonder: He’s got his trunk up. He’s *thinking* about it.`], l_dial: ['Stand on the sundial', `T glad: I’m the *hand!* It’s half past *me!*`], l_candles: ['Look at the candles', `T sly: If you blew, it’d be *tomorrow.*`] },
  empty: `T wonder: *Tick. Tock. Tack.* …One of them’s *humming.*`,
  home: `zaman glad: Oh, good. I was afraid I’d missed me.`,
  again: [`zaman happy: Safiya lent me a cup. I’m to bring it back.
T wonder: When?
zaman glad: She didn’t *say!*`, `zaman proud: I’ve made one with no hands at all. It’s never been wrong.`],
  asleep: `zaman sleep: …is it now?… …is it *now?*…`,
  bye: `zaman glad: Come back *yesterday!*`,
  tale: `zaman wonder: It’s *now.*
T calm: What is?
zaman glad!: *All* of it!`,
},
rima: {
  none: `T calm: She’ll be on the stall. Or up a hill, with a jar.`,
  greet: `rima worry: Quick, in, before anything gets *out.*`,
  visit: `> rima @host sitTea
T wonder: It’s *raining* on that plant.
rima dry: It was only meant to be a sample.
T shock: And that’s *snow!*
rima proud: Off the top of a mountain. A man brought it down in his hat.
T wonder: What’s in the one with its cork out?
rima calm!: Last summer. The evening of the big moon. I open it when it’s cold. …Put your hand there.
> sound crickets
T happy: It smells of *melons.*
rima happy: That was a *good* one.`,
  alone: `> rima @alone sniff
rima calm: Only a little. There’s got to be some *left.*
> sound crickets
rima happy: …There’s the music. There’s the boats. There’s Mother, laughing at something.
> wait 1
rima sad: I never did hear what it was. I always put the cork back just *before.*`,
  give: `> goat sneeze`,
  caught: `rima worry: The *door!* You’ll let it *out!*
T worry: Is it all right?
rima calm: It’s only the one evening. I’ve been making it last for four years.
T wonder: Why don’t you let it *finish?*
rima sad: Then I’d know what she was laughing at.
T calm!: Isn’t that the *good* bit?
rima wonder: …
rima happy: I’ll think about it.`,
  ask: `rima wonder: An evening *out?* One that’s never been *corked?*
T glad: *Fresh!*
rima sly!: I’ll bring an empty one.`,
  look: { l_cloud: ['Poke the cloud', `> sound growl
T worry: It *growled* at me.
rima dry: It’s only small. It’s *practising.*`], l_cold: ['Look at the cold shelf', `T wonder: *Icicles!* …Fulful. *No.*`], l_summer: ['Smell last summer', `> sound crickets
T happy: Melons. And somebody’s playing the oud, a long way off.`] },
  empty: `T wonder: There’s a *cloud* in here. All on its own.`,
  home: `rima shock: You didn’t shake anything?
T worry: No!
rima calm: Good. That’s Tuesday’s wind, and it’s in a *mood.*`,
  again: [`rima happy: Fine till sunset. After that, *finer.*`, `rima worry: Somebody’s returned a breeze. He says it’s got a *smell.*
T think: It has.
rima dry: It’s been to *his* house.`],
  asleep: `rima sleep: …scattered showers… mostly on the *mint*…`,
  bye: `rima happy: You won’t need a hat! I’ve *got* the rain, it’s in here!`,
  tale: `rima calm: I let it finish. Last summer.
T wonder: What was she *laughing* at?
rima happy!: *Me.* I’d got melon on my nose.`,
},
dunya: {
  none: `T calm: She’ll be under the tree, telling it something.`,
  greet: `dunya happy: Come in, come in! You’re just in time for the *middle.*`,
  visit: `> dunya @host sitTea
T wonder: Are those *all* stories?
dunya proud: Every one.
T think: *“Two onions. Lamp oil. String.”*
dunya sly: It’s a *very* old story.
T dry: *“Fish, if cheap.”*
dunya happy: And *was* it? That’s what keeps people awake.
hadi happy: She makes it all up. I’ve looked.
> dunya pour 2.2
dunya calm!: I don’t make it up. I leave the door open, and see who comes in. …Like you.`,
  alone: `> dunya @alone tellStand
dunya calm: And the girl said to the whale, *“You have only the one sandal, sir.”*
dunya think: You, at the back. You’ve heard this one.
dunya worry: Yes, I *know* a whale hasn’t any feet. That’s the *sad* part.
dunya sly: And just then, very slowly, the door opened… and standing there was…
> wait .9`,
  give: ``,
  caught: `dunya glad!: …a *GIRL!* With a *GOAT!*
> sound flutter
T shock: You *knew* I was there!
dunya proud: Somebody always is. That’s the whole trick of it.
T wonder: What does she do next? The girl?
dunya happy: I was hoping *you’d* know.`,
  mine: `dunya calm: I’ve got the story, for tonight. I haven’t got the *people.* They work, they get home, they shut the door.
T wonder: Has nobody *asked* them?
dunya calm!: Do you know… I don’t think anybody’s *knocked.*
T proud: *I* can knock.`,
  look: { l_screen: ['Look at the screen', `T wonder: The ship *moved!* …No. It was only the lamp behind it.
dunya sly: That’s what *I* tell people.`], l_birds: ['Say hello to the birds', `T happy: They’ve all gone quiet. They think I’m going to *say* something.`], l_scrolls: ['Read one', `T think: *“Soap. Lentils. See about the roof.”* …I want to know about the *roof.*`] },
  empty: `T wonder: Seventeen birds. And they’ve all turned round to see who it is.`,
  home: `dunya glad: There she is! And I’d only *just* got to that bit.`,
  again: [`dunya happy: It’s a good one tonight. I don’t know how it ends.
T wonder: What if it’s *sad?*
dunya calm: Then we shan’t stop there.`, `hadi worry: She’s told the parrot the end. He won’t stop *saying* it.`],
  asleep: `dunya sleep: …and then… and *then*… and then it got late…`,
  bye: `dunya happy: To be *continued!*`,
},
samira: {
  none: `T calm: She’ll be up on the balcony, not talking to anybody.`,
  greet: `samira happy: Come in, come *in!* You’ve been to *hers,* haven’t you? I can tell.`,
  visit: `> samira @host sitTea
samira proud: There. Everything just so. Not like *some* people’s.
T think: It’s *exactly* like Amina’s.
samira shock: It is *not!*
T dry: Same cups. Same cushions. Same half a plate.
samira worry: …She’s still *got* hers?
> samira pour 2.2
T calm: It’s on the wall. In the same place.
samira sad!: We broke it between us. Twenty years ago. I don’t know which of us let *go.*
samira calm: I’d have thrown mine out. If she had.`,
  alone: `> samira @alone listen2
samira calm: She’s coughing. That’s the *damp.* I *told* them about the damp.
samira cross: Not that I’m listening.
> sound bump
samira worry: …That’s the chair. She’s stood on the *chair* again. At *her* age.
> wait 1.2
samira calm: Go on. Down you get. …*There.*`,
  give: `> goat bleat`,
  caught: `samira cross: I was *dusting.* The *wall.*
T sly: With your *ear?*
samira dry: It’s a very quiet sort of dust.
T happy: You could just *ask* her how she is.
samira shock!: And let her know I’d *wondered?*`,
  ask: `samira cross: Is *she* going?
T calm: I don’t know. Shall I say you asked?
samira shock: *No!*
samira calm!: …Say I’ll be on the *left.*`,
  look: { l_dish: ['Look at the plate', `T wonder: It’s *half* a plate. It’s got its own hook. It’s been *polished.*`], l_jars: ['Look at the jars', `T think: They’re all turned so the labels face the wall. The wall *she’s* behind.`], l_wool: ['Look at the knitting', `T think: It’s a shawl. It’s too small for Samira. …It’d fit *Amina.*`] },
  empty: `T calm: Everything’s been put *just* so.`,
  home: `samira worry: Did *she* send you?
T calm: No. I came by myself.
samira sad: Oh. …No, that’s good. That’s *good.*`,
  again: [`samira proud: I’ve been thinking about what I’d say to her. If I did.
T wonder: What *would* you say?
samira dry: *“You started it.”*`, `samira happy: She’s got a new cushion. A *red* one. I heard it.`],
  asleep: `samira sleep: …I’ll let go if *you* let go…`,
  bye: `samira proud: If you see my sister, tell her I’m *very well!*`,
  tale: `samira cross: Tell my sister she’s got it *upside* down.
amina cross: Tell my sister it’s *round.*
> sound clink
T happy: …It fits.
amina calm: You’ve *polished* yours.
samira calm!: So have *you.*`,
  tale1: `samira proud: I’m on the *left.*
T wonder: The left of what?
samira worry: …She’s not *here,* is she? …No. Well. I’m on the left of *that.*`,
},
amina: {
  none: `T calm: She’ll be on the balcony, being *not* spoken to.`,
  greet: `amina happy: There you are! I knew you’d come to me *first.*`,
  visit: `> amina @host sitTea
amina proud: Twenty years I’ve kept this house, and I’ve never asked *her* how to do a single thing.
T think: It’s *exactly* like Samira’s.
amina shock: She *copied* me!
T dry: Same cups. Same cushions. Same half a plate.
amina worry: …She *kept* it?
> amina pour 2.2
T calm: It’s on the wall. It’s the *other* half.
amina sad!: I only kept mine because I thought she’d thrown hers *out.*
amina happy: …The silly old *thing.*`,
  alone: `> amina @alone stir
amina cross: Too much salt. *She* always put in too much salt.
amina think: …
amina calm: I’ve done it her way again.
> wait 1
amina sad: It’s *nice.* That’s what’s so annoying.`,
  give: `> goat bleat`,
  caught: `amina shock: I never *said* that!
T sly: Said what?
amina cross: That it was *nice!*
T dry: That *what* was?
amina worry!: …You’re a very dangerous child.
amina calm: Sit down. Have some soup. It’s got too much salt in.`,
  ask: `amina cross: Not if *she’s* there.
T sly: She says she’ll be on the left.
amina dry: She *would.*
amina calm!: …I’ll be right next to her, then. So that she can’t *see* me.`,
  look: { l_dish: ['Look at the plate', `T wonder: Half a plate. I’ve seen the *rest* of that.`], l_jars: ['Look at the jars', `T think: Salt. Salt. *Salt.* …And one that says *“Hers.”*`], l_wool: ['Look at the knitting', `T think: It’s a shawl. It’s too big for Amina. …It’d fit *Samira.*`] },
  empty: `T think: I’ve *been* here before. Only the other way round.`,
  home: `amina sly: Been to *hers,* have you?
T calm: They’re the *same.*
amina proud: Mine’s the same *better.*`,
  again: [`amina sly: She sneezed at noon. I nearly said *“bless you.”*
T wonder: Why didn’t you?
amina proud: I said it *quietly.*`, `amina calm: How’s she looking?
T sly: Who?
amina cross: …*Nobody.*`],
  asleep: `amina sleep: …*you* let go… no, *you*…`,
  bye: `amina proud: If you see my sister, tell her I’m *better!*`,
  tale: `amina cross: Tell my sister she’s in my *light.*
samira cross: Tell my sister it’s *everybody’s* light.
> sound clink
T happy: …It fits. The *plate.* It *fits!*
samira calm: You’ve polished yours.
amina calm!: So have *you.*`,
  tale1: `amina proud: *She’s* not here, I see.
T sly: Were you looking?
amina cross: I was looking for somewhere to *sit.*`,
},
chess: {
  none: `T think: They’ll be in the yard. It’s somebody’s *turn.*`,
  greet: `zayd calm: It’s open!
zaki cross: *I* was going to say that.`,
  visit: `> zayd @host sit
> zaki @guest sit
T wonder: What’s the line for?
zayd calm: That’s *his* side. This is *my* side.
zaki calm: *That’s* his side. *This* is my side.
T dry: That’s what he *said.*
T wonder: Who’s winning?
zaki sly: It’s very close.
zayd calm: It’s been close for thirty-one *years.*
T wonder: What happens when somebody *wins?*
zayd worry: …
zaki worry: …
zaki calm!: …Tea?`,
  alone: `> zaki bed
> zayd @host chess
zayd calm: He’s left his queen out in the open. After thirty-one *years.*
zayd sly: …Nobody’s looking.
> sound click
zayd happy: There. She’s safe. He’ll think he did it *himself.*
> zayd bed
> wait .8
> zaki @guest chess
zaki sly: …Is he off? …He’s left his king standing in the *road,* the old fool.
> sound click
zaki happy: Back you go, sir.`,
  give: `> goat bump`,
  caughtBy: n => n > 3 ? 'zaki' : 'zayd',
  caught: `> if 2
T shock: You’re *cheating!*
> else
T wonder: Whose *turn* is it?
zayd worry: …*His.*
T shock: Then you’re *cheating!*
> end
> if 4
zaki worry: *Shhh!*
T wonder: You’re cheating for *him!*
zaki sad: If he loses, he’ll stop. And if he stops, who’d I *sit* with?
T calm!: …He does it for *you.*
zaki wonder: He *never.*
T sly: I *saw* him. The queen.
zaki happy!: …That *terrible* old man.
> zaki @guest chess
> else
zayd worry: *Shhh!* He’s *asleep.*
T wonder: You’re cheating for *him!*
zayd sad: If he loses, he’ll stop. And if he stops, who’d I *sit* with?
zaki sleep: …he does it every *night…*
zayd shock: …
zaki happy!: …That *terrible* old man.
> zayd @host chess
> end`,
  ask: `zayd worry: We’d have to stop the game.
zaki calm: We could *bring* the game.
T glad: Bring the *game!*
zayd proud!: …He’ll be *insufferable,* with an audience.`,
  look: { l_line: ['Look at the line', `T calm: It’s been rubbed out, in one place. Just about as wide as *two people.*`], l_board: ['Look at the board', `T think: There’s *dust* on one of the pawns. He’s been brave for a very long time.`], l_mess: ['Look at the mess', `T dry: You can tell whose side’s whose.
zaki proud: It’s *arranged.*`] },
  empty: `T dry: One half’s tidy. The other half’s *Zaki.*`,
  home: `zayd calm: You’re on *his* side.
zaki proud: She *chose* it.`,
  again: [`zayd calm: Your move.
zaki sly: It’s been my move since *spring.*
zayd happy: Take your time.`, `zaki worry: He’s being *nice.* I don’t like it.
T sly: Maybe he *likes* you.
zaki shock: After *thirty-one years?*`],
  asleep: `zayd sleep: …check…
zaki sleep: …no it *isn’t*…`,
  tuck: `zayd sleep: …is he warm enough?…
T wonder: *Who?*
zayd sleep: …nobody… that *terrible* old man…`,
  bye: `zayd calm: Mind the line!`,
  tale: `zayd calm: Your move.
zaki sly: *Is* it?
T glad: *Everybody’s* watching this time!
zayd worry: …Then we’ll have to do it *properly.*
zaki happy!: Tomorrow.`,
},
daoud: {
  none: `T calm: He’ll be on the gate, writing us down.`,
  greet: `daoud calm: Name?
T dry: *Tamra.*
daoud calm: Purpose?
T calm: Visiting.
daoud glad: *Visiting!* Nobody’s *ever* put *visiting!*`,
  greetOf: { mimi: `mimi calm: Name?
T dry: *Tamra.*
mimi proud: Purpose?
sami glad: She’s come to *play!*
mimi think: “*Play.*” How do you spell “play”?`, jiddo: `jiddo happy: Who’s that? Come in, come in. Mind the sun, it’s on the floor.` },
  visit: `> daoud @host sitTea
daoud happy: Sit! I’ll write it d— no. I’m at home. I *shan’t* write it down.
daoud worry: …I’ll just remember it very *neatly.*
mimi sly: *I* write everything down as well.
T wonder: What do you write?
mimi proud: *Papa.* *“Sneezed. Twice. Went out. Came back. Had forgotten hat.”*
daoud shock: That’s a *private* book!
jiddo happy: I never write anything down. I’m always so *surprised.*
> daoud pour 2.2
daoud calm!: Look, there, on the door frame. That’s Mimi. That’s Sami. …And that’s me. He still measures me.
jiddo sly: He’s *shrinking.*`,
  visitOf: { mimi: `> mimi @work write
mimi calm: *“Girl. One. Goat. One. Goat is looking at the ball.”*
sami worry: Don’t let him *eat* it.
T think: He’s only *thinking* about it.
mimi proud: *“Goat. Thinking.”*
sami glad: Put me down! Put “Sami, growing”!
mimi dry: I’ve got you down as “Sami, *noise.*”`, jiddo: `jiddo calm: They’ve all gone out, and left me with the wall. It’s a good wall. It keeps the sun in.
T wonder: Have you always lived here?
jiddo happy: I was born in that corner. I’ve got as far as *this* one.` },
  alone: `> daoud @alone sitRead
daoud calm: In: the porter, nine times. In: Rima. In: a goat. The *same* goat. The goat *again.*
daoud happy: In: Mimi, running. In: Sami, running after.
daoud think: *Out…*
> wait 1
daoud sad: No. I never put *out.* It looks so *final,* written down.`,
  aloneOf: { mimi: `> mimi @work write
> sami @sami hop
mimi calm: *“Before lunch. Sami hopped.”*
sami glad: Put how *many!*
mimi dry: *“Too many.”*
> wait .8
mimi think: *“Papa writes everybody down. Nobody writes down Papa.”*
mimi happy: *“I do.”*` },
  give: `mimi glad: *Papa!* There’s a girl *in!*`,
  caught: `daoud shock: You’re *in!* I haven’t written you *in!*
T worry: I’ll go out again.
daoud worry: Don’t go *out!*
T wonder: Why’s there nothing under *“out”?*
daoud calm!: Because then I’d have to wait for them to come back. I *do* wait. I just don’t like to see it in *writing.*
T happy: …Well. I’m *in.*
daoud happy: You’re *in.*`,
  caughtOf: { mimi: `mimi shock: You’re not *down!* When did you come *in?*
> if 3
T dry: At “too many.”
> else
T dry: Just before *lunch.*
> end
mimi cross: That’s *private.*
T calm: It’s *nice.* You should show him.
mimi worry: He’d only correct the *spelling.*
sami glad: He’d *CRY!*
mimi happy!: …That too.` },
  ask: `daoud worry: And who’d mind the *gate?*
T calm: Nobody. It’d just be… *open.*
daoud shock: …
mimi glad: *I’ll* write it down!
daoud wonder!: …*Open.*`,
  askOf: { mimi: `mimi calm: *We* go every night. It’s Papa who never comes.
T wonder: Why not?
mimi sad: He says, who’d mind the *gate?*
T sly: Put him down for *“visiting.”*
mimi proud!: …I’ll write him an *appointment.*` },
  look: { l_marks: ['Look at the door frame', `T wonder: Sami. Mimi. Mimi on *tiptoe.* …And one right up here that says *“Daoud, aged forty-four.”*`], l_ledger: ['Look at the book', `T think: In, in, in, in, *in.* …There’s nobody under *“out.”*`], l_beds: ['Look at the beds', `T happy: Small. Smaller. *Daoud.*`] },
  empty: `T calm: Three beds, a ball, and a book with *everybody* in it.`,
  home: `daoud shock: You came in and I wasn’t *there!*
T calm: You can still write it down.
daoud worry: But I’d have to put *“apparently.”*`,
  again: [`mimi proud: *“Papa hummed. All day. Reason unknown.”*
daoud happy: I’m only *happy!*
mimi think: *“Claims to be happy.”*`, `jiddo happy: Come and sit in the sun. It’s just gone round to *here.*`],
  asleep: `daoud sleep: …name?… …purpose?… …oh, it’s *you*… go on through…`,
  tuck: `daoud sleep: …’s everybody *in?*…
T calm: *Everybody’s in.*
sami sleep: …five more kicks…`,
  bye: `daoud proud: *Out:* Tamra. *Back soon.* …There. That doesn’t look so bad.`,
  tale: `daoud proud: I’ve left the gate *open.*
T glad: How does it feel?
daoud worry: *Draughty.*
daoud happy!: …But look. *Look.* Everybody’s *in.*`,
},
};
// ---- places that are nobody's house, or everybody's
TALK.sitti = {
  own: true,
  visit: `> sitti @host sitTea
sitti calm: Hands.
T worry: They’re *clean.*
sitti dry: They’re *yours.*
> sitti pour 2.2
T wonder: Sitti, did you always live here?
sitti happy: No. I came in on a boat, and it had a hole in it. I thought, I’ll only stop until it’s mended.
T wonder: How long did that take?
sitti calm!: I never got round to mending it.`,
  again: [`sitti dry: Eat something. You’ve been let in and out of every house in town, and I expect they all gave you *tea.*`, `T wonder: Sitti, is it rude to go in if nobody answers?
sitti calm: It depends what you do when you’re in there.`, `sitti sly: That goat’s put on weight. He’s been *visiting.*`],
  look: { l_map: ['Look at the map', `T happy: That’s the bite. And that’s where we *went.* It was in there all the time.`], l_shelf: ['Look at the shelf', V => { const L = V.given.filter(k => PRESENT[k]), seen = V.saw ??= new Set(), k = L.find(q => !seen.has(q)) ?? L[(V.nth.shelf = (V.nth.shelf ?? -1) + 1) % (L.length || 1)]; if (!k) return 'T calm: There’s nothing on it yet. Sitti says it isn’t empty. It’s *early.*'; seen.add(k); return V.at.up.some(q => q.n === 'sitti') ? PRESENT[k] : PRESENT[k].replace(/^sitti \w+!?: .*$/gm, '').trim() || `T happy: That’s from *${WHOSE[k]}.*`; }], l_window: ['Look out', `T calm: There’s the lighthouse. *One* home. Six to go.`] },
  empty: `T calm: Everything’s where it lives.`,
  asleep: `sitti sleep: …not *in* the boat, dear… the goat goes *next* to the boat…`,
  bye: ``,
};
TALK.mosque = {
  own: true, hush: true,
  first: `T wonder: It’s like being inside a *shell.*`,
  look: { l_niche: ['Look', `T calm: It’s the quietest blue I’ve ever seen.`] },
  again: [`T calm: Is it all right if I just *sit?*
yasin happy: That’s what it’s *for.*`, `T wonder: Who made all the little arches?
yasin calm: A great many people. One each. Not one of them signed it.
T wonder: Why not?
yasin happy: I expect they thought it was *finished.*`, `yasin calm: You came in very quietly.
T calm: Fulful’s outside. He’s minding the shoes.
yasin worry: …Is he.`],
  shoe: `T shock: *Fulful!* That’s somebody’s *shoe.*
T dry: Put it *back.* …The other way *up.*`,
};
// Four hundred and six chairs, and nobody ever knocked
TALK.palace = {
  // she came in by the window. He came in by the door, as he always does, and got there first
  sill: `T shock: …How did *you* get in?`,
  sheets: `bahir wonder!: …You came up my *sheets!*
T worry: They were just *hanging* there.
bahir sad: I got as far as the *third* one.
bahir calm: …It was very *dark.* And then it was *breakfast.*
bahir wonder: What’s at the *bottom?*
T think: …*Sand.*
bahir glad!: …*Sand!*`,
  sheetsNow: `bahir proud: I use the *door,* these days.`,
  running: `T wonder: …Somebody’s *running.*`,
  first: `bahir shock: *Yes?* …No. *Who goes there?* …No. I mean *yes?*
T wonder: …Hello.
bahir wonder: You *knocked.*
T worry: Wasn’t I supposed to?
bahir glad: Do it *again!*`,
  second: `bahir proud: *Come in!*
bahir happy: …Thirty years, I’ve wanted to say that.`,
  greet: `bahir glad: Come in! I was only standing *near* the door.`,
  greetOf: { latif: `latif calm: His Majesty is *out.*
latif proud: I’ll say that again, if I may. His Majesty… is *out.*` },
  none: `T glad: Nobody’s *in!* …Oh, *good.*`,
  visit: `> bahir @show show
bahir happy: Sit *anywhere!* There’s four hundred and six.
T wonder: Who sits in them all?
bahir calm: I take turns.
> sit
> if seated
> bahir @host belly
T wonder: It’s *cold.*
bahir wonder!: …So *that’s* what it looks like, with somebody in it.
> end
bahir happy: Tuesdays, I have that one. It’s got a view of the *others.*
T wonder: What’s your *name?*
bahir calm: Sultan.
T dry: That’s not a *name.* That’s a *job.*
bahir think: …
bahir worry!: Nobody’s asked me that for thirty years.
bahir wonder!: …Bahir. I *think* it’s Bahir.
T happy: I’m Tamra. And that’s Fulful, and he’s…
> goat page
> cam goat
T shock: …*eating* your *book!*
bahir calm: Oh, that’s only the visitors.
T worry: Who was *in* it?
bahir calm: *“Nobody.”* Every day. Latif’s got very *neat* at it.
T worry: He’s eaten *nobody.*
bahir glad!: Then we shall have to write down *somebody!*`,
  alone: `> bahir [-1.4,6.4,1.75] show
bahir happy: Good evening. Good evening! You’re looking very *upright.*
bahir calm: And how are the children? …*Stools* already! They do grow.
> bahir [1.7,6.4,1.9] show
bahir sly: Now, you two must know each other. No? You’ve been side by side since the *spring.*
> wait .9
bahir sad: …Well. This has been lovely. We must do it again *tomorrow.*`,
  // she got up on the table and ran down it. It had never once crossed his mind; so now, when nobody's looking
  table: [`bahir shock: You’re on the *table!*
T worry: …Sorry.
bahir wonder: Thirty years. It never *once* crossed my mind.`, `bahir happy: Mind the *candles!*`],
  tableOf: [`latif calm: There are four hundred and six *chairs.*
T dry: I couldn’t *choose.*`, `latif calm: Four hundred and *six.*`],
  aloneUp: `> bahir [-2.47,4.84,1.2,.77] show
bahir wonder: …It’s quite *high,* up here.
bahir glad: Good evening! Good evening! …Don’t get *up.*
> bahir [1.76,4.84,1.57,.77] show
bahir happy: Excuse me. Mind your *cups.*
> wait .9
bahir calm: …You can see the *door,* from up here.`,
  give: `> goat chew`,
  caught: `bahir shock: A *burglar!*
T worry: I’m *not* a—
bahir glad!: A *real* one! *Latif!* We’ve got a *burglar!*
bahir happy: What would you like to *take?*
T worry: *Nothing!*
bahir sad: Oh, *do.* Nobody’s ever wanted anything. …Would you like a chair?
T dry: What would I do with a *chair?*
bahir think!: Sit in it. …I’ve never got much further than that, myself.`,
  ask: `T happy: Dunya’s telling a story tonight. Under the tree. *Come!*
bahir wonder: Is *that* what it is?
T wonder: What *what* is?
bahir calm!: The light, down there. I sit in the window and I watch it. There’s been *more* of it, lately.
T glad: Then *come!*
bahir worry: Oh, I couldn’t. They all *bring* something. I’ve seen them. I wouldn’t know what to *bring.*
T calm: You don’t need to bring anything. There’s cushions, and everything.
bahir sad!: …Ah. Then they’ve got all they need.
bahir calm: Only… if they should ever run *out.*
T proud: I’ll *knock.*`,
  look: { l_chairs: ['Count the chairs', `T think: Four hundred and three, four hundred and four, four hundred and *five…*
bahir calm: The goat’s behind the other one.`], l_table: ['Look at the table', `T wonder: It’s laid for *thirty.*
bahir calm: Latif does it every evening. He likes things to be *ready.*`], l_visitors: ['Look at the visitors’ book', `T think: *“Nobody. Nobody. Nobody.”* …On Fridays he does it with a *flower.*`], l_throne: ['Look at the throne', `T calm: The gold’s all worn off the chair *next* to it.`] },
  again: [`bahir glad: You came *back!* People don’t. …Well. People don’t come *forwards,* either.`, `bahir happy: I’ve been practising. Listen. *“Come in, come in, mind the goat.”*
T glad: That was *perfect!*
bahir proud: I did it to the *mirror.* It came in *straight* away.`, `bahir calm: That little boat’s back. The one with the hole in its sail.
T wonder: You can see *that?*
bahir happy: I can see *everybody.* The baker waves a cloth out of the window, mornings. I wave back.
T calm: …She’s shaking out the *flour.*
bahir calm: I know. I wave *anyway.*`],
  empty: `T happy: There’s nobody *here.*
T glad: …Isn’t that *nice?*`,
  asleep: `bahir sleep: …and how are the *stools?*…`,
  bye: `bahir glad: Come again! …I’ve wanted to say *that* one, as well.`,
  tale: ``,
  // and after that night, when half of the chairs have gone out
  after: {
    greet: `bahir glad: It’s *open!* It’s always open. …I just like it when you *knock.*`,
    greetOf: { latif: `latif calm: His Majesty is *out.*
latif proud: He’s out every *day.* I’ve had to buy a second *book.*`, jabir: `jabir calm: He’s out.
jabir happy: I’m only in to *see* it. Thirty years, I’ve had my back to it.` },
    none: `T calm: Out. …He’s never *in,* these days.`,
    visit: `> bahir @show show
bahir happy: Mind the gaps. They’ve nearly all gone *out.*
T wonder: Where are they?
bahir proud: *Everywhere!* There’s one on the quay. There’s one at the well. Jabir’s got one. He *sits* on it.
bahir calm: I counted them last night. A hundred and nineteen.
T worry: Doesn’t it feel *empty?*
bahir glad!: It was empty *before.* Now it’s only got *room.*`,
    visitOf: { latif: `T wonder: What’s *in* the new book?
latif calm: *“Tuesday. The baker. The baker’s goose. Eleven children. A parrot.”*
latif think: *“A goat.”* …I’ve asked it to sign.
> goat chew
T dry: That’s him signing.` },
    alone: `> bahir [-1.4,6.4,1.75] show
bahir happy: Good morning. Is anybody sitting here?
> wait .8
bahir think: …No. …No, I don’t *suppose* so.
bahir glad: They’ve all gone *out!*`,
    again: [`bahir calm: I’m only in to fetch another *chair.*`, `bahir happy: I’m having lunch with somebody tomorrow. I shan’t tell you who.
bahir sly: …They don’t know *either.*`, `T wonder: Are you still the Sultan, if you’re never here?
bahir think: I asked Latif that.
bahir happy: He says you can do it from *anywhere.* You only have to *mind* about people.`],
    empty: `T happy: It’s just a big room, now, with a hole in the chairs.`,
    look: { l_chairs: ['Count the chairs', `T think: …Hundred and seventeen, hundred and eighteen…
T glad: They’re getting *away!*`], l_table: ['Look at the table', `T wonder: He’s laid it for *thirty* again. …There’s crumbs at *all* of them.`], l_visitors: ['Look at the visitors’ book', `T happy: *“Everybody.”* …And a hoof.`], l_throne: ['Look at the throne', `T calm: Somebody’s put a *pot plant* on it.`] },
  },
};
// whoever has the Sultan to lunch, and what about
export const SULTAN = {
  yunus: `yunus proud: Look who *knocked!*
bahir glad: Did you know they’re small on *purpose?* So that somebody has to keep *filling* them!`,
  sitti: `bahir proud: I’ve wiped my feet. *Twice.*
sitti dry: He went out and came in again, so he could do it *twice.*`,
  chess: `zayd cross: Don’t *help* him.
bahir calm: I only said the king can’t go very *far.*
bahir happy: It isn’t *true,* as it turns out.`,
  safiya: `safiya calm: I’ve put out another cup.
bahir wonder: Is somebody else *coming?*
safiya happy: No. It’s *yours.* You can *leave* it here.`,
  idris: `idris calm: He asked if he could see a *fish.*
bahir wonder: It *looked* at me.`,
  layla: `layla cross: Don’t *touch* the—
bahir wonder: It’s *warm!*
layla dry: It’s a *lamp.*`,
  huda: `bahir wonder: She’s got hold of my *finger.*
tariq dry: She does that. You could be here till *Thursday.*
bahir glad: Oh, *good.*`,
  yasin: `yasin happy: We’ve been sitting here since *noon.*
bahir calm: Neither of us could think of anything that needed *saying.*
yasin happy: It’s been *lovely.*`,
  samira: `samira worry: There’s only *soup.*
bahir happy: She keeps on saying that. *“There’s only soup.”* I’ve had *three* bowls. There’s soup, and there’s *her,* and there’s a *window.*`,
  // if they have gone back to work, and left him to it
  door: `bahir glad: Come *in!* It isn’t my house. Come in *anyway!*`,
  left: `T wonder: Where *is* everybody?
bahir happy: They had to get back. They said, just pull the door *to* when you go.
bahir wonder!: …Nobody’s ever left me with a *door.*`,
  // he only remembered it because somebody asked
  name: `T wonder: What do we *call* you, when you’re not up *there?*
bahir think: …Nobody’s asked me that for thirty years.
bahir wonder!: Bahir. I *think* it’s Bahir.`,
};
// ---- mornings, in the loft
export const WHOSE = { yunus: 'Yunus', safiya: 'Safiya', halima: 'Halima', salim: 'Salim', khan: 'Nasrin and Nuri', idris: 'Idris', layla: 'Layla', siraj: 'Siraj', badr: 'Master Badr', yasin: 'Sheikh Yasin', ghali: 'Ghali', sabir: 'Sabir', zaman: 'Zaman', rima: 'Rima', dunya: 'Dunya', daoud: 'Daoud', huda: 'Huda', hanan: 'Hanan', chess: 'Zayd. Or Zaki', tower: 'the porter', noor: 'Noor', samira: 'Samira', amina: 'Amina', palace: 'the Sultan' };
export const MORNING = {
  first: `sitti calm: He’s been up for an *hour.*
T shock: That’s my *blanket!*
sitti dry: It was.
T cross: Did he eat *all* of it?
sitti calm: He left you the *middle.* …No. That’s gone as well.`,
  rules: `sitti calm: Go on out, before it gets hot. Nobody locks a door here. You *knock* because you’re polite. Not because you have to.
T wonder: What if I *don’t* knock?
sitti dry: Knock, and you get tea. Don’t knock, and you get a *story.* Either way, wipe your feet.`,
  why: `sitti calm: Dunya tells hers under the fig tree. Every evening, when the lamps are lit.
T happy: Did everybody *come?*
sitti calm: There were five of us last night. And one was asleep.
T wonder: Where was everybody *else?*
sitti calm: At home. With the door shut.
T think: …Has anybody *knocked?*
sitti sly!: Now, *there’s* a thought.`,
  blanket: [`T cross: *Fulful!* That was the *good* one!
sitti dry: They’re all the good one. Until they’re *his.*`, `T sleepy: …He’s done it *again.*
sitti calm: He likes the wool ones. I’ve started getting them in *plain.*`, `T dry: That’s the *third* blanket.
sitti dry: That’s the third *breakfast.*`],
  gone: `T dry: Good *morning,* Fulful.`,
  carried: [`sitti dry: You weigh more than you *look.*
T wonder: You *carried* me?
sitti calm: The *porter* carried you. I carried the *goat.*`, `sitti dry: You talk in your sleep.
T worry: What did I *say?*
sitti calm: “Budge up.”`, `T happy: Did I hear the *end?*
sitti dry: You heard it with your eyes shut.`, `sitti calm: You were snoring.
T cross: That was *Fulful.*
sitti dry: He was *humming.*`],
  many: [`T sleepy: Is it *today?*
sitti calm: It was when I looked.`, `sitti dry: The sun’s been up for an hour. It did it all by itself.`, `T sleepy: Five more *minutes.*
sitti dry: You’ve *had* them. I counted.`, `sitti calm: There’s bread. It’s Halima’s, so mind your fingers.`, `T sleepy: I dreamed I was a *whale.*
sitti calm: You took up the *room.*`],
  alone: `T sleepy: …She’s left the bread out. With a *plate* on it. Against *you.*`,
  nap: [`T happy: I wasn’t *asleep.*
sitti dry: No. You were thinking. With your mouth open.`, `T sleepy: What did I *miss?*
sitti calm: The hot part.`],
  napAlone: [`T happy: I wasn’t *asleep,* Fulful. I was *resting.*`, `T sleepy: …It’s gone all *gold* out there.`],
};
// ---- what people leave on your step, after their first evening under the tree
export const PRESENT = {
  yunus: `T wonder: There’s a *teapot* on our shelf.
sitti calm: Yunus left it on the step. He says it’s his second best. He’s got thirty-nine second bests.`,
  safiya: `sitti calm: Safiya’s sent you a cup. She says it’s for when *you* have somebody round.`,
  halima: `T happy: It’s still *warm!*
sitti dry: Don’t get attached to it. It’s a *loaf.*`,
  salim: `T shock: That’s the melon that’s not for *sale!*
sitti calm: No. It’s come to *stay.*`,
  khan: `sitti calm: That’s from Nasrin. Nuri says, don’t unroll it too fast. It’s *shy.*`,
  idris: `T glad: It’s the *boat!* Only *little!*
sitti dry: That one, he could get out of the *door.*`,
  layla: `T happy: It’s *crooked.*
sitti calm: She says it’s the only one she’s ever made that looks as if it’s *listening.*`,
  siraj: `T wonder: There’s something in there. It’s *winking.*
sitti calm: Siraj says it’s the only light in town he doesn’t have to put *out.*`,
  badr: `T wonder: What’s it *do?*
sitti dry: It tells you where all the stars are. Master Badr says, please don’t *move* any.`,
  yasin: `T wonder: It’s page *four.* It’s *only* page four.
sitti calm: He says it’s the best one.`,
  ghali: `T wonder: What’s it *for?*
sitti calm: You put it in your ear. Then you can hear what Ghali can’t.`,
  sabir: `sitti calm: Sabir’s left you a jar of water. He carried it all the way round the harbour, so that it’d be *fresh.*`,
  zaman: `T wonder: It’s going *up.*
sitti dry: He says not to worry about it.`,
  rima: `T wonder: What’s in it?
sitti calm: Last Tuesday. She says it was a *nice* one.`,
  dunya: `T wonder: A paper *bird.*
sitti calm: There’s a story inside, if you unfold it. She says *don’t* unfold it.`,
  daoud: `T wonder: What does it *open?*
sitti dry: Nothing. It’s for a gate that’s never been locked. He wanted you to have it in *case.*`,
  huda: `T wonder: They’re a bit *small.*
sitti calm: They’re *yours.* From the night you were born. She’s had them in a drawer.`,
  hanan: `T shock: That’s the one she took *off* me!
sitti dry: You can have it back on one condition.
T worry: *What* condition?
sitti dry: She didn’t say. She only *looked.*`,
  chess: `T worry: Don’t they *need* it?
sitti dry: Thirty-one years, and neither of them’s noticed it’s *gone.*`,
  tower: `T wonder: Who *drew* that?
sitti calm: The porter. It’s a cat. Or it’s the harbour. It depends which way *up.*`,
  noor: `T happy: It’s a *flower.* In one of our own pots.
sitti calm: She came and planted it while you were asleep. She said not to *say.*`,
  samira: `T wonder: It’s half a *plate.*
sitti calm: That’s Samira’s half.`,
  amina: `T wonder: It’s half a *plate.*
sitti calm: That’s Amina’s half.`,
  plate: `T glad: They *fit!*
sitti calm: Don’t tell them. They’ll only want it *back.*`,
  palace: `T wonder: There’s a *chair* in our house.
sitti dry: He brought it himself. He stopped for a rest eleven times. He sat *on* it.`,
};
// in front of the first door that isn't hers
export const TIP = `T think: I could *knock.*
T sly: …Or I could just sort of *lean* on it.`;
// for a door that was left on the latch by somebody on tiptoe
export const LATCH = [`H think: Funny. I found that door on the latch, last time.
T sly: It was probably the *wind.*
H dry: It wiped its feet.`, `H calm: Somebody’s been in. There was a hoof-print in the butter.
T worry: What kind of hoof?
H dry: Polite.`, `H sly: You’re *knocking* today, I see.`];
// what Tamra says when she asks
export const ASKS = ['Come and sit under the tree tonight?', 'Dunya’s telling a story tonight. Come!', 'Are you coming to the tree tonight?', 'Come out tonight. There’s stories.', 'There’s room under the tree tonight. Come and sit?'];
export const read = s => (s || '').trim().split('\n').filter(l => l.trim()).map(l => { l = l.trim(); if (l[0] === '>') return { dir: l.slice(1).trim().split(/\s+/) }; const m = /^(\S+) (\w+)(!?): (.*)$/.exec(l); if (!m) { console.warn('talk?', l); return { dir: [] }; } return { who: m[1], mood: m[2], near: !!m[3], text: m[4] }; });
