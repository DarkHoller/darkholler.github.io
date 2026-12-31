# Pence Springs story page.
import re, os
src = open('/home/claude/site_tools/mkstory2.py', encoding='utf-8').read()
exec(src[:src.index('mounthope = dict(')])
os.chdir('/home/claude/site')

ps = dict(
 file='pence-springs.html', title="The Hotel That Became a Prison", acc="#bda6e6", read="4-minute read",
 search="A phone-first story page for a West Virginia museum about the Pence Springs Hotel in Summers County: the sulfur spring and its prize-winning bottled water, the grand brick hotel of 1918, its years as the West Virginia State Prison for Women from 1947 into the 1980s, its later lives as an inn and a girls' school, and the ghost stories told about it.",
 where="About an hour from Dark Holler · Pence Springs, Summers County",
 hook="In 1947 the guests stopped checking out.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A long three-story brick hotel with white columns on a hill at dusk. Every window has bars.">
    <rect width="800" height="380" fill="#12111a"/>
    <path d="M0 300 Q400 220 800 300 V380 H0z" fill="#17201a"/>
    <rect x="150" y="120" width="500" height="170" fill="#5b3a30"/><rect x="140" y="108" width="520" height="14" fill="#2a2030"/>
    <g fill="#d9d2c0"><rect x="330" y="150" width="10" height="140"/><rect x="376" y="150" width="10" height="140"/><rect x="422" y="150" width="10" height="140"/><rect x="468" y="150" width="10" height="140"/></g><path d="M316 150 L405 112 L494 150z" fill="#d9d2c0"/>
    <g fill="#12111a"><rect x="176" y="140" width="26" height="34"/><rect x="228" y="140" width="26" height="34"/><rect x="280" y="140" width="26" height="34"/><rect x="520" y="140" width="26" height="34"/><rect x="572" y="140" width="26" height="34"/><rect x="176" y="196" width="26" height="34"/><rect x="228" y="196" width="26" height="34"/><rect x="280" y="196" width="26" height="34"/><rect x="520" y="196" width="26" height="34"/><rect x="572" y="196" width="26" height="34"/><rect x="606" y="140" width="26" height="34"/><rect x="606" y="196" width="26" height="34"/></g>
    <rect x="228" y="140" width="26" height="34" fill="#bda6e6" opacity=".7"/>
    <g stroke="#8d8799" stroke-width="2"><path d="M184 140 V174 M193 140 V174 M236 140 V174 M245 140 V174 M288 140 V174 M297 140 V174 M528 140 V174 M537 140 V174 M580 140 V174 M589 140 V174 M614 140 V174 M623 140 V174"/></g>
  </svg>''',
 quick=["<b>People came to Pence Springs for the water.</b> It smelled like rotten eggs and won a medal at the 1904 World's Fair.",
        "<b>A grand brick hotel went up in 1918.</b> It closed in the Depression.",
        "<b>In 1947 the state turned it into the prison for women.</b> People say some of them never left."],
 ch=[
  dict(id="water", short="The Water", h="Water That Smelled Like Rotten Eggs", body=P(
    "Long before there was a hotel, there was a spring. Buffalo came to drink from it, and the people who hunted them came too.",
    "The water is full of sulfur, which gives it the smell and taste of rotten eggs. In the 1800s people believed water like that could cure you, and they traveled a long way to drink it. A wooden hotel was built for them in 1872. When the railroad came down the Greenbrier River a few years later, it put a station right across from the spring.",
    "Andrew Pence bought the spring in 1878. He built the place up, bottled the water and shipped it out. At the St. Louis World's Fair in 1904, Pence Springs water took a silver medal.",
    "A plant at the spring bottled ginger ale, too.")),
  dict(id="hotel", short="The Grand Hotel", h="The Grand Hotel", body=J(P(
    "In 1918 the Pence family built a big brick hotel on the hill above the spring. It is the building still standing there today: three stories, with white columns across the front.",
    "West Virginia had gone dry in 1914. It is said the hotel did well anyway, with people who did not plan to drink only the spring water.",
    "It did not last. The hotel shut down around 1930, in the hard years of the Depression. A girls' finishing school used it for a while. Then it sat empty."),
    PH("Photo to come:<br>the Pence Springs Hotel from the road", "The Pence Springs Hotel, built in 1918.", True))),
  dict(id="prison", short="Two Busloads", h="Two Busloads From Moundsville", body=J(P(
    "Until 1947, West Virginia kept its women prisoners inside the men's penitentiary at Moundsville. The legislature set aside $45,000 to buy the empty hotel at Pence Springs and make it a prison just for women.",
    "When it was ready, two busloads of women and guards set out from Moundsville. It is a long way. One of the buses turned over on the trip, and everybody had to crowd into the other."),
    BIG("The ballroom became the dining room. The casino became a cannery."),
    P("The windows got bars. A round hole with a flap over it was cut in every guest-room door, so a guard could look in. The lobby was the recreation room. The garage was a milking barn.",
    "The women wore bright blue jumpers and white blouses. They farmed, cooked, sewed, cleaned and went to class. They were between 22 and 50 years old. Most were there for stealing. The next most common crime was murder, often of a husband. The third was forgery.",
    "It was a small prison, with about 44 women at a time."))),
  dict(id="after", short="After", h="Hotel Again, Then School Again", body=P(
    "The prison closed in the mid-1980s, and the women were sent to the federal prison at Alderson, a few miles up the road.",
    "A man named Ashby Berkley bought the place in 1986, fixed it up, and opened it as a hotel again. People could now pay to sleep in what had been a cell.",
    "After that it became the Greenbrier Academy for Girls, a boarding school, which opened in 2007 and closed in 2023.",
    "So far the building has been a hotel, a school, a prison, a hotel and a school. As we write this it is empty and for sale. The third floor is said to look the way the prison left it.")),
  dict(id="ghosts", short="The Ghosts", h="Who's Still There", body=J(P(
    "The stories told about the hotel come from both of its lives.",
    "From the hotel years: voices on the sun porch and in the music room when nobody is there, and figures in the kind of evening clothes people wore a hundred years ago.",
    "From the prison years: the third floor, where the solitary cells were. The doors there are said to slam shut between two and three in the morning. Lights go on and off by themselves. In the dining room, people have found the furniture moved.",
    "People who worked there had a name for whoever it is. They called him George."),
    '<div class="ask"><p><b>Did you work there, or stay there?</b></p><p>These stories were collected by the West Virginia ghost researcher Theresa Racer. If you have one of your own, <a href="tell-us.html">tell us</a>.</p></div>'))],
 places=[("Look from the road", "The hotel is private property and is not open to visitors. You can see it on its hill from Route 3. Please do not go up the drive.", "Route 3 at Pence Springs, twelve miles east of Hinton · about an hour from Dark Holler"),
         ("Make a day of it", "The <a href=\"ghost.html\">Greenbrier Ghost</a> country and Lewisburg are farther up the same river.", "Summers and Greenbrier counties")],
 sources=["e-WV: The West Virginia Encyclopedia, \"Pence Springs.\" The spring and the buffalo, the 1872 hotel, the railroad station, Andrew Pence in 1878, the 1904 medal, the ginger ale, the 1918 brick hotel, Ashby Berkley, the Greenbrier Academy.",
          "e-WV, \"West Virginia Prison for Women,\" by Maureen F. Crockett. The $45,000, Moundsville, the two buses, the uniforms and work, the bars and door holes, what each room became, the ages and crimes, Alderson.",
          "Society of Architectural Historians, SAH Archipedia, \"Pence Springs Hotel.\" The building and its dates.",
          "A newspaper feature on the hotel's reopening (via ProQuest): the average of 44 inmates, and the Prohibition years. Real-estate listings from 2025 and 2026: the academy's dates, the sale, and the third floor.",
          "Theresa Racer, <i>Theresa's Haunted History of the Tri-State</i>, \"Pence Springs Grand Hotel\" (2012), and readers' comments there, for the ghost stories and the name George.",
          "Where accounts disagree: the prison's closing is given as 1983 and as 1985, so we say the mid-1980s. Andrew Pence's purchase is given as 1878 and as 1893; we followed the encyclopedia. The first hotel's closing is given as 1929 and as \"the 1930s.\""],
 moreh="More haunted places", more=[("glen-ferris.html", "The Colonel of Glen Ferris"), ("asylum.html", "The Lunatic Asylum"), ("ghost.html", "The Greenbrier Ghost"), ("fayetteville.html", "Two Houses on Maple Avenue")])

open(ps['file'], 'w', encoding='utf-8').write(page(ps))
t = open(ps['file'], encoding='utf-8').read()
print(len(t), 'chars; missing links:', [h for h in re.findall(r'href="([^"#][^"]*)"', t) if not h.startswith('http') and not os.path.exists(h)])
s = open('assets/stories.js', encoding='utf-8').read()
assert 'pence-springs.html' not in s
a = '  {file:"beckley-mine.html",'
i = s.index(a); j = s.index('\n', i) + 1
s = s[:j] + '  {file:"pence-springs.html", title:"The Hotel That Became a Prison", hook:"In 1947 the guests stopped checking out.", room:"", label:"Pence Springs", kinds:["ghosts","true"], live:true},\n' + s[j:]
open('assets/stories.js', 'w', encoding='utf-8').write(s)
