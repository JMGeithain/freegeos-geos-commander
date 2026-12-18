# Englische Fassung: gleicher Quellcode wie die deutsche (vcgeos.goc
# wird in den Bauordner kopiert), nur mit Sprachschalter VC_LANG_EN.
# GOCFLAGS wirkt auf den GOC-Teil (Menues, Dialoge); der C-Teil
# bekommt die Sprache ueber die @ifdef-Zeile in vcgeos.goc selbst.
GEODE    = vcgeosen
GOCFLAGS += -DVC_LANG_EN
#include <$(SYSMAKEFILE)>
