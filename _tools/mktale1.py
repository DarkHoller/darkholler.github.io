# Dec 31 2026: the first three pages in the tales folder.
# Run from the repository root:  python3 _tools/mktale1.py
# Builds NEW pages only, on the simple layout of tales/template.html. Refuses to overwrite.
import os, re, sys, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
tpl = open('tales/template.html', encoding='utf-8').read()
HEAD = tpl[:tpl.index('<body>') + 6]
FOOT = '\n<script src="../assets/site.js" data-base="../"></script>\n</body>\n</html>\n'

def tale(t):
    h = re.sub(r'<title>.*?</title>', lambda m: '<title>%s</title>' % t['title'], HEAD, count=1)
    h = re.sub(r'(<meta name="claude:search" content=")[^"]*(")', lambda m: m.group(1) + html.escape(t['search'], quote=True) + m.group(2), h, count=1)
    body = '\n'.join(('  <h2>%s</h2>' % x[3:]) if x.startswith('## ') else ('  <p><b>%s</b></p>' % x[2:]) if x.startswith('! ') else ('  <p>%s</p>' % x) for x in t['body'])
    src = '<br>'.join(t['sources'])
    return (h + '\n<div class="wrap head">\n  <p class="eyebrow">%s</p>\n  <h1>%s</h1>\n  <p class="lede">%s</p>\n</div>\n<main class="wrap tale">\n' % (t['eyebrow'], t['title'], t['hook'])
            + body + '\n  <p class="from"><b>Where this comes from:</b> %s</p>\n  <p class="from" style="border-top:0;padding-top:0;margin-top:0"><b>Our sources:</b><br>%s</p>\n  <p><a href="../stories.html">Back to the library</a></p>\n</main>' % (t['where'], src) + FOOT)

hearth = dict(file='tales/under-the-hearth.html', title='Under the Hearth', eyebrow='Folk magic · Guarding the house',
 hook='What old houses hide in their walls.',
 search='A folk magic page for a West Virginia museum about the objects people hid in old houses to keep witches and evil out: horseshoes and brooms at the door, witch bottles buried under the hearth, and worn shoes sealed inside chimneys and walls. It tells what has been found, where, and how rare the finds are in America.',
 body=[
  "A house has weak spots. The door. The windows. The chimney, most of all, because it is a hole in the roof that never closes.",
  "People used to believe that anything could come in where the air came in. So they guarded those places, and some of what they used is still there.",
  "## Over the door",
  "Iron went over the door, and the handiest piece of iron on a farm was a horseshoe. The old belief is that a witch cannot cross iron.",
  "Around here people will tell you to hang it with the ends pointing up, so the luck doesn't spill out.",
  "A broom worked too. Lay one across the doorway and a witch has to stop and count every bristle before she can step over. By the time she finishes, it is morning.",
  "## Under the hearth",
  "The strongest guard was a witch bottle. A family filled a bottle with pins, nails, a lock of hair, and often their own urine. They corked it and buried it upside down, under the hearthstone or right beside it.",
  "The fire above kept the bottle warm. That heat was supposed to make the witch feel every pin.",
  "About 200 of these bottles have turned up in Britain. In the whole United States, fewer than a dozen have been found.",
  "The first was dug up in 1976 at Essington, Pennsylvania, buried upside down beside a house. Another came out of the ground in Virginia, at a fort Confederate soldiers built in 1861 and Union soldiers later held. It was a blue glass bottle, full of nails, lying by a hearth. At first the diggers took it for a jar of spare nails. In 2020 they said what they now believe it is.",
  "## Inside the walls",
  "The thing found most often is not a bottle. It is a shoe.",
  "One old shoe, worn thin, tucked up inside a chimney, under a floor, above a ceiling, or beside a door. They have been found in cottages, churches, pubs and mansions, in Europe and all through the northeastern United States.",
  "A museum keeper in England noticed it first, in the 1950s. Old shoes kept arriving at her museum, and nearly every one had come out of a chimney.",
  "Nobody is sure what the shoes were for. The best guess is a trap. A worn shoe holds the shape of the person who wore it, and it may have been meant to fool whatever came down the chimney looking for that person.",
  "! The strangest part is that almost nobody wrote any of this down. People did it for hundreds of years and kept quiet about it.",
  "## In West Virginia",
  "We have not yet found a West Virginia shoe or bottle written up anywhere. That does not mean there are none. It means nobody has looked hard, or nobody has told.",
  "If you have ever pulled something odd out of an old wall or chimney here, <a href=\"../tell-us.html\">tell us</a>. We would love to see it.",
  "There is a witch bottle in the Homestead at Dark Holler. <a href=\"../granny.html\">Read about granny women and witches</a>."],
 where="Britain and the eastern United States, from the 1600s into the 1800s. The finds described are from Pennsylvania and Virginia.",
 sources=["William and Mary Center for Archaeological Research, as reported by <i>Smithsonian</i> magazine and Live Science (January 2020): the Virginia bottle; about 200 found in Britain and fewer than a dozen in the United States; the heat of the hearth.",
          "<i>Archaeology</i> magazine, on the Essington witch bottle, dug in 1976.",
          "JSTOR Daily, \"Is There a Witch Bottle in Your House?\": what went in the bottles.",
          "Wikipedia, \"Concealed shoes\"; Mental Floss, \"Concealed Shoes\"; Guinness World Records, \"The Ancient Protective Magic of Hidden Shoes\" (2026), on June Swann of Northampton Museum: where shoes are found, the trap idea, and how little was written.",
          "Robert Means Lawrence, <i>The Magic of the Horse-Shoe</i> (1898): witches cannot cross iron. LOOTPRESS, \"Superstition prevails throughout Appalachian hills\": ends up, so the luck stays in.",
          "The broom: North Carolina Ghosts, \"Protection from Witches,\" and a 2016 paper on West Virginia witch lore by Chadwell and Martin.",
          "\"It may have been meant to fool whatever came down the chimney\" is our plain wording of the trap idea."])

words = dict(file='tales/healing-with-words.html', title='Healing With Words', eyebrow='Folk magic · Cures',
 hook='Some cures were nothing but a verse.',
 search='A folk magic page for a West Virginia museum about healing by spoken words in the Appalachian mountains: stopping blood by reciting Ezekiel 16:6, talking the fire out of a burn, the rules for passing the gift on, the 1820 Pennsylvania German charm book The Long Lost Friend, and what may really have been going on.',
 body=[
  "A man lays his leg open with an axe, miles from any doctor. Somebody runs for the neighbor who can stop blood.",
  "She does not bring a bandage. She brings one verse of the Bible.",
  "## The blood verse",
  "It is Ezekiel, chapter 16, verse 6. The line that matters is this one: “I said unto thee when thou wast in thy blood, Live.”",
  "The bloodstopper said the verse, sometimes while walking toward the east. It was used on horses and cattle as well as people.",
  "Most communities had one or two people who could do it, and everybody knew who they were.",
  "## Talking the fire out",
  "Burns had their own healers. A fire talker held the burned hand close and whispered, or blew gently across it.",
  "The words were kept secret, but some have been written down. The best known tells of an angel coming from the east, bringing fire and frost. It ends, “In frost, out fire,” in the name of the Father, the Son and the Holy Ghost.",
  "People swore the pain stopped while the healer was still whispering, and that no scar came after. One family tells of a burn talked out over the telephone in the 1960s.",
  "## The rules",
  "The people who did this did not call it magic. They called it a gift from God. And the gift had rules.",
  "It passed from a man to a woman, or from a woman to a man, never the same way twice. Some said you could tell only three people in your whole life. Others said that the day you told the verse, you lost the power to use it.",
  "! You did not pay a healer. In some places you did not even say thank you.",
  "## Where it came from",
  "Much of it came with German families. In 1820 a healer in Pennsylvania named John George Hohman printed a little book of cures and charms. In English it is called <i>The Long Lost Friend</i>. It has a charm to stop bleeding and another for burns, and it has never gone out of print.",
  "German families carried those ways south down the valleys and into West Virginia. A folklorist named Gerald Milnes spent years in Pendleton County, where about a third of the people have German roots, and found the old cures still remembered there.",
  "## Did it work?",
  "Small wounds stop bleeding on their own, and a calm person bleeds less than a frightened one. Researchers who have studied burn talkers compare what they do to hypnosis: a steady voice, your whole attention, and pain that eases.",
  "That is not the same as saying nothing happened. Ask anyone whose grandmother could do it.",
  "A deep cut or a bad burn still needs a doctor.",
  "If someone in your family had the gift, <a href=\"../tell-us.html\">tell us</a>. Most of what is written down comes from North Carolina, Tennessee and Georgia, and we want West Virginia's. For more on mountain healers, see <a href=\"../granny.html\">Granny Women &amp; Witch Lore</a>."],
 where="The Appalachian mountains and the Ozarks, from the first settlers into living memory.",
 sources=["Ezekiel 16:6, King James Version.",
          "Wikipedia, \"Bloodstopping\": walking east, people and animals, one or two in a community, passing to the opposite sex, the three people. AppalachianHistory.net, \"The Blood Verse\" (2008).",
          "Blind Pig and the Acorn, \"Talking Fire Out,\" quoting Anthony Cavender's <i>Folk Medicine in Southern Appalachia</i>: burn doctors in almost every community, and the angel charm. We give only its last words.",
          "Ann Hite, \"Fire-Talker,\" <i>WELL READ</i> magazine (May 2024): a gift from God, the verse lost if told, the burn talked out by telephone. <i>Cherokee Scout</i>, \"Fire talkers of Cherokee County\": blowing on the burn.",
          "Smithsonian Center for Folklife, \"Appalachian Folk Magic\": no fee and no thanks.",
          "John George Hohman, <i>The Long Lost Friend</i> (1820). It is old enough to quote freely.",
          "Gerald C. Milnes, <i>Signs, Cures, and Witchery: German Appalachian Folklore</i> (2007), as described in a review in the <i>Journal of Folklore Research</i>.",
          "The hypnosis comparison is from a Duke University Press book chapter, \"Parallels Between Magico-Religious Healing and Clinical Hypnosis Therapy.\" We read only its title and summary. The opening scene with the axe is ours, to set the stage."])

eye = dict(file='tales/the-evil-eye.html', title='The Evil Eye', eyebrow='Folk magic · From the coal camps',
 hook="Be careful who admires your baby.",
 search='A folk magic page for a West Virginia museum about the evil eye, the belief that an envious look can make a person sick, as Italian immigrant families brought it to the West Virginia coal camps: the oil and water test, the little horn charm, and a West Virginia story collected by folklorist Ruth Ann Musick.',
 body=[
  "A neighbor leans over the cradle. “What a beautiful baby,” she says. That night the baby screams and will not stop.",
  "In a lot of houses in the coal camps, nobody would have called that a coincidence.",
  "## What it is",
  "The evil eye is envy, sent through a look. Somebody wants what you have: your baby, your garden, your good luck. The wanting itself does the harm.",
  "It brings headaches, sickness, and a run of things going wrong. Babies and small children were thought to be in the most danger.",
  "The person who gives it may not mean to. That is why praise was risky. In many families you never admired a child without adding a blessing right behind it.",
  "## Who brought it here",
  "The belief is thousands of years old, and it is strongest around the Mediterranean Sea. Italians call it <i>malocchio</i>, the bad eye.",
  "Italians came to West Virginia by the thousands to dig coal, and they brought it with them. So did Greeks, Syrians and others. The Germans who were here before them had their own name for it, the evil look.",
  "## How you could tell",
  "You sent for someone who knew how to check. Often it was a grandmother. She set a bowl of water on the table and let a few drops of olive oil fall into it, saying prayers and making the sign of the cross.",
  "Oil is supposed to float on water in neat round drops. If it spread out, broke apart or sank, somebody had put the eye on you. Then she kept on, with more oil and more prayers, until the drops held their shape.",
  "The words of the prayers were secret, and passed down in the family.",
  "## How you kept it off",
  "The best-known guard is the <i>cornicello</i>, the little horn. It is a small twisted charm shaped something like a hot pepper, made of coral, gold or silver. People wore it on a chain. Their grandchildren hang it from the mirror of the car.",
  "## A West Virginia story",
  "The folklorist Ruth Ann Musick taught in Fairmont and collected stories from immigrant mining families across West Virginia. This is one of them.",
  "A girl had long, beautiful hair, and her friend envied it. One day the friend offered to trim it for her, and kept what she cut.",
  "After that the girl had terrible headaches. No doctor could help her.",
  "Her mother found out about the hair and went to the friend's house. On the stove was a pot of boiling water, and the hair was in it. She took it out.",
  "! The girl never had another headache.",
  "## Why it lasted",
  "A coal camp was a crowded place. Everybody could see what everybody else had, and nobody had much. Envy was real there, whether or not it could travel through a look.",
  "If your family watched for the eye, or still does, <a href=\"../tell-us.html\">tell us</a> how they did it. For the mountain version, where a jealous witch spoiled the butter, see <a href=\"../granny.html\">Granny Women &amp; Witch Lore</a>."],
 where="Italy and the Mediterranean, carried to the West Virginia coalfields about 1890 to 1920. The story was collected in West Virginia.",
 sources=["Ruth Ann Musick, \"Witchcraft and the Devil in West Virginia,\" <i>Appalachian Journal</i>, vol. 1, no. 4 (1974), for the story she called \"The Beautiful Hair,\" as summarized in Wikipedia's \"West Virginia folklore.\" Retold in our words from that summary. <b>Read Musick's article, and ask before printing the story anywhere but here.</b>",
          "University of Detroit Mercy, James T. Callow Folklore Archive, entries on the Italian evil eye collected in 1967: the oil and water test, the prayers, the baby who was praised.",
          "<i>The Times of Israel</i> interview with Antonio Pagliarulo, author of <i>The Evil Eye</i>: how oil should behave in water. Ottawa Italians heritage project, \"Malocchio: Oil, Red Ribbon and a Golden Horn\": envy, and the little horn.",
          "Paul Zuros, \"History in the Hills: Witches of Cross Creek,\" <i>The Herald-Star</i> (October 2023): growing up with the belief in an Italian family in the upper Ohio Valley.",
          "EBSCO Research Starters, \"Evil eye\": headaches and sickness, children most at risk, the danger of praise.",
          "That Greeks, Syrians and Germans shared the belief is general knowledge about the evil eye; we have no West Virginia source for those groups yet. The cradle scene and the last section, on why it lasted, are ours."])

tales = (hearth, words, eye)
for t in tales:
    if os.path.exists(t['file']):
        sys.exit('STOP: %s already exists. This script only makes new pages.' % t['file'])
for t in tales:
    open(t['file'], 'w', encoding='utf-8').write(tale(t))
    s = open(t['file'], encoding='utf-8').read()
    bad = [h for h in re.findall(r'href="([^"#][^"]*)"', s) if not h.startswith('http') and not os.path.exists(os.path.join('tales', h))]
    print(t['file'], '|', len(re.sub(r'<[^>]+>', ' ', s[s.index('<main'):]).split()), 'words | missing links:', bad)

s = open('assets/stories.js', encoding='utf-8').read()
anchor = '  // {file:"tales/my-tale.html"'
assert s.count(anchor) == 1 and 'under-the-hearth' not in s
i = s.index(anchor); j = s.index('\n', i) + 1
add = ''.join('  {file:"%s", title:"%s", hook:"%s", room:"", label:"Folk magic", kinds:["magic"], live:true},\n' % (t['file'], t['title'], t['hook']) for t in tales)
# the entry just above the comment block may lack a comma
k = s.rindex('}', 0, i)
if s[k + 1] != ',':
    s = s[:k + 1] + ',' + s[k + 1:]; j += 1
s = s[:j] + add + s[j:]
open('assets/stories.js', 'w', encoding='utf-8').write(s)
print('story list updated')
