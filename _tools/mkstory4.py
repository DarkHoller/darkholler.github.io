# Two more story pages: Kaymoor and Nuttallburg.
import re, os
src = open('/home/claude/site_tools/mkstory2.py', encoding='utf-8').read()
exec(src[:src.index('mounthope = dict(')])
os.chdir('/home/claude/site')

kaymoor = dict(
 file='kaymoor.html', title="Kaymoor", acc="#f2805f", read="4-minute read",
 search="A phone-first story page for a West Virginia museum about Kaymoor, an abandoned coal mine and company town on three levels of the New River Gorge near Fayetteville: the Low Moor Iron Company, the haulage that carried people up and down the cliff, daily life at Kaymoor Bottom, the 1958 fire, and the 821 wooden steps hikers take today.",
 where="Twenty minutes from Dark Holler · the New River Gorge, near Fayetteville",
 hook="821 steps down. The same 821 back up.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A long wooden staircase running down a steep wooded hillside to a river at the bottom of a gorge.">
    <rect width="800" height="380" fill="#0f1210"/>
    <path d="M0 0 H520 L800 330 V380 H0z" fill="#161c16"/>
    <path d="M520 0 L800 330 V0z" fill="#10131a"/>
    <path d="M560 380 Q680 340 800 352 V380z" fill="#1b2a33"/>
    <g stroke="#6b5234" stroke-width="5" fill="none"><path d="M120 40 L680 352"/><path d="M120 22 L680 334"/></g>
    <g stroke="#6b5234" stroke-width="3"><path d="M160 44 V62"/><path d="M230 83 V101"/><path d="M300 122 V140"/><path d="M370 161 V179"/><path d="M440 200 V218"/><path d="M510 239 V257"/><path d="M580 278 V296"/><path d="M650 317 V335"/></g>
    <rect x="60" y="6" width="70" height="46" fill="#231d16"/><rect x="82" y="24" width="24" height="28" fill="#050505"/>
    <circle cx="94" cy="34" r="3" fill="#f2805f"/>
  </svg>''',
 quick=["<b>Kaymoor was a coal mine cut into a cliff,</b> with one town on the rim above it and another by the river below.",
        "<b>A rail car on a cable carried people up and down the mountain.</b> The town at the bottom had no road.",
        "<b>Today you hike in.</b> From the mine it is 821 wooden steps down to what is left."],
 ch=[
  dict(id="iron", short="Coal for Iron", h="Coal for an Iron Furnace", body=J(P(
    "Kaymoor started because a company in Virginia needed fuel. The Low Moor Iron Company made iron, and iron furnaces burn coke, which is coal baked hard in an oven.",
    "The company had owned this land since 1873. In 1899 it cut a mine into the cliff, 560 feet above the river. The first coal went out in 1900.",
    "The mine was named for its first superintendent, James Kay. For years it was written as two words: Kay Moor."),
    PH("Photo to come:<br>the Kaymoor mine entrance", "The mine entrance at Kaymoor, closed with steel bars.", True))),
  dict(id="levels", short="Three Levels", h="A Town on Three Levels", body=J(P(
    "Kaymoor was built up and down a mountain. Kaymoor Top sat on the rim of the gorge, with houses and a store. The mine was on a shelf partway down the cliff. Kaymoor Bottom was beside the river and the railroad, with more houses, a store, the schools and the churches.",
    "What tied them together was the haulage: a rail car pulled by a cable up a track 2,200 feet long. A car held about eighteen people."),
    BIG("The town at the bottom had no road."),
    P("If you lived at Kaymoor Bottom, you got in and out by train, by the haulage, or by a long staircase up the mountain. The haulage ran for the miners during the day. Everybody else got three trips on a weekday: ten o'clock, two o'clock and six."))),
  dict(id="life", short="Living There", h="Living There", body=P(
    "The first fifty houses went up in 1901, and every one had electric light. Each had four rooms. There were no streets at the bottom, only footpaths from one house to the next.",
    "Coal for your stove was free. The company kept a bin, and you could take all you wanted, as long as you carried it home yourself.",
    "The store at the bottom did not sell milk or butter in the 1920s. A woman named Bessie Cottrell remembered riding the haulage to the top of the mountain to buy hers from a neighbor.",
    "There was a ball field, a tennis court and a picture show with 220 seats. A ticket cost a quarter. The films were silent, and a Black pianist named Mr. Ratliff played along.",
    "For the Fourth of July the store took orders ahead for ice cream, soda pop and watermelon. People remembered that all their lives.")),
  dict(id="end", short="The End", h="How It Ended", body=P(
    "In 1925 the iron company sold Kaymoor to a big coal company that already ran the mines at Minden and Layland. The coke ovens went cold in 1933.",
    "By the 1950s the good coal was nearly gone. The company began moving families out of Kaymoor Bottom in 1955. With no road, nobody could stay once the mine quit. Houses were sold, taken apart and hauled off to be put up somewhere else.",
    "In 1958 a fire took most of the houses that were left.",
    "The big company gave up the mine in the early 1960s. A small outfit took out the last of the coal, and by 1965 Kaymoor was finished.",
    "There was a second, smaller mine, Kaymoor Two. It closed in 1926. Fifty years later, when the <a href=\"bridge.html\">New River Gorge Bridge</a> was built, that old mine was pumped full of concrete to hold up one leg of the bridge.")),
  dict(id="today", short="The Steps", h="The Steps", body=J(P(
    "The park owns Kaymoor now. There is no easy way in. You hike.",
    "At the mine level you will find the entrance, barred shut, and an old mine car. From there a wooden staircase drops down the mountain to the coal plant, the coke ovens and the place where the town stood.",
    "It is 821 steps. Count them going down, because you will feel every one coming back."),
    PH("Photo to come:<br>the Kaymoor steps", "The wooden steps down to Kaymoor Bottom.")))],
 places=[("The short, steep way", "The Kaymoor Miners Trail drops half a mile from the rim to the mine. It is very steep, with rock stairs and switchbacks. Wear good shoes and carry water. The 821 steps start at the mine.", "Kaymoor Top trailhead, off Gatewood Road near Fayetteville · about 20 minutes from Dark Holler"),
         ("The longer, gentler way", "The Kaymoor Trail runs about two miles along the side of the gorge to the same mine.", "Wolf Creek trailhead, on Fayette Station Road"),
         ("Please", "Leave everything where it lies. It is a protected historic site.", "New River Gorge National Park and Preserve")],
 sources=["National Park Service, New River Gorge, \"Kaymoor.\" The Low Moor Iron Company, the 1873 land, 1899 and 1900, the 1925 sale, Kaymoor Two and the bridge.",
          "National Park Service, \"Kaymoor: Living in Kaymoor.\" The three levels, the haulage and its timetable, the houses, the free coal, Bessie Cottrell, the theater and Mr. Ratliff, the Fourth of July.",
          "National Park Service, \"Kaymoor: After the Coal Town\" and \"Coke Production at Kaymoor.\" Moving families out from 1955, the 1958 fire, the last coke in 1933, the final closing in 1965.",
          "National Park Service, \"Visiting Kaymoor.\" The two trails and the 821 steps.",
          "e-WV: The West Virginia Encyclopedia, \"Kaymoor.\" James Kay, and the mine 560 feet above the river. e-WV gives 1962 as the closing; the park's account runs to 1965, and we followed the park."],
 moreh="More from the gorge", more=[("nuttallburg.html", "Henry Ford's Coal Town"), ("gorge.html", "Hell with a River Through It"), ("bridge.html", "The Bridge"), ("layland.html", "Waiting at the Mouth of the Mine")])

nutt = dict(
 file='nuttallburg.html', title="Henry Ford's Coal Town", acc="#8fc0ea", read="4-minute read",
 search="A phone-first story page for a West Virginia museum about Nuttallburg, an abandoned coal town in the New River Gorge: John Nuttall, the English miner who founded it in 1870, Henry Ford's years running the mines in the 1920s, the long coal conveyor he built that still climbs the mountain, the divided town, and visiting today.",
 where="Thirty-five minutes from Dark Holler · the New River Gorge, below Winona",
 hook="Henry Ford could buy a coal town. He couldn't buy the railroad.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A long covered conveyor running down a wooded mountainside to a tall steel building beside railroad tracks.">
    <rect width="800" height="380" fill="#0e1114"/>
    <path d="M0 380 V60 L560 300 V380z" fill="#141a15"/>
    <path d="M40 60 L560 262" stroke="#7d8790" stroke-width="16"/>
    <g stroke="#4d555c" stroke-width="4"><path d="M150 112 V170"/><path d="M260 155 V220"/><path d="M370 198 V270"/><path d="M470 237 V300"/></g>
    <rect x="540" y="200" width="110" height="130" fill="#59626a"/><path d="M530 200 L595 168 L660 200z" fill="#7d8790"/>
    <g fill="#0e1114"><rect x="560" y="226" width="18" height="22"/><rect x="612" y="226" width="18" height="22"/></g>
    <rect x="0" y="330" width="800" height="50" fill="#090a0b"/>
    <path d="M0 348 H800 M0 362 H800" stroke="#4d555c" stroke-width="3"/>
    <rect x="566" y="312" width="70" height="30" fill="#1f2327"/>
  </svg>''',
 quick=["<b>An English miner named John Nuttall started the town in 1870,</b> before the railroad even got here.",
        "<b>Henry Ford ran the mines in the 1920s</b> and built a coal conveyor 1,385 feet long down the mountain.",
        "<b>The conveyor is still there.</b> It is the easiest old coal town in the gorge to walk through."],
 ch=[
  dict(id="nuttall", short="John Nuttall", h="The Man Who Got Here First", body=P(
    "John Nuttall was born in England in 1817. His father died, and John went to work in the mines when he was eleven.",
    "He came to America in 1849 and did well with a mine in Pennsylvania. Around 1870, when he was past fifty, he heard about the coal along the New River. The railroad had not been built yet. He bought land anyway, at about a dollar an acre, and started building.",
    "The Chesapeake and Ohio Railway came through the gorge in 1873. Nuttall was ready. His was the second mine in the whole gorge to ship coal.",
    "By 1893 more than 300 people lived in Nuttallburg, and it had its own post office. John Nuttall died in 1897. His family kept the town going.")),
  dict(id="ford", short="Henry Ford", h="Henry Ford Wants a Coal Mine", body=J(P(
    "Henry Ford wanted to own every step of making a car, from the ore in the ground to the car in the showroom. His steel mills burned coal. So in the 1920s his company took over the mines at Nuttallburg.",
    "He put in new machines and new steel buildings. The biggest thing he built was the conveyor."),
    BIG("1,385 feet of conveyor, straight down the mountain."),
    P("The mine was high on the hillside and the railroad was at the bottom. Ford's conveyor carried the coal down between them. It cost $100,000 and was finished by 1926. It was called a \"button and rope\" conveyor, and it was built to lower the coal gently so the lumps would not break.",
    "Ford is said to have come to see the place himself just once."),
    PH("Photo to come:<br>the conveyor and tipple at Nuttallburg", "Henry Ford's conveyor and the tipple, where coal was sorted and loaded onto trains.", True))),
  dict(id="rail", short="The Railroad", h="The One Thing He Couldn't Buy", body=P(
    "Ford owned the mine, the conveyor and the coal. He did not own the railroad that hauled it away.",
    "He could not control what the railroad charged, and he could not afford to buy it. In 1928, after eight years, he sold out.",
    "Three more owners tried. The post office closed in 1955 and the mines in 1958. The little train depot shut in 1962.")),
  dict(id="two", short="Two Towns", h="Two Towns in One", body=P(
    "Like most coal camps, Nuttallburg was divided. Black families lived on the east side of Short Creek. White families lived on the west.",
    "There were two schools, and neither went past the lower grades. A child who wanted high school had to ride the train or the road out of the gorge to get it.",
    "The park has put up signs where the Black community stood, near the old depot. More of the town's story is on our page about <a href=\"gorge.html\">the gorge towns</a>.")),
  dict(id="today", short="Today", h="What's Left", body=J(P(
    "The Nuttall family held on to the land until 1998, then gave it to the National Park Service.",
    "By then the forest had swallowed the town. The park spent years, and about two million dollars, cutting back the vines and bracing the rusted steel. That work was finished in 2011.",
    "Now you can stand under the tipple and look up the mountain along Ford's conveyor. Coke ovens line the trail. Up the hill are the foundations of the school, the church and the houses."),
    PH("Photo to come:<br>coke ovens along the trail", "Coke ovens beside the Tipple Trail.")))],
 places=[("Easy walk: the Tipple Trail", "A little over half a mile, past the tipple, the bottom of the conveyor and the coke ovens. Give it an hour.", "Nuttallburg, down Keeneys Creek Road from Winona · about 35 minutes from Dark Holler"),
         ("Longer: the Town Loop", "1.3 miles up the hillside to where the school, the church and the houses stood.", "Starts from the same parking area"),
         ("Before you go", "Keeneys Creek Road is steep, narrow and partly gravel, and much of it is one lane. No trailers or big vehicles. There is no drinking water. The railroad tracks are still in use, so stay off them.", "New River Gorge National Park and Preserve")],
 sources=["National Park Service, New River Gorge, \"Nuttallburg.\" John Nuttall and 1870, the railroad in 1873, the second town to ship coal, Henry Ford's eight years and why he sold in 1928, the closing in 1958, the 1998 transfer, the work finished in 2011, the road.",
          "National Park Service, \"Exploring Nuttallburg.\" The trails, the $100,000 \"button and rope\" conveyor, the two sides of Short Creek, the two schools.",
          "Wonderful West Virginia magazine, \"The Nuttallburg Legacy.\" Nuttall's birth in 1817 and early life, the dollar an acre, 300 people in 1893, the 1,385-foot conveyor finished by 1926, the post office and depot closings.",
          "Bob Downing, \"History-rich Nuttallburg tells story of coal mining in New River Gorge\" (Akron Beacon Journal / Pittsburgh Post-Gazette, 2013). Ford's one visit, the new steel buildings, the two million dollars."],
 moreh="More from the gorge", more=[("kaymoor.html", "Kaymoor"), ("gorge.html", "Hell with a River Through It"), ("scrip.html", "Paid in Scrip"), ("hawksnest.html", "Hawks Nest")])

pages = (kaymoor, nutt)
for p in pages:
    open(p['file'], 'w', encoding='utf-8').write(page(p))
    t = open(p['file'], encoding='utf-8').read()
    bad = [h for h in re.findall(r'href="([^"#][^"]*)"', t) if not h.startswith('http') and not os.path.exists(h)]
    print(p['file'], len(t), 'chars; missing links:', bad, '; chapter-intro sentences:', t.count('This chapter'))

s = open('assets/stories.js', encoding='utf-8').read()
assert 'kaymoor.html' not in s
a = '  {file:"gorge.html",'
i = s.index(a); j = s.index('\n', i) + 1
add = ('  {file:"kaymoor.html",       title:"Kaymoor", hook:"821 steps down. The same 821 back up.", room:"woods", kinds:["coal","true"], live:true},\n'
       '  {file:"nuttallburg.html",   title:"Henry Ford\'s Coal Town", hook:"Henry Ford could buy a coal town. He couldn\'t buy the railroad.", room:"woods", kinds:["coal","true"], live:true},\n')
s = s[:j] + add + s[j:]
open('assets/stories.js', 'w', encoding='utf-8').write(s)

g = open('gorge.html', encoding='utf-8').read()
for name, f in (("Nuttallburg", "nuttallburg.html"), ("Kaymoor", "kaymoor.html")):
    k = '<h3>%s</h3>' % name
    print('gorge card', name, g.count(k))
    if g.count(k) == 1:
        g = g.replace(k, '<h3><a href="%s">%s</a></h3>' % (f, name))
open('gorge.html', 'w', encoding='utf-8').write(g)
