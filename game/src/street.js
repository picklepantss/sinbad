// What people say when you meet them in the street. Written like talk.js, one little exchange at a time:
//   [when, words]     `when` is any of these, and all of them have to be so:
//     @place  they are there, or on their round there       >place  on their way to it
//     h<9 h>17  what time it is        l>2  how many lamps are home        new / met  nobody has asked them to the tree yet / you have
//     came  their lamp is hanging in it                     known / crept  you've had tea with them / you've seen what they do when nobody's looking
//     by:name  somebody is standing next to them            not:name  or isn't
//     freed / before  since the night of the chairs, or not yet          goat  he's right there      n>3  how many evenings there have been
//     loaf  they've got one under their arm
export const STREET = {
yunus: [
['@tray h<9', `yunus glad: First of the day!
T wonder: Is it hot?
yunus proud: It was when I *started.*`],
['@tray', `yunus calm: The fisherman has his without sugar, and without waking up.`],
['@tray new', `T wonder: Do you ever have one *yourself?*
yunus shock: Me? Of *tea?*
yunus worry: I’ve got *customers.*`],
['@pots by:masud', `yunus calm: They work all night, and then they come to *me* for it to be over.`],
['@serve', `yunus happy: You sit down, and it comes to you. That’s the whole of the business.
T think: What if I stand up?
yunus dry: Then it comes to somebody *else.*`],
['@serve dune', `yunus dry: We’re carrying them by *hand* today. Don’t *ask.*
T wonder: Where are all the *trays?*
yunus sly: I’d have a look at the *dune,* if I were looking.`],
['@serve by:badr', `yunus sly: He tells me it’s a beautiful night. *Every* afternoon.`],
['>mosque', `yunus calm: I’ve left the pot on the wall. If anybody’s thirsty, they know what it’s *for.*`],
['came', `yunus happy: I sat down again last night. That’s twice. It’s turning into a *habit.*`],
['freed', `yunus sly: His Majesty had four cups, and asked who made it.
T wonder: What did you *say?*
yunus proud: I said, the *kettle.*`],
],
safiya: [
['@yardS l<7', `safiya calm: Small stitches, love. The wind only ever gets in at the *big* ones.`],
['@yardS', `T wonder: What’s it going to *be?*
safiya sly: A very large *handkerchief.*`],
['@yardS', `safiya happy: I said *I’d* do the sail. I’ve looked at enough of them.`],
['@well', `safiya calm: I only want half a jar. But it looks so *disappointed,* a half.`],
['@shop', `safiya dry: Look at the price of *lemons.* …I’ll remember that one. I’ve somebody to tell.`],
['@cups', `safiya calm: I’ve only come to rest the *basket.*
T wonder: The *basket?*
safiya sly: It’s been to every *stall,* love.`],
['@tea', `safiya happy: I always sit at this end. You can see who’s coming, love, and they can’t see who you’re looking *for.*`],
['@far new', `T wonder: What’s out there?
safiya calm: Nothing. That’s what I like about it.
> wait .7
safiya happy: It’s been a very *good* nothing, today.`],
['@far came', `T calm: Are you looking for somebody?
safiya calm: I used to be. Now I’m only *looking.*
> wait .6
safiya wonder: …It’s *green,* at the edges. Has it always been green?`],
['came', `safiya sly: Zaman’s still got my cup.
T wonder: Shall I ask for it back?
safiya happy: Don’t you *dare.* He comes round every day to say sorry.`],
['', `safiya calm: Harun said you could tell the weather from the gulls.
T wonder: Can you?
safiya dry: No. But you can tell the *gulls.*`],
['@queue', `safiya calm: I only want the one, love.
> wait .5
safiya happy: I come for the *line.*`],
['@shop', `safiya calm: I only want half a melon. But it looks so *disappointed,* a half.`],
],
idris: [
['l>3', `idris dry: I used to be the quietest thing in this bay.
T dry: You *snore.*
idris calm: So does *he.* We take it in *turns.*`],
['@fisher', `T wonder: Idris? You’ve got a *bite.*
idris sleep: …tell him I’m *out*…`],
['@fisher', `T think: What do you use for bait?
idris sleepy: Patience.
T wonder: Does it *work?*
idris sleep: …don’t know yet…`],
['@fisher', `T wonder: What’s the biggest thing you ever caught?
idris sleepy: A cold.`],
['@fisher known', `idris sleepy: You haven’t told anybody. About the… *door.*
T calm: No.
idris sleep: …good girl…`],
['>home', `idris calm: Nothing today.
T worry: Nothing at *all?*
idris happy: It was *lovely.*`],
['came', `idris sleepy: How did it end, last night?
T dry: You were *there.*
idris calm: I was *near* it.`],
],
nawal: [
['@yardT', `nawal dry: It keeps the water out, and everybody else *off* me.`],
['@yardT', `T wonder: Who’s it for?
nawal calm: I’m not allowed to say.
T glad: So you *know!*
nawal worry: …I’m not allowed to say I’m not *allowed.*`],
['@fish', `nawal glad: Fresh fish! Caught this *morning!* …Not by *him.*`],
['@fish', `nawal proud: I caught all of these. Grandpa caught the *bucket.*`],
['@school', `nawal sly: If a boat leaves at noon, and a goat eats the *rope*…
T dry: That’s not a real sum.
nawal proud: It’s the only one I got *right.*`],
['>school', `nawal worry: I’m *late,* and I smell of *fish!*
T calm: Which is worse?
nawal think: …Miss Hanan’s got a very good *nose.*`],
['@nets', `nawal calm: Over, under, round, and pull.
T wonder: What if you miss one?
nawal happy: Then that one’s for the *fish.*`],
['@edge known', `nawal calm: I’m working out how to take off a roof.
T dry: So that he won’t *notice?*
nawal worry: …That’s the bit I’m stuck on.`],
['came', `nawal happy: He was awake for *half* of it. I looked.
T wonder: Which half?
nawal dry: Bits of *both.*`],
],
nuri: [
['@carpet l>2 l<4', `nuri worry: It’s pulling again. *That* way.
T wonder: What’s *that* way?
nuri worry: *Water.* I’ve tied it to something that can’t *swim.*`],
['@carpet l>3', `nuri calm: It’s stopped pulling.
T happy: It *got* there.
nuri proud: And came home by *itself.* With *crumbs* on it.`],
['@carpet dune h>14', `nuri worry: Four trays went past my window at lunch.
T wonder: With *legs?*
nuri worry: *Eight.*`],
['@carpet', `nuri calm: This one’s three hundred years old. That one’s from Tuesday.
T wonder: Which is better?
nuri worry: *Shhh.* They’re next to each *other.*`],
['@carpet', `nuri proud: Lie down on it. Go on. You can’t judge a carpet from up *there.*
T wonder: What if somebody goes to *sleep?*
nuri calm: Then I sell them the one *underneath.*`],
['@carpet crept', `T sly: Did it have a nice night?
nuri worry: I *wouldn’t* know.
nuri sly: …Twice round the *lighthouse.*`],
['came', `nuri calm: It wants to know if there’s another one tonight.
T dry: The *carpet* does.
nuri proud: It’s never *asked* for anything before.`],
['', `nuri happy: A lady gave one back to me this morning. She said it *sighs.*`],
],
nasrin: [
['@wool', `nasrin calm: That’s red.
T think: It’s *brown.*
nasrin dry: It’s red. It just hasn’t come round to it *yet.*`],
['@wool', `T wonder: How do you get it so *blue?*
nasrin sly: I hang it where it can see the sea. And then I leave it *alone.*`],
['@trough', `nasrin cross: Forty feet of carpet, and he’s had his *lunch* on it.`],
['came', `nasrin happy: I’ve put the tree in the new one. And everybody under it.
T wonder: Am *I* in it?
nasrin sly: You’re the knot that’s *wrong.*`],
['known', `nasrin calm: You’re walking on the sides of your feet. That’s my *good* girl.`],
['@queue masud@loaf', `T wonder: What’s everybody waiting for?
nasrin calm: Bread.
> wait .5
nasrin sly: And for him to say something *else.*`],
['@queue n>2', `nasrin happy: He said, *“Good loaf, Halima.”*
T wonder: What’s so different about *that?*
nasrin sly: *“Halima.”*`],
],
ghali: [
['l>3', `ghali proud: Forty years I’ve said *ahoy* to hills.
T sly: And?
ghali shock: *That* one said it *back.*`],
['@yardM l<2', `ghali proud: That’s her *back.* You always start with the back.
T wonder: Who’s she *for?*
ghali calm: Nice *breeze,* today.`],
['@yardM', `ghali calm: Eleven ships I’ve sailed on, and I never got to say where the *door* went.
T calm: Where does the door go?
ghali happy: Where I *say.*`],
['@yardM l>2', `T think: She’s quite *small.*
ghali dry: So’s who she’s—
> wait .6
ghali worry: So’s a *lemon.* Small’s *good.*`],
['@yardM l>4', `ghali calm: She’s got to have eyes, so she can see where she’s *going.*
T wonder: What about you?
ghali happy: I’ll be looking where we’ve *been.*`],
['@nets', `ghali calm: I can mend anything that’s got a hole in it.
T think: A net’s *all* holes.
ghali proud: That’s why I’m so *good.*`],
['@nets', `T wonder: Which leg is that?
ghali calm: That’s the one for *work.* It’s got a knot in it. Same as me.`],
['@tea', `ghali proud: So there we were. No wind, no water, and nothing left to eat but the *cook.*
T shock: You ate the *COOK?*
ghali dry: We ate his *soup.* It was a very near thing.`],
['@edge', `ghali calm: Tide’s turning. Put your hand on the stone. …*There.*
T think: I can’t feel anything.
ghali happy: No. It takes about forty *years.*`],
['came', `ghali proud: Little Sami wanted the shark again. I said, Sami, it was a *ladder.*
ghali happy: He said, *“Then do the ladder again.”*`],
['goat', `ghali calm: That animal’s got good balance.
T wonder: How can you tell?
ghali dry: *Four* of them. Show-off.`],
],
faraj: [
['@spice', `faraj worry: Don’t *breathe* on it.
T calm: I wasn’t going to.
faraj worry: No. But *I* was.`],
['@spice', `T wonder: What does saffron taste of?
faraj proud: *Money.*`],
['@spice crept', `faraj happy: Eleven years I’ve blamed the cumin. And it was the *goat.*
T calm: Did you say sorry to it?
faraj proud: I’ve given it the *top shelf.*`],
['@spice goat', `faraj worry: Would you mind taking him… just a little… *over* to the… *ah*… ahh…
T dry: Come on, Fulful.
faraj sad: …*no.*`],
['came', `faraj proud: Not one sneeze. Not at the quiet bit. Not at the *sad* bit.
T wonder: What about at the end?
faraj calm: I *clapped* at the end. I find you can’t do both.`],
['@queue', `faraj worry: It’s the *flour.* It gets up my— *ah*— my—
> wait .7
faraj glad: …No. It’s *gone.*`],
],
halima: [
['@bread l>3', `halima proud: He asked for a big one. So I did him one like a *cartwheel.*
T wonder: Did he like it?
halima dry: He said it was a very good *crumb.*`],
['@bread l>2', `halima dry: *Nine,* now. There’s a gentleman on the *shelf.*
T wonder: Can he eat a whole *loaf?*
halima happy: Depends how he’s *feeling.*`],
['@bread h<6.4', `halima sleepy: It’s the middle of the *night,* habibti.
T calm: It’s nearly *light.*
halima dry: That’s what *I* said. Nine loaves ago.`],
['@bread', `halima calm: Hold your hand out.
T wonder: Why?
> sound pat
halima happy: That’s why.
> T sip 2
T glad: It’sh *HOT!*`],
['@bread new', `T wonder: Who’s that one for? The one on its own?
halima calm: The night watchman.
T sly: Does he *know?*
halima cross: He knows it’s a *loaf.*`],
['@bread came', `halima think: He took *two* loaves, this morning. He only ate the one.
T wonder: What did he do with the other?
halima happy!: He *held* it.`],
['>home', `halima sleepy: If I sit down, don’t wake me. If I fall *over,* do.`],
['@bread shukri@queue', `T happy: Can I have a—
shukri cross: There’s a *line!*
T calm: I’m only *little.*
shukri dry: So was *I,* when I got here.`],
['@bread nasrin@queue masud@loaf', `T think: Everybody’s waiting, Halima.
halima shock: Oh! …So they *are.*
> wait .5
halima worry: Do I look *floury?*`],
],
anis: [
['@yardH', `anis proud: I’m very good at hitting things *flat.*
T calm: It’s a *peg.*
anis happy: …It’s a very *short* loaf.`],
['@yardP', `anis happy: Look! It comes off in *curls!*
T wonder: Can you *eat* them?
anis worry: …*He* can.`],
['@oven2', `anis sleepy: Flour, water, salt. Flour, water, salt.
T wonder: Don’t you ever put in something *else?*
anis worry: I put a *raisin* in, once. We don’t talk about it.`],
['@deliver', `anis glad: Can’t stop! They’re *hot!*
T wonder: On your *head?*
anis proud: That’s how I got so *tall!*`],
['@edge', `anis calm: You see that sail? It’ll be in Zanzibar by the new moon.
T wonder: What’s it like there?
anis wonder: I’ve no *idea.* That’s what’s so good about it.`],
['@edge crept', `T sly: Day four?
anis calm: Day four. No land. The captain’s got to be home by *supper.*`],
['came', `anis glad: Ghali’s going to teach me knots!
T wonder: What does your mum say?
anis sly: She says it’ll be good for the *plaits.*`],
],
zuzu: [
['@chase', `zuzu proud: *HALT!* This quay belongs to *pirates!*
T wonder: What does it cost to go past?
zuzu think: …What’ve you *got?*`],
['@chase', `zuzu glad: I sold my *tooth!*
T shock: What *for?*
zuzu proud: A *fig!* …It was coming out *anyway.*`],
['>school', `zuzu worry: I can’t go. I’ve got a *cold.*
T calm: You sound all right.
zuzu worry: It’s in my *leg.*`],
['@school', `zuzu worry: I know this one. I *know* this one. …Is it a *goat?*`],
['came', `zuzu glad: I stayed up till the *END!* I saw the *actual middle of the night!*
T wonder: What was it like?
zuzu calm: …It was just *dark.*`],
],
karim: [
['@chase2', `karim worry: Where’s my auntie?
T calm: Up at the tea place.
karim glad: Then we’re *safe!*`],
['@school', `karim worry: She’s my auntie at *home.* In here, she says, she’s never seen me before in her *life.*`],
['>school', `karim sleepy: Is it nearly not school yet?`],
['came', `karim calm: I had a dream about the gate.
T wonder: Did you knock?
karim worry: I woke *up.*`],
['', `karim proud: I’m going to be a parrot when I grow up. I’ve had the most *practice.*`],
['@queue', `karim worry: I’ve got to bring back a whole one. All the way *home.*
T wonder: Is that hard?
karim sad: You’ve never *smelt* it from this close.`],
['loaf', `T dry: There’s a *bite* out of that.
karim worry: It was like that when I *bit* it.`],
],
salim: [
['@fruit', `salim calm: He’s not for sale, that melon.
T calm: I *know.* You’ve been through a lot together.
salim worry: He’s got a *bruise.* I haven’t told him.`],
['@fruit', `T wonder: How do you know if a melon’s ripe?
salim calm: You *knock.*
> sound knock1
salim dry: And if somebody answers, you put it *back.*`],
['@fruit h<9', `salim happy: All fresh this morning! Except the jokes.`],
['>home', `salim glad: Lentils! I can smell them from *here!*
T dry: You’re on the other side of the *harbour.*
salim happy: He uses a lot of *garlic.*`],
['came', `salim happy: He took five puddings up to that tree, and he brought home *none.* He’s been singing to the *onions.*`],
],
shukri: [
['@kettle l>3', `shukri worry: What does he take in his tea? The large gentleman.
T happy: I don’t think he’s ever *had* any.
shukri think: …I’d need the *fountain.*`],
['@kettle l>2', `shukri proud: Two spoons, I’ve got now. *Small* ones.
T wonder: Didn’t you want a *big* one?
shukri happy: I’ve got two *hands.*`],
['@kettle dune', `shukri worry: I had *four* trays this morning.
T sly: …What do they look *like?*
shukri think: *Round.*`],
['@kettle shone', `shukri wonder: I never polish them. And *look* at them.
T calm: …Perhaps it’s the *sand.*
shukri think: What *sand?*`],
['@kettle', `shukri worry: Taste that. What does it *need?*
> T sip 2
T think: …*Salt?*
shukri shock: *SALT!*
shukri wonder: …Salt. She’s *right.*`],
['@kettle', `shukri worry: When did you last *eat?*
T calm: Just now. You *gave* it to me.
shukri worry: That was *ages* ago.`],
['@kettle crept', `T sly: Your *foot’s* tapping.
shukri worry: It’s the *lid.*`],
['came', `shukri proud: I’ve found out what that tree was missing.
T wonder: What?
shukri happy: A *second* pudding.`],
['>home', `shukri happy: I’m only going home to put the supper on. And then I’ve got to have a look at *lunch.*`],
['@queue', `T wonder: Is this the end of the line?
shukri proud: It’s the *beginning.* I started it.
T think: There’s somebody in *front* of you.
shukri worry: …I let him *in.*`],
['loaf', `shukri happy: Feel that. That’s a *breakfast,* that is. And a bit of a *lunch.*`],
],
layla: [
['@lamps', `layla dry: That one’s sulking. Somebody said *“it’s only a lamp”* in front of it.`],
['@lamps', `T wonder: Do they like it out here?
layla calm: They’re in a *row.* Nobody’s ever happy in a row.`],
['@lamps new', `layla calm: I do all the ones on this side. Somebody else does the *hill.*
T wonder: *Who* does?
layla calm: …I really couldn’t say. He’s very *tall.*`],
['@lamps came', `layla happy: I sold the crooked one!
T wonder: Who *to?*
layla sly: He said it looked *friendly.* He could hardly get it through the door, with that *pole.*`],
['@wickL', `layla happy: One each, and we start in the middle.
T sly: Who got there *first?*
layla calm: Neither of us. It takes a lot of *arranging.*`],
['@queue', `layla sleepy: Don’t talk to me till I’m at the *front.*`],
],
badr: [
['@cups h>6.3', `badr worry: It was extremely good up there, until *that* happened.
T wonder: Until *what* happened?
badr cross: *That.* With the *rays.*`],
['@tea', `badr worry: It is extremely *bright* out here.
T calm: That’s the *sun.*
badr cross: I know what it is. I have simply never *cared* for it.`],
['@tea', `badr calm: I am observing.
T wonder: Observing *what?*
badr wonder: That man is putting sugar in his tea. …He is putting in *more.* One can’t look *away.*`],
['@scope', `badr calm: Four hundred and nine new ones.
T dry: Those are *windows.*
badr happy: I know. I have started to count those *too.*`],
['>tea', `badr calm: Two thousand and six… two thousand and seven…
T happy: Hello, Badr!
badr cross: …*One.* Two. Three…`],
['came', `badr calm: I have revised my conclusion.
T wonder: Which one?
badr happy: One *still* cannot see what it is like, from up there.
badr proud: But there are *stairs.*`],
],
yasin: [
['@step', `yasin happy: Sit, if you like. The step’s warm. The cat’s been *working* on it.`],
['@step', `T wonder: Do the cats come in, when you pray?
yasin calm: They’re always first. And they *never* whisper.`],
['@tea', `yasin calm: I was about to say something wise.
T wonder: What was it?
yasin happy: I don’t know. They brought the *honey.*`],
['>mosque', `yasin worry: I’m not late. They can’t start without me.
T calm: Does that make it better?
yasin worry: …It makes it a good deal *worse.*`],
['came', `yasin glad: They asked me for page four!
T happy: What’s on it?
yasin wonder: I had to go home and *read* it.`],
['crept', `yasin calm: I’ve put page five up on the shelf, where he can’t reach it.
yasin sly: …I’ve left him the *index.*`],
],
huda: [
['@visits', `huda calm: Can’t stop, love. Somebody’s about to be *somebody.*`],
['@visits', `T wonder: Is it a boy or a girl?
huda dry: It’s a *cake.* I’m only dropping it off.`],
['@seek', `huda worry: You haven’t seen a small boy? No shoes?
T wonder: Which way did he *go?*
huda sleepy: He doesn’t go *ways.* He just *goes.*`],
['@seek', `T calm: He’s up the hill. He waves at the man on the gate.
huda sleepy: Does the man wave *back?*
T calm: He’s not allowed. …He *blinked.*`],
['came', `huda happy: A whole *story.* Nobody was born, and nobody called my name.
huda worry: I didn’t know what to do with my *hands.*`],
['', `huda calm: I know you by the top of your head, you know. I saw that *first.*`],
],
tariq: [
['@sweets', `tariq sleepy: Two for one. Or one for two. I’ve stopped *checking.*`],
['@sweets', `T wonder: Did you get any sleep?
tariq sleepy: My eyes took it in *turns.*`],
['@sweets by:bulbul', `tariq worry: Where’s Bulbul?
bulbul glad: *HERE!*
tariq happy: …There he is. That’s most of the job.`],
['@sweets not:bulbul h>15', `tariq calm: He’s being ever so good today. Not a *sound* out of him.
T worry: …Tariq. That’s a *sack.*`],
['came', `tariq glad: She slept all the way through it!
T happy: The *baby?*
tariq sly: My *wife.*`],
],
bulbul: [
['', `bulbul glad: *GOAT!*
T happy: Yes! This is *Fulful.*
bulbul glad: *GOAT!*`],
['@stall', `T happy: What’s your name?
bulbul calm: *Bulbul.*
T wonder: And how old are you?
bulbul proud: *Bulbul.*`],
['@escape', `T worry: Does your mum know where you are?
bulbul think: …
bulbul sly: *Goat.*`],
['came', `bulbul wonder: *Lamp.*
T happy: Lots of lamps!
bulbul happy: *Lamp. Lamp. Lamp.* …*Goat.*`],
],
siraj: [
['@yard', `siraj happy: Every lamp I light stays where it *is.* This one’s going *out.*`],
['@yard', `T calm: You said you’d tell me who she’s for.
siraj calm: I said I’d tell you *later.*
T dry: It *is* later.
siraj sly: Not *enough.*`],
['@wickR h<9', `siraj sleepy: A hundred and two. …Good morning. A hundred and three.
T wonder: Don’t you mind putting them *out?*
siraj calm: I say *thank you.*`],
['@cups', `siraj sleepy: That’s the last one out. A hundred and *three.*
T wonder: What if you’ve *missed* one?
siraj think: …In *daylight?* How would I *know?*`],
['@tea', `siraj sleepy: This is my breakfast.
T dry: It’s four in the *afternoon.*
siraj calm: I know. I couldn’t *sleep.*`],
['@wickR h>17', `siraj calm: Don’t look at me. Look down the *street.*
> wait 1.4
siraj happy: …*There.* You never get tired of that.`],
['came', `siraj happy: Do I look taller to you?
T dry: You’re holding a *pole.*
siraj calm: …I expect that’s it.`],
['crept', `siraj sly: The wicks are drying out nicely.
T sly: Are they?
siraj worry: …No. Don’t tell *her* that.`],
],
hanan: [
['@desk', `hanan calm: Tamra. How good of you to *join* us.
T worry: I was only going *past.*
hanan dry: They all say that. Some of them have been going past for *years.*`],
['@desk', `hanan calm: If I have six goats, and I take one away?
T calm: He comes *back.*
hanan think: …That’s better than what’s in the *book.*`],
['@tea', `hanan happy: Nobody has asked me a question for a whole *hour.*
T wonder: Is that nice?
hanan dry: …It *was.*`],
['@shop2', `hanan calm: I’m buying string.
T wonder: What *for?*
hanan sly: Something I took off somebody turns out to be *broken.*`],
['came', `hanan calm: I asked them for a composition. They *all* did “The Gate.”
hanan dry: Sami’s is just the word *“knock,”* eleven times.
hanan happy!: I gave it full *marks.*`],
],
sabir: [
['@yard', `sabir happy: It’s only *lifting.* It doesn’t even *slosh.*`],
['@yard', `T wonder: Who’s it for?
sabir worry: Who’s *what* for?
T dry: The *ship.*
sabir shock: What sh— Oh. *That* ship.`],
['@water', `sabir calm: Up full, down empty. Up full, down empty.
T wonder: Which one’s best?
sabir happy: The *middle.* There’s a wall there you can sit on.`],
['@water', `T worry: Isn’t it *heavy?*
sabir calm: Only the first thirty *years.*`],
['@water crept', `sabir glad: *…and the rope is long…*
sabir shock: *Oh!* You heard that.
T glad: So did the *hill!*
sabir proud: It hasn’t *complained.*`],
['came', `sabir proud: He’s learnt a trick. I say *“Your Majesty,”* and he turns round.
T dry: Doesn’t he do that *anyway?*
sabir calm: Not with such *feeling.*`],
['freed', `sabir worry: I met the *other* one. The big one. I said he’d a look of my *fish.*
T shock: What did he *say?*
sabir wonder: …He asked if they could be *introduced.*`],
],
masud: [
['@watch l>3', `masud calm: One o’clock, and all’s well.
T wonder: You’re *whispering.*
masud worry: There’s somebody *asleep* out there. …No. He *likes* it. *ONE O’CLOCK!*`],
['@watch l>2', `masud calm: One o’clock, and all’s well. And there’s a light on, on the *shelf.*
> wait .6
masud happy: I *like* there to be a light on.`],
['@watch', `masud calm: Who goes there?
T calm: Tamra.
masud happy: All’s well, then.`],
['@watch', `T wonder: Do you ever catch anybody?
masud calm: I caught a *cat,* once. We agreed to say no more about it.`],
['@watch', `masud calm: Listen. That’s the baker’s roof, cooling down. That’s the sea.
> sound snore
masud happy: And that’s *Idris.*`],
['@loaf new', `T sly: Did you say thank you?
masud worry: …I said *“bread.”*`],
['@loaf came', `masud wonder: We talked about *flour.*
T sly: For how long?
masud wonder!: I don’t *know.* It got *light.*`],
['@cups', `T happy: Good morning!
masud sleepy: Good *night.*
T wonder: It’s *morning!*
masud calm: I know. I was there when it *started.*`],
['@tea', `masud sleepy: I’ve only just got up. Don’t tell me anything *complicated.*`],
['@knockup', `masud calm: Four knocks. Not too loud. She doesn’t like to be *startled.*
T sly: How do you know?
masud worry: …Twenty *years.*`],
['@loaf nasrin@queue', `T dry: There’s a *line,* Masud.
masud shock: Is there? …How *long* has there—
T happy: All the way to the *nets.*
masud worry: I only came to say good *morning.*`],
],
porter: [
['l>2', `porter happy: He let me hold it. The *bottle.*
T wonder: Was he *in?*
porter proud: He *waved.*`],
['@yard', `porter happy: One, two, *three,* lunch. Works every time.`],
['@yard', `T wonder: What’s the song about?
porter calm: A man who’s pulling a *rope.*
> wait .5
porter think: …It’s got forty verses. He never lets *go.*`],
['@porter', `T wonder: What’s in that one?
porter calm: Somebody’s new bed.
T worry: Isn’t it *heavy?*
porter dry: Only when there’s somebody *in* it.`],
['@tiny', `porter calm: That one’s *alif.* It’s a man, stood up straight, with nothing to carry.
T wonder: And that one?
porter happy: *Ba.* It’s a boat. Somebody’s left a parcel *under* it.`],
['@tiny known', `porter proud: I’ve written him a word.
T glad: What does it say?
porter calm: *“Cat.”*
porter happy!: He’ll know who it’s *from.*`],
['@bench', `porter calm: I’m practising.
T wonder: Practising *what?*
porter worry: *Sitting.*`],
['@tea', `porter worry: They’ve given me a very small *glass.* I daren’t put it down.
T dry: You carry *anchors.*
porter worry: Nobody ever asked me to be *careful* with an anchor.`],
['came', `porter wonder: We had the same *coat* on. At the same *time.*
T wonder: How?
porter happy: One sleeve *each.*`],
],
zaman: [
['@clocks', `zaman glad: Good morning! Good afternoon! Good *evening!*
T dry: Which?
zaman calm: I like to be *covered.*`],
['@clocks', `T wonder: Can you mend a clock that’s slow?
zaman calm: You don’t mend it. You *wait* for it.`],
['came', `zaman worry: Safiya says to come round *any* time.
T happy: That’s nice.
zaman shock: *Any* time! I’ve only got *eleven!*`],
['came', `zaman calm: I’ve stopped the sand one.
T shock: On *purpose?*
zaman happy: It was *right.* I thought it had earned a sit-down.`],
['>mosque', `zaman proud: This is the one thing I’m never late for.
T wonder: Which clock do you use?
zaman calm: I follow *Yunus.*`],
['@queue', `T sly: You’ll be *late,* Zaman.
zaman happy: Nobody’s late in a *line.* You’re only ever *next.*`],
],
rima: [
['@weather', `rima dry: Drizzle’s half price. Nobody ever wants it, and it’s the only one that does any *work.*`],
['@weather', `T wonder: What’s it going to be like today?
rima cross: Don’t tell me the *end!* I’ve only got as far as *lunch.*`],
['@weather', `rima dry: A man wanted something for a wedding. I sold him a *breeze.*
T wonder: Did he like it?
rima cross: He asked if it came in *blue.*`],
['@rail new', `rima calm: Hold the cork. When it goes really orange, put it *in.*
T worry: How orange is *really?*
rima happy: You’ll know. You’ll stop *talking.*`],
['@rail came', `T wonder: You’ve forgotten your *jar.*
rima calm: No.
> wait .8
rima happy: …I haven’t.`],
],
dunya: [
['l>2', `dunya sly: He came to tell me I’d got it *wrong.*
T wonder: Which *bit?*
dunya happy: The *slippers.* I’d said they were *blue.*`],
['@ring', `dunya calm: I’m trying it out on the tree first.
T wonder: What does it *think?*
dunya sly: It thinks there should be more *birds* in it.`],
['@ring', `T wonder: Are you making it up *now?*
dunya calm: *Shh.* I’m *listening.* It’s mostly that.`],
['@ring', `dunya think: A man went by this morning with a fish under his *hat.*
T wonder: Is that in the story?
dunya happy: It is *now.*`],
['@ring', `dunya calm: How many doors can you see from here?
T think: …Eleven.
dunya sly: And not one of them’s locked. Isn’t that *funny.*`],
['freed', `dunya happy: I’ve run right out of *endings.* I’m having to use *beginnings.*`],
],
hadi: [
['@birds', `hadi calm: None of the cages are shut.
T wonder: Then why don’t they fly *away?*
hadi happy: They do. And then it’s *supper.*`],
['@birds', `hadi happy: They’re all singing the same song. They’ve just not started at the same *time.*`],
['@birds n>1', `hadi worry: He’s learnt the end of the story. He keeps on *saying* it.
> parrot TO BE CONTINUED! TO BE CONTINUED!
hadi sad: …At least it’s *short.*`],
['@birds', `> parrot TWO COPPERS! TOO *MUCH!*
T wonder: Who’s he talking to?
hadi worry: That *seagull.* It’s been going on since *Monday.*`],
['@queue', `hadi calm: One for me, and four for the pigeons.
T dry: They’re getting *fat,* Hadi.
hadi proud: They’re getting *early.*`],
['loaf', `T wonder: Do they like it *warm?*
hadi worry: They like it *mine.*`],
],
samira: [
['l>2', `samira happy: He *hums.* The gentleman in the bottle. She goes out like a lamp.
T glad: The *baby?*
samira sleepy: …*Both* of us.`],
['@balconyS by:amina', `samira cross: Tell my sister her washing’s *dripping.*
amina cross: Tell my sister that’s what washing’s *for.*`],
['@balconyS', `samira sly: What’s she having for her lunch?
T calm: Shall I *ask* her?
samira shock: *Don’t ask!* …*Sniff.*`],
['@well', `samira proud: I let her go first.
T happy: That’s *kind.*
samira cross: It’s so that I can see what she does *wrong.*`],
['@trough', `samira calm: That’s one of hers. It blew on to my line.
T sly: Are you *washing* it for her?
samira cross: I’m washing the *line* off it.`],
['came', `samira happy: She said *“good morning.”*
T glad: To *you?*
samira proud: To the *bucket.* But I was *holding* it.`],
],
amina: [
['l>3', `amina cross: Who asked for a *hill?*
T happy: He *waves.*
amina dry: I *know* he waves. …I wave *back.* It’s rude not to.`],
['@balconyA', `amina dry: She’s moved her chair.
T wonder: Is that bad?
amina worry: It’s *nearer.*`],
['@well', `amina cross: She’s got the good bucket *again.*
T dry: There’s only *one* bucket.
amina cross: *Exactly.*`],
['@balconyA', `amina cross: She *hums.* All day. Flat as a plate.
> wait .7
amina calm: …I don’t know what I’d do if she stopped.`],
['came', `amina sly: I’ve put out a cushion on the left.
T sly: Who’s it for?
amina cross: It’s for the *left.*`],
],
zayd: [
['@chessW', `zayd calm: Don’t say anything. He’s *thinking.*
T wonder: How long’s he been thinking?
zayd dry: What *year* is it?`],
['@chessW by:zaki', `T think: You could move the *horse.*
zayd shock: *Don’t HELP him!*
zaki shock: *Don’t HELP me!*`],
['came by:zaki', `zaki happy: They *clapped.* When he moved.
zayd dry: I was *scratching.*`],
['', `zayd calm: He walks too slowly. I always have to wait for him.
T calm: Couldn’t you walk *together?*
zayd worry: He’d only want to *talk.*`],
],
zaki: [
['@chessE l>2 by:zayd', `zaki proud: Somebody’s found my *knight.*
T wonder: Where *was* it?
zayd shock: Nine *years* I’ve been winning against *fifteen?*
zaki sly: I didn’t like to *say.*`],
['@chessE', `zaki sly: I’ve got him exactly where I want him.
T wonder: Where’s that?
zaki happy: …*There.* On the other side of the table.`],
['@chessE', `zaki dry: He’s asleep.
T calm: His eyes are *open.*
zaki sly: That’s how he gets you.`],
['@chessE by:zayd', `T wonder: Who’s winning?
zayd proud: *We* are.
zaki shock: …*Are* we?`],
['', `zaki calm: If he asks you, I’m not *worried* about him.
T wonder: What about?
zaki worry: His *cough.* I haven’t *noticed* it.`],
],
daoud: [
['@ledger l>2', `daoud calm: One bottle. *Claimed.*
> wait .5
daoud sly: …By the *contents.*`],
['@ledger', `daoud calm: Name?
T dry: *Tamra.*
daoud happy: I know. I just like the way it *looks.*`],
['@ledger new', `T wonder: What do you do when nobody comes?
daoud calm: Somebody always comes. That’s the trouble with people.
daoud worry: …I mean, that’s what’s *nice* about them.`],
['@ledger crept', `daoud proud: I’ve done one. I’ve done an *“out.”*
T glad: Who *was* it?
daoud calm: The *cat.*
daoud glad!: She came *back!*`],
['@ledger came', `daoud happy: I’ve thought of a new column. In. Out. And…
T wonder: And?
daoud proud: *“Stopped for supper.”*`],
['@ledger freed', `daoud wonder: He came through on foot. I said, *“Name?”* He said, *“Bahir.”* I said, *“Purpose?”*
> wait .4
daoud happy: He said, *“Soup.”*`],
],
mimi: [
['l>3', `mimi proud: He’s got ten *toes.* I counted.
T wonder: You can only *see* two.
mimi dry: I *asked* him.`],
['@ball by:sami', `mimi calm: That’s eleven we’ve lost. Over *that* wall.
T wonder: Have you tried the green door?
sami worry: There’s a *giant* in there.
mimi dry: He means a giant *cabbage.*`],
['@ball', `mimi proud: I write down everybody who goes by.
T wonder: Like your papa?
mimi dry: Papa puts *“a goat.”* I put *which* goat.`],
['@school', `mimi cross: I had my hand up *first.* I had it up before she’d *asked.*`],
['came', `mimi dry: Jiddo’s told the whole yard how it ends.
T shock: He was *asleep!*
mimi cross: He got it *right,* as well.`],
],
sami: [
['l>2', `sami glad: Do you want to see my *CAMEL?*
T wonder: You’ve got a *camel?*
sami proud: You have to wait till it’s *dark.*`],
['@ball2', `sami glad: Watch this. Are you watching? *Watch.*
T calm: I’m watching.
sami proud: …That was *it.*`],
['goat', `sami worry: Does he bite?
T calm: Only *maps.*`],
['@school', `sami worry: I can do *“cat.”* I can’t do *“elephant.”*
T calm: Nobody can. You just draw the *nose.*`],
['>home h>17', `sami worry: Is it dark *yet?*
T calm: Not yet.
sami proud: I’m not *scared* of it. I just like to know where it’s *got* to.`],
['', `sami proud: I’m five and *three quarters.*
T wonder: Weren’t you five and three quarters *last* week?
sami calm: It’s a very *long* quarter.`],
],
jiddo: [
['l>3', `jiddo wonder: When I was a boy there wasn’t a hill there.
T think: There wasn’t one last *week.*
jiddo happy: It goes so *fast.*`],
['l>2', `jiddo happy: He did my *walk.* With his *fingers.*
T worry: Did you *mind?*
jiddo proud: I was *faster.*`],
['@ybench', `jiddo calm: Here it comes. Over Samira’s roof. It’s always very punctual, the sun.`],
['@bench', `jiddo happy: It’s moved.
T wonder: What has?
jiddo calm: The *sun.* So I moved.`],
['@bench2', `jiddo happy: This is my last bench. After this one, it’s *tea.*`],
['@tea untagged', `jiddo calm: I’m still *It,* you know.
T wonder: Still *what?*
jiddo think: We were playing. Round that pool, there. And somebody’s mother called, and they all went in for their *supper.*
T worry: When *was* this?
jiddo happy: I was *nine.*
> wait .5
jiddo sly: …*Tag.*
> it
T shock: …
jiddo glad: Sixty-six *years!*`],
['@tea tagged', `T sly: *Tag.*
jiddo calm: No tagging *back.*
T dry: Who *says?*
jiddo happy: I did. When I was *nine.*`],
['tagged', `jiddo happy: I slept like a *baby.*
T dry: You *always* sleep like a baby.
jiddo sly: This time I’d *earned* it.`],
['@tea', `jiddo think: I had a boat, once. Or I had a *friend* with a boat.
jiddo happy: Somebody got *wet.*`],
['', `T wonder: How old are you, Jiddo?
jiddo think: I was here before the *steps.*
T wonder: Then how did people get *up?*
jiddo happy: They didn’t. We used to *shout.*`],
['came', `jiddo sly: I wasn’t asleep, you know.
T dry: You were *snoring.*
jiddo happy: I was stopping it from getting too *frightening.*`],
],
noor: [
['@garden', `noor happy: That’s mint. That’s jasmine. That’s a ball.
T wonder: Is it going to *grow?*
noor calm: It’s early *days.*`],
['@garden', `T wonder: Doesn’t anybody ever come in?
noor sly: They think it’s only a door.
T calm: You could put up a *sign.*
noor happy: Then I’d never know who was *curious.*`],
['@ybench', `noor calm: I come out for an hour, when it’s cooler. I like to see who’s *kicked* what.`],
['came', `noor calm: I took the tree some water.
T dry: It’s got twenty *lamps* on it.
noor happy: That’s not the same as being *asked.*`],
],
sitti: [
['l>3', `T happy: Sitti, there’s a *giant* in the bay.
sitti calm: I know, dear. I’ve told him to mind my *light.*`],
['@yardV l<3', `sitti calm: They tell me it’s a *cow-shed.*
T worry: …Do they?
sitti dry: You’ve gone the same colour as *Ghali.*`],
['@yardV', `T worry: It’s a lovely *cow-shed,* isn’t it.
sitti dry: I’ve never seen one with a *rudder.*`],
['@cups by:yunus', `sitti dry: Don’t tell him it’s good. He’ll make *more.*`],
['@cups', `sitti calm: This is where I had my first cup of anything.
T wonder: Was it nice?
sitti dry: It was his *grandfather’s.* …No.`],
['@porch h<9', `sitti dry: You’re up early.
T dry: The *goat’s* up early. I’m just *attached* to him.`],
['@jetty', `sitti calm: I like to see what the sea’s brought.
T wonder: What *has* it brought?
sitti dry: More *sea.*`],
['@jetty', `T wonder: Were you ever scared? Out there?
sitti calm: Only of getting home, and having nobody to *tell.*
> wait .7
T calm: You told *me.*
sitti happy!: So I did.`],
['@porch', `sitti calm: Go and see who’s in. It’s what doors are *for.*`],
['', `sitti sly: I hear you’ve been knocking on people.
T worry: On their *doors.*
sitti calm: Same thing.`],
['freed', `sitti dry: That man’s wiped his feet so many times, there’s a hole in my *mat.*`],
],
latif: [
['@inspect', `latif calm: Step, sound. Railing, sound. Pool, *wet.*
T wonder: Is that *good?*
latif calm: It’s the same as yesterday. That’s all one can ask of a pool.`],
['@inspect before', `latif wonder: Have you come to *visit?*
T calm: I was only looking.
latif sad: Ah. *“Looked.”* We get a great many of those.`],
['@pavilion', `latif calm: They tell me it’s the finest view in the city.
T wonder: You’re looking *at* it.
latif worry: I’m on *duty.*`],
['@book freed', `latif happy: Page two hundred. I’ve had to start writing in the *margins.*`],
['@bench2 freed', `latif calm: I came down to fetch His Majesty.
T wonder: Where *is* he?
latif happy: I’ve no idea. I’ve been looking for him since *Tuesday.* It’s been *lovely.*`],
['freed', `latif worry: People keep on asking me how I *am.*
T calm: What do you say?
latif think: I say I’ll look into it.`],
],
jabir: [
['@gate', `T happy: Hello!
jabir calm: …
T worry: Aren’t you *allowed* to talk?
> wait .8
jabir calm: I’m allowed. Nobody’s ever *tried* it.`],
['@gate', `T wonder: What are you guarding?
jabir proud: The gate.
T wonder: What *from?*
jabir think: …Do you know, they never *said.*`],
['@gate', `jabir calm: Don’t make any sudden moves.
T worry: *Why?*
jabir calm: There’s a *sparrow.*`],
['@gate', `jabir calm: There’s a small boy who waves at me.
T wonder: Do you wave *back?*
jabir calm: I’m not supposed to.
jabir sly: …I wiggle my *toes.*`],
['@gate2', `jabir happy: I’ve got a *chair.*
T happy: Is it nice?
jabir wonder: You can see your own *knees.*`],
['@gate2', `T wonder: Don’t you have to guard it any more?
jabir calm: It’s *open.* I just tell people where he’s *gone.*
jabir happy: “*Out,*” I say. I’ve got quite good at it.`],
],
bahir: [
['@fisher2', `bahir glad: I’ve caught *nothing!*
T wonder: Is that good?
bahir proud: Idris says it’s the best he’s ever *seen!*`],
['@oven3', `bahir proud: *That* one’s mine.
T calm: The *flat* one?
bahir happy: It’s *resting.*`],
['@tea', `bahir wonder: He didn’t bow. He just said, *“Budge up.”*
bahir glad!: I’ve never *budged* before!`],
['', `bahir happy: People keep saying good morning to me.
T calm: What do you say?
bahir proud: I say it *back!* It *works!*`],
['', `T wonder: Do you miss it? Up there?
bahir calm: I went up on Tuesday, to see if I did.
bahir happy: I was home for *lunch.*`],
['h>17', `bahir calm: You can see my window from here. Look. There’s nobody *in* it.
bahir happy: …I always wondered what it looked like.`],
],
};
// for anybody at all, on their way to something. Q is whoever it is
export const ANY = [
['>mosque', `Q calm: Walk along with me? It’s nearly time.
T calm: Only to the *door.* He eats the *shoes.*`],
['>mosque', `Q calm: I’ll have to go in a minute. …What was it, love?
T happy: Nothing! Just *hello.*
Q happy: Well. *Hello.*`],
['>circle', `Q happy: Quick, or there’ll only be the *knobbly* bit left.`],
['>circle', `Q calm: You go on ahead. Save me the one next to *you.*`],
['>home h>17', `Q calm: You should be getting home for your supper.
T calm: So should *you.*
Q happy: …I *am.*`],
['>bed', `Q sleepy: Good night, Tamra. Good night, goat.`],
['h<7', `Q sleepy: Morning. …Don’t ask me anything yet.`],
['loaf', `Q happy: Here. Have the end. It’s the best bit.
> T sip 2
T glad: It’sh *HOT!*`],
['loaf', `Q calm: Go on. *Smell* it.
> wait .6
T glad: *Mmmmm.*
Q happy: That’s seven o’clock, that is.`],
];
// something to call out, as you go by. Once each, on any one day
export const HAIL = {
masud: [['@watch', `masud calm: …and all’s *well.*`], ['@cups', `masud sleepy: Good *night,* Tamra!
T wonder: …Good *morning?*`]],
badr: [['@cups h>6.3', `badr cross: Is it *still* light?`]],
yunus: [['@tray', `yunus happy: Tamra! *Tea?*`], ['@serve', `yunus happy: Sit down, it’s nearly *cool!*`]],
halima: [['@bread', `halima happy: You look *thin!*`], ['@bread came', `halima glad: Tamra! *Loaf!*`]],
daoud: [['@ledger', `daoud calm: In: *Tamra.* In: *goat.*`], ['@ledger came', `daoud proud: Out: *Tamra.* Back *soon!*`]],
salim: [['@fruit', `salim happy: Sweet oranges! *Sour* oranges! *Tamra!*`]],
faraj: [['@spice goat', `faraj worry: Go *round!* Go *round!* …Thank you.`]],
nuri: [['@carpet known', `nuri happy: Shoes *off!* …No. That’s *indoors.*`]],
nawal: [['@fish', `nawal glad: Mind Grandpa! He’s *working!*`]],
zuzu: [['@chase', `zuzu glad: *TAMRA!* You’re a *PIRATE!*`], ['@chase it', `zuzu glad: You’re still *It!* You’re still *IT!*`]],
karim: [['@chase2', `karim glad: She’s on *our* side! She’s got the *goat!*`], ['@chase2 it', `karim worry: Don’t let her *touch* you! She’s still *It!*`]],
sitti: [['@jetty', `sitti dry: *Shoes,* Tamra.`]],
safiya: [['known', `safiya happy: Hello, love.`]],
ghali: [['@nets', `ghali calm: That’s Tamra. That’s *eight* feet.`]],
rima: [['@weather', `rima calm: No need to run! It’s *staying* like this!`]],
zaman: [['@clocks', `zaman glad: You’re just in time!`]],
hadi: [['@birds', `hadi happy: They like your *bell!*`]],
tariq: [['@sweets', `tariq sleepy: Morning, Tamra. …Is it morning?`]],
layla: [['@lamps', `layla calm: Don’t run past them. They *flicker.*`]],
mimi: [['@ball', `mimi proud: *“Tamra. Going by. In a hurry.”*`], ['@ball it', `mimi sly: *“Tamra. Still It.”*`]],
sami: [['@ball2', `sami glad: Kick it *back!* Kick it *BACK!*`]],
anis: [['@deliver', `anis glad: Coming *through!* Hot! *Hot!*`]],
jiddo: [['@bench known', `jiddo happy: Is that you? You’re in my *sun,* habibti.`]],
shukri: [['@kettle', `shukri worry: Are you *hungry?*`]],
yasin: [['@step', `yasin happy: Good morning, Tamra. Good morning, *trouble.*`]],
hanan: [['@desk', `hanan dry: Don’t look out of the window. It’s only *Tamra.*`]],
sabir: [['@water', `sabir calm: Mind your backs! …Mind *mine!*`]],
samira: [['@balconyS', `samira happy: Tamra! You didn’t see *me!*`]],
porter: [['@porter known', `porter calm: Can’t wave. …I’m waving on the *inside.*`]],
bahir: [['freed', `bahir glad: Good *MORNING!*`]],
jabir: [['@gate2', `jabir happy: He’s *out!*`]],
noor: [['@garden', `noor happy: You found the door, then.`]],
};
// Noor hasn't got a house. She's got a door, though
export const NOOR = `T happy: Come and sit under the tree tonight?
noor wonder: Which *tree?*
T glad: The big one! With the lamps in!
noor calm!: I knew that one when it was a *stick.* …I’d like to see what it’s been *up* to.`;
// what people say to each other when they think nobody's listening. Who has to be there, and when, and what
export const OVER = [
[['halima', 'masud'], 'masud@loaf new', `halima calm: Morning.
masud calm: Morning.
> wait 1
halima calm: …Cold out.
masud calm: It is.
> wait .8
masud worry: …Good *loaf.*
halima calm: It’s the same as yesterday’s.
masud calm: …That was good as *well.*`],
[['halima', 'masud'], 'masud@loaf new', `halima calm: Quiet night?
masud calm: Very.
> wait .9
masud worry: There was a *dog.*
halima wonder: Was there?
masud calm: …It was a good way *off.*`],
[['halima', 'masud'], 'masud@loaf came', `masud happy: There was a star over your chimney. About three.
halima wonder: What was it *doing?*
masud calm: Keeping warm, I think.
halima happy: …You needn’t *rush* off.`],
[['halima', 'masud'], 'masud@loaf came', `halima calm: Sit down. …If you like.
masud worry: I’ll get flour on my—
halima dry: Masud. It’s a *bakery.*`],
[['porter', 'sabir'], 'porter@yard sabir@yard', `porter worry: What do we say, if she *asks?*
sabir proud: *Cow-shed.*
porter think: …It’s got a *front.*
sabir calm: It’s for a cow that *travels.*`],
[['siraj', 'porter'], 'siraj@yard porter@yard', `siraj calm: My end’s *heavier.*
porter dry: It’s a rope. It hasn’t *got* a heavier end.
siraj think: It’s got *you* on it.`],
[['ghali', 'anis'], 'ghali@yardM anis@yardH', `ghali calm: Gently. You’re not *cross* with it.
anis worry: Sorry.
ghali happy: Don’t tell *me.* Tell the *peg.*`],
[['nawal', 'ghali'], 'nawal@yardT ghali@yardM', `nawal wonder: Will she *like* it?
ghali worry: *Lovely* evening.
nawal dry: It’s half past *three.*`],
[['safiya', 'nawal'], 'safiya@yardS nawal@yardT', `safiya calm: You’ve got *tar* on your nose, love.
nawal proud: That’s so I don’t *leak.*`],
[['halima', 'anis'], 'anis@oven2', `halima cross: Not so *hard.* It’s dough. It hasn’t *done* anything.
anis calm: I was thinking.
halima wonder: What about?
anis worry: …*Dough.*`],
[['halima', 'anis'], 'anis@oven2', `halima think: What’s that you’re making?
anis calm: It’s a loaf.
halima dry: It’s got a *sail.*`],
[['ghali', 'idris'], 'idris@fisher', `ghali calm: Wind’s gone round to the west.
idris sleep: …zzz…
ghali calm: That’s what *I* said.`],
[['ghali', 'idris'], 'idris@fisher', `ghali proud: And the shark looked at me. And *I* looked at the *shark*…
idris sleepy: It was a squid, last time.
ghali dry: *Last* time, you were asleep.
idris sleep: …that’s how I *heard* it…`],
[['ghali', 'nawal'], 'nawal@nets', `ghali calm: Show me that one. …Who taught you that?
nawal worry: Nobody. I made it up. Is it *wrong?*
ghali wonder: Forty years at sea, and I’ve never *seen* it. What’s it called?
nawal proud: …The *Nawal.*`],
[['idris', 'nawal'], 'nawal@fish idris@fisher', `nawal dry: Grandpa. You’ve got a bite.
idris sleepy: Let him *finish.*`],
[['anis', 'nawal'], 'anis@edge nawal@edge', `nawal calm: What’s your ship called?
anis worry: She hasn’t got a name. She’s mostly *flour sacks.*
nawal dry: Mine’s got a name. She just can’t get out of the *door.*
> wait .8
anis wonder: …I’m good with heavy things.`],
[['anis', 'nawal'], 'anis@edge nawal@edge', `anis calm: What’s that one? With the red sail?
nawal calm: That’s my *uncle.*
anis wonder: Where’s he going?
nawal dry: *Home.* It’s supper.`],
[['daoud', 'shukri'], 'shukri@kettle', `shukri happy: Taste this.
daoud worry: I’m on *duty.*
shukri calm: It’s only a *spoon.*
daoud think: …*“In: one spoon.”*`],
[['daoud', 'shukri'], 'shukri@kettle', `daoud worry: You’ve given me *two* bowls.
shukri calm: One’s for the *gate.*`],
[['rima', 'zaman'], '', `zaman worry: Is it going to rain?
rima calm: *When?*
zaman sad: …I was hoping *you’d* tell *me.*`],
[['rima', 'zaman'], '', `rima dry: Your elephant’s gone off.
zaman glad: Has he? What did he *say?*
rima calm: He said *“bong.”*
zaman wonder: …*Already?*`],
[['rima', 'zaman'], '', `zaman happy: I’ll give you an hour for that breeze.
rima think: What’s wrong with it?
zaman calm: Nothing! It’s only been used *once.*`],
[['zayd', 'zaki'], 'zayd@chessW', `zaki cross: You’re *humming.*
zayd calm: I’m not.
zaki sly: You always hum when you’re *losing.*
zayd calm: Then you’ve heard me hum for thirty-one *years.*
> wait .6
zaki happy: …It’s a nice *tune.*`],
[['zayd', 'zaki'], 'zayd@chessW', `zayd calm: That pawn’s got *dust* on him.
zaki proud: He’s *thinking.*`],
[['zayd', 'zaki'], 'zayd@chessW', `zayd worry: You’re sitting in a draught.
zaki sly: You want me to *move.*
zayd cross: I want you to put your *shawl* on.
zaki worry: …That’s a very low trick.`],
[['hanan', 'zuzu', 'karim'], 'hanan@desk zuzu@school', `hanan calm: What does this say?
zuzu glad: *GOAT!*
hanan dry: It says *“ship.”*
karim calm: It could be a goat *on* a ship.
hanan think: …It *could.*`],
[['hanan', 'zuzu', 'karim', 'mimi'], 'hanan@desk zuzu@school', `hanan calm: Seven sevens. Zuzu?
zuzu think: …*Lots.*
hanan calm: Karim?
karim proud: *More* than lots.
mimi cross: *FORTY-NINE!* It’s *always* forty-nine!`],
[['hanan', 'porter'], 'hanan@desk porter@tiny', `hanan calm: And the gentleman at the back?
porter shock: …*Me?*
hanan happy: What’s this one?
porter worry: That’s *alif.* He’s got nothing to *carry.*
> wait .6
hanan calm: …That’s very good. That’s *exactly* what he is.`],
[['hanan', 'sami', 'porter'], 'hanan@desk porter@tiny', `sami wonder: Miss, why’s he so *big?*
hanan calm: He started late, Sami. It takes more *courage.*`],
[['hanan', 'nawal'], 'hanan@desk nawal@school', `hanan think: Nawal. What *is* that smell?
nawal calm: Breakfast, Miss.`],
[['zuzu', 'karim'], 'zuzu@chase karim@chase2', `zuzu glad: Walk the *PLANK!*
karim worry: That’s the *quay.*
zuzu calm: Then walk it *slowly.*`],
[['zuzu', 'karim'], 'zuzu@chase karim@chase2', `karim cross: Why am I *always* the parrot?
zuzu think: You’ve got the *nose* for it.`],
[['tariq', 'bulbul'], 'bulbul@stall', `bulbul glad: *Goat!*
tariq sleepy: That’s a *cushion,* my heart.
bulbul calm: …*Goat.*
tariq sleepy: All right.`],
[['yunus', 'masud', 'siraj'], 'yunus@pots masud@cups siraj@cups', `yunus happy: Three breakfasts!
masud sleepy: *Suppers.*
yunus wonder: …It’s the same *bread.*
siraj calm: It’s a different *day.*`],
[['masud', 'siraj'], 'masud@cups siraj@cups before', `masud sleepy: There’s one I say good night to. Right up on the hill.
siraj think: That isn’t one of *mine.*
> wait .9
masud wonder: …Then who *lights* it?`],
[['masud', 'siraj'], 'masud@cups siraj@cups freed', `masud happy: I said good night to that light, and there was nobody *in* it.
siraj calm: He was down *here.*
masud proud: I know. I said it *twice.*`],
[['badr', 'siraj'], 'badr@cups siraj@cups', `badr proud: I have found a new one. Low down. Yellow. It comes up at *four.*
siraj calm: That’s the *bakery.*
> wait .9
badr worry: …I have already *named* it.`],
[['masud', 'badr'], 'masud@cups badr@cups', `masud calm: Quiet night. Not a *soul* out.
badr cross: *I* was out.
masud wonder: You were *up,* Master.
> wait .7
masud calm: It’s different.`],
[['masud', 'badr'], 'masud@cups badr@cups h>6.3', `masud calm: Sun’s up.
badr cross: I do not know what people *see* in it.`],
[['siraj', 'masud', 'badr'], 'siraj@cups masud@cups badr@cups', `siraj sleepy: Well. I’m for bed.
masud sleepy: So am *I.*
badr sleepy: And I.
> wait 1.3
siraj calm: …Is there any more in that *pot?*`],
[['yunus', 'sitti'], 'yunus@pots sitti@cups', `yunus happy: The good cup, for the Captain.
sitti dry: That’s what you said yesterday. It was a *different* cup.
yunus proud: They take *turns.*`],
[['yunus', 'safiya'], 'yunus@pots safiya@cups', `yunus wonder: That looks heavy.
safiya calm: It’s one *lemon.*
yunus worry: …It *looked* heavy.
safiya dry: That’ll be the *price.*`],
[['badr', 'siraj'], 'badr@tea siraj@tea', `badr cross: Your lamps are very *bright.*
siraj proud: *Thank* you.
badr cross: One cannot see the *stars.*
siraj think: …I could do you a dark one. Outside your window.
badr wonder: *Could* you?`],
[['masud', 'siraj'], 'masud@tea siraj@tea', `siraj sleepy: Morning.
masud sleepy: Morning.
> wait 1
siraj calm: It’s gone *four.*
masud calm: I know it has. *Morning.*`],
[['masud', 'badr'], 'masud@tea badr@tea', `masud calm: I saw you at three o’clock. Up on the roof.
badr proud: I was *observing.*
masud calm: You were *waving.*
badr worry: …There was a man with a *lantern.*
masud happy: That was *me!*`],
[['safiya', 'hanan'], 'safiya@tea hanan@tea', `hanan cross: He put a *frog* in my bag.
safiya calm: Harun put a crab in mine, once.
hanan shock: What did you *do?*
safiya sly: I *married* him.`],
[['safiya', 'siraj'], 'safiya@tea siraj@tea', `siraj calm: I leave yours till last. So it burns the longest.
safiya calm: I know you do, love. I *count* them.`],
[['jiddo', 'masud'], 'jiddo@tea masud@tea', `jiddo wonder: You’re the *night* man.
masud calm: I am.
jiddo wonder: What’s it like?
masud think: Like the day. With the lid *on.*`],
[['jiddo', 'mimi'], 'jiddo@ybench mimi@ball', `mimi cross: Jiddo! You’re sitting on *base!*
jiddo happy: Am I *winning?*`],
[['jiddo', 'yunus'], 'jiddo@tea yunus@serve', `jiddo think: My father used to drink this.
yunus proud: The same *recipe!*
jiddo calm: No. This *cup.* He left some.`],
[['nasrin', 'nuri'], 'nasrin@wool nuri@carpet', `nasrin calm: Is it up?
nuri calm: I’m not *looking.*
nasrin dry: Nuri. It’s *up.*
nuri worry: Then don’t *point!*`],
[['shukri', 'yunus'], 'shukri@kettle yunus@serve', `shukri worry: Yunus. That’s my *soup* you’re pouring.
yunus shock: …How many have I *done?*
shukri proud: Nobody’s *complained.*`],
[['samira', 'amina'], 'samira@well amina@well new', `samira cross: Tell my sister she’s *dripping.*
amina cross: Tell my sister it’s a *well.*
> wait .9
samira worry: …There’s nobody *here.*
amina cross: Then tell her *that.*`],
[['samira', 'amina'], 'samira@well amina@well came', `samira calm: You take the handle.
amina calm: *You* take the handle.
> wait .7
samira happy: …We’ve *both* got the handle.`],
[['huda', 'halima'], '', `huda calm: How’s the back?
halima dry: Behind me.`],
[['huda', 'salim'], '', `huda calm: Six lemons, please.
salim glad: Who’s having a *baby?*
huda dry: Nobody. I’m having a *fish.*`],
[['sabir', 'zaki'], 'zaki@chessE', `sabir calm: Water?
zaki sly: Ask *him.* He’s in it up to his *neck.*`],
[['sabir', 'halima'], '', `halima wonder: What was that you were *singing?*
sabir shock: *Nothing!*
halima calm: Oh. It was *nice.*`],
[['mimi', 'sami'], 'mimi@ball sami@ball2', `sami glad: My turn!
mimi calm: You’ve *had* your turn.
sami wonder: *When?*
mimi dry: It was very short.`],
[['nasrin', 'sami'], 'nasrin@trough', `nasrin cross: If that ball comes in here *once* more…
sami worry: It’s already *in* there.
nasrin sly: …Then it’s going to be a very *clean* ball.`],
[['dunya', 'sabir'], 'dunya@ring', `dunya calm: And the fish said…
sabir worry: *What?* What did the fish say?
dunya sly: I was hoping *you’d* know.`],
[['dunya', 'yunus'], 'dunya@ring yunus@serve', `dunya happy: What do I owe you?
yunus sly: What happens to the *whale?*`],
[['daoud', 'masud'], '', `daoud calm: Name?
masud calm: Masud. I’ve only come to say you can go *home.*
daoud worry: *“Purpose: go home.”*`],
[['bahir', 'halima'], 'bahir@oven3', `halima calm: Gently. *Gently.* It’s not a *petition.*
bahir worry: What do I do with my *rings?*
halima shock: *Not* in the *dough!*`],
[['bahir', 'anis'], 'bahir@oven3', `anis wonder: Did you have a baker, up there?
bahir calm: I had *six.* I never met them.
> wait .5
anis calm: …I’m Anis.
bahir glad: *Bahir!*`],
[['bahir', 'idris'], 'bahir@fisher2', `bahir wonder: What do I do *now?*
idris sleep: …nothing…
bahir glad: I’m *good* at that!`],
[['bahir', 'ghali'], 'bahir@fisher2', `ghali proud: I knew a sultan once. He was up a palm tree.
bahir worry: …Was it *me?*
ghali dry: You’d have *remembered.*`],
[['bahir', 'latif'], 'bahir@tea latif@tea', `latif worry: Majesty. You’ve got honey in your *beard.*
bahir sly: I *know.* I’m saving it.`],
[['bahir', 'safiya'], 'bahir@tea safiya@tea', `safiya calm: Have you got anybody at home, love?
bahir calm: Four hundred *chairs.*
> wait .5
safiya calm: …Have a *biscuit.*`],
[['bahir', 'yasin'], 'yasin@step', `bahir worry: Hide me! They’re *coming!*
yasin calm: Get behind the *cat.*`],
[['jiddo', 'latif'], 'latif@bench2', `latif wonder: What are you *doing?*
jiddo calm: Sitting.
latif wonder: And then what?
jiddo happy: …*That’s* the bit I like.`],
[['jabir', 'bulbul'], '', `bulbul glad: *MAN!*
jabir calm: …
bulbul think: …*Goat?*
> wait .5
jabir happy: …*Boy.*`],
// and to nobody in particular
[['badr'], 'badr>tea', `badr worry: Nine hundred and four. Nine hundred and *five.* …It’s *uphill,* this one.`],
[['siraj'], 'siraj@wickR', `siraj calm: Sixty-one. Sixty-two. …Hello, *moth.* Sixty-three.`],
[['faraj'], 'faraj@spice', `faraj sneeze: Ah… *ahh*… *AHHH*…
faraj sad: …no.`],
[['sabir'], 'sabir@water crept', `sabir happy: *…and the bucket comes up with the moon in…*`],
[['yunus'], 'yunus@serve', `yunus happy: And one for you, and one for you. And one for… *nobody.* I’ll come *back* to you.`],
[['masud'], 'masud@watch', `masud calm: One o’clock. And all’s well.
> wait .8
masud think: …Two o’clock. I expect that’ll be all right as *well.*`],
[['tariq'], 'tariq@sweets', `tariq sleep: …one for the baby… one for the… *zzz*…`],
[['zaman'], 'zaman@clocks', `zaman calm: Good morning. Good evening. *You’re* fast. …No, no. *Enjoy* yourself.`],
[['shukri'], 'shukri@kettle', `shukri happy: …and a pinch of *this,* and a pinch of *that,* and a *turn*…`],
[['hadi'], 'hadi@birds', `> parrot LOVELY MELONS! *LOVELY* MELONS!
hadi worry: That’s not even your *stall.*`],
[['latif'], 'latif@inspect before', `latif calm: *“Visitors: nobody.”* …*“Weather: nice.”*`],
[['bahir'], 'bahir@tag3', `bahir glad: I’m *it!* I’m *IT!* …What do I *do?*`],
[['badr', 'ghali'], 'badr@cups ghali@cups', `badr sleepy: I’ve been looking *up* all night.
ghali calm: I’ve been looking *down.*
> wait .6
badr wonder: See anything?
ghali dry: Same as you. Only *wetter.*`],
[['shukri', 'nasrin'], 'shukri@queue nasrin@queue masud@loaf', `shukri worry: What’s he *saying* to her?
nasrin calm: *“Morning.”*
> wait .8
shukri worry: He said that when I *got* here.`],
[['safiya', 'nasrin'], 'safiya@queue nasrin@queue masud@loaf', `nasrin dry: Somebody ought to give him a *push.*
safiya calm: Leave him be. He’s got as far as the *weather.*`],
[['karim', 'hadi'], 'karim@queue hadi@queue masud@loaf', `karim wonder: Why’s nobody *moving?*
hadi calm: It’s the front.
karim worry: What’s the *matter* with it?
hadi happy: It’s *shy.*`],
[['zaman', 'layla'], 'zaman@queue layla@queue', `layla sleepy: Is it always this *slow?*
zaman proud: It’s *exactly* this slow.`],
[['halima', 'shukri'], 'shukri@queue halima@bread', `halima dry: The usual?
shukri calm: The usual. …And one to eat while I’m *carrying* it.`],
[['samira', 'amina'], 'samira@stalls amina@stalls2', `samira cross: Tell my sister that’s too *much.*
amina cross: Tell *mine* it’s none of her *purse.*
> wait .6
samira sly: …Get *two.*`],
[['samira', 'amina'], 'samira@stalls amina@stalls2', `amina calm: That one’s *bruised.*
samira cross: It’s *supposed* to be that colour!
> wait .8
amina calm: …So *are* bruises.`],
[['daoud'], 'daoud@stalls4', `daoud worry: Three coppers. Yesterday it was *three* coppers.
> wait .8
daoud happy: …It’s a *trend.*`],
];
// you sat down. That's asking
export const POUR = [
['', `yunus happy: One for you.
T wonder: I didn’t *ask* for one.
yunus proud: You sat *down.*`],
['', `yunus calm: Mind, it’s hot.
T dry: It’s *cold,* Yunus.
yunus happy: It’s *patient.*`],
['', `yunus happy: That’s the good glass. It’s only chipped on the one side.`],
['crept', `yunus sly: I’ve given you the *other* pot.
T ow: *Eugh.*
yunus happy: Just making sure.`],
['came', `yunus sly: Budge up. …No, no. I’m *working.*`],
['', `yunus calm: How is it?
T think: It tastes of… *Tuesday.*
yunus proud: That’s the one!`],
];
// and when there's nothing in particular to say, which is most of the time, anywhere
export const SMALL = [
['', `Q happy: Hello, Tamra. Hello, goat.`],
['', `Q calm: Have you eaten?
T calm: Twice.
Q happy: Good. That’s a *start.*`],
['', `Q happy: You’re always *going* somewhere.
T dry: So are *you.*`],
['', `Q calm: Nice and warm.
T calm: It’s always warm.
Q happy: And it’s always *nice.*`],
];
export const SMALLER = [
['', `Q glad: Can’t *stop!*
T wonder: Where are you going?
Q glad: I don’t *KNOW!*`],
['', `Q proud: I’m faster than your *goat.*
T dry: Everybody says that *once.*`],
['', `Q worry: I’m not doing *anything.*
T sly: I didn’t *ask.*`],
];
// ------------------------------------------------------------------------------------------------------------------------
// Good morning. Everybody says it to everybody, it's only manners. And if somebody wishes you a good one, you wish them a
// better one: light, then roses, then jasmine… A is on their way past, B is whoever it is. Each morning goes up the ladder,
// one rung at a time, till somebody runs out
export const LADDER = {
  morning: [['Good morning, {B}.', 'Morning of *light,* {A}.'], ['Morning of light, {B}!', 'Morning of *roses!*'], ['Morning of *roses.*', 'Morning of *jasmine.*'], ['Morning of jasmine, {B}!', 'Morning of *honey!*'], ['Morning of *honey.*', '…Morning of *cream.*'], ['Morning of cream, {B}!', '…Honey *and* cream.'], ['Morning of honey and *cream!*', '…I’ve run *out.*'], ['Good morning, {B}.', 'Oh, thank *goodness.*']],
  evening: [['Good evening, {B}.', 'Evening of *light,* {A}.'], ['Evening of light, {B}.', 'Evening of *jasmine.*'], ['Evening of *jasmine!*', 'Evening of… *lamps!*'], ['Evening of *lamps,* {B}.', 'That’s just an *evening.*']],
};
// what she says back, when it's her turn
export const HERS = { morning: ['Morning of *figs!*', 'Morning of *goats!*', 'Morning of no *school!*', 'Morning of *two* breakfasts!', 'Morning of… *elbows!*', 'Morning of *everything!*'], evening: ['Evening of *figs!*', 'Evening of *stories!*', 'Evening of… more *evening!*'] };
export const BACK = ['…That’s a new one.', 'I’m *keeping* that.', 'You can’t have *that.*', 'My mother’d have *liked* that one.', 'I’ve got nothing for that.', '…Oh, that’s *good.*'];
// in passing, one to another: [when, A, B, A, …]. busy = B's hands are full, fed = B's eating or drinking tea,
// pray = one of them's on the way to the mosque, prayed = one of them's just been, bed = it's late
export const PASS = [
  ['', 'Peace on you, {B}.', 'And on *you.*'], ['', 'How’s the family?', 'All well. *Yours?*', 'All *eating.*'], ['', 'All well, {B}?', 'All well. *You?*', 'All well.'], ['', '{B}!', '{A}!'], ['', 'Is it me or is it *warm?*', 'It’s *you.*'],
  ['', 'You owe me a visit.', 'You owe *me* one.'], ['', 'Still here, then?', 'Where would I *go?*'], ['', 'Any news?', 'None. You?', '*None.* Lovely.'],
  ['busy', 'Strength to your hands!', 'And to *yours.*'], ['busy', 'Bless your hands, {B}.', 'And your *feet,* {A}.'], ['busy', 'Don’t work too hard!', 'Tell *that* to the work.'], ['busy', 'Nearly done?', 'Since *yesterday.*'],
  ['fed', 'Two *healths!*', 'On your *heart!*'], ['fed', 'Is it good?', 'It’s *hot.*'], ['fed!', '{A}! *Sit!*', 'Next time!', 'You said that *last* time!'], ['fed!', 'Have some!', 'I’ve just *had* some.', 'Have some *more!*'],
  ['pray', 'You’re late.', '*You’re* late.'], ['pray', 'Walk with me?', 'I was *going* to.'], ['pray', 'After you.', 'After *you.*', 'We’ll *both* be late.'],
  ['prayed', 'May it be accepted.', 'Yours and *mine.*'], ['prayed', 'May it be accepted, {B}.', 'From us and from *you.*'],
  ['bed', 'Sleep well, {B}.', 'Wake *well.*'], ['bed', 'Wake to good things.', 'And you *among* them.'], ['bed', 'Goodnight, {B}.', 'Goodnight. …*Goodnight,* goat.'],
];
// a grown-up, and something small going past at speed
export const DASH = [['Slow *DOWN!*', 'I *AM!*'], ['Shoes!', 'They’re on my *HANDS!*'], ['Where are you going?', '*THAT* way!'], ['Mind the *jars!*', 'I *MINDED!*'], ['Does your mother know?', '*WHICH* bit?'], ['Haven’t you got *lessons?*', 'I’ve *DONE* them!', 'All of them?', 'The *short* ones!']];
// and to you. After the names there's what she says, and sometimes what they say to that
export const YOU = [
  ['', 'Peace on you, Tamra.', 'And on *you!*'], ['', 'Tamra. *Goat.*', 'Hello!'], ['', 'Have you *eaten?*', '*Yes!*', 'Eat *more!*'], ['', 'All well?', 'All well!'], ['', 'There they go.', 'Here we *are!*'], ['', 'Mind how you go.', 'I *never* do!', 'I *know.*'],
  ['kid', '*TAMRA!* Watch *this!*', 'Watch *what?*', '…You *missed* it.'], ['kid', 'Can I ride the *goat?*', 'Ask the *goat.*'], ['kid', 'Hello, *GOAT!*'], ['kid', 'Race you!', 'To *where?*', 'I’ve already *WON!*'],
  ['h>16 lamp', 'See you under the tree!', 'Save me a *cushion!*'], ['h>16 lamp', 'Is it the one with the *whale* tonight?', 'I’m not allowed to *say.*'], ['h>16.5 h<19 met', 'Tonight, then!', '*Tonight!*'], ['h>21.5', 'Shouldn’t you be in bed?', 'Shouldn’t *you?*', '…*Goodnight,* Tamra.'],
];
export const CALLED = { porter: 'friend', badr: 'Master', latif: 'Latif', bahir: 'Bahir' };
// ------------------------------------------------------------------------------------------------------------------------
// Somebody has to tell everybody that everybody's asleep. Masud, then whoever he's just woken, then Masud
export const LATE = { masud: [['Good *night,* Tamra.', 'Good *morning!*'], ['Sleep well, Tamra.', 'I’ve just *got* up!', 'So has *everybody.* …Good night.']], siraj: [['Good *night!*', 'It’s *morning!*', 'It’s *both.*'], ['Mind the last one. It’s still warm.', 'Good *night,* Siraj!']], badr: [['Is it *still* light?', 'It’s only just *started!*', '…Oh, *no.*', 6.3], ['Good *night,* Tamra.', 'Good *morning!*', 'If you *insist.*']] };
export const NIGHT = [
  ['h>21.9 h<23.4', 'Ten o’clock, and all’s *well!*', 'It *was!*'], ['', 'All’s *well!* Go back to *sleep!*', 'I was *IN* it!'], ['h>23.4', 'Nearly midnight! Nothing to *report!*', 'Then *don’t!*', 'That *was* the report!'], ['', 'The moon’s *up!*', 'So’s *everybody,* now!'],
  ['', 'All’s well! …Evening, *cat.*'], ['', 'Somebody’s left their *washing* out!', '…Is it *red?*', 'It’s *red.*', 'Leave it, then.'], ['h>1.6 h<2.8', 'Two o’clock, and the *fish* are fine!'], ['h>3.2 h<4.6', 'Nearly *morning!*', '*NEARLY!*'], ['', 'All’s well!', 'Goodnight, *Masud.*', '…Goodnight.'],
];
// ---- when there's somebody at a door and nobody in, the street sees to it
export const SHOUT = [['glad', '*{N}!* Your *door!*'], ['happy', '{N}! It’s Tamra! *And* the goat!'], ['glad', '{N}! Somebody’s *knocking!*'], ['sly', '*{N}!* You’ve got *company!* Did you *sweep?*'], ['glad', '{N}! There’s a goat on your *step!*'], ['happy', '*{N}!* You’re *wanted!*']];
// ---- and if it's a long way, somebody else takes it on from there
export const RELAY = [['happy', '*{N}!* …It’s your *door!*'], ['glad', '…*{N}!* Tamra’s at *yours!*'], ['calm', '*{N}!* …They want you at *home!*'], ['glad', '{N}! …*{N}!* …*Door!*']];
// ---- and this is what comes back. The second one is off their own balcony
export const COMING = {
  yunus: ['glad: Coming! It’s *hot!* Mind! It’s *hot!*'], safiya: ['happy: It’s *open,* love! …Oh, I’ll *come.*'], idris: ['sleepy: …Mm? Somebody hold the *fish.*'], nawal: ['proud: Coming! I’m the *captain* when he’s out!'],
  nasrin: ['glad: Coming! Nobody *pull* that one!'], nuri: ['worry: Coming! Go *round* them! Everybody go *round!*'], ghali: ['glad: Friend, foe or *fish?* …I’m coming *anyway!*'], faraj: ['worry: Com— *ah*— com— …no. *Coming!*'],
  halima: ['glad: Coming! Somebody *turn* that one!'], anis: ['glad: *I’ll* go! I’m quicker!'], shukri: ['glad: Is it somebody *hungry?* Don’t let them get *away!*'], salim: ['glad: Coming! And nobody *squeeze* anything!'],
  layla: ['worry: Coming! Nobody *breathe* near the blue one!'], badr: ['shock: *Now?* In *daylight?* …I’m coming, I’m coming.'], yasin: ['calm: *Patience!* …I’m talking to my *knees.*'], huda: ['glad: Coming! Boil some *water!* …No? *Still* coming!'], tariq: ['happy: *Shhh!* …Coming! *Shhh!*'],
  siraj: ['calm: Coming. …It’s not too *bright,* is it?'], hanan: ['calm: Read to the bottom of the page! I’ll *know!*'], sabir: ['worry: Coming! I can’t *run!* It *slops!*'], masud: ['sleepy: All’s well. *Coming.* All’s *well.*'], porter: ['glad: Coming! Is it *heavy?*'],
  zaman: ['glad: Coming! In forty *seconds!* …Forty-*five!*'], rima: ['proud: I *said!* Didn’t I say? Visitors, with a chance of *goat!*'], dunya: ['sly: I’m *coming,* love! Don’t let anything happen till I *get* there!'],
  samira: ['glad: At *mine?* Not *hers?* …Coming! *Coming!*', 'glad: Is that *you?* Stay there! I’m coming *down!*'], amina: ['glad: Did you *see* that? They knocked at *mine!* …Coming!', 'glad: Don’t go to *hers!* I’m coming *down!*'],
  zayd: ['worry: Coming! Nobody *touch* that horse!'], zaki: ['glad: *I’ll* go! Don’t let him touch the *horse!*'], daoud: ['glad: Coming! Somebody write down that I’ve *gone!*'], mimi: ['calm: *One* moment. I’m writing it *down.*'],
};
// ---- and out of the line for bread
export const KEEP = ['worry: Coming! Somebody keep my *place!*', 'calm: …*No.*'];
// ---- you, running, and somebody who was only standing there
export const BUMP = [
  ['', '*Oof.*', 'Sorry!', 'No, no. I was only *standing.*'], ['', 'Where’s the *fire?*', 'There *isn’t* one!', 'Then *walk.*'], ['', 'That was my *good* foot.', 'Sorry! How’s the *other* one?', '*Jealous.*'], ['', 'People go *round,* Tamra.', 'I *nearly* did!'], ['', 'Am I in your *way?*', 'Only a *bit!*'],
  ['kid', '*Do it again!*', 'It was an *accident!*', 'Do it again on *purpose!*'], ['kid', '*BUMP!*', '*BUMP!*'], ['kid', 'You’re *supposed* to say sorry.', '*Sorry!*', 'And I’m *supposed* to say that’s all right.'],
  ['carry', 'If these come down, *you’re* picking them up.', 'What’s *in* them?', '…Don’t make me *look.*'], ['tea', 'That was nearly in my *lap.*', 'Was it *hot?*', 'It was *full.*'], ['asleep', 'Zzz… *occupied*… zzz…', '*Sorry!*'],
  ['ride', 'I’ve been run over by a *goat.*', 'Sorry!', 'Let *him* say it.'], ['ride', 'Hasn’t that thing got a *bell?*', 'He *ate* it!'],
  ['goat', 'He’s *leaning* on me.', 'He does that if he *likes* you.', 'And if he *doesn’t?*', 'He leans *harder.*'], ['goat', 'That’s my *sleeve.*', 'Fulful! *Drop* it!', 'No, no. He’s *started* now.'], ['goat', 'After *you,* sir.', 'He’s a *goat.*', 'He’s got a *beard.* I take no chances.'], ['kid goat', 'He *looked* at me!', 'He looks at *everybody.*', 'He looked at me *most.*'],
];
// ---- through a door that was wide open a moment ago
export const BEHIND = ['H calm: …Who *is* it?\nT dry: You just ran *past* me.', 'H happy: *Who* is it?\nT happy: You *know* who it is!', 'H calm: One *moment!* …*There.*', 'H wonder: Now, who could *that* be?\nT sly: I can hear you *puffing.*'];
// ---- and if you've gone by the time they get there
export const WIND = ['think: …Must’ve been the *wind.*', 'wonder: *Hello?* …Hm.', 'dry: That goat *knocks,* now.'];
