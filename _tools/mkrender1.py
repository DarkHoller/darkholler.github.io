# Places Rachel's Lovart pictures (Jan 1, 2027) in the "description alone" frames on six creature pages
# and relabels them "Computer-generated renderings ... based on the original description". Run once.
import re, pathlib
from PIL import Image, ImageOps
root = pathlib.Path(__file__).resolve().parent.parent
up = pathlib.Path("/mnt/user-data/uploads")
out = root / "assets" / "creatures"; out.mkdir(exist_ok=True)
PICS = {  # page: [(upload, file name, alt text, caption)]
 "grafton.html": [("d528a232-image.jpg", "grafton-1", "A tall, white, slick-skinned shape with no head, standing at the side of a river road in a car's headlights.", ""),
                  ("81f5e243-image.png", "grafton-2", "The same kind of white, headless shape seen from behind on the river bank, lit by one headlight.", "")],
 "white-things.html": [("3ecb40a2-image.jpg", "white-thing", "A white, dog-sized animal with a bushy tail and bared teeth on a wooded path at night, beside a dropped lunch bucket.", "The White Thing, 1929"),
                       ("8c1d4e56-image.jpg", "sheepsquatch", "A bear-sized, woolly white creature with ram's horns standing on its hind legs in a creek.", "Sheepsquatch, 1990s")],
 "vegetable-man.html": [("5dd1053c-image.jpg", "vegetable-man", "A tall, stalk-thin green figure with pointed ears and three long fingers on each hand, each tipped with a needle and a suction cup.", "")],
 "ogua.html": [("c2e69caa-image.jpg", "ogua", "A huge, reddish-brown turtle with two heads and a long tail, dragging itself up a river bank in moonlight.", "")],
 "bigfoot.html": [("ddb0dce5-image.jpg", "bigfoot", "A large, flat-faced creature with dark reddish-brown hair leaning out from behind a poplar, one big hand on the trunk.", "")],
 "mothman.html": [("810650bb-image.jpg", "mothman", "A man-shaped figure with wide wings and two glowing red eyes, standing by an old concrete building in a car's headlights.", "")],
}
CSS = (".gal figure{margin:0}.gal img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;border-radius:10px;display:block;background:#141816}"
       ".gal figcaption{font-size:13px;color:var(--soft);margin-top:6px}.gal.one{max-width:340px}\n")
pat = re.compile(r'<h3 class="sub">From the description alone</h3><p>Pictures made by computer, given only the words above and nothing else\.</p>\s*'
                 r'<div class="gal"><div><b>Picture 1</b>Made by AI from the description</div><div><b>Picture 2</b>Made by AI from the description</div></div>')
for page, pics in PICS.items():
    p = root / page; s = p.read_text()
    assert len(pat.findall(s)) == 1, page
    figs = ""
    for src, name, alt, cap in pics:
        im = ImageOps.exif_transpose(Image.open(up / src)).convert("RGB")
        im = ImageOps.fit(im, (1000, 1250), Image.LANCZOS)
        im.save(out / f"{name}.jpg", quality=82, optimize=True, progressive=True)
        figs += (f'<figure><img src="assets/creatures/{name}.jpg" alt="{alt}" width="1000" height="1250" loading="lazy">'
                 f'<figcaption>{cap + ". " if cap else ""}Computer-generated rendering.</figcaption></figure>')
    many = len(pics) > 1
    plural = page == "white-things.html"
    line = ("Computer-generated renderings of the creatures, based on the original descriptions." if plural else
            "Computer-generated renderings of the creature, based on the original description." if many else
            "A computer-generated rendering of the creature, based on the original description.")
    block = (f'<h3 class="sub">From the description alone</h3><p>{line}</p>'
             f'<div class="gal{"" if many else " one"}">{figs}</div>')
    s = pat.sub(lambda m: block, s)
    assert s.count(".gal b{") == 1, page
    s = s.replace(".gal b{", CSS + ".gal b{")
    p.write_text(s); print(page, len(pics))
