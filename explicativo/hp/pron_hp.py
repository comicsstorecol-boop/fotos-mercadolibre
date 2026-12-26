# Pronunciación Harry Potter (Fernando 25-dic-2026): TODO en español; inglés solo para personas reales (actores, equipo).
ES = {"harry": "Járri", "potter": "Póter", "hogwarts": "Jóguarts", "gryffindor": "Grífindor", "slytherin": "Eslíderin",
 "ravenclaw": "Réivenclo", "hufflepuff": "Jáflepaf", "draco": "Dráco", "malfoy": "Málfoi", "hbo": "ache be o",
 "weasley": "Uísli", "weasleys": "Uíslis", "granger": "Gréinyer", "hermione": "Jermáioni", "dumbledore": "Dámbeldor",
 "mcgonagall": "Mac Gónagal", "hagrid": "Jágrid", "snape": "Esnéip", "voldemort": "Vóldemort", "quirrell": "Kuírel",
 "ollivander": "Olivánder", "ollivanders": "Olivánder", "dursley": "Dúrsli", "dursleys": "Dúrslis", "privet": "Prívet",
 "drive": "Dráiv", "diagon": "Diágon", "gringotts": "Gríngots", "hedwig": "Jédvig", "fluffy": "Flófi", "fang": "Fang",
 "quidditch": "Kuídich", "nimbus": "Nímbus", "muggle": "múgol", "muggles": "múgols", "godric": "Gódric",
 "salazar": "Salazar", "rowena": "Rowena", "helga": "Helga", "neville": "Nével", "longbottom": "Lóngbotom",
 "fawkes": "Foks", "peeves": "Pifs", "flitwick": "Flítuic", "sprout": "Espráut", "sirius": "Sírius", "albus": "Álbus",
 "minerva": "Minerva", "severus": "Séverus", "rubeus": "Rúbeus", "vernon": "Vérnon", "petunia": "Petunia", "dudley": "Dádli",
 "hogsmeade": "Jógsmid", "horcrux": "jórcrux", "horcruxes": "jórcruxes", "alohomora": "alojomora", "wingardium": "uingárdium",
 "leviosa": "leviósa", "expelliarmus": "expeliármus", "lumos": "lúmos", "accio": "áccio", "acufors": "acúfors",
 "king's": "Kings", "cross": "Cros", "j.k.": "jota ka", "rowling": "Róulin", "leavesden": "Lívsden", "charlie": "Chárli", "percy": "Pérsi", "ginny": "Yíni", "lily": "Líli", "oesed": "Oesed", "flamel": "Flamel", "mazmorras": "mazmorras", "snitch": "esních", "quaffle": "cuáfel", "bludger": "blúyer", "bludgers": "blúyers", "sickle": "síkel", "sickles": "síkels", "knut": "nut", "knuts": "nuts", "bloomsbury": "Blúmsberi", "trevor": "Trévor", "brooke": "Bruk", "fearn": "Fern", "smyth": "Esmiz", "hannah": "Jána", "chinn": "Chin", "gilby": "Guílbi"}
EN = ["Mark","Mylod","Francesca","Gardiner","Dominic","McLaughlin","Arabella","Stanton","Alastair","Stout","John","Lithgow",
 "Nick","Frost","Janet","McTeer","Paapa","Essiedu","Warwick","Davis","Maggie","Smith","Heyman","Daniel","Radcliffe","Alan","Rickman",
 "Chris","Columbus","Steven","Weintraub","Casey","Bloys","Peter","Serafinowicz","Gracie","Cochrane","Sirine","Saba","Succession","Simon","Pegg","Threlfall","Bowie","Williams","GamesRadar","SlashFilm","TheWrap","Telegraph","Independent","Empire","Guardian","Rotten","Tomatoes","May","Destroy","You","Andrew","Daniel","Laura"]
PRON = {k: ("es", v) for k, v in ES.items()}
PRON.update({w.lower(): ("en", w) for w in EN})
