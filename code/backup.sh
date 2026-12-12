#!/usr/bin/env bash
# Archive a folder with a timestamp and keep only the newest copies.
# Usage: backup.sh <folder> <destination> [copies to keep, default 7]
set -euo pipefail

[ $# -ge 2 ] || { echo "usage: $0 <folder> <destination> [keep]" >&2; exit 2; }
keep=${3:-7}
[[ $keep =~ ^[1-9][0-9]*$ ]] || { echo "keep must be 1 or more" >&2; exit 2; }
source_dir=$(cd "$1" && pwd -P)
mkdir -p "$2"
dest=$(cd "$2" && pwd -P)
case "$dest/" in
  "${source_dir%/}/"*) echo "destination must be outside the folder being saved" >&2; exit 2 ;;
esac

name=$(basename "$source_dir")
archive="$dest/$name-$(date +%Y%m%d-%H%M%S).tar.gz"
[ ! -e "$archive" ] || { echo "$archive already exists" >&2; exit 1; }
tar -czf "$archive.part" -C "$(dirname "$source_dir")" "$name"
mv "$archive.part" "$archive"

# Names sort by time, so the oldest come first.
copies=("$dest/$name"-????????-??????.tar.gz)
extra=$(( ${#copies[@]} - keep ))
for (( i = 0; i < extra; i++ )); do
  rm -- "${copies[$i]}"
done
echo "$archive"
