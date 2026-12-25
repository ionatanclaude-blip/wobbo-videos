# video -> list of (scene, [sentences])
S={
'earth':[
('hook',["What would happen if you dug a hole straight through the Earth…","and jumped in?"]),
('kola',["First, the bad news.","The deepest hole humans ever drilled is in Kola, in Russia. It goes down twelve kilometres.","That sounds deep. But the centre of the Earth is more than six thousand kilometres away.","We barely scratched the skin.","And the drilling stopped because the rock down there was a hundred and eighty degrees."]),
('cheat',["So, let's cheat.","Our tunnel is magic. It can't melt, and it can't collapse.","This is Wobbo. Wobbo is going in."]),
('air',["Problem one: air.","With air in the tunnel, you'd top out at around two hundred kilometres an hour.","And the deeper you go, the thicker the air gets, until you just… stop.","So we pump all the air out. Helmet on, Wobbo."]),
('spin',["Problem two: the Earth is spinning.","At the equator, the ground races east at almost one thousand seven hundred kilometres an hour. Deeper down, the rock moves slower.","So you'd keep drifting sideways, and smack into the wall.","The fix? Dig from pole to pole, right along the axis."]),
('fall',["Now, jump!","After one minute, you're already falling faster than a passenger jet.","After nineteen minutes, you reach the centre, at about thirty five thousand kilometres an hour."]),
('centre',["And here, something strange happens. You weigh nothing.","There's the same amount of Earth pulling on you from every side, so it all cancels out.","But you're not stopping. You're going far too fast."]),
('rise',["So you shoot past the centre, and now gravity is pulling you back.","You slow down, and slow down, until, thirty eight minutes after you jumped, you reach the other side."]),
('forever',["And if nobody grabs your hand?","You fall right back in.","Down and up, thirty eight minutes each way. Forever."]),
('twist',["Oh, one last thing.","The South Pole sits on almost three kilometres of ice, so it's higher than the North Pole.","Jump in at the south, and you'd fly out of the north, almost three kilometres into the sky.","Pack a parachute."]),
('end',["So, what should Wobbo try next?","And subscribe, if you want to see him survive it."]),
],
'moon':[
('hook',["What would happen if, tonight, the Moon just…","disappeared?"]),
('far',["The Moon looks close. But it isn't.","You could fit thirty Earths in the gap between us.","So if it vanished, nothing would explode. At first, it would just be… dark."]),
('dark',["The full Moon is the brightest thing in the night sky. The next brightest, Venus, is more than a thousand times dimmer.","So every single night would be really, really dark.","Amazing for stargazing.","Terrible for finding your slippers."]),
('tides',["Next, the sea. The Moon pulls on the oceans, and that gives us tides.","Without it, the tides wouldn't stop, because the Sun pulls too. But they'd shrink to about a third.","Bad news for the crabs, snails and starfish that live where the sea comes and goes."]),
('beetle',["Then there's this little guy. An African dung beetle.","He rolls balls of poop at night, and uses moonlight to keep a straight line.","No Moon? He gets lost.","Luckily, his cousin steers by the Milky Way."]),
('eclipse',["There'd be no more total eclipses of the Sun, either.","The Moon is the only thing out there that can cover it up for us."]),
('tilt',["But the biggest change would be the slowest.","Earth leans to one side. That's why we have seasons. And the Moon helps to hold that lean steady.","Without it, over millions of years, Earth could wobble more. And our seasons could get a little strange."]),
('leaving',["And here's a secret. The Moon really is leaving.","Every year, it drifts almost four centimetres further away. That's about as fast as your fingernails grow.","But don't worry. It'll be up there for billions of years."]),
('end',["So tonight, look up, and say hello.","And if you want another adventure with Wobbo, subscribe!"]),
],
'octopus':[
('hearts',["An octopus has three hearts.","And one of them stops when it swims."]),
('pump',["Two small hearts push blood through the gills.","The big one sends it around the body."]),
('swim',["But when the octopus swims, the big heart stops beating.","Swimming is so exhausting that most of the time, it would rather just crawl."]),
('blood',["Its blood is blue, too.","Ours carries oxygen with iron. Theirs uses copper."]),
('arms',["And about two thirds of its neurons aren't in its brain. They're in its arms.","So each arm can taste, touch and react, almost on its own."]),
('alien',["Three hearts, blue blood, and arms that think.","And we're looking for aliens in space?"]),
],
'venus':[
('claim',["On Venus, a day is longer than a year."]),
('orbit',["Venus flies around the Sun in two hundred and twenty five Earth days. That's its year.","But to spin around just once, it needs two hundred and forty three.","So the year is over before one single spin is finished."]),
('back',["It also spins backwards.","So on Venus, the Sun rises in the west, and sets in the east."]),
('jog',["And it turns so slowly, that at the equator, the ground moves at just six and a half kilometres an hour.","You could out-jog a planet."]),
('hot',["Just don't actually try it.","It's four hundred and sixty five degrees down there. Hot enough to melt lead."]),
],
'berry':[
('claim',["A banana is a berry.","A strawberry is not."]),
('rule',["To a botanist, a berry grows from a single ovary in one flower, and keeps its seeds inside."]),
('test',["Banana? Berry.","Tomato? Berry.","Even a watermelon counts as a kind of berry.","Strawberry? Nope."]),
('straw',["The red part isn't even the real fruit. It's the swollen base of the flower.","And those little seeds on the outside? Each one is a whole fruit, with its own seed inside."]),
('end',["So a strawberry is really about two hundred tiny fruits, sharing one very tasty cushion.","Enjoy your breakfast."]),
]}
import glob as _g, json as _j, os as _o
for _f in sorted(_g.glob('scripts/*.json')):
    S[_o.path.basename(_f)[:-5]]=[(a,b) for a,b in _j.load(open(_f))]
