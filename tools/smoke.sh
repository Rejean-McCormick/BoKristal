#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
export PYTHONPATH=.
mkdir -p /tmp/bokristal-demo
python -m bokristal.cli build examples/education/primary-plants.json /tmp/bokristal-demo/plants.bkz
python -m bokristal.cli build examples/science/molecules.json /tmp/bokristal-demo/chemistry.bkz
python -m bokristal.cli verify /tmp/bokristal-demo/plants.bkz
python -m bokristal.cli search /tmp/bokristal-demo/plants.bkz /tmp/bokristal-demo/chemistry.bkz --subject concept:photosynthesis
python -m pytest -q
