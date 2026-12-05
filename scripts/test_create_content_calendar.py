import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from create_content_calendar import load, make_page, valid_observation
class CalendarTests(unittest.TestCase):
    def test_independent_status(self):
        def put(root,p,data):
            f=root/p; f.parent.mkdir(parents=True,exist_ok=True)
            f.write_text(json.dumps(data))
        def row(code,id,stage='in_progress',**kw):
            return dict(productionCode=code,id=id,slug=id,title=id,stage=stage,**kw)
        def release(root,code,id,pub,archive=None):
            put(root,'publishing/'+code+'-release-page.json',dict(productionCode=code,ideaId=id,publication=pub,archiveEvidence=archive))
        with TemporaryDirectory() as d:
            p=Path(d)
            obs=dict(observedPublicUrl='https://www.youtube.com/shorts/lZL-rr5kbQw',observedOn='2026-12-05',timezone='Asia/Kolkata',evidence='Verified signed out on channel and Short.')
            report=dict(uploadConfirmedByOwner=True,reportedOn='2026-12-04',scheduledAt='2026-12-05',scheduleTime='19:00',scheduleTimezone='Asia/Kolkata')
            put(p,'content/registry.json',dict(items=[row('BM-016','ID-031'),row('BM-017','ID-046'),row('BM-018','ID-047','published',publishedAt='2026-12-04',youtubeUrl=obs['observedPublicUrl']),row('BM-019','ID-048'),row('BM-020','ID-049')]))
            put(p,'publishing/queue.json',dict(slugs=['ID-031','ID-046','ID-047','ID-048','ID-049']))
            release(p,'BM-016','ID-031',dict(ownerReport=report,publicVisibilityObservation=obs),dict(status='exact_final_source_pending'))
            release(p,'BM-017','ID-046',dict(ownerReport=report))
            release(p,'BM-018','ID-047',dict(publicVisibilityObservation=obs))
            release(p,'BM-019','WRONG-ID',dict(publicVisibilityObservation=obs))
            release(p,'BM-020','ID-049',dict(publicVisibilityObservation=dict(obs,observedPublicUrl='https://notyoutube.example/shorts/lZL-rr5kbQw')))
            got=load(p)
            self.assertEqual([r['status'] for r in got],['observed','scheduled','published','active','active'])
            self.assertIsNone(got[0]['publishedAt']);self.assertIsNone(got[0]['scheduledAt'])
            self.assertIsNone(got[0]['queuePosition']);self.assertEqual(got[1]['scheduleTime'],'19:00')
            h=make_page(got,'2026-12-05');self.assertIn('Verified live on: 2026-12-05',h);self.assertIn('Archive: Editable source',h)
            events=json.loads(h.split('const events=',1)[1].split(';const asof',1)[0])
            self.assertEqual(events['2026-12-05'],[dict(kind='observed',id='BM-016'),dict(kind='scheduled',id='BM-017')])
            self.assertEqual(events['2026-12-04'],[dict(kind='published',id='BM-018')])
if __name__=='__main__':unittest.main()
