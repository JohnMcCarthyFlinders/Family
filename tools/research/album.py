"""Family photographs from the 'Kennington family pics' album (John McCarthy's Facebook, 2022).

Writes media/album/*.jpg (+ thumbs) and adds 'photo' entries (ids al-*) to data/evidence.json,
which evidence.py keeps. Run after evidence.py.

Rules (John McCarthy, Dec 2026): only photos whose people are clearly named in the album;
the original scans, never the colourised or MyHeritage-enhanced copies; everyone shown has
died except Bobby Kennington, who agreed to his photos being used. Commenters are not named.
Source captures: /home/claude/fbalbum/<slug>.png (not kept in the repo; the jpgs are).
"""
import json, os, sys
from PIL import Image

SRC = "/home/claude/fbalbum"
VIA = "Kennington family pics album (John McCarthy's Facebook), scanned at Blackbog"

OLIVIA, PERCY, MARGARET, JIMMY = "I262552053008", "I262552053010", "I262552052814", "I262552053461"
ELLIE, LIZZIE, ARTHUR = "I262557103920", "I262557103919", "I262552053399"
AL, BOBBY = "IKENAL", "IKENBOBBY"

A = [
 ("lizzie", "Lizzie Kennington, about 1900", "about 1900", 1900, "", [LIZZIE], [LIZZIE],
  "Studio portrait with 'Lizzie Kennington' written in ink across the top. Relatives looking at the album were not sure where she fitted; one suggested she was a sister of 'Granny Kennington'. The only Lizzie Kennington of the right age in the tree is Elizabeth of Corloughan (born about 1880), sister of the twins Maggie and Ellie, who married Richard Daniel of Dowling in 1904. The inscription uses her maiden name, so the portrait was probably taken before that marriage. The identification is probable."),
 ("olivia-ellie-bobby", "Olivia Kennington (née Carr) and Aunt Ellie with baby Bobby", "about 1940", 1940, "probably Blackbog, Kilmoganny", [OLIVIA, ELLIE, BOBBY], [ELLIE],
  "Album caption: 'Olivia Kennington nee Carr and Aunt Ellie with baby Bobby Kennington'. Olivia is on the left, steadying her son Bobby on a stool; on the right is Ellie (Ellen) Daniel, née Kennington, Percy's aunt and his mother Maggie's twin. Ellie had married Robert Daniel of Blackbog in 1919, so the photo was probably taken there."),
 ("arthur-carr", "Arthur Carr (right) with an older man", "about 1920", 1920, "", [ARTHUR], [ARTHUR],
  "Album caption: 'Arthur Carr (right) and neighbour'. Relatives commenting on the photo thought the older man might be 'old Bill Carr', Olivia's father (William Warren Carr, 1857–1922), though one was unsure it looked like him. Arthur, born 1898, looks about twenty, which would date the photo to about 1920, within his father's lifetime. The older man is not confirmed."),
 ("stoneyford-school", "Stoneyford School: Al, Bobby, Jimmy and Margaret Kennington with their schoolmates", "1940s", 1946, "Stoneyford, Co. Kilkenny", [MARGARET, JIMMY, AL, BOBBY], [],
  "Album caption: 'Al Bobby Jimmy Margaret Stoneyford School'. The four Kennington children of Blackbog are among the pupils, but the album does not say which child is which. A second, blurrier print of the same group is also in the album."),
 ("bobby-jimmy-al-1945", "Bobby, Jimmy and Al Kennington, 1945", "1945", 1945, "", [JIMMY, AL, BOBBY], [],
  "Album caption: 'Bobby Kennington, Jimmy Kennington and Al Kennington ... (1945)'. A badly damaged print of three of Percy and Olivia's sons as small children. The date is the album's; Jimmy was born in 1938, so it may be a year or two earlier."),
 ("margaret-power-olivia", "Margaret Power of Tullahought with Olivia Carr, 1920s", "1920s", 1920, "", [OLIVIA], [],
  "Detail from a group photograph. Album caption: 'Margaret Power of Powers Tullahought (centre), Olivia Kennington (R) 1920s'. Olivia, born in 1906, would have been in her teens."),
 ("bobby-olivia-blackbog", "Bobby and Olivia Kennington outside Blackbog, 1950s", "1950s", 1955, "Blackbog, Kilmoganny, Co. Kilkenny", [OLIVIA, BOBBY], [],
  "Album caption: 'Bobby and Olivia Kennington outside Blackbog (1950s)'. Olivia stands by a car registered KI 3139 (a Kilkenny number) in front of the stone farmhouse; her son Bobby is beside her."),
 ("olivia-wales", "Olivia Kennington in Wales, about 1968–70", "about 1968–70", 1969, "Pembrokeshire, Wales (probably)", [OLIVIA], [OLIVIA],
  "Album caption: 'Olivia Kennington, 1968–70s-ish, in Wales, outside Olive's house'. Her brothers William and Cecil had settled in Pembrokeshire, so this was probably a visit to her brother William's family. Olivia died in July 1970."),
 ("percy-piltown", "Percy Kennington outside Piltown church, 1980s", "1980s", 1984, "Piltown, Co. Kilkenny", [PERCY], [PERCY],
  "Cropped from the album photo 'Percy of Blackbog and his niece Jane Kennington of the Avenue (1980s)', taken outside the church in Piltown."),
 ("percy-1980s", "Percy Kennington, 1980s", "1980s", 1985, "", [PERCY], [],
  "Album caption: 'Percy (1980s)'. Percy late in life; he died in 1993."),
 ("bobby-jane-wedding", "Wedding of Bobby and Jane Kennington, with both fathers", "1960s", 1965, "", [PERCY, BOBBY, "IKENJANEBOBBY"], [],
  "Album caption: 'Bobby and Jane Wedding with fathers'. The bride and groom outside the church, flanked by their fathers, Percy Kennington and Jane's father. Relatives remarked that Bobby stands just like his father."),
 ("margaret-portrait", "Margaret Kennington", "", 2015, "", [MARGARET], [MARGARET],
  "Portrait of Margaret in later life, supplied by her son John McCarthy.", "family's own photographs (supplied by John McCarthy)"),
 ("margaret-1960s", "Margaret Kennington, 1960s", "1960s", 1962, "", [MARGARET], [],
  "Album caption: 'Margaret 1960s'. Studio portrait of Margaret, Percy and Olivia's daughter and John McCarthy's mother."),
 ("jimmy-1960s", "Jimmy Kennington, 1960s", "1960s", 1962, "", [JIMMY], [JIMMY],
  "Album caption: 'Jimmy Kennington (1960s)'. James, Percy and Olivia's eldest son."),
 ("flood-memorial-school", "Flood Memorial School, possibly 1948, with Margaret Kennington", "possibly 1948", 1948, "", [MARGARET], [],
  "Album caption: 'Margaret at the Flood Memorial School possibly 1948'. Margaret, then about eight, is among the pupils; the album does not mark which child she is."),
]


def main(repo):
    out = os.path.join(repo, "media/album"); os.makedirs(out + "/thumb", exist_ok=True)
    js = []
    for slug, title, date, year, place, people, prim, desc, *via in A:
        src, f, th = f"{SRC}/{slug}.png", f"media/album/{slug}.jpg", f"media/album/thumb/{slug}.jpg"
        if os.path.exists(src):
            im = Image.open(src).convert("RGB")
            if im.width > 1600: im.thumbnail((1600, 1600))
            im.save(os.path.join(repo, f), quality=86)
            t = im.copy(); W, H = t.size
            if H > W * 1.2: t = t.crop((0, 0, W, int(W * 1.1)))
            t.thumbnail((420, 300)); t.save(os.path.join(repo, th), quality=82)
        if not os.path.exists(os.path.join(repo, f)):
            print("missing", slug); continue
        w, h = Image.open(os.path.join(repo, f)).size
        js.append({"id": "al-" + slug, "file": f, "thumb": th, "title": title, "cat": "photo", "date": date, "place": place,
                   "desc": desc, "year": year, "people": people, "prim": prim, "w": w, "h": h, "url": "", "via": via[0] if via else VIA})
    path = os.path.join(repo, "data/evidence.json")
    rest = [x for x in json.load(open(path)) if not x["id"].startswith("al-")]
    json.dump(rest + js, open(path, "w"), ensure_ascii=False, indent=1)
    print(len(js), "album photos")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
