# Fabrique les 4 paquets SCORM 4E CH2 (Éléa) à partir de elea/index.html (copie faite par fabriquer_elea.py).
# Usage : depuis un dossier contenant index.html (appli), elea/index.html, man.xml et out/ : python3 fabriquer_scorm.py
import json, zipfile, html, asyncio, os
from playwright.async_api import async_playwright
D=os.getcwd()
APP=open('elea/index.html',encoding='utf-8').read()
MAN=open('man.xml').read()
COMMUN="Construis le montage avec les composants proposés. Relie-les dans le sens où circulent l'information et l'énergie. Si la chaîne d'énergie agit sur quelque chose, écris l'action à réaliser. Clique ensuite sur « Vérifier »."
ACT=[
 dict(n=1,id="sonometre",titre="Sonomètre de classe",fichier="4E CH2 SCORM1 Sonometre de classe",c=["arduino","usb","sonore","led24","bargraphe"],intrus=[],
      consigne="Le sonomètre mesure le bruit de la classe et l'affiche sur des LED : plus il y a de bruit, plus il y a de LED allumées."),
 dict(n=2,id="ventilo",titre="Ventilateur de bureau",fichier="4E CH2 SCORM2 Ventilateur de bureau",c=["usb","moteur","interrupteur","helice"],intrus=[],
      consigne="Le ventilateur de bureau se branche sur une prise USB. Il tourne quand on bascule l'interrupteur."),
 dict(n=3,id="lampetel",titre="Lampe télécommandée",fichier="4E CH2 SCORM3 Lampe telecommandee",c=["arduino","usb","relais","lampe","irrecep","secteur","telecommande","verre"],intrus=[],
      consigne="On allume ou on éteint la lampe du salon avec une télécommande, comme pour une télévision."),
 dict(n=4,id="barriere",titre="Barrière automatique",fichier="4E CH2 SCORM4 Barriere automatique",c=["arduino","bouton","ultrason","lumiere","servo","led","buzzer","usb","bras","vehicule"],intrus=["lumiere"],
      consigne="La barrière d'un parking se lève quand une voiture arrive devant le capteur, ou quand le gardien appuie sur le bouton. Une LED et un buzzer préviennent que la barrière bouge.\nUn des composants proposés ne sert pas : à toi de le repérer."),
]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page()
    await pg.goto('file://'+D+'/index.html?code=LIBRE')
    for a in ACT:
      etats={k:1 for k in a['c']}
      for k in a['intrus']: etats[k]=2
      code=await pg.evaluate('e=>__AM.coder({etats:e,verif:true,categories:false})',etats)
      titre=f"{a['n']}. {a['titre']}"
      cfg=dict(code=code,scorm=True,titre=titre,consigne=a['consigne']+"\n"+COMMUN)
      inj='<script>window.AM_CONFIG='+json.dumps(cfg,ensure_ascii=False)+';</script>\n<script>\n(function(){'
      assert APP.count('<script>\n(function(){')==1
      page=APP.replace('<script>\n(function(){',inj,1).replace('<title>Atelier montages (Éléa)</title>','<title>'+html.escape(titre)+'</title>',1)
      z='out/'+a['fichier']+'.zip'
      with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as f:
        f.writestr('imsmanifest.xml',MAN.format(id=a['id'],titre=html.escape(titre)))
        f.writestr('index.html',page)
      print(z,code,os.path.getsize(z))
    await b.close()
asyncio.run(main())
