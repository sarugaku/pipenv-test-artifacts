# pipenv-test-artifacts

Offline package artifacts for Pipenv's integration tests. Pipenv pins this
repository as its `tests/pypi` submodule and builds a Simple API index from
the package directories.

Place new distributions under their normalized PyPI project name and add a
matching `<filename>.sha256` file containing the SHA-256 digest published by
PyPI. Prefer platform-independent wheels for the default installation cases.
Keep older releases and source archives when tests pin their versions, build
them from source, or check their exact hashes.

For example, download a specific wheel into the `tablib` directory with

```sh
python -m pip download --index-url https://pypi.org/simple --only-binary=:all: \
  --no-deps --dest tablib tablib==3.10.0
```

After adding its checksum, verify the package directories with Python 3.11
or later.

```sh
python check_hashes.py
```

The separate `fixtures/` directory contains source trees and archives that
tests address directly.
