donnees = [
 ("Sara", "Math", 12, "G1"),
 ("Sara", "Info", 14, "G1"),
 ("Ahmed", "Math", 9, "G2"),
 ("Adam", "Chimie", 18, "G1"),
 ("Sara", "Math", 11, "G1"),
 ("Bouchra", "Info", "abc", "G2"),
 ("", "Math", 10, "G1"),
 ("Yassine", "Info", 22, "G2"),
 ("Ahmed", "Info", 13, "G2"),
 ("Adam", "Math", None, "G1"),
 ("Sara", "Chimie", 16, "G1"),
 ("Adam", "Info", 7, "G1"),
 ("Ahmed", "Math", 9, "G2"),
 ("Hana", "Physique", 15, "G3"),
 ("Hana", "Math", 8, "G3"),
]

#parite 1

def valider(enregistrement):
    nom = enregistrement[0]
    matiere = enregistrement[1]
    note = enregistrement[2]
    groupe = enregistrement[3]
    if not nom or not matiere or not groupe:
        return False , "Champs vides"
    if not isinstance(note,(int,float)):
        return False , "Note non numerique"
    if note < 0 or note > 20:
        return False ,  "Note hors limites"
    return True , ""

donnees_valides = []
erreur = []
doublons = set()
temp_doublons = set()  

for ligne in donnees:
    valide, raison = valider(ligne)
    if not valide:
        erreur.append({ "ligne": ligne, "raison": raison })
    else:
        if ligne in temp_doublons:
            doublons.add(ligne)
        else:
            temp_doublons.add(ligne)
            ligne_nettoyee = (ligne[0],ligne[1],float(ligne[2]), ligne[3])
            donnees_valides.append(ligne_nettoyee)

    
print("Donnees valides:")
for d in donnees_valides:
    print(d)

print("Erreurs:")
for e in erreur:   
    print(e)

print("doublons:")
for d in doublons:    
    print(d)
#partie 2

metiers_distincts = set()
for ligne in donnees_valides:
    metiers_distincts.add(ligne[1])
print("Matieres distinctes:")
for m in metiers_distincts:
    print(m)
etudiants_note = {}

groupe_etudiants = {}
for ligne in donnees_valides:
    nom = ligne[0]
    matiere = ligne[1]
    note = ligne[2]
    groupe = ligne[3]
    
    if nom not in etudiants_note:
        etudiants_note[nom] = {}
    if matiere not in etudiants_note[nom]:
        etudiants_note[nom][matiere] = []
    etudiants_note[nom][matiere].append(note)
    if groupe not in groupe_etudiants:
        groupe_etudiants[groupe] = set()
    groupe_etudiants[groupe].add(nom)

print("Etudiants et leurs notes:")
for etudiant, notes in etudiants_note.items():
    print(f"{etudiant}: {notes}")
print("Groupes et leurs etudiants:")
for groupe, etudiants in groupe_etudiants.items():
    print(f"{groupe}: {etudiants}")
    
#parie 3

def somme_recursive(liste):
    if not liste:
        return 0
    return liste[0] + somme_recursive(liste[1:])
def moyenne_recursive(liste):
    if not liste:
        return 0
    return somme_recursive(liste) / len(liste)

moyennes_etudiants = {}
for nom, matieres in etudiants_note.items():
    moyennes_etudiants[nom] = {'moyennes_matieres': {}, 'moyenne_generale': 0}
    toutes_notes_etudiant = []
    
    for matiere, notes in matieres.items():
        moy_mat = moyenne_recursive(notes)
        moyennes_etudiants[nom]['moyennes_matieres'][matiere] = moy_mat
        toutes_notes_etudiant.extend(notes)
        
    moyennes_etudiants[nom]['moyenne_generale'] = moyenne_recursive(toutes_notes_etudiant)
    
print("Moyennes des etudiants:")
for nom, moyennes in moyennes_etudiants.items():
    print(f"{nom}: Moyennes par matiere: {moyennes['moyennes_matieres']}, Moyenne generale: {moyennes['moyenne_generale']}")
    
#partie 4

alertes = {
    "1-multiple_notes": [],
    "2-profile_incomplet": [],
    "3-groupe_faible": [],
    "4-ecart_important": []
}
seuil_moyenne_groupe = 10
seuil_ecart_note = 6
for nom, matieres in etudiants_note.items():
    toutes_notes_etudiant = []
    
    matieres_etudiant = set(matieres.keys())
    matieres_manquantes = metiers_distincts - matieres_etudiant
    if matieres_manquantes:
        alertes["2-profile_incomplet"].append({"etudiant": nom, "manque": list(matieres_manquantes)})

    for matiere, notes in matieres.items():
        if len(notes) > 1:
            alertes["1-multiple_notes"].append({"etudiant": nom, "matiere": matiere, "notes": notes})
        toutes_notes_etudiant.extend(notes)
    if len(toutes_notes_etudiant) > 1:
        note_max = max(toutes_notes_etudiant)
        note_min = min(toutes_notes_etudiant)
        ecart = note_max - note_min
        if ecart >= seuil_ecart_note:
            alertes["4-ecart_important"].append({
                "etudiant": nom, 
                "ecart": ecart, 
                "min": note_min, 
                "max": note_max
            })

for groupe, etudiants in groupe_etudiants.items():
    notes_du_groupe = []
    for etudiant in etudiants:
        for notes_matieres in etudiants_note[etudiant].values():
            notes_du_groupe.extend(notes_matieres)
            
    moyenne_du_groupe = moyenne_recursive(notes_du_groupe)
    if moyenne_du_groupe < seuil_moyenne_groupe:
        alertes["3-groupe_faible"].append({"groupe": groupe, "moyenne": moyenne_du_groupe})

print("Alertes:")
for type_alerte, details in alertes.items():
    print(f"{type_alerte}:")
    for d in details:
        print(d)
        