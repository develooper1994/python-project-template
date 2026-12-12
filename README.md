# Python CLI template

A small MIT-licensed example that starts as both an importable library and a
command-line application. It has no runtime dependencies and does not need
credentials, a network connection, or a database to run. CI covers CPython
3.11, 3.12, 3.13, and 3.14; Windows and macOS run the same tests on Python 3.14.

## Start a project

Choose **Use this template → Create a new repository** on GitHub. Update the
distribution name in pyproject.toml, replace the src/python_cli_template
package and its references (including tests and the CI commands), and choose
a distinct console-script name. Keep example datasets small and local.
If the derived project changes its supported Python versions, update its
requires-python metadata, classifiers, Ruff target, mypy target, and CI matrix.

From the repository root, create and activate a Python virtual environment,
then run:

~~~bash
python -m pip install -r requirements-ci.txt
python -m pip install -e .
python-cli-template Ada
python -m python_cli_template --format json Ada
python -m pytest
python -m ruff check .
python -m ruff format --check .
python -m mypy
~~~

The importable API is `from python_cli_template import greet` and returns a
string. The command prints `Hello, Ada!` or `{"message": "Hello, Ada!"}`;
invalid input produces a usage error with exit status 2.

## Build and release

~~~bash
python -m build
python -m twine check --strict dist/*
~~~

CI inspects distributions and installs both the wheel and sdist in separate
temporary virtual environments, then invokes the packaged command outside the
checkout. The **Release** workflow can be run manually for a build-only
preview. It attaches the verified artifacts and never publishes a manual run.

PyPI publishing is disabled by default, requires no long-lived token, and is
only available when a matching stable tag such as `v1.2.3` is pushed on the
default branch history. For a derived project, create the GitHub environment
`pypi` (restrict deployment to release tags and require review where available),
configure [PyPI Trusted Publishing](https://docs.pypi.org/trusted-publishers/)
for your repository and workflow `release.yml` with that environment, then set
the repository variable `PUBLISH_PYPI=true`. Protect release tags against
rewrites. Neither registering a publisher nor enabling publication is needed
to use the template.

See [LICENSE](LICENSE) for reuse terms.
