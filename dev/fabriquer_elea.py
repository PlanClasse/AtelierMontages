# Fabrique la copie « Éléa » d'Atelier montages à partir de l'appli principale.
# Barre réduite : titre de l'activité (texte), Annuler, Répartir, Tout effacer, Vérifier.
import sys
src=open('/home/claude/montages/AtelierMontages/index.html',encoding='utf-8').read()
s=src
def rep(a,b):
    global s; assert s.count(a)==1,a[:60]; s=s.replace(a,b)
rep('<title>Atelier montages</title>','<title>Atelier montages (Éléa)</title>')
rep('<span class="logo">Atelier montages</span>','<span class="logo">Atelier montages</span>\n  <span id="titreElea"></span>')
rep('#barre .esp{flex:1}','''#barre .esp{flex:1}
/* Version Éléa : seulement le titre de l'activité et les boutons utiles à l'élève */
#barre .logo,#titre,#codeAff,#bOuvrir,#bEnregistrer,#bImprimer,#bFiche,#bProf,#version{display:none!important}
#titreElea{font-weight:700;font-size:16px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}''')
rep('var AM_CONFIG = window.AM_CONFIG || {};','''var AM_CONFIG = window.AM_CONFIG || {};
var ELEA = true; // copie pour les activités Éléa (SCORM)
(function(){ var t=document.getElementById("titreElea"); if(t) t.textContent=AM_CONFIG.titre||"Atelier montages"; })();''')
open(sys.argv[1],'w',encoding='utf-8').write(s)
print('ok',len(s))
