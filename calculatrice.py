def calculatrice():
    print("╔══════════════════════════╗")
    print("║   Calculatrice QueueZero ║")
    print("╚══════════════════════════╝")
    print("Opérations disponibles : +  -  *  /  (ou 'quitter')\n")

    while True:                          # boucle infinie jusqu'au break
        n1 = input("Entrez le premier nombre : ")

        if n1 == 'quitter':      # on vérifie ici, avant de convertir
            break
        
        try:
            n1 = float(n1)
        except ValueError:
            print(f"Erreur : '{n1}' n'est pas un nombre valide. Essaie à nouveau.\n") 
            continue
            
        op = input("Entrez l'opération  : ")
        

        n2 = float(input("Entrez le deuxième nombre : "))
        
        try:
            n2 = float(n2)
        except ValueError:
            print(f"Erreur : '{n2}' n'est pas un nombre valide. Essaie à nouveau.\n")
            continue

        if op == '+':
            print(f"→ Résultat : {n1} + {n2} = {n1 + n2}\n")
        elif op == '-':
            print(f"→ Résultat : {n1} - {n2} = {n1 - n2}\n")
        elif op == '*':
            print(f"→ Résultat : {n1} * {n2} = {n1 * n2}\n")
        elif op == '/':
            if n2 == 0:                  # vérifié AVANT de diviser
                print("Erreur : division par zéro impossible.\n")
            else:
                print(f"→ Résultat : {n1} / {n2} = {n1 / n2}\n")
        else:
            print("Opération invalide. Essaie +, -, *, /\n")

calculatrice()                           # appel de la fonction