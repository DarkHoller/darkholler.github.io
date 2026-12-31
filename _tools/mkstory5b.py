# Mad Butcher page, second draft: tell it in the order it happened instead of opening with a list.
import re, os
src = open('/home/claude/site_tools/mkstory5.py', encoding='utf-8').read()
exec(src[:src.index("open(mb['file']")])
old = {c['id']: c for c in mb['ch']}
lunch, unknown, still = old['lunch'], old['unknown'], old['open']
still['body'] = still['body'].replace("spent years on it. Her book", "has dug into it. Her book")
assert "has dug into it" in still['body']
mb['ch'] = [
  dict(id="start", short="How It Started", h="It Started Quietly", body=J(DRAFT, P(
    "In February 1962 a young man named Bob Agee came home from Chicago, where he was learning to be an electrician. He visited his mother in a nursing home, then set out for Kingston. He never got there.",
    "It was one missing man. In those years plenty of men left Fayette County to look for work, and not every one was a mystery.",
    "Then, on the third of July, Ernest Gwinn cashed his pension check. He was a retired railroad brakeman in his seventies, and he lived at the Virginian Hotel on Main Street in Oak Hill. He paid his rent and spent the evening talking with friends. Nobody saw him after that. Three days later his sons went to the State Police.",
    "In October it was Sammy Smith, who washed dishes in Oak Hill. Late one night he stopped for coffee at a drive-in, then started walking home to his parents' house in Scarbro. He did not get there either.",
    "That made three men in eight months. Still, nobody was calling it one case."))),
  dict(id="christmas", short="December 1962", h="The Day After Christmas", body=J(P(
    "On December 19, Mike Rogers went out. He was nineteen and lived in Oak Hill.",
    "A week later, the day after Christmas, a child playing on Gauley Mountain found what was left of him. We are not going to describe it. The way he was found is where the name came from."),
    BIG("After that, Fayette County was afraid."),
    P("Now people looked back at Bob Agee, Ernest Gwinn and Sammy Smith, and they wondered.",
    "The next spring a skull was found. It was thought to be Mr. Gwinn's. That was never confirmed."))),
  dict(id="more", short="1963", h="It Didn't Stop", body=P(
    "In July 1963 Lou Bennett, who was forty, was seen in Oak Hill for the last time.",
    "In November, Shirley Gene Arthur was hitchhiking home from Raleigh County. He was thirty-three. He was later found dead in Wyoming County.",
    "About two weeks after that, an Army sergeant named James Lee Haynes set out for his parents' house in Wyoming County and vanished.",
    "That was seven men in under two years. Reporters put the cases together into one story and gave it one villain. By 1964 newspapers in other states were writing about West Virginia's \"Mad Butcher,\" and a national detective magazine put the case on its cover.",
    "Lou Bennett's remains were found in 1965, beside a railroad track. No more names were added to the list.")),
  lunch, unknown, still]
mb['quick'][0] = "<b>Between 1962 and 1964, seven men from around Oak Hill went missing, one after another.</b> Three were later found dead. Four were never found."
os.chdir('/home/claude/site')
open(mb['file'], 'w', encoding='utf-8').write(page(mb))
t = open(mb['file'], encoding='utf-8').read()
print(len(t), 'chars; missing links:', [h for h in re.findall(r'href="([^"#][^"]*)"', t) if not h.startswith('http') and not os.path.exists(h)])
print(re.findall(r'<h2[^>]*>(.*?)</h2>', t))
