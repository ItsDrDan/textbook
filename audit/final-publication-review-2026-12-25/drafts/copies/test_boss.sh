#!/bin/bash
# bash test_boss.sh <folder with the patched copies>
N=~/.local/node/bin/node; W="/Users/dan/Desktop/Study Games/CHEM3B-FINAL-PUBLICATION-AUDIT-2026-12-25"
F=tools/fixes/2026-12-25-3b-book-audit.json; cp finalboss_fixes.json "$1/finalexam/$F" || exit 1
cd "$1/finalexam" || exit 1
$N tools/apply_fixes.js $F --dry | tail -6 && $N tools/apply_fixes.js $F | tail -4; git status --short; git diff --stat | cat
( $N tools/validate_bank.js 2>&1 | tail -8 ) & ( $N tools/check-fbx-a11y.js "$W" 2>&1 | tail -6 ) & wait
