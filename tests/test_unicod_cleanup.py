import unittest
from src.unicode_cleanup import Ucode


class TestUnicodeCleanup(unittest.TestCase):

    def test_text_cleanup(self):

        text = ('It shall download a single, binary IOS software installer Straumann-SIRIOS-&lt;version>.exe '
                'into the C:\\ProgramData\\Straumann\\SIRIOS\\Update folder and start IOS software installation'
                ' with Welcome dialog\n\n\nThe IOS software installation dialog shall be available in English.'
                '\nProduct name shall be displayed as Straumann SIRIOS\nshall be used for product icon')

        t = Ucode.clean_text(text)
        print(t)
