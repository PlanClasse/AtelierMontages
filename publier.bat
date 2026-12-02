@echo off
chcp 65001 >nul
rem Publie l'Atelier montages sur GitHub Pages : https://planclasse.github.io/AtelierMontages/
rem Partent : index.html (version prof), eleve\index.html (version eleve, si elle existe),
rem elea\index.html (copie pour les paquets SCORM Elea) et .gitattributes.
rem Le dossier dev\ (scripts, catalogue) n'est pas envoye par ce script.
cd /d "%~dp0"

where git >nul 2>&1 || (echo Git n'est pas installe : https://git-scm.com/download/win & pause & exit /b 1)
if not exist ".git" (echo Ce dossier n'est pas encore un depot GitHub : %CD% & echo Creez-le d'abord avec GitHub Desktop. & pause & exit /b 1)
if not exist "index.html" (echo index.html introuvable dans %CD% & pause & exit /b 1)

rem Menage : fichiers de passage laisses dans dev\ par les mises a jour (jamais publies).
if exist "dev\" (
  del /q "dev\_patch*.py" "dev\patch*.py" 2>nul
)

git pull --rebase --autostash
git add index.html .gitattributes
if exist "eleve\index.html" git add eleve
if exist "elea\index.html" git add elea
if exist "publier.bat" git add publier.bat
git diff --cached --quiet || git commit -m "Publication %date% %time:~0,5%"
for /f %%n in ('git rev-list --count @{u}..HEAD') do if "%%n"=="0" (echo Rien de nouveau a publier. & pause & exit /b 0)
git push || (echo ECHEC de l'envoi : verifiez la connexion a GitHub. & pause & exit /b 1)

echo.
echo Publie. Le site se met a jour d'ici 1 a 2 minutes : rechargez la page DEUX fois (ou Ctrl+F5).
echo   Version prof  : https://planclasse.github.io/AtelierMontages/
if exist "eleve\index.html" echo   Version eleve : https://planclasse.github.io/AtelierMontages/eleve/
pause
