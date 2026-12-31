# Dec 31 2026: the Hatfields and McCoys, Buffalo Creek, Booger Hole, Mamie Thurman, the Murdered Peddler.
# Run from the repository root:  python3 _tools/mkstory11.py
# Builds NEW pages only. It refuses to overwrite a page that already exists.
import re, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, '_tools', 'mkstory2.py'), encoding='utf-8').read()
src = src.replace("os.chdir('/home/claude/site')", "os.chdir(ROOT)")
exec(src[:src.index('mounthope = dict(')])
os.chdir(ROOT)

feud = dict(
 file='hatfields.html', title="The Hatfields and McCoys", acc="#f2805f", read="6-minute read",
 search="A phone-first story page for a West Virginia museum about the Hatfield-McCoy feud along the Tug Fork between West Virginia and Kentucky: the 1865 killing of Harmon McCoy, the 1878 hog trial, Roseanna McCoy and Johnse Hatfield, the 1882 election day killings, the New Year's night raid of 1888, the Supreme Court case, the hanging of Ellison Mounts in 1890, and how newspapers turned it into the hillbilly stereotype.",
 where="About two hours southwest of Dark Holler · The Tug Fork, 1865 to 1890",
 hook="It started before the hog. It ended with a hanging.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A river running between two dark wooded hillsides. A small cabin with a lit window stands on each bank.">
    <rect width="800" height="380" fill="#12100d"/>
    <path d="M0 120 Q200 60 360 200 V380 H0z" fill="#1c1a14"/><path d="M800 110 Q600 60 440 200 V380 H800z" fill="#1a1712"/>
    <path d="M360 200 Q400 180 440 200 L520 380 H280z" fill="#27323a"/>
    <g fill="#0a0907"><rect x="130" y="230" width="90" height="50"/><path d="M120 232 L175 196 L230 232z"/><rect x="590" y="236" width="90" height="50"/><path d="M580 238 L635 202 L690 238z"/></g>
    <rect x="160" y="246" width="18" height="18" fill="#f2805f"/><rect x="622" y="252" width="18" height="18" fill="#e0b35a"/>
  </svg>''',
 quick=["<b>Two families lived on opposite banks of a river.</b> The Hatfields were in West Virginia. The McCoys were in Kentucky.",
        "<b>The worst of it ran from 1882 to 1890</b> and killed more than a dozen people.",
        "<b>The newspapers turned it into a joke about hillbillies.</b> What really happened was sadder than that."],
 ch=[
  dict(id="river", short="The River", h="The River Between", body=P(
    "The Tug Fork is a small river that makes the line between West Virginia and Kentucky. In the 1800s, families lived along both banks.",
    "On the West Virginia side lived Anderson Hatfield. Everybody called him Devil Anse. He was a farmer and a timber man with thirteen children, and he was the head of his family.",
    "Across the river, in Pike County, Kentucky, lived Randolph McCoy.",
    "During the Civil War, Devil Anse fought for the South. He rode with a band of local fighters called the Logan Wildcats. Randolph's brother Harmon McCoy fought for the Union.",
    "In January 1865, Harmon came home from the war and was killed. People blamed the Wildcats. The man most likely to have done it was Devil Anse's uncle, Jim Vance. Nobody was ever charged.")),
  dict(id="hog", short="A Hog and a Romance", h="A Hog and a Romance", body=P(
    "Thirteen years went by. Then, in 1878, Randolph McCoy saw a hog he said was his in the pen of Floyd Hatfield, a cousin of Devil Anse.",
    "Hogs ran loose in the woods in those days. Each family cut its own pattern of notches in their ears. Randolph said the notches were McCoy notches.",
    "The trial was held at the house of another Hatfield cousin, a preacher who was also the local judge. Floyd Hatfield won. The witness who settled it was Bill Staton, who was kin to both families.",
    "Two years later, two McCoys killed Bill Staton. A jury called it self-defense.",
    "That same spring, at an election day gathering in Kentucky, Devil Anse's son Johnse walked off with Randolph's daughter, Roseanna. Neither family would stand for it. When the McCoys took Johnse, Devil Anse rode out with armed men and got him back.")),
  dict(id="1882", short="Election Day", h="Election Day, 1882", body=J(P(
    "Election day was a party. People came from miles around, and there was plenty to drink.",
    "On election day in 1882, Devil Anse's brother Ellison got into a fight with three of Randolph McCoy's sons: Tolbert, Pharmer, and Randolph Junior, who was called Bud. It seems to have started over a small debt. Ellison was stabbed many times and then shot.",
    "Kentucky lawmen started for the jail with the three brothers. The Hatfields took them away, carried them across the river into West Virginia, and waited to see whether Ellison would live.",
    "He died."),
    BIG("The Hatfields took the three brothers back to the Kentucky side, tied them to pawpaw bushes, and shot them."))),
  dict(id="1888", short="New Year's Night", h="New Year's Night", body=P(
    "For five years the McCoys tried to get the Hatfields into a courtroom. A lawyer in Pikeville named Perry Cline, who had once lost a fight with Devil Anse over timber land, took up their cause. He talked the governor of Kentucky into demanding the Hatfields be handed over.",
    "The governor of West Virginia refused. For a while there was talk of the two states going to war.",
    "Then the Hatfields decided to end it themselves. On the night of January 1, 1888, a group of them led by Jim Vance surrounded Randolph McCoy's cabin and opened fire. They set the cabin burning.",
    "Two of Randolph's grown children, Alifair and Calvin, were shot and killed outside. His wife, Sarah, was badly beaten. The younger children ran into the freezing woods. Randolph hid in the pig pen.",
    "Devil Anse was not there that night. The state encyclopedia says he was the one who set it in motion.")),
  dict(id="hanging", short="The Hanging", h="The Hanging", body=J(P(
    "After that night, the hunters became the hunted. A Kentucky posse crossed the river into West Virginia. They killed Jim Vance. On January 19 they fought the Hatfields at Grapevine Creek, near where the town of Matewan is now.",
    "They hauled Hatfield men back to Kentucky without asking West Virginia's leave. The fight over that went all the way to the United States Supreme Court. In 1888 the court ruled, seven to two, that Kentucky could put the men on trial no matter how it got them.",
    "Eight men were convicted for the New Year's raid. Seven went to prison for life. The eighth was a Hatfield cousin named Ellison Mounts."),
    BIG("He was hanged in Pikeville on February 18, 1890, in front of thousands of people."),
    P("Nobody had been hanged in that county for forty years, and nobody has been since. That was the end of the feud."))),
  dict(id="after", short="After", h="What It Was Really About", body=P(
    "People have blamed the Civil War, the hog, the romance, and the fight over timber land. The state encyclopedia says none of them fully explains so much bitterness. It does say who made things worse: hired detectives, posses with no real authority, lawyers, and newspapermen.",
    "Reporters came from the big cities and wrote the two families up as savages. That picture of the gun-toting, feuding hillbilly stuck to these mountains, and it has never come all the way off.",
    "Devil Anse lived another thirty years. In 1911 he was baptized by an old friend, a preacher known as Uncle Dyke Garrett. He died in 1921. His nephew Henry Hatfield was a doctor, and in 1912 he was elected governor of West Virginia.",
    "In 1979 the two families went on the television game show <i>Family Feud</i>, with a live pig on the stage. The McCoys won.",
    "On June 14, 2003, more than sixty Hatfields and McCoys signed a truce in Pikeville. It only took 113 years."))],
 places=[("Devil Anse Hatfield's grave", "He is buried in the Hatfield family cemetery under a life-size statue of himself.", "Sarah Ann, Logan County · about two hours from Dark Holler"),
         ("Matewan", "A small river town near Grapevine Creek, where the posse and the Hatfields fought. It has its own story too: read <a href=\"minewars.html\">The Mine Wars</a>.", "Mingo County, on the Tug Fork"),
         ("The Kentucky side", "The Pikeville visitors center has a driving tour of the feud sites: the hog trial cabin, the McCoy graves, and Randolph McCoy's home place at Hardy, where the well is still there.", "Pike County, Kentucky")],
 sources=["e-WV: The West Virginia Encyclopedia, \"The Hatfield-McCoy Feud,\" \"Devil Anse Hatfield\" and \"Hatfield Family.\" Harmon McCoy and the Logan Wildcats, Jim Vance, the hog trial, the 1880 and 1882 election days, the pawpaw bushes, Perry Cline, the two governors, the New Year's raid, Grapevine Creek, the hanging, the thirteen children, the baptism, Governor Hatfield, and the judgment that no single cause explains it.",
          "Wikipedia, \"Hatfield-McCoy feud.\" The ear notches, Bill Staton's death and the acquittal, the brothers' names, the pig pen and the children in the cold, <i>Mahon v. Justice</i> (1888), the eight convictions, the crowd at the hanging, more than a dozen dead, <i>Family Feud</i>, and the 2003 truce.",
          "The two sources differ on the hog trial. The encyclopedia says a McCoy relative on the jury cast the deciding vote. Wikipedia says the judge ruled on Bill Staton's word. The page tells what they agree on.",
          "We left out how many times Ellison Hatfield was stabbed, and details of the beating of Sarah McCoy.",
          "\"It only took 113 years\" is our line (1890 to 2003). \"Thirty years\" is 1890 to 1921. That the cemetery is at Sarah Ann is general knowledge; the encyclopedia says only Logan County. Check it."],
 moreh="More true stories", more=[("minewars.html", "The Mine Wars"), ("mamie-thurman.html", "Mamie Thurman"), ("buffalo-creek.html", "Buffalo Creek"), ("booger-hole.html", "Booger Hole")])

buff = dict(
 file='buffalo-creek.html', title="Buffalo Creek", acc="#9fb4c7", read="5-minute read",
 search="A phone-first story page for a West Virginia museum about the Buffalo Creek flood of February 26, 1972, in Logan County, when a coal company's waste dam failed and sent 132 million gallons of black water through seventeen coal towns, killing 125 people. Covers the dams, the warnings that were not given, the morning of the flood, the company calling it an act of God, the settlements, and what it did to the survivors.",
 where="About two hours southwest of Dark Holler · Logan County, February 26, 1972",
 hook="The company called it an act of God.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A narrow valley with a row of small houses along a creek, and a dark wall of water filling the head of the valley behind them.">
    <rect width="800" height="380" fill="#101418"/>
    <path d="M0 80 L260 300 H0z" fill="#1a2026"/><path d="M800 80 L540 300 H800z" fill="#181d22"/>
    <path d="M260 130 Q400 90 540 130 L600 240 Q400 200 200 240z" fill="#07090b"/>
    <path d="M200 240 Q400 200 600 240" stroke="#3b4650" stroke-width="5" fill="none"/>
    <rect x="0" y="300" width="800" height="80" fill="#0c0f12"/>
    <g fill="#d9d2c0"><rect x="230" y="286" width="38" height="24"/><path d="M226 288 L249 270 L272 288z"/><rect x="330" y="292" width="38" height="24"/><path d="M326 294 L349 276 L372 294z"/><rect x="430" y="292" width="38" height="24"/><path d="M426 294 L449 276 L472 294z"/><rect x="530" y="286" width="38" height="24"/><path d="M526 288 L549 270 L572 288z"/></g>
    <g fill="#e0b35a"><rect x="242" y="294" width="8" height="8"/><rect x="442" y="300" width="8" height="8"/></g>
  </svg>''',
 quick=["<b>On February 26, 1972, a coal company's waste dam broke</b> at the head of Buffalo Creek, in Logan County.",
        "<b>A wall of black water took seventeen towns in three hours.</b> It killed 125 people and left 4,000 without homes.",
        "<b>The company blamed the rain.</b> The state said the company had shown no regard for the people living below."],
 ch=[
  dict(id="dams", short="Three Dams", h="Three Dams", body=P(
    "Buffalo Creek runs down a long, narrow hollow in Logan County. In 1972 about 5,000 people lived along it, in coal towns strung one after another: Saunders at the top, then Pardee, Lorado, Lundale, and on down to Man at the mouth.",
    "When coal is washed, it leaves black, muddy water behind. At the head of the hollow, above Saunders, the Buffalo Mining Company held that water back with dams. The company belonged to a bigger one called Pittston.",
    "There were three dams, one above the other. They were not built of concrete or stone. They were built of mine waste, dumped across the creek.",
    "Almost no engineering went into them. The only plan for the highest and biggest one, Dam Number 3, was a sketch drawn by a company vice president. It sat on sludge, not on solid rock.",
    "In 1967 the federal government had told West Virginia that the dams on Buffalo Creek were not safe. Four days before the flood, a federal mine inspector looked at Dam Number 3 and wrote it down as satisfactory.")),
  dict(id="night", short="The Night Before", h="The Night Before", body=P(
    "It rained for three days. The water behind Dam Number 3 kept rising.",
    "By 1:30 in the morning on Saturday, February 26, it was one foot from the top.",
    "A company vice president stopped the efforts to warn the people downstream. He told the police the dam would hold. Around seven o'clock the sheriff was told the same thing.",
    "One man did not wait for permission. Denny Gibson ran heavy equipment at the dam. He went up to look at it several times that morning, and each time he came back down and told people it might go. His last trip was about ten minutes before it did.")),
  dict(id="eight", short="Eight O'Clock", h="Eight O'Clock", body=J(P(
    "About eight in the morning, Dam Number 3 gave way.",
    "It let go 132 million gallons of black water. The two dams below it were gone within two minutes. The water hit a burning pile of mine waste, and then it was in the hollow.",
    "People say the wave was more than thirty feet high. It was black.",
    "Most people had little or no warning."),
    QC("Run, the dam has broke!", "A neighbor, shouting from her car, as remembered by survivor Shirley Marcum"),
    P("Saunders was wiped away. The water took Pardee, Lorado, Craneco, Lundale, Stowe, Crites, Latrobe, Robinette, Amherstdale, Becco, Fanco, Riley, Braeholm, Accoville, Crown and Kistler. It took three hours to reach the bottom of the hollow."),
    BIG("One hundred twenty-five people died. Whole families were lost together."),
    P("More than a thousand were hurt. Five hundred houses were gone. Of the 5,000 people who lived on Buffalo Creek, 4,000 had no home."))),
  dict(id="god", short="“An Act of God”", h="“An Act of God”", body=P(
    "Pittston's officials blamed the 3.7 inches of rain. They called the flood “an act of God.”",
    "The governor's own commission did not agree. It said the company had shown “flagrant disregard” for the safety of the people who lived below its dams. A citizens' commission went further and called it murder.",
    "About 645 survivors and family members sued. In 1974 the company settled for $13.5 million. After the lawyers were paid, that came to about $13,000 for each person.",
    "The State of West Virginia sued too, for $100 million. In January 1977, three days before he left office, the governor settled the state's case for $1 million.",
    "Years later the state had to pay the federal government $9.5 million for the cleanup. West Virginia ended up losing money on the flood. Pittston did not.")),
  dict(id="after", short="After", h="What It Did to People", body=J(P(
    "A sociologist named Kai Erikson came to Buffalo Creek to help with the survivors' lawsuit. He stayed to write a book about what he found.",
    "The people had lost more than their houses. Before the flood, everybody on Buffalo Creek knew everybody. Afterward the neighbors were scattered, and the thing that had held them together was gone. Seventeen years later, researchers found the people of Buffalo Creek were still more anxious than people in a coal town nearby that had not flooded.",
    "The flood did change the law. Congress and West Virginia both passed new rules for how such dams are built and looked after.",
    "The creek came back, slowly. The state began putting trout in it again in 2006.",
    "The memorial is at Kistler, at the bottom of the hollow. It was dedicated on the anniversary in 1996. All 125 names are on it, and a memorial service is held on the anniversary."),
    PH("Photo to come:<br>the Buffalo Creek Memorial at Kistler", "The Buffalo Creek Memorial, Kistler.", True)))],
 places=[("The Buffalo Creek Memorial", "A small park with a granite stone that carries the names of the 125 people who died. Please treat it like a grave.", "Kistler, near Man, Logan County · about two hours from Dark Holler"),
         ("Drive the hollow", "The road up Buffalo Creek from Man passes through the towns the water took. People live here. Drive slowly and be respectful.", "Logan County"),
         ("More of the coal story", "<a href=\"sago.html\">Sago and Upper Big Branch</a>, <a href=\"black-lung.html\">Black Lung</a>, and <a href=\"fire.html\">The Fire Under the Town</a>.", "On this site")],
 sources=["e-WV: The West Virginia Encyclopedia, \"Buffalo Creek Flood,\" by Nancy Ray Adams. The time, 132 million gallons, the two lower dams and the burning waste pile, the seventeen towns in order, three hours, 125 dead, the houses, 4,000 of 5,000 homeless, the rain and \"an act of God,\" \"flagrant disregard,\" the lawsuits and settlements, the $9.5 million, and the new laws.",
          "Association of State Dam Safety Officials, \"Buffalo Creek Dam\" case study (damfailures.org). The vice president's sketch, what he told the sheriff, and Denny Gibson's warnings.",
          "West Virginia University College of Law, Buffalo Creek timeline. 1:30 a.m., one foot from the top, and the vice president stopping the warnings.",
          "Wikipedia, \"Buffalo Creek flood.\" The dam built on sludge, the inspector four days earlier, the height of the wave, the citizens' commission, three days before the governor left office, Kai Erikson's <i>Everything in Its Path</i>, the anxiety study, the trout.",
          "West Virginia Public Broadcasting: the 1967 federal warning.",
          "JSTOR Daily, \"The Tragedy at Buffalo Creek,\" for Shirley Marcum's memory of the warning.",
          "West Virginia Archives and History, \"Buffalo Creek Memorial\": at Kistler, dedicated February 26, 1996, with the names. A 1997 local history page says a service is held every year.",
          "The encyclopedia counts seventeen towns and Wikipedia sixteen; we followed the encyclopedia. A federal flood database gives 123 dead; every other source says 125.",
          "<b>What we left out on purpose:</b> the names of those who died. The company vice president is not named on the page either. \"Pittston did not\" is ours."],
 moreh="More from coal country", more=[("sago.html", "Sago and Upper Big Branch"), ("black-lung.html", "Black Lung"), ("monongah.html", "The Hill of Coal"), ("hatfields.html", "The Hatfields and McCoys")])

booger = dict(
 file='booger-hole.html', title="Booger Hole", acc="#bda6e6", read="4-minute read",
 search="A phone-first story page for a West Virginia museum about Booger Hole, a hollow in the Rush Fork valley near Ivydale in Clay County where a string of murders and disappearances in the early 1900s, ending with the death of Preston Tanner in January 1917, led citizens to form the Clay County Mob and order the people they blamed out of the state. Says plainly where the accounts disagree.",
 where="About an hour and a half north of Dark Holler · Clay County, around 1917",
 hook="People went in. Not all of them came out.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A dirt road winding into a dark, narrow hollow between wooded hills at dusk, with one small cabin far back among the trees.">
    <rect width="800" height="380" fill="#0f0d14"/>
    <path d="M0 60 Q220 140 360 260 V380 H0z" fill="#17141d"/><path d="M800 50 Q580 140 440 260 V380 H800z" fill="#141119"/>
    <path d="M330 380 Q380 300 400 250 Q420 300 470 380z" fill="#2a2530"/>
    <g fill="#08070a"><rect x="386" y="226" width="30" height="20"/><path d="M382 228 L401 212 L420 228z"/></g>
    <rect x="396" y="232" width="7" height="7" fill="#bda6e6"/>
    <g stroke="#08070a" stroke-width="6"><path d="M120 300 V180 M110 220 L120 200 L132 222"/><path d="M660 310 V170 M648 210 L660 190 L674 214"/></g>
  </svg>''',
 quick=["<b>Booger Hole is a hollow in Clay County.</b> In the early 1900s, one person after another was killed there or simply disappeared.",
        "<b>In 1917 the neighbors had enough.</b> They called themselves the Clay County Mob and ordered the people they blamed out of the state.",
        "<b>How many died? Nobody agrees.</b> The stories have been told so long that the facts are hard to find."],
 ch=[
  dict(id="name", short="The Name", h="The Name", body=P(
    "The place is the Rush Fork valley, near the little town of Ivydale in the north end of Clay County. Today the interstate runs right past it.",
    "A booger, in mountain talk, is a bogeyman: the thing that gets you in the dark.",
    "The story goes that an old stonemason lived at the mouth of the valley. After the killings started, he packed up. Somebody asked where he was going. He said he didn't know, but he was leaving Booger Hole.")),
  dict(id="gone", short="The Ones Who Vanished", h="The Ones Who Vanished", body=J(P(
    "The first is said to have been a peddler, a man who walked the back roads selling goods out of a pack. He went up the valley and was never seen coming out. One account calls him John Henry and says he was a Jewish man from Russia. Another calls him John Newman.",
    "There was Joe Clark, who fixed clocks and lived in the schoolhouse.",
    "There was Henry Hargis. People said he was killed for money he had coming to him. His body was never found.",
    "And there was Lacy Ann Boggs, an old woman who smoked a pipe and knew everybody's business. The men searching for Henry Hargis came to ask her about him. She let them know she could find that body before her pipe went out."),
    BIG("Soon after, somebody shot her through the window as she sat in her chair."),
    P("Some of the neighbors said she was killed for being a witch. Others said she just knew too much."))),
  dict(id="last", short="The Last One", h="The Last One", body=P(
    "In January 1917, a young man named Preston Tanner died in Booger Hole, and his house burned down. Most accounts say he was murdered. One says he may have died in his sleep.",
    "Either way, it was the last straw. A special grand jury was called at the Clay County courthouse to look into his death and all the ones before it. A Pittsburgh newspaper reported that Booger Hole had seen “about a dozen” killings.",
    "A father and son were put on trial for Tanner's death. A crowd gathered at the courthouse meaning to hang them both, and had to be talked down. The son was sent to prison for life. The father was let go, and he went home to Booger Hole.")),
  dict(id="mob", short="The Clay County Mob", h="The Clay County Mob", body=J(P(
    "For a lot of people, that was not enough. Notices went up around the county. They were signed by “the Clay County Mob.”",
    "The notice said the citizens could not get justice by law, so they had pledged their lives to drive the guilty out or kill them. It named the dead: Hargis, Boggs, the peddler, and Tanner.",
    "Then it named the living. Some were given ten days to leave West Virginia. Others were given thirty. They were told not to stop until they had crossed the Ohio River."),
    BIG("They left."),
    P("By March 1917 a Charleston newspaper was reporting that Booger Hole was a better place."))),
  dict(id="true", short="What's True?", h="So What's True?", body=P(
    "It is hard to say, and anybody who tells you different is guessing.",
    "The state encyclopedia counts six to eight dead. The newspapers of 1917 said about a dozen. The peddler has two names. One writer dates the mob's notice to 1917 and another to 1918. For years people were too afraid to talk, and after that the story was told at kitchen tables for a hundred years.",
    "It may have been a nest of killers. It may have been a bad feud between neighbors that got a frightening name. It was probably some of both.",
    "Booger Hole today is a quiet valley where people live. Ghost hunters come looking. What they mostly find is a pretty hollow and a road."))],
 places=[("Booger Hole", "The Rush Fork valley, off the highway between Wallback and Big Otter, near Ivydale. It is a place where families live, and the land is private. Drive through if you like. Please don't go poking around anybody's property.", "Clay County · about an hour and a half from Dark Holler"),
         ("Clay County Courthouse", "Where the grand jury met and the trial was held in 1917.", "Clay, West Virginia"),
         ("Related stories", "The first man lost at Booger Hole was a peddler. Read <a href=\"peddler.html\">The Murdered Peddler</a> to see why that keeps happening in West Virginia stories.", "On this site")],
 sources=["e-WV: The West Virginia Encyclopedia, \"Booger Hole,\" by Ferrell Friend. The place, the meaning of the name, the stonemason, six to eight dead, Joe Clark, the peddler called John Henry, Henry Hargis, Lacy Ann Boggs and her pipe, and the two stories about Preston Tanner.",
          "Clio, \"Booger Hole,\" which draws on the <i>Charleston Mail</i> of February 10 and March 2, 1917. The peddler called John Newman, the window, the witch talk, Tanner's burned house, the trial of a father and son, the crowd at the courthouse, the sentence, and the mob's notice.",
          "<i>Pittsburgh Gazette Times</i>, January 29, 1917, \"Jury to Probe Mysteries of Booger Hole,\" as reprinted on the encyclopedia's discussion page. The special grand jury and \"about a dozen.\"",
          "Sherri Brake, \"Law and Order Comes to Booger Hole,\" <i>Two-Lane Livin'</i> (August 2017). The wording of the notice, the ten and thirty days, the Ohio River, and the men who came to question Lacy Ann Boggs. She dates the notice to 1918.",
          "<b>We did not name the father and son who were tried, or the people the notice ordered out.</b> Their families may still live in the county. The names are in the sources above.",
          "\"A nest of killers or a bad feud\" and the last two lines are our own reading."],
 moreh="More dark true stories", more=[("peddler.html", "The Murdered Peddler"), ("sodder.html", "The Sodder Children"), ("mamie-thurman.html", "Mamie Thurman"), ("hatfields.html", "The Hatfields and McCoys")])

mamie = dict(
 file='mamie-thurman.html', title="Mamie Thurman", acc="#8fc0ea", read="5-minute read",
 search="A phone-first story page for a West Virginia museum about Mamie Thurman, a 32-year-old Logan woman found murdered on Trace Mountain (22 Mine Road) near Holden in June 1932; the arrest of a prominent banker and his Black handyman, the conviction of the handyman alone, the doubts that remain, the mystery of where she is buried, and the ghost in a blue polka-dot dress said to walk 22 Mountain.",
 where="About two hours southwest of Dark Holler · Logan, June 1932",
 hook="Logan has been arguing about who did it for more than ninety years.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A mountain road at night curving up through trees. On the roadside ahead stands the pale figure of a woman in a dotted dress.">
    <rect width="800" height="380" fill="#0b1016"/>
    <path d="M0 140 Q300 60 800 160 V380 H0z" fill="#121a22"/>
    <path d="M260 380 Q360 280 470 230 Q520 210 600 204 L612 214 Q540 226 500 250 Q420 300 380 380z" fill="#27303a"/>
    <g opacity=".85"><circle cx="560" cy="150" r="9" fill="#cfe0ee"/><path d="M548 162 h24 l10 48 h-44z" fill="#8fc0ea"/></g>
    <g fill="#0b1016"><circle cx="556" cy="176" r="2"/><circle cx="566" cy="184" r="2"/><circle cx="554" cy="194" r="2"/><circle cx="568" cy="200" r="2"/></g>
    <g stroke="#06090c" stroke-width="7"><path d="M150 330 V190"/><path d="M700 300 V150"/><path d="M90 350 V230"/></g>
  </svg>''',
 quick=["<b>In June 1932, Mamie Thurman was found murdered</b> on a mountain road outside Logan. She was 32.",
        "<b>Two men were arrested: a banker and the man who worked for him.</b> Only the working man went to prison.",
        "<b>People say she still walks 22 Mountain</b> in a blue polka-dot dress."],
 ch=[
  dict(id="mamie", short="Mamie", h="Mamie", body=P(
    "Mamie Thurman was born in Kentucky in 1900. In 1924 she and her husband, Jack, moved to Logan, a busy coal town in southern West Virginia.",
    "They rented two rooms over a garage. The garage stood behind the house of Harry Robertson, a banker who was president of the city commission, and his wife, Louise. Robertson helped Jack get a job as a city policeman.",
    "A young Black man named Clarence Stephenson lived in the Robertsons' attic. He was their handyman, and he drove Mr. Robertson's car.",
    "People remembered Mamie as pretty and well dressed.")),
  dict(id="night", short="June 21", h="June 21, 1932", body=P(
    "About nine o'clock on the evening of June 21, Mamie was seen walking near a theater in Logan. She had on a blue dress with polka dots.",
    "The next afternoon, a deaf man named Garland Davis was picking blackberries on Trace Mountain, seven miles out of town. A few steps from the road, he found her.",
    "She had been killed somewhere else and left there. Nothing had been taken from her, so it was not a robbery.")),
  dict(id="arrests", short="Two Arrests", h="Two Arrests", body=P(
    "That same evening the police arrested two men: Harry Robertson and Clarence Stephenson. They reported finding bloodstains in the Robertson house and in the car.",
    "Robertson admitted that he and Mamie had been having an affair, and said Stephenson had helped them meet. He also said Mamie had given him a list of other men she was seeing. The list was never made public. Logan has wondered ever since who was on it.",
    "A grand jury met that September. Some of its members were prominent men with ties to Robertson. After four days, it decided not to charge him.",
    "It charged Clarence Stephenson.")),
  dict(id="trial", short="Fifty Minutes", h="Fifty Minutes", body=J(P(
    "The trial drew huge crowds. People brought their own chairs and packed lunches.",
    "Witnesses could account for where Stephenson had been all evening, up until about eleven, when Mrs. Robertson said he went upstairs to bed."),
    BIG("The jury was out for about fifty minutes. It found him guilty."),
    P("The jury asked for mercy, which meant prison for life and not the gallows.",
    "The NAACP and people in Logan raised money to appeal. The state Supreme Court turned the appeal down in 1933. Stephenson went to the <a href=\"moundsville.html\">penitentiary at Moundsville</a> and later to a prison farm, where he died of cancer in 1942. He is buried there.",
    "Many people did not believe he did it, then or now. One of them was Mamie's own half-brother, a retired prosecutor, who wrote a book laying out his doubts."))),
  dict(id="grave", short="Where Is She?", h="Where Is She?", body=P(
    "Nobody knows where Mamie Thurman is buried.",
    "Her death certificate says a cemetery near Logan. The funeral home's books show a charge for sending her body home to Kentucky. The cemetery in Kentucky has no record that she ever arrived.")),
  dict(id="ghost", short="22 Mountain", h="22 Mountain", body=J(P(
    "Trace Mountain is called 22 Mountain now, after the mine road that climbs it.",
    "People say a woman in a blue polka-dot dress walks the hillside where Mamie was found. Drivers tell of stopping for a woman on that lonely road, and looking over a few minutes later at an empty seat.",
    "In 2021 the state put up a roadside marker to the legend. It says her ghost is “still seeking justice.”"),
    PH("Photo to come:<br>the Mamie Thurman marker", "The legend marker placed in 2021.")))],
 places=[("The Mamie Thurman marker", "A roadside sign telling the legend, put up in 2021 by the West Virginia Humanities Council and the Pomeroy Foundation.", "Breezewood Avenue, Verdunville, near Logan · about two hours from Dark Holler"),
         ("22 Mine Road", "The road over the mountain near Holden where she was found. It is a steep, narrow public road. Go in daylight, and watch for trucks.", "Holden, Logan County"),
         ("Logan", "The town where it all happened. A play about the case, <i>Mamie</i>, has been staged here twice.", "Logan County")],
 sources=["Dave Tabler, \"The Unsolved Murder of Mamie Thurman,\" AppalachianHistory.net (June 22, 2018). The apartment, Jack's job, Garland Davis, the arrests, what Robertson admitted, the grand jury, the witnesses' timeline, fifty minutes, the appeal, Moundsville, the prison farm and Stephenson's death.",
          "William G. Pomeroy Foundation, \"Mamie Thurman\" marker page (West Virginia Humanities Council, 2021). Her age, the blue polka-dot dress, nine o'clock by the theater, no robbery, the bloodstains, her half-brother's doubts, the ghost, and the marker's words and place.",
          "Wikipedia, \"Mamie Thurman.\" Born 1900 in Kentucky, seven miles from Logan, the chairs and lunches at the trial, the burial records, the play.",
          "Dolores Riggs Davis, \"Does Mamie Thurman Still Walk Those Hills?\" (1999; Logan County history site, 2011). The funeral home's books, the Kentucky cemetery, and the drivers who picked up a woman.",
          "Clio, \"22 Mine Road\": she was killed elsewhere; the mountain's two names.",
          "For a full account, see F. Keith Davis, <i>The Secret Life and Brutal Death of Mamie Thurman</i>.",
          "<b>Left out on purpose:</b> how she was killed, the number of men on the list, and one theory we saw that points at a man who was never arrested or charged. Robertson is named because he was arrested and held, and the grand jury's decision about him is the center of the story.",
          "\"Logan has wondered ever since\" is ours. The caution about 22 Mine Road is ours too."],
 moreh="More ghosts and true crime", more=[("ghost.html", "The Greenbrier Ghost"), ("moundsville.html", "The West Virginia State Penitentiary"), ("booger-hole.html", "Booger Hole"), ("sodder.html", "The Sodder Children")])

ped = dict(
 file='peddler.html', title="The Murdered Peddler", acc="#e0b35a", read="4-minute read",
 search="A phone-first story page for a West Virginia museum about the murdered peddler, the most common ghost in West Virginia folklore: who the pack peddlers really were, why they were easy to rob and kill, real cases from Pocahontas and Summers counties, and the ghost tales Ruth Ann Musick collected in which the peddler comes back wanting to be found.",
 where="All over West Virginia · The 1800s and early 1900s",
 hook="West Virginia's most common ghost carries a pack on his back.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A lone man bent under a large pack walking up a mountain path at dusk toward a single lit cabin.">
    <rect width="800" height="380" fill="#14110b"/>
    <path d="M0 200 Q300 100 800 180 V380 H0z" fill="#1d1810"/>
    <path d="M100 380 Q300 300 520 250 L540 262 Q340 320 200 380z" fill="#2a241a"/>
    <g fill="#08070a"><circle cx="330" cy="246" r="10"/><path d="M322 256 h16 l6 44 h-28z"/><ellipse cx="312" cy="268" rx="20" ry="26"/><path d="M326 300 l-6 28 M338 300 l8 28" stroke="#08070a" stroke-width="6"/></g>
    <g fill="#08070a"><rect x="600" y="196" width="70" height="40"/><path d="M592 198 L635 170 L678 198z"/></g>
    <rect x="626" y="208" width="14" height="14" fill="#e0b35a"/>
  </svg>''',
 quick=["<b>Pack peddlers walked the mountains</b> selling cloth, needles and pots from house to house.",
        "<b>They traveled alone, among strangers, carrying money.</b> Some of them really were robbed and killed.",
        "<b>The folklorist Ruth Ann Musick collected more ghost stories about murdered peddlers than about anything else.</b>"],
 ch=[
  dict(id="pack", short="The Pack", h="The Man With the Pack", body=P(
    "Before there were stores up every hollow, the store came to you. It came on a man's back.",
    "A pack peddler carried cloth, needles, combs, pocketknives, shoestrings, pots, toys, even musical instruments. A full pack could weigh a hundred pounds or more. He walked from farm to farm with it, up one mountain and down the next.",
    "When he reached your gate, it was an event. The children got to watch the pack come open.",
    "Many peddlers were newcomers to America. Some were Jewish men from Russia and Germany. Many, from the 1880s on, were Syrians and Lebanese, women as well as men. Merchants in Baltimore and Cincinnati gave them goods on credit and sent them into the mountains.",
    "The ones who did well bought a horse and wagon, and then a storefront. A good many of the clothing and department stores in West Virginia's towns started out as one person with a pack.")),
  dict(id="why", short="Why Him?", h="Why Him?", body=J(P(
    "Think about how a peddler lived.",
    "He was alone. He was a stranger, and often a foreigner who spoke little English. He carried goods worth stealing and the cash from everything he had sold. He slept wherever a family would give him a bed.",
    "And he was a long way from anybody who would notice if he did not turn up."),
    BIG("If a peddler walked up a hollow and never walked back down, who was going to ask?"))),
  dict(id="real", short="It Really Happened", h="It Really Happened", body=P(
    "These are not only stories.",
    "In 1905 a Syrian pack peddler named Sine Slyman was shot and robbed in Pocahontas County. The killer got $28.",
    "Another Syrian peddler, A. Salome, had quit the road and taken up farming in Summers County. He was shot twice in the back. He left a wife and two children.",
    "And the first person to vanish at <a href=\"booger-hole.html\">Booger Hole</a>, in Clay County, was a peddler who walked up the valley and was not seen again.")),
  dict(id="tales", short="The Stories", h="The Stories", body=P(
    "Ruth Ann Musick spent years gathering ghost stories from families all over West Virginia. She gave murdered peddlers a whole section of her best-known book.",
    "In Gilmer County, they told of a judge traveling near the river who met a man with no head. The ghost said he was a murdered peddler, and he asked the judge to bring his killer to court.",
    "In Wirt County, a merchant was robbed and killed at a place called the Low Gap. After that, travelers met him there in one shape after another. A jeweler who laughed at the story went through one night and came back pale.",
    "In Calhoun County, a peddler's tin cup turned up in a newcomer's cabin. Then came howling in the night and floorboards that creaked by themselves. The neighbors finally dug under the cabin floor, and there he was.",
    "The stories have one thing in common. The peddler's ghost is not out to hurt anybody. He wants to be found, buried properly, and answered for. Musick said West Virginia's ghosts were less like monsters and more like “angels of the underdog.”")),
  dict(id="end", short="Two Endings", h="Two Endings", body=J(P(
    "A hundred years ago, a great many West Virginians knew a peddler by name. Some of those peddlers became the storekeepers on Main Street. Their grandchildren are still here."),
    BIG("The ones who made it are in the history books. The ones who didn't are in the ghost stories."),
    P("If your family tells one of these, or if your family started out with a pack, <a href=\"tell-us.html\">tell us</a>.")))],
 places=[("The book", "<i>The Telltale Lilac Bush and Other West Virginia Ghost Tales</i>, by Ruth Ann Musick. A hundred stories, with a section on murdered peddlers.", "In print since 1965"),
         ("Booger Hole", "The Clay County hollow where a peddler was the first to disappear. <a href=\"booger-hole.html\">Read the story.</a>", "Clay County"),
         ("Under your own floor", "In these tales the proof is usually hidden in the house. <a href=\"tales/under-the-hearth.html\">Under the Hearth</a> tells what people really did hide there.", "On this site")],
 sources=["e-WV: The West Virginia Encyclopedia, \"Peddlers\" and \"Lebanese and Syrians.\" What peddlers carried, the excitement of a visit, the wholesalers in Baltimore and Cincinnati, the horse and wagon, the stores they founded, and women peddlers.",
          "<i>History of Berkeley County, West Virginia</i> (1928), a peddler's biography: needles, combs, knives and shoestrings, and a pack of about 100 pounds. Another family account puts a pack at 200 pounds.",
          "William \"Skip\" Deegans, <i>Mountain Messenger</i> (Lewisburg): the killings of Sine Slyman in 1905 and A. Salome. West Virginia University's archives hold photographs of a peddler murdered in Summers County about 1914.",
          "Ruth Ann Musick, <i>The Telltale Lilac Bush</i> (University Press of Kentucky, 1965), tales 63, 64 and 66, with her notes on who told them. <b>Each is summed up here in a few lines of our own. Ask before printing them anywhere else.</b>",
          "That she collected more peddler stories than any other kind is from the publisher's description of the book. \"Angels of the underdog\" is quoted in <i>National Geographic</i>'s article on Appalachian ghost stories.",
          "The \"Why Him?\" chapter and the two closing lines are our own reasoning. That Jewish peddlers here came from Russia and Germany is general history; the encyclopedia speaks only of ethnic networks."],
 moreh="More ghosts and tales", more=[("booger-hole.html", "Booger Hole"), ("headless.html", "The Headless Man"), ("ghost.html", "The Greenbrier Ghost"), ("tales/under-the-hearth.html", "Under the Hearth")])

pages = (feud, buff, booger, mamie, ped)
for p in pages:
    if os.path.exists(p['file']):
        sys.exit('STOP: %s already exists. This script only makes new pages.' % p['file'])
for p in pages:
    open(p['file'], 'w', encoding='utf-8').write(page(p))
for p in pages:
    t = open(p['file'], encoding='utf-8').read()
    bad = [h for h in re.findall(r'href="([^"#][^"]*)"', t) if not h.startswith('http') and not os.path.exists(h.split('#')[0])]
    words = len(re.sub(r'<[^>]+>', ' ', t[t.index('<main'):t.index('</main>')]).split())
    print(p['file'], '|', words, 'words in chapters | missing links:', bad)

s = open('assets/stories.js', encoding='utf-8').read()
anchor = '  {file:"mount-hope.html",'
assert s.count(anchor) == 1 and 'hatfields.html' not in s
i = s.index(anchor); j = s.index('\n', i) + 1
rows = [(feud, 'Tug Valley', '["true"]'), (buff, 'Logan County', '["coal","true"]'), (booger, 'Clay County', '["true","ghosts"]'), (mamie, 'Logan', '["ghosts","true"]'), (ped, 'All over the state', '["ghosts","tales"]')]
add = ''.join('  {file:"%s", title:"%s", hook:"%s", room:"", label:"%s", kinds:%s, live:true},\n' % (p['file'], p['title'], p['hook'].replace('"', '\\"'), lab, k) for p, lab, k in rows)
s = s[:j] + add + s[j:]
open('assets/stories.js', 'w', encoding='utf-8').write(s)
print('story list updated')
