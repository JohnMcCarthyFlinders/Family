/* The three landscapes, and the home places that rise from them. Places are given by latitude and longitude;
   the pictures in land/ were made by tools/land/land.py for exactly these edges. */
/* A stop marked "bare" is a landmark, not a home: no woven ring, no lamp and no root-thread to the oak. */
export const LANDS = {
  /* Raheenarran and Blackbog are only a kilometre apart, so on the model each is moved by a kilometre or so (xz) to leave
     room for both and for the oak, which stands beside Percy and Olivia's house. */
  kennington: { w: 66, d: 63.438, gw: 560, gh: 538, relief: 3.0, lon: [-7.735, -6.925], lat: [52.165, 52.64], oakXZ: [-1.5, -3.5], az: 1.04,
    start: [52.262, -7.02], stops: [
      { at: [52.2453, -7.2698], name: "Cullinagh", county: "Co. Waterford", who: "The Gambles", kind: "farm", key: "kilmeaden" },
      { at: [52.3497, -7.3303], name: "Piltown", county: "Co. Kilkenny", who: "The Kenningtons", kind: "church", key: "piltown" },
      { at: [52.3581, -7.2781], name: "Dowling", county: "Co. Kilkenny", who: "The Daniels", kind: "village", scale: .85, key: "dowling" },
      { at: [52.43, -7.563], name: "Slievenamon", county: "Co. Tipperary", who: "Sliabh na mBan, the mountain of the women", kind: "cairn", tag: "Sliabh na mBan", bare: true, scale: .56, turn: 0, key: "slievenamon" },
      { at: [52.432, -7.3201], xz: [1.6, -5.5], name: "Raheenarran", county: "Co. Kilkenny", who: "The Carrs", kind: "farm", scale: .85, key: "raheenarran" },
      { at: [52.4233, -7.3186], xz: [1.75, -1.9], name: "Blackbog", county: "Co. Kilkenny", who: "The home of Percy and Olivia", kind: "blackbog", turn: 1.0, clear: 2.5, key: "blackbog" }] },
  mccarthy: { w: 92, d: 77.852, gw: 640, gh: 542, relief: 2.8, lon: [-9.02, -7.27], lat: [51.875, 52.78], oak: [52.3705, -8.4724],
    start: [51.90, -7.66], stops: [
      { at: [51.9536, -7.8505], name: "Youghal", county: "Co. Cork", who: "The Aherns", kind: "harbour", key: "youghal" },
      { at: [52.2053, -8.3728], name: "Glanworth", county: "Co. Cork", who: "The Byrnes", kind: "tower", key: "glanworth" },
      { at: [52.43, -7.563], name: "Slievenamon", county: "Co. Tipperary", who: "Sliabh na mBan, the mountain of the women", kind: "cairn", tag: "Sliabh na mBan", bare: true, scale: .56, turn: 0, key: "slievenamon" },
      { at: [52.5086, -7.5], name: "Mullinahone", county: "Co. Tipperary", who: "The Kickhams", kind: "village", key: "mullinahone" },
      { at: [52.3413, -8.5255], name: "Ardpatrick", county: "Co. Limerick", who: "The Fitzgeralds", kind: "round", key: "ardpatrick" },
      { at: [52.3592, -8.4724], name: "Kilfinane", county: "Co. Limerick", who: "The McCarthys", kind: "motte", key: "kilfinane" }] },
  both: { w: 104, d: 73.569, gw: 680, gh: 481, relief: 2.9, lon: [-8.9, -6.9], lat: [51.875, 52.74], oak: [52.40, -7.77], az: 1.0,
    start: [51.90, -7.62], stops: [
      { at: [51.9536, -7.8505], name: "Youghal", county: "Co. Cork", who: "The Aherns", kind: "harbour", key: "youghal" },
      { at: [52.3592, -8.4724], name: "Kilfinane", county: "Co. Limerick", who: "The McCarthys and Fitzgeralds", kind: "motte", key: "kilfinane" },
      { at: [52.5086, -7.5], name: "Mullinahone", county: "Co. Tipperary", who: "The Kickhams", kind: "village", key: "mullinahone" },
      { at: [52.43, -7.563], name: "Slievenamon", county: "Co. Tipperary", who: "Sliabh na mBan, the mountain of the women", kind: "cairn", tag: "Sliabh na mBan", bare: true, scale: .56, turn: 0, key: "slievenamon" },
      { at: [52.3581, -7.2981], name: "Piltown", county: "Co. Kilkenny", who: "The Kenningtons and Daniels", kind: "church", key: "piltown" },
      { at: [52.4233, -7.3186], name: "Blackbog", county: "Co. Kilkenny", who: "The home of Percy and Olivia", kind: "blackbog", turn: 1.0, clear: 2.5, key: "blackbog" }] },
};
const Y = la => Math.asinh(Math.tan(la * Math.PI / 180));
/* latitude and longitude to a spot on the model: x east, z south */
export function spot(L, [la, lo]) { const t = Y(L.lat[1]), b = Y(L.lat[0]); return [((lo - L.lon[0]) / (L.lon[1] - L.lon[0]) - .5) * L.w, ((t - Y(la)) / (t - b) - .5) * L.d]; }
export const inside = (L, [la, lo], m = .03) => { const [x, z] = spot(L, [la, lo]); return Math.abs(x) < L.w * (.5 - m) && Math.abs(z) < L.d * (.5 - m); };
