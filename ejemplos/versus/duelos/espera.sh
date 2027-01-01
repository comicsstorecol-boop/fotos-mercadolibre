# espera.sh n : espera a que haya n videos y revisa el último
cd /home/claude/duelos; for i in $(seq 57); do [ $(wc -l < hechos.txt) -ge $1 ] && break; sleep 10; done
if [ $(wc -l < hechos.txt) -ge $1 ]; then l=$(sed -n ${1}p hechos.txt); d=${l%% *}; echo "$l"; python3 -c "import entrega,shutil;shutil.copy(\"sal/$d.mp4\",\"entrega/\"+entrega.N(\"$d\")+\".mp4\")"; grep -h -i error $d/*.log; bash rev.sh $d; python3 blanco.py $d; cut -c1-150 $d/oye.txt | head -14; else echo falta; ls -la --time-sort=yes */b*.mp4 2>/dev/null | head -2; fi
