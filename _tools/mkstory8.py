# Moundsville penitentiary story page.
import re, os
src = open('/home/claude/site_tools/mkstory2.py', encoding='utf-8').read()
exec(src[:src.index('mounthope = dict(')])
os.chdir('/home/claude/site')

mv = dict(
 file='moundsville.html', title="The Penitentiary at Moundsville", acc="#8fc0ea", read="4-minute read",
 search="A phone-first story page for a West Virginia museum about the West Virginia Penitentiary at Moundsville: the stone prison built like a castle after the Civil War, its five-by-seven-foot cells, the ninety-four men executed there, the New Year's Day riot of 1986, the court ruling that closed it in 1995, and the ghost stories and tours today.",
 where="Three and a half hours from Dark Holler · Moundsville, in the Northern Panhandle",
 hook="A court called the cells cruel. It took nine more years to empty them.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A long stone prison built like a castle, with round towers, notched battlements and narrow windows, under a night sky.">
    <rect width="800" height="380" fill="#0e1016"/>
    <rect x="0" y="190" width="800" height="130" fill="#4a4a4f"/>
    <g fill="#4a4a4f"><rect x="330" y="110" width="140" height="210"/><rect x="60" y="150" width="60" height="170"/><rect x="680" y="150" width="60" height="170"/></g>
    <g fill="#0e1016"><rect x="0" y="178" width="20" height="14"/><rect x="40" y="178" width="20" height="14"/><rect x="140" y="178" width="20" height="14"/><rect x="180" y="178" width="20" height="14"/><rect x="220" y="178" width="20" height="14"/><rect x="260" y="178" width="20" height="14"/><rect x="300" y="178" width="20" height="14"/><rect x="480" y="178" width="20" height="14"/><rect x="520" y="178" width="20" height="14"/><rect x="560" y="178" width="20" height="14"/><rect x="600" y="178" width="20" height="14"/><rect x="640" y="178" width="20" height="14"/><rect x="760" y="178" width="20" height="14"/><rect x="350" y="100" width="20" height="14"/><rect x="390" y="100" width="20" height="14"/><rect x="430" y="100" width="20" height="14"/></g>
    <g fill="#0e1016"><rect x="160" y="220" width="8" height="40"/><rect x="220" y="220" width="8" height="40"/><rect x="280" y="220" width="8" height="40"/><rect x="520" y="220" width="8" height="40"/><rect x="580" y="220" width="8" height="40"/><rect x="640" y="220" width="8" height="40"/><path d="M380 320 V250 Q400 228 420 250 V320z"/></g>
    <rect x="396" y="150" width="8" height="40" fill="#8fc0ea"/>
    <rect x="0" y="320" width="800" height="60" fill="#08090c"/>
  </svg>''',
 quick=["<b>West Virginia built its first state prison to look like a castle.</b> The walls are 24 feet high.",
        "<b>Each cell was five feet by seven.</b> Ninety-four men were put to death here.",
        "<b>After a riot in 1986, a court ruled the cells were cruel.</b> The prison closed in 1995. Now you can take a tour, or hunt ghosts in it all night."],
 ch=[
  dict(id="castle", short="A Castle", h="A Castle for a New State", body=J(P(
    "When West Virginia became a state in 1863, it did not have a prison. Men who broke the law were kept in county jails.",
    "In 1866 the legislature put up $50,000 to build one at Moundsville, on the Ohio River. Prisoners were being held there by the next year. The great stone buildings took ten years, and were finished in 1876.",
    "It was built to frighten. The style is called Gothic: towers, notched battlements like a castle, tall narrow windows. The front wall runs for three city blocks. It is 24 feet high and six feet thick at the bottom.",
    "Straight across the street is something far older: the Grave Creek Mound, a burial mound the town is named for."),
    PH("Photo to come:<br>the front wall of the penitentiary", "The West Virginia Penitentiary on Jefferson Avenue, Moundsville.", True))),
  dict(id="cells", short="Five by Seven", h="Five Feet by Seven", body=J(P(
    "There were 840 cells for men and 32 for women, stacked in tiers."),
    BIG("Each cell was five feet wide and seven feet long."),
    P("Lie down on a twin bed. That is most of the floor.",
    "The men worked. In the early years they made brooms, whips and clothing. Later it was soap, paint and tobacco, and after that the state's license plates and road signs.",
    "It was always too full. In 1947 the women were sent away to a prison of their own, in an old hotel at <a href=\"pence-springs.html\">Pence Springs</a>. A new section, thirty years in the building, doubled the size of the place in 1959. At its fullest it held more than two thousand men."))),
  dict(id="death", short="The Death House", h="The Gallows and the Chair", body=P(
    "From 1899 to 1959, West Virginia carried out its death sentences here. Ninety-four men were executed. Eighty-five were hanged.",
    "In 1951 the state changed to the electric chair. The chair was built by a prisoner, a man named Paul Glenn. The inmates called it Old Sparky. Nine men died in it.",
    "The last was Elmer Bruner, on April 3, 1959. West Virginia did away with the death penalty in 1965, and has not had one since.",
    "The chair is still there. It is on the tour.")),
  dict(id="riot", short="1986", h="New Year's Day, 1986", body=P(
    "By the 1970s the prison was old, crowded and dangerous. There was a deadly riot in 1973. In November 1979, fifteen prisoners broke out through the front, and a state trooper was shot and killed. A judge took control of the prison away from the state.",
    "On New Year's Day 1986, about twenty inmates stormed the dining hall and took members of the staff hostage. They held the prison for two days. The governor, Arch Moore, came and met with them. The hostages were let go without serious injury. Three inmates were killed by other inmates.",
    "That same year the state Supreme Court ruled that locking men in those five-by-seven cells, in those conditions, was cruel and unusual punishment.",
    "It still took nine years to build somewhere else to put them. The penitentiary closed on March 27, 1995. The prisoners were moved to a new prison at Mount Olive, here in Fayette County.")),
  dict(id="ghosts", short="The Shadow Man", h="The Shadow Man", body=J(P(
    "Any list of the most haunted places in America has this prison on it.",
    "The best-known ghost is called the Shadow Man: a tall, dark shape seen standing in the corridors. Visitors, guides and ghost hunters have all reported him, and some say they have his picture.",
    "The other famous spot is a basement room the prisoners called the Sugar Shack. It was the indoor recreation room, where men were sent in bad weather, and where the fights and the gambling happened. One guide who started the job a skeptic said he felt something press on his shoulder as he walked through it."),
    P("The prison is not empty in the daytime either. Police and prison officers from all over come here to train, and once a year they stage a mock prison riot inside the walls."),
    PH("Photo to come:<br>a cell block inside the penitentiary", "A cell block at Moundsville.")))],
 places=[("Take the tour", "The guided day tour lasts 90 minutes and takes all ages. You can step into a cell and see the electric chair. There are also evening tours and all-night ghost hunts for adults. Check the days and prices before you go.", "818 Jefferson Avenue, Moundsville · 304-845-6200 · about 3½ hours from Dark Holler"),
         ("Across the street", "The Grave Creek Mound, a burial mound built long before there was a West Virginia.", "Moundsville"),
         ("Closer to home", "The women's prison that took Moundsville's overflow was an old hotel at <a href=\"pence-springs.html\">Pence Springs</a>, about an hour from Dark Holler.", "Summers County")],
 sources=["e-WV: The West Virginia Encyclopedia, \"Moundsville Penitentiary,\" by Stan Bumgardner. No prison in 1863, the $50,000, the Gothic style, three city blocks, 840 and 32 cells, the prisoners' work, the women moved in 1947, the 1959 section, the riots and the judge, Mount Olive, tours and the mock riot.",
          "Wikipedia, \"West Virginia Penitentiary.\" Finished in 1876, the wall's height and thickness, the 94 executions (85 hanged, 9 electrocuted), Paul Glenn and Old Sparky, Elmer Bruner, the 1979 escape, the 1986 riot, the court ruling, March 27, 1995.",
          "Society of Architectural Historians, SAH Archipedia, \"West Virginia State Penitentiary.\" More than 2,000 inmates at its fullest. This source counts 104 executions; most others say 94, and we followed those.",
          "TribLive, \"History and mystery merge at former West Virginia Penitentiary in Moundsville\" (2023), and the Pittsburgh Post-Gazette (2015), for the Shadow Man, the Sugar Shack and the guide's story. West Virginia Penitentiary Tours, for the tours, address and phone.",
          "Accounts of the 1986 riot give different numbers of hostages, from seven to sixteen. We have not given a number."],
 moreh="More haunted places", more=[("pence-springs.html", "The Hotel That Became a Prison"), ("asylum.html", "The Lunatic Asylum"), ("shawnee.html", "Lake Shawnee"), ("glen-ferris.html", "The Colonel of Glen Ferris")])

open(mv['file'], 'w', encoding='utf-8').write(page(mv))
t = open(mv['file'], encoding='utf-8').read()
print(len(t), 'chars; missing links:', [h for h in re.findall(r'href="([^"#][^"]*)"', t) if not h.startswith('http') and not os.path.exists(h)])
s = open('assets/stories.js', encoding='utf-8').read()
assert 'moundsville.html' not in s
a = '  {file:"pence-springs.html",'
i = s.index(a); j = s.index('\n', i) + 1
s = s[:j] + '  {file:"moundsville.html",   title:"The Penitentiary at Moundsville", hook:"A court called the cells cruel. It took nine more years to empty them.", room:"", label:"Moundsville", kinds:["ghosts","true"], live:true},\n' + s[j:]
open('assets/stories.js', 'w', encoding='utf-8').write(s)
k = open('pence-springs.html', encoding='utf-8').read()
a = "inside the men's penitentiary at Moundsville."
if k.count(a) == 1:
    open('pence-springs.html', 'w', encoding='utf-8').write(k.replace(a, "inside the men's penitentiary at <a href=\"moundsville.html\">Moundsville</a>."))
    print('linked from pence-springs')
