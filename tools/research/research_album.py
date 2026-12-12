# ---- Kennington family album (Facebook, 2022): what the captions and comments add (Dec 2026) ----
# Exec'd by research.py after research_mysteries.py. Living relatives who commented are not named.

def chk(pid, text, bio=None):
    if pid not in R:
        add(pid, bio or "", [], [])
    elif bio and not R[pid]["bio"]:
        R[pid]["bio"] = bio.strip()
    if text and text not in R[pid]["checks"]:
        R[pid]["checks"].append(text)

ALB = "Kennington family album (Facebook, 2022)"

chk("I262552052814", f"Photographs: the {ALB} has her at the Flood Memorial School (possibly 1948), at Stoneyford School with her brothers, a 1960s studio portrait, a graduation photo (about 1958 by the album, though the clothes look 1960s; only a MyHeritage-enhanced copy survives) and several 1960s snapshots, including one with Tilley Quigley, wife of Albert Carr. Where and what she studied, and the year, are still to be recorded.",
    """
Margaret Kennington, the only daughter of Percy Kennington and Olivia Carr, was born on 2 January 1940 and registered at Thomastown, Co. Kilkenny. She grew up at Blackbog, near Kilmoganny, with her brothers, and went to school at the Flood Memorial School and at Stoneyford. She married in Piltown Church, and had four children, Sonja, Thomas, John and Sarah. Margaret taught English and Irish at primary and secondary schools over a long career. She passed on December 25th 2023.
""")

chk("I262552053461", f"The {ALB} calls him Jimmy and has him at Stoneyford School with his brothers and sister, in a 1945 snapshot with Bobby and Al, and in a 1960s portrait. His wife and children are not yet in the tree; his 2009 death notice names no relatives.",
    """
James ("Jimmy") Kennington, the eldest child of Percy Kennington and Olivia Carr, was born in 1938 and registered at Thomastown, Co. Kilkenny. He grew up at Blackbog, near Kilmoganny, and went to Stoneyford School with his brothers and his sister Margaret. He worked for the Ulster Bank and later lived at Dunmore Upper, near Kilkenny, where he died on 1 August 2009. After a funeral service at St Paul's Church, Piltown, he was buried in the churchyard there.
""")

KIDS = (f"The {ALB} shows Al, Bobby, Jimmy and Margaret going to Stoneyford School together, and Al, Bobby and Jimmy photographed together in 1945. "
        "Percy and Olivia's six children are now all in the tree: James (Jimmy), Margaret, William, Albert (Al), Bobby and Sara, with their families as given by John McCarthy in December 2026. Of the six only Bobby is living. Still missing: birth years for Albert, Bobby and Sara, and William's family, if he had one; check the Thomastown birth registrations 1936–1950 for Kennington.")
chk("I262552053010", KIDS)
chk("I262552053008", KIDS)
chk("I262552053539", "A William Kennington is shown milking in the yard in the Kennington family album, but the album does not say which William.")
chk("I262552053008", f"The {ALB} shows her as a girl in the 1920s with Margaret Power 'of Powers, Tullahought'. Whether the Powers of Tullahought were kin is not known; Maggie Kennington's brother James married Hannah Power in 1904.")
chk("I262552053008", "A photo of about 1968–70 shows her 'in Wales, outside Olive's house', probably on a visit to her brother William's family in Pembrokeshire.")

chk("I262552053401", f"The {ALB} adds his family in Wales, from relatives' comments: a son Albert ('Al') Carr, whose wife was Tilley Quigley (photographed with Margaret Kennington in the 1960s); a daughter Olive, whose house in Wales Olivia visited about 1968–70; and William Carr ('Wicky') Cheshire, named as Al's brother. The Cheshire surname is unexplained (a half-brother, or a stepson through Alice James?). Next step: the England and Wales birth indexes for Carr with mother's maiden name James, Pembroke and Haverfordwest districts, 1939–1950, and a Cheshire birth with mother's maiden name James or Carr.")
chk("I262552053401", "Several album photos labelled 'Bill Carr' divided the family: some said they show Olivia's brother Bill (or her father), but a Carr daughter said the man is a Mr Thomas, not her father. Treat the 'Bill Carr' photos as unidentified until someone who knew him confirms.")
chk("I262552053402", "The album photo 'Arthur Carr (right) and neighbour', about 1920, may show him: relatives thought the older man was 'old Bill Carr', Olivia's father. Not confirmed, so the photo is filed under Arthur only.")
chk("I262552053399", "His album photo with an older man (about 1920): the older man may be his father William Warren Carr, who died in 1922. Compare with any other photo of William senior.")

chk("I262557103920", "The album photo with Olivia and baby Bobby was probably taken at Blackbog, where Ellie lived after her marriage to Robert Daniel. It is the only known photo of her.")
chk("I262557103919", "Her portrait in the Kennington family album is labelled 'Lizzie Kennington' but the family were unsure who she was. Elizabeth of Corloughan is the only Lizzie of that generation in the tree, and the maiden name suggests a date before her 1904 marriage. To confirm: any Daniel family photos from Dowling, or a second labelled print.")

chk("I262557654412", "The Kennington family album has photos of his family at The Avenue, Piltown: 'Dodie' (his wife Doreen Jones) with 'Granny Jones' (her mother), the Rev. Warren Jones (Dodie's brother) and his wife Hannah, and their children. One 1980s photo shows Percy with his niece Jane Kennington of the Avenue outside Piltown church. Not used on the site: the children may be living.")
