# 93 — spike gate tests. Authorship Johnathan 'Qasparr' Monroe, ARR/WP.
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from spike_gate import hang_time, height_from_time, apex_dwell, ball_legal, verdict, ordinal
def approx(a,b,e=0.005): assert abs(a-b)<e,(a,b)
approx(hang_time(0.50),0.64); approx(hang_time(0.70),0.76)
approx(hang_time(0.90),0.86); approx(hang_time(1.00),0.90)
approx(height_from_time(hang_time(0.70)),0.70,1e-9)
approx(apex_dwell(0.70),0.29,0.01)
assert ball_legal(270,66) and not ball_legal(300,66) and not ball_legal(270,70)
assert verdict("x","FAILS")=="OBJECTION"
assert verdict("x","FAILS",proof="p",lift="l")=="FAILS"
try:
    verdict("x","NOT-SEATED"); assert False
except ValueError: pass
assert verdict("x","NOT-SEATED",lift="frames")=="NOT-SEATED"
try:
    verdict("she literally flies","HOLDS"); assert False
except ValueError: pass
assert ordinal("VOLLEY")==91 and ordinal("WEIGHTS")==91 and ordinal("VISVS")==91
assert ordinal("HANGTIME")==77 and ordinal("COURT")==77 and ordinal("POWER")==77
assert ordinal("PROVENANCE")==113 and ordinal("SPIKE")==60
print("spike gate tests PASS")
