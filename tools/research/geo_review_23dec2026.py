"""Map places reviewed, 23 Dec 2026 (John: merge variant spellings and stop dashing places that are well located).

Run once from the repo root:  python3 -I tools/research/geo_review_23dec2026.py
  SAME   a spelling, street, house or parish form of a place already on the map: takes its position
  AT     a position of its own (townland centres from townlands.ie, towns from GeoNames, villages from Wikipedia)
  ROUGH  really is approximate: stays dashed
  AREA   only a county, diocese or country: not drawn for anyone with a better place
Every place used on the tree should have an entry in data/geo.json: one without is not drawn at all.
"""
import json
G = json.load(open("data/geo.json", encoding="utf-8"))
T = json.load(open("data/tree.json", encoding="utf-8"))

def dms(d, m, s, W=True): return round(d + m / 60 + s / 3600, 4)
def at(lat, lon, q, *names):
    for n in names: G[n] = {"lat": lat, "lon": lon, "approx": False, "q": q}
def same(as_, *names):
    g = G[as_]
    for n in names: G[n] = {"lat": g["lat"], "lon": g["lon"], "approx": False, "q": g["q"]}
def rough(lat, lon, q, *names):
    for n in names: G[n] = {"lat": lat, "lon": lon, "approx": True, "q": q}
def area(as_, *names):
    for n in names: G[n] = dict(G[as_])

# ---------------- Kilkenny
BG = "Ballyglasson, Fiddown, Kilkenny, Ireland"
at(dms(52,21,33), -dms(7,18,5), "Ballyglassoon townland, Fiddown", BG, "Ballyglassoon, Fiddown, Kilkenny, Ireland",
   "The Avenue, Piltown, Kilkenny, Ireland", "The Avenue, Bessborough, Piltown, Kilkenny, Ireland")   # the Avenue families farmed in Ballyglassoon
at(dms(52,21,12), -dms(7,16,9), "Tobernabrone townland, Fiddown", "Tobernabrone, Kilkenny, Ireland", "Tobernabrone, Fiddown, Kilkenny, Ireland")
at(dms(52,22,24), -dms(7,17,0), "Raheen townland, Fiddown", "Raheen, Fiddown, Kilkenny, Ireland")
at(dms(52,22,1), -dms(7,18,1), "Ballynametagh townland, Fiddown", "Ballynametagh, Fiddown, Kilkenny, Ireland")
at(dms(52,21,6), -dms(7,18,47), "Kildalton townland (Bessborough Park)", "Clover Pond, Bessborough Park, Piltown, Kilkenny, Ireland")
rough(dms(52,21,6), -dms(7,18,47), "Bessborough", "Bessborough estate, Kilkenny, Ireland")
at(dms(52,26,36), -dms(7,17,28), "Barnadown townland, Aghaviller", "Barnadown, Hugginstown, Kilkenny, Ireland", "Barnadown, Kilkenny, Ireland")
at(dms(52,30,35), -dms(7,20,50), "Ballytobin townland", "Ballytobin, Kilkenny, Ireland", "Ballytobin, Mallardstown, Kilkenny, Ireland")
at(dms(52,15,32), -dms(7,5,2), "Newtown townland, Kilculliheen", "Newtown, Kilculliheen, Kilkenny, Ireland")
at(dms(52,41,5), -dms(7,3,7), "Kellymount townland, Shankill", "Kellymount, Paulstown, Kilkenny, Ireland")
at(52.71, -7.27, "Dunmore Upper", "Dunmore Upper, Kilkenny, Ireland")   # position from John, rounded on purpose
at(dms(52,41,17), -dms(7,23,4), "Ballinamara parish", "Ballinamara, Kilkenny, Ireland")
at(52.4195, -7.3642, "Tullahought village", "Tullahaught, Kilkenny, Ireland")
at(dms(52,22,57), -dms(7,14,44), "Milltown townland, Muckalee, barony of Knocktopher", "Milltown, Knocktopher barony, Kilkenny, Ireland")
same("Blackbog, Kilkenny, Ireland", "Blackbog, Boolyglass, Kilkenny, Ireland", "Blackbog, Kilmoganny, Kilkenny, Ireland",
     "Monteen near blackbog, Kilmoganny, Kilkenny, Ireland")
same("Raheenarran, Kilkenny, Ireland", "Rahanarran, Kilmoganny", "Rahanarran Kilmoganny")
same("Rahelty, Kilkenny, ireland", "Rahelty, Ballinamara, Kilkenny, Ireland")
same("Fiddown, Kilkenny, Ireland", "Church of Fiddown, Fiddown, Kilkenny, Ireland")
same("Piltown, Kilkenny, Ireland", "Piltown Church of Ireland, Kilkenny, Ireland")
same("Kilkenny City, Kilkenny, Ireland", "St Luke's Hospital, Kilkenny, Ireland")
rough(G["Callan, Kilkenny, Ireland"]["lat"], G["Callan, Kilkenny, Ireland"]["lon"], "Callan", "Callan district, Kilkenny, Ireland")
rough(G["Kilkenny City, Kilkenny, Ireland"]["lat"], G["Kilkenny City, Kilkenny, Ireland"]["lon"], "Kilkenny", "Kilkenny district, Ireland")

# ---------------- Waterford
CU = "Cullenagh, Kilmeadan, County Waterford, Ireland"
same(CU, "Cullinagh House, Kilmeaden, Co. Waterford", "Cullinagh, Kilmeaden Co Waterford", "Cullinagh, Kilmeaden, co Waterford, Ireland",
     "Cullinagh, Kilmedean, Waterford, Ireland", "Cullinagh, co. Waterford, Ireland", "Cullinagh, Kilmeaden, Waterford, Ireland",
     "Cullenagh, Kilmeaden, Waterford, Ireland")
same("Kilmeadan, Waterford, Ireland", "Kilmeaden, Waterford, Ireland", "Kilmeaden Church, Kilmeaden, Waterford, Ireland")
same("Briska, Upper, Kilrossanty, Waterford, Ireland", "Briska, Kilrossanty, Kilmacthomas, Co. Waterford", "Briska, Kilrossanty, Waterford, Ireland")
same("Kealfoun, Kilmacthomas, Waterford, Ireland", "Kealfoun, Fews, Waterford, Ireland")
at(dms(52,16,42), -dms(7,17,58), "Coolfinn townland, Kilmeadan", "Coolfin, Kilmeaden, Waterford, Ireland")
at(dms(52,18,40), -dms(7,23,6), "Ballyquin townland, Fenoagh", "Ballyquin, Portlaw, Waterford, Ireland")
at(dms(52,18,2), -dms(7,20,9), "Clonagam parish", "Clonegam, Waterford, Ireland")
at(dms(52,12,19), -dms(7,33,2), "Comeragh townland, Kilrossanty", "Comeragh, Waterford, Ireland")      # had been put east of Tramore
at(52.1414, -7.2771, "Annestown village", "Annstown, Tramore, Waterford, Ireland")
same("Waterford City, Waterford, Ireland", "St Patrick's Hospital, Waterford, Ireland")

# ---------------- Tipperary
CJ = "Castlejohn, County Tipperary, Ireland"
same(CJ, "Castlejohn, Templemichael, Tipperary, Ireland", "Castlejohn, Newtown, Tipperary, Ireland",
     "Newtown, Tipperary, Ireland")     # the census district of Castlejohn; had been put near Nenagh
at(dms(52,30,52), -dms(7,47,45), "Mocklershill townland (once called Cnuicin-a-gabha, that is Knickeenagow)",
   "Knickeenagow, Mocklershill, Tipperary, Ireland", "grandparents' house, Knickeenagow, Mocklershill, Tipperary, Ireland")
at(dms(52,19,8), -dms(8,2,33), "Rehill townland, Shanrahan", "Rehill, Shanrahan, Co, Tipperary, Ireland")
at(dms(52,19,48), -dms(7,47,48), "Knocklofty Demesne townland", "Knocklofty Demesne, Tullaghmelan, Tipperary, Ireland")
at(dms(52,33,33), -dms(7,57,2), "Clareen townland, Ardmayle", "Clareen, Ardmayle, Tipperary, Ireland")
at(G["St Mary's Church, Cahir, Tipperary, Ireland"]["lat"], G["St Mary's Church, Cahir, Tipperary, Ireland"]["lon"], "Cahir", "St Mary's Church, Cahir, Tipperary, Ireland")
same("Cashel County Tipperary", "66 Main Street, Cashel, Tipperary, Ireland")
same("Tipperary Town, Ireland", "Main Street, Tipperary, Tipperary, Ireland", "Tipperary, Tipperary, Ireland")
same("Knockelly Castle, Fethard Parish, Tipperary, Ireland", "Knockelly Castle, Fethard Parish, CountyTipperary, Ireland")
same("Carrick-on-Suir, Ireland", "Carrick-on-Suir, Tipperary, Ireland", "St Brigid's Hospital, Carrick-on-Suir, Ireland")
rough(G["Carrick-on-Suir, Ireland"]["lat"], G["Carrick-on-Suir, Ireland"]["lon"], "Carrick-on-Suir", "Carrick-on-Suir district, Ireland")
rough(G["Ballingarry, County Tipperary, Ireland"]["lat"], G["Ballingarry, County Tipperary, Ireland"]["lon"], "Ballingarry", "Coolgeric, County Tipperary, Ireland")  # no such townland found; he was baptised at Ballingarry

# ---------------- Limerick
KF = "Kilfinane, Limerick, Ireland"
same(KF, "Lower Main Street, Kilfinane, Limerick, Ireland", "Main Street, Kilfinnane, Limerick, Ireland", "Kilfinnane Town, Kilfinnane, Limerick, Ireland")
same("Mortlestown, Ardpatrick, Limerick, Ireland", "Mortalstown, Ardpatrick, Co Limerick, Ireland", "Sycamore Lodge, Mortlestown, Ardpatrick, Limerick, Ireland")
at(dms(52,25,14), -dms(8,28,24), "Ballinvana townland, Athneasy", "Ardpatrick, Ballinvana, County Limerick, Ireland", "Ballinvrana, County Limerick, Ireland", "Ardpatrick, County Limerick, Ireland - Ballinvana")
at(dms(52,23,30), -dms(8,30,35), "Ballincurra townland, Kilbreedy Major", "Ballinacurra, Kilbreedy, Co. Limerick")
at(dms(52,24,2), -dms(8,32,47), "Fairyfield Glebe townland, Kilmallock", "Fairyfield, Kilmallock, Limerick, Ireland")
same("Kilmallock, Lim, Ireland", "Kilmallock, Limerick, Ireland")
same("Knockany", "Knockany and Patrickswell", "Knockany and Patrickswell, Limerick, Ireland", "Ardpatrick, County Limerick, Ireland - Knockany and Patrickswell")
at(G["The Abbey, Ballyorgan, Limerick, Ireland"]["lat"], G["The Abbey, Ballyorgan, Limerick, Ireland"]["lon"], "Abbey townland, Ballyorgan", "The Abbey, Ballyorgan, Limerick, Ireland")
at(52.6647, -8.6231, "Limerick city", "St John's Cathedral, Limerick, Ireland")

# ---------------- Cork and Kerry
Y = "Youghal, Cork, Ireland"
same(Y, "Youghal, Co Cork, Ireland", "Youghal Urban, Cork, Ireland", "Youghal Harbour, Cork, Ireland",
     *[f"{s}, Youghal, Cork, Ireland" for s in ("Market Quay", "Grattan Street", "Market Square", "Market Place", "Strand Street", "The Strand")])
at(dms(51,55,49), -dms(7,59,38), "Ballycarnane townland, Killeagh", "Ballycarnane, Killeagh, Cork, Ireland")
at(dms(52,12,19), -dms(8,22,22), "Ballylegan townland, Glanworth", "Ballylegan, Kilworth, Cork, Ireland")
at(dms(52,11,57), -dms(8,14,37), "Graigue townland, Kilworth", "Graigue, Kilworth, Cork, Ireland")
at(dms(52,11,12), -dms(8,14,53), "Killally East townland, Kilworth", "Killally East, Kilworth, Cork, Ireland")
at(dms(52,13,53), -dms(8,16,34), "Gortnahown townland, Glanworth", "Gortnahown, Glanworth, Cork, Ireland")
at(52.1764, -8.2442, "Kilworth", "Kilworth, Cork, Ireland", "Kilworth, Co Cork, Ireland")
at(51.7075, -8.5306, "Kinsale", "Kinsale, Cork, Ireland")
at(dms(51,43,41), -dms(8,31,18), "Clontead parish", "Clontead, Kinsale, Cork, Ireland")
at(51.9153, -8.1805, "Midleton", "Midleton, Cork, Ireland")
at(51.898, -8.4706, "Cork city", "Mercy Home, Cork, Ireland", "Collins Barracks, Cork, Ireland")
for n in ("Turner's Cross, Cork, Ireland", "The Hill Cemetery, Ballymacoda, Cork, Ireland"): G[n]["approx"] = False
at(dms(52,8,33), -dms(9,43,20), "Kilcolman parish (Milltown), Kerry", "Kilcoman, County Kerry, Ireland.")

# ---------------- Laois, Carlow, Kildare, Wexford, Wicklow, Clare
at(dms(52,51,31), -dms(7,37,17), "Mountoliver townland, Rathsaran", "Mount Oliver, Rathsaran, Laois, Ireland", "Mount Oliver, Roscrea, Tipperary, Ireland")
same("Lisbigney, Ballinakill, Laois, Ireland", "Clonkeen graveyard, Lisbigney, Laois, Ireland")
at(dms(53,1,30), -dms(7,6,1), "Curraclone", "Curraclone, Laois, Ireland")
at(dms(52,52,52), -dms(7,18,7), "Haywood Demesne townland", "Haywood Demesne, Ballinakill, Laois, Ireland")
at(dms(52,52,28), -dms(7,18,26), "Ballinakill", "Ballinakill, Laois, Ireland", "All Saints Church, Ballinakill, Laois, Ireland")
rough(G["Abbeyleix, Laois, Ireland"]["lat"], G["Abbeyleix, Laois, Ireland"]["lon"], "Abbeyleix", "Abbeyleix district, Laois, Ireland")
at(52.7003, -6.9618, "Bagenalstown", "Dunleckney, Carlow, Ireland", "Bagenalstown, Dunleckney, Carlow, Ireland")
at(53.3157, -6.6971, "Mainham Cemetery", "Mainham Cemetery, Clane, Kildare, Ireland")
at(53.147, -6.833, "Curragh Camp", "Curragh Camp, Kildare, Ireland")
at(52.5022, -6.5661, "Templeshannon, Enniscorthy", "Templeshannon, Enniscorthy, Wexford, Ireland")
same("Enniscorthy, Wexford, Ireland", "Abbey House, Enniscorthy, Wexford, Ireland")
same("Wicklow, Ireland", "St Mary's Terrace (Marlborough Terrace), Wicklow, Ireland")
same("Kilkee, Co Clare, Ireland", "Kilkee, Clare, Ireland", "Chapel Street, Kilkee, Clare, Ireland")

# ---------------- Dublin
D = G["Dublin, Ireland"]
rough(D["lat"], D["lon"], "Dublin", "Dublin South, Ireland", "Dublin North, Ireland", "North Dublin City, Ireland")   # registration districts, not places
at(53.3435, -6.2702, "St Nicholas Within", "St Nicholas Within, Dublin, Ireland")
at(53.3438, -6.2743, "St Audoen's", "St Audoen, Dublin, Ireland")
at(53.3247, -6.2842, "Mount Jerome", "Mount Jerome Cemetery, Dublin, Ireland", "Mount Jerome Crematorium, Dublin, Ireland")
at(53.279, -6.172, "Deansgrange", "Deansgrange Burial Ground, Dublin, Ireland")
at(53.3207, -6.2625, "Palmerston Road", "Palmerston Road, Rathmines, Dublin, Ireland")
at(53.3006, -6.2828, "Rathfarnham", "Rathfarnham Abbey, Dublin, Ireland")
for n in ("2 Montpelier Place, Blackrock, Dublin, Ireland", "St Mary's Hospital, Dublin, Ireland"): G[n]["approx"] = False

# ---------------- Britain, Europe, America, Australia
for n in ("38 Stanhope Avenue, Finchley, London, England", "Haverfordwest, Pembrokeshire, Wales", "St. Nicholas', South Kelsey, Lincoln, England",
          "Alberton, Victoria, Australia"): G[n]["approx"] = False
same("Haverfordwest, Pembrokeshire, Wales", "Withybush Hospital, Haverfordwest, Pembrokeshire, Wales")
same("Pembroke, Pembrokeshire, Wales", "St Martin's Road, Monkton, Pembroke, Pembrokeshire, Wales")
at(52.9228, -1.4766, "Derby", "Derby, Derbyshire, England")
same("St Giles Church, Scartho, Lincoln, England", *[n for n in list(G) if n.startswith("Scartho")])
same("Barton Upon Humber,Lincoln,England", *[n for n in list(G) if n.startswith(("Barton on Humber", "St Mary,Barton"))])
at(49.4431, 1.0993, "Rouen", "Rouen, Seine-Maritime, France")
at(42.3584, -71.0598, "Boston", "Boston, Massachusetts, USA")
rough(42.3584, -71.0598, "Boston", "Calvary Cemetery, Boston, Massachusetts, USA")
at(42.3334, -71.0495, "South Boston", "South Boston, Massachusetts, USA", "543 First Street, South Boston, Massachusetts, USA", "126 Broadway, South Boston, Massachusetts, USA")
at(42.3876, -71.0995, "Somerville", "Somerville, Massachusetts, USA", "31 Kingston Street, Somerville, Massachusetts, USA")
at(42.4154, -71.1565, "Arlington", "St Paul's Cemetery, Arlington, Massachusetts, USA")
at(42.2626, -71.8023, "Worcester", "Worcester, Massachusetts, USA", "Hope Cemetery, Worcester, Massachusetts, USA")
at(42.2287, -71.5226, "Hopkinton", "Hopkinton, Middlesex, Massachusetts, USA")
at(38.5368, -82.6829, "Ironton", "Ironton, Ohio, USA")
at(39.8745, -85.9547, "Oaklandon", "Oaklandon, Marion, Indiana, USA")
at(39.5214, -85.7769, "Shelbyville", "Shelbyville, Shelby, Indiana, USA")
at(47.6062, -122.3321, "Seattle", "Seattle, King, Washington, USA")
at(49.2533, 3.5939, "Chéry-Chartreuve", "Chéry-Chartreuve, Aisne, France")
G["Marion, Indiana, USA"] = {"lat": 39.7684, "lon": -86.1581, "approx": True, "q": "Indianapolis", "level": "county", "area": "Marion County, Indiana"}
G["Indiana, USA"] = {"lat": 39.9, "lon": -86.3, "approx": True, "q": "Indiana", "level": "county", "area": "Indiana"}
G["Iowa, USA"] = {"lat": 42.0, "lon": -93.5, "approx": True, "q": "Iowa", "level": "county", "area": "Iowa"}
at(39.7684, -86.1581, "Indianapolis", "Indianapolis, Indiana, USA")
at(42.0543, -71.7395, "Douglas", "Douglas, Massachusetts, USA")
same("Chicago, Cook Co., Illinois", "Chicago, Cook, Illinois, USA")
at(38.3488, -120.7741, "Jackson", "Jackson, Kennedy Flat, Amador County, California, USA")
at(37.0058, -121.5683, "Gilroy", "Gilroy, Santa Clara, California, USA")
rough(37.0058, -121.5683, "Gilroy", "San Ysidro, Santa Clara, California, USA")     # the old village beside Gilroy
at(41.297, -123.133, "Sawyers Bar", "Sawyers Bar, Klamath County, California, USA")
at(-34.0667, 150.8167, "Campbelltown", "Campbelltown, New South Wales, Australia", "St Peter's Anglican Church Cemetery, Campbelltown, New South Wales, Australia")
at(-33.9194, 150.9259, "Liverpool", "Liverpool, New South Wales, Australia")
at(-33.7968, 151.1244, "North Ryde", "North Ryde, New South Wales, Australia")
at(-37.814, 144.9633, "Melbourne", "Melbourne, Victoria, Australia")

# ---------------- counties, dioceses and countries
area("Co. Kilkenny, Ireland", "Co Kilkenny, Ireland"); area("Co. Cork, Ireland", "Co Cork, Ireland")
area("County Tipperary, Ireland", "Co. Tipperary, Ireland", "Diocese of Cashel and Emly, Eire, Ireland", "Diocese of Cashall and Emly, Eire, Ireland")
for n in ("Diocese of Cashel and Emly, Eire, Ireland", "Diocese of Cashall and Emly, Eire, Ireland"): G[n]["area"] = "the diocese of Cashel and Emly"
area("Waterford, Ireland", "Co. Waterford, Ireland"); area("Diocese of Ossory, Ireland", "Diocese of Ossory, Kilkenny, Ireland")
G["Co. Carlow, Ireland"] = {"lat": 52.7, "lon": -6.83, "approx": True, "q": "Carlow, Ireland", "level": "county", "area": "County Carlow"}
YK = {"lat": 53.99, "lon": -1.1, "approx": True, "q": "Yorkshire, England", "level": "county", "area": "Yorkshire"}
G["Yorkshire, England, United Kingdom"] = dict(YK); G["East Yorkshire, England, United Kingdom."] = dict(YK, lat=53.91, lon=-0.58, area="East Yorkshire")
G["Kilmore, Ireland"] = {"lat": 52.16, "lon": -9.57, "approx": True, "q": "Kerry, Ireland", "level": "county", "area": "County Kerry"}  # curate of Kilmore, diocese of Ardfert; had been put in Co. Cavan
G["Ireland"] = {"lat": 53.4, "lon": -8.0, "approx": True, "q": "Ireland", "level": "country", "area": "Ireland"}
G["England, United Kingdom"] = {"lat": 52.5, "lon": -1.5, "approx": True, "q": "England", "level": "country", "area": "England"}

json.dump(G, open("data/geo.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
used = {e["place"].strip() for p in T["people"].values() for e in p["events"] if e.get("place")} | \
       {e["place"].strip() for f in T["families"].values() for e in f.get("events", []) if e.get("place")}
print("places used:", len(used), "| not on the map:", sorted(u for u in used if u not in G))
print("still dashed:", sorted(u for u in used if G.get(u, {}).get("approx") and not G[u].get("level")))
