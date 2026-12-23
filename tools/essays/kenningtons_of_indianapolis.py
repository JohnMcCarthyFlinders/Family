"""The second essay: the Kenningtons of Indianapolis (written 23 Dec 2026).

Run from the repo root: python3 tools/essays/kenningtons_of_indianapolis.py
Same markup and rules as kenningtons_in_ireland.py: say how sure each link is, and name nobody living.
"""
import json, os

E = []
def h(t, id): E.append({"t": "h", "x": t, "id": id})
def p(*t):
    for x in t: E.append({"t": "p", "x": x})
def fig(file, cap, credit, url="", wide=False): E.append({"t": "fig", "file": file, "cap": cap, "credit": credit, "url": url, "wide": wide, "small": False, "marks": [], "w": None, "h": None})
def ev(id, cap, small=False): E.append({"t": "ev", "ev": id, "cap": cap, "small": small})
def pair(n=2): E.append({"t": "row", "n": n})
M = "media/essays/"

p("Eliza Kennington was about 59 when she left her husband, his forge and Ireland. She did not go into the unknown. There had been Kenningtons in Indianapolis for forty years by then, and they were very probably her husband's own brothers and sisters.",
  "This is the American half of a story that begins in the essay on the Kenningtons in Ireland, with a blacksmith at The Avenue and a fence. It is pieced together from censuses and death certificates. No letters have come to light.")

h("The first to go", "first")
p("[[I262557289516|John Kennington]] the blacksmith and his wife [[IMATHEWSANN|Ann Mathews]] had a large family at Bessborough. Another family's tree says eleven children. [[IKENROBERT1832|Robert]] told the census of 1900 that he had come to America in 1849, when he was 17 and the Famine was not yet over. He was already a smith, or soon became one. The 1860 census finds him in Indianapolis, a blacksmith with fifty dollars' worth of goods, a wife named Bridget and three small children.{1}",
  "The children had been born in Iowa. That may be a clue to another brother. Henry M. Kennington, who was born in Kilkenny and had also crossed in 1849, was a machinist by trade, had learned it at home, and ended as a farmer near Newton, Iowa. There is a Henry among the eleven children. He and Robert may well have been brothers, but no record says so.{2}")
p("[[IKENJOHN1829|John]] was in the city by 1860 too, driving a team of horses. His gravestone record says he was born at 'Pilltown', though it puts the place in Cork. He became a contractor, and died in 1915 at about 90. By then the family story had begun to blur: his son [[IKENRALPH1861|Ralph]] told the registrar that John had been born in Scotland.{3}",
  "Two sisters came as well. [[IKENCATHERINE1828|Catherine]] married Andrew Smith, or Smyth, in 1856, and called one of her sons Ralph Kennington Smith. She lived to 98. [[IKENJANE1843|Jane]] married Dennis McGrath. And at Shelbyville, less than thirty miles away, there was Moses, another Irish blacksmith, who may have been another brother. He could neither read nor write. He seems to be the Moses who died there in 1887.{4}")
pair()
ev("ev-kennington-robert-1910-death", "Robert, 1832 to 1910. His certificate names both parents.")
ev("ev-kennington-john-1915-death", "John, who died in 1915. 'Scotland' is probably his son's mistake.")

h("From the forge to the railway", "railway")
fig(M+"indianapolis-1904.jpg", "The centre of Indianapolis in 1904. The monument to Indiana's soldiers had been finished two years before.", "Detroit Photographic Company, 1904 (detail). Public domain", "https://commons.wikimedia.org/wiki/File:Detroit_Photographic_Company_(0339)_-_Soldiers%27_and_Sailors%27_Monument,_Indianapolis.jpg", wide=True)
p("In 1890 [[IKENRICHARD1843|Richard]] and [[IGAMBLEELIZA1845|Eliza]]'s sons [[IKENSON1868|John]] and [[IKENROBERT1871|Robert Henry]] left The Avenue. John was 21 or 22, and Robert was 18. It was the year their father fought young James on the Tinakelly road, and Robert had helped him home. Their brother [[IKENRALPH1870_BG|Ralph]] stayed behind, and kept the forge until he was an old man.",
  "They took the trade with them. In 1900 the census finds both men in railway works, Robert as a blacksmith and John as a blacksmith's helper. John spent his working life in the shops of the Pennsylvania Railroad and ended as a machinist. Robert was a blacksmith on the 'Big Four', the Cleveland, Cincinnati, Chicago and St Louis line. Their father and grandfather had made shoes for horses beside a great house. They made parts for steam engines.{5}")
pair()
ev("ev-kennington-john-1950-death", "John, the eldest: 'Machinist, Penn. R.R. Shops'.")
ev("ev-kennington-robert-henry-1957-death", "Robert Henry: 'Blacksmith, Big 4 R.R.'")

h("Deloss Street", "deloss")
p("Eliza arrived in 1899, the year after the magistrates at Piltown had failed to settle her separation. The next summer she was living in Deloss Street with Robert, who was not yet married, and keeping his house. John and his wife [[IMCGUIREHELENA|Helena McGuire]] were a few minutes' walk away, with four children under seven. The census-taker asked how long she had been in the country, and wrote down a nought.{6}",
  "Her youngest, [[IKENSUSAN1880|Susan]], came out too. In the census Eliza said that she had had seven children, and that four were living. They were these three and Ralph, who was still at home in Ireland with his father. When Richard drowned in 1910 she became a widow, and that is what her own certificate calls her. She died in March 1922. Susan, the last of Richard and Eliza's children, died in Indianapolis in 1972, at 92.")
ev("ev-kennington-eliza-1922-death", "Eliza's death certificate, 1922. Robert gave the details, down to his grandfather Francis Gamble.", small=True)
p("John and Helena's house had more than its share of grief. A baby, John Joseph, died in 1903. [[IKENMARYALICE1900|Mary Alice]] died in 1914, at 14, and [[IKENEFFIE1897|Effie]] in 1917, at 20. [[IKENROBERTF1899|Robert Francis]] had got as far as college. He was a student at Butler, in Indianapolis, when he fell ill with tuberculosis, and he died in a sanatorium in June 1921. He was 22.{7}")

h("Firemen", "firemen")
p("One of the sons who lived was [[IKENJAMESD1904|James David]], born in 1904. In May 1931 he joined the Indianapolis Fire Department, and he stayed until August 1968. His son [[IKENWILLIAMC1924|William]] joined on New Year's Day 1947, so for more than twenty years there were two Kenningtons on the strength, father and son. William retired in 1972.{8}",
  "James served in the army in the Second World War. The Indianapolis Star reported his death in March 1971, under a headline about his forty years as a fireman. It said that he belonged to Christ Church Cathedral, which is Episcopal, the American cousin of the Church of Ireland. His grandparents had been married in the Church of Ireland at Kilmeaden more than a century before.")
ev("ev-kennington-james-1971-death", "James David Kennington: 'City Fireman, Indianapolis Fire Department'.", small=True)
p("He was a grandson of Richard the blacksmith, and so a first cousin of [[IKENWILLIAM1917|Billy]], Olive and Emily, the children of the forge at The Avenue. We do not know whether they ever wrote to one another. If any of James's family read this, they may know more than we do.")

SOURCES = [
 ["United States census, 1900 and 1860, Indianapolis (Ancestry); Robert's death certificate, 1910. The eleven children are listed in the Speakman-Calkins tree on Ancestry, without a source", "https://www.ancestry.com/search/collections/7602/records/13653438"],
 ["History of Jasper County, Iowa (1878), Sherman township: Henry M. Kennington. The Iowa births are in the 1860 census; later censuses say Indiana", "http://sites.rootsweb.com/~iabiog/jasper/h1878/h1878-sherman.htm"],
 ["John's death certificate, 1915, which gives a birth date of 20 April 1825; the Find a Grave record for Crown Hill Cemetery has 20 May 1829; census of 1860 (Ancestry)", "https://www.findagrave.com/memorial/45930111/john-kennington"],
 ["Death certificates of Catherine Smyth, 1926, and Jane McGrath, 1914. Catherine's marriage and children are from other trees on Ancestry. Moses: censuses of 1870 and 1880, and the Shelbyville death index", "https://www.ancestry.com/imageviewer/collections/60716/images/44494_350068-01151?pId=4706349"],
 ["United States census, 1900; death certificates of John, 1950, and Robert Henry, 1957 (Ancestry)", "https://www.ancestry.com/imageviewer/collections/60716/images/45232_354477-00780"],
 ["United States census, 1900, Center township, Marion County: 1114 and 1504 Deloss Street (Ancestry)", "https://www.ancestry.com/search/collections/7602/records/4061779"],
 ["Indiana death certificates (Ancestry). Robert Francis's certificate has been read; the others are from the index", "https://www.ancestry.com/imageviewer/collections/60716/images/44494_350160-01403"],
 ["Indianapolis Fire Department roster (Allen County Public Library Genealogy Center); James's death certificate; Indianapolis Star, 14 March 1971, p. 109 (part of the notice seen)", "https://genealogycenter.info/search_indyfireroster.php?initial=K"]
]
ESSAY = {"id": "kenningtons-of-indianapolis", "title": "The Kenningtons of Indianapolis", "sub": "Blacksmiths, railwaymen and firemen, 1849 to 1972",
         "side": "maternal", "date": "23 December 2026", "hero": M+"indianapolis-1904.jpg",
         "intro": "The brothers and sisters who left Bessborough for Indiana, and Eliza, who followed her sons there at 59.",
         "blocks": E, "sources": SOURCES}

if __name__ == "__main__":
    f = "data/essays.json"
    old = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []
    out = [x for x in old if x["id"] != ESSAY["id"]] + [ESSAY]
    json.dump(out, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("essays:", [x["id"] for x in out], "| words:", sum(len(b["x"].split()) for b in E if b["t"] == "p"))
