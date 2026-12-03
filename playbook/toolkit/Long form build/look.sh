#!/bin/zsh
# look.sh unit chunk outprefix
PY=__REPO__/.venv/bin/python
o=$($PY chunk.py $1 $2) || exit 1; echo "$o" | head -1
t=$(echo "$o" | tail -1); rm -rf .hyperframes/artifacts/snapshots
zsh snap.sh $3.jpg $t 4
