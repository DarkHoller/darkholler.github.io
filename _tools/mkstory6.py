# Thurmond story page.
import re, os
src = open('/home/claude/site_tools/mkstory2.py', encoding='utf-8').read()
exec(src[:src.index('mounthope = dict(')])
os.chdir('/home/claude/site')

th = dict(
 file='thurmond.html', title="Thurmond", acc="#e0a43a", read="5-minute read",
 search="A phone-first story page for a West Virginia museum about Thurmond, a railroad boomtown in the New River Gorge: Captain W. D. Thurmond, the strict Baptist who owned it and banned liquor, the saloons and the Dunglen Hotel that set up across the river, the legend of the fourteen-year poker game and what the National Park Service found, the fires that ended it, and the five people who live there now.",
 where="Thirty-five minutes from Dark Holler · the New River Gorge, past Glen Jean",
 hook="The Captain banned sin. Sin moved across the river.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A two-story railroad depot and a row of tall brick storefronts standing right beside the tracks at dusk, with a wooded mountain behind.">
    <rect width="800" height="380" fill="#11131a"/>
    <path d="M0 210 Q200 90 400 150 Q600 80 800 190 V380 H0z" fill="#161c17"/>
    <g fill="#3b2b22"><rect x="430" y="130" width="90" height="170"/><rect x="528" y="110" width="100" height="190"/><rect x="636" y="140" width="90" height="160"/></g>
    <g fill="#e0a43a" opacity=".8"><rect x="448" y="160" width="14" height="22"/><rect x="560" y="140" width="14" height="22"/><rect x="596" y="196" width="14" height="22"/><rect x="664" y="176" width="14" height="22"/></g>
    <rect x="110" y="196" width="230" height="104" fill="#5a4a3a"/><path d="M96 196 L225 150 L354 196z" fill="#2c2520"/>
    <g fill="#11131a"><rect x="136" y="222" width="22" height="34"/><rect x="186" y="222" width="22" height="34"/><rect x="262" y="222" width="22" height="34"/></g>
    <rect x="0" y="300" width="800" height="80" fill="#0a0a0c"/>
    <path d="M0 322 H800 M0 340 H800" stroke="#6b665c" stroke-width="4"/>
    <g stroke="#2f2c27" stroke-width="5"><path d="M40 316 V346"/><path d="M130 316 V346"/><path d="M220 316 V346"/><path d="M310 316 V346"/><path d="M400 316 V346"/><path d="M490 316 V346"/><path d="M580 316 V346"/><path d="M670 316 V346"/><path d="M760 316 V346"/></g>
  </svg>''',
 quick=["<b>Thurmond was a railroad boomtown with no main street.</b> The tracks were the street.",
        "<b>The man who owned it banned liquor.</b> So the saloons and a grand hotel opened just across the river.",
        "<b>People say a poker game ran there for fourteen years.</b> The park has looked hard and cannot find anyone who saw it."],
 ch=[
  dict(id="captain", short="The Captain", h="The Captain", body=P(
    "William Dabney Thurmond came from Virginia and settled near here in the 1840s. In the Civil War he led his own Confederate company, called Thurmond's Rangers. Union soldiers burned his house in 1863.",
    "He came back in the early 1870s and went to work as a surveyor. Money was tight, so the man he worked for paid him in land: 73 acres of steep riverbank on the New River.",
    "It looked like poor pay. Then the railroad came through in 1873, right across his 73 acres.",
    "The Captain was a strict Baptist. He owned nearly every lot in town for as long as he lived, and he would not have drinking or carrying on in it. When Thurmond became a legal town in 1901, selling liquor there was against the law.")),
  dict(id="tracks", short="No Main Street", h="A Town With No Main Street", body=J(P(
    "There was no room for a street. The town was squeezed between the mountain and the river, so the railroad tracks did the job. Storefronts opened right onto them. You stepped out of the bank and looked both ways for a locomotive.",
    "Until 1921 there was no road in at all. Everything and everybody came by train."),
    BIG("Fifteen passenger trains a day. Never more than 500 people."),
    P("Coal from dozens of mines came down the side branches and was made up into trains here. By 1910 Thurmond took in more money than any other station on the whole railroad, and handled more freight than Cincinnati and Richmond put together. Seventy-five thousand passengers came through in a year.",
    "The town itself stayed tiny. It had 315 people in 1910 and 462 at its biggest, in 1930."),
    PH("Photo to come:<br>the storefronts beside the tracks", "Thurmond's business row, built right up against the railroad.", True))),
  dict(id="river", short="Across the River", h="Across the River", body=P(
    "The Captain's rules stopped at the water. On the far bank a coal baron named Thomas McKell saw his chance.",
    "McKell owned the town of Glen Jean, miles away. He had Glen Jean's town limits stretched all the way down to the river, so that his side stayed legally wet. Then he built the Dunglen Hotel there: a hundred rooms, with porches on three sides. People called it Little Monte Carlo. The rough strip around it was called Ballyhack.",
    "So every night a town that sold no liquor emptied across a bridge into one that sold little else. That is where the saying came from, that the only difference between Thurmond and hell was the river running through it.",
    "The story goes that a dead man was pulled out of the river with a pistol, a watch and $80 on him. The town fined him for carrying a weapon, and his own money and watch paid the fine.",
    "There is more about the hotel, and how it burned, on our page about <a href=\"gorge.html\">the gorge towns</a>.")),
  dict(id="poker", short="The Poker Game", h="The Fourteen-Year Poker Game", body=J(P(
    "This is the story everybody knows about Thurmond. A single poker game is supposed to have run at the Dunglen for fourteen years without stopping, with players coming and going and the cards never going cold. You will read that it is in <i>Ripley's Believe It or Not</i> and the Guinness book.",
    "The National Park Service went looking for where that came from."),
    BIG("Nobody wrote it down until 1959."),
    P("That was twenty-nine years after the hotel burned. In that first telling the game lasted fifteen years, not fourteen. Everything written about the Dunglen before then talks about gambling, and plenty of it, but never about one long game.",
    "The Ripley's part shows up later still, in a book from 1992. When the park asked Guinness, Guinness said it had never held such a record.",
    "The gambling was real. A woman who visited around 1920 remembered rooms with red velvet curtains and gambling machines. A man who knew the place said it was"),
    QC("where all the gamblin' went on", "Elmer Johnson, remembering the Dunglen in 1984") if 'QC' in dir() else '',
    P("for about fourteen years. That may be the whole secret. Fourteen years of card games, one after another, turned into one card game fourteen years long.",
    "The park still asks anybody who knows better to come forward."))),
  dict(id="end", short="The End", h="Good Roads and a Bad Name", body=P(
    "The Captain died in 1910. West Virginia went dry in 1914, four years after him, and that finished Ballyhack.",
    "A fire in 1922 took part of the town, and nobody rebuilt it. On a July night in 1930 somebody set fire to the Dunglen, and it burned to the ground. Within a few years both banks were gone.",
    "By then people had cars and the state had built roads, and nobody needed a train to get to town. In the 1950s the railroad gave up steam engines for diesels, which did not need Thurmond's coal, water or repair shops.",
    "A historian named Kyle McCormick summed it up: Thurmond died of good roads and a bad name.")),
  dict(id="now", short="Five People", h="Five People", body=J(P(
    "Thurmond never quite died. It is still a legal town with a mayor and a council. The 2020 census counted five people. In the 2005 town election, six of the seven people living there ran for office.",
    "The National Park Service owns most of it now. The depot was restored in 1995 as a visitor center, open in the warm months. The row of brick storefronts by the tracks is still standing, and the movie <i>Matewan</i> was filmed along it.",
    "It may not all be standing for long. In 2026 the Park Service announced plans to take down about a dozen of the town's old buildings, and the town went to court to stop it. The storefront row was not on the list. That fight was not settled when we wrote this."),
    PH("Photo to come:<br>the Thurmond depot", "The depot at Thurmond.")))],
 places=[("Thurmond", "Park near the depot and walk the storefront row. It is free and always open. The depot visitor center is seasonal, so check with the park first.", "Through Glen Jean on Route 25 · about 35 minutes from Dark Holler. The last few miles are narrow."),
         ("The Dunglen site", "A riverside picnic area now, just before the bridge into town. In fall and winter, look for the concrete footings of the walkway that ran from the train to the hotel.", "On the way in"),
         ("Stay off the tracks", "This is still a working main line. The trains are real and they do not slow down for Thurmond.", "New River Gorge National Park and Preserve")],
 sources=["National Park Service, New River Gorge, \"Thurmond.\" The 73 acres and 1873, the freight and passenger figures, the two banks, cars and diesels, the depot restored in 1995, the mayor and council.",
          "National Park Service, \"Gambling at the Dunglen Hotel.\" The first telling in 1959 (as a fifteen-year game), the 1992 Ripley's claim, Guinness's answer, the red velvet curtains, Elmer Johnson's words.",
          "West Virginia Historical Society Quarterly, article on Thurmond (West Virginia Archives and History). The Captain's life, the surveying wages paid in land, the 1901 liquor ban, McKell stretching Glen Jean's limits, Ballyhack, \"Little Monte Carlo,\" the 1922 fire, the banks leaving.",
          "e-WV: The West Virginia Encyclopedia, \"Thurmond,\" by Ken Sullivan. The strict Baptist, his death in 1910, the population figures, Kyle McCormick's line, <i>Matewan</i>, the 2026 demolition plans and lawsuit.",
          "Society of Architectural Historians, SAH Archipedia, \"Thurmond.\" No road until 1921. West Virginia Public Broadcasting, for the fire on July 22, 1930.",
          "Wikipedia, \"Thurmond, West Virginia.\" Five residents in 2020; the 2005 election. Wikipedia gives 1900 for the town's incorporation; two other accounts give 1901, and we followed those.",
          "The dead man who was fined is told on our sign in the Woods as \"the story goes.\" We have not found a first-hand account of it."],
 moreh="More from the gorge", more=[("gorge.html", "Hell with a River Through It"), ("kaymoor.html", "Kaymoor"), ("nuttallburg.html", "Henry Ford's Coal Town"), ("minewars.html", "The Mine Wars and Blair Mountain")])

open(th['file'], 'w', encoding='utf-8').write(page(th))
t = open(th['file'], encoding='utf-8').read()
print(len(t), 'chars; missing links:', [h for h in re.findall(r'href="([^"#][^"]*)"', t) if not h.startswith('http') and not os.path.exists(h)])

s = open('assets/stories.js', encoding='utf-8').read()
assert 'thurmond.html' not in s
i = s.index('  {file:"kaymoor.html",')
s = s[:i] + '  {file:"thurmond.html",      title:"Thurmond", hook:"The Captain banned sin. Sin moved across the river.", room:"woods", kinds:["true"], live:true},\n' + s[i:]
open('assets/stories.js', 'w', encoding='utf-8').write(s)
g = open('gorge.html', encoding='utf-8').read()
print('gorge card Thurmond:', g.count('<h3>Thurmond</h3>'))
if g.count('<h3>Thurmond</h3>') == 1:
    g = g.replace('<h3>Thurmond</h3>', '<h3><a href="thurmond.html">Thurmond</a></h3>')
    open('gorge.html', 'w', encoding='utf-8').write(g)
for f in ('kaymoor.html', 'nuttallburg.html'):
    k = open(f, encoding='utf-8').read()
    a = '<a href="gorge.html">Hell with a River Through It</a>'
    if k.count(a) == 1 and 'thurmond.html' not in k:
        open(f, 'w', encoding='utf-8').write(k.replace(a, '<a href="thurmond.html">Thurmond</a>' + a))
