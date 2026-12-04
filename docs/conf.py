# Configuration file for the Sphinx documentation builder.

import os
import sys
from importlib.metadata import version as get_version

# Add the project root to the path
sys.path.insert(0, os.path.abspath('..'))

# Project information
project = 'geo-parameters'
copyright = '2024, Jan-Victor Björkqvist'
author = 'Jan-Victor Björkqvist'
release = get_version('geo-parameters')

# General configuration
extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode',
    'sphinx.ext.intersphinx',
]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# HTML output options
html_theme = 'pydata_sphinx_theme'
html_static_path = ['_static']
html_logo = None
html_favicon = None

# Theme options for pydata_sphinx_theme
html_theme_options = {
    "github_url": "https://github.com/bjorkqvi/geo-parameters",
    "twitter_url": "https://twitter.com/",
    "search_bar_text": "Search...",
    "navigation_with_keys": True,
    "navbar_start": ["navbar-logo"],
    "navbar_center": ["navbar-nav"],
    "navbar_end": ["navbar-icon-links"],
    "secondary_sidebar_items": ["page-toc"],
    "footer_start": ["copyright"],
    "footer_end": ["sphinx-version"],
}

# Napoleon settings for Google-style docstrings
napoleon_google_docstring = True
napoleon_numpy_docstring = False
napoleon_include_init_with_doc = False
napoleon_include_private_with_doc = False
napoleon_include_special_with_doc = True
napoleon_use_admonition_for_examples = True
napoleon_use_admonition_for_notes = True
napoleon_use_admonition_for_references = False
napoleon_use_ivar = False
napoleon_use_param = True
napoleon_use_rtype = True
napoleon_preprocess_types = False
napoleon_type_aliases = None
napoleon_attr_annotations = True

# Intersphinx mapping
intersphinx_mapping = {
    'python': ('https://docs.python.org/3', None),
    'xarray': ('https://xarray.dev/', None),
    'numpy': ('https://numpy.org/doc/stable/', None),
}

# Source file encoding
source_encoding = 'utf-8'

# Default role
default_role = 'py:obj'

# Autodoc options
autodoc_default_options = {
    'members': True,
    'member-order': 'bysource',
    'special-members': '__init__',
    'undoc-members': False,
    'show-inheritance': True,
}

# MathJax
mathjax_path = 'https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js'

# Language
language = 'en'

# Locale dirs
locale_dirs = ['locale/']
