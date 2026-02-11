1\. Avantages observés

Quels sont les avantages de l'automatisation des tests ?



Franchement le principal avantage que j’ai vu c’est le gain de temps.

Une fois que les tests sont faits, on n’a plus besoin de tout vérifier à la main à chaque modification.



Ça permet aussi :



d’éviter les erreurs humaines



d’avoir des tests qui donnent toujours le même résultat



de vérifier automatiquement que tout marche après un push



Au final ça rassure parce qu’on sait tout de suite si quelque chose casse.



Comment le CI/CD améliore la qualité du code ?



Le CI/CD lance les tests automatiquement à chaque modification.



Du coup :



si on fait une erreur, on le voit tout de suite



on évite de laisser du code cassé dans le projet



le projet reste stable



ça oblige à faire plus attention à ce qu’on pousse



Ça force un peu à garder un code propre et qui fonctionne.



2\. Défis rencontrés

Difficultés avec Selenium



J’ai surtout eu des problèmes avec les versions de Chrome et ChromeDriver.



Par exemple :



incompatibilité entre Chrome 145 et ChromeDriver



erreur WinError 193



webdriver-manager qui récupérait le mauvais fichier



configuration du mode headless pour GitHub Actions



Le plus compliqué a été de comprendre que le problème venait juste d’une version non compatible.



Comment améliorer la stabilité des tests ?



Pour rendre les tests plus stables je pourrais :



utiliser WebDriverWait au lieu de mettre des délais fixes



éviter les sélecteurs trop compliqués



bloquer les versions de Chrome et ChromeDriver



ajouter plus de vérifications dans les tests



Ça éviterait que les tests échouent “au hasard”.



3\. Métriques

Métriques importantes



Pour moi les plus importantes sont :



le taux de réussite des tests



le nombre de tests qui passent ou échouent



le temps d’exécution



si le pipeline échoue après un push



Ça permet de voir si le projet est stable ou pas.



Comment savoir si le pipeline CI/CD est efficace ?



On peut dire qu’il est efficace si :



il se lance automatiquement sans problème



il détecte les erreurs rapidement



il ne met pas trop de temps



il ne tombe pas en erreur pour rien



Si les erreurs sont détectées vite et que le projet reste stable, alors le pipeline fait bien son travail.

