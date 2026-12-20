# Sparse List

A list-like container where most values are a default (usually `None`), stored sparsely for memory efficiency.

[![Build Status](https://github.com/johnsyweb/python_sparse_list/actions/workflows/python.yml/badge.svg)](https://github.com/johnsyweb/python_sparse_list/actions/workflows/python.yml)
[![PyPI version](https://img.shields.io/pypi/v/sparse_list.svg)](https://pypi.org/project/sparse-list/)
[![Documentation](https://readthedocs.org/projects/sparse-list/badge/?version=latest)](https://sparse-list.readthedocs.io/en/latest/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE.txt)

Inspired by the Stack Overflow post [Populating a sparse list with random 1's](https://stackoverflow.com/q/17522753/78845). When most entries share a default value, a normal `list` wastes memory; `SparseList` keeps a dictionary of only the non-default values while presenting a familiar list interface. See also [sparse array](https://en.wikipedia.org/wiki/Sparse_array).

## Getting started

```shell
pip install sparse_list
```

```python
from sparse_list import SparseList

sl = SparseList(10)
sl[5] = 1
print(sl)          # [None, None, None, None, None, 1, None, None, None, None]
print(sl.population())  # 1
```

## Help

- Documentation: [sparse-list.readthedocs.io](https://sparse-list.readthedocs.io/en/latest/)
- Questions and bugs: [GitHub Issues](https://github.com/johnsyweb/python_sparse_list/issues)

## Maintainers

Maintained by [Pete Johns (johnsyweb)](https://www.johnsy.com/about/). Contributions are welcome — see the [contributors graph](https://github.com/johnsyweb/python_sparse_list/graphs/contributors).

## Development status

Beta and maintained. The current release is on [PyPI](https://pypi.org/project/sparse-list/).

## Local development

This project uses [mise](https://mise.jdx.dev/) for the Python version and tasks. Install mise, then:

```shell
mise trust
mise run bootstrap
```

| Task | Description |
| --- | --- |
| `mise run bootstrap` | Install dependencies |
| `mise run test` | Run the test suite |
| `mise run lint` | Lint with flake8 |
| `mise run cibuild` | Lint and tests (mirrors CI) |
| `mise run docs` | Build the Sphinx docs locally |
| `mise run update` | Re-run bootstrap after pulling |

## Dependencies

Dependencies and GitHub Actions are updated by [Renovate](https://docs.renovatebot.com/) using the shared [johnsyweb/renovate-config](https://github.com/johnsyweb/renovate-config) preset, with access and the `require-ci-clean-build` branch ruleset managed in [johnsyweb/github-infra](https://github.com/johnsyweb/github-infra). The ruleset requires the `ci` job, which passes only when every supported Python version passes. The supported Python versions themselves are updated monthly by the `update-python-versions` workflow. See [ADR 0001](docs/adr/0001-renovate-for-dependency-updates.md).

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b my-new-feature`)
3. Commit your changes
4. Run `mise run cibuild`
5. Push and open a pull request

## Releasing

Releases publish to PyPI via GitHub Actions (`.github/workflows/python-upload.yml`) using PyPI Trusted Publishing (OIDC):

1. Update `version` in `setup.py` and merge to `main`
2. Create and publish a GitHub Release on `main` whose tag matches that version (for example `1.1.1`)
3. The Publish to PyPI workflow runs lint and tests, builds the sdist and wheel, verifies the tag, and publishes

Documentation builds automatically on [Read the Docs](https://sparse-list.readthedocs.io/en/latest/) from `.readthedocs.yaml` on each push to the linked GitHub repository.

## License

[MIT](LICENSE.txt)
