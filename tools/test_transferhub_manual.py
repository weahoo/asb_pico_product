"""Regression checks for the TransferHub customer guide and QR label."""
import unittest
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
GUIDE=(ROOT/'transferhub-guide.html').read_text(encoding='utf-8')
PRODUCT=(ROOT/'transferhub.html').read_text(encoding='utf-8')
CSS=(ROOT/'transferhub-manual.css').read_text(encoding='utf-8')

class TransferHubManualTest(unittest.TestCase):
    def test_required_chapters_and_local_addresses(self):
        for section in ['overview','setup','phone-to-pc','pc-to-phone','peer','settings','resume','compat','trouble','support','qr']:
            self.assertIn('id="'+section+'"',GUIDE)
        for value in ['http://192.168.77.1/send','http://192.168.77.1/peer','transferhub']:
            self.assertIn(value,GUIDE)

    def test_current_documented_limits_and_resume(self):
        for value in ['128 MiB','4 GiB','10 分钟','HTTP Range','WebRTC','极速（默认）']:
            self.assertIn(value,GUIDE)

    def test_two_languages_and_searchable_faq(self):
        self.assertIn('data-lang="zh"',GUIDE)
        self.assertIn('data-lang="en"',GUIDE)
        self.assertIn('transfer/FlexHub-Offline.zip',GUIDE)
        self.assertIn('class="faq-search"',GUIDE)
        self.assertIn('transferhub-manual.js',GUIDE)

    def test_green_transferhub_theme_not_flexhub_orange(self):
        self.assertIn('--green:#3d713f',CSS)
        self.assertNotRegex(CSS,re.compile(r'#c65517|#ff6a1a|--orange',re.I))
        self.assertIn('transferhub-manual.css',GUIDE)

    def test_print_qr_is_linked_from_product_and_manual(self):
        self.assertTrue((ROOT/'assets/transferhub-guide-qr.png').is_file())
        self.assertTrue((ROOT/'assets/transferhub-guide-qr.svg').is_file())
        self.assertIn('assets/transferhub-guide-qr.png',PRODUCT)
        self.assertIn('assets/transferhub-guide-qr.png',GUIDE)
        self.assertIn('BV1yf17zRE2V',PRODUCT)
        self.assertEqual(PRODUCT.count('class="section transfer-guide-qr"'),7)

if __name__=='__main__':
    unittest.main()
