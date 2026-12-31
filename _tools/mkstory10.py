# Dec 31 2026: Sago and Upper Big Branch, Black Lung, Buried Alive?, the Skyline Drive-In.
# Run from the repository root:  python3 _tools/mkstory10.py
# Builds NEW pages only. It refuses to overwrite a page that already exists.
import re, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, '_tools', 'mkstory2.py'), encoding='utf-8').read()
src = src.replace("os.chdir('/home/claude/site')", "os.chdir(ROOT)")
exec(src[:src.index('mounthope = dict(')])
os.chdir(ROOT)

sago = dict(
 file='sago.html', title="Not Ancient History", acc="#e0b35a", read="6-minute read",
 search="A phone-first story page for a West Virginia museum about two recent coal mine disasters: the Sago Mine explosion of January 2006 in Upshur County, where families were wrongly told for three hours that twelve trapped miners were alive, and the Upper Big Branch explosion of April 2010 in Raleigh County, which killed 29 men and which every investigation found could have been prevented. Covers what happened, what investigators found, what changed, and the memorials.",
 where="From the Coal Mine · Sago, 2006, and Upper Big Branch, 2010",
 hook="Two mines. Forty-one men. Both in our lifetime.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A small white country church at night with its windows lit, and a dark hillside behind it with a mine opening.">
    <rect width="800" height="380" fill="#0e0d0c"/>
    <path d="M0 250 Q250 90 520 170 T800 120 V380 H0z" fill="#171513"/>
    <path d="M560 250 q40 -50 80 0z" fill="#050505"/><path d="M552 250 q48 -62 96 0" stroke="#3a342c" stroke-width="6" fill="none"/>
    <rect x="0" y="300" width="800" height="80" fill="#0a0908"/>
    <g fill="#d9d2c0"><rect x="170" y="210" width="170" height="92"/><path d="M160 212 L255 150 L350 212z"/><rect x="238" y="108" width="34" height="60"/><path d="M232 110 L255 70 L278 110z"/></g>
    <g fill="#e0b35a"><rect x="192" y="236" width="20" height="40"/><rect x="230" y="236" width="20" height="40"/><rect x="298" y="236" width="20" height="40"/><rect x="248" y="124" width="14" height="22"/></g>
    <rect x="262" y="256" width="24" height="46" fill="#3a2a1c"/>
  </svg>''',
 quick=["<b>Sago, 2006:</b> an explosion trapped a crew of miners. Their families were told they were alive. Three hours later they were told the truth. Twelve men died.",
        "<b>Upper Big Branch, 2010:</b> an explosion killed 29 men, about an hour from here. It was the worst American mine disaster in 40 years.",
        "<b>Every investigation of Upper Big Branch said the same thing.</b> It did not have to happen."],
 ch=[
  dict(id="sago", short="Sago", h="Sago: Monday Morning", body=J(P(
    "The Sago Mine was near Buckhannon, in Upshur County. That is about two hours north of Dark Holler.",
    "On Monday, January 2, 2006, about 6:30 in the morning, something exploded inside it. One man was killed by the blast. Twelve more, about 260 feet under the ground, were cut off by smoke and poison gas. Other miners who were heading in behind them made it back out.",
    "Every miner carries a small emergency air pack. The trapped men put theirs on. At least four of the packs did not work, so the men shared.",
    "They hung up a curtain to hold back the bad air, and they sat down behind it to wait. They found a sledgehammer and took turns pounding on the steel bolts in the roof, hoping somebody up top would hear. They had to take their air packs off to swing it. Nobody answered."),
    BIG("Then they prayed together, and they wrote notes to their families."),
    P("Up on the surface, the gas was so bad that the rescue teams could not go in for almost twelve hours."))),
  dict(id="hours", short="Three Hours", h="Three Hours", body=J(P(
    "The families waited at Sago Baptist Church, just down the road from the mine. They waited all of Monday and all of Tuesday.",
    "Late Tuesday night, word ran through the church: twelve of them are alive. People ran outside shouting. The church bell rang. Families hugged and sang. The news went around the world.",
    "It was wrong. The rescuers deep in the mine had reported finding twelve men. Somewhere between them and the people on the surface, the message got scrambled.",
    "The coal company's boss said later that he knew within about twenty minutes that something was off. He waited until he was sure. That took three hours.",
    "About 2:30 in the morning, the families were told. One man was alive. Eleven were dead."),
    QC("We had a miracle, and it was taken away from us.", "Anna Casto, whose cousin died in the mine, speaking to a reporter the next day"),
    P("The one who lived was Randal McCloy Jr. He was 26. He had been underground for 41 hours."))),
  dict(id="notes", short="The Notes", h="What the Notes Said", body=J(P(
    "The men at Sago died of the gas, not the blast. It put them to sleep.",
    "Some of their notes said so. They told their families it had not hurt, and that they had only gone to sleep. They said they would see them on the other side.",
    "Randal McCloy was in a coma afterward. That April he wrote a letter to the families of the other men, to tell them what their last hours had been like. He wrote that the men went quiet one at a time, and that there was nothing he could do to help them. He did not know why he was the one who lived.",
    "State investigators and the company decided that lightning had most likely set off the gas inside the mine. The miners' union did not agree.",
    "Five months after Sago, Congress passed a new mine safety law. It called for more emergency air kept underground, and for ways to find and talk to trapped miners after an accident."))),
  dict(id="ubb", short="Upper Big Branch", h="Upper Big Branch: Monday Afternoon", body=J(P(
    "Four years later it happened again, and it was worse.",
    "The Upper Big Branch mine was at Montcoal, in Raleigh County, about an hour from Dark Holler. It belonged to a company called Massey Energy.",
    "On April 5, 2010, the day after Easter, the shifts were changing. At 3:02 in the afternoon, a thousand feet underground, a cutting machine threw a spark into a pocket of gas.",
    "That alone would have been bad. But the mine was full of loose coal dust, and coal dust burns. The fire raced through it. The explosion traveled more than two miles through the tunnels."),
    BIG("Twenty-nine men were killed."),
    P("For four days, their families held on to one hope. Four men were still missing, and the mine had two rescue rooms stocked with air, food and water. Maybe they had reached one.",
    "Early on Saturday morning, searchers found them. They had not."))),
  dict(id="why", short="Preventable", h="It Could Have Been Prevented", body=J(P(
    "Three separate investigations looked at Upper Big Branch: one for the governor, one by the state, and one by the federal mine safety agency. All three came to the same answer.",
    "The cutting machine had worn-out teeth, and the water sprays that were supposed to keep it from sparking did not work. The mine was not getting enough fresh air to carry the gas away.",
    "Mines are supposed to cover loose coal dust with crushed rock, so it cannot catch fire. This one had not done enough of that.",
    "And the company had been hiding its problems. When inspectors showed up, somebody warned the men underground that they were coming. The mine kept two sets of books: one that listed its real dangers, and a cleaner one for the inspectors to read."),
    BIG("The governor's investigators said the company had run its mines in a “profoundly reckless manner.”"),
    P("The federal agency handed down a fine of $10.8 million, the biggest in its history.",
    "In 2015 a jury convicted the man who had run Massey Energy, Don Blankenship, of conspiring to break mine safety laws. The jury cleared him of the more serious charges. A judge gave him one year in prison and a $250,000 fine. That was the most the law allowed.",
    "The investigators found one more thing. They tested the lungs of the men who died. Most of those they could test showed signs of <a href=\"black-lung.html\">black lung</a>."),
    PH("Photo to come:<br>the Upper Big Branch Miners Memorial", "The memorial at Whitesville: 29 figures cut into black granite.", True)))],
 places=[("Upper Big Branch Miners Memorial", "A long wall of black granite beside the road, with the outline of a figure for each of the 29 men. It also honors the two who were hurt. Open all year. Please treat it like a grave.", "Coal River Road (Route 3), Whitesville · about an hour from Dark Holler"),
         ("The Sago miners' memorial", "It stands at the edge of the parking lot of Sago Baptist Church, where the families waited. Families still gather there every January 2.", "Sago Road, south of Buckhannon · about two hours from Dark Holler"),
         ("Closer to home", "The <a href=\"layland.html\">Layland</a> memorial remembers 112 men killed in Fayette County in 1915. At the <a href=\"beckley-mine.html\">Beckley Exhibition Coal Mine</a>, a retired miner takes you underground.", "Fayette and Raleigh counties")],
 sources=["e-WV: The West Virginia Encyclopedia, \"Sago Mine Disaster\" and \"Upper Big Branch Mine Disaster.\" The dates and times, the 41 hours, the scrambled message, lightning and the union's disagreement, the fireball that ran more than two miles, the governor's panel and its words about the company.",
          "NPR, \"Twelve Men Found Dead in West Virginia Coal Mine\" (January 4, 2006); <i>Time</i>; CNN transcript, January 4, 2006; <i>Deseret News</i> timeline. The church, the bell, the three hours, 2:30 a.m., 260 feet down, the twelve-hour wait to enter, the company boss's twenty minutes.",
          "<i>The Washington Times</i>, January 5, 2006. Anna Casto's words.",
          "Randal McCloy Jr., letter to the families, April 26, 2006, as published by the Associated Press, NPR and others. The air packs that failed, the sledgehammer, the prayer, the notes, the men going quiet one by one.",
          "Associated Press reports, January 2006, on the miners' notes. We have described them and not quoted them.",
          "Mine Improvement and New Emergency Response Act of 2006 (the MINER Act), signed June 15, 2006.",
          "U.S. Mine Safety and Health Administration, <i>Upper Big Branch</i> final report and summary (December 6, 2011); U.S. Department of Labor news release, same date. 3:02 p.m., 29 dead and two hurt, \"entirely preventable,\" the warnings about inspectors, the two sets of books, the $10.8 million fine.",
          "West Virginia Office of Miners' Health, Safety and Training, report of investigation (February 23, 2012); NPR, April 9, 2011. The cutting machine's worn teeth and broken sprays, the coal dust and the rock dust.",
          "PBS NewsHour, April 10, 2010; Associated Press, April 2010. The four missing men, the rescue rooms, the four days.",
          "U.S. Department of Justice news release, April 6, 2016, and Associated Press coverage of the sentencing. The conviction, the acquittals, the sentence.",
          "Associated Press, July 27, 2012, on the memorial's dedication: at least 17 of the men whose lungs could be tested had signs of black lung.",
          "Upper Big Branch Miners Memorial (ubbminersmemorial.com); Historical Marker Database; LOOTPRESS, January 2, 2023, for where the Sago memorial stands.",
          "<b>What we left out on purpose:</b> the names of the men who died. Their families live nearby."],
 moreh="More from the Coal Mine", more=[("black-lung.html", "Black Lung: The Slow Disaster"), ("layland.html", "Waiting at the Mouth of the Mine"), ("monongah.html", "The Hill of Coal"), ("minewars.html", "The Mine Wars")])

lung = dict(
 file='black-lung.html', title="The Slow Disaster", acc="#9fb4c7", read="5-minute read",
 search="A phone-first story page for a West Virginia museum about black lung disease: what coal dust does to a miner's lungs, the 1969 strike in which every coal miner in West Virginia walked off the job to get the disease recognized, the federal law that followed, how hard it is to win a claim, and why the disease has come back in younger miners.",
 where="From the Coal Mine · West Virginia, 1968 to today",
 hook="Explosions make the news. This kills more.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A crowd of miners in hard hats seen from behind, walking toward a domed capitol building under a gray sky.">
    <rect width="800" height="380" fill="#12151a"/>
    <rect width="800" height="240" fill="#1b212a"/>
    <g fill="#2b3440"><rect x="300" y="150" width="200" height="90"/><rect x="250" y="180" width="300" height="60"/><path d="M350 150 Q400 70 450 150z"/><rect x="394" y="62" width="12" height="30"/></g>
    <g fill="#0a0c0f">
      <circle cx="80" cy="300" r="26"/><rect x="50" y="318" width="60" height="62"/><path d="M50 296 h60 v-8 q-30 -26 -60 0z"/>
      <circle cx="200" cy="290" r="24"/><rect x="172" y="308" width="56" height="72"/><path d="M172 286 h56 v-8 q-28 -24 -56 0z"/>
      <circle cx="320" cy="304" r="27"/><rect x="289" y="322" width="62" height="58"/><path d="M289 300 h62 v-8 q-31 -26 -62 0z"/>
      <circle cx="450" cy="292" r="25"/><rect x="421" y="310" width="58" height="70"/><path d="M421 288 h58 v-8 q-29 -24 -58 0z"/>
      <circle cx="580" cy="302" r="26"/><rect x="550" y="320" width="60" height="60"/><path d="M550 298 h60 v-8 q-30 -26 -60 0z"/>
      <circle cx="710" cy="290" r="24"/><rect x="682" y="308" width="56" height="72"/><path d="M682 286 h56 v-8 q-28 -24 -56 0z"/>
    </g>
  </svg>''',
 quick=["<b>Black lung comes from breathing coal dust,</b> year after year. It scars the lungs. There is no cure.",
        "<b>In 1969, every coal miner in West Virginia walked off the job</b> until the state agreed the disease was real. It started with miners and doctors from right around here.",
        "<b>The disease was nearly beaten. Then it came back,</b> and now it is showing up in younger men."],
 ch=[
  dict(id="dust", short="The Dust", h="What the Dust Does", body=J(P(
    "A coal mine is full of dust too fine to see. A miner breathes it in every shift. It settles deep in his lungs, and it stays there.",
    "Over the years the lungs scar and stiffen. First he gets winded on the stairs. Then he cannot walk to the mailbox. Then he cannot lie down flat to sleep.",
    "Doctors call it coal workers' pneumoconiosis. Miners call it black lung."),
    BIG("It cannot be cured, and it does not stop when a man leaves the mine."),
    P("Since 1968 it has killed more than 76,000 American miners. That is far more than every mine explosion put together."))),
  dict(id="asthma", short="“Miner's Asthma”", h="“Miner's Asthma”", body=P(
    "For most of a century, miners were told there was nothing wrong with them.",
    "The cough was called “miner's asthma.” Many doctors said it was a normal part of the job, or that a man was faking to get money. Government doctors studied it three times between 1924 and 1945, and nothing changed.",
    "Britain agreed in 1943 that the dust was to blame, and began paying miners who had it. In West Virginia, a miner with ruined lungs got nothing. One doctor told the governor in 1968 that only four miners in the state's whole history had ever been paid for it.",
    "For 26 years, miners asked their own union to take up the fight. The union's leaders put them off.")),
  dict(id="strike", short="The Strike", h="Three Doctors and a Strike", body=J(P(
    "In November 1968, a mine at Farmington, in the northern part of the state, blew up and killed 78 men. People who had never thought about coal mining were suddenly paying attention.",
    "Miners here in Fayette County went looking for doctors who would tell the truth. They found three. Dr. I. E. Buff was a heart doctor in Charleston. Dr. Donald Rasmussen tested miners' lungs in Beckley. Dr. Hawey Wells was a doctor in Morgantown.",
    "The three of them spoke in union halls, schools and churches, telling rooms full of miners what the dust was doing to them. At the first meetings, maybe 25 people came.",
    "That December, a small group of miners met in Montgomery, on the Kanawha River, and started the Black Lung Association. Their own union's leaders were against it. They hired a lawyer to write a bill.",
    "On February 18, 1969, the 282 men at a mine in Raleigh County walked off the job. They were not asking for a raise. They wanted the state to say black lung was real, and to pay the men who had it.",
    "Within days the strike had spread across southern West Virginia. Eight days in, 2,000 miners marched on the Capitol in Charleston. The governor came out and promised them a bill later on. They went inside to talk to the lawmakers themselves.",
    "When the lawmakers offered a weak bill, the rest of the state's miners walked out too."),
    BIG("More than 40,000 men. Every coal mine in West Virginia was shut."),
    P("The lawmakers passed a stronger bill. The governor signed it in March, and the miners went back to work."),
    PH("Photo to come:<br>miners at the Capitol, 1969", "West Virginia Archives and History has photographs of the 1969 march.", True))),
  dict(id="law", short="The Law", h="The Law", body=P(
    "Washington followed West Virginia. At the end of 1969, Congress passed a mine safety law for the whole country. For the first time there was a legal limit on how much dust a miner could be made to breathe. The law also set up monthly payments for miners who could no longer work, and for the widows of men the dust had killed.",
    "The president wavered about signing it. Miners across West Virginia started walking out again. He signed.",
    "It worked. In the 1970s, about one in three longtime miners had black lung. By the 1990s it was fewer than one in twenty.",
    "Getting paid was another matter. A miner has to prove his case, and the coal company that owes the money usually fights it, with its own doctors and its own lawyers. Most claims are turned down the first time. Dr. Rasmussen, who examined miners for the government for decades, said ten or twelve years of appeals was not unusual.",
    "Some men did not live to see the end of their own case.")),
  dict(id="back", short="It Came Back", h="It Came Back", body=J(P(
    "Around 2000, doctors began seeing something they thought was over. Black lung was rising again, and the worst cases were in West Virginia, Kentucky and Virginia.",
    "The reason is rock. The thick seams of coal are mostly mined out. To reach the thin ones, the machines grind through more rock, and that rock is full of silica. It is the same dust that killed the tunnel workers at <a href=\"hawksnest.html\">Hawks Nest</a>, and it does its damage faster than coal dust does."),
    BIG("Today about one in three longtime miners in these three states has black lung. It is as bad as it was before the law."),
    P("And it is hitting younger men. When investigators tested the lungs of the miners killed at <a href=\"sago.html\">Upper Big Branch</a> in 2010, most of them showed signs of it.",
    "In 2024 the government wrote a new rule that would cut in half the silica dust a miner can be made to breathe. It was supposed to start in April 2025. It has been put off at least four times. As of December 2026 it still is not being enforced, and the mine safety agency has proposed rewriting parts of it.",
    "Some of the people asking for that rule are our neighbors. Members of the Fayette County Black Lung Association have gone to Washington to ask for it in person. The New River Health Breathing Center, a black lung clinic, is here in Fayette County too.")))],
 places=[("Hawks Nest", "The overlook above the tunnel where silica dust killed hundreds of workers in the 1930s. <a href=\"hawksnest.html\">Read the story</a> before you go.", "Ansted · about 30 minutes from Dark Holler"),
         ("Beckley Exhibition Coal Mine", "Ride into a real mine with a retired miner. Ask him about the dust.", "Beckley · about 25 minutes from Dark Holler · open April to November"),
         ("If you or someone in your family worked in the mines", "A black lung clinic can test your breathing and help with a claim. The New River Health Breathing Center and Black Lung Clinic is in Fayette County.", "Fayette County")],
 sources=["e-WV: The West Virginia Encyclopedia, \"Black Lung Movement,\" by Paul H. Rakes. \"Miner's asthma,\" the three government studies, Britain in 1943, the union's delay from 1942 to 1968, Farmington, the Fayette County miners and the doctors, Montgomery in December 1968, the 282 men on February 18, the 2,000 at the Capitol, the 40,000, the federal law.",
          "West Virginia Public Broadcasting, \"February 18, 1969: Against UMWA Wishes, Raleigh Co. Miners Protest to Have Black Lung Recognized\"; Clio, \"Black Lung Strike of 1969\" (the East Gulf mine; Governor Arch Moore signing the bill).",
          "West Virginia Archives and History, newspaper coverage of the 1969 march, which places Dr. Buff in Charleston, Dr. Rasmussen in Beckley and Dr. Wells in Morgantown.",
          "<i>Southern Exposure</i>, \"Too Sick to Work, Too Young to Die\" (1984): a founding member remembers that 25 people would have covered the first meetings. <i>Monthly Review</i>: Dr. Buff's count of four miners ever paid.",
          "JSTOR Daily, \"The Militant Miners Who Exposed the Horrors of Black Lung.\" The president's wavering and the second wave of walkouts.",
          "NPR, \"Black Lung Compensation an Uphill Battle for Miners\" (April 27, 2010), for Dr. Rasmussen on ten to twelve years of appeals. U.S. Government Accountability Office, report GAO-10-7 (2009): most claims are denied at first.",
          "National Institute for Occupational Safety and Health: more than 76,000 deaths since 1968; the rise since about 2000. The one-in-three figure is from the institute's findings as reported by NPR and Frontline on August 5, 2026. An earlier study, in 2018, found one in five, and some news stories still use that number.",
          "Associated Press, July 27, 2012: at least 17 of the Upper Big Branch miners whose lungs could be tested showed signs of black lung.",
          "West Virginia Watch, April 9, 2026, and the Federal Register, April 6 and November 12, 2026, on the silica rule and its delays. <b>This part of the page will go out of date.</b> Check it before launch.",
          "West Virginia Watch (carried by Yahoo News), on members of the Fayette County Black Lung Association at the U.S. Senate."],
 moreh="More from the Coal Mine", more=[("hawksnest.html", "Hawks Nest"), ("sago.html", "Not Ancient History"), ("layland.html", "Waiting at the Mouth of the Mine"), ("minewars.html", "The Mine Wars")])

buried = dict(
 file='buried-alive.html', title="Buried Alive?", acc="#bda6e6", read="4-minute read",
 search="A phone-first story page for a West Virginia museum about the 1800s fear of being buried alive: why the fear was reasonable, the safety coffins with bells, tubes and ladders that inventors patented, whether one ever saved anybody, the myth that 'saved by the bell' comes from graveyards, and how mountain families who sat up with their dead were doing the same job.",
 where="From the Cemetery · The 1800s",
 hook="If you wake up in your coffin, pull the cord.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A grave at night with a small bell hanging on a post above it. A cord runs from the bell down into the ground.">
    <rect width="800" height="380" fill="#0e0c14"/>
    <circle cx="640" cy="80" r="30" fill="#cfcabd" opacity=".8"/>
    <path d="M0 290 Q400 250 800 290 V380 H0z" fill="#08070a"/>
    <path d="M250 300 Q400 262 550 300z" fill="#15121c"/>
    <path d="M300 300 V190 q40 -44 80 0 V300z" fill="#2a2633"/>
    <g stroke="#6b6478" stroke-width="6" fill="none"><path d="M470 300 V150 H520"/></g>
    <path d="M506 156 q14 -4 28 0 l6 34 h-40z" fill="#bda6e6"/><circle cx="520" cy="196" r="5" fill="#bda6e6"/>
    <path d="M520 150 V300" stroke="#8a8296" stroke-width="2" stroke-dasharray="5 5"/>
  </svg>''',
 quick=["<b>In the 1800s, people were truly afraid of waking up in a coffin.</b> Doctors could not always tell if someone was dead.",
        "<b>Inventors sold “safety coffins”</b> with bells, air tubes, even ladders.",
        "<b>There is no record that one ever saved anybody.</b>"],
 ch=[
  dict(id="fear", short="The Fear", h="A Reasonable Fear", body=J(P(
    "Two hundred years ago, there was no machine to check for a heartbeat. A doctor might hold a mirror under your nose and look for fog. Plenty of people were buried without a doctor looking at them at all.",
    "And some sicknesses could make a living person look dead: cold, still, hardly breathing. Newspapers printed story after story of people waking up in their coffins. Most were never proven, but people believed them.",
    "George Washington was afraid of it. On the night he died, in 1799, he made his secretary promise that his body would not go into the tomb for at least two days.",
    "In 1844, Edgar Allan Poe wrote a story about a man with this fear who builds himself a tomb with a bell rope running into the coffin. By 1891 doctors had a name for it: taphophobia, the fear of the grave."))),
  dict(id="inventors", short="The Inventors", h="The Inventors", body=J(P(
    "Where there is a fear, somebody will sell you a cure.",
    "In 1798, a German priest suggested running a cord from every coffin to the church bells.",
    "In 1822, a German doctor built a coffin with a feeding tube and had himself buried in it to prove it worked. He stayed under for hours, and had a meal passed down to him.",
    "In 1843, a man in Baltimore who made musical instruments patented a coffin with a spring lid that flew open if the body moved. It would have worked fine, right up until somebody shoveled dirt on top of it.",
    "In 1868, a man named Franz Vester, of Newark, New Jersey, patented the one most people picture. A square tube ran from the coffin up through the grave. It had a ladder inside, and a cord from the dead person's hand to a bell on top. If you woke up, you could climb out. If you were too weak, you could ring.",
    "His design had one more feature. Anybody could look down the tube at your face. Once it was clear you were truly dead, the tube could be pulled out and used on the next grave."),
    BIG("In Germany alone, more than thirty kinds of safety coffin were patented."),
    PH("Picture to come:<br>the 1868 patent drawing", "U.S. Patent 81,437, Franz Vester's “Improved Burial-Case.” Old patent drawings are free to use."))),
  dict(id="work", short="Did It Work?", h="Did One Ever Save Anybody?", body=P(
    "No. Not that anyone can find.",
    "Some safety coffins were built and sold. But a museum that studied them found no sign that anyone was ever actually buried in one, let alone rescued from one.",
    "Many of the designs would not have worked anyway. Some inventors gave the buried person a bell and forgot to give him air.",
    "Germany tried something else. Towns built “waiting mortuaries,” where the dead were laid out and watched by attendants for days, until there could be no doubt. In one German state, around a million bodies passed through them. Not one woke up.",
    "And every bell had the same problem. It only worked if somebody was close enough to hear it.")),
  dict(id="bell", short="Saved by the Bell", h="“Saved by the Bell”", body=P(
    "You may have heard that this is where we get “saved by the bell” and “dead ringer,” and that the “graveyard shift” was the man who sat up all night listening.",
    "It is a good story, and it is not true. It comes from an email that went around in 1999.",
    "“Saved by the bell” is from boxing. A fighter who is about to lose is saved when the bell ends the round. “Dead ringer” comes from horse racing. A ringer was a fast horse slipped into a race under a slow horse's name.",
    "Nobody was ever saved by a graveyard bell, so nobody ever needed a phrase for it.")),
  dict(id="mountains", short="In the Mountains", h="In the Mountains, Somebody Sat Up", body=J(P(
    "Mountain families did not buy safety coffins. They had an older way.",
    "When somebody died, the body stayed home. It was washed and dressed and laid out in the front room, and neighbors took turns sitting with it all night, sometimes two nights. It was called sitting up with the dead.",
    "People did it out of respect and to keep the family company. But it was also a watch. If the dead person so much as twitched, a dozen people would see it.",
    "Even so, the mountains have their own story. In Pikeville, Kentucky, just over the state line, a young woman named Octavia Hatcher died in 1891. The legend says she had only fallen into a deep sleep, and that her husband dug her up days later and found she had woken in the coffin.",
    "Historians in Pikeville say there is no record of any of it: no sleeping sickness, no digging up. But her husband is said to have had his own coffin built so it could be opened from the inside."),
    BIG("The story may not be true. The fear was.")))],
 places=[("The Bell", "It is in the Cemetery here at Dark Holler: a grave with a cord running into the ground. Go ahead and pull it.", "Inside Dark Holler"),
         ("Octavia Hatcher's grave", "A tall monument with her statue on top, on the hill above town. People say the statue used to turn its back on Pikeville. The family put a fence around it.", "Pikeville Cemetery, Pikeville, Kentucky · about two and a half hours from Dark Holler"),
         ("An old family cemetery", "Look from the road, and <a href=\"cemetery.html\">learn to read the stones</a> before you go.", "All over Fayette County")],
 sources=["History.com, \"Buried Alive: Inside the 19th-Century Panic,\" by Christopher Klein. Burials with no doctor, sicknesses that looked like death, the newspaper stories, the 1843 Baltimore patent, the waiting mortuaries, the word taphophobia in 1891.",
          "Australian Museum, \"Safety coffins.\" Washington's request, the 1822 demonstration, more than thirty German patents, the missing air tubes, and the finding that there is no sign anyone was ever buried in one.",
          "<i>Smithsonian</i> magazine (sponsored article), \"People Feared Being Buried Alive So Much They Invented These Special Safety Coffins.\" Poe's story; U.S. Patent 81,437, granted to Franz Vester on August 25, 1868.",
          "Wikipedia, \"Safety coffin.\" The 1798 priest; the reusable viewing tube. The detail of the meal passed down in 1822 is from here.",
          "A medical journal review of premature burial (PubMed Central, article PMC10752835), on the German waiting mortuaries: about a million bodies in one state, and none revived. We read a summary; check the article.",
          "Mental Floss, \"Why We Say 'Saved by the Bell'\"; World Wide Words; AAP FactCheck. Boxing, horse racing, and the 1999 email.",
          "Sitting up with the dead: AppalachianHistory.net, \"An Old Time Appalachian Burial\"; NCpedia, \"Burial Customs.\" That it also worked as a watch is our own point, not one we found in a source.",
          "Octavia Hatcher: Clio, \"Octavia Hatcher Grave at Pikeville Cemetery,\" which quotes the local history group saying there are no records; RoadsideAmerica; American Hauntings. The husband's coffin is told as legend."],
 moreh="More from the Cemetery", more=[("cemetery.html", "The Family Cemetery"), ("omens.html", "Death Omens"), ("headless.html", "The Headless Man"), ("moonshine.html", "Moonshine")])

sky = dict(
 file='skyline.html', title="Hank's Last Stop", acc="#f2805f", read="3-minute read",
 search="A phone-first story page for a West Virginia museum about the Skyline Drive-In at Hilltop, just outside Oak Hill, West Virginia, the roadside restaurant where an Oak Hill police officer said Hank Williams's driver told him he pulled in and found the singer dead on New Year's morning 1953, and how that differs from the driver's own later account of a gas station in town.",
 where="Five minutes from Dark Holler · Hilltop, New Year's Day 1953",
 hook="Everybody agrees the ride ended in Oak Hill. Not everybody agrees on where.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A small white roadside diner before dawn with one lit window, and a long pale convertible parked in the gravel lot.">
    <rect width="800" height="380" fill="#10121a"/>
    <rect y="230" width="800" height="150" fill="#0a0b10"/>
    <rect x="420" y="150" width="260" height="110" fill="#d9d2c0"/><rect x="410" y="138" width="280" height="16" fill="#8a3b2c"/>
    <rect x="470" y="96" width="160" height="40" fill="#1a1c26" stroke="#f2805f" stroke-width="3"/>
    <rect x="450" y="180" width="50" height="36" fill="#e0b35a"/><rect x="530" y="180" width="50" height="36" fill="#23242e"/><rect x="610" y="190" width="34" height="70" fill="#8a3b2c"/>
    <g fill="#9fc4dc"><path d="M90 270 q10 -30 60 -32 h110 q50 2 70 32z"/><rect x="70" y="268" width="290" height="26" rx="10"/></g>
    <circle cx="130" cy="296" r="18" fill="#08080b"/><circle cx="300" cy="296" r="18" fill="#08080b"/>
  </svg>''',
 quick=["<b>The Skyline Drive-In is a little roadside restaurant at Hilltop,</b> two miles south of Oak Hill. Its sign says “Hank's Last Stop.”",
        "<b>An Oak Hill police officer said this is where the driver found Hank Williams dead.</b>",
        "<b>The driver later told it differently.</b> Both could be true."],
 ch=[
  dict(id="place", short="The Place", h="The Little White Building", body=J(P(
    "Drive south out of Oak Hill on Route 16 and in about two miles you come to Hilltop. On the right is a small white block building with a hand-painted sign.",
    "It is a drive-in restaurant, the kind where you once ate in your car. It has had a lot of names over the years. People around here have always called it the same thing, no matter what the sign said."),
    BIG("Hank's Last Stop."),
    P("The owners finally painted that on the sign, too."),
    PH("Photo to come:<br>the Skyline Drive-In and its sign", "The Skyline Drive-In, Hilltop."))),
  dict(id="officer", short="The Officer", h="What the Officer Said", body=P(
    "Before dawn on New Year's Day, 1953, a baby blue Cadillac was coming north on this road. A 17-year-old named Charles Carr was driving. <a href=\"hank.html\">Hank Williams</a> was lying in the back seat under a blanket.",
    "The Oak Hill police officer who looked into the death was a man named Howard Janney. He said later that Carr told him what happened next.",
    "Carr pulled over at the Skyline. He looked in the back, and Hank was dead. It was there in the parking lot that he found out, and he went to somebody who worked at the Skyline for help.")),
  dict(id="driver", short="The Driver", h="What the Driver Said", body=P(
    "Charles Carr told the story for sixty years, and his own version went a little differently.",
    "He said he was somewhere between Mount Hope and Oak Hill when he noticed Hank's blanket had slipped off. He reached back to fix it. Hank's hand was stiff and cold.",
    "He pulled into a cut-rate gas station. A man of about fifty came out, looked into the back seat, and told him he had a problem. The man pointed him toward the hospital in Oak Hill, six miles on.",
    "At the edge of town, Carr stopped again, at a Pure Oil station. The owner, Glenn Burdette, called the police chief. That gas station is the one in most of the books. It is gone now.",
    "A doctor at the Beckley hospital told yet another story. He said Carr had stopped there first, fifteen miles back, and asked him to look at Hank.")),
  dict(id="so", short="So Was It Here?", h="So Was It Here?", body=J(P(
    "Nobody can prove it, and we won't pretend to.",
    "But look at a map. Hilltop is on the road between Mount Hope and Oak Hill, which is right where Carr said he was. He said he stopped once out on the road and once more in town. The officer's story and the driver's story may be two halves of the same morning."),
    BIG("What is certain is this: the Cadillac came up this road, past this building, with Hank Williams in the back seat."),
    P("The Skyline is still open. You can sit down, order something, and think it over.")))],
 places=[("The Skyline Drive-In", "A bar and restaurant with good food and friendly folks. A copy of Hank's death certificate has hung on the wall inside. Hours change, so call ahead.", "Route 16 (Legends Highway), Hilltop · 304-469-1025 · about 5 minutes from Dark Holler"),
         ("The Hank Williams memorial", "The fans' plaque marking the last stop on his last tour.", "Main Street, Oak Hill · about a minute from Dark Holler"),
         ("The whole story", "<a href=\"hank.html\">The Last Ride</a> tells how Hank came to be on that road.", "On this site")],
 sources=["Wikipedia, \"Death of Hank Williams,\" which gathers the accounts: Officer Howard Janney placing the discovery in the Skyline's parking lot; Carr's account to Peter Cooper of <i>The Tennessean</i> (the blanket, the cut-rate station, six miles to the hospital); Glenn Burdette's Pure Oil station and Police Chief O. H. Stamey, from Colin Escott's biography <i>Hank Williams</i>; Dr. Leo Killorn of the Beckley hospital. <b>Read Escott's book before any of this goes on a sign.</b>",
          "RoadsideAmerica.com, \"Skyline Drive-In: Hank's Last Stop.\" The building, the sign, the death certificate on the wall (reported in 2013), the phone number.",
          "West Virginia Hot Dog Blog, \"Skyline Drive In (Hank's Last Stop)\" (October 2019). The many names, what locals call it, and that most accounts say Pure Oil while local memory says the Skyline.",
          "Southern West Virginia Online (February 13, 2026). Still open.",
          "Two sources give two different street numbers on Legends Highway (6329 and 9325), so the page gives none. The times given for the stop also differ, from 5:30 to 6:30 in the morning, so the page says \"before dawn.\"",
          "That Hilltop lies between Mount Hope and Oak Hill is from the map. Putting the two accounts together is our own reading. No source says it."],
 moreh="More from around Oak Hill", more=[("hank.html", "The Last Ride"), ("mount-hope.html", "The Town That Burned in a Morning"), ("612.html", "The Hole on 612"), ("whipple.html", "The Whipple Company Store")])

pages = (sago, lung, buried, sky)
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
def after(anchor, line):
    global s
    assert s.count(anchor) == 1, anchor
    i = s.index(anchor); j = s.index('\n', i)
    old = s[i:j].rstrip()
    if not old.endswith(','): old += ','   # the last entry in the list has no comma
    s = s[:i] + old + '\n' + line + s[j + 1:]
assert 'sago.html' not in s
after('  {file:"fire.html",',
      '  {file:"sago.html",          title:"Not Ancient History", hook:"Two mines. Forty-one men. Both in our lifetime.", room:"mine", kinds:["coal","true"], live:true},\n'
      '  {file:"black-lung.html",    title:"The Slow Disaster", hook:"Explosions make the news. This kills more.", room:"mine", kinds:["coal","true"], live:true},\n')
after('  {file:"cemetery.html",',
      '  {file:"buried-alive.html", title:"Buried Alive?", hook:"If you wake up in your coffin, pull the cord.", room:"cemetery", kinds:["true"], live:true},\n')
after('  {file:"hank.html",',
      '  {file:"skyline.html",  title:"Hank\'s Last Stop", hook:"Everybody agrees the ride ended in Oak Hill. Not everybody agrees on where.", room:"", label:"Hilltop", kinds:["true"], live:true},\n')
open('assets/stories.js', 'w', encoding='utf-8').write(s)
print('story list updated:', s.count('{file:"') - s.count('// {file:"'), 'stories')
