import itertools
import random
import unittest
from ternary_circle import separated_words

def exact(m,k,weights):
    V=[sum(c*p for c,p in zip(t,weights))%m for t in itertools.product((-1,0,1),repeat=len(weights))]
    return all(min((x-y)%m,(y-x)%m)>=k for i,x in enumerate(V) for y in V[:i])

class TestCircle(unittest.TestCase):
    def test_example(self):
        self.assertEqual(separated_words(100,2,2,[2,3,4,5,6,7,8]),(2,6))
    def test_edge(self):
        self.assertEqual(separated_words(3,1,0,[]),())
        self.assertIsNone(separated_words(3,2,1,[0,1,2]))
        with self.assertRaises(ValueError):separated_words(0,2,1,[1])
    def test_random(self):
        r=random.Random(1435)
        for _ in range(1400):
            m=r.randint(2,250); k=r.randint(1,8); d=r.randint(0,4)
            pool=[r.randrange(-300,300) for _ in range(r.randrange(40))]
            a=separated_words(m,k,d,pool)
            if a is not None:
                self.assertEqual(len(a),d)
                self.assertTrue(set(a)<={p%m for p in pool})
                self.assertTrue(exact(m,k,a))
if __name__=='__main__':
    unittest.main()
