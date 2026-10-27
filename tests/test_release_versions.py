"""Regression coverage for repaired-release and cached-output compatibility."""
import json
from pathlib import Path
import tempfile
import unittest
from return_eval.common import dataset_snapshot, release_reference, validate_dataset_contract


class ReleaseVersionTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        (self.root/'data/tasks').mkdir(parents=True)
        self.task={'task_id':'task-1','views':{'openqa':{'control_request_id':'c','history_request_id':'h'}},'media_bindings':{}}
        self.inputs=[{'request_id':k,'messages':[{'role':'user','content':[{'type':'text','text':'Which color?'}]}]} for k in ['c','h']]
        self.answers=[{'request_id':k,'interface':'openqa','gold':'red','aliases':[],'choices':[],'scoring_question':'Which color?'} for k in ['c','h']]
        self.write('tasks',[self.task]);self.write('inputs',self.inputs);self.write('answers',self.answers)
        (self.root/'release_manifest.json').write_text(json.dumps({'version':'return-full-v2'}))
        self.contract={'task_ids':['task-1'],'interfaces':['openqa'],'inputs':self.inputs,**dataset_snapshot(self.root,['task-1'],['c','h'])}

    def write(self,name,records):
        (self.root/f'data/tasks/{name}.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in records))

    def test_versioned_media_references(self):
        old=release_reference('return-full-v1')
        self.assertEqual(json.loads(old.read_text())['version'],'return-full-v1')
        pending=old.with_name('full_media_checksums_v2.json')
        if pending.exists():
            new=release_reference('return-full-v2')
            self.assertNotEqual(old,new)
            self.assertEqual(json.loads(new.read_text())['version'],'return-full-v2')
        else:
            with self.assertRaisesRegex(ValueError,'reference missing'):
                release_reference('return-full-v2')
        with self.assertRaisesRegex(ValueError,'Unsupported'):release_reference('unknown')

    def test_matching_contract_and_legacy_rejection(self):
        validate_dataset_contract(self.root,self.contract)
        legacy={k:v for k,v in self.contract.items() if not k.startswith('dataset_')}
        with self.assertRaisesRegex(ValueError,'release mismatch'):validate_dataset_contract(self.root,legacy)
        (self.root/'release_manifest.json').write_text(json.dumps({'version':'return-full-v1'}))
        with self.assertRaisesRegex(ValueError,'release mismatch'):validate_dataset_contract(self.root,self.contract)
        validate_dataset_contract(self.root,legacy)

    def test_changed_answer_same_id_rejected(self):
        self.answers[0]['gold']='blue';self.write('answers',self.answers)
        with self.assertRaisesRegex(ValueError,'scoring contract mismatch'):validate_dataset_contract(self.root,self.contract)

    def test_changed_input_same_id_rejected(self):
        changed=json.loads(json.dumps(self.inputs));changed[0]['messages'][0]['content'][0]['text']='Which object?'
        self.write('inputs',changed)
        with self.assertRaisesRegex(ValueError,'input contract mismatch'):validate_dataset_contract(self.root,self.contract)


if __name__=='__main__':unittest.main()
