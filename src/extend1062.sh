#!/usr/bin/env bash
# Extend A038372 from a known (n0, a(n0), witness file) up to n1, one cell per n, logging to results/A038372.md.
# usage: src/extend1062.sh n0 a_n0 witness_file n1      (each cell is capped at 1 h of solving)
set -u
n0=$1 v=$2 W=$3 n1=$4 R=results/A038372.md
[ -f $R ] || printf '| n | a(n) | how | witness (file) | CNF sha256 | proof sha256 | drat-trim | solve+check |\n|---|---|---|---|---|---|---|---|\n' > $R
for n in $(seq $((n0+1)) $n1); do
  # stop if someone else published this term meanwhile
  k=$(curl -s -m 30 'https://oeis.org/search?q=id:A038372&fmt=json' | python3 -c 'import sys,json;d=json.load(sys.stdin);r=d[0] if isinstance(d,list) else d["results"][0];print(len(r["data"].split(",")))')
  h=$(git ls-remote https://github.com/MaliciousMusic/A038372-certificates.git HEAD | cut -c1-7)
  [ "$k" = 44 ] && [ "$h" = 36390fb ] || { echo "STOP before n=$n: OEIS has $k terms, MaliciousMusic HEAD $h"; exit 1; }
  D=cells/1062-n$n-v$((v+1)); t0=$(date +%s)
  line=$(timeout 3600 src/cell.sh 1062 $n $((v+1))); t=$(( $(date +%s) - t0 ))
  echo "$line" >> cells/1062.log
  case "$line" in
    UNSAT*"s VERIFIED"*)
      mkdir -p witnesses; cp "$W" witnesses/1062-n$n.txt; W=witnesses/1062-n$n.txt
      python3 src/verify.py 1062 $n $W | grep -q "|S|=$v: OK" || { echo "witness check failed at n=$n"; exit 1; }
      cnf=$(sed 's/.*cnf=\([0-9a-f]*\).*/\1/' <<<"$line"); pr=$(sed 's/.*proof=\([0-9a-f]*\).*/\1/' <<<"$line")
      echo "| $n | $v | UNSAT for $((v+1)) | $W | \`$cnf\` | \`$pr\` | s VERIFIED | ${t}s |" >> $R ;;
    SAT*"OK"*)
      v=$((v+1)); mkdir -p witnesses; cp $D/witness.txt witnesses/1062-n$n.txt; W=witnesses/1062-n$n.txt
      echo "| $n | $v | SAT, a(n-1)+1 | $W | – | – | – (a(n) ≤ a(n-1)+1) | ${t}s |" >> $R ;;
    *) echo "STOP at n=$n (no verdict within 1 h or check failed): $line"; exit 1 ;;
  esac
  [ -f $D/proof.drat ] && gzip -f $D/proof.drat   # sha256 above is of the uncompressed proof
  echo "a($n) = $v  ${t}s  $(cut -c1-60 <<<"$line")"
done
