# words_data.py
# Haftalik mavzular
WEEKLY_TOPICS = {
    1: "Oila 👨‍👩‍👧‍👦",
    2: "Taomlar 🍕",
    3: "Hayvonlar 🐘",
    4: "Ranglar 🎨",
    5: "Kiyimlar 👕",
    6: "Kasblar 👨‍💻"
}

# Video darslar (YouTube havolalari)
VIDEO_LESSONS = {
    1: "https://youtu.be/example1",  # 1-hafta video
    2: "https://youtu.be/example2",
    3: "https://youtu.be/example3",
    4: "https://youtu.be/example4",
    5: "https://youtu.be/example5",
    6: "https://youtu.be/example6"
}

# 1-HAFTA (Oila) – 7 kun uchun 140 ta so'z (20 tadan)
WEEK_1_WORDS = [
    # Kun 1
    ("mother", "ona", "My mother is a teacher.", "mother", 1, 1),
    ("father", "ota", "My father works hard.", "father", 1, 1),
    ("brother", "aka/uka", "I have one brother.", "brother", 1, 1),
    ("sister", "opa/singil", "My sister is 10 years old.", "sister", 1, 1),
    ("baby", "chaqaloq", "The baby is sleeping.", "baby", 1, 1),
    ("grandmother", "buvi", "My grandmother cooks well.", "grandmother", 1, 1),
    ("grandfather", "bobo", "My grandfather is old.", "grandfather", 1, 1),
    ("aunt", "xola/amma", "My aunt lives in Tashkent.", "aunt", 1, 1),
    ("uncle", "tog'a/amaki", "My uncle is a doctor.", "uncle", 1, 1),
    ("cousin", "amakivachcha", "My cousin is my friend.", "cousin", 1, 1),
    ("son", "o'g'il", "He is my son.", "son", 1, 1),
    ("daughter", "qiz", "She is my daughter.", "daughter", 1, 1),
    ("husband", "er", "My husband is kind.", "husband", 1, 1),
    ("wife", "xotin", "My wife is beautiful.", "wife", 1, 1),
    ("parents", "ota-ona", "My parents love me.", "parents", 1, 1),
    ("children", "bolalar", "The children are playing.", "children", 1, 1),
    ("family", "oila", "I love my family.", "family", 1, 1),
    ("relatives", "qarindoshlar", "We visit relatives.", "relatives", 1, 1),
    ("twin", "egizak", "They are twins.", "twin", 1, 1),
    ("only child", "yolg'iz farzand", "I am an only child.", "only child", 1, 1),

    # Kun 2
    ("stepfather", "o'gay ota", "My stepfather is nice.", "stepfather", 1, 2),
    ("stepmother", "o'gay ona", "She is my stepmother.", "stepmother", 1, 2),
    ("stepbrother", "o'gay aka/uka", "I have a stepbrother.", "stepbrother", 1, 2),
    ("stepsister", "o'gay opa/singil", "My stepsister is kind.", "stepsister", 1, 2),
    ("father-in-law", "qaynota", "My father-in-law is old.", "father-in-law", 1, 2),
    ("mother-in-law", "qaynona", "My mother-in-law cooks well.", "mother-in-law", 1, 2),
    ("brother-in-law", "qaynaka", "He is my brother-in-law.", "brother-in-law", 1, 2),
    ("sister-in-law", "qaynopa", "She is my sister-in-law.", "sister-in-law", 1, 2),
    ("nephew", "jiyan (o'g'il)", "My nephew is 5 years old.", "nephew", 1, 2),
    ("niece", "jiyan (qiz)", "My niece is cute.", "niece", 1, 2),
    ("grandson", "nevara (o'g'il)", "My grandson is smart.", "grandson", 1, 2),
    ("granddaughter", "nevara (qiz)", "My granddaughter is pretty.", "granddaughter", 1, 2),
    ("great-grandmother", "katta buvi", "My great-grandmother is 90.", "great-grandmother", 1, 2),
    ("great-grandfather", "katta bobo", "My great-grandfather is old.", "great-grandfather", 1, 2),
    ("fiancé", "kuyov", "He is my fiancé.", "fiancé", 1, 2),
    ("fiancée", "kelin", "She is my fiancée.", "fiancée", 1, 2),
    ("widow", "beva ayol", "She is a widow.", "widow", 1, 2),
    ("widower", "beva erkak", "He is a widower.", "widower", 1, 2),
    ("orphan", "yetim", "The child is an orphan.", "orphan", 1, 2),
    ("godmother", "xudo ona", "She is my godmother.", "godmother", 1, 2),

    # Kun 3 (Oilaviy munosabatlar)
    ("love", "sevgi", "I love my family.", "love", 1, 3),
    ("care", "g'amxo'rlik", "Parents care for children.", "care", 1, 3),
    ("respect", "hurmat", "We respect our elders.", "respect", 1, 3),
    ("support", "qo'llab-quvvatlash", "Family supports each other.", "support", 1, 3),
    ("together", "birga", "We eat together.", "together", 1, 3),
    ("hug", "quchoqlash", "I hug my mother.", "hug", 1, 3),
    ("kiss", "o'pish", "She kisses her baby.", "kiss", 1, 3),
    ("play", "o'ynash", "Children play together.", "play", 1, 3),
    ("talk", "gapirish", "We talk every day.", "talk", 1, 3),
    ("help", "yordam", "I help my brother.", "help", 1, 3),
    ("happy", "baxtli", "We are happy.", "happy", 1, 3),
    ("sad", "g'amgin", "He is sad.", "sad", 1, 3),
    ("angry", "jahl", "Mother is angry.", "angry", 1, 3),
    ("proud", "faxrli", "I am proud of my son.", "proud", 1, 3),
    ("close", "yaqin", "We are a close family.", "close", 1, 3),
    ("similar", "o'xshash", "We look similar.", "similar", 1, 3),
    ("different", "farqli", "We are different.", "different", 1, 3),
    ("generation", "avlod", "Three generations live here.", "generation", 1, 3),
    ("ancestor", "ajdod", "My ancestors came from Turkey.", "ancestor", 1, 3),
    ("descendant", "avlod", "He is a descendant of a king.", "descendant", 1, 3),

    # Kun 4 (Uy-ro'zg'or)
    ("house", "uy", "We live in a house.", "house", 1, 4),
    ("apartment", "kvartira", "They have an apartment.", "apartment", 1, 4),
    ("room", "xona", "This is my room.", "room", 1, 4),
    ("bedroom", "yotoqxona", "The bedroom is big.", "bedroom", 1, 4),
    ("kitchen", "oshxona", "Mother is in the kitchen.", "kitchen", 1, 4),
    ("bathroom", "hammom", "The bathroom is clean.", "bathroom", 1, 4),
    ("living room", "mehmonxona", "We watch TV in the living room.", "living room", 1, 4),
    ("dining room", "ovqat xonasi", "We eat in the dining room.", "dining room", 1, 4),
    ("garden", "bog'", "The garden has flowers.", "garden", 1, 4),
    ("balcony", "balkon", "We sit on the balcony.", "balcony", 1, 4),
    ("door", "eshik", "Open the door.", "door", 1, 4),
    ("window", "deraza", "The window is open.", "window", 1, 4),
    ("wall", "devor", "The wall is white.", "wall", 1, 4),
    ("floor", "pol", "The floor is clean.", "floor", 1, 4),
    ("ceiling", "shift", "The ceiling is high.", "ceiling", 1, 4),
    ("furniture", "mebel", "We have new furniture.", "furniture", 1, 4),
    ("bed", "karavot", "The bed is soft.", "bed", 1, 4),
    ("table", "stol", "The table is round.", "table", 1, 4),
    ("chair", "stul", "Sit on the chair.", "chair", 1, 4),
    ("sofa", "divan", "The sofa is comfortable.", "sofa", 1, 4),

    # Kun 5 (Takrorlash – 1-4 kun so'zlari)
    ("mother", "ona", "My mother is kind.", "mother", 1, 5),
    ("father", "ota", "Father is strong.", "father", 1, 5),
    ("brother", "aka", "Brother is funny.", "brother", 1, 5),
    ("sister", "singil", "Sister is young.", "sister", 1, 5),
    ("grandmother", "buvi", "Grandmother tells stories.", "grandmother", 1, 5),
    ("grandfather", "bobo", "Grandfather sleeps.", "grandfather", 1, 5),
    ("aunt", "amma", "Aunt brings gifts.", "aunt", 1, 5),
    ("uncle", "amaki", "Uncle drives a car.", "uncle", 1, 5),
    ("cousin", "jevachcha", "Cousin plays with me.", "cousin", 1, 5),
    ("family", "oila", "Family is important.", "family", 1, 5),
    ("love", "sevgi", "Love is everywhere.", "love", 1, 5),
    ("house", "uy", "Our house is big.", "house", 1, 5),
    ("room", "xona", "My room is tidy.", "room", 1, 5),
    ("kitchen", "oshxona", "Kitchen smells good.", "kitchen", 1, 5),
    ("bed", "karavot", "Bed is cozy.", "bed", 1, 5),
    ("table", "stol", "Table has food.", "table", 1, 5),
    ("chair", "stul", "Chair is wooden.", "chair", 1, 5),
    ("door", "eshik", "Door is closed.", "door", 1, 5),
    ("window", "deraza", "Window is open.", "window", 1, 5),
    ("garden", "bog'", "Garden has trees.", "garden", 1, 5),

    # Kun 6 (Yakuniy test – yangi so'zlar emas, takrorlash)
    ("parents", "ota-ona", "My parents are great.", "parents", 1, 6),
    ("children", "bolalar", "Children are noisy.", "children", 1, 6),
    ("relatives", "qarindoshlar", "Relatives visit us.", "relatives", 1, 6),
    ("twin", "egizak", "They are twins.", "twin", 1, 6),
    ("stepmother", "o'gay ona", "Stepmother is kind.", "stepmother", 1, 6),
    ("stepfather", "o'gay ota", "Stepfather works hard.", "stepfather", 1, 6),
    ("nephew", "jiyan", "My nephew runs fast.", "nephew", 1, 6),
    ("niece", "jiyan qiz", "My niece dances.", "niece", 1, 6),
    ("grandson", "nevara", "Grandson studies.", "grandson", 1, 6),
    ("granddaughter", "nevara qiz", "Granddaughter sings.", "granddaughter", 1, 6),
    ("fiancé", "kuyov", "Fiancé is handsome.", "fiancé", 1, 6),
    ("fiancée", "kelin", "Fiancée is pretty.", "fiancée", 1, 6),
    ("widow", "beva ayol", "She is a widow.", "widow", 1, 6),
    ("widower", "beva erkak", "He is a widower.", "widower", 1, 6),
    ("orphan", "yetim", "Orphan needs love.", "orphan", 1, 6),
    ("hug", "quchoq", "Hug me!", "hug", 1, 6),
    ("kiss", "o'pich", "Kiss on cheek.", "kiss", 1, 6),
    ("proud", "mag'rur", "I am proud.", "proud", 1, 6),
    ("ancestor", "ajdod", "Ancestors were brave.", "ancestor", 1, 6),
    ("generation", "avlod", "New generation is smart.", "generation", 1, 6),

    # Kun 7 (Video dars kuni – takrorlash)
    ("mother", "ona", "Mother loves me.", "mother", 1, 7),
    ("father", "ota", "Father helps me.", "father", 1, 7),
    ("brother", "aka", "Brother plays football.", "brother", 1, 7),
    ("sister", "singil", "Sister reads books.", "sister", 1, 7),
    ("family", "oila", "Family is everything.", "family", 1, 7),
    ("love", "sevgi", "Love is precious.", "love", 1, 7),
    ("house", "uy", "House is home.", "house", 1, 7),
    ("room", "xona", "Room is clean.", "room", 1, 7),
    ("happy", "baxtli", "We are happy.", "happy", 1, 7),
    ("together", "birga", "We are together.", "together", 1, 7),
    ("care", "g'amxo'rlik", "We care.", "care", 1, 7),
    ("support", "qo'llab-quvvatlash", "We support each other.", "support", 1, 7),
    ("respect", "hurmat", "Respect elders.", "respect", 1, 7),
    ("play", "o'yin", "Play with me.", "play", 1, 7),
    ("talk", "gap", "Talk to me.", "talk", 1, 7),
    ("help", "yordam", "Help me please.", "help", 1, 7),
    ("bed", "karavot", "Bed is soft.", "bed", 1, 7),
    ("table", "stol", "Table is big.", "table", 1, 7),
    ("chair", "stul", "Chair is small.", "chair", 1, 7),
    ("door", "eshik", "Door is open.", "door", 1, 7)
]

# Testlar (1-hafta uchun, har bir kun uchun 10 ta savol)
TEST_QUESTIONS_1_1 = [
    {"question": "'Mother' so'zining ma'nosi?", "options": ["Ota", "Ona", "Aka", "Opa"], "correct": 1},
    {"question": "My _____ is a teacher. (Onam)", "options": ["father", "brother", "mother", "sister"], "correct": 2},
    {"question": "'Brother' so'zini toping:", "options": ["Aka", "Opa", "Ota", "Ona"], "correct": 0},
    {"question": "'Sister' so'zining tarjimasi?", "options": ["Aka", "Opa", "Ota", "Ona"], "correct": 1},
    {"question": "'Baby' nimani anglatadi?", "options": ["Chaqaloq", "Bola", "Kuchuk", "Mushuk"], "correct": 0},
    {"question": "'Grandmother' – bu?", "options": ["Buvi", "Bobo", "Amma", "Xola"], "correct": 0},
    {"question": "'Grandfather' – bu?", "options": ["Buvi", "Bobo", "Amma", "Tog'a"], "correct": 1},
    {"question": "'Aunt' tarjimasi?", "options": ["Amma", "Amaki", "Xola", "Tog'a"], "correct": 0},
    {"question": "'Uncle' – bu?", "options": ["Amaki", "Amma", "Xola", "Buvi"], "correct": 0},
    {"question": "'Cousin' kim?", "options": ["Amakivachcha", "Aka", "Uka", "Jiyan"], "correct": 0}
]

TEST_QUESTIONS_1_2 = [
    {"question": "'Stepmother' ma'nosi?", "options": ["O'gay ona", "O'gay ota", "Qaynona", "Qaynota"], "correct": 0},
    {"question": "'Stepfather' – bu?", "options": ["O'gay ona", "O'gay ota", "Qaynona", "Qaynota"], "correct": 1},
    {"question": "'Nephew' kim?", "options": ["Jiyan (o'g'il)", "Jiyan (qiz)", "Amaki", "Tog'a"], "correct": 0},
    {"question": "'Niece' – bu?", "options": ["Jiyan (qiz)", "Jiyan (o'g'il)", "Singil", "Opa"], "correct": 0},
    {"question": "'Father-in-law' tarjimasi?", "options": ["Qaynota", "Qaynona", "Amaki", "Tog'a"], "correct": 0},
    {"question": "'Mother-in-law' – bu?", "options": ["Qaynota", "Qaynona", "Amma", "Xola"], "correct": 1},
    {"question": "'Grandson' nimani anglatadi?", "options": ["Nevara (o'g'il)", "Nevara (qiz)", "Jiyan", "Amaki"], "correct": 0},
    {"question": "'Granddaughter' – bu?", "options": ["Nevara (qiz)", "Nevara (o'g'il)", "Jiyan qiz", "Jiyan o'g'il"], "correct": 0},
    {"question": "'Fiancé' kim?", "options": ["Kuyov", "Kelin", "Er", "Xotin"], "correct": 0},
    {"question": "'Fiancée' – bu?", "options": ["Kelin", "Kuyov", "Xotin", "Er"], "correct": 0}
]

TEST_QUESTIONS_1_3 = [
    {"question": "'Love' so'zining ma'nosi?", "options": ["Sevgi", "Nafrat", "G'amxo'rlik", "Yordam"], "correct": 0},
    {"question": "'Care' – bu?", "options": ["G'amxo'rlik", "Sevgi", "O'yin", "Hurmat"], "correct": 0},
    {"question": "'Respect' nimani anglatadi?", "options": ["Hurmat", "Sevgi", "G'amxo'rlik", "Qo'llab-quvvatlash"], "correct": 0},
    {"question": "'Support' tarjimasi?", "options": ["Qo'llab-quvvatlash", "Hurmat", "G'amxo'rlik", "Yordam"], "correct": 0},
    {"question": "'Together' – bu?", "options": ["Birga", "Yolg'iz", "Uzoq", "Yaqin"], "correct": 0},
    {"question": "'Hug' nimani anglatadi?", "options": ["Quchoqlash", "O'pish", "Urish", "Erkalash"], "correct": 0},
    {"question": "'Kiss' – bu?", "options": ["O'pish", "Quchoqlash", "Sevgi", "Mehr"], "correct": 0},
    {"question": "'Happy' tarjimasi?", "options": ["Baxtli", "G'amgin", "Jahldor", "Charchagan"], "correct": 0},
    {"question": "'Proud' – bu?", "options": ["Faxrli", "Uyatli", "Baxtli", "Kuchli"], "correct": 0},
    {"question": "'Generation' nimani anglatadi?", "options": ["Avlod", "Oila", "Qarindosh", "Jamiyat"], "correct": 0}
]

TEST_QUESTIONS_1_4 = [
    {"question": "'House' so'zining ma'nosi?", "options": ["Uy", "Kvartira", "Xona", "Bog'"], "correct": 0},
    {"question": "'Apartment' – bu?", "options": ["Kvartira", "Uy", "Xona", "Bog'"], "correct": 0},
    {"question": "'Kitchen' nimani anglatadi?", "options": ["Oshxona", "Yotoqxona", "Hammom", "Mehmonxona"], "correct": 0},
    {"question": "'Bedroom' – bu?", "options": ["Yotoqxona", "Oshxona", "Hammom", "Mehmonxona"], "correct": 0},
    {"question": "'Bathroom' tarjimasi?", "options": ["Hammom", "Oshxona", "Yotoqxona", "Balkon"], "correct": 0},
    {"question": "'Living room' – bu?", "options": ["Mehmonxona", "Yashash xonasi", "Ovqat xonasi", "Bog'"], "correct": 0},
    {"question": "'Garden' nimani anglatadi?", "options": ["Bog'", "Hovli", "Balkon", "Tom"], "correct": 0},
    {"question": "'Door' – bu?", "options": ["Eshik", "Deraza", "Devor", "Pol"], "correct": 0},
    {"question": "'Window' tarjimasi?", "options": ["Deraza", "Eshik", "Devor", "Shift"], "correct": 0},
    {"question": "'Furniture' – bu?", "options": ["Mebel", "Jihoz", "Buyum", "Asbob"], "correct": 0}
]

TEST_QUESTIONS_1_5 = [
    {"question": "'Mother' so'zining ma'nosi?", "options": ["Ona", "Ota", "Aka", "Opa"], "correct": 0},
    {"question": "'Father' – bu?", "options": ["Ota", "Ona", "Aka", "Bobo"], "correct": 0},
    {"question": "'Brother' nimani anglatadi?", "options": ["Aka/Uka", "Opa/Singil", "Ota", "Ona"], "correct": 0},
    {"question": "'Sister' tarjimasi?", "options": ["Opa/Singil", "Aka/Uka", "Ota", "Ona"], "correct": 0},
    {"question": "'Family' – bu?", "options": ["Oila", "Uy", "Qarindosh", "Do'st"], "correct": 0},
    {"question": "'Love' nimani anglatadi?", "options": ["Sevgi", "Mehr", "G'amxo'rlik", "Yordam"], "correct": 0},
    {"question": "'House' – bu?", "options": ["Uy", "Kvartira", "Xona", "Bog'"], "correct": 0},
    {"question": "'Room' tarjimasi?", "options": ["Xona", "Uy", "Hovli", "Bog'"], "correct": 0},
    {"question": "'Kitchen' – bu?", "options": ["Oshxona", "Yotoqxona", "Hammom", "Mehmonxona"], "correct": 0},
    {"question": "'Bed' nimani anglatadi?", "options": ["Karavot", "Stol", "Stul", "Divan"], "correct": 0}
]

TEST_QUESTIONS_1_6 = [
    {"question": "'Parents' so'zining ma'nosi?", "options": ["Ota-ona", "Bobo-buvi", "Qarindoshlar", "Bolalar"], "correct": 0},
    {"question": "'Children' – bu?", "options": ["Bolalar", "Ota-ona", "Qarindoshlar", "Kattalar"], "correct": 0},
    {"question": "'Relatives' nimani anglatadi?", "options": ["Qarindoshlar", "Do'stlar", "Oila a'zolari", "Mehmonlar"], "correct": 0},
    {"question": "'Twin' tarjimasi?", "options": ["Egizak", "Yolg'iz", "Katta", "Kichik"], "correct": 0},
    {"question": "'Stepmother' – bu?", "options": ["O'gay ona", "O'gay ota", "Qaynona", "Qaynota"], "correct": 0},
    {"question": "'Nephew' nimani anglatadi?", "options": ["Jiyan (o'g'il)", "Jiyan (qiz)", "Amaki", "Tog'a"], "correct": 0},
    {"question": "'Grandson' – bu?", "options": ["Nevara (o'g'il)", "Nevara (qiz)", "Jiyan", "Amaki"], "correct": 0},
    {"question": "'Fiancé' tarjimasi?", "options": ["Kuyov", "Kelin", "Er", "Xotin"], "correct": 0},
    {"question": "'Widow' – bu?", "options": ["Beva ayol", "Beva erkak", "Ajrashgan", "Turmush qurgan"], "correct": 0},
    {"question": "'Orphan' nimani anglatadi?", "options": ["Yetim", "Beva", "Sog'inch", "Mehribon"], "correct": 0}
]

TEST_QUESTIONS_1_7 = [  # 7-kun test emas, video kuni. Shartli test qo'yamiz
    {"question": "'Mother' so'zining ma'nosi?", "options": ["Ona", "Ota", "Aka", "Opa"], "correct": 0},
    {"question": "'Father' – bu?", "options": ["Ota", "Ona", "Aka", "Bobo"], "correct": 0},
    {"question": "'Family' nimani anglatadi?", "options": ["Oila", "Uy", "Do'st", "Maktab"], "correct": 0},
    {"question": "'Love' tarjimasi?", "options": ["Sevgi", "Mehr", "G'amxo'rlik", "Yordam"], "correct": 0},
    {"question": "'House' – bu?", "options": ["Uy", "Kvartira", "Xona", "Bog'"], "correct": 0},
    {"question": "'Happy' nimani anglatadi?", "options": ["Baxtli", "G'amgin", "Kuchli", "Tez"], "correct": 0},
    {"question": "'Together' – bu?", "options": ["Birga", "Yolg'iz", "Uzoq", "Yaqin"], "correct": 0},
    {"question": "'Care' tarjimasi?", "options": ["G'amxo'rlik", "Sevgi", "O'yin", "Yordam"], "correct": 0},
    {"question": "'Support' – bu?", "options": ["Qo'llab-quvvatlash", "Hurmat", "G'amxo'rlik", "Yordam"], "correct": 0},
    {"question": "'Respect' nimani anglatadi?", "options": ["Hurmat", "Sevgi", "G'amxo'rlik", "Qo'llab-quvvatlash"], "correct": 0}
]

TESTS = {
    (1, 1): TEST_QUESTIONS_1_1,
    (1, 2): TEST_QUESTIONS_1_2,
    (1, 3): TEST_QUESTIONS_1_3,
    (1, 4): TEST_QUESTIONS_1_4,
    (1, 5): TEST_QUESTIONS_1_5,
    (1, 6): TEST_QUESTIONS_1_6,
    (1, 7): TEST_QUESTIONS_1_7,
}