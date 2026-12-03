#!/bin/zsh
# zsh start.sh 04 [folder]   -> makes [folder]/Ep04 with the build code in place. Never overwrites an existing build.
# [folder] can also be set as WIB_HOME. WIB_REPO is where this pipeline repo is cloned (default ~/Projects/wib-podcast-building-pipeline).
set -e
N=${1:?episode number, e.g. 04}; T=${0:A:h}; UP=${0:A:h:h:h}; REPO=${WIB_REPO:-$HOME/Projects/wib-podcast-building-pipeline}
if [[ -f "$UP/wib/episode.py" ]]; then   # running from the repo itself: episodes must live outside it
  REPO=${WIB_REPO:-$UP}; BASE=${2:-${WIB_HOME:?give the folder for your episodes, e.g. zsh start.sh 04 ~/Documents/Podcast}}
else BASE=${2:-${WIB_HOME:-$UP}}; fi
mkdir -p "$BASE"; BASE=${BASE:A}; REPO=${REPO:A}; E="$BASE/Ep$N"
[[ "$REPO" == *" "* ]] && { echo "Clone the repo to a path without spaces: $REPO"; exit 1; }
[[ "$BASE/" == "$REPO/"* ]] && { echo "Choose a folder outside the repo, so recordings never reach git"; exit 1; }
[[ -e "$E/Long form build" || -e "$E/shared" || -e "$E/Reels/teaser" || -e "$E/Reels/explainer" ]] && { echo "Ep$N already has a build, nothing changed"; exit 1; }
mkdir -p "$E/Raw recordings" "$E/Reels" "$E/YouTube upload"
cp -R "$T/Long form build" "$T/shared" "$E/"; cp -R "$T/Reels/teaser" "$T/Reels/explainer" "$E/Reels/"
for d in "$E/Long form build" "$E/Reels/teaser" "$E/Reels/explainer"; do
  mkdir -p "$d/assets" "$d/renders"; cp -R "$T/shared/brand" "$T/shared/fonts" "$d/assets/"; done
mkdir -p "$E/Long form build/pieces/old" "$E/Long form build/work"
grep -rlE '__EPID__|__EP__|__BASE__|__REPO__' "$E/Long form build" "$E/Reels/teaser" "$E/Reels/explainer" | while read -r f; do
  sed -i '' "s#__EPID__#wib-0$N#g; s#__EP__#Ep$N#g; s#__BASE__#$BASE#g; s#__REPO__#$REPO#g" "$f"; done
swiftc -O "$E/shared/seg.swift" -o "$E/shared/seg"
echo "Ready: $E"
