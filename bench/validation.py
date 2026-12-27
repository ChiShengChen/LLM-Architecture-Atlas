"""Optional numerical checks. Requires bench/requirements.txt but no network or raw inputs."""
from pathlib import Path
import tempfile
from unittest import TestCase, main
from unittest.mock import patch

import numpy as np
from scipy.spatial.distance import cdist
from sklearn.metrics import balanced_accuracy_score, cohen_kappa_score, f1_score

from . import fetch
from .eeg import ba, correct, decode, metrics, split, tangent
from .eeg_features import bands
from .forecast import scores, windows
from .identity import check
from .choice import prompt
from .ecg import descriptor


class Numerical(TestCase):
    def test_disjoint_brain_splits(self):
        for n, sessions, trials in [(9, 2, 288), (32, 3, 15)]:
            people = np.repeat(np.arange(1, n+1), sessions*trials)
            run = np.tile(np.repeat(np.arange(sessions), trials), n)
            tests = []
            for subject in range(1, n+1):
                source, support, test = split(people, run, subject)
                self.assertEqual(int(test.sum()), trials)
                self.assertEqual(int(support.sum()), (sessions-1)*trials)
                self.assertFalse(np.any(source & (people == subject)))
                self.assertFalse(np.any((source | support) & (run == sessions-1)))
                self.assertTrue((people[test] == subject).all())
                tests.append(test)
            np.testing.assert_array_equal(np.sum(tests, axis=0), run == sessions - 1)

    def test_rank_update(self):
        rng = np.random.default_rng(12)
        for n in [1, 4, 16, 32]:
            a = rng.normal(size=(n, 11))
            b = rng.normal(size=(8, 11))
            err = rng.normal(size=(n, 4))
            primal = b @ np.linalg.solve(a.T @ a + np.eye(11), a.T @ err)
            np.testing.assert_allclose(correct(a, b, err), primal, atol=1e-10)

    def test_probe_metrics(self):
        y = np.array([0, 0, 0, 1, 1, 2, 3])
        pred = np.array([1, 0, 0, 0, 0, 1, 3])
        s = metrics(y, pred)
        self.assertAlmostEqual(s["kappa"], cohen_kappa_score(y, pred))
        self.assertAlmostEqual(s["macro_f1"], f1_score(y, pred, average="macro"))
        self.assertAlmostEqual(ba(y, pred), balanced_accuracy_score(y, pred))

    def test_tangent_and_fit(self):
        rng = np.random.default_rng(19)
        data = bands(rng.normal(size=(24, 22, 640)), 160)
        self.assertEqual(data["power"].shape, (24, 44))
        self.assertEqual(data["spd"].shape, (24, 506))
        a, b = np.split(data["cov"], [16])
        self.assertTrue((np.linalg.eigvalsh(a) > 0).all())
        z, w = tangent(a, b)
        u, _ = tangent(a, b * 4)
        np.testing.assert_allclose(z, u)
        self.assertEqual(w.shape, (8, 506))
        for k in ["csp_lda", "tangent"]:
            pred = decode(k, a, np.tile(np.arange(4), 4), b)
            self.assertEqual(pred.shape, (8,))
        reps = data["spd"]
        cls = np.tile(np.arange(4), 4)
        expected = cdist(reps[16:], np.stack([reps[:16][cls == c].mean(0) for c in range(4)]))
        np.testing.assert_array_equal(decode("mdm", reps[:16], cls, reps[16:]), expected.argmin(1))

    def test_identity_control_same_observation_budget(self):
        people = np.repeat(np.arange(1, 33), 45)
        run = np.tile(np.repeat([0, 1, 2], 15), 32)
        assignments = np.random.default_rng(3).integers(2, size=(50, 32))
        d = check(people[:, None], people, run, assignments, np.arange(1, 33))
        self.assertEqual(d["shared"]["identity_match"], 1)
        self.assertEqual(d["disjoint"]["identity_match"], 0)
        self.assertEqual(d["shared"]["train_people"], d["disjoint"]["train_people"])
        self.assertTrue(np.all(d["shared"]["pseudo_accuracy"] == 1))

    def test_no_future_and_score(self):
        series = np.arange(1024)
        a, b, t = windows(series, 24, 600, 960, 48)
        np.testing.assert_array_equal(a[:, -1], t-1)
        np.testing.assert_array_equal(b[:, 0], t)
        self.assertTrue((np.diff(t) == 48).all())
        self.assertEqual(a.shape[1], 512)
        other = series.copy()
        other[t[0]:] += 500
        aa, _, _ = windows(other, 24, 600, 960, 48)
        np.testing.assert_array_equal(aa[0], a[0])
        m = scores(b, b-2, np.full(len(b), 4), [b-1, b, b+1])
        self.assertAlmostEqual(m["mase"], .5)
        self.assertAlmostEqual(m["pinball_3"], .2/3)
        self.assertEqual(m["coverage80"], 1)
        self.assertEqual(m["crossings"], 0)

    def test_voltage_and_order(self):
        x = np.random.default_rng(6).normal(size=(8, 12, 1000))
        self.assertEqual(descriptor(x).shape, (8, 84))
        np.testing.assert_allclose(descriptor(x[:, :, ::-1]), descriptor(x), atol=1e-10)
        np.testing.assert_allclose(descriptor(x*2), 2*descriptor(x))

    def test_rotation(self):
        for size in range(2, 11):
            for pos in range(size):
                row = {"question": "q", "answer_index": pos, "options": list(map(str, range(size)))}
                s, k = prompt(row, 1)
                self.assertIn(f"{chr(65+k)}. {pos}\n", s)
                self.assertEqual((k+1) % size, pos)

    def test_downloader(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(fetch, "DATA", Path(folder)):
            p = Path(folder)/"a"
            p.write_bytes(b"fixed")
            row = ("a", "https://example.invalid/a", fetch.digest(p))
            self.assertEqual(fetch.fetch(row, True), 5)
            p.write_bytes(b"other")
            with self.assertRaises(ValueError):
                fetch.fetch(row, False)
            self.assertEqual(p.read_bytes(), b"other")
            with self.assertRaises(ValueError):
                fetch.fetch(("../outside", *row[1:]), False)
            p.unlink()
            with self.assertRaises(FileNotFoundError):
                fetch.fetch(row, True)


if __name__ == "__main__":
    main()
