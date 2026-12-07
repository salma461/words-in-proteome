def lire_mots (english-common-words) :
    mots = []
    with open(english-common-words, "r") as f:
        for line in f:
            mot = line.strip().upper()
            if len(mot) >= 3:
                mots.append(mot)
    return mots


mots = lire_mots("english-common-words.txt")
print(len(mots))
print(mots[:10])