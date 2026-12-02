import unittest
from app import replay, commentary

class MatchTests(unittest.TestCase):
    def test_illegal_balls_and_duplicate(self):
        events = [{'id':'1','kind':'delivery','runs':4},
                  {'id':'2','kind':'wide','runs':1},
                  {'id':'2','kind':'wide','runs':1},
                  {'id':'3','kind':'no_ball','runs':1},
                  {'id':'4','kind':'delivery','runs':0,'wicket':True}]
        state = replay(events)[-1]
        self.assertEqual((state['total'],state['wickets'],state['overs']),(6,1,'0.2'))
        self.assertIn('विकेट',commentary(state,'hi'))
    def test_over_rollover(self):
        state = replay([{'id':str(i),'kind':'delivery','runs':1} for i in range(6)])[-1]
        self.assertEqual(state['overs'],'1.0')
    def test_negative_runs(self):
        with self.assertRaises(ValueError):
            replay([{'id':'bad','kind':'delivery','runs':-1}])
