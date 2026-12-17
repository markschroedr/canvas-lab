"""Run the bundled bridge until the user quits the menu bar app."""
import os
import shutil
import sys
import threading
from pathlib import Path

import AppKit
import server


class Menu(AppKit.NSObject):
    def openCanvas_(self, sender):
        url = f"http://{server.HOST}:{httpd.server_port}/core/canvas.html?project=default"
        AppKit.NSWorkspace.sharedWorkspace().openURL_(AppKit.NSURL.URLWithString_(url))

    def showProjects_(self, sender):
        AppKit.NSWorkspace.sharedWorkspace().openURL_(AppKit.NSURL.fileURLWithPath_(str(server.PROJECTS_DIR)))


if __name__ == "__main__":
    os.environ["PATH"] += f":/opt/homebrew/bin:/usr/local/bin:{Path.home()}/.local/bin"
    resources = Path(sys._MEIPASS) if getattr(sys, 'frozen', False) else server.ROOT
    server.ROOT = Path.home() / "Library/Application Support/Canvas Lab"
    server.PROJECTS_DIR = server.ROOT / "projects"
    if not server.PROJECTS_DIR.exists():
        shutil.copytree(resources / "projects", server.PROJECTS_DIR)
    shutil.copytree(resources / "core", server.ROOT / "core", dirs_exist_ok=True)

    app = AppKit.NSApplication.sharedApplication()
    app.setActivationPolicy_(AppKit.NSApplicationActivationPolicyAccessory)
    delegate = Menu.alloc().init()
    status = AppKit.NSStatusBar.systemStatusBar().statusItemWithLength_(AppKit.NSVariableStatusItemLength)
    status.button().setTitle_("Canvas Lab")
    menu = AppKit.NSMenu.alloc().init()
    menu.addItemWithTitle_action_keyEquivalent_("Open Canvas Lab", "openCanvas:", "").setTarget_(delegate)
    menu.addItemWithTitle_action_keyEquivalent_("Show Projects", "showProjects:", "").setTarget_(delegate)
    menu.addItemWithTitle_action_keyEquivalent_("Quit", "terminate:", "q")
    status.setMenu_(menu)
    with server.ThreadingHTTPServer((server.HOST, 0), server.BridgeHandler) as httpd:
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        delegate.openCanvas_(None)
        app.run()
        httpd.shutdown()
