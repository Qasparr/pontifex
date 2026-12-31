# 93
# MVSIC chain instrument — Johnathan Qasparr Monroe -ARR
# MECHANISM ordinal A=1..Z=26 asserted exact; anagram counted.
# DOCTRINE MVSIC 66 = IS 28 + CVM 38; OOZZV 104 = COLOVRS.
def o(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
CHECKS=[('MVSIC', 66), ('IS', 28), ('CVM', 38), ('JANVS', 66), ('EN', 19), ('QUOR', 71), ('QASPARR', 90), ('LIQOVRISH', 129), ('SECRET', 70), ('LILITH', 70), ('SECRETION', 108), ('AGES', 32), ('AEGIS', 41), ('OZ', 41), ('OOZE', 61), ('BLACK', 29), ('OOZZV', 104), ('COLOVRS', 104), ('SEMEN', 56), ('WILL', 56), ('LORD', 49), ('GREEN', 49), ('CVMMIN', 74), ('FLAGPOLE', 74), ('HUMAN', 57), ('MOSE', 52), ('MVSE', 59), ('BLEATS', 59), ('MUSA', 54), ('VOICE', 54), ('MUSIC', 65), ('METHOD', 65), ('CUMIN', 60), ('LICORICE', 74)]
for w,v in CHECKS: assert o(w)==v,(w,o(w),v)
assert sorted("MVSIC")==sorted("ISCVM")
assert o("IS")+o("CVM")==66 and o("EN")+o("QUOR")==90 and o("BLACK")+o("OOZE")==90
print(f"PASS {len(CHECKS)} weighings; MVSIC=IS+CVM=66 anagram exact; OOZZV=COLOVRS 104")
