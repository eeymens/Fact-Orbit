"""028: magnetic north is on the move."""
from ..kit import *
from ..props import *
EP={'voice': 'af_heart', 'speed': 1.1, 'mood': 'tense', 'seed': 528}
SAY=[('North is running away. To Siberia.', 0.28), ('Not the one on your map. The one your compass points to, the magnetic north pole.', 0.28), ('In 1831, explorers found it in northern Canada.', 0.28), ('It used to drift 15 kilometers a year at most. Then it sped up, to more than 50.', 0.28), ("Why? Deep under your feet, there's an ocean of liquid iron. It makes our magnetic field. When the iron moves, north moves too.", 0.28), ("That's why the map your phone uses to find north gets redrawn at least every five years.", 0.28), ('Which invisible force is next? Tell me in the comments.', 0.45)]
CAP=''
SHOTS=[]
DARK=set()
WIPE={}
def SOUND(): return []
