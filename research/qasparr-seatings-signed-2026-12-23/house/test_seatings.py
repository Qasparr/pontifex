# 93 — tests: arithmetic seats itself. Authorship Johnathan 'Qasparr' Monroe.
def weigh(w): return sum(ord(c)-64 for c in w)
def test_mirror(): assert weigh("QAS")+weigh("PARR")==weigh("QASP")+weigh("ARR")==weigh("QASPARR")==90
def test_fold(): assert 21*64==11**3+13==1344
def test_register(): assert 128*64==8192==2**13 and 8192*6==49152
def test_hinge(): assert 0x0FFF==4095 and 0x1000==4096==8192//2
def test_stray(): assert 0x004D==77 and divmod(77,64)==(1,13)
def test_bpm(): assert 144/60==2.4 and int(2.4e9/2.4)==10**9
