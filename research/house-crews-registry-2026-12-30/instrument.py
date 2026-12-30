# 93 instrument: counts + weighings asserted
def w(s): return sum(ord(c)-64 for c in s.upper() if c.isalpha())
assert 3*5==15 and w('CREW')==49 and w('VOICE')==54 and w('HOUSE')==68
print('registry instrument 3/3')
