import random

# Choisir un tempo entre 90 et 140 BPM
tempo = random.randint(90, 140)

# Accords
accords = [
    ("[a3,c4,e4]", ["a1", "c2", "e2"]),
    ("[f3,a3,c4]", ["f1", "a1", "c2"]),
    ("[c4,e4,g4]", ["c2", "e2", "g2"]),
    ("[g3,b3,d4]", ["g1", "b1", "d2"])
]

kick, snare, hat, basse, piano = [], [], [], [], []

# Générer quatre mesures
for i in range(4):
    accord, notes = random.choice(accords)

    # La grosse caisse commence toujours sur le premier temps
    kick.append("bd " + " ".join(random.choices(["bd", "~"], weights=[3, 1], k=3)))
    snare.append(random.choice(["~ sd ~ sd", "~ sd ~ [sd sd]"]))
    hat.append(" ".join(random.choices(["hh", "~"], weights=[4, 1], k=8)))

    # La basse commence sur la fondamentale de l'accord
    basse.append(notes[0] + " " + " ".join(random.choices(notes + ["~"], k=7)))

    # Le piano joue l'accord avec différentes durées
    piano.append(random.choice([f"{accord}@3 ~", f"{accord}@2 ~ {accord}", f"{accord} ~ {accord} ~"]))

# Regrouper les quatre mesures au format Strudel
def motif(mesures):
    return "<" + " ".join("[" + mesure + "]" for mesure in mesures) + ">"

code = f'''setcpm({tempo}/4)

stack(
    s("{motif(kick)}").gain(0.49),
    s("{motif(snare)}").gain(0.49),
    s("{motif(hat)}").gain(0.27),
    note("{motif(basse)}").s("gm_synth_bass_2").gain(0.36),
    note("{motif(piano)}").s("gm_epiano2").gain(0.27)
)
'''

# Enregistrer le morceau généré
with open("morceau-genere.js", "w", encoding="utf-8") as fichier:
    fichier.write(code)

print(f"Morceau généré : morceau-genere.js ({tempo} BPM)")
