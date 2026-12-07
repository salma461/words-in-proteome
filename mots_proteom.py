import gzip
def lire_mots (fichier) :
    mots = []
    with open(fichier, "r") as f:
        for line in f:
            mot = line.strip().upper()
            if len(mot) >= 3:
                mots.append(mot)
    return mots


mots = lire_mots("english-common-words.txt")
print(len(mots))
print(mots[:10])

def lire_sequence(fichier):
    sequence = {}
    with gzip.open(fichier, "rt", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line.startswith(">"):
                identifiant = line.split("|")[1]
                sequence[identifiant] = ""
            else:
                sequence[identifiant] += line
    return sequence

sequence = lire_sequence("human-proteome.fasta.gz")     
print(len(sequence))
print(sequence["O95139"])

def search_words_in_proteome(words,sequences):
    result={}

    for word in words:
        compteur=0 
        for seq in sequences.values():
            if word in seq :
                compteur+=1
        result[word]=compteur
        if compteur > 0 :
            print (word , "found in ", compteur , "sequences")
    return result 

mots = lire_mots("english-common-words.txt")
print(len(mots))
print(mots[:10])
sequence = lire_sequence("human-proteome.fasta.gz")
print(len(sequence))
print(sequence["O95139"])
counts = search_words_in_proteome(mots[:10], sequence)
print("Recherche terminée :", len(counts), "mots testés")