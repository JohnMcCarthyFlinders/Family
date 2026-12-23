"""The fourth essay: Fenians and Volunteers (written 23 Dec 2026).

Run from the repo root: python3 tools/essays/fenians_and_volunteers.py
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
WS = "https://bmh.militaryarchives.ie/reels/bmh/BMH.WS0883.pdf"

p("On 2 September 1941 Robert McCarthy, a bank clerk from Kilfinane in County Limerick, married Catherine Kickham at Cahir. His brother Jack had been adjutant of the East Limerick Brigade of the IRA. Two of her grandmother's brothers had been out in the Fenian rising of 1867, and her father was a kinsman of Charles Kickham, who had led the Fenians for nine years. The priest who married them was the Fenians' nephew.",
  "This is the story of those three families, the [[I262552326992|McCarthys]], the [[IONEILLPHILIP|O'Neills]] and the [[I262557483291|Kickhams]], from 1848 to 1921. The Fenians among them came by way of the Kickham marriage. We have looked for a McCarthy of Kilfinane in the rising and have not found one.{1}")
fig(M+"fenians-map.png", "Where it happened. The wood where Crowley was killed in 1867 is only about six miles from the McCarthys' shop in Kilfinane.", "Drawn for this site; outline from Natural Earth, public domain", "", wide=True)

h("The kinsman from Mullinahone", "kickham")
fig(M+"charles-kickham.jpg", "Charles J. Kickham in the 1870s, when he was president of the Irish Republican Brotherhood.", "A. Lesage, Dublin, public domain", C+"Charles_Kickham,_circa_1870s_(cropped).png", small=True)
p("[[I262557483291|Charles Joseph Kickham]] was born in 1828, a shopkeeper's son from Mullinahone in County Tipperary. At thirteen he was drying gunpowder when it blew up in his face. It ruined his sight and his hearing for life.",
  "He was twenty when the Young Irelanders came through Mullinahone in July 1848, looking for a rebellion. He had been making pikes, and he rang the chapel bell to call the people out. The rising came to nothing, and he turned to writing. He joined the Fenians about 1861, though he would not take their secret oath, and then helped to edit their paper, the Irish People.{2}")
pair(2)
fig(M+"mullinahone-1848.jpg", "The muster at Mullinahone, July 1848, as an artist imagined it sixty years later. The bell is ringing behind the crowd.", "William Barnes Wollen, about 1909, public domain", C+"William_Barnes_Wollen_-_Muster_of_the_Irish_at_Mullinahone,_July_1848.jpg", small=True)
fig(M+"irish-people-1863.jpg", "The first number of the Irish People, 28 November 1863. Kickham moved to Dublin to help edit it.", "Wikimedia Commons, CC BY 4.0", C+"The_Irish_People_1863.jpg")
p("The police took him in November 1865, in the same house as the Fenian chief James Stephens. He sent his barrister away and defended himself, almost deaf and nearly blind, and was given fourteen years. 'I have endeavoured to serve Ireland, and now I am prepared to suffer for Ireland,' he told the court. After more than three years in English prisons he was let out in March 1869. The next year he lost an election for Tipperary by four votes, without campaigning. Knocknagow, the novel that people still remember, came out as a book in 1873. From that year until he died in 1882 he was president of the Irish Republican Brotherhood.{3}")
fig(M+"knocknagow-1918.jpg", "A still from the silent film of Knocknagow, released in 1918.", "Film Company of Ireland, public domain", C+"Knocknagow.jpg", small=True)
p("**How close was he?** When [[I262552054140|Patrick Kickham]] of Enniscorthy died in 1950, the Waterford News said that his father had been the novelist's cousin. On the tree they come out as second cousins. The baptisms at Mullinahone point the same way, but the last step back, to two brothers of the 1700s, is likely and not proved.")
ev("ev-news-kickham-hour-1940", "In June 1940 Patrick gave the vote of thanks at a lecture on 'his kinsman'. The paper calls him a descendant, which he was not: the novelist never married.", True)

h("Philip O'Neill, head centre", "philip")
p("Patrick Kickham married into another Fenian family. His wife [[I262552054143|Brigid Ahern]] was the daughter of [[IONEILLKATE|Kate O'Neill]], one of the family of [[IONEILLEDMUND|Edmund O'Neill]] and [[IMCCARTHYMARY_ON|Mary McCarthy]], who farmed at Ballycarnane, near Killeagh in east Cork. Mary is the one McCarthy in this story who raised Fenians. As far as we know she was no relation of the Kilfinane family.",
  "Her son [[IONEILLPHILIP|Philip]], born in 1839, joined as a young man. When the government began to lock up suspects without trial he heard that he was wanted, and got away to America. There he joined the Fenians who invaded Canada, and he was at the battle of Ridgeway on 2 June 1866. It was a small victory, and the American government put a stop to the rest. Philip came home to help with the rising.{4}")
fig(M+"ridgeway-1866.jpg", "The battle of Ridgeway, from a print made for the Irish American market. One of the Fenian flags carries the letters IRA.", "Published by Thomas Kelly, New York, about 1870. Library of Congress, public domain", C+"The_battle_of_Ridgeway,_C.W._June_2nd_1866_LCCN2004669162.jpg", wide=True)
p("He was made head centre, or local leader, for Killeagh. On the night of 5 March 1867 he was told to march his men to Castlemartyr, meet the Midleton Fenians there and attack the police barrack. The attack began too soon. Timothy Daly, who led the Midleton men, was shot dead, and the rest scattered.",
  "Philip hid in the hills. When he thought it was safe he went home, and on the evening of Friday 29 March the Killeagh police came for him. His is the first name on the list of arrests in the Cork Examiner.")
ev("ev-news-oneill-philip-1867-inquiry", "The Cork Constitution's report of the identity parade, 11 April 1867. Philip is the first man named.", True)
p("**The informer.** When Philip died in 1911 the Southern Star told how an informer had failed to pick him out. The Cork Constitution had reported it at the time, and it was a closer thing than that. The informer was a blacksmith, Daniel Doyle, and Philip was one of the men he had sworn against. At Midleton, on 10 April, the prisoners' solicitor talked the magistrate into fetching eight strangers in from the street and standing them among the thirteen accused.",
  "Doyle picked out eleven. He missed Philip and a man named Connell. The magistrate said that the evidence against O'Neill was strong, and over the solicitor's protest he let Doyle try again. Doyle missed him again, and Philip was free to go. The other eleven were sent to the county gaol in Cork to await trial.{5}",
  "Philip went back to America until things were quiet, then came home to farm.")
p("At Ballycarnane he was known as 'a quiet, unassuming individual' who had to be pressed to talk about any of it. He died in August 1911, and the Southern Star gave him most of a column. Old comrades carried him to his grave at Killeagh, beside Tim Daly's. Among the mourners were his niece Brigid and her husband Patrick Kickham.{4}")

h("Kilclooney Wood", "kilclooney")
p("The best-known Fenian of east Cork was Peter O'Neill Crowley of Ballymacoda. His great-uncle, Father Peter O'Neill, had been flogged at Youghal in 1798 and transported to New South Wales. On the night of the rising he and Captain John McClure, an Irish American officer, took the coastguard station at Knockadoon. When nobody else rose they made for the mountains. On 31 March soldiers surrounded them in Kilclooney Wood, near Mitchelstown, and Crowley was shot as he tried to cross the river. His coffin was carried home on men's shoulders, and lay overnight at Killeagh.{6}",
  "The O'Neills of Ballycarnane called him a kinsman. When Philip's younger brother [[IONEILLJOHN_BOSTON|John]] died in South Boston in 1877, the Irish World said that he had been the 'companion-in-arms' of Crowley and McClure. In 1933 a nephew went further, and called both brothers 'survivors of Kilclooney Wood'. That cannot be true of Philip. On the Sunday that Crowley was killed he was locked up in Midleton. John could have been with the party earlier in the month, but the first telegram and the later histories agree that there were only three men in the wood at the end: Crowley, McClure and Edward Kelly.{7}")
ev("ev-news-oneill-philip-1867-arrest", "One column of the Cork Examiner, 1 April 1867: the first telegram about Kilclooney Wood and, further down, Philip's arrest two days before it.", True)
ev("ev-news-oneill-john-1877", "John O'Neill's death, as the Cork Examiner copied it from the Irish World of New York, October 1877.", True)
p("John had married in Boston in 1869 and worked as a stone cutter, then kept a store. He was 36. He left a widow and four children, and we have not been able to trace them.")
fig(M+"cork-national-monument.jpg", "The National Monument in Cork. Peter O'Neill Crowley is one of the four figures at the corners.", "William Murphy, 2011, CC BY-SA 2.0 (detail)", C+"National_Monument_on_the_Grand_Parade_in_Cork.jpg", small=True)
p("Their youngest brother, [[IONEILLJAMES1850|James]], was sixteen in 1867. He became a merchant in Kinsale, vice-chairman of the County Council and a follower of William O'Brien, the land campaigner. In October 1900 he was sent to the County Gaol for a fortnight, it seems for denouncing a man who had taken another's farm. Kinsale lit bonfires at every crossroads when he came home.",
  "When Cork was putting up its National Monument, the committee asked James for a photograph of Crowley. None had ever been taken. He wrote down what he remembered and sent it to one of his sons at boarding school, who drew face after face from the description. One morning James looked through the sketches and shouted: 'There he is!' The sculptor worked from that drawing.{8}")

h("A shop in Kilfinane", "kilfinane")
ev("ev-oih-jack-maccarthy-1920s", "Jack MacCarthy in the uniform of the new Irish army, 1920s.", True)
p("Kilclooney Wood is only a few miles from Kilfinane, where the McCarthys kept a big shop on the main street. [[I262552326992|Jack MacCarthy]], as he spelt it, was born in 1896, the eldest son of [[I262552053966|Thomas]] and [[I262552335782|Norah]]. In 1953 he wrote a long statement for the Bureau of Military History. He remembered a town with 'an underlying Fenian tradition', and a father who was a nationalist but had no time for the Irish Party at Westminster. Like James O'Neill in Kinsale, he followed William O'Brien. In 1910 a landlord's dispute with his tenants brought in extra police, and the townspeople boycotted them. There were baton charges, and tenants threw boiling water over bailiffs and police.",
  "At Clongowes in 1910 the boys were expected to stand in mourning for King Edward VII. Jack was one of the few who stayed in their seats. He joined the Irish Volunteers when they began, and in 1915 the Kilfinane company elected him captain. On Easter Sunday 1916 he marched about thirty men to Ballylanders. Between them they had two small revolvers and a pair of shotguns. They were sent home. A second order came in the middle of the Thursday night, and that was cancelled before dawn. Later he bought a rifle for £5 from an Australian soldier who was home on leave.{9}",
  "On the night of 27 May 1920 he was with the men who attacked and burned the police barrack at Kilmallock. Two policemen died there, and one of the attackers. Jack was in the house across the street, and the injury he records is from a curtain pole that fell on his head.{10}")

h("The keys", "keys")
ev("ev-news-mccarthy-raid-1920", "The police had already searched the shop in July 1920, when the sons were out. Cork Examiner, 26 July 1920.", True)
p("In August 1920 soldiers surrounded the shop in broad daylight. Jack was at his desk, halfway through a despatch about the military funeral of a dead comrade. Lieutenant Rolfe covered him through the glass with a revolver. Jack put his foot on the paper. His mother came in while Rolfe was going through the safe.",
  "Rolfe pieced together the scraps in the waste-paper basket, saw what he had, and went off, leaving Jack with an elderly constable called O'Connor. He had not actually told O'Connor to hold him. Jack remarked to the shop manager, loudly, that the officer would only break the locked drawers, offered to fetch his keys, and walked out of the room.",
  "There was a sentry at the side door. From an upstairs window Jack started a shouting match with a yardman, Tom 'Goatie' Brazzil, and signalled to him to unlock a door in the far wall. Then he walked down, still shouting at Brazzil, and straight past the sentry, who moved his rifle to let him by. He went through the postman's house, through a neighbour's and in at a window of the priest's house. When Rolfe came back, O'Connor told him that Mr MacCarthy had gone to get his keys.",
  "Jack was at the funeral next morning. After that he could not go home, and he lived with cousins, the Barrys of Ballylegan, near Glanworth in County Cork, until he joined the brigade's flying column in December. He wrote letters meant to persuade the police that he had left the country. Hannah Barry of Ballylegan was his grandmother's sister, and her son [[IBARRYWILLIAM1889|William]], who had the house, was his mother's first cousin.{11}")

h("The Barrys of Ballylegan", "barrys")
p("The house that took Jack in was no ordinary farm. Hannah and [[IBARRYTIMOTHY|Timothy Barry]] had fifteen children, and in 1911 all fifteen were alive. There were ten sons, and an obituary says that every one of them was an athlete.",
  "The eldest we know of, [[IBARRYDAVID1866|David]], became a doctor. In London in the 1890s he was one of the old Fenian circle who were putting their faith in the Gaelic games. His brother [[IBARRYTHOMAS1879|Tom]] went over in 1895 to learn the furniture trade. Tom was sworn into the IRB at the house of Dr Mark Ryan, where he also met John MacBride, Maud Gonne and W. B. Yeats.{12}")
fig(M+"london-hurlers-1903.jpg", "The London hurlers who beat Cork. A T. Barry and a J. Barry are in the team, but nobody has told us which faces are theirs.", "Unknown photographer, about 1903. GAA Museum and Archive, Croke Park, by way of London GAA", "https://www.londongaa.org/news-details/10070028/", wide=True)
p("On 2 August 1903, in heavy rain, London beat Cork by 1-5 to 0-4 in the final of the 1901 championship, which was running two years late. It is still the only senior hurling title that London has won. The printed team has two Barrys. William's obituary says that three of the brothers, Tom, Jack and Jim, were All-Ireland hurlers with London, and that William himself was Irish mile champion.{13}",
  "In 1906 Tom moved to Dublin, where he worked with Tom Clarke on a memorial to Wolfe Tone and lived in the same lodgings as Seán MacDermott. He moved to Cork in 1911 and was one of the first Volunteers there. So on Easter Sunday 1916, while Jack was marching his thirty men to Ballylanders, his mother's cousin was marching to Macroom. The Cork men hoped to meet the Kerry Volunteers and the guns from the Aud. They were sent home too. Tom died in 1969, an auctioneer of 89 and the last of the winning team. Asked once for the best hurler of his young days, he named a man from Kilfinane, Seán Óg Hanley.{12}",
  "By 1920 William had the farm. Liam Lynch, who commanded the brigade, generally broke his journeys there, and a comrade wrote that the household knew the risk and always made him welcome.{14} In January 1921 officers of six IRA brigades, from Cork, Tipperary and Limerick, met in the house with Lynch in the chair. That year another Barry house in Glanworth was burned as a reprisal.{11}")

h("The winter of 1921", "column")
fig(M+"flying-column-1921.jpg", "No photograph of Jack's column has been found. These are its neighbours, Seán Hogan's column of the 3rd Tipperary Brigade.", "Unknown photographer, about 1921, public domain", C+"Hogan's_Flying_Column.gif", wide=True)
p("He became adjutant of the column, and then of the brigade. In December 1920 two columns lay in the frost at Glenacurrane, near Mitchelstown, for a military convoy. Thomas Barry of Glanworth, who led the Cork men, remembered that Jack had the section at the Mitchelstown end. One lorry backed away from the firing, the other drove forward, and they ran into each other under the machine-gun. Two soldiers were killed, by Barry's count, and the rest surrendered. The lorries were set alight, but Jack came up to say that one of the fires had gone out. The men who went back to see to it found two dozen bombs that everyone had missed.",
  "With soldiers out looking for them, the two columns went to ground for a day or two at Kilclooney, 'near the wood made famous by O'Neill Crowley shot in 1867', as Barry put it. So Jack's column hid where the O'Neills' kinsman had been hunted down.{15}")
ev("ev-barry-statement-1950", "Three passages from Thomas Barry's statement of 1950: Jack and the lorry, the retreat to Kilclooney, and the meeting at Ballylegan.")
p("At Dromkeen, on 3 February 1921, Jack was in a worse fight, where eleven policemen were killed and only two got away. Two of the dead had been taken alive and were shot afterwards. Jack had written about Dromkeen in print and left that out. In his statement he put it in. The column commander had given the order, he said, as an answer to a British proclamation, and it was over by the time he came up from the other end of the position.{16}",
  "His mother's cousin [[IFITZMAURICEDR|Dr Maurice Fitzgerald]] of Mortlestown looked after the brigade's wounded, driving out at night through the curfew. Liam Hayes, who was hit at Dromkeen, had seventy visits from him. Once, when soldiers raided a house where he was treating a man, the doctor had the patient dressed and stood him by a thatcher's ladder, as if he were at work on the roof.{17}",
  "Another of his patients was [[IBARRYDAVID|David Barry]] of Parkclough, a relation of the Ballylegan family. He had been on hunger strike in Wormwood Scrubs before he joined the East Limerick column, and he was wounded in one of its ambushes. He is very likely the David Barry of Glanworth who is named among the men at Dromkeen. Afterwards he married Jack's sister [[I262552335783|Kathleen]].{18}")
ev("ev-news-maccarthy-plane-1950", "The Irish Press remembers Jack's aeroplane, 14 November 1950. It has the year wrong: it was 1921.", True)
p("**The aeroplane.** A few days after Dromkeen an RAF Bristol Fighter came down in a field at Bosnetstown, outside Kilfinane. Jack was in charge of the half-dozen men who had fired on it. The British said that it was already in trouble, and nobody can now say whether the shots made any difference. One airman had gone for help. The other, Andrew Mackay, was taken prisoner, and the column set the machine on fire.")
fig(M+"waterford-aeroplane-1920.jpg", "It was not the only one. This RAF machine from Fermoy, where Jack's aeroplane was also bound, came down on two houses in Waterford in November 1920.", "National Library of Ireland, P_WP_2891, no known copyright restrictions", C+"Aeroplane_on_roof_at_Barrack_Street,_Waterford_(5730990316).jpg", small=True)
p(
  "About twenty aeroplanes came over the town and dropped leaflets. If Mackay was not back in 48 hours there would be 'official reprisals'. The column answered that if Kilfinane burned he would be shot. The parish priest, Canon Lee, cycled out to see Jack and argued for the man, and on 13 February he was let go. He had left Jack a letter, saying that he had been 'treated with every possible consideration and respect'. The propeller came through the fire. It is on display in the National Museum at Collins Barracks in Dublin.{19}")

p("Jack spent the last months of the war in a dug-out at Stephenstown, near Elton: a wooden hut sunk into a ditch, roofed with sods and entered by a trap-door. This was brigade headquarters, and it had four bunks. When he looked back in 1953 he gave the credit to the country people who had fed and hidden them. They were, he wrote, 'the true heroes'.{20}")

h("Afterwards", "afterwards")
p("When the Treaty split the movement Jack took the government's side, because he did not think the IRA could fight the British again and win. He stayed in the army, edited its journal, An Cosantóir, and wrote the brigade's history. His papers are at the University of Limerick. He died a retired colonel in 1976.",
  "Thomas Barry, who had shared the ambush at Glenacurrane with him, went the other way. Free State soldiers captured him in County Wexford in August 1922, and he was not released until April 1924.{14}",
  "David Barry helped to found the Irish Tourist Association in Cork about 1924, and was its general manager when he died in March 1947. His coffin was carried to Kilcrumper, near Fermoy, under the tricolour, with six old comrades as a guard of honour. Liam Lynch is buried in the same place.{18}",
  "James O'Neill's son [[IONEILLEAMONN|Eamonn]] took the government's side too. He sat in the Dáil for West Cork, and was its deputy chairman from 1939 to 1943.{21}",
  "So at Cahir in 1941 there was a Fenian's nephew at the altar, [[IONEILLHUGH|Father Hugh O'Neill]], by then a chaplain in the Irish army. The bride was a Kickham, and the groom's family had seen their town threatened with burning. They were [[I262552053082|Robert]] and [[I262552053080|Catherine]] McCarthy, and this family comes from both sides of it.")
ev("ev-news-barry-david-1947", "The Cork Examiner on David Barry, 17 March 1947.", True)
ev("ev-news-mccarthy-kickham-1941", "The wedding of Robert McCarthy and Catherine Kickham, The Nationalist, 17 September 1941.", True)

SOURCES = [
 ["Marriage register, Cahir, 2 September 1941, and The Nationalist (Clonmel), 17 September 1941. Irish Newspaper Archives searched for McCarthy of Kilfinane with the Fenians, 1865 to 1890, on 23 December 2026: nothing found", ""],
 ["Mark Humphrys, Charles Joseph Kickham, the Fenian; J. Pellegrino, Charles Kickham (for the pikes and the bell)", "https://humphrysfamilytree.com/Kickham/fenian.html"],
 ["Humphrys, as above. The prisons were Pentonville, Portland and Woking", "https://humphrysfamilytree.com/Kickham/fenian.html"],
 ["Southern Star, 26 August 1911, page 1 (Irish Newspaper Archives). It gives 1865 for the suspension of habeas corpus, which was in February 1866", "https://irishnewsarchive.com/?a=d&d=SST19110826.1.1"],
 ["Cork Examiner, 1 April 1867, page 2, for the arrests, and Cork Constitution, 11 April 1867, page 3, for the inquiry (Irish Newspaper Archives). The Constitution says thirteen men, the Southern Star fifteen", "https://irishnewsarchive.com/?a=d&d=CCON18670411.1.3"],
 ["Ballymacoda.ie, Peter O'Neill Crowley and the 1867 Fenian Rising; Cork County Council, Heritage Centenary Sites of Rebel County Cork", "https://ballymacoda.ie/?p=866"],
 ["Cork Examiner, 1 April 1867 and 29 October 1877; The Liberator (Tralee), 4 February 1933 (Irish Newspaper Archives); Boston registers of marriages, 1869, and deaths, 1877", "https://irishnewsarchive.com/?a=d&d=TRL19330204.1.4"],
 ["Southern Star, 20 October 1900; The Liberator, 4 February 1933", "https://irishnewsarchive.com/?a=d&d=SST19001020.1.2"],
 ["Bureau of Military History, witness statement 883, Colonel John M. MacCarthy, 1953, pages 1 to 23 and 40", WS],
 ["Witness statement 883, pages 46 to 48; Century Ireland (RTÉ), on the attack at Kilmallock", "https://www.rte.ie/centuryireland/index.php/articles/two-policemen-killed-in-kilmallock-barracks-attack"],
 ["Witness statement 883, pages 56 to 65; Thomas Barry's statement, 1950, pages 23 and 24, for the meeting and the burning; censuses of 1901 and 1911, Ballylegan. The Irish History 1919-1923 Chronology dates the meeting to 6 January", "http://irishhistory1919-1923chronology.ie/january_1921.htm"],
 ["Evening Echo, 24 May 1969, page 1; Sunday Independent, 13 February 1966, page 2 (Raymond Smith); Holly Bough, 1958, page 66; census of 1911, Ballylegan", "https://irishnewsarchive.com/?a=d&d=EEC19690524.1.1"],
 ["London GAA, on the final of 1901; Irish Examiner, 25 April 1959, page 6, for William Barry. We have not confirmed the mile title in the papers of the time", "https://www.londongaa.org/news-details/10070028/"],
 ["Thomas Barry, notes on Liam Lynch and on 1922, about 1953. National Library of Ireland, Florence O'Donoghue Papers", "https://catalogue.nli.ie/Record/vtls000858144"],
 ["Statement of Captain Thomas Barry, 29 September 1950, pages 7 to 9. National Library of Ireland, Florence O'Donoghue Papers, MS 31,321", "https://catalogue.nli.ie/Record/vtls000669884"],
 ["Witness statement 883, pages 66 to 68, 81 and 82; the number killed at Dromkeen from Wikipedia and the UK Police Memorial. The Wild Geese compares his accounts", WS],
 ["Limerick newspapers, September 1940, through the Kilfinane Coshlea Historical Society", "https://www.ouririshheritage.org/content/archive/place/kilfinane-coshlea-historical-society/1911-census-project/mortlestown/fitzgerald-occupants-house-no-3-2"],
 ["Cork Examiner, 17 and 18 March 1947; Kerryman, 22 March 1947, page 7; report of Dr Fitzgerald's funeral, 1940; The Wild Geese, on Dromkeen", "https://irishnewsarchive.com/?a=d&d=IEX19470317.1.5"],
 ["National Museum of Ireland, HE:EW.1557; Landscapes of Revolution, on Kilfinane; University of Limerick, P46/1/4/1 (Mackay's letter); witness statement 883, pages 82 to 85. The sources give 8, 9 and 10 February for the landing", "https://landscapesofrevolution.com/2023/03/15/revolutionary-archaeology-in-your-area-kilfinane-co-limerick/"],
 ["Witness statement 883, pages 89, 90 and 94", WS],
 ["University of Limerick, East Limerick Brigade Papers, P46; Irish Press, 14 November 1950; on Eamonn O'Neill, Wikipedia and Wikidata", "https://specialcollections.ul.ie/wp-content/uploads/2021/07/P46_East-Limerick-Brigade.pdf"]
]
ESSAY = {"id": "fenians-and-volunteers", "title": "Fenians and Volunteers", "sub": "The McCarthys, the O'Neills and the Kickhams, 1848 to 1921",
         "side": "paternal", "date": "24 December 2026", "hero": M+"ridgeway-1866.jpg",
         "intro": "A blind novelist who led the Fenians, two brothers out in 1867, and a shopkeeper's son who walked past the sentry.",
         "blocks": E, "sources": SOURCES}

if __name__ == "__main__":
    f = "data/essays.json"
    old = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []
    out = [x for x in old if x["id"] != ESSAY["id"]] + [ESSAY]
    json.dump(out, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("essays:", [x["id"] for x in out], "| words:", sum(len(b["x"].split()) for b in E if b["t"] == "p"))
