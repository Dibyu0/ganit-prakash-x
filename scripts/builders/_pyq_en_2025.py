# -*- coding: utf-8 -*-
"""WBBSE Madhyamik 2025 English (Second Language) — Complete 90-Mark Solved Paper Builder."""

from _pyq_english_common import make_paper, make_q

YEAR = 2025

PROSE_PASSAGE_2025 = (
    "1. Read the passage carefully and answer the questions that follow:\n"
    "[From 'The Cat' (Unit 2) — Andrew Barton Paterson]\n\n"
    "When the family sits down to tea, the cat puts in an appearance to get his share. "
    "He purrs noisily and rubs himself against the legs of the family members. "
    "If there is a guest at the table the cat is particularly civil to him, because the guest is likely "
    "to have the best of what is offered. Sometimes, instead of giving him something to eat, the guest stoops down "
    "and strokes the cat, and says, \"Poor pussy!\" The cat soon tires of that. He puts up his claw and quietly "
    "but firmly rakes the guest in the leg. \"Ow!\" says the guest, \"The cat stuck his claws into me!\" "
    "The delighted family remarks, \"Isn't it sweet of him? Isn't he intelligent? He wants you to give him something to eat.\"\n\n"
    "The guest dares not do what he would like to do — kick the cat out of the window. "
    "So, with tears of rage and pain in his eyes, he affects to be very much amused, and sorts out a bit of fish "
    "from his plate and hands it down. The cat gingerly receives it, with a look in his eyes that says, "
    "\"Another time, my friend, you won't be so slow to understand.\" He purrs as he retires to a safe distance "
    "from the guest's boot before eating his food."
)

POEM_PASSAGE_2025 = (
    "2. Read the following poem and answer the questions that follow:\n"
    "[From 'Sea Fever' — John Masefield]\n\n"
    "I must go down to the seas again, to the lonely sea and the sky,\n"
    "And all I ask is a tall ship and a star to steer her by;\n"
    "And the wheel's kick and the wind's song and the white sail's shaking,\n"
    "And a grey mist on the sea's face, and a grey dawn breaking.\n\n"
    "I must go down to the seas again, for the call of the running tide\n"
    "Is a wild call and a clear call that may not be denied;\n"
    "And all I ask is a windy day with the white clouds flying,\n"
    "And the flung spray and the blown spume, and the sea-gulls crying.\n\n"
    "I must go down to the seas again, to the vagrant gypsy life,\n"
    "To the gull's way and the whale's way where the wind's like a whetted knife;\n"
    "And all I ask is a merry yarn from a laughing fellow-rover,\n"
    "And quiet sleep and a sweet dream when the long trick's over."
)

UNSEEN_PASSAGE_2025 = (
    "3. Read the following extract carefully and answer the questions given below:\n\n"
    "It was back in 1975 that India launched its Crocodile Conservation Project in Odisha's Bhitarkanika National Park, "
    "the former hunting grounds of kings from the Kanika princely state.\n\n"
    "Today there are 1811 saltwater crocodiles in Bhitarkanika, a vast tract of forest and saltwater swamp, "
    "but back in 1975 the number of saltwater crocodiles was only 74. In 1975, barely three years after the passage "
    "of the Wild Life Protection Act, 1972, crocodiles were very much threatened and were on the verge of extinction "
    "in India due to indiscriminate killing for commercial purposes and severe loss of natural habitat. "
    "\"The main objective of the crocodile conservation project was to protect the animal's natural habitat and revive "
    "the population through captive breeding,\" said Mr. Sudhakar Kar, Odisha's 'Crocodile Man'.\n\n"
    "Kar, after his retirement as senior scientist, has been imparting technical expertise and methodology on the "
    "conservation of these saltwater monsters. He added, \"The conservation of crocodiles is not a passing fad for me, "
    "but a mission.\"\n"
    "[Adapted from an article published in The Hindu dated 17th June 2024]"
)


def build_2025() -> dict:
    qs = []

    # =========================================================================
    # SECTION A — SEEN PROSE (Q1: 12 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "1a-a", "1A(a)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The cat is particularly civil to the — (বিড়ালটি বিশেষভাবে কার প্রতি ভদ্র আচরণ করে?)",
        "Write the correct alternative to complete the sentence: The cat is particularly civil to the —",
        "(iv) guest of the family (পরিবারের অতিথির প্রতি) — কারণ অতিথির থালাতেই সবচেয়ে ভালো খাবার থাকার সম্ভাবনা বেশি।",
        "(iv) guest of the family",
        85, "High Priority",
        passage=PROSE_PASSAGE_2025,
        optionsBn=["(i) children (শিশুদের প্রতি)", "(ii) family members (পরিবারের সদস্যদের প্রতি)", "(iii) strangers (অপরিচিতদের প্রতি)", "(iv) guest of the family (পরিবারের অতিথির প্রতি)"],
        optionsEn=["(i) children", "(ii) family members", "(iii) strangers", "(iv) guest of the family"],
        correctOptionIndex=3,
        stepsBn=["অনুচ্ছেদে আছে: 'If there is a guest at the table the cat is particularly civil to him...'"],
        stepsEn=["Sentence 3 states: 'If there is a guest at the table the cat is particularly civil to him...'"],
        repeatedYears=[2020, 2025],
    ))

    qs.append(make_q(
        YEAR, "1a-b", "1A(b)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: At tea-time the cat puts in an appearance to — (চায়ের সময় বিড়ালটি কীসের জন্য হাজির হয়?)",
        "Write the correct alternative to complete the sentence: At tea-time the cat puts in an appearance to —",
        "(iii) get his share of food (নিজের খাবারের ভাগ পেতে)",
        "(iii) get his share of food",
        83, "High Priority",
        optionsBn=["(i) see if there is anyone new (নতুন কেউ এসেছে কি না দেখতে)", "(ii) disturb the family members (পরিবারের সদস্যদের বিরক্ত করতে)", "(iii) get his share of food (নিজের খাবারের ভাগ পেতে)", "(iv) rake the legs of the guest (অতিথির পা আঁচড়াতে)"],
        optionsEn=["(i) see if there is anyone new", "(ii) disturb the family members", "(iii) get his share of food", "(iv) rake the legs of the guest"],
        correctOptionIndex=2,
        stepsBn=["প্রথম বাক্যেই স্পষ্ট আছে: 'When the family sits down to tea, the cat puts in an appearance to get his share.'"],
        stepsEn=["Line 1 explicitly states: 'the cat puts in an appearance to get his share.'"],
        repeatedYears=[2020, 2025],
    ))

    qs.append(make_q(
        YEAR, "1a-c", "1A(c)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Sometimes, the guest stoops down and strokes the cat instead of — (মাঝে মাঝে অতিথি কী করার পরিবর্তে ঝুঁকে পড়ে বিড়ালটিকে আদর করে?)",
        "Write the correct alternative to complete the sentence: Sometimes, the guest stoops down and strokes the cat instead of —",
        "(i) offering food (খাবার দেওয়ার পরিবর্তে)",
        "(i) offering food",
        82, "High Priority",
        optionsBn=["(i) offering food (খাবার দেওয়া)", "(ii) kicking it (তাকে লাথি মারা)", "(iii) ignoring it (তাকে উপেক্ষা করা)", "(iv) having food (নিজে খাবার খাওয়া)"],
        optionsEn=["(i) offering food", "(ii) kicking it", "(iii) ignoring it", "(iv) having food"],
        correctOptionIndex=0,
        stepsBn=["পাঠ্যাংশে আছে: 'Sometimes, instead of giving him something to eat, the guest stoops down and strokes the cat...'"],
        stepsEn=["The text says: 'instead of giving him something to eat, the guest stoops down and strokes the cat.'"],
        repeatedYears=[2020, 2025],
    ))

    qs.append(make_q(
        YEAR, "1a-d", "1A(d)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The purring cat rubs himself against the legs of the — (গরগর শব্দ করতে করতে বিড়ালটি কাদের পায়ে গা ঘষে?)",
        "Write the correct alternative to complete the sentence: The purring cat rubs himself against the legs of the —",
        "(ii) members of the family (পরিবারের সদস্যদের পায়ে) — পাঠ্যাংশের দ্বিতীয় বাক্য: 'He purrs noisily and rubs himself against the legs of the family members.' (অতিথির পায়ে সে গা ঘষে না, বরং নখ দিয়ে আঁচড়ে দেয়!)",
        "(ii) members of the family",
        92, "Must-Do Board Classic",
        optionsBn=["(i) guest of the family (পরিবারের অতিথি)", "(ii) members of the family (পরিবারের সদস্যরা)", "(iii) guest and family members (অতিথি ও পরিবারের সদস্যরা)", "(iv) people outside the house (বাড়ির বাইরের লোকজন)"],
        optionsEn=["(i) guest of the family", "(ii) members of the family", "(iii) guest and family members", "(iv) people outside the house"],
        correctOptionIndex=1,
        stepsBn=["পাঠ্যাংশের দ্বিতীয় বাক্য হুবহু পড়ো: 'He purrs noisily and rubs himself against the legs of the family members.' এখানে অতিথির পায়ে গা ঘষার কোনো কথা নেই।"],
        stepsEn=["Sentence 2 literally says: 'He purrs noisily and rubs himself against the legs of the family members.' It never mentions rubbing against the guest's legs."],
        examinerTipBn="সতর্কতা: অনেক গাইড ও ওয়েবসাইটে ভুল করে '(iii) guest and family members' লেখা আছে; কিন্তু মূল পাঠ্যাংশে স্পষ্ট 'legs of the family members' বলা হয়েছে!",
        examinerTipEn="Check the text carefully: the cat rubs against 'the legs of the family members' (NOT the guest, whom he rakes with his claw).",
        repeatedYears=[2020, 2025],
    ))

    qs.append(make_q(
        YEAR, "1a-e", "1A(e)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: With tears of rage and pain in eyes, the guest affects to be very much — (চোখে রাগ ও যন্ত্রণার অশ্রু নিয়েও অতিথি অত্যন্ত কী হওয়ার ভান করে?)",
        "Write the correct alternative to complete the sentence: With tears of rage and pain in eyes, the guest affects to be very much —",
        "(ii) amused (আনন্দিত / আমোদিত হওয়ার ভান করে) — 'affects to be' অর্থ ভান করা (pretends to be)।",
        "(ii) amused",
        86, "High Priority",
        optionsBn=["(i) angry (রাগান্বিত)", "(ii) amused (আমোদিত / আনন্দিত)", "(iii) honoured (সম্মানিত)", "(iv) unhappy (অসুখী)"],
        optionsEn=["(i) angry", "(ii) amused", "(iii) honoured", "(iv) unhappy"],
        correctOptionIndex=1,
        stepsBn=["দ্বিতীয় অনুচ্ছেদে স্পষ্ট লেখা আছে: 'So, with tears of rage and pain in his eyes, he affects to be very much amused...'"],
        stepsEn=["Paragraph 2 states verbatim: 'with tears of rage and pain in his eyes, he affects to be very much amused'."],
        repeatedYears=[2020, 2025],
    ))

    qs.append(make_q(
        YEAR, "1b-i", "1B(i)", "A-Seen", 1, "fill",
        "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
        "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: The guest wishes to ________________________________________.",
        "Complete the following sentence with information from the text: The guest wishes to ________________________________________.",
        "kick the cat out of the window. (অতিথি বিড়ালটিকে লাথি মেরে জানলা দিয়ে বাইরে ফেলে দিতে চায়।)",
        "kick the cat out of the window.",
        82, "High Priority",
        stepsBn=["দ্বিতীয় অনুচ্ছেদের প্রথম বাক্য: 'The guest dares not do what he would like to do — kick the cat out of the window.'"],
        stepsEn=["Directly from paragraph 2 sentence 1: 'kick the cat out of the window.'"],
        repeatedYears=[2020, 2025],
    ))

    qs.append(make_q(
        YEAR, "1b-ii", "1B(ii)", "A-Seen", 1, "fill",
        "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
        "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: Putting up his claw the cat ________________________________________.",
        "Complete the following sentence with information from the text: Putting up his claw the cat ________________________________________.",
        "quietly but firmly rakes the guest in the leg. (নখ তুলে বিড়ালটি নিঃশব্দে অথচ শক্তভাবে অতিথির পায়ে আঁচড় কাটে।)",
        "quietly but firmly rakes the guest in the leg.",
        83, "High Priority",
        stepsBn=["প্রথম অনুচ্ছেদে আছে: 'He puts up his claw and quietly but firmly rakes the guest in the leg.'"],
        stepsEn=["Match the verb form in Simple Present: 'quietly but firmly rakes the guest in the leg.'"],
        repeatedYears=[2020, 2025],
    ))

    qs.append(make_q(
        YEAR, "1b-iii", "1B(iii)", "A-Seen", 1, "fill",
        "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
        "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: The cat retires to a safe distance to ________________________________________.",
        "Complete the following sentence with information from the text: The cat retires to a safe distance to ________________________________________.",
        "eat his food safely away from the guest's boot. (অতিথির বুটজুতোর নাগালের বাইরে নিরাপদ দূরত্বে গিয়ে নিজের খাবার খেতে বিড়ালটি সরে যায়।)",
        "eat his food away from the guest's boot.",
        84, "High Priority",
        stepsBn=["শেষ বাক্যে আছে: 'He purrs as he retires to a safe distance from the guest's boot before eating his food.' — শূন্যস্থানের আগে 'to' থাকায় V1 ('eat') দিয়ে বাক্যটি সম্পূর্ণ করো।"],
        stepsEn=["Follow 'to' with base verb 'eat': 'eat his food away from the guest's boot.'"],
        repeatedYears=[2020, 2025],
    ))

    qs.append(make_q(
        YEAR, "1c-i", "1C(i)", "A-Seen", 2, "tf",
        "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং পাঠ্যাংশ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nThe guest was amused when the cat raked him in the leg. (বিড়ালটি অতিথির পায়ে আঁচড় দিলে অতিথি আনন্দিত হয়েছিল।)",
        "State whether the statement is True (T) or False (F) and provide a supporting sentence/phrase from the text:\nThe guest was amused when the cat raked him in the leg.",
        "উত্তর: F (মিথ্যা)\nSupporting Statement: \"So, with tears of rage and pain in his eyes, he affects to be very much amused.\"\n\nবাংলা ব্যাখ্যা: অতিথি মোটেই সত্যিকারের আনন্দিত ছিল না; বরং রাগ ও ব্যথায় তার চোখে জল এসে গিয়েছিল এবং সে কেবল আনন্দিত হওয়ার ভান ('affects to be') করছিল!",
        "F (False)\nSupporting Statement: \"So, with tears of rage and pain in his eyes, he affects to be very much amused.\"",
        90, "Must-Do Board Classic",
        stepsBn=["'was amused' (সত্যিই আনন্দিত ছিল) বনাম 'affects to be very much amused' (আনন্দিত হওয়ার ভান করে) — এই পার্থক্যের কারণে বিবৃতিটি False (F)।"],
        stepsEn=["The guest was actually filled with rage and pain and only pretended ('affects') to be amused -> False (F)."],
        repeatedYears=[2020, 2025],
    ))

    qs.append(make_q(
        YEAR, "1c-ii", "1C(ii)", "A-Seen", 2, "tf",
        "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং পাঠ্যাংশ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nThe family members were not ashamed of the behaviour of the cat. (বিড়ালটির আচরণে পরিবারের সদস্যরা মোটেই লজ্জিত ছিল না।)",
        "State whether the statement is True (T) or False (F) and provide a supporting sentence/phrase from the text:\nThe family members were not ashamed of the behaviour of the cat.",
        "উত্তর: T (সত্য)\nSupporting Statement: \"The delighted family remarks, 'Isn't it sweet of him? Isn't he intelligent? He wants you to give him something to eat.'\"\n\nবাংলা ব্যাখ্যা: পরিবারের সদস্যরা লজ্জিত হওয়া তো দূরের কথা, বরং বিড়ালের আচরণে অত্যন্ত খুশি ('delighted') হয়ে তার বুদ্ধিমত্তার প্রশংসা করেছিল।",
        "T (True)\nSupporting Statement: \"The delighted family remarks, 'Isn't it sweet of him? Isn't he intelligent? He wants you to give him something to eat.'\"",
        88, "High Priority",
        stepsBn=["পরিবার লজ্জিত ছিল না ('not ashamed'), বরং আনন্দিত ('delighted') ছিল — তাই বিবৃতিটি True (T)।"],
        stepsEn=["Far from being ashamed, the family was 'delighted' and praised the cat as 'sweet' and 'intelligent' -> True (T)."],
        repeatedYears=[2020, 2025],
    ))

    # =========================================================================
    # SECTION A — SEEN POEM (Q2: 8 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "2a-a", "2A(a)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: During his journey the poet's ship will be guided by — (যাত্রাকালে কবির জাহাজটি কিসের দ্বারা পরিচালিত হবে?)",
        "Write the correct alternative to complete the sentence: During his journey the poet's ship will be guided by —",
        "(iii) the star (নক্ষত্রের দ্বারা) — 'a tall ship and a star to steer her by'।",
        "(iii) the star",
        88, "Must-Do Board Classic",
        passage=POEM_PASSAGE_2025,
        optionsBn=["(i) the sail (পাল)", "(ii) the wind (বাতাস)", "(iii) the star (নক্ষত্র / তারা)", "(iv) the whale (তিমি)"],
        optionsEn=["(i) the sail", "(ii) the wind", "(iii) the star", "(iv) the whale"],
        correctOptionIndex=2,
        stepsBn=["কবিতার দ্বিতীয় লাইনে আছে: 'And all I ask is a tall ship and a star to steer her by;' — 'steer' অর্থ দিকনির্দেশ/পরিচালনা করা।"],
        stepsEn=["Line 2 states: 'a tall ship and a star to steer her by' ('steer' = guide)."],
        repeatedYears=[2018, 2023, 2025],
    ))

    qs.append(make_q(
        YEAR, "2a-b", "2A(b)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: \"I must go down...\" — এই লাইনটি কবির কী প্রকাশ করে?",
        "Write the correct alternative to complete the sentence: \"I must go down...\" — this line expresses the poet's —",
        "(ii) determination to go on sea voyages (সমুদ্রযাত্রায় যাওয়ার দৃঢ় সংকল্প)",
        "(ii) determination to go on sea voyages",
        89, "Must-Do Board Classic",
        optionsBn=[
            "(i) frustration about sea voyage (সমুদ্রযাত্রা নিয়ে হতাশা)",
            "(ii) determination to go on sea voyages (সমুদ্রযাত্রায় যাওয়ার দৃঢ় সংকল্প)",
            "(iii) anxiety about hardships of sea voyage (সমুদ্রযাত্রার কষ্ট নিয়ে উদ্বেগ)",
            "(iv) depression for not being able to go on a voyage (যাত্রায় যেতে না পারার বিষণ্ণতা)",
        ],
        optionsEn=[
            "(i) frustration about sea voyage",
            "(ii) determination to go on sea voyages",
            "(iii) anxiety about hardships of sea voyage",
            "(iv) depression for not being able to go on a voyage",
        ],
        correctOptionIndex=1,
        stepsBn=["'must' এবং বারবার এই লাইনের পুনরাবৃত্তি কবির অদম্য ইচ্ছা ও দৃঢ় সংকল্প (determination) প্রকাশ করে।"],
        stepsEn=["The emphatic modal 'must' repeated in every stanza conveys strong determination to return to the sea."],
        repeatedYears=[2018, 2023, 2025],
    ))

    qs.append(make_q(
        YEAR, "2a-c", "2A(c)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The living creatures mentioned in the poem are — (কবিতায় কোন কোন প্রাণীর উল্লেখ রয়েছে?)",
        "Write the correct alternative to complete the sentence: The living creatures mentioned in the poem are —",
        "(i) gulls and whales (গাংচিল ও তিমি) — কবিতায় 'sea-gulls crying' এবং 'To the gull's way and the whale's way' উল্লিখিত আছে।",
        "(i) gulls and whales",
        85, "High Priority",
        optionsBn=["(i) gulls and whales (গাংচিল ও তিমি)", "(ii) mariners, gulls and whales (নাবিক, গাংচিল ও তিমি)", "(iii) fellow rovers and whales (সহ-নাবিক ও তিমি)", "(iv) the poet and fellow rovers (কবি ও সহ-নাবিকেরা)"],
        optionsEn=["(i) gulls and whales", "(ii) mariners, gulls and whales", "(iii) fellow rovers and whales", "(iv) the poet and fellow rovers"],
        correctOptionIndex=0,
        stepsBn=["কবিতায় 'mariners' শব্দটি কোথাও নেই এবং ইংরেজিতে 'living creatures' বলতে কবিতায় উল্লিখিত পাখি ও সামুদ্রিক প্রাণী—gulls ও whales-কে বোঝানো হয়েছে।"],
        stepsEn=["The poem specifically names sea-gulls and whales ('gull's way and the whale's way'); the word 'mariners' never appears in the text."],
        repeatedYears=[2018, 2023, 2025],
    ))

    qs.append(make_q(
        YEAR, "2a-d", "2A(d)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The poet desires his fellow rover to be in a — (কবি তাঁর সহ-নাবিককে কেমন মেজাজে চান?)",
        "Write the correct alternative to complete the sentence: The poet desires his fellow rover to be in a —",
        "(iv) joyous mood (আনন্দময় / হাসিখুশি মেজাজে) — 'a merry yarn from a laughing fellow-rover'।",
        "(iv) joyous mood",
        86, "High Priority",
        optionsBn=["(i) gloomy mood (বিষাদময় মেজাজ)", "(ii) pensive mood (চিন্তাশীল মেজাজ)", "(iii) reckless mood (বেপরোয়া মেজাজ)", "(iv) joyous mood (আনন্দময় মেজাজ)"],
        optionsEn=["(i) gloomy mood", "(ii) pensive mood", "(iii) reckless mood", "(iv) joyous mood"],
        correctOptionIndex=3,
        stepsBn=["কবিতার একাদশ লাইনে আছে 'a merry yarn from a laughing fellow-rover' — 'laughing' ও 'merry' আনন্দময় মেজাজ (joyous mood) নির্দেশ করে।"],
        stepsEn=["'a merry yarn from a laughing fellow-rover' clearly expresses a cheerful, joyous mood."],
        repeatedYears=[2018, 2023, 2025],
    ))

    qs.append(make_q(
        YEAR, "2b-i", "2B(i)", "A-Seen", 2, "short",
        "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
        "প্রশ্নটির উত্তর দাও: Why does the poet compare the life of a mariner with the life of gypsies? (কবি কেন একজন নাবিকের জীবনকে যাযাবরদের জীবনের সঙ্গে তুলনা করেছেন?)",
        "Answer the following question: Why does the poet compare the life of a mariner with the life of gypsies?",
        "ইংরেজি উত্তর: The poet compares the life of a mariner with the life of gypsies because, just like gypsies who lead a free, wandering, nomadic life moving from place to place without settling down permanently, a mariner roams freely across the vast, restless seas.\n\nবাংলা ব্যাখ্যা: যাযাবরেরা যেমন কোনো এক স্থানে স্থায়ীভাবে না থেকে মুক্তভাবে এক জায়গা থেকে অন্য জায়গায় ঘুরে বেড়ায়, একজন নাবিকও তেমনি অসীম সাগরে মুক্ত ও ভ্রমণশীল জীবন যাপন করে। তাই কবি নাবিকের জীবনকে 'vagrant gypsy life'-এর সঙ্গে তুলনা করেছেন।",
        "The poet compares the life of a mariner with the life of gypsies because, just like gypsies who lead a free, wandering, nomadic life moving from place to place without settling down permanently, a mariner roams freely across the vast, restless seas.",
        94, "Must-Do Board Classic",
        stepsBn=["দুটি মূল সাদৃশ্য উল্লেখ করো: (১) স্থায়ী ঠিকানাহীন ভ্রমণশীল জীবন (wandering/nomadic life), এবং (২) অবাধ স্বাধীনতা ও রোমাঞ্চ (freedom and adventure)।"],
        stepsEn=["Highlight the shared traits: a free, restless, wandering life with no permanent home."],
        repeatedYears=[2018, 2023, 2025],
    ))

    qs.append(make_q(
        YEAR, "2b-ii", "2B(ii)", "A-Seen", 2, "short",
        "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
        "প্রশ্নটির উত্তর দাও: What does the poet ask for at the end of a voyage? (সমুদ্রযাত্রার শেষে কবি কী চান?)",
        "Answer the following question: What does the poet ask for at the end of a voyage?",
        "ইংরেজি উত্তর: At the end of a voyage (\"when the long trick's over\"), the poet asks for \"quiet sleep and a sweet dream\", symbolizing deep peace and rest after his long journey.\n\nবাংলা ব্যাখ্যা: দীর্ঘ সমুদ্রযাত্রা শেষে কবি শান্ত ঘুম ('quiet sleep') এবং একটি মধুর স্বপ্ন ('a sweet dream') চান।",
        "At the end of a voyage (\"when the long trick's over\"), the poet asks for \"quiet sleep and a sweet dream\", symbolizing deep peace and rest after his long journey.",
        96, "Must-Do Board Classic",
        stepsBn=["কবিতার শেষ লাইন 'And quiet sleep and a sweet dream when the long trick's over' থেকে উত্তরটি লেখো (এই প্রশ্নটি ২০২৩ সালেও এসেছিল!)।"],
        stepsEn=["Quote/paraphrase the closing line: 'quiet sleep and a sweet dream' once the long voyage ('long trick') ends."],
        examinerTipBn="২০২৩ ও ২০২৫—দুই বছরই এই প্রশ্নটি এসেছে! 'quiet' বানানটি (q-u-i-e-t) নির্ভুলভাবে লিখবে।",
        examinerTipEn="Direct repeat from Madhyamik 2023 Q2B(ii)! Spell 'quiet' accurately.",
        repeatedYears=[2018, 2023, 2025],
    ))

    # =========================================================================
    # SECTION A — UNSEEN PASSAGE (Q3: 20 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "3a-i", "3A(i)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — ভিতরকণিকায় কুমির সংরক্ষণ প্রকল্প", "Unseen Passage — India's Crocodile Conservation Project",
        "সঠিক উত্তরটি বেছে নাও: India launched its Crocodile Conservation Project in — (ভারত কবে কুমির সংরক্ষণ প্রকল্প চালু করেছিল?)",
        "Tick the right answer: India launched its Crocodile Conservation Project in —",
        "(c) 1975 (১৯৭৫ সালে)",
        "(c) 1975",
        80, "High Priority",
        passage=UNSEEN_PASSAGE_2025,
        optionsBn=["(a) 1978 (১৯৭৮)", "(b) 2024 (২০২৪)", "(c) 1975 (১৯৭৫)", "(d) 1974 (১৯৭৪)"],
        optionsEn=["(a) 1978", "(b) 2024", "(c) 1975", "(d) 1974"],
        correctOptionIndex=2,
        stepsBn=["প্রথম বাক্যেই স্পষ্ট আছে: 'It was back in 1975 that India launched its Crocodile Conservation Project...'"],
        stepsEn=["Sentence 1 directly states the launch year as 1975."],
    ))

    qs.append(make_q(
        YEAR, "3a-ii", "3A(ii)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — ভিতরকণিকায় কুমির সংরক্ষণ প্রকল্প", "Unseen Passage — India's Crocodile Conservation Project",
        "সঠিক উত্তরটি বেছে নাও: Currently in Bhitarkanika National Park the number of crocodiles is — (বর্তমানে ভিতরকণিকা জাতীয় উদ্যানে কুমিরের সংখ্যা কত?)",
        "Tick the right answer: Currently in Bhitarkanika National Park the number of crocodiles is —",
        "(c) About two thousand (প্রায় দুই হাজার) — অনুচ্ছেদ অনুযায়ী সংখ্যাটি ১,৮১১, যা প্রায় দুই হাজারের কাছাকাছি।",
        "(c) About two thousand",
        84, "High Priority",
        optionsBn=["(a) About three thousand (প্রায় তিন হাজার)", "(b) More than two thousand (দুই হাজারের বেশি)", "(c) About two thousand (প্রায় দুই হাজার)", "(d) Less than thousand (এক হাজারের কম)"],
        optionsEn=["(a) About three thousand", "(b) More than two thousand", "(c) About two thousand", "(d) Less than thousand"],
        correctOptionIndex=2,
        stepsBn=["অনুচ্ছেদে আছে: 'Today there are 1811 saltwater crocodiles in Bhitarkanika' — ১,৮১১ সংখ্যাটি ২,০০০-এর কাছাকাছি ('About two thousand')।"],
        stepsEn=["1,811 is just under 2,000, so 'About two thousand' is the only accurate choice."],
    ))

    qs.append(make_q(
        YEAR, "3a-iii", "3A(iii)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — ভিতরকণিকায় কুমির সংরক্ষণ প্রকল্প", "Unseen Passage — India's Crocodile Conservation Project",
        "সঠিক উত্তরটি বেছে নাও: The number of crocodiles in India has increased due to — (ভারতে কুমিরের সংখ্যা কিসের ফলে বৃদ্ধি পেয়েছে?)",
        "Tick the right answer: The number of crocodiles in India has increased due to —",
        "(b) Captive breeding (সংরক্ষিত পরিবেশে প্রজনন / Captive breeding)",
        "(b) Captive breeding",
        81, "High Priority",
        optionsBn=["(a) Forced breeding (জোরপূর্বক প্রজনন)", "(b) Captive breeding (সংরক্ষিত পরিবেশে প্রজনন)", "(c) Natural breeding (প্রাকৃতিক প্রজনন)", "(d) Segregated breeding (বিচ্ছিন্ন প্রজনন)"],
        optionsEn=["(a) Forced breeding", "(b) Captive breeding", "(c) Natural breeding", "(d) Segregated breeding"],
        correctOptionIndex=1,
        stepsBn=["দ্বিতীয় অনুচ্ছেদে সুধাকর কর বলেছেন: 'revive the population through captive breeding'."],
        stepsEn=["Mr. Kar explicitly states the goal was to 'revive the population through captive breeding'."],
    ))

    qs.append(make_q(
        YEAR, "3a-iv", "3A(iv)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — ভিতরকণিকায় কুমির সংরক্ষণ প্রকল্প", "Unseen Passage — India's Crocodile Conservation Project",
        "সঠিক উত্তরটি বেছে নাও: The year 1972 is significant for wild life enthusiasts in India because this year — (ভারতের বন্যপ্রাণী প্রেমীদের কাছে ১৯৭২ সাল গুরুত্বপূর্ণ কারণ ওই বছর —)",
        "Tick the right answer: The year 1972 is significant for wild life enthusiasts in India because this year —",
        "(a) The Wild Life Protection Act was passed in India (ভারতে বন্যপ্রাণী সংরক্ষণ আইন পাস হয়েছিল)",
        "(a) The Wild Life Protection Act was passed in India",
        82, "High Priority",
        optionsBn=[
            "(a) The Wild Life Protection Act was passed in India (ভারতে বন্যপ্রাণী সংরক্ষণ আইন পাস হয়েছিল)",
            "(b) The Crocodile Conservation Project was launched in India (ভারতে কুমির সংরক্ষণ প্রকল্প চালু হয়েছিল)",
            "(c) Bhitarkanika was declared a national park by Indian government (ভিতরকণিকাকে জাতীয় উদ্যান ঘোষণা করা হয়েছিল)",
            "(d) The Crocodile Man of Odisha started working as a senior scientist (ওড়িশার ক্রোকোডাইল ম্যান সিনিয়র বিজ্ঞানী হিসেবে কাজ শুরু করেন)",
        ],
        optionsEn=[
            "(a) The Wild Life Protection Act was passed in India",
            "(b) The Crocodile Conservation Project was launched in India",
            "(c) Bhitarkanika was declared a national park by Indian government",
            "(d) The Crocodile Man of Odisha started working as a senior scientist",
        ],
        correctOptionIndex=0,
        stepsBn=["দ্বিতীয় অনুচ্ছেদে আছে: 'barely three years after the passage of the Wild Life Protection Act, 1972'."],
        stepsEn=["Paragraph 2 explicitly refers to 'the passage of the Wild Life Protection Act, 1972'."],
    ))

    qs.append(make_q(
        YEAR, "3a-v", "3A(v)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — ভিতরকণিকায় কুমির সংরক্ষণ প্রকল্প", "Unseen Passage — India's Crocodile Conservation Project",
        "সঠিক উত্তরটি বেছে নাও: \"Conservation of these saltwater monsters\" refers to conservation of — ('লবণাক্ত জলের দানবদের সংরক্ষণ' বলতে কাদের সংরক্ষণকে বোঝানো হয়েছে?)",
        "Tick the right answer: \"Conservation of these saltwater monsters\" refers to conservation of —",
        "(c) Crocodiles living in saltwater (লবণাক্ত জলে বসবাসকারী কুমির)",
        "(c) Crocodiles living in saltwater",
        83, "High Priority",
        optionsBn=[
            "(a) Monsters living in saltwater (লবণাক্ত জলের দানব)",
            "(b) Wild animals living in Bhitarkanika (ভিতরকণিকার বন্যপ্রাণী)",
            "(c) Crocodiles living in saltwater (লবণাক্ত জলের কুমির)",
            "(d) Animals living in saltwater (লবণাক্ত জলের প্রাণী)",
        ],
        optionsEn=[
            "(a) Monsters living in saltwater",
            "(b) Wild animals living in Bhitarkanika",
            "(c) Crocodiles living in saltwater",
            "(d) Animals living in saltwater",
        ],
        correctOptionIndex=2,
        stepsBn=["পুরো অনুচ্ছেদটিই লবণাক্ত জলের কুমির ('saltwater crocodiles') নিয়ে; শেষ অনুচ্ছেদে রূপকভাবে এদের 'saltwater monsters' বলা হয়েছে।"],
        stepsEn=["'saltwater monsters' metaphorically refers to the saltwater crocodiles discussed throughout the extract."],
    ))

    qs.append(make_q(
        YEAR, "3a-vi", "3A(vi)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — ভিতরকণিকায় কুমির সংরক্ষণ প্রকল্প", "Unseen Passage — India's Crocodile Conservation Project",
        "সঠিক উত্তরটি বেছে নাও: An appropriate title for the passage would be — (অনুচ্ছেদটির উপযুক্ত শিরোনাম কী হবে?)",
        "Tick the right answer: An appropriate title for the passage would be —",
        "(a) An endeavour to protect crocodiles (কুমির রক্ষার এক প্রচেষ্টা)",
        "(a) An endeavour to protect crocodiles",
        85, "High Priority",
        optionsBn=[
            "(a) An endeavour to protect crocodiles (কুমির রক্ষার এক প্রচেষ্টা)",
            "(b) Ways to conserve wild animals of India (ভারতের বন্যপ্রাণী সংরক্ষণের উপায়)",
            "(c) 50th year of India's Crocodile Conservation (ভারতের কুমির সংরক্ষণের ৫০তম বর্ষ)",
            "(d) The visionary scientist – Mr. Sudhakar Kar (দূরদর্শী বিজ্ঞানী শ্রী সুধাকর কর)",
        ],
        optionsEn=[
            "(a) An endeavour to protect crocodiles",
            "(b) Ways to conserve wild animals of India",
            "(c) 50th year of India's Crocodile Conservation",
            "(d) The visionary scientist – Mr. Sudhakar Kar",
        ],
        correctOptionIndex=0,
        stepsBn=["পুরো অনুচ্ছেদে কুমিরদের বিলুপ্তির হাত থেকে রক্ষা ও সংখ্যা বৃদ্ধির প্রচেষ্টার কথা বলা হয়েছে (অনুচ্ছেদে ৫০তম বর্ষের কোনো উল্লেখ নেই), তাই (a) সবচেয়ে যথার্থ।"],
        stepsEn=["The extract focuses on India's conservation initiative to save and revive crocodiles from extinction, making (a) the most accurate title."],
    ))

    qs.append(make_q(
        YEAR, "3b-i", "3B(i)", "A-Unseen", 2, "tf",
        "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nSince 1975 the number of crocodiles in India has decreased drastically. (১৯৭৫ সাল থেকে ভারতে কুমিরের সংখ্যা ব্যাপকভাবে কমে গেছে।)",
        "State whether the statement is True (T) or False (F) and pick out a suitable supporting line/phrase from the passage:\nSince 1975 the number of crocodiles in India has decreased drastically.",
        "উত্তর: F (মিথ্যা)\nSupporting Statement: \"Today there are 1811 saltwater crocodiles in Bhitarkanika, a vast tract of forest and saltwater swamp, but back in 1975 the number of saltwater crocodiles was only 74.\"\n\nবাংলা ব্যাখ্যা: কুমিরের সংখ্যা কমেনি, বরং ১৯৭৫-এ ৭৪টি থেকে বেড়ে বর্তমানে ১,৮১১টি হয়েছে — তাই বিবৃতিটি মিথ্যা (F)।",
        "F (False)\nSupporting Statement: \"Today there are 1811 saltwater crocodiles in Bhitarkanika, a vast tract of forest and saltwater swamp, but back in 1975 the number of saltwater crocodiles was only 74.\"",
        84, "High Priority",
        stepsBn=["৭৪ থেকে বেড়ে ১,৮১১ হওয়া মানে সংখ্যা ব্যাপক বৃদ্ধি পেয়েছে, হ্রাস পায়নি ('decreased' ভুল) -> False (F)।"],
        stepsEn=["Numbers rose sharply from 74 in 1975 to 1,811 today—the opposite of 'decreased drastically' -> False (F)."],
    ))

    qs.append(make_q(
        YEAR, "3b-ii", "3B(ii)", "A-Unseen", 2, "tf",
        "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nThe Bhitarkanika National Park used to be the hunting grounds of kings from Kanika princely state. (ভিতরকণিকা জাতীয় উদ্যান একসময় কণিকা দেশীয় রাজ্যের রাজাদের শিকারক্ষেত্র ছিল।)",
        "State whether the statement is True (T) or False (F) and pick out a suitable supporting line/phrase from the passage:\nThe Bhitarkanika National Park used to be the hunting grounds of kings from Kanika princely state.",
        "উত্তর: T (সত্য)\nSupporting Statement: \"...in Odisha's Bhitarkanika National Park, the former hunting grounds of kings from the Kanika princely state.\"\n\nবাংলা ব্যাখ্যা: প্রথম বাক্যেই 'former hunting grounds' উল্লেখ রয়েছে, তাই বিবৃতিটি সত্য (T)।",
        "T (True)\nSupporting Statement: \"...in Odisha's Bhitarkanika National Park, the former hunting grounds of kings from the Kanika princely state.\"",
        80, "High Priority",
        stepsBn=["'used to be' = 'former'; প্রথম অনুচ্ছেদের তথ্য হুবহু মিলে যাচ্ছে -> True (T)।"],
        stepsEn=["'former hunting grounds of kings from the Kanika princely state' directly confirms the statement -> True (T)."],
    ))

    qs.append(make_q(
        YEAR, "3b-iii", "3B(iii)", "A-Unseen", 2, "tf",
        "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nAfter retirement Mr. Sudhakar Kar is no longer associated with crocodile conservation. (অবসর গ্রহণের পর শ্রী সুধাকর কর আর কুমির সংরক্ষণের সঙ্গে যুক্ত নন।)",
        "State whether the statement is True (T) or False (F) and pick out a suitable supporting line/phrase from the passage:\nAfter retirement Mr. Sudhakar Kar is no longer associated with crocodile conservation.",
        "উত্তর: F (মিথ্যা)\nSupporting Statement: \"Kar, after his retirement as senior scientist, has been imparting technical expertise and methodology on the conservation of these saltwater monsters.\"\n\nবাংলা ব্যাখ্যা: অবসরের পরেও তিনি কুমির সংরক্ষণে কারিগরি দক্ষতা ও পদ্ধতি প্রদান করে চলেছেন, তাই বিবৃতিটি মিথ্যা (F)।",
        "F (False)\nSupporting Statement: \"Kar, after his retirement as senior scientist, has been imparting technical expertise and methodology on the conservation of these saltwater monsters.\"",
        85, "High Priority",
        stepsBn=["শেষ অনুচ্ছেদে 'has been imparting' (Present Perfect Continuous) প্রমাণ করে অবসরের পরেও তিনি সক্রিয়ভাবে যুক্ত আছেন -> False (F)।"],
        stepsEn=["Paragraph 3 states that even after retirement, Kar 'has been imparting technical expertise and methodology' -> False (F)."],
    ))

    qs.append(make_q(
        YEAR, "3c-i", "3C(i)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: What were the main objectives of the crocodile conservation project? (কুমির সংরক্ষণ প্রকল্পের মূল উদ্দেশ্যগুলি কী কী ছিল?)",
        "Answer the following question: What were the main objectives of the crocodile conservation project?",
        "ইংরেজি উত্তর: The main objectives of the Crocodile Conservation Project were to protect the animal's natural habitat and to revive the crocodile population through captive breeding.\n\nবাংলা ব্যাখ্যা: প্রকল্পটির প্রধান দুটি উদ্দেশ্য ছিল: (১) কুমিরের প্রাকৃতিক আবাসস্থল রক্ষা করা, এবং (২) সংরক্ষিত পরিবেশে প্রজননের (captive breeding) মাধ্যমে কুমিরের সংখ্যা পুনরুজ্জীবিত করা।",
        "The main objectives of the Crocodile Conservation Project were to protect the animal's natural habitat and to revive the crocodile population through captive breeding.",
        85, "High Priority",
        stepsBn=["দুটি মূল উদ্দেশ্যই ('protect the animal's natural habitat' ও 'revive the population through captive breeding') স্পষ্টভাবে লেখো।"],
        stepsEn=["State both objectives clearly from Mr. Kar's quote: protecting natural habitat + reviving population through captive breeding."],
    ))

    qs.append(make_q(
        YEAR, "3c-ii", "3C(ii)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: Why were the saltwater crocodiles on the verge of extinction in 1975? (১৯৭৫ সালে লবণাক্ত জলের কুমিরেরা কেন বিলুপ্তির দ্বারপ্রান্তে পৌঁছে গিয়েছিল?)",
        "Answer the following question: Why were the saltwater crocodiles on the verge of extinction in 1975?",
        "ইংরেজি উত্তর: In 1975, saltwater crocodiles were on the verge of extinction in India due to indiscriminate killing for commercial purposes and severe loss of their natural habitat.\n\nবাংলা ব্যাখ্যা: বাণিজ্যিক উদ্দেশ্যে নির্বিচারে হত্যা (indiscriminate killing) এবং প্রাকৃতিক আবাসস্থলের মারাত্মক ক্ষতির (severe loss of natural habitat) কারণে ১৯৭৫ সালে এরা বিলুপ্তির পথে পৌঁছে গিয়েছিল।",
        "In 1975, saltwater crocodiles were on the verge of extinction in India due to indiscriminate killing for commercial purposes and severe loss of their natural habitat.",
        85, "High Priority",
        stepsBn=["দ্বিতীয় অনুচ্ছেদ থেকে উভয় কারণ (১ + ১ = ২ নম্বর) নির্ভুলভাবে উল্লেখ করো।"],
        stepsEn=["Include both causes verbatim: (1) indiscriminate killing for commercial purposes, and (2) severe loss of natural habitat."],
    ))

    qs.append(make_q(
        YEAR, "3c-iii", "3C(iii)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: Who is referred to as Odisha's 'Crocodile Man'? Which post did he retire from? (ওড়িশার 'ক্রোকোডাইল ম্যান' নামে কে পরিচিত? তিনি কোন পদ থেকে অবসর গ্রহণ করেন?)",
        "Answer the following question: Who is referred to as Odisha's 'Crocodile Man'? Which post did he retire from?",
        "ইংরেজি উত্তর: Mr. Sudhakar Kar is referred to as Odisha's 'Crocodile Man'. He retired from the post of a senior scientist.\n\nবাংলা ব্যাখ্যা: শ্রী সুধাকর কর ওড়িশার 'ক্রোকোডাইল ম্যান' নামে পরিচিত। তিনি 'সিনিয়র বিজ্ঞানী' (senior scientist) পদ থেকে অবসর নিয়েছেন।",
        "Mr. Sudhakar Kar is referred to as Odisha's 'Crocodile Man'. He retired from the post of a senior scientist.",
        82, "High Priority",
        stepsBn=["অংশ ১ (১ নম্বর): Mr. Sudhakar Kar। অংশ ২ (১ নম্বর): senior scientist।"],
        stepsEn=["Part 1 (1 mark): Mr. Sudhakar Kar. Part 2 (1 mark): Senior scientist."],
    ))

    qs.append(make_q(
        YEAR, "3c-iv", "3C(iv)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: How does Mr. Kar contribute to the crocodile conservation project even after his retirement? (অবসর গ্রহণের পরেও শ্রী কর কুমির সংরক্ষণ প্রকল্পে কীভাবে অবদান রাখছেন?)",
        "Answer the following question: How does Mr. Kar contribute to the crocodile conservation project even after his retirement?",
        "ইংরেজি উত্তর: Even after his retirement as a senior scientist, Mr. Kar contributes to the crocodile conservation project by imparting technical expertise and methodology on the conservation of saltwater crocodiles.\n\nবাংলা ব্যাখ্যা: অবসরের পরেও শ্রী কর লবণাক্ত জলের কুমির সংরক্ষণের বিষয়ে কারিগরি দক্ষতা (technical expertise) ও কর্মপদ্ধতি (methodology) প্রদান করে অবদান রেখে চলেছেন।",
        "Even after his retirement as a senior scientist, Mr. Kar contributes to the crocodile conservation project by imparting technical expertise and methodology on the conservation of saltwater crocodiles.",
        84, "High Priority",
        stepsBn=["তৃতীয় অনুচ্ছেদের প্রথম বাক্য থেকে 'imparting technical expertise and methodology on the conservation of these saltwater crocodiles' গুছিয়ে লেখো।"],
        stepsEn=["Use paragraph 3: 'by imparting technical expertise and methodology on the conservation of saltwater crocodiles.'"],
    ))

    # =========================================================================
    # SECTION B — GRAMMAR & VOCABULARY (Q4, Q5, Q6: 20 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "4", "4", "B", 3, "grammar",
        "ব্যাকরণ — ক্রিয়ার সঠিক রূপ (Tense / Verb Forms)", "Grammar — Proper Forms of Verbs",
        "বন্ধনীর বিকল্পগুলি থেকে সঠিক ক্রিয়াপদ বেছে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nIt __________ (was drizzling/had been drizzling/is drizzling) continually for hours together from morning. But in the afternoon, the wind __________ (grew up/grows up/growing up). Then __________ (comes/came/had come) the storm with heavy gust.",
        "Write the correct alternatives to fill in the blanks (1×3 = 3):\nIt __________ (was drizzling/had been drizzling/is drizzling) continually for hours together from morning. But in the afternoon, the wind __________ (grew up/grows up/growing up). Then __________ (comes/came/had come) the storm with heavy gust.",
        "সঠিক উত্তর: (1) had been drizzling, (2) grew up, (3) came\n\nসম্পূর্ণ অনুচ্ছেদ: It **had been drizzling** continually for hours together from morning. But in the afternoon, the wind **grew up**. Then **came** the storm with heavy gust.",
        "(1) had been drizzling, (2) grew up, (3) came\n\nCompleted passage: It had been drizzling continually for hours together from morning. But in the afternoon, the wind grew up. Then came the storm with heavy gust.",
        93, "Must-Do Board Classic",
        stepsBn=[
            "প্রথম শূন্যস্থান — 'had been drizzling': 'for hours together from morning' (অতীতে দীর্ঘ সময় ধরে চলছিল) এবং পরবর্তী বিকেলের অতীত ঘটনার আগে পর্যন্ত চলমান থাকায় Past Perfect Continuous ('had been drizzling') বসবে।",
            "দ্বিতীয় শূন্যস্থান — 'grew up': বিকেলে ঘটে যাওয়া অতীত ঘটনার জন্য Simple Past ('grew up')।",
            "তৃতীয় শূন্যস্থান — 'came': 'Then'-এর পরে subject-verb inversion সহ পরপর ঘটা অতীত ঘটনা হিসেবে Simple Past ('came') বসবে।",
        ],
        stepsEn=[
            "Blank 1 — 'had been drizzling': Past Perfect Continuous for a continuous duration ('for hours together from morning') leading up to a past event.",
            "Blank 2 — 'grew up': Simple Past for the subsequent afternoon event.",
            "Blank 3 — 'came': Simple Past with narrative inversion after 'Then'.",
        ],
        examinerTipBn="যখনই অতীতের কোনো অনুচ্ছেদে 'for hours / since morning' সময়সীমা দেখবে, তখনই Past Continuous ('was drizzling') নয়, Past Perfect Continuous ('had been drizzling') বেছে নেবে!",
        examinerTipEn="Whenever a past narrative includes a duration phrase like 'for hours together from morning', choose Past Perfect Continuous ('had been drizzling') over Past Continuous.",
        repeatedYears=[2023, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5a", "5A", "B", 3, "grammar",
        "ব্যাকরণ — Articles ও Prepositions", "Grammar — Articles and Prepositions",
        "উপযুক্ত Article ও Preposition বসিয়ে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nLast year we visited Haridwar __________ summer. We stayed in a hotel __________ the river. Though __________ hotel was a bit expensive, it was very nice.",
        "Fill in the blanks with appropriate articles and prepositions (1×3 = 3):\nLast year we visited Haridwar __________ summer. We stayed in a hotel __________ the river. Though __________ hotel was a bit expensive, it was very nice.",
        "সঠিক উত্তর: (1) in, (2) by (অথবা beside / near), (3) the\n\nসম্পূর্ণ অনুচ্ছেদ: Last year we visited Haridwar **in** summer. We stayed in a hotel **by** the river. Though **the** hotel was a bit expensive, it was very nice.",
        "(1) in, (2) by (also accepted: beside / near), (3) the\n\nCompleted passage: Last year we visited Haridwar in summer. We stayed in a hotel by the river. Though the hotel was a bit expensive, it was very nice.",
        90, "Must-Do Board Classic",
        stepsBn=[
            "প্রথম শূন্যস্থান — 'in': ঋতুর নামের আগে (in summer, in winter) সবসময় Preposition 'in' বসে।",
            "দ্বিতীয় শূন্যস্থান — 'by': নদীর ধারে/পাশে অর্থে 'by the river' (অথবা 'beside/near the river') বসে।",
            "তৃতীয় শূন্যস্থান — 'the': আগের বাক্যে 'a hotel' উল্লেখ হয়ে যাওয়ায়, দ্বিতীয়বার সেই নির্দিষ্ট হোটেলটিকে বোঝাতে Definite Article 'the' বসে।",
        ],
        stepsEn=[
            "Blank 1 — 'in': Seasons take preposition 'in' ('in summer').",
            "Blank 2 — 'by': 'by the river' (meaning alongside/beside the river).",
            "Blank 3 — 'the': Second mention of an already introduced noun ('a hotel' -> 'the hotel') requires definite article 'the'.",
        ],
        repeatedYears=[2023, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5b-i", "5B(i)", "B", 1, "grammar",
        "ব্যাকরণ — Voice Change (বাচ্য পরিবর্তন)", "Grammar — Voice Change",
        "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nWe patched the kite up with a letter. (Change the voice / বাচ্য পরিবর্তন করো)",
        "Rewrite the following sentence according to the instruction given in brackets:\nWe patched the kite up with a letter. (Change the voice)",
        "ইংরেজি উত্তর: The kite was patched up with a letter by us.\n\nবাংলা ব্যাখ্যা: এটি Simple Past Tense এবং 'patch up' একটি Phrasal Verb! Passive করার সময় 'patched up'-এর 'up' অংশটি অবশ্যই মূল ক্রিয়ার সাথে থাকবে: Object (The kite) + was + patched up + with a letter + by us।",
        "The kite was patched up with a letter by us.",
        95, "Must-Do Board Classic",
        stepsBn=[
            "Object = 'the kite' (একবচন), Verb = 'patched... up' (Simple Past Phrasal Verb), Subject = 'We' -> 'us'।",
            "Passive গঠন: 'The kite was patched up with a letter by us.' ('up' বাদ দিলে ভুল হবে!)।",
        ],
        stepsEn=[
            "Keep the particle 'up' attached to the verb in passive voice: 'The kite was patched up with a letter by us.'",
        ],
        examinerTipBn="পাঠ্যবইয়ের 'Our Runaway Kite' গল্প থেকে নেওয়া বাক্য! Phrasal Verb ('patch up')-এর Passive-এ 'up' রাখতে ভুলো না।",
        examinerTipEn="Sentence lifted from 'Our Runaway Kite'—retain the verb particle 'up' right after 'patched'.",
        repeatedYears=[2019, 2022, 2023, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5b-ii", "5B(ii)", "B", 1, "grammar",
        "ব্যাকরণ — Narration Change (Yes/No Interrogative)", "Grammar — Narration Change (Yes/No Question)",
        "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nFather asked him, \"Have you no school today?\" (Change into indirect speech / পরোক্ষ উক্তিতে পরিবর্তন করো)",
        "Rewrite the following sentence according to the instruction given in brackets:\nFather asked him, \"Have you no school today?\" (Change into indirect speech)",
        "ইংরেজি উত্তর: Father asked him if he had no school that day. (অথবা: Father asked him whether he had no school that day.)\n\nবাংলা ব্যাখ্যা: Auxiliary verb ('Have') দিয়ে শুরু হওয়া Yes/No প্রশ্নে Linker হিসেবে 'if' বা 'whether' বসে। 'you' -> 'he', 'have' -> 'had' (Simple Past), এবং 'today' -> 'that day' হয়।",
        "Father asked him if he had no school that day. (Alternative: Father asked him whether he had no school that day.)",
        95, "Must-Do Board Classic",
        stepsBn=[
            "Yes/No প্রশ্নে 'if' বা 'whether' linker বসাও ('that' বসবে না)।",
            "সর্বনাম ও কাল পরিবর্তন: 'you' -> 'he' (object 'him' অনুসারে), 'have' -> 'had', এবং সময়বাচক শব্দ 'today' -> 'that day'।",
            "Assertive গঠন রাখো এবং শেষে পূর্ণচ্ছেদ (.) দাও।",
        ],
        stepsEn=[
            "Use 'if' or 'whether' for a Yes/No question; shift 'you' -> 'he', 'have' -> 'had', and 'today' -> 'that day', ending with a period.",
        ],
        examinerTipBn="'today' -> 'that day' পরিবর্তন করতে অনেকে ভুলে যায়! এবং শেষে প্রশ্নচিহ্ন (?) তুলে দিয়ে অবশ্যই full stop (.) দেবে।",
        examinerTipEn="Don't forget time-word conversion ('today' -> 'that day') and removing the question mark.",
        repeatedYears=[2019, 2022, 2023, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5b-iii", "5B(iii)", "B", 1, "grammar",
        "ব্যাকরণ — বাক্য সংযোজন (Joining into Simple Sentence)", "Grammar — Joining into a Simple Sentence (Too...to)",
        "নির্দেশানুযায়ী বাক্য দুটিকে একটি সরল বাক্যে যুক্ত করো:\nThe people were very much stunned. They could not speak in the beginning. (Join the sentences into a simple sentence)",
        "Rewrite the following sentences according to the instruction given in brackets:\nThe people were very much stunned. They could not speak in the beginning. (Join the sentences into a simple sentence)",
        "ইংরেজি উত্তর: The people were too stunned to speak in the beginning.\n\nবাংলা ব্যাখ্যা: 'very much + adjective' + 'cannot/could not + verb' যুক্ত দুটি বাক্যকে সরল বাক্যে যুক্ত করার আদর্শ নিয়ম হলো 'too + adjective + to + verb' ('too stunned to speak')।",
        "The people were too stunned to speak in the beginning.",
        94, "Must-Do Board Classic",
        stepsBn=[
            "'very much' বদলে 'too' বসাও: 'The people were too stunned...'",
            "দ্বিতীয় বাক্যের 'They could not' বাদ দিয়ে 'to + V1' ('to speak in the beginning') যুক্ত করো।",
        ],
        stepsEn=[
            "Replace 'very much' with 'too' and condense 'They could not speak...' into the infinitive phrase 'to speak in the beginning'.",
        ],
        examinerTipBn="'The Passing Away of Bapu' অধ্যায় থেকে নেওয়া বাক্য! 'too...to' গঠনটি ২০২৪ ও ২০২৫ উভয় বছরেই এসেছে।",
        examinerTipEn="Classic WBBSE 'too + adj + to-infinitive' simple-sentence joining—adapted from 'The Passing Away of Bapu'.",
        repeatedYears=[2024, 2025],
    ))

    qs.append(make_q(
        YEAR, "5c-i", "5C(i)", "B", 1, "grammar",
        "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
        "প্রদত্ত তালিকা [call up, cut off, call for, cut down] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দের পরিবর্তে বসাও (প্রয়োজনে Tense পরিবর্তন করো):\nThe officer **demanded** his explanation for the work.",
        "Choose the correct phrasal verb from the list [call up, cut off, call for, cut down] to replace the underlined/bold word (changing form where necessary):\nThe officer **demanded** his explanation for the work.",
        "সঠিক উত্তর: called for\n\nবাংলা ব্যাখ্যা: 'call for' অর্থ দাবি করা বা তলব করা (demand/require)। মূল ক্রিয়া 'demanded' Past Tense-এ থাকায় সঠিক রূপ 'called for'।",
        "called for",
        92, "Must-Do Board Classic",
        stepsBn=["অর্থ: call for = demand (দাবি করা)।", "Tense: 'demanded' (Past Tense) -> 'called for'।"],
        stepsEn=["'call for' = demand/require; match Past Tense of 'demanded' -> 'called for'."],
        repeatedYears=[2019, 2025],
    ))

    qs.append(make_q(
        YEAR, "5c-ii", "5C(ii)", "B", 1, "grammar",
        "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
        "প্রদত্ত তালিকা [call up, cut off, call for, cut down] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দের পরিবর্তে বসাও (প্রয়োজনে Tense পরিবর্তন করো):\nWe must **reduce** our daily expenses.",
        "Choose the correct phrasal verb from the list [call up, cut off, call for, cut down] to replace the underlined/bold word (changing form where necessary):\nWe must **reduce** our daily expenses.",
        "সঠিক উত্তর: cut down\n\nবাংলা ব্যাখ্যা: 'cut down' অর্থ কমানো বা হ্রাস করা (reduce)। Modal 'must'-এর পর মূল ক্রিয়া বসে, তাই 'cut down' অপরিবর্তিত থাকবে।",
        "cut down",
        93, "Must-Do Board Classic",
        stepsBn=["অর্থ: cut down = reduce (কমানো)। (অতিরিক্ত 'cut off' অর্থ বিচ্ছিন্ন করা)।", "Modal 'must'-এর পরে base form 'cut down' বসবে।"],
        stepsEn=["'cut down' = reduce (whereas 'cut off' means disconnect); keep base form after 'must'."],
        repeatedYears=[2018, 2022, 2025],
    ))

    qs.append(make_q(
        YEAR, "5c-iii", "5C(iii)", "B", 1, "grammar",
        "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
        "প্রদত্ত তালিকা [call up, cut off, call for, cut down] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দের পরিবর্তে বসাও (প্রয়োজনে Tense পরিবর্তন করো):\nI cannot **remember** his name.",
        "Choose the correct phrasal verb from the list [call up, cut off, call for, cut down] to replace the underlined/bold word (changing form where necessary):\nI cannot **remember** his name.",
        "সঠিক উত্তর: call up\n\nবাংলা ব্যাখ্যা: 'call up' অর্থ মনে করা বা স্মরণ করা (remember/recall)। 'cannot'-এর পরে V1 (base form) 'call up' বসবে।",
        "call up",
        94, "Must-Do Board Classic",
        stepsBn=["অর্থ: call up = remember / recall (স্মরণ করা)।", "Modal 'cannot'-এর পরে base form 'call up' বসবে।"],
        stepsEn=["'call up' = remember/recall; keep base form after 'cannot'."],
        repeatedYears=[2017, 2020, 2023, 2025],
    ))

    qs.append(make_q(
        YEAR, "6-i", "6(i)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(i) the natural home or environment of an animal (কোনো প্রাণীর প্রাকৃতিক আবাসস্থল)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(i) the natural home or environment of an animal",
        "সঠিক উত্তর: habitat (প্রাকৃতিক আবাসস্থল) — অনুচ্ছেদের বাক্যাংশ: 'severe loss of natural habitat'.",
        "habitat",
        92, "Must-Do Board Classic",
        stepsBn=["দ্বিতীয় অনুচ্ছেদে 'natural habitat' শব্দটি আছে। 'habitat' শব্দটি ২০২৫ ও ২০২৬—পরপর দুই বছর Q6-এ এসেছে!"],
        stepsEn=["Paragraph 2 states 'severe loss of natural habitat'; note that 'habitat' was asked again in Madhyamik 2026 Q6(i)!"],
        repeatedYears=[2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "6-ii", "6(ii)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(ii) to bring something back to life (পুনরুজ্জীবিত করা / পুনর্জীবন দেওয়া)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(ii) to bring something back to life",
        "সঠিক উত্তর: revive (পুনরুজ্জীবিত করা) — অনুচ্ছেদের বাক্যাংশ: 'revive the population through captive breeding'.",
        "revive",
        86, "High Priority",
        stepsBn=["দ্বিতীয় অনুচ্ছেদে আছে: '...and revive the population through captive breeding'."],
        stepsEn=["Paragraph 2 uses 'revive the population' — 'revive' means to bring back to life/strength."],
    ))

    qs.append(make_q(
        YEAR, "6-iii", "6(iii)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iii) important assignment or vocation (গুরুত্বপূর্ণ ব্রত বা লক্ষ্য)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iii) important assignment or vocation",
        "সঠিক উত্তর: mission (জীবনের ব্রত / গুরুত্বপূর্ণ লক্ষ্য) — অনুচ্ছেদের শেষ বাক্য: 'not a passing fad for me, but a mission'.",
        "mission",
        85, "High Priority",
        stepsBn=["শেষ বাক্যে আছে: 'but a mission' — 'mission' অর্থ গুরুত্বপূর্ণ ব্রত বা দায়িত্ব।"],
        stepsEn=["The closing sentence states: 'not a passing fad for me, but a mission.'"],
    ))

    qs.append(make_q(
        YEAR, "6-iv", "6(iv)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iv) target (লক্ষ্য / উদ্দেশ্য)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iv) target",
        "সঠিক উত্তর: objective (লক্ষ্য / উদ্দেশ্য) — অনুচ্ছেদের বাক্যাংশ: 'The main objective of the crocodile conservation project...'. (সতর্কতা: অনেক অনলাইন সাইটে ভুল করে 'Goal' লেখা হয়েছে, কিন্তু 'goal' শব্দটি অনুচ্ছেদেই নেই!)",
        "objective",
        94, "Must-Do Board Classic",
        stepsBn=[
            "দ্বিতীয় অনুচ্ছেদ পড়ো: 'The main objective of the crocodile conservation project was to protect...'",
            "'target' (লক্ষ্য)-এর সমার্থক শব্দ যা অনুচ্ছেদে হুবহু আছে তা হলো 'objective' ('goal' শব্দটি অনুচ্ছেদে কোথাও নেই!)।",
        ],
        stepsEn=[
            "Paragraph 2 literally contains 'objective' ('The main objective of the crocodile conservation project...'); the word 'goal' does NOT exist anywhere in Q3.",
        ],
        examinerTipBn="বড় ভুল এড়াও: Q6-এর উত্তর কখনোই নিজের মন থেকে (যেমন 'goal') লিখবে না—অবশ্যই Q3 অনুচ্ছেদে থাকা প্রকৃত শব্দ ('objective') খুঁজে লিখতে হবে!",
        examinerTipEn="Correction alert: 'goal' does not appear in Q3 at all—the authentic passage word for 'target' is 'objective'.",
    ))

    # =========================================================================
    # SECTION C — WRITING SKILLS (Q7, Q8, Q9: 30 Marks)
    # =========================================================================
    letter_2025_en = (
        "To\n"
        "The Editor\n"
        "The Statesman\n"
        "4, Chowringhee Square\n"
        "Kolkata – 700001\n\n"
        "Subject: Menace of air and sound pollution caused by firecrackers\n\n"
        "Sir,\n\n"
        "Through the columns of your esteemed daily, I wish to express my grave concern over the severe air "
        "and sound pollution caused by the reckless bursting of firecrackers during festivals and celebrations. "
        "Thick, toxic smoke laced with harmful chemicals turns the air suffocating, while deafening explosions "
        "continue well past midnight. This poses serious health hazards such as asthma, breathing trouble, hearing "
        "impairment, and high blood pressure. Infants, schoolchildren, heart patients, elderly citizens, and pet animals "
        "suffer the worst ordeal.\n\n"
        "I therefore urge the administration and pollution control authorities to enforce strict bans on high-decibel "
        "crackers and promote eco-friendly celebrations through public awareness campaigns.\n\n"
        "Thanking you,\n\n"
        "Yours faithfully,\n"
        "Soumyajit Roy\n"
        "Bandel, Hooghly – 712103\n"
        "Date: 15th February, 2025"
    )
    qs.append(make_q(
        YEAR, "7", "7", "C", 10, "writing",
        "লিখন দক্ষতা — সম্পাদকীয় পত্র (Editorial Letter)", "Writing Skills — Letter to the Editor",
        "বাজি পোড়ানোর ফলে সৃষ্ট দূষণের অভিযোগ জানিয়ে একটি ইংরেজি দৈনিক পত্রিকার সম্পাদকের কাছে চিঠি (প্রায় ১০০ শব্দের মধ্যে) লেখো। নিচের সংকেতগুলি অবশ্যই অন্তর্ভুক্ত করবে:\n[Air and sound pollution — health hazards — suffering of children and aged people]",
        "Write a letter to the editor of an English daily complaining about the pollution caused by firecrackers (in about 100 words). Your letter should include the following points:\n[Air and sound pollution — health hazards — suffering of children and aged people]",
        "বাংলা নির্দেশিকা ও কাঠামো (WBBSE Editorial Letter Format):\n"
        "• প্রাপক: অবশ্যই একটি **ইংরেজি দৈনিক** (যেমন The Statesman বা The Telegraph — আনন্দবাজার নয়!)।\n"
        "• তিনটি সংকেতই স্পষ্টভাবে যোগ করো: (১) বায়ু ও শব্দদূষণ (toxic smoke, deafening explosions), (২) স্বাস্থ্যঝুঁকি (asthma, breathing trouble, hearing impairment), (৩) শিশু ও বয়স্কদের চরম ভোগান্তি।\n"
        "• সমাপনী অনুচ্ছেদে প্রশাসনের কড়া পদক্ষেপ ও পরিবেশবান্ধব উৎসবের আবেদন জানাও।\n\n"
        "আদর্শ ইংরেজি উত্তর (Model Editorial Letter):\n" + letter_2025_en,
        letter_2025_en,
        96, "Must-Do Board Classic",
        stepsBn=[
            "ইংরেজি দৈনিক (The Statesman) ও কলকাতার ঠিকানা লিখে স্পষ্ট Subject Line দাও।",
            "প্রথম অনুচ্ছেদে তিনটি প্রদত্ত পয়েন্ট—বায়ু ও শব্দদূষণ, স্বাস্থ্যসমস্যা এবং শিশু ও প্রবীণদের কষ্ট—সুন্দরভাবে উপস্থাপন করো।",
            "দ্বিতীয় অনুচ্ছেদে প্রশাসনের কঠোর নজরদারি ও জনসচেতনতার আবেদন জানিয়ে 'Yours faithfully,' সহ নাম, ঠিকানা ও তারিখ লেখো।",
        ],
        stepsEn=[
            "Address an authentic English daily (e.g., The Statesman), give a crisp subject line, and weave all three hints cleanly into the body.",
            "Conclude with a constructive appeal to civic authorities and standard formal subscription + sender details.",
        ],
        examinerTipBn="প্রশ্নে 'English daily' বলা থাকলে কখনোই বাংলা সংবাদপত্রের নাম লিখবে না; The Statesman / The Telegraph / The Times of India লিখবে।",
        examinerTipEn="Always name a genuine English daily (The Statesman / The Telegraph) when prompted for 'an English daily'.",
        repeatedYears=[2019, 2023, 2025],
    ))

    para_2025_en = (
        "Advantages of Morning Walk\n\n"
        "A morning walk is undoubtedly the simplest, easiest, and most effective form of physical exercise suitable for "
        "people of all ages. Rising early for a brisk walk gives us a refreshing head start for the day's work. "
        "It boosts our physical energy, keeps our muscles active, and helps prevent unwanted weight gain. "
        "Walking amidst greenery and breathing pure, pollution-free morning air refreshes our mind, reduces mental stress, "
        "and sharpens memory and concentration. Medical experts confirm that regular morning walks improve blood circulation "
        "and significantly lower the risk of heart disease, diabetes, and high blood pressure. "
        "In short, cultivating this cost-free daily habit is the golden key to a healthy body and a cheerful mind."
    )
    qs.append(make_q(
        YEAR, "8", "8", "C", 10, "writing",
        "লিখন দক্ষতা — অনুচ্ছেদ রচনা (Paragraph)", "Writing Skills — Paragraph Writing",
        "প্রদত্ত সংকেতগুলি ব্যবহার করে 'প্রাতঃভ্রমণের উপকারিতা' (Advantages of Morning Walk) বিষয়ে একটি অনুচ্ছেদ (প্রায় ১০০ শব্দের মধ্যে) লেখো:\n[Introduction — easiest form of exercise — early start for the day's work — increase energy and prevent weight gain — improve memory — fresh air freshens mind — lower risk of heart disease — conclusion]",
        "Write a paragraph (within 100 words) about the advantages of morning walk. You may use the following points:\n[Introduction — easiest form of exercise — early start for the day's work — increase energy and prevent weight gain — improve memory — fresh air freshens mind — lower risk of heart disease — conclusion]",
        "বাংলা নির্দেশিকা ও কাঠামো:\n"
        "• শিরোনাম (Title): Advantages of Morning Walk।\n"
        "• কাল (Tense): চিরন্তন সত্য ও নিয়মিত অভ্যাসের বিবরণ হওয়ায় সম্পূর্ণ অনুচ্ছেদ **Simple Present Tense**-এ লিখতে হবে (is, gives, boosts, refreshes, lower)।\n"
        "• প্রদত্ত ৮টি পয়েন্টের কোনোটি যেন বাদ না যায়—একটি মাত্র সুসংবদ্ধ অনুচ্ছেদে সব পয়েন্ট সাজিয়ে লেখো।\n\n"
        "আদর্শ ইংরেজি উত্তর (Model Paragraph):\n" + para_2025_en,
        para_2025_en,
        92, "Must-Do Board Classic",
        stepsBn=[
            "সূচনা বাক্যে প্রাতঃভ্রমণকে সবচেয়ে সহজ ও কার্যকর ব্যায়াম হিসেবে উল্লেখ করো।",
            "পরপর পয়েন্টগুলি যুক্ত করো: দিনের কাজের সুন্দর শুরু -> শক্তি বৃদ্ধি ও ওজন নিয়ন্ত্রণ -> নির্মল বাতাসে মন সতেজ হওয়া ও স্মৃতিশক্তি বৃদ্ধি -> হৃদরোগের ঝুঁকি কমানো।",
            "শেষ বাক্যে সুস্থ দেহ ও প্রফুল্ল মনের চাবিকাঠি হিসেবে সুন্দর উপসংহার টানো।",
        ],
        stepsEn=[
            "Write as ONE unified paragraph in Simple Present tense covering all eight provided points smoothly without repetition.",
        ],
        examinerTipBn="সব কটি প্রদত্ত পয়েন্ট ক্রমানুসারে ব্যবহার করলে Content-এ পূর্ণ নম্বর নিশ্চিত হয়।",
        examinerTipEn="Weave every single hint naturally in order inside one cohesive paragraph (~105 words).",
        repeatedYears=[2020, 2023, 2025],
    ))

    report_2025_en = (
        "Daring Armed Dacoity in Chinsurah; Valuables Worth Lakhs Looted\n"
        "By a Staff Reporter\n\n"
        "Chinsurah, February 15, 2025: A sensational armed dacoity took place at a residential house in Khadina More, "
        "Chinsurah, around 10:30 p.m. on Friday night, triggering panic across the locality. According to police sources, "
        "a gang of seven masked dacoits armed with pistols and sharp weapons broke into the residence of retired teacher "
        "Mr. Subir Ghosh. Holding the terrified family members at gunpoint and tying them up, the miscreants ransacked "
        "the almirahs and decamped with cash worth ₹2 lakh and gold ornaments valued at nearly ₹6 lakh within twenty minutes. "
        "Hearing the family's cries after the gang fled, neighbours rushed to rescue them and alerted the Chinsurah Police Station. "
        "Police arrived with sniffer dogs, examined CCTV footage, and launched an intensive search operation while stepping up "
        "night patrolling in the area."
    )
    qs.append(make_q(
        YEAR, "9", "9", "C", 10, "writing",
        "লিখন দক্ষতা — সংবাদপত্রের প্রতিবেদন (Newspaper Report)", "Writing Skills — Newspaper Report",
        "নিচের সংকেতগুলি ব্যবহার করে তোমার এলাকায় ঘটে যাওয়া একটি ডাকাতির ঘটনার ওপর সংবাদপত্রের প্রতিবেদন (প্রায় ১০০ শব্দের মধ্যে) লেখো:\n[Locality and place of occurrence — date and time — valuables looted — number of dacoits — impact — steps taken]",
        "Write a newspaper report (in about 100 words) on a dacoity in your area. You may use the following points:\n[Locality and place of occurrence — date and time — valuables looted — number of dacoits — impact — steps taken]",
        "বাংলা নির্দেশিকা ও কাঠামো (WBBSE Newspaper Report Format):\n"
        "• Headline: সংক্ষিপ্ত ও আকর্ষণীয় (Daring Armed Dacoity in Chinsurah; Valuables Worth Lakhs Looted)।\n"
        "• Byline: 'By a Staff Reporter'। Place & Date: 'Chinsurah, February 15, 2025:'।\n"
        "• প্রতিটি সংকেত স্পষ্টভাবে লিখবে: স্থান (Khadina More, Chinsurah), তারিখ ও সময় (10:30 p.m. on Friday night), ডাকাতদের সংখ্যা (seven masked dacoits), লুণ্ঠিত মূল্যবান সামগ্রী (cash & gold ornaments), এলাকায় আতঙ্কের প্রভাব (panic) এবং পুলিশের পদক্ষেপ (sniffer dogs, CCTV check, night patrolling)।\n\n"
        "আদর্শ ইংরেজি উত্তর (Model Newspaper Report):\n" + report_2025_en,
        report_2025_en,
        94, "Must-Do Board Classic",
        stepsBn=[
            "Headline + 'By a Staff Reporter' + Place ও Date দিয়ে প্রতিবেদন শুরু করো।",
            "প্রথম বাক্যেই ঘটনা, স্থান, সময় ও এলাকার আতঙ্কের কথা উল্লেখ করো।",
            "ডাকাতদের সংখ্যা (7 masked dacoits), অস্ত্র, লুট হওয়া নগদ টাকা ও সোনার গয়নার বিবরণ এবং পুলিশের তদন্ত ও রাত্রিকালীন টহলদারি বৃদ্ধির কথা দিয়ে শেষ করো।",
        ],
        stepsEn=[
            "Include Headline, 'By a Staff Reporter', and Dateline, followed by all six hints in crisp journalistic Past Tense.",
        ],
        examinerTipBn="সংবাদ প্রতিবেদনে কখনোই প্রথম পুরুষ ('I', 'our area') ব্যবহার করবে না; সর্বদা নিরপেক্ষ তৃতীয় পুরুষে (third person) বস্তুনিষ্ঠ ভাষায় লিখবে।",
        examinerTipEn="Maintain objective third-person journalistic tone throughout—never write 'in my area' or 'I saw' in a newspaper report.",
        repeatedYears=[2018, 2020, 2024, 2025],
    ))

    return make_paper(YEAR, qs)
