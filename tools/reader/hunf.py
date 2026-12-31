# cmpp.py に MOD=hunf で渡すと、直した後の音で印刷譜と照合する
import hun,hunfix
_l=hun.load
hun.load=lambda *a:hunfix.apply(_l())
from hun import *
