import pathlib, sys
import ezdxf

out = pathlib.Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
doc = ezdxf.new("R2010", setup=True)
doc.modelspace().add_circle((0, 0), 30)
doc.saveas(out / "drawing.dxf")
(out / "drawing.png").write_bytes(b"stub-png")
print("example ok ->", out)
