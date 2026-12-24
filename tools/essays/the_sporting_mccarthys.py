"""The fifth essay: The Sporting McCarthys (written 24 Dec 2026).

Run from the repo root: python3 tools/essays/the_sporting_mccarthys.py
Same markup and rules as kenningtons_in_ireland.py: say how sure each link is, and name nobody living.
"""
import json, os

E = []
def h(t, id): E.append({"t": "h", "x": t, "id": id})
def p(*t):
    for x in t: E.append({"t": "p", "x": x})
def fig(file, cap, credit, url="", wide=False, small=False): E.append({"t": "fig", "file": file, "cap": cap, "credit": credit, "url": url, "wide": wide, "small": small, "marks": [], "w": None, "h": None})
def ev(id, cap, small=False): E.append({"t": "ev", "ev": id, "cap": cap, "small": small})
def pair(n=2): E.append({"t": "row", "n": n})
M = "media/essays/"

C = "https://commons.wikimedia.org/wiki/File:"

p("On a Saturday night in October 1934 about three thousand people waited on the road outside Kilfinane, in County Limerick, with torches and a brass and reed band. Tar barrels blazed all over the town. The crowd was there for [[I262552337659|Tommy McCarthy]], who was on his way home from Dublin with an All-Ireland medal.",
  "The band led him to his mother's door on the main street. The chairman of the hurling club told the crowd that if his father were there that night, 'he would indeed be a proud man'.{1} He had good reason to say so. The town had done all this once before, thirty-six years earlier, and [[I262552053966|Thomas McCarthy]] had looked after the money.")
ev("ev-news-mccarthy-tom-1934-homecoming", "The Kerryman's two reports of the homecoming, 13 October 1934.", True)

h("The treasurer", "treasurer")
ev("ev-oih-thomas-nora-mccarthy-1905", "Thomas and Norah McCarthy, about 1905.", True)
p("Thomas had a big shop on the main street. We have found nothing to say that he hurled himself. He was the man who kept the club going: its treasurer, its manager, and one of those who paid.",
  "The club was called the Emmets, and in the 1890s nobody wanted it on their land. An old follower remembered the team being hunted from field to field and training on the mountain. One Sunday they tried the parish priest's field. He drove in, picked up a coat and a pair of boots, and drove off with them. They came back that night, and he ended up one of the club's best supporters.{2}",
  "From January 1896 to July 1902 they were not beaten.{2} In May 1898 they won the Limerick championship of 1897 by a single point, 4-9 to 4-8, over Cappamore. That gave them the right to play for the county, with a few men added from other clubs. They beat Cork, and on 20 November 1898 met Kilkenny at Tipperary town.{3}")
h("The boots", "final")
p("The story in Kilfinane is that the men always played barefoot. For the final their supporters clubbed together and bought them boots. The field was mud, the boots were a disaster, and Kilkenny led by 2-4 to 1-1 at half-time. The captain, Denis Grimes, had them take the boots off. In the second half Limerick scored 2-3 and Kilkenny did not score at all.{4}",
  "It finished 3-4 to 2-4. It was the first hurling title that Limerick had won, and the first of many.")
fig(M+"kilfinane-2009.jpg", "Kilfinane today. The bonfires of 1898 and 1934 were lit on the old moat above the town.", "John Salter, 2009, CC BY-SA 2.0", C+"Kilfinane_village_centre._-_geograph.org.uk_-_1534880.jpg", wide=True)
p("On St Stephen's Day Thomas gave out the county medals. He hoped, says the report, that 'futurity would witness still further victories'. When he had finished, Denis Grimes gave him a gold medal of his own. All but one of the medals from that All-Ireland have disappeared, and we do not know what became of his.{5}")
p("The same men won the Croke Cup. In 1905 Thomas put the club back on its feet, and two years later it won a tournament at Nenagh in which the prize was seventeen bicycles.{2}",
  "The full-back of 1897 was Seán Óg Hanley, who went to London and hurled there too. Many years later [[IBARRYTHOMAS1879|Tom Barry]], a first cousin of Thomas's wife, was asked who was the best he had ever seen. Barry had won an All-Ireland himself, with London. He chose Hanley. His own story is in the essay on the Fenians and Volunteers.")

h("Horses", "horses")
p("Thomas's own sport was horses. He went to the races and to the Dublin Horse Show, and kept stallions and brood mares at Sycamore Lodge in Mortlestown. He died there in October 1913, at 45. His son Tom was eight.{5}")

h("Handball first", "handball")
p("Tom was born in 1905. There was no under-age hurling in his day, so he played with the men. But the game that first got him noticed was handball. A new ball court was opened in Kilfinane when he was nineteen, and he became one of the best players the town had. In 1926 he and Willie Hannon were runners-up in the county junior doubles, played with the hard ball. The next February he beat Paddy Clohessy of Fedamore in the singles. Seven years later the two of them won an All-Ireland together.",
  "On 25 July 1926 Kilfinane lost to a famous Claughaun team from Limerick city. Tom was put to mark their star, Joe O'Grady, and did it so well that he was picked for the county.{2}")

h("Full-back", "fullback")
fig(M+"limerick-1934.jpg", "The Limerick team of 1934. Tom is in the second row, fifth from the left according to the caption in the book.", "From the family's album; the book it was copied from is not named", "", wide=True)
p("By 1933 he was the full-back on one of the great teams. Limerick, with Mick Mackey at centre-forward, played in four All-Ireland finals in a row, and Tom was in every one. They lost to Kilkenny by four points in 1933 and by one in 1935. In 1934 they drew with Dublin, and won the replay by 5-2 to 2-6. In 1936 they beat Kilkenny by 5-6 to 1-5.{6}",
  "The full-back's job is to stand in front of his own goal and stop the best forward on the other side. Before the replay in 1934 the Limerick Leader called him the 'mainstay' of the team and its finest physical specimen.{7} He was remembered for a Munster championship game in which Martin Kennedy of Tipperary, one of the most dangerous forwards in Ireland, did not get a score off him.{8}")
p("**The medals.** He had two All-Irelands, and four Munster championships from 1933 to 1936. He also won the Railway Cup with Munster four times, on St Patrick's Day at Croke Park, in 1934, 1935, 1937 and 1938. His obituary adds five National Leagues in a row. The GAA's record book puts him in the winning teams of 1935 to 1938 but not in the one for 1934, so it may have been four.{6}")
fig(M+"tom-maurice-mccarthy.jpg", "Tom, on the left, with his brother Maurice, who became a colonel in the army.", "From the family's album; the book it was copied from is not named", "", small=True)

h("Yankee Stadium", "yankee-stadium")
ev("ev-news-mccarthy-tom-1936-portrait", "Tom in the Evening Echo on the day the team sailed, 9 May 1936.", True)
p("In May 1936 the Limerick team went to America. They drove into Cork in a bus done up in green and white, with the Irish and American flags, and sailed from Cobh the next morning on a liner called the Manhattan.{13} About five thousand people met the ship in New York, and some of them had last seen the hurlers when they were boys together at home.{14}",
  "They played New York twice, at Yankee Stadium. In the first match, on 17 May, Limerick were ahead at half-time, and then New York came at them. The Kerryman's man in New York wrote that for ten minutes they could not break down 'this desperate defense by Cross, McCarthy, etc.' At one point a ball ran past Tom while he was diving at the New York forwards to keep them off his goalkeeper. Limerick won by 16 points to 9.{14}",
  "A week later fifteen thousand people sat in blazing sun and saw them win again, by 6-3 to 0-8. That gave them the Reeves Cup.{15} They went on to Boston and won there more easily. British Pathé filmed a match at Yankee Stadium on that tour, and the film can be seen online.{16} We have not yet gone through it to look for Tom.")
ev("ev-news-limerick-1936-american-tour", "The Limerick team on the tour, Kerryman, 30 May 1936. The paper does not name the men.")
p("Bonfires were lit when they got back to Limerick on 9 June. The Mayor met the bus in his robes. He told the crowd that the county had had great teams before, 'such as that of Kilfinane, away back in 1897', and that this was the greatest of them all.{17} Kilfinane's treasurer in 1897 was the father of the full-back he was welcoming home.")

h("The Manhattan", "manhattan")
p("On 1 March 1938 Tom married Christina Rodgers in the church at Kilfinane, with a Patrick McCarthy, probably his brother, as a witness.{18} She went to America ahead of him.{19} That summer he gave up the game to follow her. The town made him a presentation, and so did the County Board. On Saturday 30 July he sailed from Cobh, on the same ship as before. He was a few days short of thirty-three.",
  "Two girls at the convent school wrote essays about him for the national folklore collection just before he left. One of them counted his prizes at about sixty silver medals, ten gold ones and two silver cups. The other said that he would take with him the 'fondest love' of everyone who followed hurling.{19}")
ev("ev-news-mccarthy-tom-1938-sailed", "A cutting from the family's album, August 1938.", True)
p("In America he stayed with the game. In 1951 he led the men who put the Limerick team there back together. He managed it for years, and in 1962 it won the New York championship.{8}",
  "He kept greyhounds all his life. In September 1964 he wrote from Long Island to a friend in Kilfinane, offering to sell the man's dogs for him. An American buyer, he explained, would want them timed over 550 yards, not the Irish 525.{9}",
  "**The dinner.** He had just been home, for a holiday with his wife. The men of the 1930s gave him a dinner at the Shannon Arms in Limerick, and it was almost certainly on that visit. Every dish was named after a club. They ate Mayonnaise of Croom Salmon and Roast Ahane Chicken with Bread Sauce Kilfinane, then Sweet Fedamore Trifle, and finished with New York Coffee. Mick Mackey spoke for the team. When it was Tom's turn he could hardly speak. 'The memory of this night will live with me forever,' he said.{2}")
h("The youths' hero", "hero")
p("Tom died in New York in June 1968, aged 62, and Kilfinane held a memorial Mass for him. That summer the under-14 hurlers, thirty-four boys, had started a prize of their own. They called it after him. In September they went up to the All-Ireland final to choose the winner, and picked Mick Roche, the captain of Tipperary.{10} In 2011 the President of the GAA came to Kilfinane to unveil a plaque to Tom.{11}")

h("Other games", "others")
p("Tom's younger brother [[I262552053082|Robert]] went into the bank and took up rugby. He played with the Dolphin club, by his obituary, probably when he worked in Cork.{12} We have looked for his name in the match reports and not found it, though there are far too many R. McCarthys to be sure.",
  "He married into a golfing family. His father-in-law, [[I262552054140|Patrick Kickham]], played off 17 at Enniscorthy in the 1930s, and Patrick's wife [[I262552054143|Brigid]] was a leading member of the club.")

h("Full-back again", "full-back-again")
p("In August 2018 Limerick won the All-Ireland for the first time in forty-five years. For the last twenty minutes of the final they had a McCarthy from Kilfinane in the defence. Richie McCarthy of the Blackrock club had been the county's full-back for years and an All-Star in 2013.{20}",
  "His brother, who is a journalist, wrote that Tommy McCarthy was a cousin. The two families probably join at Tom's grandfather, [[I262552336254|John McCarthy]], and his brother [[I262552668185|Henry]], both born in Kilfinane in the 1820s. Richie's parents' pub is the shop that Tom's father and Tom himself used to run. The McCarthys have had it since 1819, and Tom's plaque is on the wall.{22} The sign says John McCarthy and Sons, and that is probably Tom's grandfather. The shop still traded in his name in 1904, seventeen years after he died.{23} The Liam MacCarthy Cup was brought there that week. A grandson of Tom's had once come from America to see the place, and showed them Tom's All-Ireland medal.{21}")

SOURCES = [
 ["Kerryman, 13 October 1934, 'Kilfinane Notes'", "https://irishnewsarchive.com/?a=d&d=KER19341013.1.26"],
 ["Séamus Ó Ceallaigh, 'Great Limerick Sportsmen: Tommy McCarthy of Kilfinane', Limerick Leader, two parts, 1960s. He says that Thomas lived to see his son play, which is a slip: Thomas died in 1913. The opening of the ball court is from the Cork Examiner, 16 May 1925, page 2", "https://limericklocalstudies.ie/wp-content/uploads/sportsmen/mccarthytommypts1&2.pdf"],
 ["Tom Aherne in Green and White, summer 2019, on Denis Grimes and the team of 1897", "https://www.thegreenandwhite.com/files/GW-Summer-2019.pdf"],
 ["Jim Regan, The Sport of Hurling, for the boots; Green and White, summer 2019, for the scores", "https://www.ouririshheritage.org/wp-content/uploads/2021/06/Lives-of-Our-Irish-Ancestors-Hurling.pdf"],
 ["Kilfinane Coshlea Historical Society, 1911 Census Project, the McCarthys of Mortlestown", "https://www.ouririshheritage.org/content/archive/place/kilfinane-coshlea-historical-society/1911-census-project/mortlestown/mccarthy-occupants-house-no-2"],
 ["Gaelic Athletic Association, full records 1887 to 2021: finals, National League and Railway Cup teams", "https://www.gaa.ie/api/images/image/upload/t_q-best/t8bphnbixyanijooj1un.pdf"],
 ["Limerick Leader, 29 September 1934, page 15", "https://irishnewsarchive.com/?a=d&d=LML19340929.1.15"],
 ["'Death of Tom McCarthy: One of the Greatest', 22 June 1968, copied by the Kilfinane Coshlea Historical Society", "https://www.ouririshheritage.org/content/archive/place/kilfinane-coshlea-historical-society/1911-census-project/mortlestown/mccarthy-occupants-house-no-2"],
 ["Letter of 29 September 1964, Kilfinane Coshlea Historical Society; Evening Echo, 2 September 1964, page 4, for the visit home", "https://www.ouririshheritage.org/content/archive/place/kilfinane-coshlea-historical-society/topics-kilfinane-coshlea-historical-society/letter-from-hurling-star-tom-mccarthy"],
 ["Evening Echo, 21 August 1968, page 8; Tipperary Star, 14 September 1968, page 3", "https://irishnewsarchive.com/?a=d&d=EEC19680821.1.8"],
 ["Limerick Leader, 24 August 2011, as cited by Wikipedia", "https://en.wikipedia.org/wiki/Tommy_McCarthy_(hurler)"],
 ["'Bank Manager's Fatal Collapse', 3 May 1967, copied by the Kilfinane Coshlea Historical Society", "https://www.ouririshheritage.org/content/archive/place/kilfinane-coshlea-historical-society/1911-census-project/mortlestown/mccarthy-occupants-house-no-2"],
 ["Cork Examiner, 9 May 1936, page 10; Evening Echo, 9 May 1936, page 8", "https://irishnewsarchive.com/?a=d&d=IEX19360509.1.10"],
 ["Tomás Bairéad, 'Came to Conquer', Kerryman, 30 May 1936. New York had a McCarthy of their own, Teddy, but this report marks him 'N.Y.'", "https://irishnewsarchive.com/?a=d&d=KER19360530.1.23"],
 ["Irish Independent, 25 May 1936, page 16; Evening Echo, 25 May 1936, page 8", "https://irishnewsarchive.com/?a=d&d=IND19360525.1.16"],
 ["British Pathé film of 1936, shown by IrishCentral", "https://www.irishcentral.com/roots/history/hurling-yankee-stadium.amp"],
 ["Limerick Leader, 10 June 1936, page 3, which also has the Boston match", "https://irishnewsarchive.com/?a=d&d=LML19360610.1.3"],
 ["Certificate of marriage from the register of Kilfinane parish, copied 26 July 1988, in the family's album", ""],
 ["Schools' Collection, National Folklore Collection, volume 510, pages 265 to 267, Clochar San Pól, Kilfinane", "https://www.duchas.ie/en/cbes/4922045/4847093"],
 ["RTÉ, 25 November 2019", "https://www.rte.ie/sport/gaa/2019/1125/1094994-mccarthy-announces-end-of-limerick-career/"],
 ["Barry McCarthy, 'The making of All-Ireland winner Richie McCarthy', Irish Examiner, 25 August 2018", "https://www.irishexaminer.com/sport/gaa/arid-30864409.html"],
 ["Kilfinane Coshlea Historical Society, 'John McCarthy and Sons, Funeral Directors'. The join between the families is worked out from gravestones and the census of 1911; the last step, to the present owners, is not proved", "https://www.ouririshheritage.org/content/archive/place/kilfinane-coshlea-historical-society/topics-kilfinane-coshlea-historical-society/john-mccarthy-and-sons-funeral-directors"],
 ["Letter from a customer to 'Messrs John McCarthy and Son, Kilfinane', Nationalist and Leinster Times, 25 June 1904, page 2", "https://irishnewsarchive.com/?a=d&d=CNT19040625.1.2"],
]

ESSAY = {"id": "the-sporting-mccarthys", "title": "The Sporting McCarthys", "sub": "Hurling, handball, horses and a little rugby, 1896 to 2018",
         "side": "paternal", "date": "24 December 2026", "hero": M+"limerick-1934.jpg",
         "intro": "A shopkeeper who ran the first Limerick team to win the All-Ireland, and the son who won it twice more.",
         "blocks": E, "sources": SOURCES}

if __name__ == "__main__":
    f = "data/essays.json"
    old = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []
    out = [x for x in old if x["id"] != ESSAY["id"]] + [ESSAY]
    json.dump(out, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("essays:", [x["id"] for x in out], "| words:", sum(len(b["x"].split()) for b in E if b["t"] == "p"))
