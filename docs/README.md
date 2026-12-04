# Building the Documentation

This directory contains the source files for the geo-parameters documentation.

## Online Documentation

The documentation is published on Read the Docs at: https://geo-parameters.readthedocs.io/

## Building Locally

To build the documentation locally, you need Sphinx and the pydata-sphinx-theme.

### Installation

```bash
pip install -r docs/requirements-docs.txt
```

### Building HTML

```bash
cd docs
make html
```

The built HTML will be in `docs/_build/html/`.

### Auto-building during Development

For live rebuilding as you edit:

```bash
sphinx-autobuild docs docs/_build/html
```

Then open http://localhost:8000 in your browser.

## Documentation Structure

The documentation is organized as follows:

- **index.rst** - Main landing page
- **getting_started.rst** - Quick start guide and basic usage
- **user_guide/** - Detailed guides on using geo-parameters:
  - **parameter_relationships.rst** - Working with parameter families and relationships
  - **parameter_attributes.rst** - Understanding parameter metadata
  - **xarray_integration.rst** - Integration with xarray datasets
  - **parameter_comparison.rst** - Comparing and checking parameters
  - **parameter_lookups.rst** - Finding and retrieving parameters
- **reference/** - API reference and parameter listings:
  - **modules.rst** - Overview of parameter modules
  - **modules/wave.rst** - Wave parameters
  - **modules/wind.rst** - Wind parameters
  - **modules/ocean.rst** - Ocean parameters
  - **modules/atm.rst** - Atmospheric parameters
  - **modules/grid.rst** - Grid parameters
  - **api_reference.rst** - Core function reference
- **examples.rst** - Practical usage examples
- **conf.py** - Sphinx configuration

## Writing Documentation

### Guidelines

- Use reStructuredText (.rst) format
- Follow the xarray documentation style
- Include examples for all major features
- Use Google-style docstrings in code
- Link between related sections

### Adding New Content

1. Create a new .rst file in the appropriate directory
2. Add it to the toctree in the parent index.rst
3. Use clear section headings with appropriate underlines
4. Include code examples where relevant
5. Cross-reference other sections

### Code Examples

Format code examples with the code-block directive:

```rst
.. code-block:: python

   import geo_parameters as gp
   param = gp.wave.Hs
   print(param.standard_name())
```

## Read the Docs Integration

This repository is configured for automatic documentation building with Read the Docs.

### Configuration Files

- **.readthedocs.yml** - Read the Docs build configuration
- **docs/requirements-docs.txt** - Python dependencies for building

### Automatic Builds

Documentation is automatically built and published when:
- Push to main branch
- Create a tagged release
- Push to other branches (preview builds)

## Troubleshooting

### Build Errors

If you encounter build errors:

1. Check that all .rst files are properly formatted
2. Verify all cross-references are correct
3. Run `make clean` to remove cached files
4. Check the Sphinx warnings in the build output

### Missing References

If Sphinx complains about missing references:

- Verify the target exists in the documentation
- Check the syntax of the reference (should be `:ref:\`target-name\```)
- Ensure the reference label is unique

## Contributing

When contributing to the documentation:

1. Follow the existing structure and style
2. Use clear, descriptive headings
3. Include practical examples
4. Update the index files if adding new sections
5. Test building locally before submitting

## Questions?

For documentation questions or suggestions, please open an issue on GitHub.
