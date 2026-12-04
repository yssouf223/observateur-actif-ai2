import random

SUJETS = [
    "Le monstre préhistorique Mokele-Mbembe et les mystères des marécages du Congo",
    "Les Agogwe : les mystérieux petits hommes velus des forêts d'Afrique de l'Est",
    "Le Nandi Bear : la créature inconnue qui aurait terrorisé les habitants du Kenya",
    "L'Impundulu : l'oiseau de foudre mystérieux des traditions d'Afrique australe",
    "Inkanyamba : le gigantesque serpent des tempêtes des cascades d'Afrique du Sud",
    "La pluie de météorites de Mbale : le jour où des pierres venues du ciel sont tombées sur l'Ouganda",
    "Popobawa : la mystérieuse créature nocturne qui a semé la panique à Zanzibar",
    "Les mystérieuses lumières flottantes racontées par l'exploratrice Mary Kingsley en Afrique de l'Ouest",
    "La côte des Squelettes en Namibie : les navires disparus et les épaves fantômes de l'Atlantique",
    "Le lac Fundudzi en Afrique du Sud : les mystères d'un lac sacré entouré de légendes",
    "Komaland au Ghana : les mystérieux monticules et les énigmatiques figurines de terre cuite",
    "L'os d'Ishango au Congo : le mystérieux objet préhistorique qui pourrait cacher les origines du calcul",
    "Les mystérieuses sépultures anciennes de Kerma et leurs étranges rituels funéraires au Soudan",
    "Le cimetière des géants de Tendaguru : les mystérieux dinosaures enfouis sous les terres de Tanzanie",
    "Les empreintes de Laetoli en Tanzanie : les traces mystérieuses laissées par nos ancêtres il y a des millions d'années",
    "Le Grootslang : le terrifiant monstre mi-serpent mi-éléphant qui garderait un trésor en Afrique du Sud",
    "Les Kalanoro : les mystérieux petits êtres velus des forêts de Madagascar",
    "Aïcha Kandicha : la mystérieuse femme des eaux qui hanterait les rivières du Maroc",
    "Sasabonsam : la créature aux dents de fer qui attendrait ses victimes dans les arbres du Ghana",
    "Kongamato : le mystérieux animal volant qui aurait terrorisé les voyageurs en Zambie",
    "Olitiau : la gigantesque créature volante signalée dans les montagnes du Cameroun",
    "Dingonek : la mystérieuse créature écailleuse aux crocs terrifiants signalée près du lac Victoria",
    "Mbielu-Mbielu-Mbielu : le mystérieux animal aux plaques dorsales des marécages du Congo",
    "Tokoloshe : le petit esprit nocturne qui aurait poussé des familles d'Afrique australe à surélever leurs lits",
    "La légende de l'arbre géant du Kilimandjaro et la mystérieuse disparition d'une jeune fille",
    "Le mystère du serpent géant Grootslang et les trésors cachés des grottes du Richtersveld",
    "Le mystérieux royaume souterrain des esprits Kalanoro dans les traditions de Madagascar",
    "Les mystérieuses créatures des eaux du lac Victoria et les anciens témoignages des voyageurs",
    "Les étranges phénomènes attribués aux esprits des montagnes du Kilimandjaro dans les traditions Wachaga",
    "Les mystérieux oiseaux de mauvais présage des anciennes traditions du peuple Akan au Ghana"
]

def choisir_sujet():
    return random.choice(SUJETS)