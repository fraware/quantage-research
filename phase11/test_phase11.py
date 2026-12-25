"""Regression tests for the Phase XI claims. Run from repository root."""
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import random
import unittest

import numpy as np
from phase11 import circuits, dense, filter_limits, transfer
from phase11.complex_id import decoder, phase_matrix, product_witnesses
from phase11.filter_design import REVERSE
from phase11.stress import PHASES,row
from phase11.filter_native import probes

HERE=Path(__file__).parent
RUN=HERE.parent/"runs/20261225-phase-xi"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


class TestPhaseXI(unittest.TestCase):
    def test_hashes(self):
        for batch in ("blind","fresh","gates"):
            refs=(HERE/(batch+".md")).read_text()
            cases=read(HERE/(batch+".json"))
            self.assertEqual(len(set(c["id"] for c in cases)),len(cases))
            for case in cases:
                self.assertIn(hashlib.sha256(case["source"].encode()).hexdigest(),refs)

    def test_hidden_collision(self):
        previous=read(RUN/"predictions.json")[8]["current"]
        self.assertIn(["squared overlap"],[r["matches"] for r in previous["traces"]])
        case=read(HERE/"blind.json")[8]
        corrected=transfer.analyze(case)
        self.assertEqual(corrected["outputs"][0]["all_tests"],["intersection mass"])

    def test_normalization(self):
        found=transfer.analyze(read(HERE/"fresh.json")[1])["outputs"][0]
        self.assertEqual(found["equal"],["intersection mass"])
        self.assertFalse(found["all_tests"])
        witness=found["conditional_scale_failure"]
        self.assertEqual(witness["totals"],[64,128])
        self.assertEqual((witness["value"],witness["reference"]),(1,.75))

    def test_clifford(self):
        rng=random.Random(251225)
        for n in range(2,7):
            for _ in range(12):
                gates=[]
                for _ in range(14):
                    op=rng.choice(("h","x","y","z","s","sdg","cx","cz","swap"))
                    gates.append((op,*rng.sample(range(n),2 if op in ("cx","cz","swap") else 1)))
                direct=dense.audit(n,dict(function="control",gates=gates,**circuits.audit(n,gates)))
                self.assertEqual(len(direct["ranks"]),n)

    def test_r02(self):
        case=read(HERE/"fresh.json")[1]
        for n in (2,3):
            parsed=circuits.diagnose(dict(case,n=n))["cases"]
            self.assertEqual(len(parsed),2)
            for record in parsed:
                self.assertTrue(record["product_state"])
                self.assertTrue(record["uniform_under_pauli_noise"])
                self.assertAlmostEqual(dense.audit(n,record)["original"],1)

    def test_repair(self):
        for n in (2,3,4):
            gates=[("h",0)]+[("cx",i,i+1) for i in range(n-1)]
            fixed=circuits.audit(n,gates)
            self.assertFalse(fixed["product_state"])
            self.assertFalse(fixed["uniform_under_pauli_noise"])
            self.assertEqual(fixed["phase_probe"]["weight"],n)
            v=dense.propagate(n,gates)
            self.assertAlmostEqual(float(abs(v.flat[0]+v.flat[-1])**2/2),1)

    def test_decoder(self):
        for n in range(2,8):
            b=np.pi*np.arange(n+1)/(n+1)
            theta=np.tile(b[:,None],(1,n))
            tilted=np.full_like(theta,np.pi/2)
            D=product_witnesses(theta,tilted)
            np.testing.assert_allclose(2*(phase_matrix(theta)@D.T).real,np.eye(n+1),atol=2e-12)
            np.testing.assert_allclose(D[:,0],decoder(b),atol=2e-12)

    def test_schedules(self):
        for path,cap in [("filter_certificate",.004217),("filter_drift",.013662)]:
            data=read(RUN/(path+".json"))
            self.assertLess(Fraction(data["numerator"],data["denominator"]),cap)
            self.assertLess(data["archived_sign"]["conditional_mean_contrast"][1],0)
        self.assertGreater(filter_limits.report()["bias_lower"],.02)
        expected=read(RUN/"filter_repair.json")
        p=abs(probes()@(PHASES*row(REVERSE)).T)**2
        np.testing.assert_allclose(p.mean(1),expected["estimate"],rtol=0,atol=1e-5)


if __name__=="__main__":
    unittest.main()
