#!/usr/bin/env python3
# 93 -- "Method of Science, Aim of Religion."
# XXI day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause.
# Source-Available, NOT Open-Source.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved and
# coined under the authority of the Living Man.

# MECHANISM: recompute-or-refuse tests; each test names its falsifier.
# DOCTRINE: a green run proves arithmetic/structure only, never office.
import unittest
from instruments import *
class T(unittest.TestCase):
 def test_equal_field_seats(self):  # falsifier: any sum != claimed
  self.assertEqual([s["value"] for s in EQUAL_FIELD_SEATS],[56,36,92,56])
 def test_equal_field_audit_equal(self):
  self.assertTrue(equal_field_audit([56,56,56])["equal"])
 def test_equal_field_audit_parts(self):  # 56 vs 36 must PART, delta 20
  r=equal_field_audit([56,36]); self.assertFalse(r["equal"])
  self.assertEqual(r["parting_coordinate"]["delta"],20)
 def test_equal_field_tolerance_named(self):
  self.assertTrue(equal_field_audit([56,57],tolerance=1)["equal"])
  self.assertFalse(equal_field_audit([56,57])["equal"])
 def test_equal_field_refuses_singleton(self):
  with self.assertRaises(ValueError): equal_field_audit([56])
 def test_abrahadabra_measured_not_93(self):
  s=abrahadabra_seal(); self.assertEqual(s["value"],57); self.assertTrue(s["not_93"])
 def test_abrahadabra_structure(self):
  s=abrahadabra_seal(); self.assertEqual(s["letters"],11)
  self.assertEqual(s["counts"],{"A":5,"B":2,"D":1,"H":1,"R":2})
  self.assertEqual(s["row_lengths"],[11,9,7,5,3,1]); self.assertFalse(s["palindrome"])
 def test_bruce_lee_joints(self):  # KUNE=51 bank, JEETKUNEDO=TRVVTH=110
  d={s["word"]:s["value"] for s in BRUCE_LEE_SEATS}
  self.assertEqual(d["KUNE"],51); self.assertEqual(d["JEETKUNEDO"],d["TRVVTH"])
  self.assertEqual(d["JEET"]+d["KUNE"]+d["DO"],110)
 def test_bruce_lee_claims_not_seated(self):
  self.assertTrue(all(c["claim"] is None for c in BRUCE_LEE_CLAIM_SLOTS))
 def test_banks_queue_all_exact(self):
  for b,seats in BANKS_QUEUE:
   for s in seats: self.assertEqual(s["value"],b,s)
 def test_bank100_empty_honest(self):
  self.assertEqual(dict(BANKS_QUEUE)[100],[])
 def test_plates1001(self):
  r=plates1001_registry(); v=validate_plates(r)
  self.assertEqual((v["seats"],v["blank"],v["canonized"]),(1001,988,0))
  self.assertEqual(7*11*13,1001)
 def test_catch_refuses_promotion(self):
  for c,_,_ in CATCHES:
   self.assertEqual(catch_battery(c)["promotion"],"REFUSED")
 def test_catch_unknown_refused(self):
  with self.assertRaises(ValueError): catch_battery("Nope")
 def test_seat_fail_closed(self):
  with self.assertRaises(ValueError): seat("EQUAL",93,"false claim must die")
if __name__=="__main__": unittest.main(verbosity=2)
# 93 -- Live, Love, and let Love, Live.
