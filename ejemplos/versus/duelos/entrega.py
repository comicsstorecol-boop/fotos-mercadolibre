"""entrega.py: copia miniaturas (y videos listos) con nombre final e imprime título y copy"""
import fichas as F,shutil,os,sys
N=lambda d:'_vs_'.join(F.D[d][x]['voz'].replace(' ','_').replace('á','a').replace('é','e').replace('ó','o') for x in 'AB')
if __name__=='__main__':
    os.makedirs('entrega',exist_ok=True)
    for d in ['superman_thor']+F.ORDEN:
        shutil.copy(f'mini/{d}.jpg',f'entrega/Miniatura_{N(d)}.jpg')
        if os.path.exists(f'sal/{d}.mp4') and d in open('hechos.txt').read(): shutil.copy(f'sal/{d}.mp4',f'entrega/{N(d)}.mp4')
    for d in sys.argv[1:]: x=F.D[d];print(f"{N(d)}\nTítulo: {x['titulo']}\n{x['copy']}\n🛒 Comics-Store.com.co, el paraíso del coleccionista\n{x['tags']} #Marvel #DC #FigurasDeColeccion #ComicsStore\n")
