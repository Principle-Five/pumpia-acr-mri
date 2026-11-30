# command line "python -m nuitka .\pumpia_acr_mri\scripts\run_large_acr_rpt_old.py"

# tk-inter is needed for tkinter to work with nuitka
# nuitka documentation suggests it is not explicitly needed/found automatically but this is wrong
# (possibly due to inclusion of matplotlib)

# nuitka-project: --enable-plugin=tk-inter
# nuitka-project: --mode=onefile
# nuitka-project: --onefile-windows-splash-screen-image=logo.png
# nuitka-project: --windows-icon-from-ico=logo.png
# nuitka-project: --include-data-files=logo.png=logo.png
# nuitka-project: --windows-console-mode=disable
# nuitka-project: --user-package-configuration-file=dicoms.nuitka-package.config.yml

# nuitka-project-set: MY_VERSION = __import__("pumpia_acr_mri").__version__
# nuitka-project: --file-version={MY_VERSION}
# nuitka-project: --product-name=PumpIA Old Large ACR Analysis
# nuitka-project: --file-description=PumpIA Old Large ACR Analysis v{MY_VERSION}
# nuitka-project: --company-name=Principle Five
# nuitka-project: --output-filename=PumpIA Old Large ACR Analysis v{MY_VERSION}

import tkinter as tk
import os
import tempfile
from pumpia_acr_mri.large_old.acr_mri_rpt_collection import LargeACRrptCollection


def run_large_acr():
    app = LargeACRrptCollection.get_app()
    if "NUITKA_ONEFILE_PARENT" in os.environ:
        icon = tk.PhotoImage("logo",
                             file=os.path.join(os.path.dirname(__file__),
                                               "logo.png"))  # need to recompile to check if this is whats breaking it, did naming fix?
        splash_filename = os.path.join(
            tempfile.gettempdir(),
            "onefile_%d_splash_feedback.tmp" % int(os.environ["NUITKA_ONEFILE_PARENT"]),
        )

        if os.path.exists(splash_filename):
            os.unlink(splash_filename)
    else:
        icon = tk.PhotoImage("logo", file="logo.png")
    app.iconphoto(True, icon)
    app.mainloop()


if __name__ == "__main__":
    run_large_acr()
