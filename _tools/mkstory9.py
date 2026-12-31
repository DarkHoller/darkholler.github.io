# Lewisburg: the General Lewis Inn and Droop Mountain Battlefield.
import re, os
src = open('/home/claude/site_tools/mkstory2.py', encoding='utf-8').read()
exec(src[:src.index('mounthope = dict(')])
os.chdir('/home/claude/site')

lw = dict(
 file='lewisburg.html', title="The Inn and the Battlefield", acc="#bda6e6", read="4-minute read",
 search="A phone-first story page for a West Virginia museum about two haunted places near Lewisburg: the General Lewis Inn, an 1834 house turned inn in 1929 with three ghosts including the Lady in White of Room 208, and Droop Mountain Battlefield State Park, site of an 1863 Civil War battle and of stories about a headless Confederate soldier.",
 where="About an hour east of Dark Holler · Lewisburg, and Droop Mountain beyond it",
 hook="Ask for Room 208. Or don't.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="An old brick inn with white columns and one lit upstairs window, and behind it a dark mountain with a wooden lookout tower in the fog.">
    <rect width="800" height="380" fill="#11121a"/>
    <path d="M300 210 Q520 60 800 150 V380 H300z" fill="#171d1c"/>
    <g stroke="#3a4040" stroke-width="5" fill="none"><path d="M640 70 V130 M670 70 V130 M640 70 H670 M640 100 H670 M640 130 H670"/></g><path d="M630 70 L655 50 L680 70z" fill="#3a4040"/>
    <rect x="420" y="150" width="380" height="50" fill="#c9c2d6" opacity=".12"/>
    <rect x="80" y="170" width="300" height="140" fill="#5b3a30"/><path d="M66 170 L230 110 L394 170z" fill="#2a2030"/>
    <g fill="#d9d2c0"><rect x="150" y="214" width="9" height="96"/><rect x="200" y="214" width="9" height="96"/><rect x="250" y="214" width="9" height="96"/><rect x="300" y="214" width="9" height="96"/></g><rect x="136" y="204" width="188" height="10" fill="#d9d2c0"/>
    <g fill="#11121a"><rect x="104" y="184" width="22" height="16"/><rect x="334" y="184" width="22" height="16"/><rect x="104" y="250" width="22" height="34"/><rect x="334" y="250" width="22" height="34"/><rect x="216" y="262" width="26" height="48"/></g>
    <rect x="216" y="182" width="24" height="18" fill="#bda6e6"/>
    <rect x="0" y="310" width="800" height="70" fill="#0a0a0e"/>
  </svg>''',
 quick=["<b>The General Lewis Inn is built around a house from 1834.</b> It is said to have three ghosts.",
        "<b>The best known is the Lady in White, in Room 208.</b> Her portrait hangs there, and nobody knows who she was.",
        "<b>Up the road is Droop Mountain,</b> where a Civil War battle was fought in 1863. People say a headless soldier walks there."],
 ch=[
  dict(id="inn", short="The Inn", h="A House Inside an Inn", body=J(P(
    "In 1834 a man named John Withrow built a brick house on the edge of Lewisburg. Almost a hundred years later, Randolph and Mary Hock bought it and built an inn around it. They opened in 1929 and named the place for General Andrew Lewis, the same man the town is named for.",
    "The old Withrow house is still in there. It is the east wing, where the dining room is.",
    "The inn has never closed since. It has 24 rooms, and every one is furnished with antiques."),
    PH("Photo to come:<br>the General Lewis Inn", "The General Lewis Inn, Lewisburg.", True))),
  dict(id="ghosts", short="Three Ghosts", h="Three Ghosts", body=J(P(
    "The staff are said to keep a record of what guests tell them. Three ghosts come up again and again."),
    BIG("The Lady in White is in Room 208."),
    P("A portrait of a woman hangs in that room. Nobody knows where the painting came from or who she was. Guests have reported a woman in a long gray dress from Civil War days, moving a little above the floor.",
    "<b>A little girl</b> is heard crying, and sometimes laughing, around Rooms 206 and 208. In 2009, guests in Room 202 said they woke in the night to a small figure in brown standing by the bed with its back to them. A third guest said her bed shook, as if someone were trying to wake her.",
    "<b>Reuben</b> is the third, and his story is the hardest. John Withrow was a slave owner, and Reuben was one of the people he held. In June 1861, at the start of the Civil War, Reuben was hanged. He was accused of planning an uprising. No uprising ever took place.",
    "People say he sits at one of the tables in the dining room, in the oldest part of the house. The log cabin where the enslaved people lived still stands behind it."))),
  dict(id="battle", short="The Battle", h="The Battle on Droop Mountain", body=J(P(
    "Half an hour north of Lewisburg, the road climbs Droop Mountain. On November 6, 1863, about 1,700 Confederate soldiers were dug in on top of it, with cannons pointed down the road. Nearly 4,000 Union soldiers were coming up from below.",
    "The Union general, William Averell, did not charge straight up. He sent more than a thousand men on a long march through the woods, six miles or more, to come around the Confederate side. The cannons started about eleven in the morning. By four in the afternoon the Confederate line had broken and its men were running south.",
    "Seventy-eight men were killed that day, and more than two hundred were wounded. Union soldiers marched into Lewisburg the next morning.",
    "It was the last big battle of the war in West Virginia."),
    PH("Photo to come:<br>the lookout tower on Droop Mountain", "The lookout tower at Droop Mountain Battlefield State Park."))),
  dict(id="headless", short="The Headless Soldier", h="The Headless Soldier", body=P(
    "The stories started not long after the battle. People on the mountain heard voices, and saw men in old uniforms.",
    "The one told most often is about a Confederate soldier with no head. He has been reported more than once. Others have seen a soldier who seems to be asleep, sitting against a tree, and is gone when they look again. Some hear horses galloping where there are no horses.",
    "There is also a warning. People who pick up a bullet or a button on the battlefield and take it home are said to have trouble follow them, until they bring it back.",
    "In 1928 the battlefield became West Virginia's first state park. In 2026 it was added to the state's Paranormal Trail."))],
 places=[("The General Lewis Inn", "A working inn with a restaurant. You can stay the night, eat in the dining room, or just ask at the desk about the ghosts.", "1236 Washington Street East, Lewisburg · 304-645-2600 · about an hour from Dark Holler"),
         ("Droop Mountain Battlefield State Park", "Free. Walk the trails, climb the lookout tower, and see the small museum. The battle is acted out in October of even-numbered years. Leave everything you find where it lies.", "On Route 219, about 25 miles north of Lewisburg · about an hour and a half from Dark Holler"),
         ("While you are out this way", "The <a href=\"ghost.html\">Greenbrier Ghost</a> is this county's most famous story. <a href=\"pence-springs.html\">Pence Springs</a> is on the way home.", "Greenbrier and Summers counties")],
 sources=["Theresa Racer, <i>Theresa's Haunted History of the Tri-State</i>, \"Gen. Lewis Inn, Lewisburg\" (2011). The Withrow house, the Hocks and 1929, the east wing, the three ghosts, the 2009 guests, the staff's records.",
          "Clio, \"General Lewis Inn\" (Lewisburg Historic District Walking Tour). John Withrow as a slave owner, the cabin behind the house, and Reuben's hanging on June 28, 1861, for an uprising that never happened.",
          "Greenbrier County Convention and Visitors Bureau, \"Historic General Lewis Inn.\" The 24 rooms, the antiques, the address and phone.",
          "Wikipedia, \"Battle of Droop Mountain,\" citing historian Terry Lowry. The numbers on each side, the flanking march, the hours, the casualties (45 Union and 33 Confederate killed). One magazine gives 400 dead; the detailed count is 78, and we followed that.",
          "Pocahontas County Convention and Visitors Bureau, \"Droop Mountain Battlefield State Park,\" and <i>WV Living</i>, for the ghost stories and the warning about taking things home. West Virginia State Parks, for the first state park in 1928 and the reenactments. WVExplorer, for the Paranormal Trail.",
          "The park's dedication is given as July 4, 1928, and as 1929. We followed the state parks."],
 moreh="More haunted places", more=[("ghost.html", "The Greenbrier Ghost"), ("pence-springs.html", "The Hotel That Became a Prison"), ("glen-ferris.html", "The Colonel of Glen Ferris"), ("fayetteville.html", "Two Houses on Maple Avenue")])

open(lw['file'], 'w', encoding='utf-8').write(page(lw))
t = open(lw['file'], encoding='utf-8').read()
print(len(t), 'chars; missing links:', [h for h in re.findall(r'href="([^"#][^"]*)"', t) if not h.startswith('http') and not os.path.exists(h)])
s = open('assets/stories.js', encoding='utf-8').read()
assert 'lewisburg.html' not in s
a = '  {file:"moundsville.html",'
i = s.index(a); j = s.index('\n', i) + 1
s = s[:j] + '  {file:"lewisburg.html",     title:"The Inn and the Battlefield", hook:"Ask for Room 208. Or don\'t.", room:"", label:"Lewisburg", kinds:["ghosts","true"], live:true},\n' + s[j:]
open('assets/stories.js', 'w', encoding='utf-8').write(s)
k = open('pence-springs.html', encoding='utf-8').read()
a = "country and Lewisburg are farther up the same river."
if k.count(a) == 1:
    open('pence-springs.html', 'w', encoding='utf-8').write(k.replace(a, "country and <a href=\"lewisburg.html\">Lewisburg</a> are farther up the same river."))
    print('linked from pence-springs')
