PYTHON = python3
MAIN = pac-man.py
CONFIG = config.json
WHEEL = mazegenerator-2.1.0-py3-none-any.whl

.PHONY: all install run debug clean lint lint-strict package

all: run

install:
	$(PYTHON) -m pip install pygame flake8 mypy $(WHEEL)

run:
	$(PYTHON) $(MAIN) $(CONFIG)

debug:
	$(PYTHON) -m pdb $(MAIN) $(CONFIG)

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
	rm -rf .mypy_cache build dist

lint:
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy . --strict

package:
	$(PYTHON) -m pip install pyinstaller
	$(PYTHON) -m PyInstaller --noconfirm Pacman.spec
