import unittest
from project import measure

class Sizes(unittest.TestCase):
    def test_examples(self):
        for kind,a,b,res in [('bed',550,230,320),('bed',500,250,250),('wall',8,30,38),('room',2000,2260,-260),('room',2000,1120,880),('room',2300,2300,0)]:
            self.assertEqual(measure(kind,[a,b])[1],res)
    def test_invalid(self):
        for kind,values in [('bed',[230,230]),('bed',[200,230]),('wall',[-1,10]),('room',[0,1]),('room',[30]),('x',[1,1])]:
            self.assertRaises(ValueError,measure,kind,values)

if __name__=='__main__':
    unittest.main()
