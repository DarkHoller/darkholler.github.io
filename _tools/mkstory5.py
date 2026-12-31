# The Mad Butcher of Fayette County. First draft, unlisted, not yet checked against Susan Williams's book.
import re, os
src = open('/home/claude/site_tools/mkstory2.py', encoding='utf-8').read()
exec(src[:src.index('mounthope = dict(')])
os.chdir('/home/claude/site')

DRAFT = '<div class="ask"><p><b>This page is a first draft.</b></p><p>The accounts of this case do not agree with each other on every date. We have kept to what they share, and we are checking all of it against Susan Williams\'s book <i>Unresolved Lives</i>. If your family is part of this story and we have something wrong, please <a href="tell-us.html">tell us</a>.</p></div>'

mb = dict(
 file='mad-butcher.html', title="The Mad Butcher of Fayette County", acc="#c9c2b0", read="4-minute read",
 search="A phone-first story page for a West Virginia museum about the unsolved Mad Butcher case: seven men who went missing around Oak Hill in Fayette County between 1962 and 1964, the Four Minute Lunch diner several of them knew, how the newspapers named the case, and why nobody was ever charged.",
 where="Oak Hill and Fayette County · 1962 to 1964",
 hook="Seven men went missing. Nobody was ever charged.",
 svg='''<svg viewBox="0 0 800 380" preserveAspectRatio="xMidYMid slice" role="img" aria-label="An empty diner counter at night with a row of stools and one coffee cup left on the counter.">
    <rect width="800" height="380" fill="#0d0d0f"/>
    <rect x="0" y="0" width="800" height="150" fill="#131316"/>
    <rect x="80" y="40" width="640" height="80" fill="#0a0f14"/><path d="M400 40 V120 M240 40 V120 M560 40 V120" stroke="#1d1d22" stroke-width="6"/>
    <rect x="0" y="200" width="800" height="22" fill="#3a3530"/><rect x="0" y="222" width="800" height="158" fill="#17161a"/>
    <g fill="#2a2724"><rect x="130" y="262" width="12" height="118"/><rect x="290" y="262" width="12" height="118"/><rect x="450" y="262" width="12" height="118"/><rect x="610" y="262" width="12" height="118"/></g>
    <g fill="#5a2f2a"><ellipse cx="136" cy="258" rx="44" ry="12"/><ellipse cx="296" cy="258" rx="44" ry="12"/><ellipse cx="456" cy="258" rx="44" ry="12"/><ellipse cx="616" cy="258" rx="44" ry="12"/></g>
    <rect x="438" y="178" width="30" height="22" rx="3" fill="#c9c2b0"/><path d="M468 184 q12 4 0 12" fill="none" stroke="#c9c2b0" stroke-width="3"/>
  </svg>''',
 quick=["<b>Between 1962 and 1964, seven men from around Oak Hill went missing.</b> Three were later found dead. Four were never found.",
        "<b>The newspapers called it the work of a \"Mad Butcher.\"</b>",
        "<b>Nobody was ever charged.</b> Nobody knows for certain that the seven cases are even connected."],
 ch=[
  dict(id="seven", short="Seven Men", h="Seven Men", body=J(DRAFT, P(
    "These are the men the case is about, in the order they went missing.",
    "<b>Bob Agee</b> was studying to be an electrician in Chicago. In February 1962 he came home to see his mother, who was in a nursing home. He set out for Kingston and did not arrive. He was never found.",
    "<b>Ernest Gwinn</b> was a retired railroad brakeman in his seventies who lived at the Virginian Hotel on Main Street in Oak Hill. On July 3, 1962, he cashed his pension check, paid his rent, and spent the evening talking with friends. His sons reported him missing three days later.",
    "<b>Sammy Smith</b> washed dishes in Oak Hill. One night in October 1962 he stopped for coffee at a drive-in and started walking home to his parents' house in Scarbro. He was never found.",
    "<b>Mike Rogers</b> was nineteen and lived in Oak Hill. He went out on December 19, 1962. His body was found a week later on Gauley Mountain.",
    "<b>Lou Bennett</b> was forty. He was last seen in Oak Hill in July 1963. His remains were found two years later beside a railroad track.",
    "<b>Shirley Gene Arthur</b> was thirty-three. In November 1963 he was hitchhiking home from Raleigh County. He was later found dead in Wyoming County.",
    "<b>James Lee Haynes</b> was an Army sergeant on his way to his parents' house in Wyoming County in December 1963. He was never found."))),
  dict(id="lunch", short="The Diner", h="The Four Minute Lunch", body=P(
    "There was a diner in Oak Hill called the Four Minute Lunch. It was the kind of place where a man on his own could get supper and find somebody to talk to.",
    "Ernest Gwinn ate there most days. The man who ran it was also his landlord. Sammy Smith is said to have worked there. Lou Bennett is said to have been seen there last.",
    "People noticed that, and they have wondered about it ever since. It may mean something. It may only mean that Oak Hill was a small town, and most men in it ate at the same counter sooner or later.")),
  dict(id="name", short="The Name", h="How It Got Its Name", body=J(P(
    "For most of 1962 these were separate missing-person cases. Men left town in those years. Not every one was a mystery.",
    "That changed the day after Christmas, when a child playing on Gauley Mountain found what was left of Mike Rogers. We are not going to describe it. The way he was found is where the name came from."),
    BIG("After that, people in Fayette County locked their doors."),
    P("Reporters put the cases together into one story and gave it one villain. By 1964 newspapers in other states were writing about West Virginia's \"Mad Butcher,\" and a national detective magazine put the seven men on its cover."))),
  dict(id="unknown", short="What Nobody Knows", h="What Nobody Knows", body=P(
    "Nobody knows that one person did all of this. Nobody knows that the seven cases belong together at all.",
    "Only some of the men who were found had been treated the way Mike Rogers was. Investigators were never sure Lou Bennett's death belonged with the others. They came to think Sergeant Haynes was killed by men he had argued with in a tavern, which would make his a different crime altogether.",
    "Over the years the State Police looked hard at several men. Not one was ever charged with these killings. We are not printing their names. A man who was never charged cannot answer for himself, and his family lives here too.",
    "Two of the seven have never been found.".replace("Two", "Four"))),
  dict(id="open", short="Still Open", h="Still Open", body=P(
    "More than sixty years later the case is unsolved.",
    "A former Charleston Gazette reporter, Susan Williams, spent years on it. Her book <i>Unresolved Lives</i> gives it a full chapter, and it is the best place to go for more.",
    "These men have children, grandchildren, nieces and nephews in Fayette County today. To them this is not a ghost story. It is a chair that stayed empty."))],
 places=[("If you know something", "The case has never been closed. Tips go to the West Virginia State Police.", "Unsolved since 1962"),
         ("If one of these men was yours", "We would be honored to tell more about who he was. <a href=\"tell-us.html\">Tell us</a>.", "Dark Holler, Oak Hill")],
 sources=["<b>First draft, not yet checked against the book.</b> Susan Williams, <i>Unresolved Lives</i> (Quarrier Press), as described in the Charleston Gazette-Mail, \"Former Gazette reporter revisits 7 of Fayette County's most gruesome murders.\" That no one was ever charged, and that police looked at several suspects.",
          "LOOTPRESS, \"Did a 'Mad Butcher' Once Stalk West Virginia?\" The seven men, Mike Rogers found by a child on Gauley Mountain, the 1964 out-of-state newspaper coverage, the case still unsolved.",
          "Southern West Virginia Online, \"First potential victim of 'Mad Butcher' disappeared in summer of 1962.\" Ernest Gwinn: the Virginian Hotel, the Four Minute Lunch, July 3, 1962, his sons' report.",
          "Two online case summaries (Websleuths; Crime Solvers Central) for the dates and ages of the other men and the Four Minute Lunch ties. These are the weakest sources here and the first things to check.",
          "Bluefield Daily Telegraph, \"'Unsolved Mysteries' series is combined,\" for the detective magazine cover.",
          "Where accounts disagree: Ernest Gwinn's age is given as 74 and as 76. One account puts Sammy Smith's disappearance in 1964; two put it on October 20, 1962, and we followed those. A skull found in 1963 was believed to be Mr. Gwinn's but was never confirmed, so we have not counted him among the men found."],
 moreh="More true stories", more=[("sodder.html", "The Sodder Children"), ("hank.html", "The Last Ride"), ("mount-hope.html", "The Town That Burned in a Morning")])

open(mb['file'], 'w', encoding='utf-8').write(page(mb))
t = open(mb['file'], encoding='utf-8').read()
print(len(t), 'chars; missing links:', [h for h in re.findall(r'href="([^"#][^"]*)"', t) if not h.startswith('http') and not os.path.exists(h)], '; noindex:', 'noindex' in t)
