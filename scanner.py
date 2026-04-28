import os
import subprocess
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Command:
    name: str
    path: Path
    description: str = ""
