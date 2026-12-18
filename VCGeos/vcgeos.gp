#####################################################################
# GEOS Commander (Volkov-Commander-Nachbau fuer PC/GEOS)
# Original von Nico Schu, Weiterentwicklung von Johannes Moeller.
# Deutsche Fassung; die englische steht in ../VCGeosEN/vcgeosen.gp
# und wird aus derselben Quelle vcgeos.goc gebaut (-DVC_LANG_EN).
#####################################################################
name     vcgeos.app
longname "GEOS Commander"
type     appl, process, single
class    VCProcessClass
appobj   VCApp
tokenchars "GCMD"
tokenid    16457
heapspace  6000
library  geos
library  ui
resource NicoResource ui-object
resource AppResource ui-object
resource Interface   ui-object

export _VCListClass
