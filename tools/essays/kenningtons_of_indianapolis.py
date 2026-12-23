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

p("Eliza Kennington was about 59 when she left her husband, his forge and Ireland. She did not go into the unknown. There had been Kenningtons in Indianapolis for forty years by then. Three of them were very probably her husband's own brother and sisters, and one of the three had sat on the city council.",
  "This is the American half of a story that begins in the essay on the Kenningtons in Ireland, with a blacksmith at The Avenue and a fence. It is pieced together from censuses, city directories, newspapers and death certificates. No letters have come to light.")

h("The councilman", "first")
p("[[I262557289516|John Kennington]] the blacksmith and his wife [[IMATHEWSANN|Ann Mathews]] had a large family at Bessborough. Another family's tree says eleven children. The one who made a name for himself was [[IKENROBERT1832|Robert]]. He came to America in 1849, when he was 17 and the Famine was not yet over, and by 1860 he was a blacksmith in Indianapolis with a wife named Bridget and three small children.{1}",
  "He did not stay at the anvil. In 1867 he was a bar-keeper, and in 1868 he had a saloon with a bowling alley. The next year the Sixth Ward sent him to the city council, and he sat there until 1875. The Evening News did not take to him. In 1873 its reporter noted that he 'looked sombre and sullen' at a dull meeting, and in March 1875 it advised 'the O'Kennington' to retire to private life.{2}")
pair()
ev("ev-kennington-robert-1869-council", "The city government of 1869, with Robert among the councilmen.")
ev("ev-kenningtons-indianapolis-1868-directory", "Three Kenningtons in the directory of 1868.")
p("He took the advice slowly. He kept a grocery, became assistant street commissioner, and then a street contractor. When he died in June 1910 the papers called him one of the best known Democrats on the South Side, and a native of Kilkenny. He left two sons, [[IKENJOHNR1859|John]] and [[IKENFRANK1875|Frank]], and two daughters, Catherine Brennan and Anna Clark. Another daughter, Lizzie, had died in 1902.{3}",
  "The obituary also names two sisters. One was Kate Smith, born [[IKENCATHERINE1828|Catherine Kennington]] in 1828, who called one of her sons Ralph Kennington Smith and lived to 98. The other was [[IKENJANE1843|Jane]], the wife of Dennis McGrath. Jane died in 1914, when she was about 71. Catherine, Robert and Jane are buried in the same cemetery, Crown Hill.{4}")
ev("ev-kennington-robert-1910-death", "Robert's death certificate, 1910. It names both parents.", small=True)

h("John, Moses and the lieutenant", "others")
p("Two more men of the name were in the city with Robert. [[IKENJOHN1829|John]] was driving a team of horses there in 1860. He worked at the gas works, and later became a contractor. His grave record says that he was born at 'Pilltown', though it puts the place in Cork, and his death certificate says that his father was a John Kennington. That sounds like another brother. Yet Robert's obituaries, as far as we can read them, mention only the sisters, and John was alive then, in the same city. He may have been a cousin.{5}",
  "The other was [[IKENMOSES1840|Moses]], a blacksmith. The directories have him in Indianapolis in 1867 and 1868. By 1870 he had moved to Shelbyville, less than thirty miles away, with his wife [[IBARRETTMARY|Mary Barrett]], and he was still there in 1880. He could neither read nor write. He had sons called [[IKENRICHARD1867W|Richard]], Harry and [[IKENJOSEPHM1871|Joseph Moses]]. Richard ended his days in Seattle, and Joseph drove railway engines. The Moses who died at Shelbyville in September 1887 was probably him.",
  "Was Moses a brother too? It would settle an old question at The Avenue, because a second Moses in the smith's family would make the farmer next door a cousin. Everything about him fits: the trade, the place, the company he kept and the names of his sons. But no record names his parents, and there were three men called Moses Kennington at Ballyglassoon in 1850. For now he is a likely brother and no more.{6}")
p("John's son [[IKENRALPH1861|Ralph]] spent 39 years with the Monon railway. Ralph's only child that we know of, [[IKENROBERTE1893|Robert Edward]], studied at Butler and the University of Michigan and became a lawyer. He enlisted a month after America entered the war. On 4 August 1918 he was killed near Chéry-Chartreuve in France, a first lieutenant of the 58th Infantry, aged 25. His parents gave a house for the use of the men who came back. Robert E. Kennington Post 34 of the American Legion in Indianapolis still bears his name.{7}",
  "Four boys are listed next to John's household in 1880, with no parent beside them: Henry, Robert, Richard and Walter, aged from ten down to two. We do not know whose they were. Walter married, and seems to have lost a son of six in 1922 and his wife Bertha in 1949. He died in November 1950.")

h("From the forge to the railway", "railway")
fig(M+"indianapolis-1904.jpg", "The centre of Indianapolis in 1904. The monument to Indiana's soldiers had been finished two years before.", "Detroit Photographic Company, 1904 (detail). Public domain", "https://commons.wikimedia.org/wiki/File:Detroit_Photographic_Company_(0339)_-_Soldiers%27_and_Sailors%27_Monument,_Indianapolis.jpg", wide=True)
p("In 1890 [[IKENRICHARD1843|Richard]] and [[IGAMBLEELIZA1845|Eliza]]'s sons [[IKENSON1868|John]] and [[IKENROBERT1871|Robert Henry]] left The Avenue. John was 21 or 22, and Robert was 18. It was the year their father fought young James on the Tinakelly road, and Robert had helped him home. Their brother [[IKENRALPH1870_BG|Ralph]] stayed behind, and kept the forge until he was an old man.",
  "They took the trade with them. In 1900 the census finds both men in railway works, Robert as a blacksmith and John as a blacksmith's helper. John spent his working life in the shops of the Pennsylvania Railroad and ended as a machinist. Robert was a blacksmith on the 'Big Four', the Cleveland, Cincinnati, Chicago and St Louis line. Their father and grandfather had made shoes for horses beside a great house. They made parts for steam engines.{8}")
pair()
ev("ev-kennington-john-1950-death", "John, the eldest: 'Machinist, Penn. R.R. Shops'.")
ev("ev-kennington-robert-henry-1957-death", "Robert Henry: 'Blacksmith, Big 4 R.R.'")

h("Deloss Street", "deloss")
p("Eliza arrived in 1899, the year after the magistrates at Piltown had failed to settle her separation. The next summer she was living in Deloss Street with Robert, who was not yet married, and keeping his house. John and his wife [[IMCGUIREHELENA|Helena McGuire]] were a few minutes' walk away, with four children under seven. The census-taker asked how long she had been in the country, and wrote down a nought.{9}",
  "Her youngest, [[IKENSUSAN1880|Susan]], came out too. In the census Eliza said that she had had seven children, and that four were living. They were these three and Ralph, who was still at home in Ireland with his father. When Richard drowned in 1910 she became a widow, and that is what her own certificate calls her. She died in March 1922. Susan, the last of Richard and Eliza's children, died in Indianapolis in 1972, at 92.")
ev("ev-kennington-eliza-1922-death", "Eliza's death certificate, 1922. Robert gave the details, down to his grandfather Francis Gamble.", small=True)
p("John and Helena's house had more than its share of grief. A baby, John Joseph, died in 1903. [[IKENMARYALICE1900|Mary Alice]] died in 1914, at 14, and [[IKENEFFIE1897|Effie]] in 1917, at 20. [[IKENROBERTF1899|Robert Francis]] had got as far as college. He was a student at Butler, in Indianapolis, when he fell ill with tuberculosis, and he died in a sanatorium in June 1921. He was 22.{10}")

h("Firemen", "firemen")
p("One of the sons who lived was [[IKENJAMESD1904|James David]], born in 1904. In May 1931 he joined the Indianapolis Fire Department, and he stayed until August 1968. His son [[IKENWILLIAMC1924|William]] joined on New Year's Day 1947, so for more than twenty years there were two Kenningtons on the strength, father and son. William retired in 1972.{11}",
  "James served in the army in the Second World War. The Indianapolis Star reported his death in March 1971, under a headline about his forty years as a fireman. It said that he belonged to Christ Church Cathedral, which is Episcopal, the American cousin of the Church of Ireland. His grandparents had been married in the Church of Ireland at Kilmeaden more than a century before.")
ev("ev-kennington-james-1971-death", "James David Kennington: 'City Fireman, Indianapolis Fire Department'.", small=True)
p("He was a grandson of Richard the blacksmith, and so a first cousin of [[IKENWILLIAM1917|Billy]], Olive and Emily, the children of the forge at The Avenue. We do not know whether they ever wrote to one another. If any of James's family read this, they may know more than we do.")

SOURCES = [
 ["United States census, 1860 and 1900, Indianapolis (Ancestry); Robert's death certificate, 1910. The eleven children are listed in the Speakman-Calkins tree on Ancestry, without a source", "https://www.ancestry.com/search/collections/7602/records/13653438"],
 ["Indianapolis directories, 1867, 1868, 1869 and 1871 (Ancestry). His years on the council: B. R. Sulgrove, History of Indianapolis and Marion County (1884). Evening News, 29 April 1873, page 3, and 13 March 1875, page 4 (Newspapers.com)", "https://www.ancestry.com/imageviewer/collections/2469/images/11591578?pId=5134755688"],
 ["Indianapolis News, 24 June 1910, page 26; Indianapolis Star, 25 June 1910, page 14 (read in part, from the previews on Newspapers.com); United States census, 1880 and 1900", "https://www.newspapers.com/search/?query=Kennington&dr_year=1910-1910&p_province=us-in&p_city=indianapolis"],
 ["Death certificates of Jane McGrath, 1914, and Catherine Smyth, 1926. Catherine's children are from other trees on Ancestry", "https://www.ancestry.com/imageviewer/collections/60716/images/44494_350068-01151?pId=4706349"],
 ["John's death certificate, 1915, which gives a birth date of 20 April 1825 and, wrongly it seems, a birthplace in Scotland; the Find a Grave record has 20 May 1829; censuses of 1860 and 1880 (Ancestry)", "https://www.findagrave.com/memorial/45930111/john-kennington"],
 ["Moses: directories of 1867 and 1868; censuses of 1870 and 1880; Shelbyville death index, 1887; Joseph's death certificate, 1945; Washington death records, 1932 (Ancestry). Ballyglassoon: Griffith's Valuation", "https://www.ancestry.com/imageviewer/collections/2469/images/11573279?pId=5134734107"],
 ["Gold Star Honor Roll (Indiana Historical Commission, 1921), Marion County. The house: Towne Post Network, 'The American Legion Post #34 Opens Its New Location'", "http://genealogytrails.com/ind/marion/ww1_1914-1918.html"],
 ["United States census, 1900; death certificates of John, 1950, and Robert Henry, 1957 (Ancestry)", "https://www.ancestry.com/imageviewer/collections/60716/images/45232_354477-00780"],
 ["United States census, 1900, Center township, Marion County: 1114 and 1504 Deloss Street (Ancestry)", "https://www.ancestry.com/search/collections/7602/records/4061779"],
 ["Indiana death certificates (Ancestry). Robert Francis's certificate has been read; the others are from the index", "https://www.ancestry.com/imageviewer/collections/60716/images/44494_350160-01403"],
 ["Indianapolis Fire Department roster (Allen County Public Library Genealogy Center); James's death certificate; Indianapolis Star, 14 March 1971, p. 109 (part of the notice seen)", "https://genealogycenter.info/search_indyfireroster.php?initial=K"]
]
ESSAY = {"id": "kenningtons-of-indianapolis", "title": "The Kenningtons of Indianapolis", "sub": "A councilman, railwaymen, a lieutenant and firemen, 1849 to 1972",
         "side": "maternal", "date": "23 December 2026", "hero": M+"indianapolis-1904.jpg",
         "intro": "The brother and sisters who left Bessborough for Indiana, and Eliza, who followed her sons there at 59.",
         "blocks": E, "sources": SOURCES}

if __name__ == "__main__":
    f = "data/essays.json"
    old = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []
    out = [x for x in old if x["id"] != ESSAY["id"]] + [ESSAY]
    json.dump(out, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("essays:", [x["id"] for x in out], "| words:", sum(len(b["x"].split()) for b in E if b["t"] == "p"))
