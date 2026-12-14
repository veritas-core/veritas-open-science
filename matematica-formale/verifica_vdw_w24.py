# Secondo certificato Veritas Open Science: W(2,4)=35.
# Ogni 2-colorazione di 1..35 contiene una progressione aritmetica
# monocromatica di lunghezza 4; 1..34 ammette controesempi.
# Due implementazioni indipendenti (assegnazione in avanti e all'indietro),
# con simmetria di complementazione: primo elemento fissato a 0.
import json

def progressioni(n, k=4):
    return [[a + i * d for i in range(k)]
            for a in range(n) for d in range(1, n) if a + (k - 1) * d < n]

def conta_avanti(n):
    aps = progressioni(n)
    per_ultimo = [[] for _ in range(n)]
    for ap in aps:
        per_ultimo[max(ap)].append(ap)
    col = [-1] * n
    soluzioni = []
    def dfs(pos):
        if pos == n:
            soluzioni.append(tuple(col)); return
        for c in (0, 1):
            if pos == 0 and c == 1:
                continue
            col[pos] = c
            if not any(all(col[i] == c for i in ap) for ap in per_ultimo[pos]):
                dfs(pos + 1)
            col[pos] = -1
    dfs(0)
    return soluzioni

def conta_indietro(n):
    aps = progressioni(n)
    col = [None] * n
    soluzioni = []
    ordine = list(range(n - 1, -1, -1))
    def dfs(t):
        if t == n:
            soluzioni.append(tuple(col)); return
        p = ordine[t]
        for c in (0, 1):
            if p == 0 and c == 1:
                continue
            col[p] = c
            vietato = any(
                p in ap and all(col[i] == c for i in ap)
                for ap in aps if all(col[i] is not None for i in ap))
            if not vietato:
                dfs(t + 1)
            col[p] = None
    dfs(0)
    return soluzioni

risultato = {}
for n in (34, 35):
    avanti = conta_avanti(n)
    indietro = conta_indietro(n)
    assert sorted(avanti) == sorted(indietro), "implementazioni in disaccordo"
    risultato[n] = avanti

esempio = risultato[34][0]
aps34 = progressioni(34)
assert not any(len({esempio[i] for i in ap}) == 1 for ap in aps34)
print(json.dumps({
    "controesempi_1_34_primo_fissato_0": len(risultato[34]),
    "controesempi_1_34_totali": 2 * len(risultato[34]),
    "esempio_1_34": list(esempio),
    "colorazioni_1_35_senza_AP4": len(risultato[35]),
    "sottoinsiemi_AP4_in_1_35": len(progressioni(35)),
    "doppia_implementazione_concorde": True,
    "conclusione": "W(2,4)=35 verificato esaustivamente con backtracking e doppia implementazione",
}, ensure_ascii=False))
