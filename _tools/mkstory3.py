# Four more story pages: the Bridge, Glen Ferris Inn, the Mystery Hole, Beckley Exhibition Coal Mine.
import re, os
src = open('/home/claude/site_tools/mkstory2.py', encoding='utf-8').read()
exec(src[:src.index('mounthope = dict(')])   # reuse page(), P, BIG, QC, PH, J and the shared styles
os.chdir('/home/claude/site')

bridge = dict(
 file='bridge.html', title="The Bridge", acc="#e0a43a", read="4-minute read",
 search="A phone-first story page for a West Virginia museum about the New River Gorge Bridge near Fayetteville: how it was built across the gorge between 1974 and 1977, its size, the one worker who died, the first man to parachute off it in 1979, and Bridge Day, the one day a year when jumping off it is legal.",
 where="Fifteen minutes from Dark Holler · the New River Gorge, opened 1977",
 hook="One day a year, people jump off it on purpose.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A long steel arch bridge high across a dark gorge at dusk, with one tiny parachute dropping below it.">
    <rect width="800" height="380" fill="#10131a"/>
    <path d="M0 150 L150 120 L250 380 H0z" fill="#0a0c10"/><path d="M800 150 L650 120 L550 380 H800z" fill="#0a0c10"/>
    <path d="M150 380 Q400 300 650 380z" fill="#1b2a33"/>
    <rect x="0" y="118" width="800" height="9" fill="#7a4a2a"/>
    <path d="M170 250 Q400 60 630 250" fill="none" stroke="#7a4a2a" stroke-width="9"/>
    <g stroke="#7a4a2a" stroke-width="3"><path d="M230 127 V196"/><path d="M290 127 V160"/><path d="M350 127 V138"/><path d="M450 127 V138"/><path d="M510 127 V160"/><path d="M570 127 V196"/></g>
    <path d="M430 196 q14 -16 28 0z" fill="#e0a43a"/><path d="M432 196 L444 214 L456 196" fill="none" stroke="#e0a43a" stroke-width="1.2"/>
  </svg>''',
 quick=["<b>The bridge is 876 feet above the New River.</b> When it opened in 1977 it was the longest steel arch in the world.",
        "<b>In 1979 a man parachuted off it.</b> The next year the county made a festival of it.",
        "<b>Bridge Day is the third Saturday of October.</b> It is the only day jumping is legal here, and people have died doing it."],
 ch=[
  dict(id="build", short="Building It", h="Building It", body=J(P(
    "The state awarded the job in June 1973. It was the most expensive single project its highway department had ever taken on: $37 million.",
    "The gorge was too deep and too wide for scaffolding. So towers 330 feet tall went up on each rim, with cables strung between them strong enough to carry 50 tons of steel out over the river. A helicopter flew the first line across.",
    "The arch was built out from both sides at once, hanging in the air, until the two halves met in the middle. They topped it out in May 1976. The road opened on October 22, 1977."),
    PH("Photo to come:<br>the bridge from the overlook", "The New River Gorge Bridge.", True))),
  dict(id="numbers", short="The Numbers", h="The Numbers", body=J(P(
    "It is 3,030 feet long. The arch alone spans 1,700 feet. The road is 876 feet above the water, which is 325 feet taller than the Washington Monument.",
    "It weighs more than 88 million pounds. From 1977 until 2003 it was the longest steel arch in the world. A bridge in Shanghai took the title."),
    BIG("The rust is on purpose."),
    P("The bridge is made of a steel that weathers to a brown crust and then stops. The crust protects it. Nobody has to paint it, which the state figured would save about a million dollars every time."))),
  dict(id="one", short="One Man", h="The Insurance Company Expected Six", body=P(
    "Before work started, an insurance policy on the job figured six men would die building it.",
    "One did. A piece of steel fell and killed a worker.",
    "For a job done hundreds of feet in the air in the 1970s, that was counted as lucky. It was still one man who did not come home.")),
  dict(id="first", short="The First Jump", h="The First Jump", body=P(
    "The first person known to parachute off the bridge was Burton Ervin, a coal-mine foreman from Cowen and an Army veteran. He did it in August 1979, less than two years after the bridge opened. One account says he went at 10:20 at night, with more than 200 people watching.",
    "He has been called the father of Bridge Day.")),
  dict(id="day", short="Bridge Day", h="Bridge Day", body=P(
    "The first official Bridge Day was in 1980. Two parachutists jumped out of an airplane and landed on the bridge. Three more joined them, and then all five jumped off it into the gorge. About 40,000 people came to watch.",
    "It has been held on the third Saturday of October ever since. The road closes to cars and people walk the span. Hundreds of jumpers go off the side, one after another, all day. Crowd counts run from 100,000 to a quarter of a million, depending on who is counting.",
    "Rappellers have come down ropes from the underside since 1981. For a while there were bungee jumpers too. In 1992 one of them fell 823 feet on a cord and stopped about 40 feet above the river. That same year somebody dropped a truck off the bridge on a bungee for a television commercial. Bungee was banned in 1994, because reeling people back up took too long.",
    "Bridge Day has been called off three times: in 2001, after September 11, and in 2020 and 2021, for the pandemic.")),
  dict(id="cost", short="The Cost", h="It Is Not Safe", body=P(
    "Three jumpers have died at Bridge Day.",
    "In 1983, a man from Alabama made a good jump and landed in the river. The current caught his gear and he drowned. The only rescue boat was busy with other jumpers.",
    "In 1987, a man's main parachute failed and he could not open his reserve in time.",
    "In 2006, Brian Schubert did not get his parachute open in time. Forty years earlier he had been one of the first men ever to parachute off El Capitan in Yosemite. He was one of the people who invented the sport."))],
 places=[("Canyon Rim Visitor Center", "The National Park Service overlook on the north side of the bridge. A boardwalk and stairs go down to the best view of the arch.", "US 19, just north of the bridge · about 15 minutes from Dark Holler"),
         ("Under the bridge", "One company, Bridge Walk, takes visitors across on the maintenance catwalk beneath the road. The tour takes about three hours.", "Book ahead"),
         ("Bridge Day", "The third Saturday of October. Come early and expect to walk.", "Once a year")],
 sources=["West Virginia Department of Transportation, \"New River Gorge Bridge.\" The contract, the cost, the designer and builder, the towers and cableways, the dates, every measurement, the steel, the insurance projection and the one death, the crowd and jumper counts.",
          "National Park Service, New River Gorge, \"New River Gorge Bridge\" and \"Bridge Day.\" The 1980 jump from the airplane onto the bridge; the third Saturday of October; Bridge Walk.",
          "Wikipedia, \"Bridge Day\" and \"New River Gorge Bridge.\" Burton Ervin (the two articles give different days in August 1979), the 1980 crowd, rappelling, the bungee years, the three deaths, the cancellations.",
          "Atlas Obscura, \"New River Gorge Bridge.\""],
 moreh="More from the gorge", more=[("gorge.html", "Ghost Towns of the Gorge"), ("hawksnest.html", "Hawks Nest"), ("fayetteville.html", "Two Houses on Maple Avenue")])

glen = dict(
 file='glen-ferris.html', title="The Colonel of Glen Ferris", acc="#bda6e6", read="4-minute read",
 search="A phone-first story page for a West Virginia museum about the Glen Ferris Inn at Kanawha Falls, one of the oldest inns in West Virginia, and its ghost, the Colonel: the house Aaron Stockton bought in 1817, its months as a Union Army depot in 1861, the sightings of a bearded man seen from the waist up, and the question of who he is.",
 where="Forty minutes from Dark Holler · Glen Ferris, at Kanawha Falls",
 hook="He has a long beard, and they only ever see the top half of him.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A long white inn with tall columns at night beside a river. A pale figure stands in one doorway.">
    <rect width="800" height="380" fill="#0e0d14"/>
    <path d="M0 290 H800 V380 H0z" fill="#12202a"/>
    <path d="M0 300 q100 -10 200 0 t200 0 t200 0 t200 0" stroke="#27404f" stroke-width="3" fill="none"/>
    <rect x="200" y="120" width="400" height="170" fill="#1d1b25"/>
    <path d="M185 122 H615 L590 92 H210z" fill="#15141c"/>
    <g fill="#2c2a37"><rect x="230" y="122" width="12" height="168"/><rect x="320" y="122" width="12" height="168"/><rect x="410" y="122" width="12" height="168"/><rect x="500" y="122" width="12" height="168"/><rect x="570" y="122" width="12" height="168"/></g>
    <g fill="#0b0a10"><rect x="262" y="150" width="34" height="46"/><rect x="352" y="150" width="34" height="46"/><rect x="442" y="150" width="34" height="46"/><rect x="528" y="150" width="30" height="46"/><rect x="262" y="226" width="34" height="46"/><rect x="442" y="226" width="34" height="46"/></g>
    <rect x="352" y="222" width="34" height="68" fill="#0b0a10"/>
    <path d="M360 262 v-20 a9 9 0 0 1 18 0 v20z" fill="#bda6e6" opacity=".55"/><circle cx="369" cy="232" r="6" fill="#bda6e6" opacity=".55"/>
  </svg>''',
 quick=["<b>The Glen Ferris Inn</b> has stood at the falls of the Kanawha River for about two hundred years. It is one of the oldest inns in West Virginia.",
        "<b>Its ghost is called the Colonel:</b> a man with a long beard in a Confederate officer's coat, seen only from the waist up.",
        "<b>Nobody knows who he was.</b> One researcher thinks he may be the man who owned the place."],
 ch=[
  dict(id="house", short="The House", h="The House at the Falls", body=J(P(
    "The story in the family was that two Irishmen built the house in 1815. A man named Aaron Stockton bought it two years later. His grandfather had signed the Declaration of Independence.",
    "It sat in the right spot. The falls were as far up the Kanawha as a boat could go, and the turnpike between Virginia and the Ohio River ran past the front door. Stockton ran farms, timber, a sawmill, flatboats and an early coal mine from the house. In 1839 he paid $20 for a license to sell liquor to travelers, and Stockton's Tavern was in business.",
    "It has taken in guests, off and on, ever since."),
    PH("Photo to come:<br>the Glen Ferris Inn", "The inn from US 60, with Kanawha Falls behind it.", True))),
  dict(id="war", short="The War", h="The War Came to the Porch", body=P(
    "In the summer of 1861 the Union Army took the building over. From July through December it was a quartermaster's depot, a supply house, with a Union camp across the river. There was some cannon fire. The house was barely scratched.",
    "People will tell you it was also a hospital, and that soldiers died in its rooms. That may be so. Big buildings near a camp were often used that way. But no record of it has turned up.")),
  dict(id="after", short="After the Stagecoach", h="After the Stagecoach", body=P(
    "Aaron Stockton died in 1869. His daughter and her husband ran the place as the Hawkins Hotel. Then, in 1874, the railroad came through on the other side of the river, and the travelers went with it.",
    "In 1910 the family rebuilt it with a third floor and the tall white columns it has now. In 1920 a branch of Union Carbide bought it and named it the Glen Ferris Inn. It is said to have put up men who worked at the company's metal plant and on the <a href=\"hawksnest.html\">Hawks Nest tunnel</a>.",
    "It has changed hands several times since, and it is still an inn.")),
  dict(id="colonel", short="The Colonel", h="The Colonel", body=J(P(
    "The ghost has a long beard and wears a Confederate officer's uniform. People who see him see him from the waist up. There is nothing below.",
    "He is mostly met in the hallway that leads to the old kitchen. There are footsteps early in the morning. He is said to be sulky, but not unkind. A cook once thanked him out loud after the heavy door of the walk-in cooler swung shut behind her. A former owner watched the water in the birdbath churn on a day with no wind."),
    BIG("In 2018, a couple staying in Room 102 said they met him."),
    P("The wife woke and saw a man sitting in the chair beside the bed. He had a long white beard and a hat. He stood up, walked to the door, and was gone."))),
  dict(id="who", short="Who Is He?", h="So Who Is He?", body=P(
    "The usual answer is that he was a Confederate officer who died in the house when it was a hospital. But the house was in Union hands, and nobody has found the hospital.",
    "Theresa Racer, a ghost researcher from Huntington who has dug through the inn's records, has another idea. Tavern keepers were often called \"Colonel\" whether they had been in an army or not. Aaron Stockton kept this tavern for thirty years. He sided with the South. And in his old age, the papers said, he was a stout man with a long white beard.",
    "She doesn't claim to have settled it. Neither do we.")),
  dict(id="others", short="The Others", h="He Is Not Alone", body=P(
    "Two women who worked at the inn said that, at different times, each heard a little girl's voice in an empty room. One was dusting the buffet when a child said hello.",
    "And there is a game board in the lobby. It is said that you can sometimes hear the pieces moving when nobody is sitting there.",
    "In January 2022 a team from Huntington, Spectral Research and Investigation, announced a night's investigation at the inn. We have not seen what they found."))],
 places=[("The Glen Ferris Inn", "Still an inn, with a dining room that looks out on the falls. Ask about Room 102.", "US 60 at Glen Ferris · about 40 minutes from Dark Holler"),
         ("Kanawha Falls", "Right behind the inn. The river drops over a wide ledge of rock.", "Glen Ferris"),
         ("On the same road", "The Mystery Hole and Hawks Nest State Park are a few minutes east on US 60.", "US 60, the Midland Trail")],
 sources=["e-WV: The West Virginia Encyclopedia, \"Glen Ferris Inn,\" by Rebecca Halstead Kimmons. The two Irishmen and 1815, Aaron Stockton and 1817, the signer, the 1839 license, his businesses, the quartermaster depot of July to December 1861, the railroad in 1874, the 1910 remodeling, Union Carbide in 1920, later owners.",
          "Theresa Racer, <i>Theresa's Haunted History of the Tri-State</i>, \"Glen Ferris Inn\" (2011, updated January 2022). The Colonel as described in the book <i>A Guide to Haunted West Virginia</i>; the cook, the birdbath, Room 102; the voices; the camp across the river; Stockton's beard and sympathies and her idea about his nickname; the 2022 investigation. She marks which parts are legend.",
          "Clio, \"Glen Ferris Inn\"; National Register of Historic Places nomination (listed 1991)."],
 moreh="More ghosts and haints", more=[("fayetteville.html", "Two Houses on Maple Avenue"), ("ghost.html", "The Greenbrier Ghost"), ("mystery-hole.html", "The Mystery Hole")])

hole = dict(
 file='mystery-hole.html', title="The Mystery Hole", acc="#a9d08e", read="3-minute read",
 search="A phone-first story page for a West Virginia museum about the Mystery Hole, a roadside attraction on US 60 near Ansted and Hawks Nest where gravity is said to misbehave: the hut with the gorilla and the Volkswagen, Donald Wilson who opened it in 1973, what visitors are told they will see, and how it closed and came back.",
 where="Thirty minutes from Dark Holler · US 60 near Ansted, since 1973",
 hook="Gravity's been acting strange here since 1973.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A round-roofed metal hut covered in stars and question marks beside a road, with the back half of a small car sticking out of its side.">
    <rect width="800" height="380" fill="#0d120e"/>
    <path d="M0 300 H800 V380 H0z" fill="#090b09"/>
    <path d="M220 300 V190 Q400 60 580 190 V300z" fill="#1f2a22"/>
    <g fill="#a9d08e" opacity=".8" font-family="Georgia,serif" font-size="44"><text x="300" y="220">?</text><text x="470" y="250">?</text><text x="390" y="180">?</text></g>
    <g fill="#e0a43a"><path d="M270 240 l6 16 h-18z"/><path d="M520 200 l6 16 h-18z"/><circle cx="360" cy="262" r="6"/></g>
    <rect x="385" y="236" width="40" height="64" fill="#090b09"/>
    <path d="M580 300 v-26 q30 -34 70 -6 q20 6 20 32z" fill="#3b5563"/><circle cx="640" cy="300" r="13" fill="#090b09"/><circle cx="664" cy="282" r="4" fill="#c8402c"/>
    <path d="M400 96 V40 H470 V70 H400" fill="none" stroke="#a9d08e" stroke-width="4"/>
  </svg>''',
 quick=["<b>It is a metal hut on a bend in US 60,</b> with a gorilla on the roof and a Volkswagen crashed into the side.",
        "<b>Underneath it,</b> they say, gravity doesn't work the way it should. A ball rolls uphill.",
        "<b>A retired Union Carbide man opened it in 1973.</b> It closed when he died, and it came back."],
 ch=[
  dict(id="outside", short="You Can't Miss It", h="You Can't Miss It", body=J(P(
    "You come around a bend on the Midland Trail, just west of Hawks Nest, and there it is: a round-roofed metal hut painted with stars, teardrops, question marks and swirls. American flags fly off the top. A big black gorilla sits over the door.",
    "An old Volkswagen Beetle is stuck nose-first in the side of the building, as if it missed the curve. It has daisies painted on it."),
    PH("Photo to come:<br>the Mystery Hole from the road", "The Mystery Hole, US 60 near Ansted.", True))),
  dict(id="wilson", short="Donald Wilson", h="The Man Who Found It", body=J(P(
    "Donald Wilson had been in the Navy and had retired from Union Carbide. He said he discovered the hole's strange powers in 1972. He opened it to the public the next year.",
    "He met people at the door himself and gave the tour himself. It cost a dollar if you had a dollar. If you didn't, he let you in anyway.",
    "Wilson was a churchgoing man, and he worked his faith into the patter. He liked to make people laugh and then make them wonder. He often quoted a line from Proverbs:"),
    QC("A merry heart doeth good like a medicine.", "Proverbs 17:22, King James Version"))),
  dict(id="inside", short="What's Down There", h="What's Down There", body=J(P(
    "We are not going to tell you. Neither will they.",
    "You pay in the gift shop, walk around the corner, and go down a stairway under the building. The signs promise that gravity has gone haywire and your balance will be upset. They say you will see a ball roll uphill, and a person sitting in a chair that is balanced on a strip of wood on the wall.",
    "No cameras and no phones are allowed inside. People with weak hearts, dizziness or high blood pressure are told to stay out. Shoes are recommended."),
    BIG("One owner said he had turned down millions of dollars to give away the secret."))),
  dict(id="back", short="Closed, and Back", h="Closed, and Back", body=P(
    "Donald Wilson died in February 1998, and the Mystery Hole went dark. Some accounts say he had already shut the door two years before. Either way it sat empty, and vandals and the weather got at it.",
    "In 1999 a couple from Michigan, Will and Sandy Morrison, bought it. They put it back the way it looked in the 1970s, working from old photographs and from what the neighbors remembered.",
    "It has been written up all over the country. A singer from West Virginia, Ann Magnuson, wrote a song about it, and the artist David Riffle painted it.",
    "In 2016 it was put up for sale. It is still there, and still open in the warm months."))],
 places=[("The Mystery Hole", "Open May through October, on different days depending on the month. Call ahead before you drive out.", "US 60 west of Ansted, near mile marker 44 · about 30 minutes from Dark Holler"),
         ("Hawks Nest State Park", "Just east on the same road: the overlook, and the story of the tunnel underneath it.", "US 60, Ansted")],
 sources=["e-WV: The West Virginia Encyclopedia, \"The Mystery Hole,\" by Rick Wilson. Donald Wilson, 1973, the dollar admission, his faith and the Proverbs verse, his death on February 21, 1998, the Morrisons in 1999, the song and the painting, the season.",
          "Roadside America, \"Mystery Hole.\" The outside of the building, the stairway, what the signs promise, the rules, the 1972 discovery and 1996 closing, the restoration from old photographs, the owner turning down offers.",
          "Clio, \"The Mystery Hole\"; Atlas Obscura, \"Mystery Hole.\"",
          "<i>Washingtonian</i>, \"West Virginia's Mystery Hole Is for Sale\" (2016)."],
 moreh="More strange things", more=[("hawksnest.html", "Hawks Nest"), ("glen-ferris.html", "The Colonel of Glen Ferris"), ("bat-boy.html", "Bat Boy")])

beckley = dict(
 file='beckley-mine.html', title="Into the Mine at Beckley", acc="#8fc0ea", read="3-minute read",
 search="A phone-first story page for a West Virginia museum about the Beckley Exhibition Coal Mine: the Phillips family farm with coal under it, the Sprague Mine that worked from 1906 to 1953, how the buried entrance was found and opened to visitors in 1962, and the ride into the mine with a retired miner as guide.",
 where="Twenty-five minutes from Dark Holler · Beckley, Raleigh County",
 hook="The men who take you in used to work down there.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Rail tracks running into the dark timbered mouth of a mine, with a low open rail car carrying riders toward it.">
    <rect width="800" height="380" fill="#0d0e12"/>
    <path d="M0 380 V140 Q200 50 400 70 Q600 50 800 140 V380z" fill="#17140f"/>
    <path d="M320 300 V160 H480 V300z" fill="#030303"/>
    <path d="M308 304 V150 M492 304 V150 M296 154 H504" stroke="#3a2d1e" stroke-width="12" stroke-linecap="square"/>
    <path d="M0 304 H800 V380 H0z" fill="#070606"/>
    <path d="M250 380 L372 300 M550 380 L428 300" stroke="#5a554c" stroke-width="5"/>
    <g stroke="#3a362f" stroke-width="5"><path d="M286 356 H514"/><path d="M318 336 H482"/><path d="M344 318 H456"/></g>
    <rect x="352" y="262" width="96" height="30" rx="4" fill="#2a2620"/>
    <g fill="#0a0908"><circle cx="372" cy="254" r="8"/><circle cx="400" cy="254" r="8"/><circle cx="428" cy="254" r="8"/></g>
    <circle cx="400" cy="200" r="3" fill="#8fc0ea"/>
  </svg>''',
 quick=["<b>This is a real coal mine.</b> It worked from 1906 to 1953.",
        "<b>The city found the entrance buried under a pile of mine waste</b> and opened it to visitors in 1962.",
        "<b>You ride in on a mine car,</b> and the guide is a retired miner."],
 ch=[
  dict(id="farm", short="The Farm", h="A Farm With Coal Under It", body=J(P(
    "In 1850 a man named John Phillips bought fifty acres here from Alfred Beckley, the founder of the town. The family farmed it. Then they noticed a seam of coal showing in the hillside.",
    "By the 1880s the Phillipses were digging straight into the hill and bringing out coal to heat their house and cook their supper."),
    PH("Photo to come:<br>the mine entrance at Beckley", "The entrance to the Beckley Exhibition Coal Mine.", True))),
  dict(id="sprague", short="The Sprague Mine", h="The Sprague Mine", body=P(
    "Around 1900 the Cranberry Fuel Company bought the farm. Its Sprague Mine opened in early 1906, with a company town of the same name built beside it for the men.",
    "By 1908 there were about 4,000 feet of tunnels, three ways in, and a crew of 50 men and 15 mules. The water and the loose slate overhead made it dangerous work. But this mine never had a great disaster.",
    "The coal went out by rail to the coast at Hampton, Virginia. Some of it fired the boilers of Navy steamships.")),
  dict(id="found", short="Buried, and Found", h="Buried, and Found", body=P(
    "The mine shut down in 1953, and the land was sold to the City of Beckley for a park.",
    "Workmen building the park were clearing a heap of mine waste when they uncovered the old entrance underneath it. The city's street commissioner, Elmer Warden, had an idea: dig it out, shore up 900 feet of tunnel, and let people ride in.",
    "It took most of ten years. The Exhibition Coal Mine opened on July 23, 1962. It is said to have been the first historic site in the country built only to teach people about coal mining.")),
  dict(id="ride", short="The Ride In", h="The Ride In", body=J(P(
    "You climb onto a man-trip, the low rail car that carried miners to work, and ride in through the same entrance the Sprague men used. The tour goes about 1,500 feet into the hill.",
    "The guides are retired miners. They show you three ways of getting coal out: the way a farm family did it, the way a man with a pick and shovel loaded it by hand in 1910, and the way the machines did it later."),
    BIG("Ask your guide about the rats."),
    P("At Beckley they will tell you no miner's lunch was finished until he had left a little for the mine rats. The rats felt bad air and shifting rock before any man did. When they ran, smart men ran too. That story is on the wall in our <a href=\"tommyknockers.html\">Coal Mine</a>."),
    P("Up top there is a coal camp to walk through, with a miner's house, the superintendent's house, a camp church and a camp school, moved here from the coalfields around Beckley.")))],
 places=[("Beckley Exhibition Coal Mine", "Open every day from April 1 to November 1. There is a charge. The mine stays cool all year, so bring a jacket.", "409 South Kanawha Street, Beckley · about 25 minutes from Dark Holler"),
         ("On the way", "Mount Hope, the town that burned in a morning, is on the road between here and there.", "About 10 minutes from Dark Holler")],
 sources=["e-WV: The West Virginia Encyclopedia, \"Beckley Exhibition Coal Mine.\" The Phillips farm, Cranberry Fuel and the Sprague Mine, the 1908 figures, where the coal went, the closing in 1953, the buried entrance, Elmer Warden, July 23, 1962, the retired miners, the three periods, 1,500 feet, the season and address.",
          "Wikipedia, \"Phillips-Sprague Mine\" (National Register, 1988). The claim to be the first historic site devoted wholly to coal mining.",
          "Showcaves.com, \"Beckley Exhibition Coal Mine.\" The coal camp buildings: the company house, the superintendent's home, the Pemberton church and the Helen school.",
          "A visitor's account of the tour (rvtravelog.com, 2008), for the miners feeding the rats."],
 moreh="More from the Coal Mine", more=[("layland.html", "Waiting at the Mouth of the Mine"), ("tommyknockers.html", "Something Else Is Down Here"), ("mount-hope.html", "The Town That Burned in a Morning")])

pages = (bridge, glen, hole, beckley)
for p in pages:
    open(p['file'], 'w', encoding='utf-8').write(page(p))
bad_all = []
for p in pages:
    t = open(p['file'], encoding='utf-8').read()
    bad = [h for h in re.findall(r'href="([^"#][^"]*)"', t) if not h.startswith('http') and not os.path.exists(h)]
    bad_all += bad
    print(p['file'], len(t), 'chars; missing links:', bad)

s = open('assets/stories.js', encoding='utf-8').read()
assert 'bridge.html' not in s
a = '  {file:"fayetteville.html",'
i = s.index(a); j = s.index('\n', i) + 1
add = ('  {file:"bridge.html",       title:"The Bridge", hook:"One day a year, people jump off it on purpose.", room:"", label:"New River Gorge", kinds:["true"], live:true},\n'
       '  {file:"glen-ferris.html",  title:"The Colonel of Glen Ferris", hook:"He has a long beard, and they only ever see the top half of him.", room:"", label:"Glen Ferris", kinds:["ghosts","true"], live:true},\n'
       '  {file:"mystery-hole.html", title:"The Mystery Hole", hook:"Gravity\'s been acting strange here since 1973.", room:"", label:"Ansted", kinds:["true"], live:true},\n'
       '  {file:"beckley-mine.html", title:"Into the Mine at Beckley", hook:"The men who take you in used to work down there.", room:"", label:"Beckley", kinds:["coal","true"], live:true},\n')
s = s[:j] + add + s[j:]
open('assets/stories.js', 'w', encoding='utf-8').write(s)

# 612 page: Rachel confirms it is filled in; add a space for today's photo
t = open('612.html', encoding='utf-8').read()
a = '    <p>Today there is nothing to see. You can drive right past and never know.</p>'
assert t.count(a) == 1
t = t.replace(a, '    <p>It is completely filled in now. We drive past it all the time, and it looks like absolutely nothing.</p>\n    <figure class="ph"><div class="box wide">Photo to come:<br>the same spot today</div><figcaption>What it looks like now: nothing at all.</figcaption></figure>')
open('612.html', 'w', encoding='utf-8').write(t)
print('story list and 612 page updated')
