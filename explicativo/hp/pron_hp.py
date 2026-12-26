EN = ["Harry","Potter","Hogwarts","Gryffindor","Slytherin","Ravenclaw","Hufflepuff","Dumbledore","Albus","McGonagall","Minerva",
 "Hagrid","Rubeus","Snape","Severus","Voldemort","Hermione","Granger","Ron","Weasley","Weasleys","Draco","Malfoy","Quirrell","Ollivander",
 "Ollivanders","Dursley","Dursleys","Vernon","Petunia","Dudley","Privet","Drive","Diagon","Alley","Gringotts","Hedwig","Fluffy","Fang",
 "Quidditch","Nimbus","Godric","Godric's","Hollow","Salazar","Rowena","Helga","Muggle","Muggles","Neville","Longbottom","Percy","Ginny",
 "Fawkes","Peeves","Flitwick","Sprout","Lily","James","Sirius","Black","Hedwig's","Theme","Leavesden","Mark","Mylod","Francesca","Gardiner",
 "Dominic","McLaughlin","Arabella","Stanton","Alastair","Stout","John","Lithgow","Nick","Frost","Janet","McTeer","Paapa","Essiedu",
 "Warwick","Davis","Maggie","Smith","Rowling","Heyman","Daniel","Radcliffe","Alan","Rickman","Succession","Warner","Bros","Chris","Columbus",
 "Rotten","Tomatoes","Metacritic","Guardian","Empire","Telegraph","Independent","Acufors","Steven","Weintraub","Collider","Casey","Bloys",
 "Alohomora","Wingardium","Leviosa","Expelliarmus","Lumos","Accio","Patronus","Horcrux","Horcruxes","Elder","Wand","Leaky","Cauldron","Hogsmeade","King's","Cross"]
PRON = {w.lower(): ("en", w) for w in EN}
PRON.update({"hbo": ("es", "ache be o"), "j.k.": ("en", "J. K."), "j. k.": ("en", "J. K."), "9¾": ("es", "nueve y tres cuartos"),
 "harry potter": ("en", "Harry Potter")})
