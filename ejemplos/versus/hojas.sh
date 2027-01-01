python3 versus.py fotos 0,1,2,3,4,5,6 > q/a.log 2>&1 & A=$!
python3 versus.py fotos 7,8,9,10,11,12,13 > q/b.log 2>&1 & B=$!
sleep 25; free -m | sed -n 2p; wait $A $B; tail -n 4 q/a.log; tail -n 4 q/b.log
python3 -c "
import cv2,numpy as np,os
for a,b in((0,4),(4,7),(7,11),(11,14)):
    L=[cv2.imread(f'q/s{i:02d}.jpg') for i in range(a,b) if os.path.exists(f'q/s{i:02d}.jpg')]
    if L: cv2.imwrite(f'q/H{a}.jpg',np.vstack(L))"
