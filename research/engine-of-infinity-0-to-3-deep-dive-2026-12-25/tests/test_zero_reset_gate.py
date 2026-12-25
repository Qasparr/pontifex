import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),".."))
from fractions import Fraction
from zero_reset_gate import cycle,period,reaches,court
def test_all():
    assert cycle(0)["odometer"]==0
    assert cycle(1)["odometer"]==3
    assert cycle(111)["odometer"]==333
    assert cycle(112)["odometer"]==336
    assert period()==120
    assert cycle(120)["heading_deg"]==0
    assert not reaches(Fraction(1000,3))
    assert reaches(333)
    assert court("1+1+1=3")["verdict"]=="HOLDS"
    assert court("333.333 exact closure")["verdict"]=="FAILS"
    assert court("single-register traversal")["verdict"]=="FAILS"
    assert court("unproven")["verdict"]=="OBJECTION"
    print("12/12")
if __name__=="__main__": test_all()
