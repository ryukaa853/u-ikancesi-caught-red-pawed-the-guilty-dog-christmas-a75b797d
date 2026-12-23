#!/usr/bin/env python3
"""Emit the entry picture for "Caught Red-Pawed: The Guilty Dog
Christmas Picture Contest" on make.fun.

The bundled illustration shows a chubby golden dog sitting upright at
the head of a wrecked Christmas dinner table, Santa hat crooked and a
gravy-stained napkin tucked in as a bib. One paw is raised in a
"who, me?" surrender while the other still grips a fork; its wide
sideways glance and forced angelic grin clash with the gravy and
cranberry sauce smeared over its muzzle, the drumstick bone in its
bib, the hollowed-out turkey, toppled glasses, spilled gravy and the
trail of gravy paw prints across the tablecloth.

Deterministic and offline: copies the bundled 1024x1024 JPEG (well
under the 1 MiB gate) to $MAKEFUN_OUTPUT_DIR/entry.png, defaulting to
/output.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "guilty_dog.jpg")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
