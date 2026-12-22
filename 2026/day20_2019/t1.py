from collections import defaultdict, deque
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from unittest import case
from xmlrpc.client import MAXINT
from point import Point, midpoint

current_dir = Path.cwd()
sub_dir = current_dir / '2026/day20_2019'

filename = f'{sub_dir}/input'


