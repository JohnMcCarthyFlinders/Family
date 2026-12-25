"""Three articles John sent on 25 Dec 2026 (Ball 1901, Murphy 1986, Costello 2020). Run once from the repo root."""
import json
F="data/research.json";R=json.load(open(F,encoding="utf-8"));T,J="I262558356274","I262558356155"
def sub(p,a,b):
    t=R[p]["bio"]
    if b in t: return
    assert t.count(a)==1,(p,a[:50],t.count(a)); R[p]["bio"]=t.replace(a,b)
sub(J,"\n\nIn 1695 the Irish Parliament named him"," The will is dated 10 July 1689; Domvile died four days later. \"Clerk\" could mean his legal clerk or his clergyman. The house was in St Bride's parish. By October 1689 Josias's children were being buried from St Nicholas Within, so the family had probably moved after Domvile's death.\n\n**The account of Kerry, about 1682.** Domvile's youngest daughter Lucy had married the scientist William Molyneux in 1678. In 1682 Molyneux collected descriptions of the Irish counties for Moses Pitt's atlas. One of the Kerry accounts, by a Kennington who was a vicar there, says it was usual for families \"to remove with their cattell into ye mountains in ye summer time\", shifting their \"boolyes\" until harvest. Modern writers name him as Thomas, but Thomas died in 1673. Josias was vicar of Knockane from 1678 and was given Kenmare in July 1682, and he had this link to Molyneux's family. He was very probably the author, but we have not seen the manuscript.\n\nIn 1695 the Irish Parliament named him")
sub(J,"\n\nSo although his parishes were in Kerry"," Her husband Walter, who died in 1686, was the nephew of Arthur Weldon, who with his wife Mary had granted Thomas Kennington of Belturbet a 59-year lease in Fermanagh in 1657. That lease had until 1716 to run. We do not know whether it had anything to do with the lawsuit. There is another possible route. A daughter of Sir William Domvile married William Bowen of Ballyadams, close to Rahinderry, so Josias could have met the Weldons through his patron.\n\nSo although his parishes were in Kerry")
sub(T,"\"Thomas Kennington of Belturbet, Co. Cavan, merchant\" leased land from Arthur Weldon of Athy for £100 a year.","\"Thomas Kennington of Belturbet, merchant, and others\" leased Killcoo and other lands in Co. Fermanagh from Arthur Weldon of Athy and Mary his wife, for 59 years at £100 a year. Published family histories make Mary the widow of a John Dunbar, who died about 1657 and whose family had a manor house at Kilcoo. They guess that she married Weldon about 1658, but this lease shows them already married in October 1657.")
sub(T,"The simplest explanation is that the merchant and the minister were one man","The quarrel involved the widow of Arthur Weldon's nephew, and the 1657 lease still had until 1716 to run. The simplest explanation is that the merchant and the minister were one man")
sub(T,"and that Josias inherited the business. It is not proof.","and that Josias inherited the business. It is not proof: Josias could also have met the Weldons through his patron Sir William Domvile, whose son-in-law was their neighbour.")
c=R[T]["checks"]
for i,x in enumerate(c):
    if x.startswith("A description of Kerry families"): c[i]="A description of Kerry families moving their cattle to summer mountain pastures ('boolyes'), dated about 1682, is credited to Thomas in modern books, but he died in 1673. The writer was very probably Josias: see his page."
N="The Fermanagh lease of 26 October 1657 survives. It was at Westport House (Sligo Papers 3/116), and those papers are now in the National Library of Ireland (Westport Estate Papers, MSS 40,883-41,112, Collection List 78). It should name Thomas's partners and may carry his signature, to compare with the minister's."
if N not in c:c.append(N)
N2="W. O'Sullivan, 'William Molyneux's geographical collections for Kerry', Journal of the Kerry Archaeological and Historical Society 4 (1971), pp. 28-47, prints the Kennington account. The manuscript should show whether the first name is written, or was supplied by an editor."
if N2 not in R[J]["checks"]:R[J]["checks"].append(N2)
MU={"label":"S. Murphy, 'The Sligo Papers, Westport House, Co. Mayo: A Report', Analecta Hibernica 33 (1986), pp. 41-2, no. 152","url":"https://www.jstor.org/stable/25511999"}
CO={"label":"E. Costello, Transhumance and the Making of Ireland's Uplands, 1550-1900 (2020), pp. 34-5, quoting O'Sullivan (1971), p. 46","url":"https://www.jstor.org/stable/j.ctvxhrm1w.8"}
WE={"label":"Mary Harman, John Dunbar and Arthur Weldon: Linley and Jim Hooper's family history","url":"https://linleyfh.com/p479.htm"}
PE={"label": "Walter Weldon (died 1686), Celia Loftus and Adam Kidder: The Peerage", "url": "https://ns2.thepeerage.com/p60710.htm"}
MO={"label":"William Molyneux and Lucy Domvile: MacTutor biography","url":"https://mathshistory.st-andrews.ac.uk/Biographies/Molyneux_William/"}
for p,rs in((T,(MU,WE)),(J,(CO,MO,MU,PE))):
    for r in rs:
        if r["label"] not in [x["label"] for x in R[p]["refs"]]:R[p]["refs"].append(r)
for r in R[J]["refs"]:
    if r["label"].startswith("F. E. Ball"): r["label"]="F. E. Ball, 'Loughlinstown and its history', JRSAI 31 (1901), pp. 78-80, on the will of Sir William Domvile"; r["url"]="https://www.jstor.org/stable/25507117"
json.dump(R,open(F,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
