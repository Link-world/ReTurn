import json
from pathlib import Path
import tempfile
import unittest
from return_eval.common import check_media, sha256_file

class IntegrityTests(unittest.TestCase):
    def test_same_size_corruption_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/'data/media').mkdir(parents=True)
            media=root/'data/media/test.wav';media.write_bytes(b'abcd')
            (root/'data/media_checksums.json').write_text(json.dumps({'data/media/test.wav':sha256_file(media)}))
            rows=[{'messages':[{'content':[{'type':'audio','audio':'data/media/test.wav'}]}]}]
            check_media(root,rows)
            media.write_bytes(b'abce')
            with self.assertRaisesRegex(ValueError,'SHA256'):check_media(root,rows)

if __name__=='__main__':unittest.main()
