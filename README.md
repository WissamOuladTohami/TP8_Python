### Exercice 1 : 

c'est un exercice pédagogique destiné à comprendre et maîtriser l’utilisation des **gestionnaires de contexte en Python**.  
Il montre comment implémenter des gestionnaires de contexte personnalisés à l’aide des méthodes `__enter__` et `__exit__`, ainsi que l’utilisation des outils du module `contextlib` pour gérer proprement des ressources telles que des fichiers.

À travers des exemples simples et concrets, le projet met en évidence l’importance du nettoyage automatique des ressources, même lorsqu’une erreur survient pendant l’exécution du programme.

---

### Fonctionnalités

- **Gestionnaire de contexte avec `__enter__` et `__exit__`**  
  - Création d’un fichier temporaire (`temp.txt`)  
  - Écriture de contenu dans un bloc `with`  
  - Fermeture et suppression automatique du fichier à la sortie du bloc  

- **Gestionnaire de contexte basé sur `contextlib.contextmanager`**  
  - Implémentation équivalente à l’aide d’un générateur  
  - Utilisation de `try / finally` pour garantir la libération des ressources  
  - Code plus concis et lisible pour des cas simples  

- **Gestion de plusieurs ressources avec `ExitStack`**  
  - Ouverture simultanée de plusieurs fichiers  
  - Fermeture automatique de tous les fichiers, même en cas d’erreur  
  - Adapté aux scénarios où le nombre de ressources est dynamique  

- **Bonnes pratiques de gestion des ressources**
  - Code plus sûr et plus maintenable  
  - Réduction des risques de fuites de ressources  
  - Applicable à d’autres contextes (connexions, verrous, fichiers temporaires, etc.)

---

### Résultats / Captures d’écran

À l’exécution du code :

- **Partie 1 – `TempFileWriter`**  
  - Le fichier `temp.txt` est créé pendant le bloc `with`  
  - Le texte `"Contenu temporaire"` y est écrit  
  - Le fichier est automatiquement supprimé à la sortie du bloc  

- **Partie 2 – `@contextmanager`**  
  - Le fichier temporaire est de nouveau créé  
  - Le texte `"Autre test"` est écrit  
  - Le fichier est fermé puis supprimé automatiquement  

- **Partie 3 – `ExitStack`**  
  - Les fichiers `a.txt`, `b.txt` et `c.txt` sont créés  
  - Chaque fichier contient la ligne `"test"`  
  - Tous les fichiers sont correctement fermés à la fin du bloc  

Exemples d’emplacements pour captures d’écran :

<img width="290" height="261" alt="1" src="https://github.com/user-attachments/assets/33572a89-bf92-454a-8b70-483ef0c0ef85" />

---

### Exercice 2 :

Cet exercice a pour objectif d’approfondir la compréhension des **gestionnaires de contexte en Python** en combinant plusieurs ressources :  
une **connexion simulée à un service distant** et un **fichier de journalisation (log)**.

À travers l’utilisation de `__enter__`, `__exit__` et de `ExitStack`, l’exercice montre comment garantir un **nettoyage fiable des ressources**, même lorsqu’une exception survient pendant l’exécution du code.  
Ce type de mécanisme est essentiel dans des situations réelles comme la gestion de connexions réseau, l’accès à des bases de données ou la journalisation d’activités.

---

### Fonctionnalités

- **ConnectionManager (gestionnaire de contexte personnalisé)**  
  - Simule une connexion à un service lors de l’entrée dans le bloc `with`  
  - Affiche un message horodaté lors de la connexion  
  - Assure une déconnexion propre à la sortie du bloc  
  - Détecte et affiche les erreurs survenues pendant le traitement  

- **Journalisation automatique dans un fichier log**  
  - Ouverture d’un fichier `log.txt` en mode ajout  
  - Écriture d’événements horodatés liés aux opérations effectuées  
  - Fermeture garantie du fichier, même en cas d’exception  

- **Composition de plusieurs ressources avec `ExitStack`**  
  - Gestion simultanée d’une connexion simulée et d’un fichier log  
  - Fermeture automatique de toutes les ressources à la sortie du bloc  
  - Code clair, scalable et facile à maintenir  

- **Simulation volontaire d’erreur**  
  - Lève une exception (`RuntimeError`) dans le bloc `with`  
  - Permet d’observer que la déconnexion et la fermeture du log sont exécutées malgré l’erreur  
  - Illustration concrète de la robustesse des gestionnaires de contexte  

---

### Résultats / Captures d’écran (Terminal):

<img width="810" height="267" alt="2" src="https://github.com/user-attachments/assets/bd8af43b-5103-463d-b86a-b7dddb1f94f0" />

---

## La création de "log.txt" :

<img width="869" height="538" alt="1" src="https://github.com/user-attachments/assets/01fef9bb-da47-402a-89bb-982e0f2c806c" />



#### Exemple de sortie console (sans erreur)

```text
[2025-12-07 17:11:48.256089] Connexion à Serveur X établie.
[2025-12-07 17:11:48.256813] Déconnexion de Serveur X.  
[2025-12-07 17:11:48.258204] Connexion à Base Y établie.
[2025-12-07 17:11:48.264180] Déconnexion de Base Y.  
Erreur détectée : RuntimeError — Erreur de traitement
```

---

### Exercice 3 :

Le projet **BatchProcessor** a pour objectif de montrer comment concevoir un **gestionnaire de contexte en Python** capable de gérer simultanément un fichier de données et un fichier de journalisation.  
Il ouvre un fichier CSV contenant une liste d’opérations à exécuter (une par ligne), traite chaque opération de manière simulée (affichage ou transformation), puis journalise automatiquement le début et la fin du traitement dans un fichier `journal.log`.

Grâce à l’utilisation des méthodes `__enter__` et `__exit__`, le projet garantit la **fermeture correcte des ressources**, même lorsqu’une exception survient pendant le traitement.

---

### Fonctionnalités

- **Traitement par lot à partir d’un fichier CSV**
  - Ouverture et lecture d’un fichier CSV (`operations.csv`)
  - Parcours ligne par ligne des opérations
  - Simulation de traitement pour chaque opération

- **Journalisation automatique**
  - Création / ouverture du fichier `journal.log`
  - Enregistrement horodaté du début et de la fin du traitement
  - Enregistrement des erreurs rencontrées

- **Gestionnaire de contexte personnalisé**
  - Implémentation avec `__enter__` et `__exit__`
  - Gestion simultanée du fichier CSV et du fichier de log
  - Fermeture garantie des fichiers, même en cas d’exception

- **Gestion explicite des erreurs**
  - Détection et signalement des erreurs de lecture du CSV
  - Détection et signalement des erreurs d’écriture dans le journal
  - Messages d’erreur clairs et exploitables

- **Bibliothèques standards uniquement**
  - `csv`
  - `datetime`
  - `contextlib`

---

### Résultats / Captures d’écran (Terminal):

Cas d'erreur :

<img width="1121" height="163" alt="1" src="https://github.com/user-attachments/assets/43df8f59-f4ef-47d2-b3ad-e87c34604185" />

Cas Juste :

<img width="1180" height="134" alt="2" src="https://github.com/user-attachments/assets/fb72b767-66e2-48e7-9aad-c7c31a39168b" />

Création de "Journal.log" :

<img width="1422" height="608" alt="3" src="https://github.com/user-attachments/assets/2fe271b5-0ef2-42c7-9114-1d0beaad29a8" />

#### Exemple de sortie console (traitement réussi)

```text
[2025-12-07 16:38:11]  Début du traitement du fichier operations.csv 
[2025-12-07 16:38:11] Début traitement ligne 1 : {'id': '1', 'action': 'PRINT', 'valeur': 'Bonjour'}
[2025-12-07 16:38:11] Fin traitement ligne 1
[2025-12-07 16:38:11] Début traitement ligne 2 : {'id': '2', 'action': 'PRINT', 'valeur': 'le monde'}
[2025-12-07 16:38:11] Fin traitement ligne 2
[2025-12-07 16:38:11] Début traitement ligne 3 : {'id': '3', 'action': 'UPPER', 'valeur': 'cette phrase sera en majuscules'}
[2025-12-07 16:38:11] Fin traitement ligne 3
[2025-12-07 16:38:11] --- Fin du traitement du fichier operations.csv ---
```





