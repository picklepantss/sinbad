// What Dunya tells them under the tree, one evening at a time, and what they say back. Written like talk.js, and:
//   all mood: words      everybody at once
//   > ask thing          your turn, if you like. If you don't, one of the children will
//   > hill · > wide      up at the palace · back to all of us          > low   the lamps draw in close
// `here` is whoever has come tonight, so that nobody answers who isn't there.
const pick = (L, here, n) => { const out = []; for (const [who, line] of L) if (out.length < n && here.has(who)) out.push(`${who} ${line}`); return out.join('\n'); };

export const SERIAL = [
() => `dunya calm: Now then. Where had we got to?
mimi cross: The whale. It’s *always* the whale.
dunya sly: Then tonight it isn’t the whale.
sami wonder: …Is it the whale’s *brother?*
> low
dunya calm!: Once there was a house so big it had its own *weather.*
sami wonder: *Inside?*
dunya calm: It drizzled in the kitchen. And on the stairs there was always a wind. And the wind went…
> ask wind
dunya happy: *Just* like that.
> hill
dunya calm: It had three hundred windows. And every night, when it got dark, somebody lit… *one.*
dunya wonder: Always the same one. As if there was somebody sitting in it, looking *out.*
> wide
T wonder: Who *was* it?
dunya sly!: *Ah.*
mimi cross!: Don’t say *“ah!”* You *always* say “ah!”
dunya happy: To be *continued.*
all shock: *NO!*
jiddo sleep: …hm? Was it the whale?`,

here => `dunya calm: The house with the one light. Somebody up there, looking out. Who do we *think* it was?
${pick([['zuzu', 'glad: A *PIRATE!*'], ['karim', 'glad: *TWO* pirates!'], ['ghali', 'proud: A sailor. Waiting for his ship.'], ['badr', 'calm: An astronomer. It’s the *height.*'], ['halima', 'happy: Somebody who gets up *early.*'], ['masud', 'calm: …Somebody who stays up *late.*'], ['yasin', 'calm: Somebody with a very long *book.*'], ['shukri', 'proud: Somebody who could smell *pudding.*'], ['yunus', 'happy: Somebody waiting for the *kettle.*'], ['layla', 'calm: Somebody who’d lost his *lamps.*'], ['huda', 'sleepy: Somebody with a *baby.*'], ['daoud', 'worry: Somebody checking the *gate.*'], ['idris', 'sleepy: Somebody who couldn’t *sleep.*']], here, 5)}
hadi happy: A *bird.*
sami calm: A whale.
> ask guess
dunya sly!: Isn’t it funny. Ask people who’s behind a window, and they all say *themselves.*
T wonder: So who *was* it?
> low
dunya calm: Nobody knew. Because of the *gate.* It was so high that clouds had to go round.
> hill
dunya calm: You could hear them, on a quiet night. Going *round.*
> wide
mimi cross: And it was *locked.*
dunya calm: Everybody *said* so.
> wait .7
sami wonder: …*Was* it?
dunya sly!: *Ah.*
all cross: *NO!*`,

(here, met) => `dunya calm: Three people climbed up to that gate. A *brave* man, and a *clever* woman, and a very *polite* man.
sami wonder: Did they go *in?*
dunya calm: The brave man stood in front of it all day. And he thought, if they wanted visitors, they’d have *said* so. And he went home.
mimi dry: That’s not very *brave.*
dunya calm: The clever woman thought, a gate that size must be shut for a *reason.* And she went home.
T dry: That’s not very *clever.*
hadi worry: What about the polite one?
dunya calm: He thought, *I shouldn’t like to be a bother.*
> low
dunya calm!: And every time, every *single* time, there were feet on the other side. *Running.* Down all the stairs, and along, and right up to the door.
dunya calm: And then they stopped. And whoever it was stood there. And *listened.*
> wait 1
sami worry: …What *for?*
> ask knock
jiddo sleep: …come in… it’s open…
> wait .8
dunya calm!: …For *that.*
${met ? 'T shock: Dunya. I know who that — that’s —\ndunya sly!: *Shhh.* Don’t tell *me.* I want to find out.' : 'T cross: Then why didn’t he just *open* it?\ndunya calm: He thought, *if they want to come in, they’ll knock.*'}
T cross: *I’d* have knocked.
dunya happy!: I know you would.
> wide
mimi cross: That’s not the *end!*
dunya sly: No. It isn’t, *is* it.
all cross: *NO!*`,

() => `dunya calm: One night, something *did* knock at that gate.
sami glad: *WHO?*
dunya calm: He was down three hundred stairs in his *socks.*
> hill
dunya calm: And he opened it. And it was the *wind.*
> wide
mimi cross: That doesn’t *count.*
dunya calm: No. That’s what *he* thought.
> wait .5
dunya happy!: He said *good evening* to it, though.
hadi worry: …I don’t like this one. It’s *sad.*
dunya calm: It’s only sad if you stop *here.*
all cross: *DON’T STOP HERE!*`,

here => `dunya calm: There’s only a bit, tonight. I’ve run out of *people.*
sami wonder: What people?
dunya calm!: The ones who know what happens *next.* They’re at home, I expect. With the door shut.
T proud: I’ll *get* them.
dunya sly!: Will you? That’s good. I’d like to know how it *ends.*`,
];

// the first time a house sends somebody
export const COMES = [`dunya glad: You’ve brought a *light!* Hang it up, hang it up. …*There.* Now I can see who I’m talking to.`, `dunya happy: There’s always room for one *more.* It’s a *tree.*`, `sitti calm: Budge up. …That’s not budging, that’s *leaning.*`, `mimi happy: That’s *another* one. I’m *counting.*`, `dunya glad: Come in, come in! …*Out.* Come *out!*`, `jiddo sleep: …hm? Is it *more* of them?
mimi happy: *Shhh.* Yes.`];
// said under their breath, before it starts, by people who are sitting next to each other. Who has to be there, and what they say
export const CHAT = [
[['jiddo', 'mimi'], `jiddo calm: Wake me at the good bit.
mimi dry: It’s *all* the good bit, Jiddo.
jiddo calm: …Then don’t.`],
[['mimi', 'sami'], `mimi dry: You’re sitting on my *foot.*
sami worry: I thought it was a *cushion.*`],
[['jiddo', 'sitti'], `jiddo calm: When *I* was a boy the stories were longer.
sitti dry: When you were a boy they were about *you.*`],
[['hadi', 'mimi'], `hadi calm: I’m only staying for the *start.*
mimi dry: You said that yesterday. You cried at the *end.*`],
[['sitti'], `sitti calm: Have you *eaten?*
T dry: *Yes,* Sitti.
sitti calm: Then have *this.*`],
[['dunya', 'jiddo'], `jiddo wonder: Which one is it tonight?
dunya sly: I’ll know when I *hear* it.`],
[['zuzu', 'karim'], `zuzu cross: You’re on my *cushion.*
karim glad: It hasn’t got your *name* on it.
zuzu sly: It’s got my *pudding* on it.`],
[['sami', 'hadi'], `sami wonder: What if it’s the whale again?
hadi worry: I *like* the whale.`],
[['zayd', 'zaki'], `zayd calm: Is that your cushion or mine?
zaki sly: Your *move.*`],
[['shukri'], `shukri proud: I only brought *one* pudding.
sitti dry: And what’s *that?*
shukri calm: That’s in case somebody *drops* it.`],
[['ghali', 'idris'], `ghali proud: Sit on the other side. That’s my *good* ear.
idris sleepy: …zz…
ghali calm: No, no. *Perfect.*`],
[['daoud', 'mimi'], `daoud worry: Mind the root. That’s a *root.* Mind it.
mimi dry: Papa. We live *here.*`],
[['porter', 'sami'], `sami glad: Can I sit on your *shoulders?*
porter calm: Then who sits on *yours?*`],
[['samira', 'amina'], `samira cross: Tell my sister her elbow’s in my *ribs.*
amina cross: Tell my sister her ribs are in my *way.*`],
[['huda', 'tariq'], `huda sleepy: Who’s got the baby?
tariq happy: *I’ve* got the baby.
huda sleep: …Good.`],
[['zaman', 'rima'], `zaman worry: Am I late?
rima dry: You’re *Tuesday.*`],
[['yasin'], `yasin calm: I *could* read page four. If she’s tired.
all worry: *She’s not tired!*`],
[['hanan', 'karim'], `karim glad: Miss! It’s *night!* You can’t give us sums at *night!*
hanan sly: How many lamps is that?
karim happy: Elev— *Miss!*`],
[['badr', 'sitti'], `badr worry: I’ve left the sky on its *own.*
sitti dry: It’ll manage.`],
[['sabir'], `sabir happy: *…hm hm hmmm…*
T glad: Sabir, you’re *humming.*
sabir worry: I’m *not.*`],
[['nuri'], `nuri proud: Best rug in the house.
sitti dry: It’s a *cushion,* Nuri.`],
[['bahir', 'jiddo'], `bahir happy: What’s that one, up there?
jiddo calm: That’s the top of the hill, son. Some big empty place.
bahir glad: …Yes. It *is,* isn’t it.`],
[['bahir', 'sami'], `sami wonder: Is that *real* gold?
bahir calm: I’m afraid so.
sami calm: …It’s all right. I won’t tell.`],
[['latif', 'jabir'], `latif worry: Who’s minding the *gate?*
jabir happy: The *sparrows.*`],
];

// ---- the evening they ran out of cushions. NAME is whoever hasn't got here yet
export const NAMED = [`sitti calm: That one’s *NAME.*`, `mimi happy: That’s *NAME.* I’m *counting.*`, `sami worry: That’s *NAME.*`, `T dry: Is there one that’s *nobody’s?*
sitti sly: You *asked* them all, habibti.`];
export const FULL = `T wonder: …There’s nowhere to *sit.*
mimi dry: You asked *everybody.*
T worry: I didn’t *count.*
porter calm: Have mine.
T calm: You only just sat *down.*`;
export const CHAIRS = `T think: Chairs. We need… about… *lots* of chairs.
> wait .6
T glad!: …I know somebody with *chairs!*`;
export const CHAIRS0 = `T think: Who’s got a lot of *chairs?*
sitti calm!: There’s a house up there with nothing in it *but.* …I don’t suppose anybody’s ever *asked.*
> hill
dunya wonder: The one with the *light?*
> wide
T proud: *I’ll* ask.`;
export const GOING = `sami glad: Can *we* come?
T calm: It’s only up the *hill.*
> up
jiddo sleep: …hm? Bring *me* one.
dunya happy: Go on, go *on.* Somebody has to mind the tree.`;
export const TRAIL = [`sami wonder: Are we *allowed?*
T calm: I’m only going to *knock.*`, `masud calm: I say good night to that window. Every night, for thirty years.
T wonder: What does it say *back?*
masud calm: …It’s a *window.*`, `mimi worry: What if he says *no?*
T proud: Then we’ll have had a *walk.*`, `zuzu proud: I’m not scared. *Karim’s* scared.
karim worry: I’m only holding your sleeve because it’s *cold.*`, `halima calm: Forty years I’ve lived here. I’ve never been up this *far.*`, `ghali proud: I’ve sailed round the *world,* you know. …Is it much *further?*`, `hadi worry: The clouds go *round* it. She *said.*`, `samira cross: Tell my sister to lift her *feet.*
amina cross: Tell my sister they’re *lifted.*`, `yasin calm: Page four doesn’t mention a *hill.*`, `idris sleepy: …Are we there? …No. *Zz…*`, `porter calm: I’ve carried something up everything. Never up *here.*`, `shukri worry: Does anybody know if he’s had his *supper?*`];
export const STOP = `mimi worry: Papa says it’s *locked.* Everybody *knows* it’s locked.
jabir calm: It isn’t *locked.*
> wait .5
jabir calm: It’s never *been* locked.
mimi shock: Why didn’t you *say?*
jabir calm: Nobody *asked.*
> wait .5
sami worry: …You do it.
mimi worry: *You* knock. You’re *good* at it.`;
export const RUNNING = `> wait 1.5
daoud worry: …They’re not *in.*
> run
T wonder: …Somebody’s *running.*`;
// he has been watching. He saw them all get up, and all the lamps start to move
export const OPENS = `bahir worry!: …Is it the *tree?* Has it gone *out?*
> two
T calm: We’ve run out of *cushions.*
> wait 1.3
bahir wonder!: …How *many?*
> two
T worry: I didn’t *count.*
> crowd
> wait 1.1
bahir glad!: …*LATIF!*`;
export const OPENS0 = `bahir worry!: …Is it… is it for *me?*
> two
T calm: We’ve run out of cushions. Have you got any *chairs?*
> wait 1.6
bahir wonder!: …*Have* I got any…
bahir calm!: How *many?*
> two
T worry: I didn’t *count.*
> crowd
> wait 1.1
bahir glad!: …*LATIF!*`;
export const SADDLE = `T dry: Don’t get *used* to it, Fulful.`;
export const DOWN = [`latif worry: Three hundred and one… three hundred and *two*… Majesty, they’re *leaving!*
bahir glad: *Yes!*`, `bahir wonder: I’ve seen this street every night. From up there it hasn’t got any *noise.*`, `masud wonder: That light. Was that *you?* I say good night to it.
bahir happy: I know. I say it *back.*`, `bahir happy: That’s the oven! That’s where the *cloth* comes out!
halima wonder: …It’s *you* that waves?`, `sami glad: There’s a *lion* on mine!
karim cross: *I* wanted the lion!`, `jabir happy: Eleven years I’ve stood at that gate. I’ve never been *down.*`, `sitti calm: Lift with your *legs,* Your Majesty.
bahir glad: Is *that* what they’re for!`, `ghali proud: So there I was. Up a hill. In the dark. With a *sultan!*
idris sleepy: …Nobody’s going to *believe* you.`, `bahir calm: It’s much bigger with your *feet.*`, `mimi wonder: Haven’t you got anything to *do,* up there?
bahir calm: I look at *you,* mostly.`];
export const LIGHT = `dunya wonder!: …You’ve brought a *light.*
bahir worry: It’s only the one from the window.
dunya happy: Hang it up, hang it *up.*
> hang
dunya glad: …*There.* Now I can see who I’m talking to.`;
export const LAST = `bahir happy: One for you. And one for you. And one for…
> wait .9
bahir wonder: …Oh. I seem to have given them all *away.*`;
export const NUDGE = [`dunya calm: Sit, *sit.* There’s two left at the *front.*`, `sitti dry: He’s a *sultan,* habibti. Nobody’s ever told him where to *sit.*`];
export const TOMORROW = `sitti calm: Tomorrow, then. He’s waited *this* long.\nnuri sleepy: …My *legs* have gone home already.`;
export const BESIDE = `T happy!: Sit by *me.*
> beside
bahir glad!: …It’s *better* down here. You can see the *others.*`;
export const ENDING = `dunya calm: Now. Where had we got to?
mimi glad: The *gate!* He’s *listening!*
bahir wonder: …Who is?
sami calm: The man with the one light. In the big house. And nobody ever *knocked.*
> wait 1.2
bahir calm!: …Oh.
dunya calm: And I never found out who he *was.*
> wait .8
bahir calm!: …I think he was just somebody who’d put out too many *chairs.*
dunya wonder: And what *happened* to him?
> wait .6
bahir happy: Well. One night, somebody…
> ask knock
bahir glad!: …*that.*
> wait 1
dunya glad!: …So *that’s* how it goes. I never *knew.*
latif worry: Majesty, the visitors’ book. What shall I *put?*
bahir proud: Put *“Out.”*
sami wonder: And *then* what?
> low
dunya calm!: And after that, if you looked up at the hill at night, there wasn’t a light in it *anywhere.*
> hill
> wait 2.4
sami worry: …*Why* not?
bahir happy: He wasn’t *home.*
> up`;

// ---- and after that she had to think of something else
export const AFTER = [
() => `dunya calm!: There’s a market at the bottom of the sea.
mimi dry: *Is* there.
dunya calm: It opens when the tide comes *in.* You have to hold your breath to buy anything, so nobody *argues.*
sami wonder: What do they *sell?*
dunya calm: Whatever people have dropped. Buttons. Anchors. The ends of *sentences.*
bahir wonder: …I dropped a crown in the harbour once. Waving.
dunya sly: Then they’ll *have* it.
T wonder: Is it *real?*
dunya calm!: Oh, I shouldn’t think so. I make it all *up.*
> wait .5
> parrot
> wait 1.6
dunya wonder!: …I never told him *that.*`,
here => `dunya calm: There was once a goat who was Sultan for an afternoon.
T dry: I *know* this one.
dunya calm: He passed three laws. One was about *oranges.*
${pick([['bahir', 'worry: It’s still in *force,* that one.'], ['latif', 'worry: I had to *file* it.']], here, 1) || 'sami glad: What were the other *two?*'}
dunya calm: And the second one said, everybody has to have a lie-down after lunch.
${pick([['idris', 'sleepy: …zz… good *law*…'], ['jiddo', 'sleepy: …zz… good *law*…']], here, 1)}
mimi wonder: And the *third?*
dunya sly!: He ate it before anybody could read it.
> ask bleat
all glad: *HA!*`,
here => `dunya calm: A man once bought the *moon.* It was very cheap.
mimi dry: Because it was the *reflection.*
dunya happy: Because it was the reflection. He took it home in a *bucket.*
sami worry: Did he get his money *back?*
dunya calm!: He didn’t want it. He’d never been anywhere at night before. He met *everybody* on the way.
> hill
${pick([['bahir', 'happy: …I like *that* one.']], here, 1) || 'T happy: …I like *that* one.'}
> wide
hadi happy: What did he do with the *bucket?*
dunya happy: He kept his *hat* in it.`,
() => `dunya calm!: Once upon a time it was *bedtime.*
all cross: *NO!*
dunya calm: And all the children said *no.*
mimi cross: We *did* say no!
dunya calm: It’s a very true story, this one. It’s nearly *over.*
sami sleepy: …is there a *whale* in it?
dunya happy!: If you lie down and shut your eyes. There’s *always* a whale in it.`,
];

