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



def search_words_in_proteome(words, sequences):
    result = {}
    for word in words: 
        nb_occ = 0
        nb_seq = 0
        for seq in sequences.values():
            n = seq.count(word)
            if n > 0:
                nb_seq += 1
                nb_occ += n 
        result[word] = [nb_seq, nb_occ]
        if nb_seq > 0:
            print(word, "found in", nb_seq, "sequences (", nb_occ, "occurrences )")
    return result

def find_most_frequent_word(counts, index):
    Freq_mot = ""
    max_nb = 0

    for word in counts:
        if counts[word][index] > max_nb:
            freq_nb = counts[word][index]
            freq_mot = word

    if index == 0:
        print("=>", freq_mot, "found in", max_nb, "sequences")
    else:
        print("=>", freq_mot, "found", max_nb, "times")
    return freq_mot 

from tkinter import *
from tkinter import messagebox



def lancer():
    mots = lire_mots("english-common-words.txt")
    sequences = lire_sequence("human-proteome.fasta.gz")
    resultats = search_words_in_proteome(mots[:10 ],sequences)

    mot_seq = find_most_frequent_word(resultats, 0)
    mot_occ = find_most_frequent_word(resultats, 1)
    pourcentage = resultats[mot_seq][0] / len(sequences) * 100

    texte = ("=> " + mot_seq + " found in " + str(resultats[mot_seq][0]) + " sequences\n"
             + "=> " + mot_occ + " found " + str(resultats[mot_occ][1]) + " times")
    label_resultat.config(text=texte)
    messagebox.showinfo("Terminé", texte + "\n" + str(round(pourcentage, 2)) + " % des séquences")


main = Tk()
main.title("Mots anglais dans le protéome humain")

bouton = Button(main, text="Lancer la recherche", command=lancer)
bouton.pack()

label_resultat = Label(main, text="", font=("Arial", 12))
label_resultat.pack()

main.mainloop()