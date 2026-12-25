import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),".."))
from eye_gate import court,ordinal
base=dict(text="Eye of Eternity in Forty Questions Q1",coordinate="FQ Q1 §162",tier="ATTESTED",reasoning="primary text",falsifier="earlier seat")
def test_seated(): assert court(base)[0]=="SEATED"
def test_missing(): assert court({**base,"coordinate":""})[0]=="REFUSED"
def test_tier(): assert court({**base,"tier":"X"})[0]=="REFUSED"
def test_god(): assert court({**base,"text":"Jung proves God"})[0]=="FAILS"
def test_dark(): assert court({**base,"text":"dark half is evil"})[0]=="FAILS"
def test_illum(): assert court({**base,"text":"Illuminati invented eye"})[0]=="FAILS"
def test_dress(): assert court({**base,"tier":"CONSTRUCTED","wears":"ATTESTED"})[0]=="REFUSED"
def test_eye(): assert ordinal("EYE")==35
def test_threefold(): assert ordinal("THREEFOLD")==93
def test_mirror(): assert ordinal("MIRROR")==91
def test_jung_well(): assert ordinal("JUNG")==ordinal("WELL")==52
def test_lift_present(): assert all(court(base)[i] for i in range(4))
