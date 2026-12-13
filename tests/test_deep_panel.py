import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(os.environ.get('ACADEMIC_WRITER_SKILL_DIR',Path(__file__).resolve().parents[1]/'skills/academic-writer'))/'scripts'))
from test_reading_map import article
from reading_map import assignments
from deep_session import preflight_eof,route,DeepSessions
from review_reader import prose_notes
from deep_panel import linked, link_summary, coverage_report, make_round, reading, review_data, collect, finish


def response():
    return dict(summary='A specific contrast.', draft='Consider two streets. Our method tracks motion in rain.',
                judgments={'U1_1':dict(action='KEEP',why='A concrete opening.'),
                           'U1_2':dict(action='POLISH',why='An aside interrupts the result.',page=1,
                                       quote='Our method tracks motion',title='Integrate condition',
                                       suggest='State the condition directly.',replacement='Our method tracks motion in rain.')})


class DeepPanel(unittest.TestCase):
    def setUp(self):
        self.pages,plan=article()
        self.jobs=assignments(self.pages,plan)
        self.job=self.jobs['W1']
        self.initial={'R0':dict(session='r',text='Private first impression'),
                      'W0':dict(session='w',text='Follow the inventory.')}

    def test_no_cross_contamination(self):
        b=reading('W1',self.job,self.pages,self.initial,'Chinese')
        self.assertEqual(b['own_first_reading'],self.initial['W0']['text'])
        self.assertNotIn('Private first impression',str(b))
        self.assertIn('parenthesis',str(b['units']))
        self.assertIn('parentheses',b['style'])
        self.assertEqual(route('W1_repair'),route('W1'))

    def test_no_silent_omissions(self):
        for key in ('draft','U1_2','replacement','why','page'):
            x=response()
            if key=='draft': del x[key]
            elif key=='U1_2': del x['judgments'][key]
            elif key=='page': x['judgments']['U1_2'][key]=2
            else: del x['judgments']['U1_2'][key]
            with self.subTest(key=key),self.assertRaises((KeyError,ValueError)):
                review_data('W1',self.job,json.dumps(x))

    def test_wrong_sentence_on_same_page(self):
        x=response()
        x['judgments']['U1_2']['quote']='Consider two streets.'
        with self.assertRaisesRegex(ValueError,'does not belong'):
            review_data('W1',self.job,json.dumps(x))

    def test_repair_and_duplicate_session(self):
        replies=[dict(text='{}',session='i'),dict(text=json.dumps(response()),session='j')]
        with patch('deep_panel.dispatch',side_effect=replies) as d:
            r=collect(None,None,'W1',self.job,{},lambda t:review_data('W1',self.job,t))
            self.assertEqual(d.call_count,2)
        self.assertEqual(r['sessions'],['i','j'])
        args=(dict(source='sha',language='zh',version='0.8.1'),self.pages,self.initial,
              {'W1':self.job},{'W1':r})
        record=make_round(*args)
        self.assertEqual(len(record['coverage']),2)
        self.assertEqual(record['comments'][0]['id'],'W1-01')
        self.assertEqual(len(record['comments']),1)
        for uid,unit in record['coverage'].items():
            self.assertEqual(unit['decision']['action']=='KEEP',
                             coverage_report(record)['units'][uid]['comment'] is None)
        record['abstract']='<candidate>'
        fragment=''.join(prose_notes(record))
        self.assertIn('&lt;candidate&gt;',fragment)
        self.assertIn('U1_1 · KEEP',fragment)
        self.assertIn('U1_2 · POLISH',fragment)
        with self.assertRaises(ValueError):
            coverage_report(dict(record,comments=[]))
        r['sessions'][0]='r'
        with self.assertRaises(ValueError):make_round(*args)

    def test_chair_rereads_paper_and_rejects_changed_summary(self):
        record=dict(language='zh',first='skim',reviews=[],comments=[],abstract='example',sessions=['x'])
        def mock(run,k,brief):
            if k=='C2':
                self.assertEqual(brief['paper'],self.pages)
                self.assertEqual(brief['synthesis'],'memo1')
            return dict(session=k,text='memo'+k[-1])
        with tempfile.TemporaryDirectory() as tmp,patch('deep_panel.dispatch',side_effect=mock):
            run=DeepSessions(tmp,authorized=True)
            finish(run,record,'memo0',self.pages)
            (Path(tmp)/'summary.md').write_text('changed')
            with self.assertRaises(ValueError):finish(run,record,'memo0',self.pages)

    def test_missing_chair_ids_and_unknown_references(self):
        record=dict(language='zh',comments=[dict(id='A1-02',kind='change',page=1,title='Scope')])
        self.assertFalse(linked(record,'No IDs'))
        self.assertFalse(linked(record,'A1-02, W1-90'))
        self.assertTrue(linked(record,'合并 A1-02。'))
        with patch('deep_panel.dispatch',return_value=dict(session='fix',text='A1-02')) as d:
            self.assertEqual(link_summary(None,record,'missing',self.pages)['session'],'fix')
            self.assertEqual(d.call_args.args[1],'C2_repair')
            self.assertIn('A1-02',d.call_args.args[2]['index'])
            d.return_value['text']='A1-12'
            with self.assertRaises(ValueError):
                link_summary(None,record,'missing',self.pages)

    def test_only_retry_confirmed_zero_turn(self):
        x=dict(event='result',result=dict(conversation_id='',status='ERROR',num_turns=0,
                                        error='Eligibility check failed: EOF'))
        self.assertTrue(preflight_eof(json.dumps(x)))
        for k,v in [('num_turns',1),('conversation_id','partial'),('status','SUCCESS'),('error','denied')]:
            self.assertFalse(preflight_eof(json.dumps(dict(x,result=dict(x['result'],**{k:v})))))
