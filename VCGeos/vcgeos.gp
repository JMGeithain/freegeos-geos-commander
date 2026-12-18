#####################################################################
# GEOS Commander (Volkov-Commander-Nachbau fuer PC/GEOS) - Stufe 1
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
resource AppResource ui-object
resource Interface   ui-object

export _VCListClass
