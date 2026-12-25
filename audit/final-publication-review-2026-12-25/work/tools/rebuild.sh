#!/bin/bash
# NOTE: the batch was published 2026-12-25 and pages/live now holds the corrected text. Check out commit 2882961 before running this again.
# Rebuild every derived audit file from the findings, second checks and lead rulings.
# Run from the repository root of the audit branch.
set -e
T=audit/final-publication-review-2026-12-25/work/tools
python3 $T/lead_extra.py
python3 $T/merge.py > /dev/null
python3 $T/candidates.py > /dev/null
python3 $T/build_corrections.py -v
python3 $T/trace_answers.py > /tmp/claude-501/trace.out
# these three only read what the build wrote, so they run side by side
python3 $T/regress.py > /tmp/claude-501/regress.out 2>&1 & R=$!
python3 $T/consistency.py > /tmp/claude-501/consistency.out 2>&1 & C=$!
python3 $T/build_ledgers.py > /tmp/claude-501/ledgers.out 2>&1 & L=$!
rc=0
wait $R || rc=1
wait $C || rc=1
wait $L || rc=1
python3 $T/write_reports.py || rc=1
echo "== regress"; tail -40 /tmp/claude-501/regress.out
echo "== consistency"; cut -c1-300 /tmp/claude-501/consistency.out
echo "== ledgers"; tail -8 /tmp/claude-501/ledgers.out
exit $rc
