import unittest
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from spatial_layout import inspect_layout,require_layout

def elements(bounds):
    groups=['kicker','headline','headline','hero','result','result','result']
    return [{'id':str(i),'band':group,'bounds':[72,a,1008,b]} for i,((a,b),group) in enumerate(zip(bounds,groups))]

V1=elements([(310,341),(404,487),(515,592),(714,1175),(1210,1375),(1440,1483),(1520,1558)])
V2=elements([(310,341),(404,487),(515,592),(674,1135),(1235,1400),(1474,1517),(1571,1609)])

class SpatialTests(unittest.TestCase):
    def test_actual_crowded_v1(self):
        report=inspect_layout(V1,[296,1616],context='BM-012 thumbnail V1')
        self.assertIn('compressed-band:hero:result',report['unresolved'])
        with self.assertRaises(ValueError):require_layout(V1,[296,1616],context='V1')
    def test_rebalanced_v2(self):
        self.assertTrue(require_layout(V2,[296,1616],context='V2')['passed'])
    def test_video_settled_state(self):
        e=elements([(275,306),(366,449),(477,554),(635,1096),(1196,1361),(1410,1453),(1480,1518)])
        self.assertTrue(require_layout(e,[251,1530],context='synthetic video settled-state fixture')['passed'])
    def test_overlap_and_outside_lane_block(self):
        e=elements([(290,341),(404,487),(515,592),(674,1245),(1235,1400),(1474,1517),(1571,1619)])
        self.assertFalse(inspect_layout(e,[296,1616],context='invalid')['passed'])
    def test_specific_exception(self):
        r=inspect_layout(V1,[296,1616],context='exception fixture',exceptions={'compressed-band:hero:result':'Fixture: metric is an intentionally integrated annotation to the adjoining figure, not separate editorial text.'})
        self.assertTrue(r['passed'])
    def test_blank_or_unrelated_exception_rejected(self):
        for exceptions in [{'compressed-band:hero:result':'OK'},{'unrelated':'This justification does not correspond to a flag.'}]:
            with self.assertRaises(ValueError): inspect_layout(V1,[296,1616],context='fixture',exceptions=exceptions)
    def test_missing_evidence_blocks(self):
        with self.assertRaises(ValueError):inspect_layout([],[296,1616],context='fixture')
    def test_grouping_and_reserved_margins(self):
        r=inspect_layout(V2,[296,1616],context='V2');self.assertEqual(r['outerSlackPx']['bottom'],7);self.assertTrue(r['elementGapsPx'][1]['withinBand'])

if __name__=='__main__':unittest.main()
