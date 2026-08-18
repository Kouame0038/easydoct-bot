BOT EASYDOCT CLOUD - ECHOGRAPHIE MAMMAIRE
===================================

Ce bot vérifie toutes les 20 minutes les disponibilités d'échographie
mammaire dans tous les centres proposés par le Groupe du Mail. Il envoie une
alerte Telegram seulement si un créneau avant le 15 septembre 2026 apparaît.
Il ne réserve jamais de rendez-vous. Il peut fonctionner dans le cloud sans
laisser un ordinateur ou un téléphone allumé.

INSTALLATION DEPUIS UN TELEPHONE AVEC GITHUB (CONSEILLE)
-------------------------------------------------------
1. Crée gratuitement un compte sur https://github.com puis un nouveau dépôt.
   Choisis de préférence un dépôt PUBLIC : le code ne contient aucune donnée
   personnelle et les secrets restent masqués. N'ajoute jamais tes secrets
   directement dans les fichiers.

2. Décompresse ce dossier sur ton téléphone et importe tous ses fichiers dans
   le dépôt GitHub, y compris le dossier .github/workflows.

3. Dans Telegram, ouvre @BotFather, envoie /newbot et copie le jeton. Ouvre
   ensuite ton nouveau bot et envoie-lui « Bonjour ».

4. Dans un navigateur, ouvre cette adresse en remplaçant JETON :
   https://api.telegram.org/botJETON/getUpdates
   Repère le nombre placé après "chat":{"id": : c'est ton TELEGRAM_CHAT_ID.

5. Dans ton dépôt GitHub : Settings > Secrets and variables > Actions >
   New repository secret. Ajoute ces trois secrets :

   TELEGRAM_BOT_TOKEN     = jeton donné par BotFather
   TELEGRAM_CHAT_ID       = identifiant trouvé à l'étape 4
   PATIENT_BIRTH_DATE     = date de naissance au format JJ/MM/AAAA

6. Ouvre l'onglet Actions, choisis « Surveillance Easydoct », puis
   « Run workflow » pour effectuer un test immédiat. Ensuite, GitHub lance la
   vérification automatiquement toutes les 20 minutes.

7. Pour arrêter : Actions > Surveillance Easydoct > bouton ... >
   Disable workflow.

INSTALLATION SUR WINDOWS (AUTRE POSSIBILITE)
--------------------------------------------
1. Installe Python depuis https://www.python.org/downloads/
   Pendant l'installation, coche « Add Python to PATH ».

2. Dans Telegram, ouvre le compte officiel @BotFather.
   Envoie /newbot, choisis un nom puis copie le jeton fourni.

3. Ouvre ton nouveau bot Telegram et envoie-lui : Bonjour

4. Double-clique sur setup.bat, puis colle le jeton quand il est demandé.
   Le programme trouve automatiquement ton identifiant Telegram et t'envoie
   un message de test.

5. Double-clique sur start_bot.bat. Laisse la fenêtre ouverte et le PC allumé.

DEMARRAGE AUTOMATIQUE CONSEILLE
-------------------------------
Pour lancer le bot avec Windows :
1. Appuie sur Windows + R.
2. Tape shell:startup puis Entrée.
3. Crée dans ce dossier un raccourci vers start_bot.bat.

CONFIDENTIALITE
---------------
Sur GitHub, le jeton Telegram et la date de naissance doivent être placés
uniquement dans les « Actions secrets ». Sur Windows, ils restent dans le
fichier .env créé sur ton PC. Ne communique jamais le jeton Telegram et ne
partage pas le fichier .env.

ARRET
-----
Ferme la fenêtre noire du bot. Pour le désactiver définitivement, supprime le
raccourci placé dans le dossier de démarrage automatique.

IMPORTANT
---------
- Le bot doit être utilisé à fréquence raisonnable et conformément aux règles
  d'Easydoct.
- S'il rencontre un CAPTCHA ou un blocage, il s'arrête sur l'erreur au lieu de
  tenter de contourner la protection.
- Après l'alerte, ouvre le lien Telegram et réserve manuellement rapidement.
