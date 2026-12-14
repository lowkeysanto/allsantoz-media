#!/bin/bash
# download list "id name" into /home/claude/raw/ch, with retries/backoff
L=$1; D=/home/claude/raw/ch; mkdir -p $D
for round in 1 2 3 4 5 6; do
  miss=0
  while read id name; do
    [ -f "$D/$name" ] && continue
    curl -s -L --retry 3 -o "$D/$name.part" "https://drive.usercontent.google.com/download?id=$id&export=download&confirm=t"
    if file "$D/$name.part" | grep -q QuickTime; then mv "$D/$name.part" "$D/$name"; echo "ok $name $(date +%H:%M)"; else sz=$(stat -c%s "$D/$name.part"); echo "FAIL $name $sz"; rm -f "$D/$name.part"; miss=$((miss+1)); fi
  done < $L
  [ $miss -eq 0 ] && { echo DONE; break; }
  sleep $((round*300))
done
