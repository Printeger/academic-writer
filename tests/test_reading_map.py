import os
from pathlib import Path
import sys
import unittest

SKILL = Path(os.getenv("ACADEMIC_WRITER_SKILL_DIR",Path(__file__).resolve().parents[1]/"skills/academic-writer"))
sys.path.insert(0,str(SKILL/"scripts"))
from reading_map import propose, paragraphs, assignments
from deep_session import route
from routing import request


def article():
    pages = {1:"Abstract—Consider two streets. Our method tracks motion (even at night; in rain).\n"
                "Index Terms—Robotics\nI. INTRODUCTION\nOne paragraph.\nAnother.\nII. RELATED WORK\nPrior work.",
             2:"III. METHOD\nA model.\nIV. EXPERIMENTS\nA table.\nV. CONCLUSION\nAn insight.\nREFERENCES"}
    plan = propose(pages)
    plan.update(breaks=['1:5'],methods=[['model',[2]]],experiments=[['test',[2]]],visuals=[['table',[1,2]]])
    return pages,plan


class MapTest(unittest.TestCase):
    def test_shared_page_and_long_chapter(self):
        pages,plan = article()
        groups = paragraphs(pages,plan)
        self.assertEqual(len(groups['abstract']),2)
        self.assertIn('semicolon',groups['abstract'][1]['signals'])
        self.assertNotIn('Index Terms',str(groups['abstract']))
        self.assertNotIn('Another',str(groups['related']))
        self.assertNotIn('REFERENCES',str(groups['conclusion']))
        tasks = assignments(pages,dict(plan,chunk=1))
        self.assertIn('W201',tasks)
        self.assertEqual(tasks['W201']['units'][0]['text'],'Another.')
        for role in 'WAL':
            self.assertTrue(all(role+str(n) in tasks for n in range(1,7)))

    def test_invalid_or_missing_boundary_and_omitted_page(self):
        pages,plan=article()
        for bad in (dict(end='1:2'),dict(abstract_end='1:6'),dict(breaks=['2:1']),
                    dict(methods=[['model',[1]]]),dict(experiments=[]),dict(visuals=[['table',[2]]]),
                    dict(starts=dict(plan['starts'],intro=None))):
            with self.subTest(bad=bad),self.assertRaises(ValueError):
                assignments(pages,dict(plan,**bad))

    def test_abbreviation_overrides_preserve_source(self):
        pages,plan=article()
        pages[1]=pages[1].replace('Consider','See Fig. A and consider')
        plan['abstract_sentences']=['See Fig. A and consider two streets.',
                                    'Our method tracks motion (even at night; in rain).']
        self.assertEqual(len(paragraphs(pages,plan)['abstract']),2)
        plan['abstract_sentences'].pop()
        with self.assertRaises(ValueError):
            paragraphs(pages,plan)

    def test_review_effort_does_not_change_regular_writer(self):
        for key,effort in [('W1','xhigh'),('W0','high'),('W401','high')]:
            role,mode,model=route(key)
            self.assertEqual(request(role,mode,model,'test')['effort'],effort)
        self.assertEqual(request(role,'main',None,'test')['effort'],'medium')
        with self.assertRaises(ValueError):
            request(role,'abstract','gemini-4-neon-high','test')
