import sys,unittest,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
from trifold_matrix import *
class T(unittest.TestCase):
 def test_root(self): self.assertEqual(exact_tone(0,0,0),432.0); self.assertAlmostEqual(exact_tone(0,0,1),610.9402589451771)
 def test_distinct(self): d=distinct_pitches(); self.assertEqual(len(d),15); self.assertEqual(sum(d.values()),27)
 def test_fold_incidence(self): F=fold_incidence(); self.assertEqual((len(F),len(F[0])),(15,27)); self.assertEqual(sum(sum(r) for r in F),27)
 def test_vector_roundtrip(self):
  sc=[Scalar(432,255),Scalar(611,192),Scalar(864,255)]; w=encode_vector(1,sc)
  a,out=decode_vector(w); self.assertEqual((a,out),(1,sc))
 def test_reject_bool(self):
  with self.assertRaises(ValueError): Scalar(True,1)
  with self.assertRaises(ValueError): exact_tone(-1,0,0)
 def test_scale(self): self.assertEqual(Scalar(432,5).scale(0.5).intensity8,2)
 def test_fold_p(self):
  frame=["AUG"]*126; folds=fold_p(frame); self.assertEqual([len(f) for f in folds],[126]*3)
  self.assertEqual(unfold_p(folds),frame)
 def test_scalar_identity(self):
  S,V,mu=scalar_vector(["GGG"]*126); self.assertEqual(S,(378,378,378)); self.assertEqual(V,7938)
 def test_hexagram(self):
  seats,stacks=hexagram_registry(); self.assertEqual(len(seats),27); self.assertEqual(len(stacks),19)
  self.assertEqual(sorted(len(v) for v in stacks.values()),[1]*12+[2]*6+[3])
 def test_gate(self):
  self.assertEqual(gate_decide("","","","","",True)["decision"],"CLAIM-UNPROVEN")
  self.assertEqual(gate_decide("founder","r","p","f","l",False)["decision"],"DENY")
 def test_seal_head_binding(self):
  h="0"*64; s=crown_seal({"x":1},h); self.assertTrue(verify_seal(s,h)); self.assertFalse(verify_seal(s,"1"*64))
 def test_transpose(self):
  m=[[1,2,3],[4,5,6],[7,8,9]]; self.assertEqual(transpose_panel(transpose_panel(m)),m)
 def test_diagnostics(self): d=diagnostics(); self.assertEqual(d["frame_bits"],756)
if __name__=="__main__": unittest.main()
