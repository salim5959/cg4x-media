"""Bibliothèque éditoriale CarteGrise4x : 83 concepts vidéo (octobre-novembre 2026).

Règles : faits vérifiés uniquement (data/tarifs.json du site, tarifs 2026 ; délais légaux), aucune promesse
d'acceptation de crédit, mention crédit dès que le paiement en 4 fois est évoqué, service privé non affilié à l'ANTS.
Catégories : acquisition (A), pedagogie (P), conversion (V).
"""
import json

def H(big, icon=None, voice="", kicker=None): return {"type": "hook", "big": big, "icon": icon, "voice": voice, "kicker": kicker}
def P(title, text=None, icon=None, voice="", n=None): return {"type": "point", "title": title, "text": text, "icon": icon, "voice": voice, "n": n}
def L(title, items, voice=""): return {"type": "list", "title": title, "items": items, "voice": voice}
def S(value, label, icon=None, voice=""): return {"type": "stat", "value": value, "label": label, "icon": icon, "voice": voice}
def V(title, left, right, voice=""): return {"type": "versus", "title": title, "left": left, "right": right, "voice": voice}
def ST(title, items, voice=""): return {"type": "steps", "title": title, "items": items, "voice": voice}
def CTA(big="Calculez le prix de votre *carte grise*", sub="Tarif de votre département, tout compris", voice="Calculez votre prix sur cartegrise4x.fr."):
    return {"type": "cta", "big": big, "sub": sub, "voice": voice}
CREDIT_CTA = lambda: CTA("Payez en *1 ou 4 fois*", "PayPal ou Klarna, selon éligibilité", "Calculez votre prix sur cartegrise4x.fr. Paiement en quatre fois selon éligibilité. Un crédit vous engage et doit être remboursé.")

C = []
def add(cid, cat, title, desc, tags, scenes, credit=False):
    C.append({"id": cid, "category": cat, "title": title, "desc": desc, "tags": tags, "credit": credit, "scenes": scenes})

# ======================= ACQUISITION ==========================================================
add("C001", "acquisition", "Voiture d'occasion : 1 mois pour faire la carte grise",
    "Vous venez d'acheter une voiture d'occasion ? Vous avez 1 mois à partir de la date de vente pour mettre la carte grise à votre nom. Préparez la carte grise barrée, le certificat de cession, un justificatif de domicile et votre permis.",
    ["voitureoccasion", "changementdetitulaire", "achatvoiture"],
    [H("Vous avez *1 mois*, pas un jour de plus", "calendar", "Vous venez d'acheter une voiture d'occasion ? Vous avez un mois, pas un jour de plus.", "Voiture d'occasion"),
     P("Le délai démarre à la *vente*", "Un mois à compter de la date inscrite sur le certificat de cession.", "doc", "Le délai démarre à la date de la vente, inscrite sur le certificat de cession.", "1"),
     L("Préparez *4 documents*", ["Carte grise barrée et signée", "Certificat de cession", "Justificatif de domicile", "Permis de conduire"], "Préparez la carte grise barrée, le certificat de cession, un justificatif de domicile et votre permis."),
     CTA("Faites-la *en ligne* aujourd'hui", "Prix calculé selon votre département", "Calculez votre prix et faites la démarche sur cartegrise4x.fr.")])

add("C002", "acquisition", "Même voiture, prix différent selon la région",
    "Même voiture, même puissance, et pourtant pas le même prix de carte grise. Pour une 5 CV en 2026 : 344,75 € de taxe régionale en Île-de-France contre 215 € en Hauts-de-France (hors taxes fixes). Le tarif dépend du prix du cheval fiscal dans votre région.",
    ["prixcartegrise", "chevalfiscal", "iledefrance", "hautsdefrance"],
    [H("Même voiture, *130 € d'écart*", "map", "Même voiture, même puissance. Pourtant, cent trente euros d'écart sur la carte grise.", "5 CV en 2026"),
     S("344,75 €", "Taxe régionale d'une *5 CV* en Île-de-France", "euro", "En Île-de-France, la taxe régionale d'une cinq chevaux coûte trois cent quarante-quatre euros soixante-quinze."),
     S("215 €", "La même *5 CV* en Hauts-de-France", "euro", "En Hauts-de-France, la même voiture coûte deux cent quinze euros."),
     P("Pourquoi ?", "Chaque région fixe le prix du cheval fiscal : de 30 € à 68,95 € en 2026.", "map", "Chaque région fixe son prix du cheval fiscal, de trente à soixante-huit euros quatre-vingt-quinze."),
     CTA("Votre prix *exact* en 30 secondes", "Selon votre département et votre véhicule", "Calculez votre prix exact sur cartegrise4x.fr.")])

add("C003", "acquisition", "Comment est calculé le prix d'une carte grise",
    "Le prix d'une carte grise, c'est une formule simple : chevaux fiscaux × prix du cheval dans votre région, plus la taxe fixe Y.4 (11 €) et la redevance d'acheminement Y.5 (2,76 €). Un malus peut s'ajouter selon le véhicule.",
    ["prixcartegrise", "chevalfiscal", "taxe"],
    [H("Le prix de la carte grise, *décodé*", "euro", "Le prix d'une carte grise, ce n'est pas un mystère. Voici la formule."),
     P("*Chevaux fiscaux* × prix régional", "La puissance fiscale (case P.6) multipliée par le tarif du cheval de votre région.", "car", "D'abord, vos chevaux fiscaux, multipliés par le prix du cheval dans votre région.", "1"),
     P("+ *11 €* de taxe fixe", "La taxe Y.4, identique partout en France.", "doc", "Ensuite, onze euros de taxe fixe.", "2"),
     P("+ *2,76 €* d'acheminement", "La redevance Y.5 pour l'envoi sécurisé du titre.", "house", "Et deux euros soixante-seize pour l'envoi du titre.", "3"),
     CTA()])

add("C004", "acquisition", "Voiture de plus de 10 ans : la taxe régionale divisée par 2",
    "Votre voiture a plus de 10 ans ? La taxe régionale de la carte grise est réduite de 50 %. Exemple en 2026 : une 6 CV en Bretagne passe de 360 € à 180 € de taxe régionale (hors taxes fixes).",
    ["voitureoccasion", "prixcartegrise", "astuce"],
    [H("Plus de 10 ans ? *-50 %*", "car", "Votre voiture a plus de dix ans ? Bonne nouvelle pour la carte grise.", "Bon à savoir"),
     S("-50 %", "Sur la *taxe régionale* au-delà de 10 ans", "euro", "La taxe régionale est réduite de moitié."),
     V("Exemple : 6 CV en Bretagne", ("Moins de 10 ans", "6 × 60 € = 360 € de taxe régionale"), ("Plus de 10 ans", "180 € de taxe régionale"), "Une six chevaux en Bretagne passe de trois cent soixante à cent quatre-vingts euros."),
     CTA("Vérifiez *votre* réduction", "Calcul automatique selon la date de 1re immatriculation", "Vérifiez votre prix sur cartegrise4x.fr.")])

add("C005", "acquisition", "Avant de payer le vendeur : les 5 documents à récupérer",
    "Avant de payer une voiture d'occasion, récupérez : la carte grise barrée et signée, le certificat de cession, le code de cession, le contrôle technique de moins de 6 mois (véhicule de plus de 4 ans) et le certificat de situation administrative.",
    ["voitureoccasion", "achatvoiture", "checklist"],
    [H("N'achetez *pas* avant d'avoir ces 5 papiers", "warn", "Ne payez jamais une voiture d'occasion avant d'avoir ces cinq papiers.", "Achat d'occasion"),
     L("La *checklist* acheteur", ["Carte grise barrée et signée", "Certificat de cession", "Code de cession", "Contrôle technique de moins de 6 mois", "Certificat de situation administrative"], "La carte grise barrée, le certificat de cession, le code de cession, un contrôle technique de moins de six mois, et le certificat de situation administrative."),
     P("Sans eux, *dossier bloqué*", "Un document manquant et la carte grise ne peut pas être faite à votre nom.", "cross", "Sans eux, impossible de mettre la carte grise à votre nom."),
     CTA("On vérifie *votre dossier*", "Avant la saisie de la demande", "Calculez votre prix sur cartegrise4x.fr.")])

add("C006", "acquisition", "Le code de cession, c'est quoi ?",
    "Le code de cession est remis par le vendeur une fois sa déclaration de cession faite. Il permet à l'acheteur de faire la carte grise à son nom. Pensez à le demander le jour de la vente.",
    ["codedecession", "voitureoccasion", "changementdetitulaire"],
    [H("Le *code de cession*, vous l'avez ?", "key", "Vous achetez une voiture d'occasion. Avez-vous pensé au code de cession ?", "Question piège"),
     P("Un code donné par le *vendeur*", "Il l'obtient en déclarant la vente de son véhicule.", "swap", "C'est le vendeur qui l'obtient, en déclarant la vente."),
     P("Indispensable pour *l'acheteur*", "Il permet de mettre la carte grise à votre nom.", "doc", "Sans lui, impossible de faire la carte grise à votre nom."),
     P("Réflexe : le demander *le jour J*", None, "check", "Le bon réflexe : le demander le jour de la vente."),
     CTA()])

add("C007", "acquisition", "Contrôle technique : moins de 6 mois pour vendre",
    "Pour vendre une voiture de plus de 4 ans, le contrôle technique doit dater de moins de 6 mois au moment de la vente. Sans lui, la carte grise ne peut pas être faite au nom de l'acheteur.",
    ["controletechnique", "voitureoccasion", "vendresavoiture"],
    [H("Contrôle technique *de plus de 6 mois* ?", "clock", "Votre contrôle technique a plus de six mois ? Attention si vous achetez ou vendez.", "Achat ou vente"),
     S("6 mois", "Durée de validité du CT *pour une vente*", "calendar", "Pour une vente, il doit dater de moins de six mois."),
     P("Pour les véhicules de *plus de 4 ans*", "Le procès-verbal est obligatoire dans le dossier de carte grise.", "car", "C'est obligatoire pour les véhicules de plus de quatre ans."),
     CTA()])

add("C008", "acquisition", "Certificat de situation administrative : à vérifier avant d'acheter",
    "Avant d'acheter une voiture d'occasion, demandez le certificat de situation administrative. Il indique si le véhicule est gagé ou fait l'objet d'une opposition, ce qui peut bloquer la carte grise.",
    ["nongage", "voitureoccasion", "achatvoiture"],
    [H("Voiture *gagée* = carte grise bloquée", "warn", "Une voiture gagée, et votre carte grise peut être bloquée.", "Achat d'occasion"),
     P("Demandez le *certificat de situation administrative*", "L'ancien « certificat de non-gage ».", "doc", "Demandez le certificat de situation administrative, l'ancien certificat de non-gage."),
     L("Il vous dit si", ["Le véhicule est gagé", "Une opposition existe", "Le véhicule est déclaré volé"], "Il indique si la voiture est gagée, si une opposition existe, ou si elle est déclarée volée."),
     CTA()])

add("C009", "acquisition", "Les régions où la carte grise coûte le moins cher en 2026",
    "Prix du cheval fiscal en 2026 : 30 € à Mayotte, 41 € en Guadeloupe, 43 € en Auvergne-Rhône-Alpes et en Hauts-de-France. Plusieurs régions appliquent le plafond légal de 60 €.",
    ["prixcartegrise", "chevalfiscal", "regions"],
    [H("Où la carte grise coûte *le moins cher* ?", "map", "Où la carte grise coûte-t-elle le moins cher en 2026 ?", "Tarifs 2026"),
     L("Le cheval fiscal *le moins cher*", ["Mayotte : 30 €", "Guadeloupe : 41 €", "Auvergne-Rhône-Alpes : 43 €", "Hauts-de-France : 43 €"], "Mayotte à trente euros, la Guadeloupe à quarante et un, l'Auvergne-Rhône-Alpes et les Hauts-de-France à quarante-trois."),
     P("Le plafond : *60 €*", "Bretagne, Grand Est, Normandie, PACA et d'autres y sont.", "euro", "Plusieurs régions sont au plafond de soixante euros."),
     CTA("Le prix de *votre* département", "Tarifs 2026 mis à jour", "Calculez le prix dans votre département sur cartegrise4x.fr.")])

add("C010", "acquisition", "Île-de-France : 68,95 € le cheval fiscal en 2026",
    "En Île-de-France, depuis 2026, une majoration de 14 € par cheval s'ajoute au tarif régional de 54,95 €, soit 68,95 € par cheval fiscal. Pour une 5 CV : 344,75 € de taxe régionale.",
    ["iledefrance", "paris", "prixcartegrise", "chevalfiscal"],
    [H("Île-de-France : la carte grise *la plus chère*", "map", "En Île-de-France, la carte grise a augmenté en 2026.", "Tarifs 2026"),
     S("68,95 €", "Le cheval fiscal en *Île-de-France*", "euro", "Le cheval fiscal y coûte soixante-huit euros quatre-vingt-quinze."),
     P("54,95 € + *14 €* de majoration", "Une majoration s'ajoute depuis 2026.", "doc", "Cinquante-quatre euros quatre-vingt-quinze, plus quatorze euros de majoration."),
     S("344,75 €", "Taxe régionale d'une *5 CV*", "car", "Pour une cinq chevaux, cela fait trois cent quarante-quatre euros soixante-quinze."),
     CTA()])

add("C011", "acquisition", "Corse : le cheval fiscal passe de 43 à 53 €",
    "Plus forte hausse de France en 2026 : en Corse, le cheval fiscal est passé de 43 € à 53 € au 1er mars 2026.",
    ["corse", "prixcartegrise", "chevalfiscal"],
    [H("Corse : *+10 €* par cheval", "map", "En Corse, la carte grise a pris dix euros par cheval.", "Tarifs 2026"),
     V("Prix du cheval fiscal", ("Avant mars 2026", "43 €"), ("Depuis le 1er mars 2026", "53 €"), "Quarante-trois euros avant mars deux mille vingt-six, cinquante-trois euros depuis."),
     S("+50 €", "Sur la taxe régionale d'une *5 CV*", "euro", "Pour une cinq chevaux, cinquante euros de plus."),
     CTA()])

add("C012", "acquisition", "Où trouver la puissance fiscale sur la carte grise",
    "La puissance fiscale (en chevaux) est indiquée case P.6 de la carte grise. C'est elle qui sert au calcul du prix.",
    ["chevalfiscal", "cartegrise", "astuce"],
    [H("Vos *chevaux fiscaux*, où les trouver ?", "doc", "Combien de chevaux fiscaux a votre voiture ? La réponse est sur la carte grise.", "Astuce"),
     S("P.6", "La case de la *puissance fiscale*", "doc", "Regardez la case P point six."),
     P("C'est elle qui fixe *le prix*", "Puissance fiscale × prix du cheval de votre région.", "euro", "C'est elle qui sert à calculer le prix."),
     CTA()])

add("C013", "acquisition", "Acheter à un particulier : 4 réflexes",
    "Achat d'une voiture à un particulier : vérifiez l'identité du vendeur sur la carte grise, le numéro VIN (case E), le certificat de situation administrative et le contrôle technique.",
    ["voitureoccasion", "achatvoiture", "leboncoin"],
    [H("Achat entre particuliers : *4 réflexes*", "car", "Vous achetez une voiture à un particulier ? Quatre réflexes.", "Avant de signer"),
     ST("Avant de signer", ["Le nom du vendeur = celui de la carte grise", "Le VIN (case E) = celui du véhicule", "Pas de gage ni d'opposition", "Contrôle technique de moins de 6 mois"], "Le vendeur est bien le titulaire. Le numéro de série correspond. Pas de gage. Et un contrôle technique récent."),
     CTA()])

add("C014", "acquisition", "Utilitaire : la taxe Y.2 de 34 €",
    "Vous achetez une camionnette (CTTE) de 3,5 t maximum ? Une taxe Y.2 de 34 € (formation professionnelle) s'ajoute au prix de la carte grise.",
    ["utilitaire", "artisan", "prixcartegrise"],
    [H("Utilitaire ? Une taxe *en plus*", "car", "Vous achetez un utilitaire ? Une taxe s'ajoute à la carte grise.", "Pros et artisans"),
     S("34 €", "Taxe *Y.2* pour une camionnette jusqu'à 3,5 t", "euro", "Trente-quatre euros de taxe Y deux, pour une camionnette jusqu'à trois tonnes et demie."),
     P("Elle s'ajoute *au reste*", "Taxe régionale + Y.4 + Y.5 + Y.2.", "doc", "Elle s'ajoute à la taxe régionale et aux taxes fixes."),
     CTA()])

add("C015", "acquisition", "Ce qui fait varier le prix de votre carte grise",
    "5 éléments font varier le prix d'une carte grise : la région, la puissance fiscale, l'âge du véhicule, son type et un éventuel malus.",
    ["prixcartegrise", "chevalfiscal"],
    [H("Pourquoi *votre* carte grise coûte ce prix ?", "question", "Pourquoi votre carte grise coûte ce prix-là ?", None),
     L("*5 critères*", ["Votre région", "La puissance fiscale", "L'âge du véhicule", "Le type de véhicule", "Un éventuel malus"], "La région. La puissance fiscale. L'âge du véhicule. Son type. Et un éventuel malus."),
     CTA()])

add("C016", "acquisition", "Qui paie la carte grise : l'acheteur ou le vendeur ?",
    "Lors d'une vente entre particuliers, c'est l'acheteur qui fait la carte grise à son nom et qui paie les taxes. Le vendeur, lui, déclare la cession dans les 15 jours.",
    ["voitureoccasion", "changementdetitulaire"],
    [H("Carte grise : *qui paie* ?", "question", "Vente de voiture : qui paie la carte grise ?", None),
     V(None, ("Le vendeur", "Déclare la cession dans les 15 jours"), ("L'acheteur", "Fait et paie la carte grise à son nom"), "Le vendeur déclare la vente. L'acheteur fait et paie la nouvelle carte grise."),
     CTA()])

add("C017", "acquisition", "Le certificat provisoire pour rouler tout de suite",
    "Dès que votre demande est enregistrée, un certificat provisoire vous permet de rouler en France en attendant votre carte grise définitive.",
    ["cartegrise", "voitureoccasion"],
    [H("Rouler *avant* de recevoir la carte grise ?", "car", "Vous pouvez rouler avant de recevoir votre carte grise.", None),
     P("Le *certificat provisoire*", "Remis dès l'enregistrement de votre demande.", "doc", "Grâce au certificat provisoire, remis dès l'enregistrement de votre demande."),
     P("Valable en *France*", "En attendant le titre définitif envoyé chez vous.", "house", "Il est valable en France, en attendant la carte grise envoyée chez vous."),
     CTA()])

add("C018", "acquisition", "Première voiture : la checklist carte grise",
    "Première voiture ? Pour la carte grise, il vous faut : une pièce d'identité, votre permis, un justificatif de domicile de moins de 6 mois, la carte grise barrée, le certificat de cession et le code de cession.",
    ["premierevoiture", "jeuneconducteur", "permis"],
    [H("Première voiture ? *La checklist*", "key", "Première voiture ? Voici la checklist pour la carte grise.", "Jeune conducteur"),
     L("Côté *vous*", ["Pièce d'identité", "Permis de conduire", "Justificatif de domicile de moins de 6 mois"], "De votre côté : une pièce d'identité, le permis, et un justificatif de domicile récent."),
     L("Côté *vendeur*", ["Carte grise barrée et signée", "Certificat de cession", "Code de cession"], "Du côté du vendeur : la carte grise barrée, le certificat de cession, et le code de cession."),
     CTA()])

add("C019", "acquisition", "7 CV en PACA : combien coûte la carte grise ?",
    "Exemple 2026 : une 7 CV de moins de 10 ans en Provence-Alpes-Côte d'Azur = 7 × 60 € = 420 € de taxe régionale, plus 13,76 € de taxes fixes, soit 433,76 € de taxes.",
    ["paca", "marseille", "prixcartegrise"],
    [H("7 CV en PACA : *combien* ?", "car", "Une sept chevaux en Provence-Alpes-Côte d'Azur, combien coûte la carte grise ?", "Exemple 2026"),
     ST("Le calcul", ["7 CV × 60 € = 420 €", "+ 11 € de taxe fixe", "+ 2,76 € d'acheminement"], "Sept fois soixante euros, plus onze euros, plus deux euros soixante-seize."),
     S("433,76 €", "De taxes pour une *7 CV* de moins de 10 ans", "euro", "Soit quatre cent trente-trois euros soixante-seize de taxes."),
     CTA()])

add("C020", "acquisition", "Hauts-de-France : 43 € le cheval fiscal",
    "En Hauts-de-France, le cheval fiscal est passé de 42 € à 43 € au 1er avril 2026 : à égalité avec Auvergne-Rhône-Alpes pour le tarif le plus bas de métropole.",
    ["hautsdefrance", "lille", "prixcartegrise"],
    [H("Hauts-de-France : *parmi les moins chers*", "map", "Vous habitez dans les Hauts-de-France ? Votre carte grise est parmi les moins chères.", "Tarifs 2026"),
     S("43 €", "Le cheval fiscal depuis le *1er avril 2026*", "euro", "Le cheval fiscal y coûte quarante-trois euros depuis avril deux mille vingt-six."),
     S("215 €", "Taxe régionale d'une *5 CV*", "car", "Soit deux cent quinze euros pour une cinq chevaux."),
     CTA()])

add("C021", "acquisition", "Carte grise moto : même démarche qu'une voiture",
    "Vous achetez une moto d'occasion ? La démarche de changement de titulaire est la même que pour une voiture : 1 mois, certificat de cession, carte grise barrée.",
    ["moto", "motooccasion", "changementdetitulaire"],
    [H("Une *moto* d'occasion ?", "moto", "Vous achetez une moto d'occasion ? La carte grise suit les mêmes règles.", "Motards"),
     L("Les *mêmes règles*", ["1 mois pour la faire à votre nom", "Certificat de cession", "Carte grise barrée et signée"], "Un mois pour la faire à votre nom, le certificat de cession, et la carte grise barrée."),
     CTA()])

add("C022", "acquisition", "Achat en fin de mois : calculez bien votre délai",
    "Achetée le 31 octobre ? Le délai d'un mois court à partir de la date de vente indiquée sur le certificat de cession. Ne le laissez pas filer.",
    ["voitureoccasion", "delai"],
    [H("Achetée le *31* ? Attention", "calendar", "Vous avez acheté votre voiture en fin de mois ? Attention au délai.", None),
     P("Le compteur part de la *date de vente*", "Celle inscrite sur le certificat de cession.", "doc", "Le délai d'un mois commence à la date inscrite sur le certificat de cession."),
     P("Faites-la *dès la première semaine*", "Vous gardez de la marge en cas de pièce manquante.", "check", "Le bon réflexe : faites-la dès la première semaine."),
     CTA()])

add("C023", "acquisition", "Le vendeur n'a pas déclaré la cession : que faire ?",
    "Sans déclaration de cession, pas de code de cession. Demandez au vendeur de déclarer la vente : c'est une obligation dans les 15 jours.",
    ["codedecession", "voitureoccasion", "declarationdecession"],
    [H("Pas de *code de cession* ?", "key", "Le vendeur ne vous a pas donné de code de cession ?", "Problème fréquent"),
     P("Le vendeur doit *déclarer la vente*", "C'est obligatoire, dans les 15 jours.", "swap", "Il doit déclarer la vente. C'est obligatoire, dans les quinze jours."),
     P("Le code arrive *ensuite*", "Il vous le transmet pour votre carte grise.", "check", "Le code de cession arrive ensuite, et il vous le transmet."),
     CTA()])

add("C024", "acquisition", "Voiture importée : les pièces en plus",
    "Une voiture achetée à l'étranger demande des pièces supplémentaires pour l'immatriculation en France, notamment le quitus fiscal et un justificatif de conformité.",
    ["import", "voitureimportee", "allemagne"],
    [H("Voiture achetée *à l'étranger* ?", "plate", "Vous avez acheté votre voiture à l'étranger ?", "Import"),
     L("Des pièces *en plus*", ["Quitus fiscal", "Justificatif de conformité", "Carte grise étrangère"], "Il faut des pièces en plus : le quitus fiscal, un justificatif de conformité, et la carte grise étrangère."),
     CTA("Immatriculation *import*", "On vous indique les pièces selon votre cas", "Calculez votre prix sur cartegrise4x.fr.")])

add("C025", "acquisition", "Électrique : le tarif dépend de la région",
    "Carte grise d'une voiture électrique : l'exonération n'est plus automatique partout, chaque région fixe sa règle. Vérifiez le tarif de votre département avant d'acheter.",
    ["voitureelectrique", "electrique", "prixcartegrise"],
    [H("Électrique : carte grise *gratuite* ?", "car", "Une voiture électrique, la carte grise est gratuite ? Plus forcément.", "Électrique"),
     P("Chaque *région* décide", "Exonération totale, partielle, ou tarif plein.", "map", "Aujourd'hui, chaque région décide de sa règle."),
     P("Vérifiez *avant d'acheter*", None, "check", "Vérifiez le tarif avant d'acheter."),
     CTA("Le tarif *électrique* chez vous", "Selon votre département", "Calculez votre prix sur cartegrise4x.fr.")])

add("C026", "acquisition", "Combien de chevaux fiscaux a votre voiture ?",
    "Citadine, compacte, SUV : la puissance fiscale change tout au prix de la carte grise. Une citadine est souvent autour de 4 à 5 CV, un SUV peut dépasser 7 CV. Vérifiez la case P.6.",
    ["chevalfiscal", "prixcartegrise"],
    [H("Chaque *cheval* se paie", "car", "Sur une carte grise, chaque cheval fiscal se paie.", None),
     V("À 60 € le cheval", ("Citadine 4 CV", "240 € de taxe régionale"), ("SUV 8 CV", "480 € de taxe régionale"), "À soixante euros le cheval, une quatre chevaux paie deux cent quarante euros, une huit chevaux quatre cent quatre-vingts."),
     CTA()])

add("C027", "acquisition", "Déménagement + achat de voiture : une seule démarche",
    "Vous déménagez et achetez une voiture en même temps ? La nouvelle carte grise est faite directement à votre nouvelle adresse.",
    ["demenagement", "voitureoccasion"],
    [H("Nouvelle maison *et* nouvelle voiture ?", "house", "Vous déménagez et vous achetez une voiture en même temps ?", None),
     P("Une seule *carte grise*", "Faite directement à votre nouvelle adresse.", "doc", "Une seule carte grise, faite directement à votre nouvelle adresse."),
     P("Le tarif : celui de votre *nouveau département*", None, "map", "Avec le tarif de votre nouveau département."),
     CTA()])

add("C028", "acquisition", "Acheter une voiture : le budget oublié",
    "Prix de la voiture, assurance, plein... et la carte grise. Pensez à l'intégrer à votre budget dès le départ : selon la région et la puissance, elle peut dépasser 400 €.",
    ["budget", "voitureoccasion", "achatvoiture"],
    [H("Le coût que *tout le monde oublie*", "euro", "Quand on achète une voiture, il y a un coût que tout le monde oublie.", "Budget voiture"),
     L("Votre budget", ["Le prix de la voiture", "L'assurance", "Le plein", "✗ La carte grise"], "Le prix, l'assurance, le plein, et la carte grise."),
     P("Elle peut dépasser *400 €*", "Selon votre région et la puissance du véhicule.", "euro", "Selon la région et la puissance, elle peut dépasser quatre cents euros."),
     CTA("Connaissez le prix *avant d'acheter*", "Simulation gratuite", "Calculez votre prix avant d'acheter sur cartegrise4x.fr.")])

# ======================= PÉDAGOGIE ============================================================
add("C029", "pedagogie", "Déclaration de cession : 15 jours pour le vendeur",
    "Vous vendez votre voiture ? Vous avez 15 jours pour déclarer la cession. Elle vous protège des amendes et des infractions commises après la vente.",
    ["declarationdecession", "vendresavoiture"],
    [H("Vous vendez ? *15 jours* chrono", "clock", "Vous vendez votre voiture ? Vous avez quinze jours.", "Vendeurs"),
     S("15 jours", "Pour *déclarer la cession*", "calendar", "Quinze jours pour déclarer la cession."),
     P("Elle vous *protège*", "Amendes et infractions après la vente ne sont plus pour vous.", "shield", "Elle vous protège des amendes reçues après la vente."),
     CTA("Déclarez *votre cession* en ligne", "Simple et rapide", "Déclarez votre cession sur cartegrise4x.fr.")])

add("C030", "pedagogie", "Certificat de cession : l'heure de la vente compte",
    "Sur le certificat de cession, indiquez la date ET l'heure de la vente. Si un excès de vitesse est flashé le jour même, c'est l'heure qui détermine qui était responsable.",
    ["certificatdecession", "vendresavoiture", "astuce"],
    [H("Le détail qui peut vous *coûter un PV*", "warn", "Sur le certificat de cession, un détail peut vous coûter une amende.", None),
     P("Notez *l'heure* de la vente", "Pas seulement la date.", "clock", "Notez l'heure de la vente, pas seulement la date."),
     P("Flash le jour même ?", "L'heure dit qui conduisait : le vendeur ou l'acheteur.", "car", "En cas de flash le jour même, l'heure indique qui était responsable."),
     CTA()])

add("C031", "pedagogie", "Comment barrer une carte grise",
    "Pour vendre votre voiture, barrez la carte grise d'un trait, inscrivez « Vendu le … à … (heure) » et signez.",
    ["vendresavoiture", "cartegrise", "tuto"],
    [H("Barrer sa carte grise : *la bonne méthode*", "doc", "Vous vendez votre voiture ? Voici comment barrer la carte grise.", "Tuto"),
     ST("Les 3 gestes", ["Un trait en diagonale", "« Vendu le … à … » avec l'heure", "Votre signature"], "Un trait en diagonale. La mention vendu le, à, avec l'heure. Et votre signature."),
     CTA()])

add("C032", "pedagogie", "Changement d'adresse : 1 mois pour mettre à jour",
    "Vous avez déménagé ? Vous avez 1 mois pour mettre à jour l'adresse de votre carte grise.",
    ["demenagement", "changementdadresse"],
    [H("Vous avez *déménagé* ?", "house", "Vous avez déménagé récemment ?", None),
     S("1 mois", "Pour mettre à jour *l'adresse* de la carte grise", "calendar", "Vous avez un mois pour changer l'adresse sur votre carte grise."),
     P("Sinon, *amende* possible", "Et vos courriers officiels partent à l'ancienne adresse.", "warn", "Sinon, une amende est possible, et vos courriers partent à l'ancienne adresse."),
     CTA("Changez *votre adresse* en ligne", None, "Changez votre adresse sur cartegrise4x.fr.")])

add("C033", "pedagogie", "Changement d'adresse : l'étiquette 3 fois maximum",
    "Après un changement d'adresse, vous recevez une étiquette à coller sur la carte grise. Au bout de 3 étiquettes, la 4e adresse donne lieu à une nouvelle carte grise.",
    ["changementdadresse", "demenagement"],
    [H("Changement d'adresse : *une étiquette*", "doc", "Quand vous changez d'adresse, vous recevez une simple étiquette.", "Bon à savoir"),
     S("3", "Étiquettes *maximum* sur une carte grise", "doc", "On peut en coller trois au maximum."),
     P("Au *4e* déménagement", "Une nouvelle carte grise est éditée.", "house", "Au quatrième changement, une nouvelle carte grise est éditée."),
     CTA()])

add("C034", "pedagogie", "Carte grise perdue ou volée : le duplicata",
    "Carte grise perdue ou volée ? Il faut demander un duplicata. En cas de vol, une déclaration de vol est nécessaire.",
    ["duplicata", "cartegrise"],
    [H("Carte grise *perdue* ?", "question", "Vous avez perdu votre carte grise ?", None),
     V("Deux cas", ("Perte", "Déclaration de perte, puis demande de duplicata"), ("Vol", "Déclaration de vol, puis demande de duplicata"), "En cas de perte comme de vol, une déclaration, puis un duplicata."),
     CTA("Demandez *votre duplicata*", None, "Faites votre demande sur cartegrise4x.fr.")])

add("C035", "pedagogie", "Les 3 cerfa à connaître",
    "Les 3 cerfa de la carte grise : 13750 (demande d'immatriculation), 15776 (certificat de cession) et 13757 (mandat d'immatriculation).",
    ["cerfa", "demarches"],
    [H("*3 cerfa* à connaître", "doc", "Carte grise : trois cerfa à connaître.", None),
     L("Les numéros", ["13750 : demande d'immatriculation", "15776 : certificat de cession", "13757 : mandat"], "Le treize sept cent cinquante pour la demande. Le quinze sept cent soixante-seize pour la cession. Le treize sept cent cinquante-sept pour le mandat."),
     P("Bonne nouvelle", "Chez CarteGrise4x, ils sont *pré-remplis*.", "check", "Bonne nouvelle : chez nous, ils sont pré-remplis."),
     CTA()])

add("C036", "pedagogie", "Le mandat cerfa 13757, à quoi sert-il ?",
    "Le mandat (cerfa 13757) autorise un professionnel habilité à faire la démarche de carte grise en votre nom.",
    ["cerfa", "mandat"],
    [H("Pourquoi on vous fait *signer un mandat* ?", "doc", "Pourquoi on vous demande de signer un mandat ?", None),
     P("Le *cerfa 13757*", "Il autorise un professionnel habilité à agir pour vous.", "shield", "Le cerfa treize sept cent cinquante-sept autorise un professionnel habilité à faire la démarche pour vous."),
     P("C'est *obligatoire*", "Pour toute démarche faite par un professionnel.", "check", "Il est obligatoire pour toute démarche faite par un professionnel."),
     CTA()])

add("C037", "pedagogie", "Justificatif de domicile : moins de 6 mois",
    "Pour votre carte grise, le justificatif de domicile doit dater de moins de 6 mois : facture d'énergie, d'internet, avis d'imposition, quittance de loyer d'un professionnel...",
    ["justificatif", "demarches"],
    [H("Votre justificatif est *trop vieux* ?", "house", "Votre justificatif de domicile est peut-être trop ancien.", None),
     S("6 mois", "Âge maximum du *justificatif de domicile*", "calendar", "Il doit dater de moins de six mois."),
     L("Exemples acceptés", ["Facture d'énergie", "Facture internet ou téléphone", "Avis d'imposition"], "Une facture d'énergie, d'internet, ou un avis d'imposition."),
     CTA()])

add("C038", "pedagogie", "Mythe : « On a 3 mois pour faire la carte grise »",
    "Faux ! Après l'achat d'un véhicule d'occasion, vous avez 1 mois, pas 3, pour faire la carte grise à votre nom.",
    ["mythe", "voitureoccasion"],
    [H("« On a *3 mois* » ?", "question", "On a trois mois pour faire sa carte grise ? Vrai ou faux ?", "Vrai ou faux"),
     V(None, ("Mythe", "3 mois après l'achat"), ("Réalité", "1 mois après la date de vente"), "Faux. Vous avez un mois après la date de vente."),
     CTA()])

add("C039", "pedagogie", "Mythe : « C'est au vendeur de faire la carte grise »",
    "Faux ! Le vendeur déclare la cession. C'est l'acheteur qui fait la nouvelle carte grise à son nom.",
    ["mythe", "voitureoccasion"],
    [H("« C'est au *vendeur* de la faire » ?", "question", "C'est au vendeur de faire la carte grise ? Vrai ou faux ?", "Vrai ou faux"),
     V(None, ("Mythe", "Le vendeur fait la carte grise"), ("Réalité", "L'acheteur la fait à son nom"), "Faux. C'est l'acheteur qui fait la carte grise à son nom."),
     CTA()])

add("C040", "pedagogie", "Site privé ou site officiel : ce qu'il faut savoir",
    "La démarche de carte grise est possible sans frais de service sur le site officiel de France Titres. Un professionnel habilité comme CarteGrise4x propose un accompagnement payant : vérification du dossier et cerfa pré-remplis. Service privé, non affilié à l'ANTS.",
    ["transparence", "ants", "francetitres"],
    [H("Site privé ou officiel : *la vérité*", "shield", "Site privé ou site officiel pour sa carte grise ? On vous dit tout.", "Transparence"),
     V(None, ("Site officiel", "Sans frais de service, vous faites tout vous-même"), ("CarteGrise4x", "Service payant : dossier vérifié, cerfa pré-remplis"), "Sur le site officiel, c'est sans frais de service et vous faites tout vous-même. Chez nous, vous payez un accompagnement."),
     P("Les *taxes* sont les mêmes", "Fixées par l'État et votre région.", "euro", "Les taxes, elles, sont les mêmes partout."),
     CTA("À vous de *choisir*", "Service privé, non affilié à l'ANTS", "À vous de choisir. Calculez votre prix sur cartegrise4x.fr.")])

add("C041", "pedagogie", "Lire sa carte grise : les cases utiles",
    "Les cases à connaître : A (immatriculation), B (date de 1re immatriculation), E (numéro VIN), P.6 (puissance fiscale), V.7 (CO2).",
    ["cartegrise", "tuto"],
    [H("Votre carte grise *décodée*", "doc", "Votre carte grise, décodée en quelques secondes.", None),
     L("Les cases utiles", ["A : immatriculation", "B : 1re immatriculation", "E : numéro VIN", "P.6 : puissance fiscale", "V.7 : émissions de CO2"], "A, l'immatriculation. B, la première mise en circulation. E, le numéro de série. P six, la puissance fiscale. V sept, le CO2."),
     CTA()])

add("C042", "pedagogie", "Le numéro VIN : vérifiez-le avant d'acheter",
    "Le numéro VIN (case E de la carte grise) est l'identifiant unique du véhicule. Il doit correspondre à celui gravé sur la voiture.",
    ["vin", "voitureoccasion", "arnaque"],
    [H("Le contrôle *anti-arnaque* en 30 s", "shield", "Un contrôle anti-arnaque en trente secondes avant d'acheter.", None),
     P("Le *VIN* case E", "17 caractères, uniques à chaque véhicule.", "doc", "Le numéro de série, case E, dix-sept caractères uniques."),
     P("Comparez-le à *la voiture*", "Souvent visible au pare-brise ou sur le châssis.", "car", "Comparez-le à celui de la voiture, souvent visible au pare-brise."),
     CTA()])

add("C043", "pedagogie", "Retard de carte grise : jusqu'à 750 € d'amende",
    "Ne pas faire la carte grise à son nom dans le mois est une contravention de 4e classe : 135 € d'amende forfaitaire, jusqu'à 750 €.",
    ["amende", "voitureoccasion"],
    [H("Carte grise en retard ? *Jusqu'à 750 €*", "warn", "Carte grise pas faite dans le mois ? Attention à l'amende.", "Amende"),
     S("135 €", "Amende *forfaitaire* (4e classe)", "euro", "L'amende forfaitaire est de cent trente-cinq euros."),
     S("750 €", "Montant *maximum*", "warn", "Elle peut monter jusqu'à sept cent cinquante euros."),
     CTA("Évitez l'amende : *faites-la maintenant*", None, "Faites votre carte grise sur cartegrise4x.fr.")])

add("C044", "pedagogie", "Les erreurs qui bloquent un dossier",
    "Les erreurs qui bloquent une carte grise : photo illisible, signature manquante, justificatif trop ancien, contrôle technique expiré, nom différent entre les documents.",
    ["erreurs", "demarches"],
    [H("*5 erreurs* qui bloquent votre dossier", "cross", "Cinq erreurs qui bloquent votre dossier de carte grise.", None),
     L("À éviter", ["✗ Photo de document illisible", "✗ Signature manquante", "✗ Justificatif de plus de 6 mois", "✗ Contrôle technique expiré", "✗ Nom différent selon les pièces"], "Une photo illisible. Une signature manquante. Un justificatif trop ancien. Un contrôle technique expiré. Un nom différent selon les pièces."),
     P("Notre équipe *vérifie avant*", None, "check", "Notre équipe vérifie votre dossier avant la saisie."),
     CTA()])

add("C045", "pedagogie", "Carte grise à deux noms : le cotitulaire",
    "Une carte grise peut être faite à deux noms : un titulaire et un cotitulaire. Les deux doivent signer la demande.",
    ["couple", "cartegrise"],
    [H("Carte grise *à deux noms* ?", "doc", "On peut mettre une carte grise à deux noms ?", None),
     P("Oui : *titulaire + cotitulaire*", "Pratique pour un couple ou une famille.", "check", "Oui : un titulaire et un cotitulaire."),
     P("Les deux *signent*", "Chacun fournit sa pièce d'identité.", "doc", "Les deux signent et fournissent leur pièce d'identité."),
     CTA()])

add("C046", "pedagogie", "Vignette Crit'Air : liée à la carte grise",
    "La vignette Crit'Air est attribuée selon les informations de la carte grise. Elle est obligatoire pour circuler dans les zones à faibles émissions (ZFE) concernées.",
    ["critair", "zfe"],
    [H("Crit'Air : *vous l'avez* ?", "shield", "Avez-vous votre vignette Crit'Air ?", "ZFE"),
     P("Calculée d'après *la carte grise*", "Énergie et date de 1re immatriculation.", "doc", "Elle dépend des informations de votre carte grise."),
     P("Obligatoire en *ZFE*", "Dans les zones concernées.", "warn", "Elle est obligatoire dans les zones à faibles émissions concernées."),
     CTA("Commandez *votre Crit'Air*", None, "Commandez-la avec votre démarche sur cartegrise4x.fr.")])

add("C047", "pedagogie", "La plaque suit la voiture à vie",
    "Depuis 2009, le numéro d'immatriculation est attribué au véhicule à vie. Il ne change pas quand vous achetez la voiture ou déménagez.",
    ["plaque", "immatriculation"],
    [H("Nouvelle voiture = *nouvelles plaques* ?", "plate", "Vous achetez une voiture : faut-il changer les plaques ?", None),
     P("Non : le numéro suit *le véhicule*", "Depuis 2009, à vie.", "plate", "Non. Depuis deux mille neuf, le numéro suit le véhicule à vie."),
     P("Même si vous *déménagez*", None, "house", "Même si vous déménagez."),
     CTA()])

add("C048", "pedagogie", "Vendre sa voiture : les documents à remettre",
    "Vous vendez ? Remettez à l'acheteur : la carte grise barrée et signée, un exemplaire du certificat de cession, le code de cession, le contrôle technique de moins de 6 mois et le certificat de situation administrative.",
    ["vendresavoiture", "checklist"],
    [H("Vous vendez ? *À remettre* à l'acheteur", "swap", "Vous vendez votre voiture ? Voici ce que vous devez remettre.", "Vendeurs"),
     L("La liste", ["Carte grise barrée et signée", "Certificat de cession", "Code de cession", "CT de moins de 6 mois", "Certificat de situation administrative"], "La carte grise barrée, le certificat de cession, le code de cession, le contrôle technique récent, et le certificat de situation administrative."),
     CTA("Déclarez *votre vente*", None, "Déclarez votre vente sur cartegrise4x.fr.")])

add("C049", "pedagogie", "Gardez votre exemplaire du certificat de cession",
    "Vendeur : gardez toujours un exemplaire du certificat de cession signé. C'est votre preuve en cas d'amende ou de litige après la vente.",
    ["certificatdecession", "vendresavoiture"],
    [H("Vendeur : *ne jetez pas* ce papier", "doc", "Vendeur, ne jetez surtout pas ce papier.", None),
     P("Votre exemplaire du *certificat de cession*", "Signé par vous et l'acheteur.", "doc", "Votre exemplaire du certificat de cession, signé par les deux."),
     P("Votre *preuve*", "En cas d'amende ou de litige après la vente.", "shield", "C'est votre preuve en cas d'amende ou de litige."),
     CTA()])

add("C050", "pedagogie", "Que contient le prix d'une carte grise ?",
    "Le prix d'une carte grise comprend : la taxe régionale (chevaux fiscaux), la taxe fixe Y.4 de 11 €, la redevance d'acheminement Y.5 de 2,76 €, et parfois un malus ou la taxe Y.2 des utilitaires.",
    ["prixcartegrise", "taxe"],
    [H("Où va *votre argent* ?", "euro", "Quand vous payez une carte grise, où va votre argent ?", None),
     L("Les taxes", ["Taxe régionale : à la région", "Taxe fixe Y.4 : 11 €", "Acheminement Y.5 : 2,76 €", "Malus éventuel"], "La taxe régionale, la taxe fixe de onze euros, l'acheminement à deux euros soixante-seize, et un éventuel malus."),
     CTA()])

add("C051", "pedagogie", "Contre-visite : le délai change",
    "Si votre contrôle technique a donné lieu à une contre-visite, la vente demande une contre-visite de moins de 2 mois.",
    ["controletechnique", "contrevisite", "vendresavoiture"],
    [H("Contre-visite ? *Autre délai*", "clock", "Votre contrôle technique a donné une contre-visite ? Le délai change.", None),
     V("Pour vendre", ("CT sans contre-visite", "Moins de 6 mois"), ("Avec contre-visite", "Contre-visite de moins de 2 mois"), "Sans contre-visite, moins de six mois. Avec contre-visite, la contre-visite doit dater de moins de deux mois."),
     CTA()])

add("C052", "pedagogie", "Plus de carte grise en préfecture depuis 2017",
    "Depuis 2017, les préfectures ne délivrent plus les cartes grises au guichet. Toutes les démarches se font en ligne.",
    ["prefecture", "demarches"],
    [H("La préfecture ? *Plus de guichet*", "house", "Vous pensiez aller en préfecture pour votre carte grise ?", None),
     S("2017", "Fin des guichets *carte grise* en préfecture", "calendar", "Depuis deux mille dix-sept, il n'y a plus de guichet carte grise en préfecture."),
     P("Tout se fait *en ligne*", "Sur le site officiel ou avec un professionnel habilité.", "phone", "Tout se fait en ligne, sur le site officiel ou avec un professionnel habilité."),
     CTA()])

add("C053", "pedagogie", "Décès du titulaire : que faire de la voiture ?",
    "Après le décès du titulaire, les héritiers doivent mettre la carte grise à leur nom ou déclarer la vente du véhicule s'ils le vendent.",
    ["succession", "demarches"],
    [H("Voiture d'un *proche décédé*", "doc", "Que faire de la voiture d'un proche décédé ?", None),
     V("Deux options", ("La garder", "Carte grise au nom de l'héritier"), ("La vendre", "Vente et déclaration de cession"), "Soit vous la gardez, avec une carte grise à votre nom. Soit vous la vendez, avec une déclaration de cession."),
     CTA("On vous *accompagne*", "Pièces indiquées selon votre situation", "Calculez votre prix sur cartegrise4x.fr.")])

add("C054", "pedagogie", "Rouler sans carte grise à jour : les risques",
    "Rouler sans carte grise à son nom au-delà d'un mois, c'est risquer une amende et des complications avec votre assurance en cas de sinistre.",
    ["amende", "assurance"],
    [H("Carte grise pas à jour : *les risques*", "warn", "Vous roulez avec une carte grise qui n'est pas à votre nom ?", None),
     L("Ce que vous risquez", ["Amende de 4e classe", "Courriers et PV au mauvais nom", "Complications avec l'assurance"], "Une amende. Des courriers au mauvais nom. Et des complications avec l'assurance."),
     CTA()])

add("C055", "pedagogie", "Véhicule neuf : qui fait la carte grise ?",
    "Pour un véhicule neuf, le concessionnaire fait souvent la carte grise. Si ce n'est pas le cas, vous pouvez la faire avec un professionnel habilité.",
    ["voitureneuve", "concession"],
    [H("Voiture *neuve* : qui fait la carte grise ?", "car", "Vous achetez une voiture neuve. Qui fait la carte grise ?", None),
     P("Souvent le *concessionnaire*", "C'est inclus dans la vente dans la plupart des cas.", "check", "Le plus souvent, c'est le concessionnaire."),
     P("Sinon, *vous*", "Avec le certificat de conformité et la facture.", "doc", "Sinon, c'est vous, avec le certificat de conformité et la facture."),
     CTA()])

add("C056", "pedagogie", "Ce qu'on ne vous dit pas sur le certificat provisoire",
    "Le certificat provisoire vous permet de circuler en France pendant 1 mois, le temps de recevoir votre carte grise définitive. Gardez-le dans la voiture.",
    ["cartegrise", "astuce"],
    [H("Le papier à garder *dans la boîte à gants*", "doc", "Le papier à garder dans la boîte à gants.", None),
     S("1 mois", "De validité pour le *certificat provisoire*", "calendar", "Le certificat provisoire est valable un mois."),
     P("Uniquement en *France*", "En attendant votre carte grise définitive.", "map", "Uniquement en France, en attendant la carte grise définitive."),
     CTA()])

# ======================= CONVERSION ===========================================================
add("C057", "conversion", "Votre carte grise en 4 étapes",
    "Votre carte grise en 4 étapes : 1. calculez votre prix, 2. remplissez un seul formulaire, 3. payez en 1 ou 4 fois selon éligibilité, 4. envoyez vos pièces : nous saisissons votre dossier.",
    ["tuto", "cartegriseenligne"],
    [H("Carte grise : *4 étapes*, c'est tout", "phone", "Votre carte grise, en quatre étapes seulement.", None),
     ST("Comment ça marche", ["Calculez votre prix", "Remplissez un seul formulaire", "Payez en 1 ou 4 fois", "Envoyez vos pièces"], "Calculez votre prix. Remplissez un seul formulaire. Payez en une ou quatre fois. Envoyez vos pièces."),
     CREDIT_CTA()], credit=True)

add("C058", "conversion", "Payer sa carte grise en 4 fois",
    "Votre carte grise payable en 4 fois avec PayPal ou Klarna sur la page de paiement, selon éligibilité. Seule la 1re échéance est prélevée le jour de la commande.",
    ["paiementen4fois", "budget"],
    [H("La carte grise *en 4 fois*", "cards", "Et si vous payiez votre carte grise en quatre fois ?", None),
     P("Avec *PayPal ou Klarna*", "Sur la page de paiement, selon éligibilité.", "cards", "Avec PayPal ou Klarna, selon éligibilité."),
     P("*1re échéance* le jour de la commande", "Les suivantes tous les 30 jours.", "calendar", "Seule la première échéance est prélevée le jour de la commande."),
     CREDIT_CTA()], credit=True)

add("C059", "conversion", "Prix affiché tout compris, selon votre département",
    "Sur CarteGrise4x, le prix est calculé selon le tarif de votre département et affiché tout compris avant le paiement : taxes et frais de service.",
    ["prixcartegrise", "transparence"],
    [H("Le prix *final*, avant de payer", "euro", "Vous voyez le prix final avant de payer.", None),
     L("Le prix inclut", ["Les taxes de votre région", "Les taxes fixes", "Nos frais de service"], "Le prix inclut les taxes de votre région, les taxes fixes, et nos frais de service."),
     P("*Aucune surprise*", "Tout est affiché avant la validation.", "check", "Tout est affiché avant la validation."),
     CTA()])

add("C060", "conversion", "Dossier complet traité sous 12 h ouvrées",
    "Chez CarteGrise4x, un dossier complet est traité sous 12 h ouvrées.",
    ["rapide", "cartegriseenligne"],
    [H("Dossier traité *sous 12 h ouvrées*", "clock", "Votre dossier complet, traité sous douze heures ouvrées.", None),
     S("12 h", "Dossier complet traité *sous 12 h ouvrées*", "clock", "Dossier complet traité sous douze heures ouvrées."),
     P("Puis le *certificat provisoire*", "Dès l'enregistrement de votre demande.", "doc", "Puis vous recevez le certificat provisoire dès l'enregistrement."),
     CTA()])

add("C061", "conversion", "Professionnel habilité SIV",
    "CarteGrise4x est un professionnel habilité SIV : nous saisissons directement votre demande dans le système d'immatriculation des véhicules. Service privé, non affilié à l'ANTS.",
    ["habilite", "siv"],
    [H("Qui saisit *votre dossier* ?", "shield", "Qui saisit votre demande de carte grise ?", None),
     P("Un professionnel *habilité SIV*", "Autorisé à saisir dans le système d'immatriculation.", "shield", "Un professionnel habilité S I V, autorisé à saisir votre demande."),
     P("Service *privé*", "Non affilié à l'ANTS.", "check", "Nous sommes un service privé, non affilié à l'A N T S."),
     CTA()])

add("C062", "conversion", "Les cerfa pré-remplis pour vous",
    "Plus besoin de chercher le bon cerfa : chez CarteGrise4x, vous remplissez un seul formulaire et les cerfa sont pré-remplis.",
    ["cerfa", "simplicite"],
    [H("Les cerfa ? *On s'en occupe*", "doc", "Les cerfa, c'est compliqué ? On s'en occupe.", None),
     V(None, ("Seul", "Trouver le bon cerfa, le remplir, le scanner"), ("Avec nous", "Un formulaire, cerfa pré-remplis"), "Seul, il faut trouver le bon cerfa et le remplir. Avec nous, un seul formulaire, et les cerfa sont pré-remplis."),
     CTA()])

add("C063", "conversion", "Une équipe vérifie votre dossier",
    "Avant la saisie, notre équipe vérifie vos pièces pour éviter un refus ou un blocage.",
    ["accompagnement", "cartegriseenligne"],
    [H("Votre dossier *vérifié* avant envoi", "check", "Votre dossier est vérifié avant d'être saisi.", None),
     L("On vérifie", ["La lisibilité des pièces", "Les signatures", "La validité du contrôle technique", "Le justificatif de domicile"], "On vérifie la lisibilité, les signatures, le contrôle technique, et le justificatif de domicile."),
     CTA()])

add("C064", "conversion", "Sans vous déplacer, depuis votre téléphone",
    "Votre carte grise sans vous déplacer : formulaire, paiement et envoi des pièces se font en ligne, depuis votre téléphone.",
    ["cartegriseenligne", "mobile"],
    [H("Votre carte grise *depuis le canapé*", "phone", "Votre carte grise depuis votre canapé.", None),
     L("Tout en ligne", ["Le formulaire", "Le paiement", "L'envoi des pièces"], "Le formulaire, le paiement, l'envoi des pièces : tout se fait en ligne."),
     P("La carte grise arrive *chez vous*", None, "house", "Et la carte grise arrive chez vous."),
     CTA()])

add("C065", "conversion", "Une carte grise à 400 € ? Étalez le paiement",
    "Une carte grise à 400 € ? Avec le paiement en 4 fois (PayPal ou Klarna, selon éligibilité), cela fait 4 échéances de 100 €. Seule la 1re est prélevée le jour de la commande.",
    ["paiementen4fois", "budget"],
    [H("400 € d'un coup ? *Ou 4 × 100 €*", "cards", "Quatre cents euros d'un coup ? Ou quatre fois cent euros.", "Exemple"),
     S("4 × 100 €", "Pour une carte grise à *400 €*", "cards", "Pour une carte grise à quatre cents euros, quatre échéances de cent euros."),
     P("Selon *éligibilité*", "PayPal ou Klarna décident de l'acceptation.", "shield", "Sous réserve d'acceptation par PayPal ou Klarna."),
     CREDIT_CTA()], credit=True)

add("C066", "conversion", "Déclaration de cession en ligne",
    "Vous vendez votre voiture ? Faites votre déclaration de cession en ligne avec CarteGrise4x et récupérez le code de cession pour l'acheteur.",
    ["declarationdecession", "vendresavoiture"],
    [H("Déclarer *la vente* de sa voiture", "swap", "Vous avez vendu votre voiture ? Déclarez la vente en ligne.", "Vendeurs"),
     ST("Avec nous", ["Remplissez le formulaire", "Joignez le certificat de cession", "Recevez le code de cession"], "Remplissez le formulaire. Joignez le certificat de cession. Recevez le code de cession."),
     CTA("Déclarez *votre cession*", None, "Déclarez votre cession sur cartegrise4x.fr.")])

add("C067", "conversion", "Changement d'adresse en ligne",
    "Vous avez déménagé ? Mettez à jour l'adresse de votre carte grise en ligne, sans vous déplacer.",
    ["changementdadresse", "demenagement"],
    [H("Déménagé ? *Mettez à jour* en 3 min", "house", "Vous avez déménagé ? Mettez à jour votre carte grise.", None),
     ST("En ligne", ["Votre nouvelle adresse", "Un justificatif de domicile", "Votre carte grise actuelle"], "Votre nouvelle adresse, un justificatif de domicile, et votre carte grise actuelle."),
     CTA("Changez *d'adresse*", None, "Changez votre adresse sur cartegrise4x.fr.")])

add("C068", "conversion", "Calculer le prix de sa carte grise en 30 secondes",
    "Calculez le prix de votre carte grise en 30 secondes : département, puissance fiscale, date de 1re immatriculation et type de démarche.",
    ["prixcartegrise", "simulateur"],
    [H("Votre prix en *30 secondes*", "clock", "Le prix de votre carte grise en trente secondes.", None),
     ST("Il vous faut", ["Votre département", "La puissance fiscale (P.6)", "La date de 1re immatriculation (B)", "Le type de démarche"], "Votre département, la puissance fiscale, la date de première immatriculation, et le type de démarche."),
     CTA("Faites *le calcul*", "Gratuit et sans engagement", "Faites le calcul sur cartegrise4x.fr.")])

add("C069", "conversion", "CarteGrise4x, c'est l'ANTS ?",
    "Non. CarteGrise4x est un service privé, non affilié à l'ANTS. Nous sommes un professionnel habilité qui fait la démarche pour vous, contre des frais de service affichés avant paiement.",
    ["faq", "transparence"],
    [H("CarteGrise4x, *c'est l'ANTS* ?", "question", "On nous demande souvent : CarteGrise4x, c'est l'ANTS ?", "FAQ"),
     P("*Non*, service privé", "Non affilié à l'ANTS.", "shield", "Non. Nous sommes un service privé, non affilié à l'A N T S."),
     P("Un professionnel *habilité*", "Frais de service affichés avant paiement.", "check", "Un professionnel habilité, avec des frais affichés avant le paiement."),
     CTA()])

add("C070", "conversion", "Toutes les démarches de carte grise",
    "Changement de titulaire, déclaration de cession, changement d'adresse, duplicata, véhicule neuf, import, W garage : toutes vos démarches de carte grise en ligne.",
    ["demarches", "cartegriseenligne"],
    [H("*Toutes* vos démarches au même endroit", "doc", "Toutes vos démarches de carte grise au même endroit.", None),
     L("Démarches", ["Changement de titulaire", "Déclaration de cession", "Changement d'adresse", "Duplicata", "Véhicule neuf ou importé"], "Changement de titulaire, cession, adresse, duplicata, véhicule neuf ou importé."),
     CTA()])

add("C071", "conversion", "Paiement sécurisé",
    "Le paiement se fait sur des pages sécurisées : carte bancaire, PayPal ou Klarna. Le paiement en 4 fois est soumis à éligibilité.",
    ["paiement", "securite"],
    [H("Payer en ligne, *en sécurité*", "shield", "Payer sa carte grise en ligne, en toute sécurité.", None),
     L("Moyens de paiement", ["Carte bancaire", "PayPal", "Klarna"], "Carte bancaire, PayPal ou Klarna."),
     P("Pages de paiement *sécurisées*", "Gérées par nos prestataires de paiement.", "shield", "Sur des pages de paiement sécurisées."),
     CREDIT_CTA()], credit=True)

add("C072", "conversion", "1re échéance seulement le jour de la commande",
    "En paiement en 4 fois (PayPal ou Klarna, selon éligibilité), seule la 1re échéance est prélevée le jour de la commande, puis une échéance tous les 30 jours.",
    ["paiementen4fois", "budget"],
    [H("Aujourd'hui, vous payez *1/4*", "cards", "Aujourd'hui, vous ne payez qu'un quart.", None),
     ST("Les échéances", ["Jour de la commande : 1re échéance", "+30 jours : 2e échéance", "+60 jours : 3e échéance", "+90 jours : 4e échéance"], "La première le jour de la commande, puis une tous les trente jours."),
     CREDIT_CTA()], credit=True)

add("C073", "conversion", "Le changement de titulaire avec CarteGrise4x",
    "Changement de titulaire avec CarteGrise4x : un seul formulaire, cerfa pré-remplis, dossier vérifié, certificat provisoire dès l'enregistrement.",
    ["changementdetitulaire", "voitureoccasion"],
    [H("Changement de titulaire, *simplifié*", "swap", "Le changement de titulaire, en version simple.", None),
     L("Ce que vous avez", ["Un seul formulaire", "Des cerfa pré-remplis", "Un dossier vérifié", "Le certificat provisoire"], "Un seul formulaire, des cerfa pré-remplis, un dossier vérifié, et le certificat provisoire."),
     CTA()])

add("C074", "conversion", "Duplicata de carte grise en ligne",
    "Carte grise perdue, volée ou abîmée ? Demandez votre duplicata en ligne avec CarteGrise4x.",
    ["duplicata"],
    [H("Carte grise *abîmée* ou perdue ?", "doc", "Votre carte grise est perdue, volée ou abîmée ?", None),
     P("Demandez un *duplicata*", "En ligne, sans vous déplacer.", "phone", "Demandez un duplicata, en ligne."),
     P("Gardez le *certificat provisoire*", "En attendant le nouveau titre.", "doc", "En attendant, vous avez un certificat provisoire."),
     CTA("Votre *duplicata*", None, "Faites votre demande sur cartegrise4x.fr.")])

add("C075", "conversion", "Pourquoi « 4x » dans CarteGrise4x ?",
    "Le 4x de CarteGrise4x, c'est le paiement en 4 fois avec PayPal ou Klarna, selon éligibilité.",
    ["cartegrise4x", "paiementen4fois"],
    [H("Pourquoi *« 4x »* ?", "question", "Pourquoi carte grise quatre x ?", None),
     S("4x", "Comme payable *en 4 fois*", "cards", "Quatre x, comme payable en quatre fois."),
     P("PayPal ou Klarna", "Selon éligibilité.", "cards", "Avec PayPal ou Klarna, selon éligibilité."),
     CREDIT_CTA()], credit=True)

add("C076", "conversion", "Vous achetez ce week-end ? Préparez la carte grise",
    "Vous achetez une voiture ce week-end ? Calculez dès maintenant le prix de la carte grise et préparez les pièces.",
    ["voitureoccasion", "weekend"],
    [H("Achat *ce week-end* ?", "car", "Vous achetez une voiture ce week-end ?", None),
     ST("Avant le rendez-vous", ["Calculez le prix de la carte grise", "Vérifiez la checklist des pièces", "Demandez le code de cession"], "Calculez le prix, vérifiez la checklist, et demandez le code de cession."),
     CTA()])

add("C077", "conversion", "Carte grise étudiante : étaler le coût",
    "Étudiant et première voiture ? Le paiement en 4 fois avec PayPal ou Klarna (selon éligibilité) permet d'étaler le coût de la carte grise. Un crédit vous engage et doit être remboursé.",
    ["etudiant", "premierevoiture", "paiementen4fois"],
    [H("Étudiant, *première voiture* ?", "key", "Étudiant, première voiture ? Pensez au coût de la carte grise.", None),
     P("Étalez en *4 fois*", "PayPal ou Klarna, selon éligibilité.", "cards", "Vous pouvez étaler le paiement en quatre fois, selon éligibilité."),
     P("Vérifiez votre *budget*", "Chaque échéance doit rester supportable.", "check", "Vérifiez que chaque échéance reste dans votre budget."),
     CREDIT_CTA()], credit=True)

add("C078", "conversion", "W garage : immatriculation provisoire",
    "Professionnels de l'automobile : faites vos démarches W garage en ligne avec CarteGrise4x.",
    ["wgarage", "professionnel", "garage"],
    [H("Garages : le *W garage* en ligne", "plate", "Vous êtes garagiste ? Le W garage se fait aussi en ligne.", "Pros"),
     P("Pour les *professionnels*", "Essais, livraisons et transferts de véhicules.", "car", "Pour les professionnels de l'automobile."),
     CTA("Démarches *pros*", None, "Faites vos démarches sur cartegrise4x.fr.")])

add("C079", "conversion", "Combien de temps pour faire la démarche ?",
    "Avec CarteGrise4x : quelques minutes pour remplir le formulaire, et un dossier complet traité sous 12 h ouvrées.",
    ["rapide", "cartegriseenligne"],
    [H("Ça prend *combien de temps* ?", "clock", "Faire sa carte grise en ligne, ça prend combien de temps ?", None),
     V(None, ("Vous", "Quelques minutes de formulaire"), ("Nous", "Dossier complet traité sous 12 h ouvrées"), "De votre côté, quelques minutes. De notre côté, un dossier complet traité sous douze heures ouvrées."),
     CTA()])

add("C080", "conversion", "Une question sur votre démarche ?",
    "Un doute sur votre démarche de carte grise ? Posez votre question en commentaire, on vous répond.",
    ["faq", "question"],
    [H("Une *question* sur votre carte grise ?", "question", "Vous avez une question sur votre carte grise ?", None),
     P("Posez-la *en commentaire*", "On vous répond.", "phone", "Posez-la en commentaire, on vous répond."),
     L("Les plus fréquentes", ["Quel délai ?", "Quels documents ?", "Quel prix ?"], "Délai, documents, prix : on vous explique tout."),
     CTA()])

add("C081", "conversion", "Vendeur pro ou particulier : on s'adapte",
    "Achat chez un particulier, vente, déménagement ou import : CarteGrise4x vous indique les pièces selon votre situation.",
    ["accompagnement"],
    [H("Votre situation est *particulière* ?", "question", "Votre situation est particulière ?", None),
     L("On vous guide", ["Achat entre particuliers", "Vente de votre voiture", "Déménagement", "Véhicule importé"], "Achat, vente, déménagement ou import : on vous guide."),
     CTA()])

add("C082", "conversion", "Récap : votre carte grise sans stress",
    "Le récap : 1 mois pour la faire, prix selon votre région, un seul formulaire, dossier vérifié, paiement en 1 ou 4 fois selon éligibilité.",
    ["recap", "cartegriseenligne"],
    [H("Carte grise *sans stress* : le récap", "check", "La carte grise sans stress, le récap.", None),
     L("À retenir", ["1 mois après l'achat", "Prix selon votre région", "Un seul formulaire", "Dossier vérifié", "Paiement en 1 ou 4 fois"], "Un mois après l'achat. Prix selon votre région. Un seul formulaire. Dossier vérifié. Paiement en une ou quatre fois."),
     CREDIT_CTA()], credit=True)

add("C083", "conversion", "Changement de titulaire : votre prix maintenant",
    "Vous venez d'acheter ? Calculez maintenant le prix de votre changement de titulaire, selon votre département et votre véhicule.",
    ["changementdetitulaire", "prixcartegrise"],
    [H("Vous venez *d'acheter* ?", "car", "Vous venez d'acheter une voiture ? Félicitations.", None),
     P("Calculez votre *prix exact*", "Département, chevaux fiscaux, âge du véhicule.", "euro", "Calculez maintenant votre prix exact."),
     P("Faites-la *dans le mois*", None, "calendar", "Et faites la carte grise dans le mois."),
     CTA()])

# ======================= LOT DU 16/11/2026 (C084-C104) ========================================
# Tarifs vérifiés le 16/11/2026 sur cartegrise4x.fr (tableau régional et frais de service par puissance).
# Frais de service changement de titulaire : 39,90 € (1-4 CV), 49,90 € (5-7 CV), 59,90 € (8-10 CV).
add("C084", "acquisition", "Bordeaux ou Nantes ? 42 € d'écart",
    "Même voiture de 6 CV, deux villes de la façade atlantique : 348 € de taxe régionale à Bordeaux (Nouvelle-Aquitaine, 58 € le cheval) contre 306 € à Nantes (Pays de la Loire, 51 € le cheval). Tarifs 2026 vérifiés le 16/11/2026, hors taxes fixes.",
    ["prixcartegrise", "bordeaux", "nantes", "chevalfiscal"],
    [H("Bordeaux ou Nantes : *42 € d'écart*", "map", "Bordeaux ou Nantes ? Pour la même voiture, quarante-deux euros d'écart sur la carte grise.", "6 CV en 2026"),
     V("Taxe régionale d'une *6 CV*", ("Bordeaux", "6 × 58 € = 348 €"), ("Nantes", "6 × 51 € = 306 €"), "Six fois cinquante-huit euros à Bordeaux, soit trois cent quarante-huit euros. Six fois cinquante et un à Nantes, soit trois cent six."),
     P("Le prix suit la *région*", "Pas la ville, ni le prix de la voiture.", "car", "C'est la région qui fixe le prix du cheval fiscal."),
     CTA()])

add("C085", "pedagogie", "Case B : la date qui peut diviser la taxe par 2",
    "La case B de la carte grise indique la date de première immatriculation. Au-delà de 10 ans, la taxe régionale est réduite de 50 %. Regardez cette case avant d'acheter une voiture d'occasion.",
    ["lirecartegrise", "voitureoccasion", "astuce"],
    [H("Regardez la *case B*", "doc", "Avant d'acheter une voiture d'occasion, regardez la case B de la carte grise.", "Lire sa carte grise"),
     P("Date de *1re immatriculation*", "C'est elle qui donne l'âge du véhicule.", "calendar", "Elle indique la date de première immatriculation, donc l'âge du véhicule."),
     S("-50 %", "Sur la *taxe régionale* au-delà de 10 ans", "euro", "Au-delà de dix ans, la taxe régionale est réduite de moitié."),
     CTA("Votre prix avec *l'âge* du véhicule", "Calcul automatique selon la case B", "Calculez votre prix sur cartegrise4x.fr.")])

add("C086", "conversion", "Votre prix en 3 informations",
    "Pour connaître le prix de votre carte grise, il suffit de 3 informations : votre département, la puissance fiscale (case P.6) et la date de première immatriculation (case B). Le calcul est immédiat sur cartegrise4x.fr.",
    ["prixcartegrise", "simulateur"],
    [H("Votre prix en *3 infos*", "euro", "Le prix de votre carte grise tient en trois informations.", None),
     ST("Il vous faut", ["Votre département", "Les chevaux fiscaux (case P.6)", "La date de 1re immatriculation (case B)"], "Votre département, les chevaux fiscaux en case P six, et la date de première immatriculation en case B."),
     CTA("Calcul *immédiat*", "Taxes officielles et frais de service détaillés", "Calculez votre prix sur cartegrise4x.fr.")])

add("C087", "acquisition", "Toulouse ou Lille ? 66 € d'écart",
    "Pour une 4 CV en 2026 : 238 € de taxe régionale à Toulouse (Occitanie, 59,50 € le cheval) contre 172 € à Lille (Hauts-de-France, 43 € le cheval). Tarifs vérifiés le 16/11/2026, hors taxes fixes.",
    ["prixcartegrise", "toulouse", "lille", "chevalfiscal"],
    [H("Toulouse ou Lille : *66 € d'écart*", "map", "Toulouse ou Lille ? Pour une petite quatre chevaux, soixante-six euros d'écart.", "4 CV en 2026"),
     S("238 €", "Taxe régionale d'une *4 CV* à Toulouse", "euro", "À Toulouse, quatre fois cinquante-neuf euros cinquante : deux cent trente-huit euros."),
     S("172 €", "La même *4 CV* à Lille", "euro", "À Lille, quatre fois quarante-trois euros : cent soixante-douze euros."),
     CTA()])

add("C088", "pedagogie", "Les 4 délais à retenir",
    "Les délais à connaître : 1 mois pour faire la carte grise après un achat, 15 jours pour déclarer la cession quand on vend, 1 mois pour signaler un changement d'adresse, et un contrôle technique de moins de 6 mois pour vendre une voiture de plus de 4 ans (2 mois en cas de contre-visite).",
    ["delais", "voitureoccasion", "demarches"],
    [H("*4 délais* à ne pas rater", "clock", "Quatre délais à ne jamais rater pour votre carte grise.", "À enregistrer"),
     L("Les délais", ["Achat : 1 mois pour la carte grise", "Vente : 15 jours pour déclarer la cession", "Déménagement : 1 mois", "CT de moins de 6 mois pour vendre"], "Un mois après un achat. Quinze jours pour déclarer une vente. Un mois après un déménagement. Et un contrôle technique de moins de six mois pour vendre."),
     P("Contre-visite ?", "Elle doit dater de moins de 2 mois.", "calendar", "En cas de contre-visite, elle doit dater de moins de deux mois."),
     CTA()])

add("C089", "conversion", "6 CV à Bordeaux : 411,66 € tout compris",
    "Exemple au 16/11/2026 pour le changement de titulaire d'une 6 CV à Bordeaux : 348 € de taxe régionale, 11 € de taxe fixe, 2,76 € d'acheminement et 49,90 € de frais de service CarteGrise4x, soit 411,66 €.",
    ["prixcartegrise", "bordeaux", "changementdetitulaire"],
    [H("6 CV à Bordeaux : *combien* ?", "car", "Une six chevaux à Bordeaux, combien coûte la carte grise ?", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 348 €", "Taxe fixe : 11 €", "Acheminement : 2,76 €", "Frais de service : 49,90 €"], "Trois cent quarante-huit euros de taxe régionale, onze euros de taxe fixe, deux euros soixante-seize d'acheminement, et quarante-neuf euros quatre-vingt-dix de frais de service."),
     S("411,66 €", "Tout compris, *au 16/11/2026*", "euro", "Total : quatre cent onze euros soixante-six."),
     CTA()])

add("C090", "acquisition", "Voisins, mais 102 € d'écart",
    "Clermont-Ferrand et Dijon ne sont pas dans la même région : pour une 6 CV, 258 € de taxe régionale en Auvergne-Rhône-Alpes (43 € le cheval) contre 360 € en Bourgogne-Franche-Comté (60 € le cheval). Tarifs vérifiés le 16/11/2026.",
    ["prixcartegrise", "clermontferrand", "dijon", "chevalfiscal"],
    [H("Régions voisines, *102 € d'écart*", "map", "Deux régions voisines, et cent deux euros d'écart sur la même carte grise.", "6 CV en 2026"),
     V("Taxe régionale d'une *6 CV*", ("Dijon", "6 × 60 € = 360 €"), ("Clermont-Ferrand", "6 × 43 € = 258 €"), "Trois cent soixante euros à Dijon, deux cent cinquante-huit à Clermont-Ferrand."),
     P("C'est votre *adresse* qui compte", "Le tarif appliqué est celui de la région du titulaire.", "house", "Le tarif appliqué dépend de l'adresse du titulaire."),
     CTA()])

add("C091", "pedagogie", "Quiz : une 7 CV à Strasbourg ?",
    "Quiz : combien de taxes pour une 7 CV à Strasbourg en 2026 ? Grand Est : 60 € le cheval, donc 420 € de taxe régionale, plus 11 € de taxe fixe et 2,76 € d'acheminement : 433,76 € de taxes, hors frais de service.",
    ["quiz", "strasbourg", "prixcartegrise"],
    [H("Quiz : 7 CV à *Strasbourg* ?", "question", "Petit quiz. Combien de taxes pour une sept chevaux à Strasbourg ?", "Votre réponse ?"),
     P("Grand Est : *60 €* le cheval", "7 × 60 € = 420 €", "map", "Dans le Grand Est, le cheval coûte soixante euros. Sept fois soixante : quatre cent vingt euros.", "1"),
     P("+ *13,76 €* de taxes fixes", "11 € + 2,76 €", "doc", "Plus onze euros et deux euros soixante-seize.", "2"),
     S("433,76 €", "De taxes, *hors frais de service*", "euro", "Réponse : quatre cent trente-trois euros soixante-seize de taxes."),
     CTA()])

add("C092", "conversion", "Le formulaire, quand vous voulez",
    "Remplissez votre demande en ligne quand vous voulez, depuis votre téléphone. Dossier complet traité sous 12 h ouvrées.",
    ["cartegriseenligne", "rapide"],
    [H("Le soir, le week-end : *quand vous voulez*", "phone", "Le soir, le week-end, quand vous voulez : votre demande se fait en ligne.", None),
     P("Depuis votre *téléphone*", "Formulaire en ligne, pièces en photo.", "phone", "Depuis votre téléphone, avec vos pièces en photo."),
     P("Traitement rapide", "Dossier complet traité sous 12 h ouvrées.", "clock", "Dossier complet traité sous douze heures ouvrées."),
     CTA()])

add("C093", "acquisition", "Guadeloupe ou Martinique ? 60 € d'écart",
    "Aux Antilles aussi, le prix varie : pour une 5 CV en 2026, 205 € de taxe régionale en Guadeloupe (41 € le cheval) contre 265 € en Martinique (53 € le cheval). Tarifs vérifiés le 16/11/2026, hors taxes fixes.",
    ["prixcartegrise", "guadeloupe", "martinique", "outremer"],
    [H("Guadeloupe ou Martinique : *60 € d'écart*", "map", "Guadeloupe ou Martinique ? Soixante euros d'écart pour la même voiture.", "5 CV en 2026"),
     V("Taxe régionale d'une *5 CV*", ("Martinique", "5 × 53 € = 265 €"), ("Guadeloupe", "5 × 41 € = 205 €"), "Deux cent soixante-cinq euros en Martinique, deux cent cinq en Guadeloupe."),
     CTA()])

add("C094", "pedagogie", "Le calcul pas à pas : 4 CV en Guyane",
    "Exemple de calcul pour une 4 CV en Guyane en 2026 : 4 × 42,50 € = 170 € de taxe régionale, plus la taxe fixe de 11 € et l'acheminement de 2,76 €, soit 183,76 € de taxes (hors frais de service).",
    ["guyane", "calcul", "prixcartegrise"],
    [H("Le calcul *pas à pas*", "euro", "Faisons le calcul pas à pas, pour une quatre chevaux en Guyane.", "4 CV en Guyane"),
     ST("Les 3 étapes", ["4 CV × 42,50 € = 170 €", "+ 11 € de taxe fixe", "+ 2,76 € d'acheminement"], "Quatre fois quarante-deux euros cinquante : cent soixante-dix euros. Plus onze euros. Plus deux euros soixante-seize."),
     S("183,76 €", "De taxes, *hors frais de service*", "euro", "Total des taxes : cent quatre-vingt-trois euros soixante-seize."),
     CTA()])

add("C095", "conversion", "4 CV à Toulouse : 291,66 € tout compris",
    "Exemple au 16/11/2026 pour le changement de titulaire d'une 4 CV à Toulouse : 238 € de taxe régionale, 13,76 € de taxes fixes et 39,90 € de frais de service CarteGrise4x (tarif 1 à 4 CV), soit 291,66 €.",
    ["prixcartegrise", "toulouse", "changementdetitulaire"],
    [H("4 CV à Toulouse : *291,66 €*", "car", "Une quatre chevaux à Toulouse : deux cent quatre-vingt-onze euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 238 €", "Taxes fixes : 13,76 €", "Frais de service : 39,90 €"], "Deux cent trente-huit euros de taxe régionale, treize euros soixante-seize de taxes fixes, et trente-neuf euros quatre-vingt-dix de frais de service."),
     CTA()])

add("C096", "acquisition", "+4 chevaux = +240 €",
    "En Normandie, le cheval fiscal coûte 60 € en 2026 : 240 € de taxe régionale pour une 4 CV, 480 € pour une 8 CV. Avant d'acheter, regardez la case P.6. Tarifs vérifiés le 16/11/2026.",
    ["chevalfiscal", "normandie", "prixcartegrise"],
    [H("+4 chevaux = *+240 €*", "car", "Quatre chevaux de plus, c'est deux cent quarante euros de plus sur la carte grise.", "Normandie, 2026"),
     V("Taxe régionale en *Normandie*", ("8 CV", "8 × 60 € = 480 €"), ("4 CV", "4 × 60 € = 240 €"), "En Normandie, une huit chevaux paie quatre cent quatre-vingts euros, une quatre chevaux deux cent quarante."),
     P("Regardez la *case P.6*", "Avant d'acheter.", "doc", "Avant d'acheter, regardez la case P six."),
     CTA()])

add("C097", "pedagogie", "Case J.1 : VP ou CTTE ?",
    "La case J.1 de la carte grise indique le genre du véhicule : VP pour une voiture particulière, CTTE pour une camionnette. Pour un utilitaire, la taxe Y.2 de 34 € s'ajoute au prix.",
    ["lirecartegrise", "utilitaire", "astuce"],
    [H("*VP* ou *CTTE* ?", "doc", "Sur votre carte grise, case J un : V P ou C T T E ?", "Case J.1"),
     V("Le genre du véhicule", ("CTTE", "Camionnette (utilitaire)"), ("VP", "Voiture particulière"), "V P, c'est une voiture particulière. C T T E, une camionnette."),
     S("+34 €", "Taxe *Y.2* pour un utilitaire", "euro", "Pour un utilitaire, la taxe Y deux de trente-quatre euros s'ajoute."),
     CTA()])

add("C098", "conversion", "Nos frais de service selon la puissance",
    "Pour un changement de titulaire, nos frais de service dépendent de la puissance fiscale : 39,90 € de 1 à 4 CV, 49,90 € de 5 à 7 CV, 59,90 € de 8 à 10 CV (TTC, hors taxes officielles). Le détail est affiché avant de payer.",
    ["transparence", "changementdetitulaire", "prix"],
    [H("Nos frais, *sans surprise*", "euro", "Nos frais de service, affichés sans surprise.", "Changement de titulaire"),
     L("Selon la case P.6", ["1 à 4 CV : 39,90 €", "5 à 7 CV : 49,90 €", "8 à 10 CV : 59,90 €"], "Trente-neuf euros quatre-vingt-dix jusqu'à quatre chevaux. Quarante-neuf euros quatre-vingt-dix de cinq à sept. Cinquante-neuf euros quatre-vingt-dix de huit à dix."),
     P("Tout est détaillé", "Taxes officielles et frais affichés avant de payer.", "check", "Taxes et frais sont détaillés avant de payer."),
     CTA()])

add("C099", "acquisition", "Le classement 2026 pour une 5 CV",
    "Taxes d'une carte grise pour une 5 CV en 2026 (taxe régionale + 13,76 € de taxes fixes) : 228,76 € en Auvergne-Rhône-Alpes et Hauts-de-France, 268,76 € en Pays de la Loire, 303,76 € en Nouvelle-Aquitaine, 313,76 € dans 6 régions métropolitaines à 60 €, 358,76 € en Île-de-France. Tarifs vérifiés le 16/11/2026.",
    ["classement", "prixcartegrise", "regions"],
    [H("5 CV : le *classement* 2026", "map", "Le classement deux mille vingt-six des taxes pour une cinq chevaux.", "Taxes 5 CV"),
     L("Taxes pour une *5 CV*", ["ARA, Hauts-de-France : 228,76 €", "Pays de la Loire : 268,76 €", "Nouvelle-Aquitaine : 303,76 €", "Régions à 60 € : 313,76 €", "Île-de-France : 358,76 €"], "Deux cent vingt-huit euros soixante-seize en Auvergne-Rhône-Alpes et Hauts-de-France. Deux cent soixante-huit en Pays de la Loire. Trois cent trois en Nouvelle-Aquitaine. Trois cent treize dans les régions à soixante euros. Trois cent cinquante-huit en Île-de-France."),
     CTA()])

add("C100", "pedagogie", "Vendeur 15 jours, acheteur 1 mois",
    "Lors d'une vente, deux délais différents : le vendeur a 15 jours pour déclarer la cession, l'acheteur a 1 mois pour faire la carte grise à son nom.",
    ["vendresavoiture", "voitureoccasion", "delais"],
    [H("Deux personnes, *deux délais*", "swap", "Lors d'une vente, vendeur et acheteur n'ont pas le même délai.", "Vente entre particuliers"),
     V(None, ("Vendeur", "15 jours pour déclarer la cession"), ("Acheteur", "1 mois pour la carte grise à son nom"), "Le vendeur a quinze jours pour déclarer la cession. L'acheteur a un mois pour faire la carte grise à son nom."),
     CTA()])

add("C101", "conversion", "6 CV à Rennes : 423,66 € tout compris",
    "Exemple au 16/11/2026 pour le changement de titulaire d'une 6 CV à Rennes (Bretagne, 60 € le cheval) : 360 € de taxe régionale, 13,76 € de taxes fixes et 49,90 € de frais de service, soit 423,66 €.",
    ["prixcartegrise", "rennes", "bretagne"],
    [H("6 CV à Rennes : *combien* ?", "car", "Une six chevaux à Rennes : combien coûte la carte grise ?", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 360 €", "Taxes fixes : 13,76 €", "Frais de service : 49,90 €"], "Trois cent soixante euros de taxe régionale, treize euros soixante-seize de taxes fixes, quarante-neuf euros quatre-vingt-dix de frais de service."),
     S("423,66 €", "Tout compris, *au 16/11/2026*", "euro", "Total : quatre cent vingt-trois euros soixante-six."),
     CTA()])

add("C102", "acquisition", "Rennes ou Nantes ? 45 € d'écart",
    "Pour une 5 CV en 2026 : 300 € de taxe régionale à Rennes (Bretagne, 60 € le cheval) contre 255 € à Nantes (Pays de la Loire, 51 € le cheval). Tarifs vérifiés le 16/11/2026, hors taxes fixes.",
    ["prixcartegrise", "rennes", "nantes", "chevalfiscal"],
    [H("Rennes ou Nantes : *45 € d'écart*", "map", "Rennes ou Nantes ? Quarante-cinq euros d'écart pour la même cinq chevaux.", "5 CV en 2026"),
     V("Taxe régionale d'une *5 CV*", ("Rennes", "5 × 60 € = 300 €"), ("Nantes", "5 × 51 € = 255 €"), "Trois cents euros à Rennes, deux cent cinquante-cinq à Nantes."),
     CTA()])

add("C103", "pedagogie", "Mythe : voiture chère = carte grise chère",
    "Le prix de la carte grise ne dépend pas du prix d'achat de la voiture : il dépend de la puissance fiscale, de la région et de l'âge du véhicule (taxe régionale réduite de 50 % au-delà de 10 ans), hors malus éventuel.",
    ["mythe", "prixcartegrise", "voitureoccasion"],
    [H("Voiture chère = carte grise chère ?", "question", "Une voiture chère, c'est forcément une carte grise chère ? Faux.", "Vrai ou faux ?"),
     L("Ce qui compte", ["La puissance fiscale (P.6)", "Votre région", "L'âge du véhicule", "✗ Le prix d'achat"], "Ce qui compte : la puissance fiscale, votre région, l'âge du véhicule. Pas le prix d'achat."),
     CTA()])

add("C104", "conversion", "5 CV à Nantes : 318,66 € tout compris",
    "Exemple au 16/11/2026 pour le changement de titulaire d'une 5 CV à Nantes (Pays de la Loire, 51 € le cheval) : 255 € de taxe régionale, 13,76 € de taxes fixes et 49,90 € de frais de service, soit 318,66 €.",
    ["prixcartegrise", "nantes", "changementdetitulaire"],
    [H("5 CV à Nantes : *318,66 €*", "car", "Une cinq chevaux à Nantes : trois cent dix-huit euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 255 €", "Taxes fixes : 13,76 €", "Frais de service : 49,90 €"], "Deux cent cinquante-cinq euros de taxe régionale, treize euros soixante-seize de taxes fixes, quarante-neuf euros quatre-vingt-dix de frais de service."),
     CTA()])

# ======================= LOT DU 23/11/2026 (C105-C125) ========================================
# Tarifs 2026 : pipeline/README.md (cheval fiscal par région, Y.4 11 €, Y.5 2,76 €, abattement 50 % au-delà de 10 ans).
# Frais de service changement de titulaire : 39,90 € (1-4 CV), 49,90 € (5-7 CV), 59,90 € (8-10 CV).
# Île-de-France volontairement évitée (écart d'arrondi constaté entre 68,95 € et les exemples du site).
add("C105", "acquisition", "Lille ou Strasbourg ? 119 € d'écart",
    "Pour une 7 CV en 2026 : 301 € de taxe régionale à Lille (Hauts-de-France, 43 € le cheval) contre 420 € à Strasbourg (Grand Est, 60 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "lille", "strasbourg", "chevalfiscal"],
    [H("Lille ou Strasbourg : *119 € d'écart*", "map", "Lille ou Strasbourg ? Pour la même sept chevaux, cent dix-neuf euros d'écart.", "7 CV en 2026"),
     V("Taxe régionale d'une *7 CV*", ("Strasbourg", "7 × 60 € = 420 €"), ("Lille", "7 × 43 € = 301 €"), "Sept fois soixante euros à Strasbourg, soit quatre cent vingt euros. Sept fois quarante-trois euros à Lille, soit trois cent un."),
     P("Le prix suit la *région*", "Chaque région fixe le prix du cheval fiscal.", "car", "C'est la région qui fixe le prix du cheval fiscal."),
     CTA()])

add("C106", "pedagogie", "Quiz : une 9 CV à Dijon ?",
    "Quiz : combien de taxes pour une 9 CV à Dijon en 2026 ? Bourgogne-Franche-Comté : 60 € le cheval, donc 540 € de taxe régionale, plus 11 € de taxe fixe et 2,76 € d'acheminement : 553,76 € de taxes, hors frais de service.",
    ["quiz", "prixcartegrise", "dijon"],
    [H("Quiz : une *9 CV* à Dijon ?", "question", "Quiz. Combien de taxes pour une neuf chevaux à Dijon ?", "À vous de calculer"),
     P("9 × *60 €*", "Bourgogne-Franche-Comté : 60 € le cheval, soit 540 €.", "map", "Neuf fois soixante euros : cinq cent quarante euros de taxe régionale.", "1"),
     P("+ *13,76 €*", "Taxe fixe de 11 € et acheminement de 2,76 €.", "doc", "Plus onze euros de taxe fixe et deux euros soixante-seize d'acheminement.", "2"),
     S("553,76 €", "De taxes, *hors frais de service*", "euro", "Réponse : cinq cent cinquante-trois euros soixante-seize de taxes."),
     CTA()])

add("C107", "conversion", "5 CV à Lyon : 278,66 € tout compris",
    "Exemple pour le changement de titulaire d'une 5 CV à Lyon (Auvergne-Rhône-Alpes, 43 € le cheval en 2026) : 215 € de taxe régionale, 13,76 € de taxes fixes et 49,90 € de frais de service CarteGrise4x, soit 278,66 €.",
    ["prixcartegrise", "lyon", "changementdetitulaire"],
    [H("5 CV à Lyon : *278,66 €*", "car", "Une cinq chevaux à Lyon : deux cent soixante-dix-huit euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 215 €", "Taxes fixes : 13,76 €", "Frais de service : 49,90 €"], "Deux cent quinze euros de taxe régionale, treize euros soixante-seize de taxes fixes, quarante-neuf euros quatre-vingt-dix de frais de service."),
     S("278,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : deux cent soixante-dix-huit euros soixante-six."),
     CTA()])

add("C108", "acquisition", "Nice ou Grenoble ? 136 € d'écart",
    "Pour une 8 CV en 2026 : 480 € de taxe régionale à Nice (Provence-Alpes-Côte d'Azur, 60 € le cheval) contre 344 € à Grenoble (Auvergne-Rhône-Alpes, 43 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "nice", "grenoble", "chevalfiscal"],
    [H("Nice ou Grenoble : *136 € d'écart*", "map", "Nice ou Grenoble ? Pour une huit chevaux, cent trente-six euros d'écart.", "8 CV en 2026"),
     S("480 €", "Taxe régionale d'une *8 CV* à Nice", "euro", "À Nice, huit fois soixante euros : quatre cent quatre-vingts euros."),
     S("344 €", "La même *8 CV* à Grenoble", "euro", "À Grenoble, huit fois quarante-trois euros : trois cent quarante-quatre euros."),
     CTA()])

add("C109", "pedagogie", "Quiz : une 8 CV de 12 ans à Marseille ?",
    "Quiz : une 8 CV de 12 ans à Marseille en 2026. Taxe régionale : 8 × 60 € = 480 €, réduite de 50 % au-delà de 10 ans, soit 240 €. Avec 13,76 € de taxes fixes : 253,76 € de taxes, hors frais de service.",
    ["quiz", "voitureoccasion", "marseille"],
    [H("Quiz : 8 CV, *12 ans*, Marseille", "question", "Quiz. Une huit chevaux de douze ans, à Marseille. Combien de taxes ?", "À vous de calculer"),
     P("8 × 60 € = *480 €*", "Provence-Alpes-Côte d'Azur : 60 € le cheval.", "map", "Huit fois soixante euros : quatre cent quatre-vingts euros.", "1"),
     P("Plus de 10 ans : *-50 %*", "La taxe régionale passe à 240 €.", "calendar", "Plus de dix ans : la taxe régionale est divisée par deux, soit deux cent quarante euros.", "2"),
     S("253,76 €", "Avec les taxes fixes, *hors frais de service*", "euro", "Avec les taxes fixes : deux cent cinquante-trois euros soixante-seize."),
     CTA()])

add("C110", "conversion", "7 CV à Strasbourg : 483,66 € tout compris",
    "Exemple pour le changement de titulaire d'une 7 CV à Strasbourg (Grand Est, 60 € le cheval en 2026) : 420 € de taxe régionale, 13,76 € de taxes fixes et 49,90 € de frais de service CarteGrise4x, soit 483,66 €.",
    ["prixcartegrise", "strasbourg", "changementdetitulaire"],
    [H("7 CV à Strasbourg : *combien* ?", "car", "Une sept chevaux à Strasbourg : combien coûte la carte grise ?", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 420 €", "Taxes fixes : 13,76 €", "Frais de service : 49,90 €"], "Quatre cent vingt euros de taxe régionale, treize euros soixante-seize de taxes fixes, quarante-neuf euros quatre-vingt-dix de frais de service."),
     S("483,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : quatre cent quatre-vingt-trois euros soixante-six."),
     CTA()])

add("C111", "acquisition", "La Réunion ou Mayotte ? 150 € d'écart",
    "En outre-mer aussi, le prix change d'une île à l'autre : pour une 5 CV en 2026, 300 € de taxe régionale à La Réunion (60 € le cheval) contre 150 € à Mayotte (30 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "lareunion", "mayotte", "outremer"],
    [H("La Réunion ou Mayotte : *150 € d'écart*", "map", "La Réunion ou Mayotte ? Pour la même cinq chevaux, cent cinquante euros d'écart.", "5 CV en 2026"),
     V("Taxe régionale d'une *5 CV*", ("La Réunion", "5 × 60 € = 300 €"), ("Mayotte", "5 × 30 € = 150 €"), "Trois cents euros à La Réunion, cent cinquante à Mayotte."),
     P("Le cheval *le moins cher* de France", "30 € à Mayotte en 2026.", "euro", "À Mayotte, le cheval fiscal est le moins cher de France : trente euros."),
     CTA()])

add("C112", "pedagogie", "3 pièges quand on calcule sa carte grise",
    "Trois pièges fréquents : prendre la puissance réelle (case P.2, en kW) au lieu de la puissance fiscale (case P.6), oublier les 13,76 € de taxes fixes (11 € + 2,76 €), et oublier la réduction de 50 % de la taxe régionale au-delà de 10 ans.",
    ["prixcartegrise", "astuce", "calcul"],
    [H("*3 pièges* du calcul", "warn", "Trois pièges quand on calcule le prix de sa carte grise.", "Calcul de carte grise"),
     P("Case *P.2* au lieu de P.6", "Seule la puissance fiscale (P.6) compte.", "doc", "Un : prendre la puissance réelle, case P deux, au lieu de la puissance fiscale, case P six.", "1"),
     P("Oublier *13,76 €*", "Taxe fixe de 11 € et acheminement de 2,76 €.", "euro", "Deux : oublier les treize euros soixante-seize de taxes fixes.", "2"),
     P("Oublier le *-50 %*", "Taxe régionale réduite au-delà de 10 ans (case B).", "calendar", "Trois : oublier la réduction de moitié au-delà de dix ans.", "3"),
     CTA("Un calcul *sans piège*", "Automatique selon votre carte grise", "Calculez votre prix sur cartegrise4x.fr.")])

add("C113", "conversion", "8 CV à Nice : 553,66 € tout compris",
    "Exemple pour le changement de titulaire d'une 8 CV à Nice (Provence-Alpes-Côte d'Azur, 60 € le cheval en 2026) : 480 € de taxe régionale, 13,76 € de taxes fixes et 59,90 € de frais de service CarteGrise4x (tarif 8 à 10 CV), soit 553,66 €.",
    ["prixcartegrise", "nice", "changementdetitulaire"],
    [H("8 CV à Nice : *553,66 €*", "car", "Une huit chevaux à Nice : cinq cent cinquante-trois euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 480 €", "Taxes fixes : 13,76 €", "Frais de service : 59,90 €"], "Quatre cent quatre-vingts euros de taxe régionale, treize euros soixante-seize de taxes fixes, cinquante-neuf euros quatre-vingt-dix de frais de service."),
     S("553,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : cinq cent cinquante-trois euros soixante-six."),
     CTA()])

add("C114", "acquisition", "Limoges ou Clermont-Ferrand ? 75 € d'écart",
    "Pour une 5 CV en 2026 : 290 € de taxe régionale à Limoges (Nouvelle-Aquitaine, 58 € le cheval) contre 215 € à Clermont-Ferrand (Auvergne-Rhône-Alpes, 43 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "limoges", "clermontferrand", "chevalfiscal"],
    [H("Limoges ou Clermont : *75 € d'écart*", "map", "Limoges ou Clermont-Ferrand ? Soixante-quinze euros d'écart pour la même cinq chevaux.", "5 CV en 2026"),
     V("Taxe régionale d'une *5 CV*", ("Limoges", "5 × 58 € = 290 €"), ("Clermont-Ferrand", "5 × 43 € = 215 €"), "Deux cent quatre-vingt-dix euros à Limoges, deux cent quinze à Clermont-Ferrand."),
     CTA()])

add("C115", "pedagogie", "Acheter dans une autre région ne change rien",
    "La taxe régionale de la carte grise dépend de la région de votre domicile, pas de l'endroit où vous achetez la voiture. Exemple : un Lyonnais qui achète une 5 CV à Marseille paie le tarif d'Auvergne-Rhône-Alpes (43 € le cheval), pas celui de PACA (60 €).",
    ["prixcartegrise", "voitureoccasion", "astuce"],
    [H("Acheter *ailleurs*, payer moins ?", "question", "Acheter sa voiture dans une autre région pour payer moins cher la carte grise ? Ça ne marche pas.", "Vrai ou faux ?"),
     P("Ce qui compte : *votre domicile*", "Le tarif est celui de la région où vous habitez.", "house", "Ce qui compte, c'est la région de votre domicile."),
     V("Un Lyonnais achète à Marseille", ("Pas celui de", "PACA : 60 €/CV"), ("Tarif payé", "Auvergne-Rhône-Alpes : 43 €/CV"), "Un Lyonnais qui achète à Marseille paie le tarif de sa région : quarante-trois euros le cheval."),
     CTA()])

add("C116", "conversion", "4 CV à Lille : 225,66 € tout compris",
    "Exemple pour le changement de titulaire d'une 4 CV à Lille (Hauts-de-France, 43 € le cheval en 2026) : 172 € de taxe régionale, 13,76 € de taxes fixes et 39,90 € de frais de service CarteGrise4x (tarif 1 à 4 CV), soit 225,66 €.",
    ["prixcartegrise", "lille", "changementdetitulaire"],
    [H("4 CV à Lille : *225,66 €*", "car", "Une quatre chevaux à Lille : deux cent vingt-cinq euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 172 €", "Taxes fixes : 13,76 €", "Frais de service : 39,90 €"], "Cent soixante-douze euros de taxe régionale, treize euros soixante-seize de taxes fixes, trente-neuf euros quatre-vingt-dix de frais de service."),
     S("225,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : deux cent vingt-cinq euros soixante-six."),
     CTA()])

add("C117", "acquisition", "Montpellier ou Marseille ? 2,50 € d'écart",
    "Pour une 5 CV en 2026 : 297,50 € de taxe régionale à Montpellier (Occitanie, 59,50 € le cheval) contre 300 € à Marseille (Provence-Alpes-Côte d'Azur, 60 € le cheval). Presque le même prix. Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "montpellier", "marseille", "chevalfiscal"],
    [H("Montpellier ou Marseille : *2,50 €*", "map", "Montpellier ou Marseille ? Pour une cinq chevaux, deux euros cinquante d'écart seulement.", "5 CV en 2026"),
     V("Taxe régionale d'une *5 CV*", ("Marseille", "5 × 60 € = 300 €"), ("Montpellier", "5 × 59,50 € = 297,50 €"), "Trois cents euros à Marseille, deux cent quatre-vingt-dix-sept euros cinquante à Montpellier."),
     P("Presque *le même prix*", "Occitanie et PACA sont proches du plafond de 60 €.", "euro", "Les deux régions sont proches du plafond de soixante euros."),
     CTA()])

add("C118", "pedagogie", "Même région, même prix",
    "Lyon, Grenoble ou Clermont-Ferrand : même région, même tarif. En Auvergne-Rhône-Alpes, le cheval fiscal coûte 43 € en 2026, soit 215 € de taxe régionale pour une 5 CV, quelle que soit la ville.",
    ["prixcartegrise", "auvergnerhonealpes", "chevalfiscal"],
    [H("Lyon, Grenoble, Clermont : *même prix*", "map", "Lyon, Grenoble ou Clermont-Ferrand : le prix de la carte grise est le même.", "Bon à savoir"),
     P("Une région, *un tarif*", "Auvergne-Rhône-Alpes : 43 € le cheval en 2026.", "euro", "En Auvergne-Rhône-Alpes, le cheval fiscal coûte quarante-trois euros, partout."),
     S("215 €", "Taxe régionale d'une *5 CV*, quelle que soit la ville", "car", "Pour une cinq chevaux : deux cent quinze euros, quelle que soit la ville."),
     CTA()])

add("C119", "conversion", "5 CV à Montpellier : 361,16 € tout compris",
    "Exemple pour le changement de titulaire d'une 5 CV à Montpellier (Occitanie, 59,50 € le cheval en 2026) : 297,50 € de taxe régionale, 13,76 € de taxes fixes et 49,90 € de frais de service CarteGrise4x, soit 361,16 €.",
    ["prixcartegrise", "montpellier", "changementdetitulaire"],
    [H("5 CV à Montpellier : *combien* ?", "car", "Une cinq chevaux à Montpellier : combien coûte la carte grise ?", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 297,50 €", "Taxes fixes : 13,76 €", "Frais de service : 49,90 €"], "Deux cent quatre-vingt-dix-sept euros cinquante de taxe régionale, treize euros soixante-seize de taxes fixes, quarante-neuf euros quatre-vingt-dix de frais de service."),
     S("361,16 €", "Tout compris, *tarifs 2026*", "euro", "Total : trois cent soixante et un euros seize."),
     CTA()])

add("C120", "acquisition", "Tours ou Nantes ? 54 € d'écart",
    "Pour une 6 CV en 2026 : 360 € de taxe régionale à Tours (Centre-Val de Loire, 60 € le cheval) contre 306 € à Nantes (Pays de la Loire, 51 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "tours", "nantes", "chevalfiscal"],
    [H("Tours ou Nantes : *54 € d'écart*", "map", "Tours ou Nantes ? Deux villes de la Loire, cinquante-quatre euros d'écart.", "6 CV en 2026"),
     S("360 €", "Taxe régionale d'une *6 CV* à Tours", "euro", "À Tours, six fois soixante euros : trois cent soixante euros."),
     S("306 €", "La même *6 CV* à Nantes", "euro", "À Nantes, six fois cinquante et un euros : trois cent six euros."),
     CTA()])

add("C121", "pedagogie", "-50 % après 10 ans : sur quoi exactement ?",
    "Au-delà de 10 ans, seule la taxe régionale est réduite de 50 %. La taxe fixe de 11 € et l'acheminement de 2,76 € ne changent pas. Exemple : une 6 CV de 12 ans en Normandie (60 € le cheval) : 180 € + 13,76 € = 193,76 € de taxes, hors frais de service.",
    ["voitureoccasion", "prixcartegrise", "astuce"],
    [H("*-50 %* : sur quoi exactement ?", "question", "Voiture de plus de dix ans : moins cinquante pour cent. Mais sur quoi exactement ?", "Voiture de plus de 10 ans"),
     L("Ce qui change", ["✓ Taxe régionale : -50 %", "✗ Taxe fixe : 11 €", "✗ Acheminement : 2,76 €"], "Seule la taxe régionale est réduite. La taxe fixe et l'acheminement ne changent pas."),
     S("193,76 €", "6 CV de 12 ans en Normandie, *hors frais de service*", "euro", "Exemple : une six chevaux de douze ans en Normandie, cent quatre-vingt-treize euros soixante-seize de taxes."),
     CTA()])

add("C122", "conversion", "6 CV de 12 ans à Rouen : 243,66 €",
    "Exemple pour le changement de titulaire d'une 6 CV de 12 ans à Rouen (Normandie, 60 € le cheval en 2026) : 180 € de taxe régionale après la réduction de 50 %, 13,76 € de taxes fixes et 49,90 € de frais de service CarteGrise4x, soit 243,66 €.",
    ["prixcartegrise", "rouen", "voitureoccasion"],
    [H("6 CV de 12 ans à Rouen : *243,66 €*", "car", "Une six chevaux de douze ans à Rouen : deux cent quarante-trois euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale -50 % : 180 €", "Taxes fixes : 13,76 €", "Frais de service : 49,90 €"], "Cent quatre-vingts euros de taxe régionale après réduction, treize euros soixante-seize de taxes fixes, quarante-neuf euros quatre-vingt-dix de frais de service."),
     S("243,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : deux cent quarante-trois euros soixante-six."),
     CTA("Votre prix avec *l'âge* du véhicule", "Réduction appliquée automatiquement", "Calculez votre prix sur cartegrise4x.fr.")])

add("C123", "acquisition", "Ajaccio ou Nice ? 42 € d'écart",
    "Pour une 6 CV en 2026 : 318 € de taxe régionale à Ajaccio (Corse, 53 € le cheval) contre 360 € à Nice (Provence-Alpes-Côte d'Azur, 60 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "ajaccio", "nice", "corse"],
    [H("Ajaccio ou Nice : *42 € d'écart*", "map", "Ajaccio ou Nice ? Quarante-deux euros d'écart pour la même six chevaux.", "6 CV en 2026"),
     V("Taxe régionale d'une *6 CV*", ("Nice", "6 × 60 € = 360 €"), ("Ajaccio", "6 × 53 € = 318 €"), "Trois cent soixante euros à Nice, trois cent dix-huit à Ajaccio."),
     CTA()])

add("C124", "pedagogie", "Quiz : une 3 CV en Guadeloupe ?",
    "Quiz : combien de taxes pour une 3 CV en Guadeloupe en 2026 ? 3 × 41 € = 123 € de taxe régionale, plus 11 € de taxe fixe et 2,76 € d'acheminement : 136,76 € de taxes, hors frais de service.",
    ["quiz", "guadeloupe", "outremer"],
    [H("Quiz : une *3 CV* en Guadeloupe ?", "question", "Quiz. Combien de taxes pour une trois chevaux en Guadeloupe ?", "À vous de calculer"),
     P("3 × *41 €*", "Guadeloupe : 41 € le cheval, soit 123 €.", "map", "Trois fois quarante et un euros : cent vingt-trois euros.", "1"),
     P("+ *13,76 €*", "Taxe fixe de 11 € et acheminement de 2,76 €.", "doc", "Plus treize euros soixante-seize de taxes fixes.", "2"),
     S("136,76 €", "De taxes, *hors frais de service*", "euro", "Réponse : cent trente-six euros soixante-seize."),
     CTA()])

add("C125", "conversion", "9 CV à Toulouse : 609,16 €, en 1 ou 4 fois",
    "Exemple pour le changement de titulaire d'une 9 CV à Toulouse (Occitanie, 59,50 € le cheval en 2026) : 535,50 € de taxe régionale, 13,76 € de taxes fixes et 59,90 € de frais de service CarteGrise4x, soit 609,16 €. Paiement en 1 fois, ou en 4 fois avec PayPal ou Klarna, selon éligibilité.",
    ["prixcartegrise", "toulouse", "paiement4fois"],
    [H("9 CV à Toulouse : *609,16 €*", "car", "Une neuf chevaux à Toulouse : six cent neuf euros seize, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 535,50 €", "Taxes fixes : 13,76 €", "Frais de service : 59,90 €"], "Cinq cent trente-cinq euros cinquante de taxe régionale, treize euros soixante-seize de taxes fixes, cinquante-neuf euros quatre-vingt-dix de frais de service."),
     P("En *1 ou 4 fois*", "PayPal ou Klarna, selon éligibilité. Un crédit vous engage et doit être remboursé.", "cards", "Paiement en une fois, ou en quatre fois avec PayPal ou Klarna, selon éligibilité."),
     CREDIT_CTA()], credit=True)


# ======================= LOT DU 14/12/2026 : C126…C146 (programmés du 15 au 21/12/2026) =======================
add("C126", "acquisition", "Metz ou Lyon ? 85 € d'écart",
    "Pour une 5 CV en 2026 : 300 € de taxe régionale à Metz (Grand Est, 60 € le cheval) contre 215 € à Lyon (Auvergne-Rhône-Alpes, 43 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "metz", "lyon", "chevalfiscal"],
    [H("Metz ou Lyon : *85 € d'écart*", "map", "Metz ou Lyon ? Quatre-vingt-cinq euros d'écart pour la même cinq chevaux.", "5 CV en 2026"),
     V("Taxe régionale d'une *5 CV*", ("Metz", "5 × 60 € = 300 €"), ("Lyon", "5 × 43 € = 215 €"), "Trois cents euros à Metz, deux cent quinze à Lyon."),
     CTA()])

add("C127", "pedagogie", "Quiz : une 10 CV à Nantes ?",
    "Quiz : combien de taxes pour une 10 CV à Nantes en 2026 ? Pays de la Loire : 51 € le cheval, donc 510 € de taxe régionale, plus 11 € de taxe fixe et 2,76 € d'acheminement : 523,76 € de taxes, hors frais de service.",
    ["quiz", "nantes", "prixcartegrise"],
    [H("Quiz : une *10 CV* à Nantes ?", "question", "Quiz. Combien de taxes pour une dix chevaux à Nantes ?", "À vous de calculer"),
     P("10 × *51 €*", "Pays de la Loire : 51 € le cheval, soit 510 €.", "map", "Dix fois cinquante et un euros : cinq cent dix euros.", "1"),
     P("+ *13,76 €*", "Taxe fixe de 11 € et acheminement de 2,76 €.", "doc", "Plus treize euros soixante-seize de taxes fixes.", "2"),
     S("523,76 €", "De taxes, *hors frais de service*", "euro", "Réponse : cinq cent vingt-trois euros soixante-seize."),
     CTA()])

add("C128", "conversion", "5 CV à Metz : 363,66 € tout compris",
    "Exemple pour le changement de titulaire d'une 5 CV à Metz (Grand Est, 60 € le cheval en 2026) : 300 € de taxe régionale, 13,76 € de taxes fixes et 49,90 € de frais de service CarteGrise4x, soit 363,66 €.",
    ["prixcartegrise", "metz", "changementdetitulaire"],
    [H("5 CV à Metz : *363,66 €*", "car", "Une cinq chevaux à Metz : trois cent soixante-trois euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 300 €", "Taxes fixes : 13,76 €", "Frais de service : 49,90 €"], "Trois cents euros de taxe régionale, treize euros soixante-seize de taxes fixes, quarante-neuf euros quatre-vingt-dix de frais de service."),
     S("363,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : trois cent soixante-trois euros soixante-six."),
     CTA("Votre prix *tout compris*", "Selon votre département et votre véhicule", "Calculez votre prix sur cartegrise4x.fr.")])

add("C129", "acquisition", "+3 chevaux = +180 € en Bretagne",
    "En Bretagne, le cheval fiscal coûte 60 € en 2026 : 300 € de taxe régionale pour une 5 CV, 480 € pour une 8 CV. Trois chevaux de plus, 180 € de plus. Regardez la case P.6 avant d'acheter. Tarifs 2026, hors taxes fixes.",
    ["chevalfiscal", "bretagne", "prixcartegrise"],
    [H("+3 chevaux = *+180 €*", "car", "Trois chevaux de plus, cent quatre-vingts euros de plus.", "En Bretagne, 2026"),
     V("Taxe régionale en *Bretagne*", ("5 CV", "5 × 60 € = 300 €"), ("8 CV", "8 × 60 € = 480 €"), "Trois cents euros pour une cinq chevaux, quatre cent quatre-vingts pour une huit chevaux."),
     P("Regardez la case *P.6*", "La puissance fiscale figure à la case P.6 de la carte grise.", "doc", "Avant d'acheter, regardez la case P point six.", None),
     CTA()])

add("C130", "pedagogie", "Achat pendant les fêtes : le délai continue",
    "Voiture d'occasion achetée le 24 décembre ? Le délai d'un mois pour faire la carte grise court aussi pendant les fêtes : demande à faire avant le 24 janvier. Le coupon détachable de l'ancienne carte grise permet de circuler pendant ce mois.",
    ["voitureoccasion", "delais", "achatvoiture"],
    [H("Achat à Noël : le délai *continue*", "calendar", "Vous achetez une voiture d'occasion pendant les fêtes ? Le délai continue de courir.", "Voiture d'occasion"),
     P("Achat le *24 décembre*", "Carte grise à demander avant le 24 janvier : 1 mois à partir de la vente.", "calendar", "Achat le vingt-quatre décembre : carte grise à demander avant le vingt-quatre janvier.", None),
     P("Le *coupon détachable*", "Il permet de circuler pendant ce mois.", "key", "Le coupon détachable de l'ancienne carte grise permet de circuler pendant ce mois.", None),
     CTA("Faites la démarche *en ligne*", "Même pendant les fêtes", "Faites la démarche en ligne sur cartegrise4x.fr.")])

add("C131", "conversion", "8 CV à Rennes : 553,66 € tout compris",
    "Exemple pour le changement de titulaire d'une 8 CV à Rennes (Bretagne, 60 € le cheval en 2026) : 480 € de taxe régionale, 13,76 € de taxes fixes et 59,90 € de frais de service CarteGrise4x (tarif 8 à 10 CV), soit 553,66 €.",
    ["prixcartegrise", "rennes", "changementdetitulaire"],
    [H("8 CV à Rennes : *553,66 €*", "car", "Une huit chevaux à Rennes : cinq cent cinquante-trois euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 480 €", "Taxes fixes : 13,76 €", "Frais de service : 59,90 €"], "Quatre cent quatre-vingts euros de taxe régionale, treize euros soixante-seize de taxes fixes, cinquante-neuf euros quatre-vingt-dix de frais de service."),
     S("553,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : cinq cent cinquante-trois euros soixante-six."),
     CTA("Votre prix *tout compris*", "Selon votre département et votre véhicule", "Calculez votre prix sur cartegrise4x.fr.")])

add("C132", "acquisition", "Bordeaux ou Toulouse ? 10,50 € d'écart",
    "Pour une 7 CV en 2026 : 406 € de taxe régionale à Bordeaux (Nouvelle-Aquitaine, 58 € le cheval) contre 416,50 € à Toulouse (Occitanie, 59,50 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "bordeaux", "toulouse", "chevalfiscal"],
    [H("Bordeaux ou Toulouse : *10,50 €*", "map", "Bordeaux ou Toulouse ? Pour une sept chevaux, seulement dix euros cinquante d'écart.", "7 CV en 2026"),
     V("Taxe régionale d'une *7 CV*", ("Bordeaux", "7 × 58 € = 406 €"), ("Toulouse", "7 × 59,50 € = 416,50 €"), "Quatre cent six euros à Bordeaux, quatre cent seize euros cinquante à Toulouse."),
     CTA()])

add("C133", "pedagogie", "Quiz : une 6 CV de 11 ans à Bordeaux ?",
    "Quiz : une 6 CV de 11 ans à Bordeaux en 2026. Taxe régionale : 6 × 58 € = 348 €, réduite de 50 % au-delà de 10 ans, soit 174 €. Avec 13,76 € de taxes fixes : 187,76 € de taxes, hors frais de service.",
    ["quiz", "bordeaux", "voitureoccasion"],
    [H("Quiz : une *6 CV de 11 ans* à Bordeaux ?", "question", "Quiz. Une six chevaux de onze ans à Bordeaux : combien de taxes ?", "À vous de calculer"),
     P("6 × *58 €* = 348 €", "Nouvelle-Aquitaine : 58 € le cheval.", "map", "Six fois cinquante-huit euros : trois cent quarante-huit euros.", "1"),
     P("*-50 %* après 10 ans", "La taxe régionale passe à 174 €.", "calendar", "Plus de dix ans : moins cinquante pour cent, soit cent soixante-quatorze euros.", "2"),
     S("187,76 €", "Avec les taxes fixes, *hors frais de service*", "euro", "Avec les taxes fixes : cent quatre-vingt-sept euros soixante-seize."),
     CTA()])

add("C134", "conversion", "4 CV à Caen : 293,66 € tout compris",
    "Exemple pour le changement de titulaire d'une 4 CV à Caen (Normandie, 60 € le cheval en 2026) : 240 € de taxe régionale, 13,76 € de taxes fixes et 39,90 € de frais de service CarteGrise4x (tarif 1 à 4 CV), soit 293,66 €.",
    ["prixcartegrise", "caen", "changementdetitulaire"],
    [H("4 CV à Caen : *293,66 €*", "car", "Une quatre chevaux à Caen : deux cent quatre-vingt-treize euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 240 €", "Taxes fixes : 13,76 €", "Frais de service : 39,90 €"], "Deux cent quarante euros de taxe régionale, treize euros soixante-seize de taxes fixes, trente-neuf euros quatre-vingt-dix de frais de service."),
     S("293,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : deux cent quatre-vingt-treize euros soixante-six."),
     CTA("Votre prix *tout compris*", "Selon votre département et votre véhicule", "Calculez votre prix sur cartegrise4x.fr.")])

add("C135", "acquisition", "Caen ou Lille ? 68 € d'écart",
    "Pour une 4 CV en 2026 : 240 € de taxe régionale à Caen (Normandie, 60 € le cheval) contre 172 € à Lille (Hauts-de-France, 43 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "caen", "lille", "chevalfiscal"],
    [H("Caen ou Lille : *68 € d'écart*", "map", "Caen ou Lille ? Soixante-huit euros d'écart pour la même quatre chevaux.", "4 CV en 2026"),
     V("Taxe régionale d'une *4 CV*", ("Caen", "4 × 60 € = 240 €"), ("Lille", "4 × 43 € = 172 €"), "Deux cent quarante euros à Caen, cent soixante-douze à Lille."),
     CTA()])

add("C136", "pedagogie", "Le classement 2026 pour une 8 CV",
    "Taxe régionale d'une 8 CV en 2026 (hors taxes fixes, hors Île-de-France) : 344 € en Auvergne-Rhône-Alpes et Hauts-de-France, 408 € en Pays de la Loire, 424 € en Corse, 464 € en Nouvelle-Aquitaine, 476 € en Occitanie, 480 € dans 6 régions métropolitaines à 60 €.",
    ["classement", "prixcartegrise", "regions"],
    [H("8 CV : le *classement 2026*", "map", "Une huit chevaux : combien de taxe régionale selon la région ?", "Hors Île-de-France"),
     L("Taxe régionale d'une *8 CV* (extrait)", ["ARA, Hauts-de-France : 344 €", "Pays de la Loire : 408 €", "Corse : 424 €", "Nouvelle-Aquitaine : 464 €", "Régions à 60 € : 480 €"], "Trois cent quarante-quatre euros au moins cher, quatre cent quatre-vingts euros dans six régions à soixante euros le cheval."),
     S("136 €", "D'écart entre le *premier* et le *dernier*", "euro", "Cent trente-six euros d'écart."),
     CTA()])

add("C137", "conversion", "10 CV à Nantes : 583,66 €, en 1 ou 4 fois",
    "Exemple pour le changement de titulaire d'une 10 CV à Nantes (Pays de la Loire, 51 € le cheval en 2026) : 510 € de taxe régionale, 13,76 € de taxes fixes et 59,90 € de frais de service CarteGrise4x, soit 583,66 €. Paiement en 1 fois, ou en 4 fois avec PayPal ou Klarna, selon éligibilité.",
    ["prixcartegrise", "nantes", "paiement4fois"],
    [H("10 CV à Nantes : *583,66 €*", "car", "Une dix chevaux à Nantes : cinq cent quatre-vingt-trois euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 510 €", "Taxes fixes : 13,76 €", "Frais de service : 59,90 €"], "Cinq cent dix euros de taxe régionale, treize euros soixante-seize de taxes fixes, cinquante-neuf euros quatre-vingt-dix de frais de service."),
     P("En *1 ou 4 fois*", "PayPal ou Klarna, selon éligibilité. Un crédit vous engage et doit être remboursé.", "cards", "Paiement en une fois, ou en quatre fois avec PayPal ou Klarna, selon éligibilité."),
     CREDIT_CTA()], credit=True)

add("C138", "acquisition", "Reims ou Amiens ? 102 € d'écart",
    "Pour une 6 CV en 2026 : 360 € de taxe régionale à Reims (Grand Est, 60 € le cheval) contre 258 € à Amiens (Hauts-de-France, 43 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "reims", "amiens", "chevalfiscal"],
    [H("Reims ou Amiens : *102 € d'écart*", "map", "Reims ou Amiens ? Cent deux euros d'écart pour la même six chevaux.", "6 CV en 2026"),
     V("Taxe régionale d'une *6 CV*", ("Reims", "6 × 60 € = 360 €"), ("Amiens", "6 × 43 € = 258 €"), "Trois cent soixante euros à Reims, deux cent cinquante-huit à Amiens."),
     CTA()])

add("C139", "pedagogie", "Quiz : une 5 CV en Corse ?",
    "Quiz : combien de taxes pour une 5 CV en Corse en 2026 ? 5 × 53 € = 265 € de taxe régionale, plus 11 € de taxe fixe et 2,76 € d'acheminement : 278,76 € de taxes, hors frais de service.",
    ["quiz", "corse", "prixcartegrise"],
    [H("Quiz : une *5 CV* en Corse ?", "question", "Quiz. Combien de taxes pour une cinq chevaux en Corse ?", "À vous de calculer"),
     P("5 × *53 €*", "Corse : 53 € le cheval, soit 265 €.", "map", "Cinq fois cinquante-trois euros : deux cent soixante-cinq euros.", "1"),
     P("+ *13,76 €*", "Taxe fixe de 11 € et acheminement de 2,76 €.", "doc", "Plus treize euros soixante-seize de taxes fixes.", "2"),
     S("278,76 €", "De taxes, *hors frais de service*", "euro", "Réponse : deux cent soixante-dix-huit euros soixante-seize."),
     CTA()])

add("C140", "conversion", "6 CV à Reims : 423,66 € tout compris",
    "Exemple pour le changement de titulaire d'une 6 CV à Reims (Grand Est, 60 € le cheval en 2026) : 360 € de taxe régionale, 13,76 € de taxes fixes et 49,90 € de frais de service CarteGrise4x, soit 423,66 €.",
    ["prixcartegrise", "reims", "changementdetitulaire"],
    [H("6 CV à Reims : *423,66 €*", "car", "Une six chevaux à Reims : quatre cent vingt-trois euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 360 €", "Taxes fixes : 13,76 €", "Frais de service : 49,90 €"], "Trois cent soixante euros de taxe régionale, treize euros soixante-seize de taxes fixes, quarante-neuf euros quatre-vingt-dix de frais de service."),
     S("423,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : quatre cent vingt-trois euros soixante-six."),
     CTA("Votre prix *tout compris*", "Selon votre département et votre véhicule", "Calculez votre prix sur cartegrise4x.fr.")])

add("C141", "acquisition", "+5 chevaux = +215 € à Lyon",
    "À Lyon (Auvergne-Rhône-Alpes), le cheval fiscal coûte 43 € en 2026 : 172 € de taxe régionale pour une 4 CV, 387 € pour une 9 CV. Cinq chevaux de plus, 215 € de plus. Tarifs 2026, hors taxes fixes.",
    ["chevalfiscal", "lyon", "prixcartegrise"],
    [H("+5 chevaux = *+215 €*", "car", "Cinq chevaux de plus, deux cent quinze euros de plus.", "À Lyon, 2026"),
     V("Taxe régionale à *Lyon*", ("4 CV", "4 × 43 € = 172 €"), ("9 CV", "9 × 43 € = 387 €"), "Cent soixante-douze euros pour une quatre chevaux, trois cent quatre-vingt-sept pour une neuf chevaux."),
     P("Regardez la case *P.6*", "La puissance fiscale figure à la case P.6 de la carte grise.", "doc", "Avant d'acheter, regardez la case P point six.", None),
     CTA()])

add("C142", "pedagogie", "Un cheval de plus, combien ?",
    "Combien coûte un cheval fiscal de plus sur la carte grise en 2026 ? 43 € en Auvergne-Rhône-Alpes et Hauts-de-France, 51 € en Pays de la Loire, 58 € en Nouvelle-Aquitaine, 59,50 € en Occitanie, 60 € en Bretagne, Normandie, Grand Est ou PACA.",
    ["chevalfiscal", "prixcartegrise", "regions"],
    [H("Un cheval de plus : *combien ?*", "question", "Un cheval fiscal de plus sur la carte grise : combien ça coûte ?", "Tarifs 2026"),
     L("*+1 CV* selon la région", ["ARA et Hauts-de-France : +43 €", "Pays de la Loire : +51 €", "Nouvelle-Aquitaine : +58 €", "Occitanie : +59,50 €", "Bretagne, Normandie, Grand Est, PACA : +60 €"], "De quarante-trois euros en Auvergne-Rhône-Alpes à soixante euros en Bretagne ou en Normandie."),
     P("C'est la case *P.6*", "Le nombre de chevaux fiscaux figure à la case P.6.", "doc", "Le nombre de chevaux figure à la case P point six.", None),
     CTA()])

add("C143", "conversion", "7 CV à Montpellier : 480,16 € tout compris",
    "Exemple pour le changement de titulaire d'une 7 CV à Montpellier (Occitanie, 59,50 € le cheval en 2026) : 416,50 € de taxe régionale, 13,76 € de taxes fixes et 49,90 € de frais de service CarteGrise4x, soit 480,16 €.",
    ["prixcartegrise", "montpellier", "changementdetitulaire"],
    [H("7 CV à Montpellier : *480,16 €*", "car", "Une sept chevaux à Montpellier : quatre cent quatre-vingts euros seize, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 416,50 €", "Taxes fixes : 13,76 €", "Frais de service : 49,90 €"], "Quatre cent seize euros cinquante de taxe régionale, treize euros soixante-seize de taxes fixes, quarante-neuf euros quatre-vingt-dix de frais de service."),
     S("480,16 €", "Tout compris, *tarifs 2026*", "euro", "Total : quatre cent quatre-vingts euros seize."),
     CTA("Votre prix *tout compris*", "Selon votre département et votre véhicule", "Calculez votre prix sur cartegrise4x.fr.")])

add("C144", "acquisition", "Mayotte ou Guyane ? 62,50 € d'écart",
    "Pour une 5 CV en 2026 : 150 € de taxe régionale à Mayotte (30 € le cheval) contre 212,50 € en Guyane (42,50 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "mayotte", "guyane", "outremer"],
    [H("Mayotte ou Guyane : *62,50 €*", "map", "Mayotte ou Guyane ? Soixante-deux euros cinquante d'écart pour la même cinq chevaux.", "5 CV en 2026"),
     V("Taxe régionale d'une *5 CV*", ("Guyane", "5 × 42,50 € = 212,50 €"), ("Mayotte", "5 × 30 € = 150 €"), "Deux cent douze euros cinquante en Guyane, cent cinquante à Mayotte."),
     CTA()])

add("C145", "pedagogie", "Quiz : une 9 CV de 14 ans à Lille ?",
    "Quiz : une 9 CV de 14 ans à Lille en 2026. Taxe régionale : 9 × 43 € = 387 €, réduite de 50 % au-delà de 10 ans, soit 193,50 €. Avec 13,76 € de taxes fixes : 207,26 € de taxes, hors frais de service.",
    ["quiz", "lille", "voitureoccasion"],
    [H("Quiz : une *9 CV de 14 ans* à Lille ?", "question", "Quiz. Une neuf chevaux de quatorze ans à Lille : combien de taxes ?", "À vous de calculer"),
     P("9 × *43 €* = 387 €", "Hauts-de-France : 43 € le cheval.", "map", "Neuf fois quarante-trois euros : trois cent quatre-vingt-sept euros.", "1"),
     P("*-50 %* après 10 ans", "La taxe régionale passe à 193,50 €.", "calendar", "Plus de dix ans : moins cinquante pour cent, soit cent quatre-vingt-treize euros cinquante.", "2"),
     S("207,26 €", "Avec les taxes fixes, *hors frais de service*", "euro", "Avec les taxes fixes : deux cent sept euros vingt-six."),
     CTA()])

add("C146", "conversion", "9 CV de 12 ans à Bordeaux : 334,66 €",
    "Exemple pour le changement de titulaire d'une 9 CV de 12 ans à Bordeaux (Nouvelle-Aquitaine, 58 € le cheval en 2026) : 261 € de taxe régionale après la réduction de 50 %, 13,76 € de taxes fixes et 59,90 € de frais de service CarteGrise4x, soit 334,66 €.",
    ["prixcartegrise", "bordeaux", "voitureoccasion"],
    [H("9 CV de 12 ans à Bordeaux : *334,66 €*", "car", "Une neuf chevaux de douze ans à Bordeaux : trois cent trente-quatre euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale -50 % : 261 €", "Taxes fixes : 13,76 €", "Frais de service : 59,90 €"], "Deux cent soixante et un euros de taxe régionale après réduction, treize euros soixante-seize de taxes fixes, cinquante-neuf euros quatre-vingt-dix de frais de service."),
     S("334,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : trois cent trente-quatre euros soixante-six."),
     CTA("Votre prix avec *l'âge* du véhicule", "Réduction appliquée automatiquement", "Calculez votre prix sur cartegrise4x.fr.")])

# ======================= LOT DU 21/12/2026 : C147-C167 (publication du 22 au 28/12/2026) ===================
# Inspiré du bilan du 15-20/12 : formats « tout compris » et « +X chevaux » en tête ; accroches chiffrées dès la 1re seconde.

add("C147", "acquisition", "Paris ou Lyon ? 155,70 € d'écart",
    "Pour une 6 CV en 2026 : 413,70 € de taxe régionale à Paris (Île-de-France, 68,95 € le cheval) contre 258 € à Lyon (Auvergne-Rhône-Alpes, 43 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "paris", "lyon", "chevalfiscal"],
    [H("Paris ou Lyon : *155,70 €*", "map", "Paris ou Lyon ? Cent cinquante-cinq euros soixante-dix d'écart pour la même six chevaux.", "6 CV en 2026"),
     V("Taxe régionale d'une *6 CV*", ("Paris", "6 × 68,95 € = 413,70 €"), ("Lyon", "6 × 43 € = 258 €"), "Quatre cent treize euros soixante-dix à Paris, deux cent cinquante-huit à Lyon."),
     CTA()])

add("C148", "pedagogie", "Quiz : une 4 CV à Paris ?",
    "Quiz : combien de taxes pour une 4 CV à Paris en 2026 ? Île-de-France : 68,95 € le cheval, donc 275,80 € de taxe régionale, plus 11 € de taxe fixe et 2,76 € d'acheminement : 289,56 € de taxes, hors frais de service.",
    ["quiz", "paris", "prixcartegrise"],
    [H("Quiz : une *4 CV* à Paris ?", "question", "Quiz. Une quatre chevaux à Paris : combien de taxes ?", "À vous de calculer"),
     P("4 × *68,95 €*", "Île-de-France : 68,95 € le cheval, soit 275,80 €.", "map", "Quatre fois soixante-huit euros quatre-vingt-quinze : deux cent soixante-quinze euros quatre-vingts.", "1"),
     P("+ *13,76 €*", "Taxe fixe de 11 € et acheminement de 2,76 €.", "doc", "Plus treize euros soixante-seize de taxes fixes.", "2"),
     S("289,56 €", "De taxes, *hors frais de service*", "euro", "Réponse : deux cent quatre-vingt-neuf euros cinquante-six."),
     CTA()])

add("C149", "conversion", "6 CV à Paris : 477,36 € tout compris",
    "Exemple pour le changement de titulaire d'une 6 CV à Paris (Île-de-France, 68,95 € le cheval en 2026) : 413,70 € de taxe régionale, 13,76 € de taxes fixes et 49,90 € de frais de service CarteGrise4x, soit 477,36 €.",
    ["prixcartegrise", "paris", "changementdetitulaire"],
    [H("6 CV à Paris : *477,36 €*", "car", "Une six chevaux à Paris : quatre cent soixante-dix-sept euros trente-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 413,70 €", "Taxes fixes : 13,76 €", "Frais de service : 49,90 €"], "Quatre cent treize euros soixante-dix de taxe régionale, treize euros soixante-seize de taxes fixes, quarante-neuf euros quatre-vingt-dix de frais de service."),
     S("477,36 €", "Tout compris, *tarifs 2026*", "euro", "Total : quatre cent soixante-dix-sept euros trente-six."),
     CTA("Votre prix *tout compris*", "Selon votre département et votre véhicule", "Calculez votre prix sur cartegrise4x.fr.")])

add("C150", "acquisition", "Dijon ou Clermont-Ferrand ? 119 € d'écart",
    "Pour une 7 CV en 2026 : 420 € de taxe régionale à Dijon (Bourgogne-Franche-Comté, 60 € le cheval) contre 301 € à Clermont-Ferrand (Auvergne-Rhône-Alpes, 43 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "dijon", "clermontferrand", "chevalfiscal"],
    [H("Dijon ou Clermont : *119 € d'écart*", "map", "Dijon ou Clermont-Ferrand ? Cent dix-neuf euros d'écart pour la même sept chevaux.", "7 CV en 2026"),
     V("Taxe régionale d'une *7 CV*", ("Dijon", "7 × 60 € = 420 €"), ("Clermont-Ferrand", "7 × 43 € = 301 €"), "Quatre cent vingt euros à Dijon, trois cent un euros à Clermont-Ferrand."),
     CTA()])

add("C151", "pedagogie", "Quiz : une 7 CV de 15 ans à Rennes ?",
    "Quiz : une 7 CV de 15 ans à Rennes en 2026. Taxe régionale : 7 × 60 € = 420 €, réduite de 50 % au-delà de 10 ans, soit 210 €. Avec 13,76 € de taxes fixes : 223,76 € de taxes, hors frais de service.",
    ["quiz", "rennes", "voitureoccasion"],
    [H("Quiz : une *7 CV de 15 ans* à Rennes ?", "question", "Quiz. Une sept chevaux de quinze ans à Rennes : combien de taxes ?", "À vous de calculer"),
     P("7 × *60 €* = 420 €", "Bretagne : 60 € le cheval.", "map", "Sept fois soixante euros : quatre cent vingt euros.", "1"),
     P("*-50 %* après 10 ans", "La taxe régionale passe à 210 €.", "calendar", "Plus de dix ans : moins cinquante pour cent, soit deux cent dix euros.", "2"),
     S("223,76 €", "Avec les taxes fixes, *hors frais de service*", "euro", "Avec les taxes fixes : deux cent vingt-trois euros soixante-seize."),
     CTA()])

add("C152", "conversion", "4 CV à Angers : 257,66 € tout compris",
    "Exemple pour le changement de titulaire d'une 4 CV à Angers (Pays de la Loire, 51 € le cheval en 2026) : 204 € de taxe régionale, 13,76 € de taxes fixes et 39,90 € de frais de service CarteGrise4x (tarif 1 à 4 CV), soit 257,66 €.",
    ["prixcartegrise", "angers", "changementdetitulaire"],
    [H("4 CV à Angers : *257,66 €*", "car", "Une quatre chevaux à Angers : deux cent cinquante-sept euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 204 €", "Taxes fixes : 13,76 €", "Frais de service : 39,90 €"], "Deux cent quatre euros de taxe régionale, treize euros soixante-seize de taxes fixes, trente-neuf euros quatre-vingt-dix de frais de service."),
     S("257,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : deux cent cinquante-sept euros soixante-six."),
     CTA("Votre prix *tout compris*", "Selon votre département et votre véhicule", "Calculez votre prix sur cartegrise4x.fr.")])

add("C153", "acquisition", "+2 chevaux = +137,90 € à Paris",
    "À Paris (Île-de-France), le cheval fiscal coûte 68,95 € en 2026 : 275,80 € de taxe régionale pour une 4 CV, 413,70 € pour une 6 CV. Deux chevaux de plus, 137,90 € de plus. Tarifs 2026, hors taxes fixes.",
    ["chevalfiscal", "paris", "prixcartegrise"],
    [H("+2 chevaux = *+137,90 €*", "car", "Deux chevaux de plus, cent trente-sept euros quatre-vingt-dix de plus.", "À Paris, 2026"),
     V("Taxe régionale à *Paris*", ("4 CV", "4 × 68,95 € = 275,80 €"), ("6 CV", "6 × 68,95 € = 413,70 €"), "Deux cent soixante-quinze euros quatre-vingts pour une quatre chevaux, quatre cent treize euros soixante-dix pour une six chevaux."),
     P("Regardez la case *P.6*", "La puissance fiscale figure à la case P.6 de la carte grise.", "doc", "Avant d'acheter, regardez la case P point six.", None),
     CTA()])

add("C154", "pedagogie", "Voiture offerte à Noël : la carte grise aussi",
    "Une voiture offerte à Noël ? Un don se déclare comme une vente : le certificat de cession indique une cession à titre gratuit, et le nouveau propriétaire a 1 mois pour faire la carte grise à son nom. La taxe régionale est due comme pour un achat.",
    ["voitureoccasion", "changementdetitulaire", "noel"],
    [H("Voiture offerte ? *1 mois* aussi", "calendar", "Une voiture offerte à Noël ? La carte grise aussi a un délai.", "Don de véhicule"),
     P("Cession *à titre gratuit*", "Le certificat de cession sert aussi pour un don.", "doc", "Un don se déclare avec le certificat de cession, en cochant la cession à titre gratuit.", "1"),
     P("*1 mois* pour le nouveau titulaire", "Même délai que pour un achat, taxe régionale comprise.", "calendar", "Le nouveau propriétaire a un mois pour faire la carte grise, avec la même taxe régionale.", "2"),
     CTA("Faites la démarche *en ligne*", "Même pendant les fêtes", "Faites la démarche en ligne sur cartegrise4x.fr.")])

add("C155", "conversion", "8 CV à Lyon : 417,66 € tout compris",
    "Exemple pour le changement de titulaire d'une 8 CV à Lyon (Auvergne-Rhône-Alpes, 43 € le cheval en 2026) : 344 € de taxe régionale, 13,76 € de taxes fixes et 59,90 € de frais de service CarteGrise4x (tarif 8 à 10 CV), soit 417,66 €.",
    ["prixcartegrise", "lyon", "changementdetitulaire"],
    [H("8 CV à Lyon : *417,66 €*", "car", "Une huit chevaux à Lyon : quatre cent dix-sept euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 344 €", "Taxes fixes : 13,76 €", "Frais de service : 59,90 €"], "Trois cent quarante-quatre euros de taxe régionale, treize euros soixante-seize de taxes fixes, cinquante-neuf euros quatre-vingt-dix de frais de service."),
     S("417,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : quatre cent dix-sept euros soixante-six."),
     CTA("Votre prix *tout compris*", "Selon votre département et votre véhicule", "Calculez votre prix sur cartegrise4x.fr.")])

add("C156", "acquisition", "Angers ou Poitiers ? 28 € d'écart",
    "Pour une 4 CV en 2026 : 204 € de taxe régionale à Angers (Pays de la Loire, 51 € le cheval) contre 232 € à Poitiers (Nouvelle-Aquitaine, 58 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "angers", "poitiers", "chevalfiscal"],
    [H("Angers ou Poitiers : *28 € d'écart*", "map", "Angers ou Poitiers ? Vingt-huit euros d'écart pour la même quatre chevaux.", "4 CV en 2026"),
     V("Taxe régionale d'une *4 CV*", ("Poitiers", "4 × 58 € = 232 €"), ("Angers", "4 × 51 € = 204 €"), "Deux cent trente-deux euros à Poitiers, deux cent quatre à Angers."),
     CTA()])

add("C157", "pedagogie", "Quiz : une 3 CV à Ajaccio ?",
    "Quiz : combien de taxes pour une 3 CV à Ajaccio en 2026 ? Corse : 53 € le cheval, donc 159 € de taxe régionale, plus 11 € de taxe fixe et 2,76 € d'acheminement : 172,76 € de taxes, hors frais de service.",
    ["quiz", "ajaccio", "corse", "prixcartegrise"],
    [H("Quiz : une *3 CV* à Ajaccio ?", "question", "Quiz. Une trois chevaux à Ajaccio : combien de taxes ?", "À vous de calculer"),
     P("3 × *53 €*", "Corse : 53 € le cheval, soit 159 €.", "map", "Trois fois cinquante-trois euros : cent cinquante-neuf euros.", "1"),
     P("+ *13,76 €*", "Taxe fixe de 11 € et acheminement de 2,76 €.", "doc", "Plus treize euros soixante-seize de taxes fixes.", "2"),
     S("172,76 €", "De taxes, *hors frais de service*", "euro", "Réponse : cent soixante-douze euros soixante-seize."),
     CTA()])

add("C158", "conversion", "7 CV à Dijon : 483,66 € tout compris",
    "Exemple pour le changement de titulaire d'une 7 CV à Dijon (Bourgogne-Franche-Comté, 60 € le cheval en 2026) : 420 € de taxe régionale, 13,76 € de taxes fixes et 49,90 € de frais de service CarteGrise4x, soit 483,66 €.",
    ["prixcartegrise", "dijon", "changementdetitulaire"],
    [H("7 CV à Dijon : *483,66 €*", "car", "Une sept chevaux à Dijon : quatre cent quatre-vingt-trois euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 420 €", "Taxes fixes : 13,76 €", "Frais de service : 49,90 €"], "Quatre cent vingt euros de taxe régionale, treize euros soixante-seize de taxes fixes, quarante-neuf euros quatre-vingt-dix de frais de service."),
     S("483,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : quatre cent quatre-vingt-trois euros soixante-six."),
     CTA("Votre prix *tout compris*", "Selon votre département et votre véhicule", "Calculez votre prix sur cartegrise4x.fr.")])

add("C159", "acquisition", "La Réunion ou Paris ? 62,65 € d'écart",
    "Pour une 7 CV en 2026 : 420 € de taxe régionale à La Réunion (60 € le cheval) contre 482,65 € à Paris (Île-de-France, 68,95 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "lareunion", "paris", "chevalfiscal"],
    [H("La Réunion ou Paris : *62,65 €*", "map", "La Réunion ou Paris ? Soixante-deux euros soixante-cinq d'écart pour la même sept chevaux.", "7 CV en 2026"),
     V("Taxe régionale d'une *7 CV*", ("Paris", "7 × 68,95 € = 482,65 €"), ("La Réunion", "7 × 60 € = 420 €"), "Quatre cent quatre-vingt-deux euros soixante-cinq à Paris, quatre cent vingt euros à La Réunion."),
     CTA()])

add("C160", "pedagogie", "Chevaux moteur ou chevaux fiscaux ?",
    "Les chevaux annoncés par le constructeur ne sont pas les chevaux fiscaux. La taxe régionale de la carte grise se calcule sur la puissance fiscale, inscrite à la case P.6 du certificat d'immatriculation.",
    ["chevalfiscal", "prixcartegrise", "astuce"],
    [H("110 ch, mais combien de *CV* ?", "question", "Votre voiture fait cent dix chevaux ? Ce n'est pas ce qui compte pour la carte grise.", "Bon à savoir"),
     V("Deux puissances différentes", ("Chevaux moteur (ch)", "Puissance du moteur, annoncée par le constructeur"), ("Chevaux fiscaux (CV)", "Base du calcul de la taxe régionale"), "Les chevaux moteur mesurent la puissance du moteur. Les chevaux fiscaux servent au calcul de la taxe."),
     P("Regardez la case *P.6*", "La puissance fiscale figure à la case P.6 de la carte grise.", "doc", "La puissance fiscale figure à la case P point six.", None),
     CTA()])

add("C161", "conversion", "5 CV à Poitiers : 353,66 € tout compris",
    "Exemple pour le changement de titulaire d'une 5 CV à Poitiers (Nouvelle-Aquitaine, 58 € le cheval en 2026) : 290 € de taxe régionale, 13,76 € de taxes fixes et 49,90 € de frais de service CarteGrise4x, soit 353,66 €.",
    ["prixcartegrise", "poitiers", "changementdetitulaire"],
    [H("5 CV à Poitiers : *353,66 €*", "car", "Une cinq chevaux à Poitiers : trois cent cinquante-trois euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 290 €", "Taxes fixes : 13,76 €", "Frais de service : 49,90 €"], "Deux cent quatre-vingt-dix euros de taxe régionale, treize euros soixante-seize de taxes fixes, quarante-neuf euros quatre-vingt-dix de frais de service."),
     S("353,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : trois cent cinquante-trois euros soixante-six."),
     CTA("Votre prix *tout compris*", "Selon votre département et votre véhicule", "Calculez votre prix sur cartegrise4x.fr.")])

add("C162", "acquisition", "Orléans ou Le Mans ? 81 € d'écart",
    "Pour une 9 CV en 2026 : 540 € de taxe régionale à Orléans (Centre-Val de Loire, 60 € le cheval) contre 459 € au Mans (Pays de la Loire, 51 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "orleans", "lemans", "chevalfiscal"],
    [H("Orléans ou Le Mans : *81 € d'écart*", "map", "Orléans ou Le Mans ? Quatre-vingt-un euros d'écart pour la même neuf chevaux.", "9 CV en 2026"),
     V("Taxe régionale d'une *9 CV*", ("Orléans", "9 × 60 € = 540 €"), ("Le Mans", "9 × 51 € = 459 €"), "Cinq cent quarante euros à Orléans, quatre cent cinquante-neuf au Mans."),
     CTA()])

add("C163", "pedagogie", "Quiz : une 6 CV en Martinique ?",
    "Quiz : combien de taxes pour une 6 CV en Martinique en 2026 ? 6 × 53 € = 318 € de taxe régionale, plus 11 € de taxe fixe et 2,76 € d'acheminement : 331,76 € de taxes, hors frais de service.",
    ["quiz", "martinique", "outremer", "prixcartegrise"],
    [H("Quiz : une *6 CV* en Martinique ?", "question", "Quiz. Une six chevaux en Martinique : combien de taxes ?", "À vous de calculer"),
     P("6 × *53 €*", "Martinique : 53 € le cheval, soit 318 €.", "map", "Six fois cinquante-trois euros : trois cent dix-huit euros.", "1"),
     P("+ *13,76 €*", "Taxe fixe de 11 € et acheminement de 2,76 €.", "doc", "Plus treize euros soixante-seize de taxes fixes.", "2"),
     S("331,76 €", "De taxes, *hors frais de service*", "euro", "Réponse : trois cent trente et un euros soixante-seize."),
     CTA()])

add("C164", "conversion", "9 CV à Orléans : 613,66 €, en 1 ou 4 fois",
    "Exemple pour le changement de titulaire d'une 9 CV à Orléans (Centre-Val de Loire, 60 € le cheval en 2026) : 540 € de taxe régionale, 13,76 € de taxes fixes et 59,90 € de frais de service CarteGrise4x, soit 613,66 €. Paiement en 1 fois, ou en 4 fois avec PayPal ou Klarna, selon éligibilité.",
    ["prixcartegrise", "orleans", "paiement4fois"],
    [H("9 CV à Orléans : *613,66 €*", "car", "Une neuf chevaux à Orléans : six cent treize euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 540 €", "Taxes fixes : 13,76 €", "Frais de service : 59,90 €"], "Cinq cent quarante euros de taxe régionale, treize euros soixante-seize de taxes fixes, cinquante-neuf euros quatre-vingt-dix de frais de service."),
     P("En *1 ou 4 fois*", "PayPal ou Klarna, selon éligibilité. Un crédit vous engage et doit être remboursé.", "cards", "Paiement en une fois, ou en quatre fois avec PayPal ou Klarna, selon éligibilité."),
     CREDIT_CTA()], credit=True)

add("C165", "acquisition", "Le classement 2026 pour une 6 CV",
    "Taxe régionale d'une 6 CV en 2026 (hors taxes fixes) : 180 € à Mayotte, 246 € en Guadeloupe, 258 € en Auvergne-Rhône-Alpes et Hauts-de-France, 306 € en Pays de la Loire, 348 € en Nouvelle-Aquitaine, 360 € en Bretagne ou en Normandie, 413,70 € en Île-de-France.",
    ["prixcartegrise", "chevalfiscal", "regions"],
    [H("6 CV : de *180 €* à *413,70 €*", "map", "Une six chevaux : de cent quatre-vingts à quatre cent treize euros soixante-dix de taxe régionale.", "Classement 2026"),
     L("Taxe régionale d'une *6 CV*", ["Mayotte : 180 €", "Auvergne-Rhône-Alpes, Hauts-de-France : 258 €", "Pays de la Loire : 306 €", "Bretagne, Normandie : 360 €", "Île-de-France : 413,70 €"], "Cent quatre-vingts euros à Mayotte, deux cent cinquante-huit en Auvergne-Rhône-Alpes, trois cent six en Pays de la Loire, trois cent soixante en Bretagne, quatre cent treize euros soixante-dix en Île-de-France."),
     CTA()])

add("C166", "pedagogie", "Quiz : une 10 CV de 11 ans à Marseille ?",
    "Quiz : une 10 CV de 11 ans à Marseille en 2026. Taxe régionale : 10 × 60 € = 600 €, réduite de 50 % au-delà de 10 ans, soit 300 €. Avec 13,76 € de taxes fixes : 313,76 € de taxes, hors frais de service.",
    ["quiz", "marseille", "voitureoccasion"],
    [H("Quiz : une *10 CV de 11 ans* à Marseille ?", "question", "Quiz. Une dix chevaux de onze ans à Marseille : combien de taxes ?", "À vous de calculer"),
     P("10 × *60 €* = 600 €", "PACA : 60 € le cheval.", "map", "Dix fois soixante euros : six cents euros.", "1"),
     P("*-50 %* après 10 ans", "La taxe régionale passe à 300 €.", "calendar", "Plus de dix ans : moins cinquante pour cent, soit trois cents euros.", "2"),
     S("313,76 €", "Avec les taxes fixes, *hors frais de service*", "euro", "Avec les taxes fixes : trois cent treize euros soixante-seize."),
     CTA()])

add("C167", "conversion", "7 CV de 11 ans à Marseille : 273,66 €",
    "Exemple pour le changement de titulaire d'une 7 CV de 11 ans à Marseille (PACA, 60 € le cheval en 2026) : 210 € de taxe régionale après la réduction de 50 %, 13,76 € de taxes fixes et 49,90 € de frais de service CarteGrise4x, soit 273,66 €.",
    ["prixcartegrise", "marseille", "voitureoccasion"],
    [H("7 CV de 11 ans à Marseille : *273,66 €*", "car", "Une sept chevaux de onze ans à Marseille : deux cent soixante-treize euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale -50 % : 210 €", "Taxes fixes : 13,76 €", "Frais de service : 49,90 €"], "Deux cent dix euros de taxe régionale après réduction, treize euros soixante-seize de taxes fixes, quarante-neuf euros quatre-vingt-dix de frais de service."),
     S("273,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : deux cent soixante-treize euros soixante-six."),
     CTA("Votre prix avec *l'âge* du véhicule", "Réduction appliquée automatiquement", "Calculez votre prix sur cartegrise4x.fr.")])

# ======================= LOT DU 28/12/2026 (C168-C188, publication du 29/12/2026 au 04/01/2027) ==================
# Du 29 au 31/12 : tarifs 2026. À partir du 01/01/2027 : aucun tarif régional ni montant de taxe (barèmes 2027 non vérifiés).
add("C168", "acquisition", "Paris ou Bordeaux ? 65,70 € d'écart",
    "Pour une 6 CV en 2026 : 413,70 € de taxe régionale à Paris (Île-de-France, 68,95 € le cheval) contre 348 € à Bordeaux (Nouvelle-Aquitaine, 58 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "paris", "bordeaux", "chevalfiscal"],
    [H("Paris ou Bordeaux ? *65,70 €* d'écart", "map", "Même six chevaux, Paris ou Bordeaux : soixante-cinq euros soixante-dix d'écart.", "6 CV en 2026"),
     V("Taxe régionale d'une *6 CV*", ("Paris", "6 × 68,95 € = 413,70 €"), ("Bordeaux", "6 × 58 € = 348 €"), "À Paris, quatre cent treize euros soixante-dix. À Bordeaux, trois cent quarante-huit euros."),
     P("Pourquoi ?", "Chaque région fixe le prix de son cheval fiscal.", "map", "Chaque région fixe le prix de son cheval fiscal.", None),
     CTA()])

add("C169", "pedagogie", "Quiz : une 5 CV à Paris ?",
    "Quiz : combien de taxes pour une 5 CV à Paris en 2026 ? Île-de-France : 68,95 € le cheval, donc 344,75 € de taxe régionale, plus 11 € de taxe fixe et 2,76 € d'acheminement : 358,51 € de taxes, hors frais de service.",
    ["quiz", "paris", "chevalfiscal"],
    [H("Quiz : une *5 CV* à Paris ?", "question", "Quiz. Une cinq chevaux à Paris : combien de taxes ?", "À vous de calculer"),
     P("5 × *68,95 €* = 344,75 €", "Île-de-France : 68,95 € le cheval en 2026.", "map", "Cinq fois soixante-huit euros quatre-vingt-quinze : trois cent quarante-quatre euros soixante-quinze.", "1"),
     P("+ *13,76 €* de taxes fixes", "11 € de taxe fixe et 2,76 € d'acheminement.", "doc", "Plus onze euros de taxe fixe et deux euros soixante-seize d'acheminement.", "2"),
     S("358,51 €", "De taxes, *hors frais de service*", "euro", "Réponse : trois cent cinquante-huit euros cinquante et un."),
     CTA()])

add("C170", "conversion", "5 CV à Paris : 408,41 € tout compris",
    "Exemple pour le changement de titulaire d'une 5 CV à Paris (Île-de-France, 68,95 € le cheval en 2026) : 344,75 € de taxe régionale, 13,76 € de taxes fixes et 49,90 € de frais de service CarteGrise4x, soit 408,41 €.",
    ["prixcartegrise", "paris", "changementdetitulaire"],
    [H("5 CV à Paris : *408,41 €*", "car", "Une cinq chevaux à Paris : quatre cent huit euros quarante et un, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 344,75 €", "Taxes fixes : 13,76 €", "Frais de service : 49,90 €"], "Trois cent quarante-quatre euros soixante-quinze de taxe régionale, treize euros soixante-seize de taxes fixes, quarante-neuf euros quatre-vingt-dix de frais de service."),
     S("408,41 €", "Tout compris, *tarifs 2026*", "euro", "Total : quatre cent huit euros quarante et un."),
     CTA("Votre prix *exact* en ligne", "Selon votre département et votre véhicule", "Calculez votre prix sur cartegrise4x.fr.")])

add("C171", "acquisition", "Toulouse ou Paris ? 66,15 € d'écart",
    "Pour une 7 CV en 2026 : 416,50 € de taxe régionale à Toulouse (Occitanie, 59,50 € le cheval) contre 482,65 € à Paris (Île-de-France, 68,95 € le cheval). Tarifs 2026, hors taxes fixes.",
    ["prixcartegrise", "toulouse", "paris", "chevalfiscal"],
    [H("Toulouse ou Paris ? *66,15 €* d'écart", "map", "Même sept chevaux, Toulouse ou Paris : soixante-six euros quinze d'écart.", "7 CV en 2026"),
     V("Taxe régionale d'une *7 CV*", ("Toulouse", "7 × 59,50 € = 416,50 €"), ("Paris", "7 × 68,95 € = 482,65 €"), "À Toulouse, quatre cent seize euros cinquante. À Paris, quatre cent quatre-vingt-deux euros soixante-cinq."),
     CTA()])

add("C172", "pedagogie", "Quiz : une 6 CV de 12 ans à Lyon ?",
    "Quiz : une 6 CV de 12 ans à Lyon en 2026. Taxe régionale : 6 × 43 € = 258 €, réduite de 50 % au-delà de 10 ans, soit 129 €. Avec 13,76 € de taxes fixes : 142,76 € de taxes, hors frais de service.",
    ["quiz", "lyon", "voitureoccasion"],
    [H("Quiz : une *6 CV de 12 ans* à Lyon ?", "question", "Quiz. Une six chevaux de douze ans à Lyon : combien de taxes ?", "À vous de calculer"),
     P("6 × *43 €* = 258 €", "Auvergne-Rhône-Alpes : 43 € le cheval.", "map", "Six fois quarante-trois euros : deux cent cinquante-huit euros.", "1"),
     P("*-50 %* après 10 ans", "La taxe régionale passe à 129 €.", "calendar", "Plus de dix ans : moins cinquante pour cent, soit cent vingt-neuf euros.", "2"),
     S("142,76 €", "Avec les taxes fixes, *hors frais de service*", "euro", "Avec les taxes fixes : cent quarante-deux euros soixante-seize."),
     CTA()])

add("C173", "conversion", "6 CV à Toulouse : 420,66 € tout compris",
    "Exemple pour le changement de titulaire d'une 6 CV à Toulouse (Occitanie, 59,50 € le cheval en 2026) : 357 € de taxe régionale, 13,76 € de taxes fixes et 49,90 € de frais de service CarteGrise4x, soit 420,66 €.",
    ["prixcartegrise", "toulouse", "changementdetitulaire"],
    [H("6 CV à Toulouse : *420,66 €*", "car", "Une six chevaux à Toulouse : quatre cent vingt euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 357 €", "Taxes fixes : 13,76 €", "Frais de service : 49,90 €"], "Trois cent cinquante-sept euros de taxe régionale, treize euros soixante-seize de taxes fixes, quarante-neuf euros quatre-vingt-dix de frais de service."),
     S("420,66 €", "Tout compris, *tarifs 2026*", "euro", "Total : quatre cent vingt euros soixante-six."),
     CTA()])

add("C174", "acquisition", "Le classement 2026 pour une 7 CV",
    "Taxe régionale d'une 7 CV en 2026 (hors taxes fixes) : 210 € à Mayotte, 287 € en Guadeloupe, 301 € en Auvergne-Rhône-Alpes et Hauts-de-France, 357 € en Pays de la Loire, 406 € en Nouvelle-Aquitaine, 420 € en Bretagne ou en Normandie, 482,65 € en Île-de-France.",
    ["prixcartegrise", "chevalfiscal", "regions"],
    [H("7 CV : de *210 €* à *482,65 €*", "map", "Une sept chevaux : de deux cent dix à quatre cent quatre-vingt-deux euros soixante-cinq de taxe régionale.", "Classement 2026"),
     L("Taxe régionale d'une *7 CV*", ["Mayotte : 210 €", "Auvergne-Rhône-Alpes, Hauts-de-France : 301 €", "Pays de la Loire : 357 €", "Bretagne, Normandie : 420 €", "Île-de-France : 482,65 €"], "Deux cent dix euros à Mayotte, trois cent un en Auvergne-Rhône-Alpes, trois cent cinquante-sept en Pays de la Loire, quatre cent vingt en Bretagne, quatre cent quatre-vingt-deux euros soixante-cinq en Île-de-France."),
     CTA()])

add("C175", "pedagogie", "Quiz : une 7 CV à Paris ?",
    "Quiz : combien de taxes pour une 7 CV à Paris en 2026 ? Île-de-France : 68,95 € le cheval, donc 482,65 € de taxe régionale, plus 11 € de taxe fixe et 2,76 € d'acheminement : 496,41 € de taxes, hors frais de service.",
    ["quiz", "paris", "chevalfiscal"],
    [H("Quiz : une *7 CV* à Paris ?", "question", "Quiz. Une sept chevaux à Paris : combien de taxes ?", "À vous de calculer"),
     P("7 × *68,95 €* = 482,65 €", "Île-de-France : 68,95 € le cheval en 2026.", "map", "Sept fois soixante-huit euros quatre-vingt-quinze : quatre cent quatre-vingt-deux euros soixante-cinq.", "1"),
     P("+ *13,76 €* de taxes fixes", "11 € de taxe fixe et 2,76 € d'acheminement.", "doc", "Plus treize euros soixante-seize de taxes fixes.", "2"),
     S("496,41 €", "De taxes, *hors frais de service*", "euro", "Réponse : quatre cent quatre-vingt-seize euros quarante et un."),
     CTA()])

add("C176", "conversion", "10 CV à Lille : 503,66 €, en 1 ou 4 fois",
    "Exemple pour le changement de titulaire d'une 10 CV à Lille (Hauts-de-France, 43 € le cheval en 2026) : 430 € de taxe régionale, 13,76 € de taxes fixes et 59,90 € de frais de service CarteGrise4x, soit 503,66 €. Paiement en 1 fois, ou en 4 fois avec PayPal ou Klarna, selon éligibilité.",
    ["prixcartegrise", "lille", "paiement4fois"],
    [H("10 CV à Lille : *503,66 €*", "car", "Une dix chevaux à Lille : cinq cent trois euros soixante-six, tout compris.", "Changement de titulaire"),
     L("Le détail", ["Taxe régionale : 430 €", "Taxes fixes : 13,76 €", "Frais de service : 59,90 €"], "Quatre cent trente euros de taxe régionale, treize euros soixante-seize de taxes fixes, cinquante-neuf euros quatre-vingt-dix de frais de service."),
     P("En *1 ou 4 fois*", "PayPal ou Klarna, selon éligibilité. Un crédit vous engage et doit être remboursé.", "cards", "Paiement en une fois, ou en quatre fois avec PayPal ou Klarna, selon éligibilité."),
     CREDIT_CTA()], credit=True)

add("C177", "acquisition", "Nouvelle année : le prix du cheval fiscal a-t-il changé ?",
    "Chaque région vote le prix de son cheval fiscal et peut le modifier, notamment au 1er janvier. Un tarif relevé l'an dernier n'est peut-être plus le bon : avant d'acheter, calculez votre prix à la date de votre démarche.",
    ["prixcartegrise", "chevalfiscal", "nouvelan"],
    [H("Nouvelle année, *nouveau tarif* ?", "calendar", "Nouvelle année : le prix de votre carte grise a peut-être changé.", "Bon à savoir"),
     P("Chaque région *vote* son tarif", "Le prix du cheval fiscal est fixé par le conseil régional.", "map", "Chaque région vote le prix de son cheval fiscal.", "1"),
     P("Il peut changer au *1er janvier*", "Un tarif noté l'an dernier n'est peut-être plus le bon.", "warn", "Il peut changer, notamment au premier janvier.", "2"),
     CTA("Votre prix *à jour*", "Calculé à la date de votre démarche", "Calculez votre prix sur cartegrise4x.fr.")])

add("C178", "pedagogie", "kW, cm³ ou CV : lequel compte ?",
    "Sur la carte grise, la case P.1 indique la cylindrée (cm³), la case P.2 la puissance en kW et la case P.6 la puissance fiscale (CV). Pour la taxe régionale, seule la case P.6 compte.",
    ["chevalfiscal", "cartegrise", "astuceauto"],
    [H("kW, cm³ ou CV : *lequel compte* ?", "question", "Kilowatts, centimètres cubes ou chevaux fiscaux : lequel compte pour la carte grise ?", "Lire sa carte grise"),
     L("3 cases, *3 mesures*", ["P.1 : cylindrée (cm³)", "P.2 : puissance (kW)", "P.6 : puissance fiscale (CV)"], "Case P point un : la cylindrée. Case P point deux : la puissance en kilowatts. Case P point six : la puissance fiscale."),
     P("Seule la *P.6* compte", "La taxe régionale se calcule sur les chevaux fiscaux.", "doc", "Pour la taxe régionale, seule la case P point six compte."),
     CTA()])

add("C179", "conversion", "Jour férié : le formulaire reste ouvert",
    "Le 1er janvier est férié, mais le formulaire en ligne reste accessible. Remplissez votre demande quand vous voulez : dossier complet traité sous 12 h ouvrées.",
    ["cartegriseenligne", "nouvelan", "changementdetitulaire"],
    [H("Jour férié ? Le formulaire *reste ouvert*", "phone", "Jour férié ? Le formulaire en ligne reste ouvert.", "1er janvier"),
     P("En ligne, *quand vous voulez*", "Pas de guichet, pas de rendez-vous.", "house", "Faites votre demande quand vous voulez, sans guichet ni rendez-vous.", None),
     S("12 h", "Dossier complet traité sous *12 h ouvrées*", "clock", "Dossier complet traité sous douze heures ouvrées."),
     CTA("Commencez *maintenant*", "Prix calculé selon votre département", "Commencez sur cartegrise4x.fr.")])

add("C180", "acquisition", "Avant de vous déplacer : 3 infos à demander",
    "Avant d'aller voir une voiture d'occasion, demandez au vendeur : la puissance fiscale (case P.6) pour estimer la carte grise, la date de 1re immatriculation (case B) et la date du dernier contrôle technique, qui doit avoir moins de 6 mois pour une vente.",
    ["voitureoccasion", "achatvoiture", "astuce"],
    [H("Avant de vous déplacer, *3 questions*", "phone", "Avant d'aller voir une voiture d'occasion, posez trois questions au vendeur.", "Voiture d'occasion"),
     P("La *case P.6*", "La puissance fiscale, pour estimer la carte grise.", "doc", "Un : la puissance fiscale, case P point six, pour estimer la carte grise.", "1"),
     P("La *case B*", "La date de 1re immatriculation.", "calendar", "Deux : la date de première immatriculation, case B.", "2"),
     P("Le *contrôle technique*", "Moins de 6 mois pour une vente.", "check", "Trois : la date du contrôle technique, qui doit avoir moins de six mois.", "3"),
     CTA()])

add("C181", "pedagogie", "Quiz : vendue le 28/12, quelles dates limites ?",
    "Quiz : une voiture vendue le 28 décembre 2026. Le vendeur a 15 jours pour déclarer la cession, soit jusqu'au 12 janvier 2027. L'acheteur a 1 mois pour faire la carte grise à son nom, soit jusqu'au 28 janvier 2027.",
    ["quiz", "voitureoccasion", "delai"],
    [H("Vendue le *28/12* : quelles dates limites ?", "question", "Quiz. Une voiture vendue le vingt-huit décembre : quelles dates limites ?", "À vous de trouver"),
     P("Vendeur : *15 jours*", "Déclaration de cession avant le 12/01/2027.", "swap", "Le vendeur a quinze jours pour déclarer la cession : jusqu'au douze janvier.", "1"),
     P("Acheteur : *1 mois*", "Carte grise à son nom avant le 28/01/2027.", "calendar", "L'acheteur a un mois pour la carte grise : jusqu'au vingt-huit janvier.", "2"),
     CTA()])

add("C182", "conversion", "Après les fêtes : payez en 1 ou 4 fois",
    "Budget serré après les fêtes ? Réglez votre carte grise en 1 fois, ou en 4 fois avec PayPal ou Klarna, selon éligibilité. Le prix total est affiché avant de payer.",
    ["paiement4fois", "budget", "cartegrise"],
    [H("Après les fêtes, *étalez* la carte grise", "cards", "Budget serré après les fêtes ? Étalez le paiement de votre carte grise.", "Paiement"),
     P("En *1 ou 4 fois*", "PayPal ou Klarna, selon éligibilité. Un crédit vous engage et doit être remboursé.", "cards", "Payez en une fois, ou en quatre fois avec PayPal ou Klarna, selon éligibilité.", None),
     P("Le prix *affiché avant*", "Taxes et frais détaillés avant de payer.", "check", "Le prix total est affiché avant de payer."),
     CREDIT_CTA()], credit=True)

add("C183", "acquisition", "3 erreurs à éviter en achetant une occasion",
    "Trois erreurs fréquentes à l'achat d'une voiture d'occasion : croire qu'on a 3 mois pour la carte grise (c'est 1 mois), repartir sans le code de cession, accepter un contrôle technique de plus de 6 mois.",
    ["voitureoccasion", "achatvoiture", "erreurs"],
    [H("Occasion : *3 erreurs* à éviter", "warn", "Vous achetez une occasion ? Évitez ces trois erreurs.", "Voiture d'occasion"),
     P("Croire qu'on a *3 mois*", "C'est 1 mois pour la carte grise.", "calendar", "Un : croire qu'on a trois mois. C'est un mois.", "1"),
     P("Oublier le *code de cession*", "Le vendeur le remet après sa déclaration.", "key", "Deux : repartir sans le code de cession.", "2"),
     P("Un *CT trop vieux*", "Plus de 6 mois : il n'est plus valable pour vendre.", "cross", "Trois : accepter un contrôle technique de plus de six mois.", "3"),
     CTA()])

add("C184", "pedagogie", "Certificat de cession : à remplir à deux",
    "Le certificat de cession se remplit à deux : le vendeur et l'acheteur le signent, avec la date et l'heure de la vente. Chacun garde un exemplaire : il sert de preuve en cas d'amende ou de litige.",
    ["certificatdecession", "voitureoccasion", "vendresavoiture"],
    [H("Certificat de cession : *à deux*", "swap", "Le certificat de cession se remplit à deux.", "Vente d'une voiture"),
     ST("Les bons réflexes", ["Date et heure de la vente", "Signature du vendeur et de l'acheteur", "Un exemplaire chacun"], "La date et l'heure de la vente, les deux signatures, et un exemplaire pour chacun."),
     P("Gardez le *vôtre*", "Il prouve la date de la vente.", "shield", "Gardez le vôtre : il prouve la date de la vente."),
     CTA()])

add("C185", "conversion", "Résolution 2027 : une carte grise à jour",
    "Bonne résolution pour 2027 : une carte grise à jour. Après un achat d'occasion, vous avez 1 mois pour la mettre à votre nom. Après un déménagement, 1 mois pour changer l'adresse. Les deux démarches se font en ligne.",
    ["cartegriseenligne", "changementdadresse", "nouvelan"],
    [H("Résolution 2027 : une carte grise *à jour*", "check", "Bonne résolution pour deux mille vingt-sept : une carte grise à jour.", "Nouvelle année"),
     L("2 démarches, *1 mois*", ["Achat d'occasion : 1 mois", "Déménagement : 1 mois"], "Achat d'occasion : un mois. Déménagement : un mois aussi."),
     P("Tout se fait *en ligne*", "Sans vous déplacer.", "phone", "Les deux démarches se font en ligne."),
     CTA()])

add("C186", "acquisition", "Acheter la voiture d'un proche : mêmes règles",
    "Vous rachetez la voiture d'un parent ou d'un ami ? La démarche est la même qu'avec un inconnu : certificat de cession signé, carte grise barrée, déclaration de cession par le vendeur sous 15 jours, carte grise à votre nom sous 1 mois.",
    ["voitureoccasion", "famille", "changementdetitulaire"],
    [H("La voiture d'un proche ? *Mêmes règles*", "swap", "Vous rachetez la voiture d'un proche ? Les règles sont les mêmes.", "Achat en famille"),
     L("Ce qu'il faut", ["Certificat de cession signé", "Carte grise barrée", "Déclaration de cession : 15 jours", "Carte grise à votre nom : 1 mois"], "Certificat de cession signé, carte grise barrée, déclaration de cession sous quinze jours, et carte grise à votre nom sous un mois."),
     CTA()])

add("C187", "pedagogie", "Plaque, VIN, P.6 : 3 vérifications avant d'acheter",
    "Avant d'acheter, comparez la carte grise et la voiture : la plaque (case A), le numéro VIN (case E), gravé aussi sur le véhicule, et la puissance fiscale (case P.6), qui sert au calcul de la taxe régionale.",
    ["voitureoccasion", "vin", "achatvoiture"],
    [H("Avant d'acheter, *3 vérifications*", "doc", "Avant d'acheter, comparez la carte grise et la voiture.", "Voiture d'occasion"),
     P("Case A : la *plaque*", "Le même numéro que sur la voiture.", "plate", "Case A : la plaque, identique à celle de la voiture.", "1"),
     P("Case E : le *VIN*", "Le même numéro que celui gravé sur le véhicule.", "key", "Case E : le numéro VIN, le même que celui gravé sur le véhicule.", "2"),
     P("Case P.6 : les *CV*", "Elle sert au calcul de la taxe régionale.", "euro", "Case P point six : les chevaux fiscaux, pour le calcul de la taxe.", "3"),
     CTA()])

add("C188", "conversion", "Lundi : votre dossier traité sous 12 h ouvrées",
    "Un achat d'occasion pendant les fêtes ? Faites la carte grise en ligne dès maintenant : dossier complet traité sous 12 h ouvrées, prix affiché avant de payer.",
    ["changementdetitulaire", "cartegriseenligne", "voitureoccasion"],
    [H("Achat pendant les fêtes ? *On s'en occupe*", "car", "Un achat d'occasion pendant les fêtes ? Faites la carte grise dès maintenant.", "Changement de titulaire"),
     S("12 h", "Dossier complet traité sous *12 h ouvrées*", "clock", "Dossier complet traité sous douze heures ouvrées."),
     P("Prix *affiché avant*", "Taxes et frais détaillés avant de payer.", "check", "Le prix est affiché avant de payer."),
     CTA()])

if __name__ == "__main__":
    assert len(C) == 188, len(C)
    assert len({c["id"] for c in C}) == 188
    json.dump(C, open("concepts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    from collections import Counter; print(len(C), Counter(c["category"] for c in C))
