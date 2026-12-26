"""The candidates of correct.py, each read by eye on 2026-12-23. Writes corrections.json."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent; A, B = json.load(open(H/'work/correct.json'))
NOT_A = {71,163,7,11,13,19,41,59,62,63,82,95,108,125,132,135,141,145,148,154,158,160,184,200,203,204,206,210,219,220,229}
YES_B = {135,2,7,19,22,26,27,29,30,31,38,45,52,57,60,70,73,81,88,94,99,103,108,120,133,136,137,138,142,147,155,159,160,181,182,183,185,187,191,192,198,202,211,212,213,214,215,216,217,219,220,221,222,224,228,229,240,244,249,252,253,264,270,271,279,281,283,288,299,306,309,313,315,316,317,318,319,325,327,330,331,335,336,337,338,343,344,345,349,353,354,356,357,360,361,363,364,365,374,375,387,388,393,395,397,402,407,410,411,420,428,434,435,438,444,445,446,447,450,451,453,454,455,456,466,470,471,479,486,500,502,519,521,525,528,535,541,542,543,544,550,553,557,559,563,565,567,568,575,578,579,580,583,584,585,587,596,603,610,611,612,614,616,617,629,630,631,634,635,637,639,640,645,659,661,665,666,676,677,679,680,681,684,691,696,697,704,716,725,727,739,741,742,743,744,746,747,750,757,758,759,760,762,765,767,770,771,772,781,785,789,794,796,798,799,801,802,803,804,813,815,816,817,818,826,827,832,834,837,839,846,847,848,849,852,856,859,862,864,865,868,871,877,882,883,893,895,898,899,902,904,906,907,911,914,916,917,919,920,924,927,931,935,936,937,943,948,957,974,981,992,998,1002,1004,1011,1012,1014,1021,1022,1025,1026,1028,1030,1033,1041,1042,1043,1045,1051,1053,1055,1056,1057,1059,1064,1069,1070,1072,1075,1076}
def case(o, n): return n.upper() if o.isupper() and len(o) > 1 else n[0].upper()+n[1:] if o[0].isupper() else n
R = [[a[1], a[2], a[3], a[4], case(a[4], a[5]), a[6]] for i, a in enumerate(A) if i not in NOT_A]+[[b[0], b[1], b[2], b[3], case(b[3], b[4]), b[5]] for i, b in enumerate(B) if i in YES_B]
# read on the page image itself during the collation: [file, line opening, word in place, old, new, leaf]
import sys; sys.path.insert(0, str(H)); import normalize; normalize.RAW = True
SEEN = [('ot','Ver. 13. Father; a title given to masters','The Romans senators','Romans','Roman'),('ot','Ver. 16. Beams. Prelates.','The are both','The','These'),
        ('ot','Ver. 1. Ashes. Some think that he alludes to 4 K.','rather to some war','to','in'),('ot','Ver. 1. Served, Syria being','republics of the world','of','in'),('nt','Ver. 10. Not work. By prying','By prying','By','But')]
S = json.load(open(H/'collate/sample.json')); L = {'ot': normalize.ot(), 'nt': normalize.nt()}
for w, a, ph, o, n in SEEN:
    k = [i for i, r in enumerate(L[w], 1) if r[0].startswith(a)]; assert len(k) == 1, (a, k)
    t = L[w][k[0]-1][0]; x = t.index(ph); R.append([w, k[0], x+ph.index(o), o, n, next(s['page'] for s in S if s['text'].startswith(a))])
R = sorted({(r[0], r[1], r[2]): r for r in R}.values()); json.dump(R, open(H/'corrections.json', 'w'), ensure_ascii=False, indent=0); print(len(A), len(B), 'candidates;', len(R), 'accepted')
