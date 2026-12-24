# 93 — QASPARR SVPREMVS tests. Authorship Johnathan 'Qasparr' Monroe, -ARR.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
import json, os, unittest
from PIL import Image
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def w(s): return sum(ord(c)-64 for c in s if c.isalpha())
class T(unittest.TestCase):
    def test_weighings(self):
        self.assertEqual((w("QASPARR"),w("PRIMVS"),w("SECVNDVS"),w("QPR")),(90,97,108,51))
    def test_plates(self):
        m=json.load(open(os.path.join(HERE,"SEAL-MANIFEST.json")))
        self.assertEqual(len(m["plates"]),12); self.assertEqual(m["cmap_guard"]["missing"],0)
        for e in m["plates"]:
            self.assertEqual(e["counted_labels"],list(range(1,14)))
            self.assertEqual(Image.open(os.path.join(HERE,"plates",e["file"])).size,(1600,2000))
    def test_album(self):
        self.assertEqual(Image.open(os.path.join(HERE,"plates/ALBUM-ART-QASPARR-SVPREMVS-PRIMVS.png")).size,(2400,2400))
if __name__=="__main__": unittest.main()
# 93 — Live, Love, and let Love, Live.
