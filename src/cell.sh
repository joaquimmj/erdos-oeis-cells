#!/usr/bin/env bash
# Decide one cell locally: is there a valid S ⊆ {1..n} of size v containing n? (sound iff v = a(n-1)+1)
# usage: src/cell.sh PROBLEM n v   (env: SOLVER=path/to/cadical, DRAT=path/to/drat-trim, OUT=dir)
# Prints one line: SAT (witness checked by verify.py) or UNSAT (drat-trim verdict), with sha256s and time.
set -u
P=$1 N=$2 V=$3
SOLVER=${SOLVER:-../tools/cadical/build/cadical} DRAT=${DRAT:-../tools/drat-trim/drat-trim}
D=${OUT:-cells}/$P-n$N-v$V; mkdir -p "$D"
python3 src/gen_cnf.py "$P" "$N" "$V" --contain-n > "$D/inst.cnf"
t0=$(date +%s)
X=""; [ "$(basename "$SOLVER")" = cadical ] && X="--modelalllits=true"  # cadical omits don't-care vars otherwise
"$SOLVER" -q $X "$D/inst.cnf" "$D/proof.drat" > "$D/solver.log"
t1=$(date +%s)
if grep -q '^s UNSATISFIABLE' "$D/solver.log"; then
  "$DRAT" "$D/inst.cnf" "$D/proof.drat" -t 100000 > "$D/drat.log"
  t2=$(date +%s)
  line=$(tr -d '\r' < "$D/drat.log" | grep '^s ')
  echo "UNSAT $P n=$N v=$V solve=$((t1-t0))s drat=$((t2-t1))s [$line] cnf=$(sha256sum < "$D/inst.cnf" | cut -c1-64) proof=$(sha256sum < "$D/proof.drat" | cut -c1-64)"
elif grep -q '^s SATISFIABLE' "$D/solver.log"; then
  grep '^v ' "$D/solver.log" | tr ' ' '\n' | awk -v n="$N" '$1+0>0 && $1+0<=n' > "$D/witness.txt"
  rm -f "$D/proof.drat"
  [ "$(wc -l < "$D/witness.txt")" -eq "$V" ] || echo "WITNESS SIZE != $V"
  echo "SAT   $P n=$N v=$V solve=$((t1-t0))s [$(python3 src/verify.py "$P" "$N" "$D/witness.txt")] witness=$(tr '\n' ' ' < "$D/witness.txt")"
else
  echo "NOVERDICT $P n=$N v=$V"
fi
