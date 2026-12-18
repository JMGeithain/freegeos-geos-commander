#####################################################################
# GEOS Commander (Volkov Commander clone for PC/GEOS), English version
# Original by Nico Schu, further development by Johannes Moeller.
# Built from the same source as the German version
# (../VCGeos/vcgeos.goc) with -DVC_LANG_EN; see local.mk.
# Own token "GCME" (German: "GCMD", same manufacturer id 16457) and
# long name "GEOS Commander EN", so both versions can live side by
# side in WORLD without replacing each other in the token database.
#####################################################################
name     vcgeosen.app
longname "GEOS Commander EN"
type     appl, process, single
class    VCProcessClass
appobj   VCApp
tokenchars "GCME"
tokenid    16457
heapspace  6000
library  geos
library  ui
resource NicoResource ui-object
resource AppResource ui-object
resource Interface   ui-object

export _VCListClass
