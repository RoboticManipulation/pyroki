from . import collision as collision
from . import costs as costs
import os
if os.environ.get("PYROKI_ENABLE_VIEWER", "0") == "1":
    from . import viewer as viewer
from ._robot import Robot as Robot

__version__ = "0.0.0"
