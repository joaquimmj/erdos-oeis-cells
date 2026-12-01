#!/usr/bin/env bash
# Solve + drat-check one cube from src/cubes.py; prints one line:
#   CUBE i UNSAT [s VERIFIED] cnf=<sha256> proof=<sha256> solve=..s drat=..s     or   CUBE i SAT witness=<set>
# usage: src/cube_job.sh PROBLEM n v xs i [--contain-n]     (env: SOLVER, DRAT, OUT)
set -u
P=$1 N=$2 V=$3 XS=$4 I=$5 CN=${6:-}
SOLVER=${SOLVER:-../tools/cadical/build/cadical} DRAT=${DRAT:-../tools/drat-trim/drat-trim}
D=${OUT:-cells}/cube-$P-n$N-v$V-$I; mkdir -p $D
python3 src/cubes.py $P $N $V $XS $I $CN > $D/inst.cnf
X=""; [ "$(basename "$SOLVER")" = cadical ] && X="--modelalllits=true"
t0=$(date +%s); "$SOLVER" -q $X $D/inst.cnf $D/proof.drat > $D/solver.log; t1=$(date +%s)
if grep -q '^s UNSATISFIABLE' $D/solver.log; then
  d=$("$DRAT" $D/inst.cnf $D/proof.drat -t 100000 | tr -d '\r' | grep '^s '); t2=$(date +%s)
  echo "CUBE $I UNSAT [$d] cnf=$(sha256sum < $D/inst.cnf | cut -c1-64) proof=$(sha256sum < $D/proof.drat | cut -c1-64) solve=$((t1-t0))s drat=$((t2-t1))s"
  rm -f $D/proof.drat
elif grep -q '^s SATISFIABLE' $D/solver.log; then
  w=$(grep '^v ' $D/solver.log | tr ' ' '\n' | awk -v n=$N '$1>0 && $1<=n' | tr '\n' ' ')
  echo "CUBE $I SAT witness=$w $(python3 src/verify.py $P $N <(echo $w) | tail -1)"
else
  echo "CUBE $I NO VERDICT solve=$((t1-t0))s"
fi
