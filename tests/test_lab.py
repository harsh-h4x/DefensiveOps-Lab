import io,json,pathlib,tempfile,tarfile,unittest,zipfile
from prepare import read_binary,sha,ROOT
from run_lab import inventory,require

class LabTests(unittest.TestCase):
    def test_lock_pins(self):
        entries=json.loads((ROOT/'tool-lock.json').read_text())
        self.assertEqual(len(entries),6)
        self.assertEqual(len({x['name'] for x in entries}),6)
        for entry in entries:self.assertRegex(entry['sha256'],r'^[0-9a-f]{64}$')
    def test_fixture_inventory(self):
        result=inventory()
        self.assertEqual(result['noteghost-demo.bin'],'7948a9d2548fd6c61983c195e3ea0981c259ee98775584e5fb728744d64692e3')
        self.assertIn('release/SHA256SUMS',result)
    def test_extract_member_only(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/'fixture.tar.gz'
            b=b'\x7fELFsynthetic'
            with tarfile.open(p,'w:gz') as t:
                item=tarfile.TarInfo('example/configtally');item.size=len(b);t.addfile(item,io.BytesIO(b))
            self.assertEqual(read_binary(p,'configtally'),b)
    def test_non_elf_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/'test.zip'
            with zipfile.ZipFile(p,'w') as z:z.writestr('tool','not a binary')
            with self.assertRaises(ValueError):read_binary(p,'tool')
    def test_duplicate_member_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/'test.zip'
            with zipfile.ZipFile(p,'w') as z:
                z.writestr('a/tool',b'\x7fELFone');z.writestr('b/tool',b'\x7fELFtwo')
            with self.assertRaises(ValueError):read_binary(p,'tool')
    def test_symlink_sha_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/'file';p.write_text('synthetic');link=pathlib.Path(d)/'link';link.symlink_to(p)
            with self.assertRaises(ValueError):sha(link)
    def test_requirement_fails_explicitly(self):
        with self.assertRaises(RuntimeError):require(False,'unexpected result')
if __name__=='__main__':unittest.main()
