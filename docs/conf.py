import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.abspath('..'))

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.viewcode',
]

templates_path = ['_templates']
exclude_patterns = ['_build']
source_suffix = '.rst'
master_doc = 'index'

project = 'Sparse List'
copyright = '2013–2026, Pete Johns'
author = 'Pete Johns'

setup_py = Path(__file__).resolve().parents[1] / 'setup.py'
release = re.search(r"version = '([^']+)'", setup_py.read_text()).group(1)
version = release

html_theme = 'sphinx_rtd_theme'
autodoc_member_order = 'bysource'
