# Verifica indipendente: W(2,3)=9, ogni 2-colorazione di 1..9 contiene progressione aritmetica monocromatica lunghezza 3, e 1..8 ha controesempio
import itertools, json
def has_mono_ap3(coloring):
    n=len(coloring)
    for a in range(n):
        for d in range(1,n):
            if a+2*d<n and coloring[a]==coloring[a+d]==coloring[a+2*d]:
                return True,(a+1,a+d+1,a+2*d+1,coloring[a])
    return False,None
counter=[c for c in itertools.product([0,1],repeat=8) if not has_mono_ap3(c)[0]]
all9=all(has_mono_ap3(c)[0] for c in itertools.product([0,1],repeat=9))
print(json.dumps({"controesempi_1_8":len(counter),"esempio":counter[0] if counter else None,"ogni_colorazione_1_9_ha_AP3":all9,"conclusione":"W(2,3)=9 verificato esaustivamente"}))
