# Created and owned by Shoukhin.
import unittest
from tool import replay
def run(*events,threshold=2,cooldown=10):
    return replay(dict(failure_threshold=threshold,cooldown_seconds=cooldown,events=[dict(at=t,success=s) for t,s in events]))
class Tests(unittest.TestCase):
    def test_open(self):
        r=run((0,False),(1,False),(2,True));self.assertEqual(r["final_state"],"open");self.assertEqual(r["rejected_count"],1)
    def test_recover(self):
        r=run((0,False),(1,False),(11,True));self.assertTrue(r["events"][-1]["trial"]);self.assertEqual(r["final_state"],"closed")
    def test_trial_failure(self):
        r=run((0,False),(1,False),(11,False),(20,True),(21,True));self.assertEqual(r["events"][2]["open_until"],21);self.assertEqual(r["final_state"],"closed")
    def test_reset(self):self.assertEqual(run((0,False),(1,True),(2,False))["final_state"],"closed")
    def test_same_time(self):self.assertFalse(run((1,False),(1,True),threshold=1)["events"][1]["allowed"])
    def test_ignored(self):self.assertIsNone(run((0,False),(1,True),threshold=1)["events"][1]["outcome"])
    def test_empty(self):self.assertEqual(run()["final_state"],"closed")
    def test_invalid(self):
        for events in (((-1,True),),((1,True),(0,True)),((0,1),)):
            with self.assertRaises(ValueError):run(*events)
        with self.assertRaises(ValueError):run(threshold=0)
        with self.assertRaises(ValueError):run(cooldown=0)
