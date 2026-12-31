# Builds story pages for the Dark Holler site from the Layland page's head and styles.
import re, html, os
os.chdir('/home/claude/site')
base = open('layland.html', encoding='utf-8').read()
head = base[:base.index('<body>') + 6]
css = ''.join(re.findall(r'<style>.*?</style>\n?', base[base.index('<body>'):], flags=re.S))
PHCSS = '''<style>
.ph{margin:20px 0}
.ph .box{aspect-ratio:3/2;border:2px dashed #5d574f;border-radius:10px;background:var(--panel);display:flex;align-items:center;justify-content:center;text-align:center;padding:16px;font-size:14px;color:var(--soft)}
.ph .box.wide{aspect-ratio:16/9}
.ph img,.ph video{display:block;width:100%;height:auto;border-radius:10px}
.ph figcaption{font-size:13px;color:var(--soft);margin-top:8px}
.ask{background:var(--panel);border:1px solid var(--acc);border-radius:10px;padding:16px 18px;margin:18px 0}
.ask p{margin:0 0 8px}.ask p:last-child{margin:0}
</style>
'''

def page(p):
    h = head
    h = re.sub(r'<title>.*?</title>', lambda m: '<title>%s</title>' % p['title'], h, count=1)
    h = re.sub(r'(<meta name="claude:search" content=")[^"]*(")', lambda m: m.group(1) + html.escape(p['search'], quote=True) + m.group(2), h, count=1)
    h = h.replace('--acc:#8fc0ea', '--acc:' + p['acc'])
    h = re.sub(r'/\* Dark Holler story pages:.*?\*/', lambda m: '/* Dark Holler story page. First draft, Dec 31 2026, written from the sources listed at the bottom. Same parts and classes as the other story pages. */', h, count=1, flags=re.S)
    jump = ''.join('<a href="#%s">%d · %s</a>' % (c['id'], n + 1, c['short']) for n, c in enumerate(p['ch']))
    chs = ''.join('  <section class="ch" id="%s">\n    <h2><span>Chapter %d</span>%s</h2>\n%s\n  </section>\n' % (c['id'], n + 1, c['h'], c['body']) for n, c in enumerate(p['ch']))
    places = ''.join('    <div class="place"><h3>%s</h3><p>%s</p><p class="m">%s</p></div>\n' % x for x in p['places'])
    src = ''.join('      <li>%s</li>\n' % x for x in p['sources'])
    more = ''.join('<a href="%s">%s</a>' % x for x in p['more'])
    quick = ''.join('      <li>%s</li>\n' % x for x in p['quick'])
    return (h + '\n\n' + css + PHCSS + '''
<header class="top"><div class="wrap">
  <a class="logo" href="index.html">Dark Holler</a>
  <nav><a href="#visit">Visit</a><a href="stories.html">All stories</a></nav>
</div></header>

<section class="hero" aria-label="Illustration">
  ''' + p['svg'] + '''
  <span class="ill">Placeholder · your art goes here</span>
</section>
<div class="wrap head">
  <p class="where">''' + p['where'] + '''</p>
  <h1>''' + p['title'] + '''</h1>
  <p class="hook">''' + p['hook'] + '''</p>
  <span class="tag">''' + p['read'] + '''</span>
</div>

<div class="wrap">
  <div class="quick">
    <h2>The 30-second version</h2>
    <ul>
''' + quick + '''    </ul>
  </div>
  <nav class="jump" aria-label="Chapters">
    ''' + jump + '''
  </nav>
</div>

<main class="wrap">
''' + chs + '''</main>

<section class="wrap sec" id="visit">
  <h2>Go see it</h2>
  <div class="cards">
''' + places + '''  </div>
</section>

<section class="wrap sec">
  <details class="src"><summary>Sources</summary>
    <ol>
''' + src + '''    </ol>
  </details>
</section>

<section class="wrap sec" id="stories">
  <h2>''' + p['moreh'] + '''</h2>
  <div class="more">''' + more + '''</div>
  <footer><b>Dark Holler</b><br>705 Main Street, Oak Hill, West Virginia<br>There's always more to the story.</footer>
</section>

<script src="assets/stories.js"></script>
<script src="assets/links.js"></script>
</body>
</html>
''')

P = lambda *a: '\n'.join('    <p>%s</p>' % x for x in a)
BIG = lambda x: '    <p class="big">%s</p>' % x
QC = lambda q, c: '    <figure class="qc"><blockquote>%s</blockquote><cite>%s</cite></figure>' % (q, c)
PH = lambda t, c, wide=False: '    <figure class="ph"><div class="box%s">%s</div><figcaption>%s</figcaption></figure>' % (' wide' if wide else '', t, c)
J = lambda *a: '\n'.join(a)

mounthope = dict(
 file='mount-hope.html', title="The Town That Burned in a Morning", acc="#f2805f", read="5-minute read",
 search="A phone-first story page for a West Virginia museum about the fire that destroyed Mount Hope, Fayette County, on March 24, 1910: where it started, the dynamite that spread it, what was left by noon, how the newspapers disagreed on the numbers, the tents on the hill that night, and the stone town that was built on the ashes.",
 where="Ten minutes from Dark Holler · Mount Hope, March 24, 1910",
 hook="By noon there were chimneys and not much else.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A row of bare brick chimneys standing in a field of ash under a smoky orange sky.">
    <rect width="800" height="380" fill="#1a0f0b"/>
    <rect width="800" height="250" fill="#2a130c"/>
    <ellipse cx="400" cy="250" rx="520" ry="120" fill="#5a2412" opacity=".55"/>
    <path d="M0 268 H800 V380 H0z" fill="#0b0908"/>
    <g fill="#0b0908">
      <rect x="90" y="150" width="26" height="124"/><rect x="84" y="144" width="38" height="10"/>
      <rect x="210" y="176" width="22" height="98"/><rect x="205" y="170" width="32" height="9"/>
      <rect x="330" y="132" width="28" height="142"/><rect x="323" y="126" width="42" height="10"/>
      <rect x="455" y="188" width="20" height="86"/><rect x="450" y="182" width="30" height="9"/>
      <rect x="560" y="158" width="26" height="116"/><rect x="554" y="152" width="38" height="10"/>
      <rect x="680" y="196" width="20" height="78"/><rect x="675" y="190" width="30" height="9"/>
    </g>
    <path d="M343 124 q-18 -30 6 -52 q-26 -26 2 -52" stroke="#3a2a24" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>
    <path d="M573 150 q-14 -26 6 -44 q-20 -22 4 -44" stroke="#3a2a24" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/>
  </svg>''',
 quick=["<b>On the morning of March 24, 1910,</b> a fire started on Main Street in Mount Hope. The town was built of wood.",
        "<b>By noon it was gone:</b> the bank, the hotel, the high school, the church, and nearly every store and house.",
        "<b>Nobody died.</b> The town was rebuilt in brick and stone, and that is the downtown standing today."],
 ch=[
  dict(id="start", short="Half Past Seven", h="Half Past Seven", body=J(P(
    "It was a Thursday. About 7:30 in the morning, fire broke out in a saloon in the most crowded part of Main Street. One newspaper put the start upstairs in a Greek restaurant instead. Nobody ever printed a cause.",
    "Mount Hope was a wooden town, and the fire went through it building by building. People dragged their furniture into the street to save it. The furniture caught, and carried the fire across to the other side.",
    "The fire department's hose burned up early. The water tank on the hill ran dry within the hour. Engines came from Macdonald, Glen Jean and Kilsyth, and the coal companies shut their mines and sent the men to help."),
    BIG("None of it was enough."))),
  dict(id="dynamite", short="The Dynamite", h="The Dynamite", body=J(P(
    "With the water gone, the crews tried to blow a gap in the fire's path. They dynamited a feed store, a house and a saloon.",
    "For a little while it looked as if half the town might be saved. Then the wind shifted and carried the fire around the gap.",
    "The blasts made it worse. They threw burning pieces through the air. One landed half a mile away in Macdonald and set a doctor's lawn on fire. At the hardware store, the gasoline went up."),
    QC("The dynamite threw fire all over the place.", "Walter Cheek, who was a 14-year-old miner that morning, remembering it at 90"))),
  dict(id="noon", short="By Noon", h="What Was Left by Noon", body=J(P(
    "The bank burned. So did the Methodist church, the opera house, the post office, the bowling alleys, both drugstores and the bakery. The high school was new. One paper said it fell within moments of the flames reaching it.",
    "A man from Beckley had just bought the hotel for $14,000. It was insured for half that.",
    "Pianos, beds and sewing machines sat along the road for miles, with nobody watching them. The saloons had carried their stock into the street, and people helped themselves. There was stealing, and there were arrests. A justice of the peace set up court in the town hall at Macdonald."),
    BIG("And nobody died."),
    P("Two men, Robert Welsh and John Vires, carried the three little daughters of Ben Hurvitz out of their burning house. The girls were two, six and eight."),
    PH("Photo to come:<br>Mount Hope after the fire, 1910", "West Virginia History OnView has photographs of the ruins, with the brick chimneys left standing.", True))),
  dict(id="count", short="How Many?", h="How Many? Nobody Agreed", body=P(
    "Four newspapers covered the fire that week, and no two of them printed the same numbers.",
    "The homeless were counted at 300, at nearly 500, at about 1,000, and at 2,500 to 3,000. The loss was $350,000 in two papers and $500,000 in two others. Five houses were left standing, or six.",
    "The marker in town today says 40 businesses and 150 homes burned, and 1,000 people were left without a roof.",
    "What they all agreed on was that the town was gone.")),
  dict(id="night", short="That Night", h="That Night", body=P(
    "Families spent the day in the houses of Macdonald, the next camp over. The skating rink had not burned, and people sheltered there too.",
    "Samuel Dixon, who ran the New River Company, paid to wire Charleston for tents and food. The tents came in on the evening train and went up on the hill behind what had been the town. One paper reported that nobody spent a night without shelter.",
    "The bank's president and cashier had emptied the vault while the fire was coming and carried the money to the coal company's offices. The bank opened for business there after missing one day.",
    "Two days later, a thin blue haze hung over Charleston, fifty miles away. A judge said it was Mount Hope.")),
  dict(id="stone", short="Stone", h="Stone", body=P(
    "Before the ashes were cold, the men who had lost the most were talking about the phoenix, the bird that rises out of its own fire.",
    "Within a week there were contracts for new buildings and sewers, and big orders in for brick, lime and cement. The bank started a new fireproof building on its old lot. The block at the head of Main Street was rebuilt in stone on purpose.",
    "That is the downtown you see in Mount Hope now. Nearly every brick and stone building on Main Street went up in the few years after the fire. The whole district is on the National Register of Historic Places."))],
 places=[("Main Street, Mount Hope", "Walk the rebuilt downtown: the stone block at the head of the street, the old bank, and the office building the New River Company ran its mines from. Markers along the street tell the town's story, the fire included.", "About 10 minutes south of Dark Holler"),
         ("Beckley Exhibition Coal Mine", "Fifteen minutes farther on. Ride into a real mine with a retired miner as your guide.", "Beckley · open in the warm months")],
 sources=["<i>The Fayette Journal</i>, special edition, March 24, 1910, \"Mt. Hope Swept by Flames,\" reprinted by West Virginia Archives and History. The saloon, the furniture in the street, the water tank, the list of what burned and what was spared, the Hurvitz girls, the tents on train No. 6, the stealing and arrests.",
          "<i>The Messenger</i> (Beckley), March 25, 1910, \"Mt. Hope In Ruins,\" same archive. The Greek restaurant, the burned hose, the saloon stock in the street, 2,500 to 3,000 homeless.",
          "<i>Raleigh Register</i>, March 31, 1910, \"Mt. Hope Destroyed By Fire,\" same archive. The wind, the engines from neighboring camps, the three buildings dynamited, the skating rink, about 1,000 homeless.",
          "<i>Raleigh Herald</i>, March 31, 1910, \"Mount Hope Disastrous Fire,\" same archive. The bank's vault, Samuel Dixon, the court at Macdonald, the haze over Charleston, the phoenix, the orders for brick.",
          "LOOTPRESS, \"Fires caused greatest loss of property and livestock.\" Walter Cheek's memory of the dynamite.",
          "Historical Marker Database, \"Mount Hope Early Town History\" marker: 40 businesses, 150 homes, the new high school, 1,000 homeless.",
          "Clio, \"Main Street Buildings: Garrett &amp; McNabb Block\"; SAH Archipedia, \"Mount Hope\"; National Register nomination, Mount Hope Historic District (listed 2007). The rebuilding in stone and brick.",
          "West Virginia History OnView (WVU Libraries), \"Aftermath of Fire, Mount Hope, W. Va.\" The chimneys left standing."],
 moreh="More true stories nearby", more=[("612.html", "The Hole on 612"), ("whipple.html", "The Whipple Company Store"), ("layland.html", "Waiting at the Mouth of the Mine")])

fay = dict(
 file='fayetteville.html', title="Two Houses on Maple Avenue", acc="#bda6e6", read="3-minute read",
 search="A phone-first story page for a West Virginia museum about two old houses a short walk apart on Maple Avenue in Fayetteville: the 1902 Morris Harvey House, now an inn, and the Gaines Estate, a 1920s mansion that burned in 2008 and was restored. Both have a haunted reputation; the page says plainly what is on record and asks readers for the ghost stories.",
 where="Fifteen minutes from Dark Holler · Fayetteville",
 hook="Everybody says they're haunted. We're still collecting the stories.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Two tall old houses side by side at night. One upstairs window in each is lit.">
    <rect width="800" height="380" fill="#0d0c12"/>
    <circle cx="660" cy="70" r="28" fill="#cfcabd" opacity=".85"/>
    <path d="M0 300 H800 V380 H0z" fill="#08070a"/>
    <g fill="#14121a">
      <path d="M110 300 V150 L200 80 L290 150 V300z"/><rect x="232" y="96" width="18" height="46"/>
      <path d="M290 300 V190 H340 V300z"/>
      <path d="M470 300 V170 H690 V300z"/><path d="M455 172 L580 104 L705 172z"/><rect x="640" y="112" width="18" height="44"/>
    </g>
    <rect x="186" y="170" width="28" height="38" fill="#e0b35a"/>
    <rect x="566" y="200" width="28" height="36" fill="#e0b35a"/>
    <g fill="#08070a"><rect x="140" y="230" width="24" height="34"/><rect x="236" y="230" width="24" height="34"/><rect x="500" y="200" width="24" height="34"/><rect x="636" y="200" width="24" height="34"/><rect x="186" y="250" width="28" height="50"/><rect x="566" y="252" width="28" height="48"/></g>
  </svg>''',
 quick=["<b>The Morris Harvey House</b> was built in 1902 for one of the richest men in Fayette County. It is an inn now.",
        "<b>The Gaines Estate,</b> a few doors down, is a 1920s mansion that burned in 2008 and was brought back. Ghost hunters have spent the night there.",
        "<b>Both have a haunted reputation.</b> We haven't found the ghost stories written down, so we're asking you."],
 ch=[
  dict(id="harvey", short="The Harvey House", h="The House Morris Harvey Built", body=J(P(
    "Morris Harvey was born in 1821 and got rich on land. He bought ground along the New River before the railroad came. When the railroad needed a way through the gorge to haul coal east, his land was the only cheap way to go.",
    "He put the money into banks and a gold and silver mining company. He also paid off the debts of a struggling seminary in Barboursville, which renamed itself Morris Harvey College to thank him. It is the University of Charleston today.",
    "In 1902 a builder named R. H. Dickinson finished this house for Morris and his wife, Rosa: three stories, fourteen rooms and seven oak fireplaces. It was one of the first houses in town with running water. Rain ran off the roof into an 800-gallon copper tank upstairs, and from there to the taps. The tank is still in the house.",
    "Morris Harvey died in 1908. The family kept the house until 1931. For the next twenty-two years it was the Methodist parsonage, the preacher's house. In 1993 new owners restored it and opened it as a bed and breakfast."),
    PH("Photo to come:<br>the Morris Harvey House", "201 West Maple Avenue, Fayetteville."))),
  dict(id="gaines", short="The Gaines Estate", h="The Mansion That Burned", body=J(P(
    "A short walk down Maple Avenue is the Gaines Estate. It was built in the 1920s, and for years it was the grandest house in Fayetteville.",
    "In 2008 a fire badly damaged it. It sat hurt for years. The restoration was finished in 2020, and the house reopened for weddings, dinners and music.",
    "It has also opened its doors to ghost hunters. During Fayetteville's Cryptid Weekend, the estate held what it called its very first paranormal investigation, and a ghost tour company has run a ghost hunt there."),
    PH("Photo to come:<br>the Gaines Estate", "225 West Maple Avenue, Fayetteville."))),
  dict(id="ghosts", short="The Ghosts", h="So Who Haunts Them?", body=J(P(
    "Here is the honest answer: we don't know yet.",
    "People in town will tell you the Harvey house is haunted. Neither house's own history mentions a ghost, and we have not found the stories in any book or newspaper. That doesn't mean they aren't told. It means nobody has written them down where we could find them.",
    "A rich man's house that became a preacher's house. A mansion that burned and came back. Houses like these collect stories."),
    '    <div class="ask"><p><b>Do you know one?</b></p><p>If you have stayed in either house, worked in one, or grew up hearing what walks the halls, <a href="tell-us.html">tell us</a>. We will add what we learn to this page, and say who told us if you want us to.</p></div>'))],
 places=[("The Morris Harvey House", "Now the Morris Harvey House Inn, with a small speakeasy named for Rosa on the first floor. It is a working inn, so please admire it from the street unless you are a guest.", "201 West Maple Avenue, Fayetteville · about 15 minutes from Dark Holler"),
         ("The Gaines Estate", "A restaurant, bar and event house. Check whether it is open to the public the day you come.", "225 West Maple Avenue, Fayetteville"),
         ("While you are in town", "Fayetteville's courthouse square is two blocks away, and the New River Gorge Bridge is five minutes up the road.", "Fayetteville")],
 sources=["Clio, \"The Morris Harvey House.\" Morris Harvey's dates, his land along the New River, the banks and the mining company, the college, the house's later owners.",
          "The Morris Harvey House's own history page. R. H. Dickinson, 1902, Morris and Rosa Harvey, fourteen rooms, seven fireplaces, the 800-gallon copper tank, the parsonage years, 1993.",
          "SAH Archipedia, \"Morris Harvey House\"; Historical Marker Database, \"Morris Harvey House\" (National Register plaque, 1902).",
          "New River Gorge Convention and Visitors Bureau, \"The Gaines Estate.\" A 1920s mansion, long the most prominent house in town, badly damaged by fire in 2008, restored.",
          "WOAY, \"Wednesdays at the Gaines\" (December 6, 2022). Restored in 2020; the address; what it is used for.",
          "Visit Fayetteville WV, events listing for Cryptid Weekend: a paranormal investigation and a ghost hunt with Appalachian Ghost Tours, both at the Gaines Estate.",
          "The haunted reputation of the Harvey house is local word of mouth. We have no written source for it."],
 moreh="More ghosts and haints", more=[("ghost.html", "The Greenbrier Ghost"), ("sodder.html", "The Sodder Children"), ("headless.html", "The Headless Man")])

for p in (mounthope, fay):
    open(p['file'], 'w', encoding='utf-8').write(page(p))
    t = open(p['file'], encoding='utf-8').read()
    bad = [h for h in re.findall(r'href="([^"#][^"]*)"', t) if not h.startswith('http') and not os.path.exists(h)]
    print(p['file'], len(t), 'chars; missing links:', bad)

s = open('assets/stories.js', encoding='utf-8').read()
a = '  {file:"hank.html",'
assert s.count(a) == 1 and 'mount-hope.html' not in s
s = s.replace(a, a.replace('hank.html",', 'PLACEHOLDER'), 1) if False else s
add = ('  {file:"mount-hope.html",   title:"The Town That Burned in a Morning", hook:"By noon there were chimneys and not much else.", room:"", label:"Mount Hope", kinds:["true"], live:true},\n'
       '  {file:"fayetteville.html", title:"Two Houses on Maple Avenue", hook:"Everybody says they\'re haunted. We\'re still collecting the stories.", room:"", label:"Fayetteville", kinds:["ghosts","true"], live:true},\n')
i = s.index(a); j = s.index('\n', i) + 1
s = s[:j] + add + s[j:]
open('assets/stories.js', 'w', encoding='utf-8').write(s)
print('story list updated')
