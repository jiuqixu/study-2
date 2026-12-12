import os, pathlib, unittest
import ezdxf, matplotlib
from fontTools.ttLib import TTFont

class StubTest(unittest.TestCase):
    def test_env_fonts(self):
        self.assertEqual(os.environ.get("CAD_TEXT_FONT"), "DejaVuSans.ttf")
        self.assertEqual(os.environ.get("CAD_CJK_FONT"), "wqy-microhei.ttc")

    def test_ezdxf_creates_dxf(self):
        doc = ezdxf.new("R2010", setup=True)
        doc.modelspace().add_line((0, 0), (100, 0))
        doc.saveas("out.dxf")
        self.assertGreater(pathlib.Path("out.dxf").stat().st_size, 0)

    def test_cjk_font_installed_by_apt(self):
        hits = list(pathlib.Path("/usr/share/fonts").rglob("wqy-microhei.ttc"))
        self.assertTrue(hits, "wqy-microhei.ttc not found; apt step failed?")
        with TTFont(str(hits[0]), fontNumber=0) as f:
            cmap = f.getBestCmap()
        self.assertIn(ord("汉"), cmap)

    def test_dejavu_has_no_cjk(self):
        p = pathlib.Path(matplotlib.get_data_path()) / "fonts" / "ttf" / "DejaVuSans.ttf"
        with TTFont(str(p)) as f:
            cmap = f.getBestCmap()
        self.assertNotIn(ord("汉"), cmap)
        self.assertIn(ord("W"), cmap)

if __name__ == "__main__":
    unittest.main()
