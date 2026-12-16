#!/bin/bash
cd /home/claude/work
run(){ spec=$1; tag=$2
  base=$(python3 -c "import json;print(json.load(open('$spec'))['name'])")
  [ -f /home/claude/out/${base}_reel.mp4 ] || python3 /home/claude/scripts/vlogday.py $spec reel > render_${tag}_reel.log 2>&1
  [ -f /home/claude/out/${base}_youtube.mp4 ] || HQ=1 HQPRESET=faster python3 /home/claude/scripts/vlogday.py $spec long > render_${tag}_long.log 2>&1
}
run spec_cba_d12.json cba12
run spec_cba_d3.json cba3
run spec_cba_d47.json cba47
run spec_yendo_rosario.json yros
