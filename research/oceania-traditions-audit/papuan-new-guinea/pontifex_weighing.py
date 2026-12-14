#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge." -- house doctrine.
# PONTIFEX_WEIGHING.PY -- seat-words in Tok Pisin ordinal, Rotokas ordinal-12, Agrippa Latin.
# MECHANISM: ordinal = position in the tongue's own inventory; Agrippa ATTESTED Latin, DERIVED
# applied elsewhere; unseated letters print UNSEATED, never silently dropped. 93 sought honestly.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
ORDER="abdeghijklmnoprstuvwy"; ROT="aegikoprstuv"
AGR=dict(a=1,b=2,c=3,d=4,e=5,f=6,g=7,h=8,i=9,k=10,l=20,m=30,n=40,o=50,p=60,q=70,r=80,s=90,t=100,v=200,x=300,y=400,z=500,j=9,u=200)
terms=["KULA","MWALI","SOULAVA","TOK PISIN","ROTOKAS","PAPUA","NIUGINI","TEYTU","BWEMA","TOWOSI","VAYGUA","HAUS TAMBARAN","TUMBUAN","YAM","SEPIK","OROKAIVA","HIRI MOTU","GIMWALI","MILAMALA","KUK"]
def weigh(term,bank,name):
    s=term.lower().replace(" ",""); vals=[]; un=[]
    for ch in s:
        if name=="agrippa": v=AGR.get(ch)
        else: v=(bank.index(ch)+1) if ch in bank else None
        if v is None: un.append(ch)
        else: vals.append(v)
    return (sum(vals) if not un else f"{sum(vals)}/UNSEATED:{''.join(sorted(set(un)))}"),vals
for t in terms:
    print(t,"| TokPisin-ordinal",weigh(t,ORDER,"ord")[0],weigh(t,ORDER,"ord")[1],
          "| Rotokas-12",weigh(t,ROT,"ord")[0],"| Agrippa",weigh(t,None,"agrippa")[0],weigh(t,None,"agrippa")[1])
print("93 check: any term =93 in any bank? see rows above; none manufactured.")
# 93 -- Live, Love, and let Love, Live.
