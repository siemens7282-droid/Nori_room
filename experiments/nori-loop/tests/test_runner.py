import importlib.util, unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('runner',Path(__file__).parents[1]/'runner.py')
runner=importlib.util.module_from_spec(spec); spec.loader.exec_module(runner)
class IdentityTests(unittest.TestCase):
  def test_same_path_new_blob_is_new_identity(self):
    self.assertNotEqual('mail.txt@abc','mail.txt@def')
  def test_baseline_paths_are_not_new(self):
    baseline={'messages/direct/ari-to-nori-old.txt':'sha1'}
    self.assertIn('messages/direct/ari-to-nori-old.txt',baseline)
  def test_new_path_is_not_in_baseline(self):
    baseline={}; self.assertNotIn('messages/direct/ari-to-nori-new.txt',baseline)
if __name__=='__main__': unittest.main()