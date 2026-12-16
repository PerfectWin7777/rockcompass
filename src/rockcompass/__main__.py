"""Allow ``python -m rockcompass``."""

import sys

from .cli import main

sys.exit(main())
