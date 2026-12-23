"""The first essay: the Kenningtons in Ireland (written 23 Dec 2026).

Run from the repo root: python3 tools/essays/kenningtons_in_ireland.py
Writes the essay into data/essays.json, replacing any earlier copy with the same id.
Text markup: [[person id|words]] links to a person, {n} cites source n below, **bold**.
Pictures: 'file' is in media/; 'ev' is an entry in data/evidence.json. Marks on a map are in pixels of the picture.
Rules: say how sure each link is, name nobody living, and do not add an event unless a record ties the family to it.
"""
import json, os

E = []
def h(t, id): E.append({"t": "h", "x": t, "id": id})
def p(*t):
    for x in t: E.append({"t": "p", "x": x})
def fig(file, cap, credit, url="", wide=False, marks=None, w=None, hgt=None, small=False):
    E.append({"t": "fig", "file": file, "cap": cap, "credit": credit, "url": url, "wide": wide, "small": small, "marks": marks or [], "w": w, "h": hgt})
def ev(id, cap, small=False): E.append({"t": "ev", "ev": id, "cap": cap, "small": small})
def pair(n=2): E.append({"t": "row", "n": n})           # the next n pictures sit side by side
M = "media/essays/"
C = "https://commons.wikimedia.org/wiki/File:"

p("For more than three hundred years there have been Kenningtons in Ireland. They came with an army, as chaplains and officers. They stayed as clergymen in Kerry, and then, by a route we can only partly follow, as farmers, blacksmiths and shoemakers around one village in south Kilkenny. This essay follows them from Cromwell's war to the 1990s, using the records gathered on this site.",
  "One warning first. The line back to [[I262558352597|Ralph Kennington]], who died in 1767, rests partly on the family's own notes. Before Ralph there is a break: he may have been a son of the Kerry clergy family, but no record says so. Where the evidence is thin, the text says so.")

h("With Cromwell's army", "army")
p("The first Kennington known in Ireland was a minister. [[I262558356274|Thomas Kennington]] served the parish of Easington, on the Yorkshire coast, in the 1640s. The royalists drove him out in the Civil War and his parishioners asked Parliament for him back. In 1649 and 1650 he was a chaplain in Cromwell's army in Ireland, first with Colonel Le Hunt's regiment and then with Colonel Slade's.{1}",
  "Others of the name came at the same time. In March 1651 a Captain John Kenington was one of six officers told to raise companies and ship them to Ireland, with their wives, children and servants. They were to be planters as well as soldiers, holding ground that the war had emptied.{2}")
pair()
fig(M+"easington-barn.jpg", "The thatched tithe barn at Easington, Thomas Kennington's parish in the 1640s.", "Paul Glazzard, CC BY-SA 2.0", C+"Tithe_Barn,_Easington_-_geograph.org.uk_-_200512.jpg")
ev("ev-cspd-1651-capt-john-kenington", "Captain John Kenington's company, 1651. Settlers were to go with the soldiers.")
p("Parliament paid its army in Irish land, and a Captain Thomas Kennington had his share: 400 acres in Co. Monaghan, partly for his own service and partly bought up from other soldiers. In June 1657 he sold them for £330. That October a Thomas Kennington, merchant of Belturbet, took a lease from Arthur Weldon of Athy.{3} The captain and the merchant were very probably one man. Whether he was also the minister is likely, but not proved.")

h("Petty's colony in Kerry", "kerry")
p("By 1668 the Reverend Thomas was in Kerry, one of very few Protestant clergy in the county's south. The land round Kenmare belonged to Sir William Petty, who had mapped the confiscated estates and come away with a great many of them. He was trying to build an English colony there, with ironworks and fisheries. It was a hard place. The year before, Petty had reported a single minister in all the baronies round about, close to starving. The ironworks closed in 1677.{4}",
  "Thomas died in 1673. His son [[I262558356155|Josias]] had gone to Trinity College Dublin in 1669 and followed him into the Church. Josias held Kerry parishes from 1678: first Knockane, then Kenmare and its neighbours, and from 1694 Kilcolman and the country round Castlemaine.")
fig(M+"kerry-1685.jpg", "Kerry on Petty's own map of 1685. Kilcolman, Josias's last parish, is marked just south of the River Maine. Kenmare lies at the head of the long inlet, 'Kilmare flu'.", "William Petty, Hiberniae Delineatio, 1685 (detail). Bibliothèque nationale de France, public domain", C+"A_General_Mapp_of_Ireland_-_btv1b53056630b.jpg", wide=True)

h("Two kings and five small graves", "1689")
p("In 1688 James II lost the English throne, and Ireland became the battleground. At Kenmare the settlers shut themselves into Petty's agent's house at Killowen. One of their leaders was the Reverend Thomas Palmer, who had taken over Thomas Kennington's parishes and whom Josias had been suing since 1684. In February 1689 a force of about 3,000 surrounded the house, and they gave it up.{5}",
  "Josias is not named in the accounts of the siege read so far. By that autumn he was in Dublin, then held by King James. We know because the register of St Nicholas Within, beside Christ Church, records his children's burials: **Theobald** in October 1689, **Deborah** the following February, **Jane** on 30 July 1690, four weeks after the Battle of the Boyne. A second **Jane** followed in 1692 and **Thomas** in January 1694. All five were buried inside the church. One daughter, [[IKENCATHERIN1690|Catherine]], was born in March 1691, between four and five in the morning, as the clerk noted. She does not appear among the burials of the next eight years.{6}")
pair(3)
fig(M+"dublin-1756.jpg", "The streets Josias knew: Nicholas Street, High Street and Skinner Row, with Christ Church at top right. The map is later (1756), but the plan is the old one.", "John Rocque, 1756 (detail). Bibliothèque nationale de France, public domain", C+"An_Exact_Survey_of_the_City_and_Suburbs_of_Dublin_in_Which_is_Express'd_the_Ground_Plot_of_all_Publick_Buildings_Dwelling_Houses,_Ware_Houses,_Stables,_Court_Yards,_and_c_-_by_John_Rocque..._;_A._Dury_sculp.t..._-_btv1b530571173.jpg")
ev("ev-nicholas-within-burials-1689", "The burials of Theobald and Deborah, in the printed register.")
fig(M+"st-nicholas-within-1786.jpg", "St Nicholas Within in 1786. This is the church rebuilt in 1707, not the one Josias used.", "Public domain", C+"St-nicholas-within-dublin-1786.jpg")
p("In 1694 he went back to Kerry, on the winning side. He was a magistrate as well as a clergyman. In June 1714 he signed warrants under the penal laws against Catholics who had sent their sons to France for schooling, and against Catholic schoolmasters.{7} He died in 1716 or early 1717.",
  "Kenningtons went on living in Josias's old parishes, some of them Catholic and some poor. They included a sergeant in the Kerry Militia and a Tralee shopkeeper. They were probably his kin, but no record joins them to him.")

h("Ralph of Rathkieran", "ralph")
p("As far as the records can show, the Kilkenny family begins with [[I262558352597|Ralph Kennington]]. He was born about 1690 and married Frances Norrington in Waterford Cathedral in February 1713. Her family were victuallers in the city. Their first children were born in Waterford, and one lived only a month. By about 1725 they had crossed the Suir to Rathkieran, in the barony of Iverk. Ralph died there in November 1767, aged about 77.",
  "He was probably the Ralph Kennington who held a large farm at Milltown and Mocully, a few miles north, before 1748. That land had its own link to the war of Josias's day. It had been part of James II's private estate. After his defeat it was forfeited, and in June 1703 the government's trustees sold it to John Langrish of Knocktopher.{8} So the war that sent Josias to Dublin also put Ralph's farm on the market.",
  "Was Ralph a son of Josias? His age fits, just. Josias was in Dublin when Ralph was born, and the clergy line in Kerry fades out just as Ralph's begins in Waterford. But the family also had dealings in Wexford, and other fathers are possible. The question is open.")
fig(M+"iverk-1685.jpg", "The barony of Iverk in 1685, nearly thirty years before Ralph's marriage. Almost every place the family would live in for the next 250 years is already on it: **1** Milltown and Mocully, Ralph's farm; **2** Rathkieran, where he died; **3** Pollrone, home of his son Robert; **4** Kildalton, soon to be Bessborough; **5** Piltown; **6** Corloughan; **7** Graigavine, the burial ground; **8** Tobernabrone, home of the Powers. **9** is roughly where Blackbog lies, just over the barony boundary. Petty did not name it, but he shows Boolyglass beside it ('Bollyglasse'), with hills and disputed commons around. Waterford city is at bottom right.",
    "William Petty, The County of Kilkenny, from Hiberniae Delineatio, 1685 (detail). Bibliothèque nationale de France, public domain", C+"The_County_of_Kilkenny_-_btv1b53056976t.jpg", wide=True, w=1460, hgt=1220,
    marks=[[739,327,1],[917,913,2],[580,911,3],[512,569,4],[378,659,5],[524,736,6],[645,735,7],[640,562,8],[385,115,9]])

h("On the Bessborough estate", "bessborough")
p("Kildalton on that map had belonged to the Daltons. Sir John Ponsonby, a colonel in Cromwell's army, was granted it and renamed it Bessborough after his wife Elizabeth. His descendants became Earls of Bessborough and built the great house in the 1740s.{9} From then until the twentieth century the Kenningtons lived mostly on the Ponsonbys' land, much of the time beside the avenue to their house. Both families had come to Ireland with the same army. One had become landlords, the other tenants.",
  "The early generations are faint. [[I262558352450|Robert]], said to be Ralph's son, died at Pollrone before 1759. [[I262557289512|Moses]], said to be Robert's son, has one record, found in December 2026. When the Earl made a family settlement in December 1802, the list of tenants included 'the Representative of Moses Kennington', at £16 4s a year.{10} So Moses had been a tenant and was dead. The same list has Deacons, Lyndons and Brownriggs, families the Kenningtons married into.")
ev("ev-bessborough-1802-moses-kennington", "'The Representative of Moses Kennington at the Yearly rent of £16:4', December 1802: the first record of Moses.")
fig(M+"bessborough-1818.jpg", "Bessborough House in 1818, when Moses's sons were young men.", "J.P. Neale, 1818. British Library, public domain", C+"Neale(1818)_p6.220_-_Bessborough_House,_Kilkenny.jpg", wide=True)
p("**A story from 1798.** A story passed down in the family says that a Catholic neighbour from Piltown let a Kennington escape across a bridge during a siege in Co. Wexford. The two men were alone, and that was what made it possible. The neighbour may have been a Culleton. No record of the event has been found, and no Kennington appears in Findmypast's index of the people who claimed for losses in the rising or surrendered after it.",
  "If the story is true, the likeliest setting is New Ross, attacked on 5 June 1798 in the bloodiest battle of the rising. Its bridge crosses the Barrow into Co. Kilkenny, on the way home to Piltown. Sir Richard Musgrave, a fiercely loyalist writer, says the yeomen infantry were posted on the bridge the night before, and that most of the garrison fled across it during the fighting. Next day, rebels on the Kilkenny side broke an arch of a second bridge, at Glenmore, on the way to Waterford. Wexford bridge, where rebels killed about 70 loyalist prisoners on 20 June, is a less likely setting.{18}{20}",
  "The Culletons fit the country, though nothing yet ties one to that day. They are found around Piltown in Co. Kilkenny from at least the 1860s. There is also a second Pilltown, on the river below New Ross in Co. Wexford, and two Culletons, Martin and Edmond, held land there in 1824. The neighbour could have come from either place.{21}",
  "We do not know why a Kennington would have been there. He may have been a yeoman, one of the part-time soldiers raised from 1796, or simply a loyalist caught in the town. Most of the yeomanry's papers burned in 1922, and no list of the local men has turned up. By the tree's dates Moses was already dead and his sons were children, so the man would be a brother or cousin we cannot name.{19} Whoever he was, it is a story about a neighbour more than about a war.")
p("The next generation, by the family's notes, was five brothers. [[I262557289516|John]] was a blacksmith at The Avenue. [[I262557289522|Henry]] and [[I262553185312|Moses]] were shoemakers at Piltown. They repeated the same few names so faithfully that by 1850 there were three men called Moses Kennington holding land in one small townland, Ballyglassoon. The valuers told them apart by their fathers: 'Moses', 'Moses (Henry)' and 'Moses (Ralph)'. John the smith had three acres beside them.{11}",
  "The Piltown they knew was an estate showpiece. In 1837 it had 634 people, a hotel, a dispensary and a quay that took 126 cargoes in one year. A visitor at about the same time thought its tidy cottages looked English, and noted that the innkeeper kept a museum. Every other Thursday the magistrates sat in the market house.{12} Two of the Kenningtons' own quarrels would come before Thursday sessions at Piltown fifty years later.")
pair()
fig(M+"piltown-hotel-1835.jpg", "The hotel and post office, Piltown, in 1835.", "Dublin Penny Journal, 1835, public domain", C+"Hotel_and_Post-Office,_Pilltown,_1835_(IA_jstor-30004375)_(page_1_crop).jpg")
fig(M+"piltown-market-1835.jpg", "The market house, where the petty sessions sat.", "Dublin Penny Journal, 1835, public domain", C+"Market-House,_Pilltown_(IA_jstor-30004376)_(page_1_crop).jpg")

h("Tithes, hunger and Massachusetts", "famine")
p("The Kenningtons were Church of Ireland, a small minority. The tithe that farmers paid went to support that Church, though most of those who paid it were Catholics. In 1831 the refusal to pay led to one of the bloodiest days of the century in Kilkenny. On 14 December, at Carrickshock, about eight miles from Piltown, a crowd trapped a process-server and his police escort in a narrow lane. Seventeen people died.{13}",
  "The family has a link to that lane. Among the dead was Sub-Constable [[I262553837179|Edward Boyle]]. He was very probably the policeman of that name whose daughter [[I262553836810|Anne]] married James Daniel at Kilmoganny in 1853. Their granddaughter [[I262552053008|Olivia Carr]] married Percy Kennington in 1935.")
fig(M+"carrickshock.jpg", "Carrickshock, 1831, as imagined by a later engraver.", "David Henry Friston (1820–1906), public domain", C+"Desátková_válka.jpg", small=True)
p("The Famine is almost as silent in the family's papers. A century later, children in Piltown wrote down what old people had told them: nettles and dock roots eaten, fever at Tybroughney, soldiers quartered in Bessborough Park and a food ship coming in at Fiddown each month.{14} In the worst years the Kenningtons were still marrying: Moses, son of Henry, at Fiddown in November 1847, his sister Susan at Kilbeacon in January 1848, and Mary, John's daughter, at Fiddown on Christmas Eve 1848. Skilled trades and secure tenancies probably protected them.",
  "They did not all stay. [[IKENMOSES1814|Moses the son of Henry]] and his wife Mary Egan left between about 1851 and January 1854, when their son James was born at Hopkinton, Massachusetts. He worked as a shoemaker at Worcester and died there of consumption in January 1866, aged 52. His eighteen acres at Ballyglassoon presumably went to someone else.")
ev("ev-kennington-moses-1866-death", "Moses Kennington, shoemaker, born in Ireland, son of Henry and Margaret: the Worcester death register, 1866.")

h("The land question", "land")
p("For the next generation the great issue was land: who owned it, and on what terms. Here the family's landlord had a leading part. In 1880 the government asked the sixth Earl of Bessborough to chair an inquiry into Irish tenancies. His commission backed the tenants' main demands: fair rents, secure tenure and the right to sell. The Land Act of 1881 followed, with courts that could fix a 'judicial' rent.{15} When [[I262557103933|John Kennington of Ballygowan]] pledged his farm for a debt in 1908, the deed says he held it from the Earl as judicial tenancies. It is a small legal phrase, and it is the Bessborough Commission at work on a Kennington farm.",
  "The land war also came to the door. In July 1890 [[I262553184620|Moses Kennington]] of The Avenue was called before the Templeorum committee, the local branch of the National League, which spoke for the tenants. He was charged with being in Piltown in the company of 'the notorious Carrigan'. Moses admitted it. He said he 'had a sup taken' and thought it no harm at the time, and he promised never to do it again. The committee accepted that.",
  "Carrigan was very probably Patrick Carrigan of Grannagh, near Kilmacow. In 1884 he had taken a farm from which the O'Hara family had been evicted, and that September he told a court at Kilmacow that he was being boycotted. The boycott was still being enforced in 1890, when the League's Kilmacow branch looked into who had sold him plants and who was selling butter for his sister. People disagreed about him even at the time. The League called him a grabber, which meant someone who took an evicted family's land. One of the O'Haras' own in-laws wrote to the paper that he had asked Carrigan to take the farm, and had been fairly treated.{22}",
  "Nothing suggests that Moses was singled out for his religion. In 1885 a member of the League, a poor law guardian, had to answer the same charge about the same man.")
pair()
ev("ev-news-kennington-moses-1890-templeorum", "Moses before the Templeorum committee. Munster Express, 19 July 1890.")
ev("ev-news-kennington-moses-richard-1888-ditch", "Moses against Richard, over a ditch. Munster Express, 31 March 1888.")
p("There were smaller wars. In 1888 Moses summoned his neighbour [[IKENRICHARD1843|Richard Kennington]], the blacksmith, for cutting down a boundary fence. Two years later Richard accused Moses's son [[I262552727415|James]], aged 17, of knocking him down on the road at Tinakelly. He said he could not shoe a horse for sixteen days. James said that Richard had called him a perjurer and hit him first. The two houses were about forty yards apart. By the tree they were cousins.",
  "[[I262557081310|Ralph Kennington]] of Corloughan was in the paper for better reasons. In 1895, fifty years after the blight first struck, he sprayed his potatoes twice and left a strip untreated as a test. The strip withered and the rest stayed green. The Munster Express told its readers to go and look. Viscount Duncannon, the Earl's heir, was handing out sprayers and copper sulphate free.",
  "By 1945, when Ralph's grandson sold part of the Corloughan farm, the rent had gone. The land was registered in his own name, with a half-yearly payment of £10 0s 10d to the Land Commission. After more than a century as tenants, they had become owners.")
fig(M+"iverk-1885.jpg", "The same country in 1885, with Bessborough beside Piltown and the railway along the Suir. Turkstown, by Graigavine, is where many of the family are buried.", "County Kilkenny, 1885 (detail). Public domain", C+"Ireland_-_1885_Map_of_County_Kilkenny.jpg")

h("Shows and ploughing", "shows")
p("The Iverk Farming Society's show at Piltown was already seventy-five years old in 1901, and the Kenningtons were in its prize lists. That year [[I262552727415|James]], Percy's father, won first prize for the best boar in the bacon curers' class, which was open to the whole of Kilkenny and Waterford. The next class but one, for the best bacon pig, went to Richard Daniel of Dowling. That was either the man who married [[I262557103919|Lizzie Kennington]] three years later or his father.",
  "Their neighbours at Ballyglassoon did well with cattle. [[IKENRICHARD1843|Richard]] the blacksmith was second with a heifer calf in 1899. The bachelor farmer [[IKENRALPH1839|Ralph]] was placed in 1901, 1902 and 1904, with a second prize for a cow in calf and another for a heifer. In 1898 a Moses Kennington of Corloughan won £3 for the cleanest pasture on a farm of ten to fifty acres. We are not sure which Moses he was.{23}",
  "The Daniels were the horse people. William Prior Daniel of Raheenarran, a cousin of Olivia Carr's grandfather, took first prize in 1897 with a two-year-old filly called Peg, and second with a brood mare, Nancy Brown, in a class for breeding hunters. In 1901 he won with a bull named May Boy.")
ev("ev-news-kennington-james-1901-iverk-show", "James Kennington of Ballyglassoon wins with his boar. Munster Express, 14 September 1901.", small=True)
p("The next generation won in the kitchen and the schoolroom, as a later section tells. Work changed too. In the autumn of 1926, when the British coal strike left the steam threshers without fuel, the Daniels of Blackbog were going round the farms with two petrol-driven ones. In January 1944 Jack Kennington lent a field at Corloughan for the Piltown ploughing match, and nineteen ploughmen entered.")

h("Race days at Blackbog", "races")
p("Once a year, the whole countryside came to the family's door. Almost every spring from 1923 to 1958 the Kilmoganny Harriers held their point-to-point races on what the papers called 'the famous Blackbog course'. At Blackbog the family always spoke of the races as being at Raheenarran, the townland next door, and that is right too. In April 1935 the Munster Express put them at 'Raheenaran' and the Kilkenny People put them at Blackbog, for the same afternoon's racing.",
  "It was one course with two names. When [[IDANIELJOHN1896|John Daniels]] of Raheenarran died in 1972, the Kilkenny People recalled that the 'one time famous Blackbog point to point course ran mostly through his land'. In 1928 he, very probably, and his uncle [[IDANIELWILLIAMP1858|William Prior Daniel]] were among five neighbours who lent the ground, and six Daniels sat on the committee.{24} [[I262552053008|Olivia Carr]] grew up at Raheenarran, beside them. She was about sixteen when the races began.")
p("They were jumping races over about three and a half miles of hunting country, with high ground above the start and finish where the crowd could watch. There was a race for members of the hunt, a lightweight and a heavyweight race, a farmers' race, and in the early years one for ladies. In 1927 there were more than sixty entries, and the paper noted with interest that five of the six women rode astride. In 1928 fourteen horses started in the open lightweight, and most of the field had dropped out or fallen before the end.")
ev("ev-news-blackbog-1927-lady-riders", "The lady riders at Blackbog on 12 May 1927, before their race. The winner, Mrs Masters, was one of the five who rode astride.", small=False)
ev("ev-news-blackbog-1928-point-to-point", "A fine day at Blackbog, on ground lent by the Daniels and their neighbours. Kilkenny People, 12 May 1928.", small=True)
p("It was a fair as well as a race meeting. In 1934 there were hobby horses and chair-o-planes. In 1935 a record crowd included the painter Sir John Lavery, who was staying with his stepdaughter at Rossenarra House. The Irish Independent printed his photograph beside a motor car, well wrapped up. In 1936 special buses were put on from Waterford, but snow covered the course on the morning of 21 April and everything was put off. When the races were finally run, two local horses fought out the members' race. Mr Cuddihy's All Alone beat Mr Tennyson's Rennie by a head.")
pair()
ev("ev-news-blackbog-1935-lavery", "Sir John Lavery, centre, at the races in April 1935.")
ev("ev-news-raheenaran-1935-point-to-point", "The same meeting 'at Raheenaran'. Munster Express, 26 April 1935.")
p(  "The course had its characters. Paddy Power, a trainer and jockey who lodged at Blackbog, was about to leave for California in 1930, where he was understood to be claiming a fortune and an estate. No report has been found for 1941 to 1945. The races were back in April 1946, with a dance in Carrick town hall afterwards, to Mick Delahunty's band, from ten at night until four in the morning.",
  "[[I262552053010|Percy]] and Olivia made their home at Blackbog after they married in 1935, so the races were on their doorstep. Percy is remembered as a man who loved going to the races and liked a bet, and his obituary mentions his keen interest in horse racing. His brother [[I262557654412|Moses]] followed racing and coursing. Their cousin [[I262566991156|Jack]] of Corloughan was rearing two hound puppies for the Harriers in 1944. No Kennington has been found among the owners or riders.",
  "There was plenty to bet on. In 1951 the farmers' race was settled by a short head. In May 1954 the meeting was first put off for snow and fog, then run in a mist so thick that some horses were said to have gone off the course. In 1955 the Marquis of Waterford won the maiden race on Gundy Guy, by half a length, after three horses had come up the last twenty yards almost abreast. In 1957 Prince Larry, a chestnut from the Magnier stable at Clonmel, won the maiden race and came out about an hour later to win the farmers' race as well. One writer thought no other meeting of its kind in the country had such a name in Leinster and Munster.",
  "The last races found at Blackbog were on 5 May 1958. There were none in 1959. In 1960 the Harriers moved to a new course at Castletown, two miles from Carrick, and later they shared a meeting with the Kilkenny Hunt at Gowran Park.{25}")

h("Prizes and parties", "paper")
p("Most of what the local papers printed about the family was small and cheerful. At the Piltown show the children of the blacksmith's house at The Avenue were hard to beat. [[IKENMARGARETA1918|Olive]] was second for white bread in 1931, at twelve, and first for sewing the next year. [[IKENEMILY1920|Emily]] was first for sewing in 1933, and won the bread prize in 1936 and 1937. [[IKENETHEL1915|Ethel]] was second for bread in 1935. [[IKENPHYLLIS1926|Phyllis]], the youngest, was first for knitting in 1937, aged eleven, and had a special prize for her sewing in 1938. That year the bread prize went to 'Mrs Kennington', who was probably their mother.{26}",
  "Emily was also captain of the Carrick technical school camogie team. In November 1936 they lost to Mooncoin by two goals to a point, and the point was Emily's. They lost the return match too. That winter a J. Kennington of Piltown, probably her brother [[IKENJOHN1921|Johnny]], was in the school's boys' team, which beat Mooncoin by nine goals to seven.")
ev("ev-news-kennington-emily-1936-camogie", "Emily's match, and her point from a seventy. Munster Express, 20 November 1936.", small=True)
p("One Sunday before Christmas 1934 the blacksmith's wife filled her house at The Avenue with more than sixty children. Father Christmas arrived, he said, by aeroplane. There was tea with oranges and sweet cakes. Phyllis, Emily and Olive danced a hornpipe and 'received a big ovation', and Olive and Emily acted in a play about a motor car.")
ev("ev-kennington-olive-1934-concert", "The party at The Avenue. Munster Express, 28 December 1934.", small=True)
p("At Blackbog the next generation was doing well too. In May 1953 Percy and Olivia's daughter [[I262552052814|Margaret Ellen]], aged thirteen, passed Grade III in the speech examinations of the London Academy of Music and Dramatic Art. She took them with the pupils of the Presentation Convent in Carrick.")
ev("ev-news-kennington-margaret-1953-speech", "M. E. Kennington in the pass list. Munster Express, 29 May 1953.", small=True)
p("The grown-ups had their luck as well. [[IKENRICHARD1908|Richard]] of Ballygowan won at card drives, and sat on the committee of the local milk suppliers' association in the 1950s. In December 1949 a T. Kennington of Kildalton, whom we cannot place, went to a card drive at Clogga school and came home with a bottle of whiskey and a Christmas cake.",
  "Then there was the Grand National. In March 1954 Mooncoin Hurling Club drew horses for its sweepstake, and an M. Kennington of Piltown drew one called Quite Naturally. Percy's brother [[I262557654412|Moses]], the racing man, is the likeliest M. A Waterford man drew Royal Tan, who won. Quite Naturally is not among the twenty-nine that ran.{27}")
ev("ev-news-kennington-1954-grand-national", "The Mooncoin draw, printed the day before the race. Munster Express, 26 March 1954.", small=True)

h("Cycling in the dark", "lights")
p("If the Kenningtons had a family crime, it was the bicycle lamp. Between 1927 and 1942 they were summoned at least nine times for being out after dark without a light, and those are only the cases a searchable newspaper has given up.",
  "[[I262552053008|Olivia Carr]] was first, eight years before she became a Kennington. The other culprits came from three neighbouring houses, and they seem to have taken it in turns.{28}")
E.append({"t": "table", "cap": "The charge sheet", "rows": [
  ["Oct 1927", "Olivia Carr, 21", "Two shillings, for an 'unlighted vehicle', most likely a bicycle"],
  ["June 1937", "William, 20, the blacksmith's son", "Caught in 'a big batch of summonses for cycling without lights'"],
  ["Oct 1937", "James, 64, Percy's father", "'No lights at night'; a nominal fine"],
  ["Dec 1937", "Moses, 31, James's son", "Two shillings for no light, and another for no reflector"],
  ["May 1938", "R. Kennington of Ballyglassoon", "Ralph the blacksmith, then 67, or Percy, who was christened Richard. The paper does not say, and neither is confessing"],
  ["Nov 1939", "Richard of Ballygowan, 31", "No rear light on his motor bicycle, and no number plate either"],
  ["Nov 1941", "Richard again", "Two shillings"],
  ["Oct 1942", "James again, at 69, and William again", "Two shillings each, on the same day, side by side in the list"]]})
pair()
ev("ev-news-carr-olivia-1927-no-light", "Olivia Carr, last on the list. Kilkenny People, 8 October 1927.")
ev("ev-news-kennington-1942-no-lights", "James and William, 'do.' for Ballyglassoon. Munster Express, 23 October 1942.")
p("They were in good company. The lists run to dozens of names, and much of Piltown is in them. In November 1941 the usual fine was two shillings for a man and one for a woman.",
  "It does not seem to have caused hard feelings. In October 1940 there was a whist drive in Piltown for the Local Security Force. The first prize for men went to Guard Nolan, who had prosecuted unlit cyclists in the district two years before. The second went to Richard Kennington. Thirteen months later Richard was back in court, for having no light.")
ev("ev-news-kennington-richard-1940-whist", "The law first, the Kenningtons second. Munster Express, 18 October 1940.", small=True)

h("A small congregation", "church")
p("A minority that married within its Church had a narrow choice. Lyndons, Deacons, Gambles and Daniels recur in the tree for a century. A Henry Kennington took out a licence to marry Margaret Lindon in 1810, and Ralph married Margaret Lyndon in 1860. Two Kennington cousins married two Gambles of Cullinagh. Two sisters from Corloughan married two Daniels, of Dowling and of Blackbog. In July 1906 [[I262552727415|James]], the boy from the Tinakelly road, married his first cousin [[I262552727468|Maggie]].",
  "The burial register shows another side of those years. Between 1878 and 1892 the brothers Moses and Ralph buried ten children between them, probably five each, from a girl of two to a married daughter of thirty. Moses's wife died too, in 1884. Two of Ralph's sons are believed to have joined the Royal Irish Constabulary; both were dead by the age of 23.",
  "Between 1911 and 1926 the Protestant population of what became the Free State fell by a third. Historians still argue over how much was fear and how much was war, emigration and the departing British garrison.{16} The Kenningtons stayed. The census of April 1926 finds four households within a few miles: James and Ralph at Ballyglassoon, Hannah, a widow, at Corloughan, and John at Ballygowan.")
ev("al-lizzie", "Lizzie Kennington, about 1900: probably Ralph's daughter Elizabeth of Corloughan, who married Richard Daniel in 1904.", small=True)

h("The big house", "bighouse")
p("The estate was a village in itself, and the family were part of it. [[IKENRICHARD1843|Richard's]] forge stood by the avenue. In September 1910 his son found him drowned in the Clover Pond in Bessborough Park. That son, [[IKENRALPH1870_BG|Ralph]], shod horses there for the rest of his life, and in his youth had been the best bowler in the Bessborough cricket team.")
fig(M+"bessborough-servants-1908.jpg", "The indoor servants of Bessborough House in 1908. Their names are not recorded, but the Kenningtons of The Avenue must have known many of them.", "Poole Collection, National Library of Ireland, no known copyright restrictions", C+"Indoor_Servants_at_Bessborough_House_(8124267819).jpg", wide=True)
p("On a night in late February 1923, near the end of the Civil War, Bessborough House was burned. Accounts disagree about who did it. The history written at Kildalton blames the anti-Treaty side, and dates it to 23 February. The county's own digital archive says Free State soldiers did it without orders, on 1 March.{17} James and Maggie were raising young children within sight of the estate. No memory of that night has come down on paper, and it would be worth asking whether anyone in the family heard of it.",
  "The house was rebuilt, but the old order had gone. The Ponsonbys sold it to the Oblate fathers in 1940, and it is now Kildalton agricultural college. In 1947 [[IKENWILLIAM1917|William Kennington]], the blacksmith's son, bought a tenanted house at Kilmanahan from the Earl of Bessborough. The next year he was in court as the landlord, seeking possession for unpaid rent.")

h("Leaving, and staying", "leaving")
p("Most of the family left in the end, a few in each generation. [[I262557103922|Ralph]], son of Ralph of Corloughan, sailed from Queenstown to Boston in June 1902 and is said to have come home once. Cousins went to Canada in 1924 and 1925. After that it was England. [[IKENMARGARETA1918|Olive]] left in December 1935, aged 17; the paper called her a fearless rider to hounds. [[IKENJAMIE1915|Jenny]] worked in Nottingham until she retired, and [[I262566991156|Jack]] settled in Yorkshire.")
fig(M+"queenstown-emigrants.jpg", "Tenders taking emigrants out from Queenstown, early 1900s. Ralph Kennington left from here in June 1902.", "National Library of Ireland, no known copyright restrictions", C+"Emigrants_leaving._Scotts_Quay,_Queenstown_(31593623155).jpg", wide=True)
p("Not everyone had the chance to leave. Olive's cousin [[IKENELLEN1919|Violet]], Percy's youngest sister, died at The Avenue in March 1939, aged 19.")
ev("al-bobby-olivia-blackbog", "Olivia Kennington and one of her sons outside Blackbog in the 1950s.", small=True)
p("[[I262552053010|Percy]], James and Maggie's second surviving son, married Olivia Carr in 1935 and moved to Blackbog, near Kilmoganny. By family memory the farm came to him from his aunt Ellie, his mother's twin. When Jenny died in 2003 the local paper called her the last of the Kenningtons of The Avenue. Percy had died ten years before. He is buried at Piltown, within a few miles of almost every place on Petty's map where his family had lived since the 1720s.")

h("The family beside the history", "timeline")
E.append({"t": "table", "cap": "What was happening in Ireland, and what the family was doing", "rows": [
  ["1649–57", "Cromwell's conquest; soldiers paid in land", "Thomas is an army chaplain; Captain Thomas sells 400 acres in Monaghan"],
  ["1689–91", "War of the Two Kings", "Josias buries his children in Dublin"],
  ["1703", "James II's forfeited estate sold off", "Milltown is sold; Ralph later farms there"],
  ["1740s", "Bessborough House built", "The family is settled in Iverk"],
  ["1798", "The rising in Wexford", "Family tradition: a Catholic neighbour lets a Kennington escape over a bridge (unproven)"],
  ["1831", "Carrickshock and the Tithe War", "Edward Boyle, very probably Olivia Carr's great-grandfather, is among the police killed"],
  ["1845–52", "The Famine", "Three family weddings; Moses and Mary leave for Massachusetts soon after"],
  ["1881", "Land Act, after the Bessborough Commission", "John later holds his Ballygowan farm as a judicial tenancy"],
  ["1890", "Boycotts and the National League", "Moses answers to the Templeorum committee"],
  ["1901", "The Iverk show is 75 years old", "James wins first prize for his boar"],
  ["1923", "Bessborough House burned", "James and Ralph are farming beside the estate"],
  ["1923–58", "Point-to-point races at Blackbog and Raheenarran", "The Daniels lend the land; Percy and Olivia later live beside the course"],
  ["1926", "Protestant numbers down by a third since 1911", "Four Kennington households are still there"]]})

h("What we still do not know", "gaps")
p("Some of the gaps were made in a single day. In June 1922, at the start of the Civil War, the Public Record Office in Dublin was destroyed, and Fiddown's church registers from before 1877 went with it, along with most of the old court papers that would explain Josias's lawsuits. Much of the family's history before 1850 has to be pieced together around that hole.",
  "Two finds would change this essay. A baptism or a deed naming Ralph's father would settle whether the Kilkenny family descends from the Kerry clergy. The estate papers of Bessborough might fill the thin century between Ralph and the three Moseses. And the records are silent on the Famine, the First World War and the War of Independence, and on who crossed the bridge in 1798. If you were told a story about any of them, it belongs here.")

SOURCES = [
 ["Thomas's career: Anne Laurence's index of Parliament's army chaplains; F. Fitzsimons and R. Somerville-Woodward's report for Tony Kennington (2005). Details on his page.", "#/person/I262558356274"],
 ["Calendar of State Papers Domestic, 1651, p. 522", "https://archive.org/details/abd6186.0003.001.umich.edu/page/522/mode/1up"],
 ["Sale of 13 June 1657, recited in a deed of 1662 (FamilySearch). The Belturbet lease is from the 2005 report.", "https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSL4-2QJH-W"],
 ["On Petty's ironworks: The Mayburys of County Kerry", "https://ray-dodecahedron-z6rg.squarespace.com/mayburys-in-ireland"],
 ["The siege of the White House, Killowen: Mark Humphrys, Richard Orpen", "https://humphrysfamilytree.com/Orpen/richard.html"],
 ["Registers of St Nicholas Within, Dublin (FamilySearch digital library 879027); the rebuilding of 1707: National Inventory of Architectural Heritage", "https://www.buildingsofireland.ie/buildings-search/building/50080534/church-of-saint-nicholas-within-nicholas-street-christchurch-place-dublin-8-dublin"],
 ["Kerry clergy lists and papers cited on Josias's page", "#/person/I262558356155"],
 ["Lease of Milltown and Mocully, 28 June 1748 (Registry of Deeds). The sale of 1703 is in the deed cited on Ralph's page.", "https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSNH-WG2Z"],
 ["Mary O'Flaherty, A History of Kildalton College (Teagasc)", "https://teagasc.ie/wp-content/uploads/media/website/publications/2022/A-History-of-Kildalton-College.pdf"],
 ["Bessborough settlement, 9 December 1802 (Registry of Deeds)", "https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSJW-XJ2F"],
 ["Griffith's Valuation, Fiddown parish, printed 1850", "https://www.askaboutireland.ie/griffith-valuation/"],
 ["Samuel Lewis, Topographical Dictionary of Ireland (1837), Pilltown; Jonathan Binns, The Miseries and Beauties of Ireland (1837)", "https://celt.ucc.ie/published/E830001-002/text027.html"],
 ["The Carrickshock incident", "https://en.wikipedia.org/wiki/Carrickshock_incident"],
 ["The Schools' Collection: Piltown boys' school, 'The Famine' (Dúchas)", "https://duchas.ie/en/cbes/4758489/4748164"],
 ["Land Law (Ireland) Act 1881 and the Bessborough Commission", "https://en.wikipedia.org/wiki/Land_Law_(Ireland)_Act_1881"],
 ["Protestant Depopulation in County Longford during the Irish Revolution (Queen's University Belfast), on the national figures and the debate", "https://pure.qub.ac.uk/en/publications/protestant-depopulation-in-county-longford-during-the-irish-revol/"],
 ["Kildalton's account: note 9. The other: Kilkenny Digital Archive, Bessborough House", "https://digital-archive.kilkenny.ie/items/show/1780"],
 ["The garrison's flight over the bridge at Ross, citing Musgrave: Glenmore History. The battle and Wexford bridge: Irish Rebellion of 1798.", "https://glenmore-history.com/tag/battle-of-ross/"],
 ["On the loss of the yeomanry papers: Rebellion, Invasion and Occupation: A Military History of Ireland, 1793-1815 (University of Canterbury thesis)", "https://ir.canterbury.ac.nz/server/api/core/bitstreams/7a9516a4-7b08-47ca-81a6-5dd7381ac976/content"],
 ["Sir Richard Musgrave, Memoirs of the Different Rebellions in Ireland (1801), pp. 407-13: the battle of Ross and the bridge at Glynmore (Glenmore)", "https://www.ricorso.net/rx/library/history/legacy/Musgrave_R/htmls/Memoirs17.htm"],
 ["Tithe Applotment Books, Whitechurch parish, Co. Wexford, 1824: Poulmaloe or Pilltown (index entries on FamilySearch). For Piltown, Co. Kilkenny: Templeorum Catholic register, 1860, and the 1901 census (index entries).", "https://titheapplotmentbooks.nationalarchives.ie/pagestab/Wexford/Whitechurch"],
 ["Munster Express: John Tobin's letter, 14 June 1884, p. 8; Carrigan's evidence at Kilmacow, 13 September 1884, p. 8; the charge against a League member, 27 June 1885, p. 8; the Kilmacow branch, 31 May and 19 July 1890, p. 1 (Irish Newspaper Archives)", "https://irishnewsarchive.com/?a=d&d=MEX18840913.1.8"],
 ["Prize lists: Munster Express, 11 September 1897, 17 September 1898, 14 September 1901, 6 September 1902 and 10 September 1904; The Nationalist, 6 September 1899 (Irish Newspaper Archives)", "https://irishnewsarchive.com/?a=d&d=MEX19010914.1.8"],
 ["Kilkenny People, 12 May 1928, p. 11, and 1 September 1972, p. 9; Munster Express, 26 April 1935, p. 3; Kilkenny People, 27 April 1935, p. 8 (Irish Newspaper Archives)", "https://irishnewsarchive.com/?a=d&d=KIP19720901.1.9"],
 ["Race reports and notices: Munster Express, 21 April 1923, 16 May 1930, 27 April 1934, 17 April 1936, 19 April 1946 and 9 May 1958; Kilkenny People, 21 May 1927, 12 May 1951, 2 May 1953, 15 May 1954, 11 May 1957 and 30 January 1960; The Post, 22 April 1936; The Nation, 1 June 1936; The Nationalist, 11 April 1959 (Irish Newspaper Archives)", "https://irishnewsarchive.com/?a=d&d=KIP19540515.1.2"],
 ["Piltown show prizes: Munster Express, 18 September 1931, 16 September 1932, 15 September 1933, 20 September 1935, 18 September 1936, 17 September 1937 and 2 September 1938. Camogie and the boys' team: 20 November and 4 December 1936. Card drives: 18 October 1940, 30 December 1949, 2 March 1951 and 8 May 1953 (Irish Newspaper Archives)", "https://irishnewsarchive.com/?a=d&d=MEX19370917.1.5"],
 ["Runners in the 1954 Grand National", "https://en.wikipedia.org/wiki/1954_Grand_National"],
 ["No lights: Kilkenny People, 8 October 1927; Munster Express, 25 June, 22 October and 24 December 1937, 20 May 1938, 22 December 1939, 21 November 1941 and 23 October 1942. Whist drive: 18 October 1940 (Irish Newspaper Archives)", "https://irishnewsarchive.com/?a=d&d=MEX19421023.1.3"]
]
ESSAY = {"id": "kenningtons-in-ireland", "title": "The Kenningtons in Ireland", "sub": "Chaplains, tenants and blacksmiths, 1649 to 1993",
         "side": "maternal", "date": "23 December 2026", "hero": M+"bessborough-1818.jpg",
         "intro": "From Cromwell's army to a village in south Kilkenny: how the family arrived, what they lived through and why they stayed.",
         "blocks": E, "sources": SOURCES}

if __name__ == "__main__":
    f = "data/essays.json"
    old = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []
    out = [x for x in old if x["id"] != ESSAY["id"]] + [ESSAY]
    json.dump(out, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("essays:", [x["id"] for x in out], "| words:", sum(len(b["x"].split()) for b in E if b["t"] == "p"))
