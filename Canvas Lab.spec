import os

template = "projects/default"
files = [("core/canvas.html", "core")]
for name in ["canvas.jsx", "AGENTS.md", "DESIGN.md", "components/.gitkeep", "chats/.gitkeep"]:
    path = f"{template}/{name}"
    files.append((path, os.path.dirname(path)))

a = Analysis(["bridge/macos.py"], datas=files)
exe = EXE(PYZ(a.pure), a.scripts, [], exclude_binaries=True, name="Canvas Lab",
          console=False, codesign_identity=os.environ.get("DEVELOPER_ID_APPLICATION"))
coll = COLLECT(exe, a.binaries, a.datas, name="Canvas Lab")
app = BUNDLE(coll, name="Canvas Lab.app", bundle_identifier="com.markschroedr.canvas-lab",
             version="0.1.1", info_plist={"CFBundleVersion": "0.1.1", "LSUIElement": True})
