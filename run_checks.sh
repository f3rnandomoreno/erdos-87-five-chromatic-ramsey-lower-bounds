#!/bin/bash
# Reproduces the computations of the paper and compares them with the expected logs in logs/.
# Requirements: python3 (>= 3.8, standard library only). Optional: a C compiler (cc) for the
# enumeration of critical graphs on <= 8 vertices, the Paley scan, the circulant search behind
# the table of Section 5 and the referee's enumeration. Output goes to out/. About 30 s.
# FULL=1 runs the Paley scan up to 150000 instead of 1000.
set -u
cd "$(dirname "$0")"
NICE="nice -n 15"
PY=${PY:-python3}
CC=${CC:-cc}
mkdir -p out && rm -f out/*.log out/*.err
T0=$SECONDS
step() { local name=$1; shift; local t0=$SECONDS; echo "== $name"; "$@" > "out/$name.log" 2> "out/$name.err"; tail -n 1 "out/$name.log" | sed 's/^/   /'; echo "   ($((SECONDS-t0)) s)"; }

step critical          $NICE $PY code/critical.py data
step certificates      $NICE $PY code/certificates.py witnesses
step paley_w6_py       $NICE $PY code/paley_w6.py 6400 78125
if command -v "$CC" >/dev/null 2>&1 && $CC -O2 -o out/circ_apex code/circ_apex.c 2>/dev/null \
   && $CC -O2 -o out/crit_enum code/crit_enum.c && $CC -O2 -o out/paley_w6 code/paley_w6.c \
   && $CC -O2 -o out/referee_crit referee/crit.c 2>/dev/null; then
  step crit_enum_k5    $NICE out/crit_enum 5 8 'GQjRv{' 'GEnbv{'
  step crit_enum_k4    $NICE out/crit_enum 4 7 'FQjRo' 'FEnbo'
  step crit_enum_k4_6  $NICE out/crit_enum 4 6 'EUZw'
  if [ "${FULL:-0}" = 1 ]; then step paley_w6_150000 $NICE out/paley_w6 150000
  else                          step paley_w6_1000   $NICE out/paley_w6 1000; fi
  # X = W6 (so K1 v X = K2 v C5), X = Moser spindle (H8a), X = X12 (H8b)
  step circ_K2vC5      $NICE out/circ_apex 'EUZw'  25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40
  step circ_H8a        $NICE out/circ_apex 'FQjRo' 26 27 28 29 30 31 32 33 34 35 36
  step circ_H8b        $NICE out/circ_apex 'FEnbo' 29 30 31 32 33 34 35 36
  step referee_crit8_5 $NICE out/referee_crit 8 5
else
  echo "== no C compiler: the C programs were skipped"
fi

echo "== comparison with the expected logs in logs/"
status=0
for f in out/*.log; do
  b=$(basename "$f")
  exp="logs/$b"
  [ "$b" = referee_crit8_5.log ] && exp=referee/logs/crit8_5.txt
  if [ -f "$exp" ]; then
    if diff -q "$f" "$exp" >/dev/null; then echo "   $b: identical"; else echo "   $b: DIFFERS"; status=1; fi
  else
    echo "   $b: no expected log"; status=1
  fi
done
grep -q "^ALL OK$" out/critical.log || status=1
grep -q "^ALL CERTIFICATES VERIFIED$" out/certificates.log || status=1
grep -q "W6-free Paley graphs: \[5, 9, 13\]$" out/paley_w6_py.log || status=1
echo "total time: $((SECONDS-T0)) s"
[ $status -eq 0 ] && echo "ALL CHECKS PASSED" || echo "SOME CHECKS FAILED"
exit $status
