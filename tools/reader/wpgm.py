import sys; from PIL import Image
for p in sys.argv[1:]:
    m=Image.open(f'img/w/h_{p}.png').convert('L'); m.crop((int(m.width*.02),int(m.height*.02),int(m.width*.98),int(m.height*.97))).save(f'sc/w/{p}.pgm')
