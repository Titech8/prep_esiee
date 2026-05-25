def afficher_agences():
    agences =[                                  #liste des agences avec leurs caractéristiques
        {"nom": "Bonapriso", "ville": "Douala", "capacité": 10, "est_active": True, "file_actuelle": 7},
        {"nom": "Kotto", "ville": "Douala", "capacité": 10, "est_active": True, "file_actuelle": 5},
        {"nom": "Emmana", "ville": "Yaoundé", "capacité": 10, "est_active": False, "file_actuelle": 0},
        {"nom": "Nsam", "ville": "Yaoundé", "capacité": 10, "est_active": True, "file_actuelle": 9},
    ]
    
    for agence in agences:               #affichage des agences actives
        if agence["file_actuelle"] > agence["capacité"] * 0.8 :
            print(f" les agences {agence["nom"]} dans les villes {agence["ville"]} sont surchargées avec {agence["file_actuelle"]} personnes en attente.")

afficher_agences()