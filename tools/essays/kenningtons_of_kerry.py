"""The third essay: the Kenningtons of Kerry (written 23 Dec 2026).

Run from the repo root: python3 tools/essays/kenningtons_of_kerry.py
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

p("In September 1877 a captain from Castlemaine took the Lakota war leader Crazy Horse by the hand and walked him towards a guardhouse in Nebraska. Some twenty years later, in a one-roomed house at Annascaul, a labourer who could not read or write was telling his stories in Irish while a visitor from Dublin wrote them down. Both men were called Kennington.",
  "Neither has a place on the family tree yet. The Kenningtons in Ireland tells how two clergymen, [[I262558356274|Thomas]] and his son [[I262558356155|Josias]], brought the name to this corner of Kerry in the seventeenth century. The families here lived in the same country afterwards, and it is a rare name, so they may well be kin. No record found so far proves it.")

h("After the clergy", "after")
p("Josias died in 1716 or early 1717. The Kenningtons who follow him in the records are harder to place, and their standing falls. Early in the century there was a John of Castlemaine, who managed Trinity College's Kerry estates from 1701 to 1704. A Thomas was at Faranagatt in 1717, and there were gentlemen at a place called Bushfield about 1750. By 1800 the name belongs to soldiers, small farmers and labourers, and many of those we can trace were Catholics.{1}",
  "Joshua Kennington was born about 1773 at Kiltallagh, beside Castlemaine. He served 37 years in the Kerry Militia, became a sergeant, and drew his pension from 1835 until he died in January 1848, aged 74. A James Kennington of the same age was a corporal in the regiment. Another Joshua kept a shop in Tralee. He was in court as an insolvent debtor in 1842, but he had three houses there four years later.{2}",
  "The newspapers caught others in passing. William, a farmer at Annagh, had two ewes stolen in 1839. A Joshua came fifth in a ploughing match near Tralee in 1869, and in 1886 one of the same name was fined ten shillings for cutting turf where he should not have. A Joshua and an Edmund of Abbeydorney went to America about 1865 and lost touch. Their nephew was still advertising for them in the Boston Pilot nineteen years later.{3}")

h("Private Kennington", "private")
fig(M+"castlemaine-maine.jpg", "The River Maine at Castlemaine, where James Kennington told the army he was born.", "Ian S, 2014, CC BY-SA 2.0 (detail)", C+"River_Maine,_Castlemaine_-_geograph.org.uk_-_4137570.jpg", wide=True)
p("On 20 October 1851 a labourer named James Kennington enlisted in the United States Army at Rochester. The clerk put down that he was 21, with grey eyes, sandy hair and a fair complexion, and that he was born at 'Castlemain', Ireland. When he signed on again in 1856, a sergeant by then, he gave the same birthplace.{4}")
fig(M+"kennington-enlistment-1851.jpg", "James Kennington's entry in the army's register of enlistments, 1851: aged 21, born at 'Castlemain', labourer.", "US National Archives, Register of Enlistments, through Ancestry", "https://www.ancestry.com/search/collections/1198/records/424721", wide=True)
p("His family is not certain. A tree on Ancestry makes him the James baptised at Tralee in 1829, son of Joseph Kennington and Joanna Connell. The age is right, but Tralee is about ten miles from Castlemaine, and nothing we have seen shows that they are the same man.",
  "He rose from the bottom, which few did. The Civil War made him an officer in November 1862. Less than three weeks later he was wounded at Fredericksburg, and he was given a higher honorary rank for his conduct there. By December 1873 he was a captain in the 14th Infantry. In 1876 he was on General Crook's hungry march to Slim Buttes, in the war against the Lakota and Cheyenne. His horse stumbled and threw him hard against the saddle, and he was still suffering from it when he retired.{5}")

h("Crazy Horse", "crazy-horse")
fig(M+"crazy-horse-surrender-1877.jpg", "Crazy Horse's people on their way to surrender in May 1877, as an American paper imagined it.", "Berghaus, from sketches by Mr Hottes, Frank Leslie's Illustrated Newspaper, 1877. Library of Congress, public domain", C+"Nebraska-Crazy_Horse_and_his_band_of_Indians_on_their_way_from_Camp_Sheridan_to_surrender_to_General_Crook_at_Red_Cloud_Agency,_Sunday,_May_6_-_Berghavy_;_from_sketches_by_Mr._Hottes._LCCN97505606.jpg", wide=True)
p("Crazy Horse had helped to defeat Custer at the Little Bighorn in June 1876. The following May he brought his people in to surrender. By September the army had come to fear that he would go to war again, and ordered his arrest. On the evening of 5 September he was brought to Camp Robinson, believing that he was there to talk. Captain Kennington was officer of the day, so it fell to him to lock up the prisoner.",
  "He took Crazy Horse by the hand and led him to the guardhouse. When Crazy Horse saw the cells he pulled back and drew a knife. Little Big Man, one of his own people, caught hold of him. In the struggle outside the door a guard ran a bayonet into him, and he died near midnight.{6}")
fig(M+"captain-kennington-1877.jpg", "Captain Kennington at Camp Robinson in late September 1877, about three weeks after the killing. He was in a well-known group photograph for years as an unidentified officer. The historian Paul Hedren named him in 2020, by comparing other pictures.", "James H. Hamilton, 1877 (detail), public domain. Original: Denver Public Library, Z-3981. Reproduced in Nebraska History, spring 2020", "https://history.nebraska.gov/wp-content/uploads/2024/06/NH-Spring-2020-Hedren_Who-killed-Crazy-Horse.pdf", small=True)
p("**Did he give the order?** One witness says so. The interpreter Louis Bordeaux, who was there, said thirty years later that he heard Kennington shout: 'Stab the son of a bitch!' In another interview he had the word as 'kill'. Lieutenant Jesse Lee heard someone shout 'Kill him!' but could not tell who it was. He Dog, a lifelong friend of Crazy Horse, remembered the captain with his sword up, calling out: 'Don't shoot!'",
  "Those accounts do not agree, and most were set down long afterwards. It has been argued for years who used the bayonet. Hedren, who went through the evidence in 2020, concludes that it was very probably Private William Gentles, himself an Irishman, from Tyrone. What can be said is that Kennington was in charge of the prisoner, that he was within a few feet of him when he was stabbed, and that one witness close by heard him call for the blow.{7}",
  "He stayed in the army for another ten years and retired in June 1887. He died in Washington on 22 April 1897 and was buried two days later at Arlington. The Evening Times said that he had come from Ireland 'when but a boy'. His wife Ellen outlived him by nine years, and their son Alfred became a colonel.{8}")

h("Seán Kennington, the seanchaí", "seanchai")
fig(M+"annascaul-bridge.jpg", "The bridge at Annascaul. Seán lived 'at the end of the village next the river'.", "Pam Brophy, 2005, CC BY-SA 2.0", C+"Bridge_over_the_Owenascaul_River_in_Anascaul_-_geograph.org.uk_-_15753.jpg")
p("Tadhg Kennedy, born in 1885, was an intelligence officer with the IRA in Kerry during the War of Independence. Years later he gave a long statement about it to the Bureau of Military History, and he began with his boyhood at Annascaul. Before the Boer War, he said, artists used to come there every year to paint. One was called Yeats. Kennedy carried their things into the hills for them.",
  "One of the party had no interest in painting. Mr O'Keeffe, a War Office clerk who was married to one of the artists, had come across the village seanchaí, Seán Kennington, and he spent 'day after day taking down Sean's tales'. The supply never ran out. Seán went to every wake, and Kennedy often sat up all night to hear him, 'all in Irish of course'. Some of the stories were Seán's own invention. His son William had other tastes, and lent Kennedy books about the Wild West.{9}",
  "The census finds him. In 1901 he is John Kennington, general labourer, a Catholic, with his wife Ellen and two grown daughters, Mary, a servant, and Ellie, a dressmaker. All four had both Irish and English. The daughters could read and write. John and Ellen could do neither.")
fig(M+"annascaul-census-1901.jpg", "Seán's household in 1901, under the English form of his name. He 'cannot read or write'.", "National Archives of Ireland, census of 1901, Anascaul, house 44", "https://nationalarchives.ie/collections/search-the-census/census-record/#id=5590843&c20_year=1901", wide=True)
p("The enumerator's return of houses shows that Kennedy had remembered the place exactly. House 44 was a single room under thatch, with no window at the front, and it was put in the fourth and lowest class. The next house on the list is the police barrack. Three before it is Robert Moriarty's hotel, where Kennedy used to see British generals who had come for the fishing.{10}")
fig(M+"annascaul-houses-1901.jpg", "The end of the village in 1901: Moriarty's hotel at 41, John Kennington at 44, with one room and no front window, and the police barrack at 45.", "National Archives of Ireland, census of 1901, Anascaul, Form B1 (parts of the page)", "https://nationalarchives.ie/collections/search-the-census/census-record/#id=5590843&c20_year=1901", wide=True)
p("He had married Ellen Mansfield at Annascaul on 18 October 1868. She was a servant and a weaver's daughter, from Gortacurraun, the townland where the polar explorer Tom Crean was born nine years later. The register calls the groom 'Kenneton' and his father John, a labourer. A Bridget Kennington of Brackloon, who was married in 1864, was also a labourer John's daughter, and was probably his sister.{11}",
  "In 1911 the old couple were still in the village, in a house of two rooms. Their daughter Ellen and her husband Patrick Cournane, a tailor, were living with them. They had had three children, and all three were alive. John's age had gone from 58 to 74 in ten years. That was common in 1911, because the old age pension had come in at 70 two years before.")
p("**What became of the stories?** We do not know. There was an Irish scholar of the right name in the War Office at the right time: James George O'Keeffe, who came to Kerry in 1899 to collect dances and later edited the medieval tale Buile Suibhne. But he worked in London, and Kennedy's O'Keeffe worked in Dublin and lived at Rathmines. They may not be the same man. If the notebooks survive, Seán Kennington's stories are in them, in his own words.{12}")

h("Knockawaddra", "knockawaddra")
p("The other household in the census lived at Knockawaddra West, outside Tralee. Joseph Kennington was a farm labourer who gave his age as 75 in 1911. He too was a Catholic with Irish and English who could not read. His sons could. In that house were a labourer, a merchant's clerk and a carpenter. The clerk, Thomas, was still there with a family of his own in 1926.{13}",
  "By then the name was turning up on the sports pages. A J. Kennington played football for Austin Stacks, the Tralee club, in 1936 and 1937. In 1946 a Kennington scored a point for them.{14} It is a long way from the parsonage, and it may be the same family.")

SOURCES = [
 ["For the clergy, see The Kenningtons in Ireland. The later Kenningtons are gathered in this site's research notes: Trinity College estate papers, Registry of Deeds, and the Catholic registers of Keel and Castlemaine and of Tralee", ""],
 ["The National Archives (UK), WO 97/1101 and WO 22/198; Kerry newspapers, 1842 and 1846 (Irish Newspaper Archives)", ""],
 ["Kerry newspapers, 1839, 1869 and 1886 (Irish Newspaper Archives); Boston Pilot, 25 October 1884", ""],
 ["Register of Enlistments, United States Army, 1851, 1856 and 1861 (Ancestry; images read)", "https://www.ancestry.com/search/collections/1198/records/424721"],
 ["His career: Arlington National Cemetery website; Thomas Powers, The Killing of Crazy Horse (2010)", "http://www.arlingtoncemetery.net/james-kennington.htm"],
 ["Lieutenant H. R. Lemly's account, New York Sun, 14 September 1877; Powers, The Killing of Crazy Horse", "http://www.friendslittlebighorn.com/crazyhorsedeath.htm"],
 ["Bordeaux was interviewed by Eli Ricker on 30 August 1907. His account, Lee's and He Dog's are compared by Powers, and in part in 'Last Stand of Crazy Horse', HistoryNet. The guard and the photograph: Paul L. Hedren, 'Who Killed Crazy Horse? A Historiographical Review and Affirmation', Nebraska History 101 (spring 2020), pages 2 to 17", "https://history.nebraska.gov/wp-content/uploads/2024/06/NH-Spring-2020-Hedren_Who-killed-Crazy-Horse.pdf"],
 ["Evening Times (Washington), 24 April 1897, page 2; District of Columbia death index (Ancestry); Find a Grave", "https://www.findagrave.com/memorial/48769454/james-kennington"],
 ["Bureau of Military History, witness statement 1413, Tadhg Kennedy, pages 11 and 12. Annie Ryan quotes it in Comrades: Inside the War of Independence, which is where the family found him", "https://bmh.militaryarchives.ie/reels/bmh/BMH.WS1413.pdf"],
 ["Census of Ireland, 1901, Anascaul, house 44, and 1911, Anascaul Town, house 6 (images read)", "https://nationalarchives.ie/collections/search-the-census/census-record/#id=867156&c20_year=1911"],
 ["Marriages in Annascall registrar's district, 1864 to 1870 (transcript; the register itself has not been read). Crean: Wikipedia, which gives Gortacurraun, 16 February 1877", "https://sites.rootsweb.com/~irlker/maranna2.html"],
 ["Irish Traditional Music Archive, on J. G. O'Keeffe and Art O'Brien, A Handbook of Irish Dances", "https://www.itma.ie/texts/okeeffe/"],
 ["Census of Ireland, 1901, 1911 and 1926, Knockawaddra West (the 1911 image has been read)", "https://nationalarchives.ie/collections/search-the-census/census-record/#id=1181329&c20_year=1911"],
 ["Kerryman, 23 May 1936; The Liberator (Tralee), 22 May 1937; Kerry Champion, 22 June 1946 (Irish Newspaper Archives)", ""]
]
ESSAY = {"id": "kenningtons-of-kerry", "title": "The Kenningtons of Kerry", "sub": "A captain at the death of Crazy Horse, and a storyteller at Annascaul",
         "side": "maternal", "date": "23 December 2026", "hero": M+"castlemaine-maine.jpg",
         "intro": "Two men from the country where the first Irish Kenningtons were clergymen. They may be kin, but it is not proved.",
         "blocks": E, "sources": SOURCES}

if __name__ == "__main__":
    f = "data/essays.json"
    old = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []
    out = [x for x in old if x["id"] != ESSAY["id"]] + [ESSAY]
    json.dump(out, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("essays:", [x["id"] for x in out], "| words:", sum(len(b["x"].split()) for b in E if b["t"] == "p"))
