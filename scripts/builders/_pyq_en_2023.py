# -*- coding: utf-8 -*-
"""WBBSE Madhyamik 2023 English (Second Language) — Complete 90-Mark Solved Paper Builder."""

from _pyq_english_common import make_paper, make_q

YEAR = 2023

PROSE_PASSAGE_2023 = (
    "1. Read the passage carefully and answer the questions that follow:\n"
    "[From 'The Passing Away of Bapu' (Unit 3) — Nayantara Sehgal]\n\n"
    "Some days after the funeral, a special train took Gandhiji's ashes to Allahabad. "
    "The compartment was decked with flowers. People on the train sang \"bhajans\". "
    "People did not weep anymore for they could feel Gandhiji's presence amid the flowers and the songs. "
    "At every station sorrowful crowds filled the platform. Amid song and prayer the train reached Allahabad. "
    "The ashes were immersed in the Ganges where a huge crowd had gathered at the bank. Afterwards we all went back to Delhi.\n\n"
    "Back in Delhi, I felt at sea. I had not directly walked with Gandhiji, gone to prison at his call or made any sacrifice for my country. "
    "My sisters and I, and other young people like me, had been merely onlookers. But still I felt at sea. "
    "I felt I had grown up within a magic circle. With Bapu's passing away, I felt the magic circle had vanished, leaving me unprotected.\n\n"
    "With an effort I roused myself, I asked myself — had Bapu lived and died for nothing? "
    "How could I so easily lose courage when he was no longer there? My values were not so weak. "
    "Millions of people would have been ordinary folk but for Bapu. "
    "He brought them out of indifference and awakened them to one another's suffering. "
    "What if now Bapu is gone? We were still there, young, strong and proud to bear his banner before us."
)

POEM_PASSAGE_2023 = (
    "2. Read the poem and answer the questions that follow:\n"
    "[From 'Sea Fever' — John Masefield]\n\n"
    "I must go down to the seas again, to the lonely sea and the sky,\n"
    "And all I ask is a tall ship and a star to steer her by;\n"
    "And the wheel's kick and the wind's song and the white sail's shaking,\n"
    "And a grey mist on the sea's face, and a grey dawn breaking.\n\n"
    "I must go down to the seas again, for the call of the running tide\n"
    "Is a wild call and a clear call that may not be denied;\n"
    "And all I ask is a windy day with the white clouds flying,\n"
    "And the flung spray and the blown spume, and the sea-gull's crying.\n\n"
    "I must go down to the seas again, to the vagrant gypsy life,\n"
    "To the gull's way and the whale's way where the wind's like a whetted knife;\n"
    "And all I ask is a merry yarn from a laughing fellow-rover,\n"
    "And quiet sleep and a sweet dream when the long trick's over."
)

UNSEEN_PASSAGE_2023 = (
    "3. Read the following passage and answer the questions that follow:\n\n"
    "More than 3,500 hectares of mangrove plantation have been done in the Sunderbans by the forest department "
    "in order to protect the delta from soil erosion as well as storms and cyclones. "
    "Large swathes of mangroves had got damaged in the Sunderbans when cyclone Amphan struck. "
    "Other factors like cutting down forests to make way for pisciculture ponds and farming fields have also played a part in this.\n\n"
    "According to a senior officer of the forest department, many tens of thousands of migrant labourers had returned "
    "to the mangrove delta during the Covid-induced lockdown. Many of them took to an alternate livelihood. "
    "Some started farming and fishing in local ponds on a small scale and to make way for these, large swathes of mangroves "
    "had been cut down leaving the area exposed to the vagaries of storms as well as soil erosion. "
    "The department had roped in the help of joint forest management committees and local women to plant mangrove saplings. "
    "According to an estimate, by the end of 2022 around 17.5 lakh saplings will be planted.\n\n"
    "Milan Mondal, the divisional forest officer of South 24-Parganas, said their efforts were paying off as the villagers "
    "themselves have realised the importance of the mangrove cover after the Sunderbans was lashed with back to back cyclones, "
    "including Amphan and Yaas. In areas like Lothian Island, G Plot and Frasergunj, mangrove saplings have been planted on "
    "as many as 230 acres. The forest department has also managed to generate employment for more than 12,500 villagers.\n"
    "— Adapted from an article published in The Telegraph dated 25th July 2022"
)


def build_2023() -> dict:
    qs = []

    # =========================================================================
    # SECTION A — SEEN PROSE (Q1: 12 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "1a-a", "1A(a)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: After the funeral Gandhiji's ashes were taken to — (শেষকৃত্যের পর গান্ধীজির চিতাভস্ম কোথায় নিয়ে যাওয়া হয়েছিল?)",
        "Write the correct alternative to complete the sentence: After the funeral Gandhiji's ashes were taken to —",
        "(ii) Allahabad (এলাহাবাদ) — একটি বিশেষ ট্রেনে করে গান্ধীজির চিতাভস্ম এলাহাবাদে গঙ্গায় বিসর্জনের জন্য নিয়ে যাওয়া হয়েছিল।",
        "(ii) Allahabad",
        84, "High Priority",
        passage=PROSE_PASSAGE_2023,
        optionsBn=["(i) Delhi (দিল্লি)", "(ii) Allahabad (এলাহাবাদ)", "(iii) Kolkata (কলকাতা)", "(iv) Patna (পাটনা)"],
        optionsEn=["(i) Delhi", "(ii) Allahabad", "(iii) Kolkata", "(iv) Patna"],
        correctOptionIndex=1,
        stepsBn=["পাঠ্যাংশের প্রথম বাক্যেই স্পষ্ট লেখা আছে: 'Some days after the funeral, a special train took Gandhiji's ashes to Allahabad.'"],
        stepsEn=["The opening line explicitly states: 'Some days after the funeral, a special train took Gandhiji's ashes to Allahabad.'"],
        repeatedYears=[2018, 2023],
    ))

    qs.append(make_q(
        YEAR, "1a-b", "1A(b)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: People who were on the train with the ashes did not weep but — (চিতাভস্মবাহী ট্রেনের যাত্রীরা না কেঁদে কী করছিল?)",
        "Write the correct alternative to complete the sentence: People who were on the train with the ashes did not weep but —",
        "(iv) sang \"bhajans\" (ভজন গাইছিল) — তারা ফুল ও ভজনের মাঝে গান্ধীজির উপস্থিতি অনুভব করছিল।",
        "(iv) sang \"bhajans\"",
        82, "High Priority",
        optionsBn=["(i) offered prayer (প্রার্থনা করছিল)", "(ii) sang songs (সাধারণ গান গাইছিল)", "(iii) expressed sorrow (দুঃখ প্রকাশ করছিল)", "(iv) sang \"bhajans\" (ভজন গাইছিল)"],
        optionsEn=["(i) offered prayer", "(ii) sang songs", "(iii) expressed sorrow", "(iv) sang \"bhajans\""],
        correctOptionIndex=3,
        stepsBn=["অনুচ্ছেদে বলা হয়েছে: 'People on the train sang \"bhajans\". People did not weep anymore...' — তাই সাধারণ 'sang songs' নয়, নির্দিষ্ট উত্তর 'sang \"bhajans\"'।"],
        stepsEn=["The text specifically states: 'People on the train sang \"bhajans\". People did not weep anymore...'"],
        repeatedYears=[2018, 2023],
    ))

    qs.append(make_q(
        YEAR, "1a-c", "1A(c)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: \"Back in Delhi, I felt at sea\" — এই বাক্যে 'felt at sea' বলতে কী বোঝায়?",
        "Write the correct alternative to complete the sentence: \"Back in Delhi, I felt at sea\" — In this sentence 'felt at sea' means —",
        "(i) felt at a loss (দিশেহারা বা কিংকর্তব্যবিমূঢ় বোধ করা) — 'at sea' একটি ইংরেজি idiom, যার অর্থ bewildered বা at a loss।",
        "(i) felt at a loss",
        91, "Must-Do Board Classic",
        optionsBn=["(i) felt at a loss (দিশেহারা বোধ করা)", "(ii) visited the sea (সমুদ্র ভ্রমণ করা)", "(iii) felt very sad (খুব দুঃখিত হওয়া)", "(iv) felt very generous (খুব উদার বোধ করা)"],
        optionsEn=["(i) felt at a loss", "(ii) visited the sea", "(iii) felt very sad", "(iv) felt very generous"],
        correctOptionIndex=0,
        stepsBn=["'feel at sea' একটি প্রচলিত বাগধারা (idiom), যার অর্থ সম্পূর্ণ দিশেহারা বা অসহায় বোধ করা (at a loss / perplexed)। অনেকেই ভুল করে 'felt very sad' দাগিয়ে দেয়।"],
        stepsEn=["'At sea' is an idiom meaning perplexed, confused, or completely at a loss—not merely sad."],
        examinerTipBn="সতর্কতা: অনেক গাইড বইয়ে ভুল করে 'felt very sad' লেখা থাকে; কিন্তু 'at sea' idiom-এর আসল অর্থ 'at a loss' (দিশেহারা)।",
        examinerTipEn="Watch out: 'at sea' is a fixed idiom meaning 'at a loss' / perplexed, not simply 'very sad'.",
        repeatedYears=[2018, 2023],
    ))

    qs.append(make_q(
        YEAR, "1a-d", "1A(d)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Like many other young Indians, the narrator and her sister had been — (অন্যান্য তরুণ ভারতীয়দের মতো কথক ও তাঁর বোনেরা কেবল কী ছিলেন?)",
        "Write the correct alternative to complete the sentence: Like many other young Indians, the narrator and her sister had been —",
        "(iii) mere observers of Gandhiji's work (গান্ধীজির কাজের নিছক দর্শক) — পাঠ্যাংশে 'merely onlookers' বলা হয়েছে, যার সমার্থক 'mere observers'।",
        "(iii) mere observers of Gandhiji's work",
        83, "High Priority",
        optionsBn=["(i) Gandhiji's companions in prison (কারাগারে গান্ধীজির সঙ্গী)", "(ii) co-workers of Gandhiji (গান্ধীজির সহকর্মী)", "(iii) mere observers of Gandhiji's work (গান্ধীজির কাজের নিছক দর্শক)", "(iv) making sacrifices for Gandhiji (গান্ধীজির জন্য ত্যাগ স্বীকারকারী)"],
        optionsEn=["(i) Gandhiji's companions in prison", "(ii) co-workers of Gandhiji", "(iii) mere observers of Gandhiji's work", "(iv) making sacrifices for Gandhiji"],
        correctOptionIndex=2,
        stepsBn=["পাঠ্যাংশে আছে: 'My sisters and I, and other young people like me, had been merely onlookers.' 'Onlooker'-এর অর্থ observer (দর্শক)।"],
        stepsEn=["The text states they 'had been merely onlookers', which directly matches 'mere observers of Gandhiji's work'."],
        repeatedYears=[2018, 2023],
    ))

    qs.append(make_q(
        YEAR, "1a-e", "1A(e)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: After Gandhiji's death, the narrator wanted to — (গান্ধীজির প্রয়াণের পর কথক কী করতে চেয়েছিলেন?)",
        "Write the correct alternative to complete the sentence: After Gandhiji's death, the narrator wanted to —",
        "(ii) remain courageous (সাহসী থাকতে চেয়েছিলেন) — কথক নিজেকে প্রশ্ন করেছিলেন, 'How could I so easily lose courage when he was no longer there?'",
        "(ii) remain courageous",
        84, "High Priority",
        optionsBn=["(i) lose motivation (উৎসাহ হারাতে)", "(ii) remain courageous (সাহসী থাকতে)", "(iii) turn indifferent (উদাসীন হয়ে পড়তে)", "(iv) weaken values (মূল্যবোধ দুর্বল করতে)"],
        optionsEn=["(i) lose motivation", "(ii) remain courageous", "(iii) turn indifferent", "(iv) weaken values"],
        correctOptionIndex=1,
        stepsBn=["শেষ অনুচ্ছেদে কথক নিজেকে জাগিয়ে তুলে বলেন যে তিনি এত সহজে সাহস হারাতে পারেন না এবং তাঁরা তরুণ, দৃঢ় ও গর্বিতভাবে বাপুর পতাকা বহন করবেন।"],
        stepsEn=["The narrator rouses herself, refusing to lose courage and resolving to remain young, strong, and proud to bear Bapu's banner."],
        repeatedYears=[2018, 2023],
    ))

    qs.append(make_q(
        YEAR, "1b-i", "1B(i)", "A-Seen", 1, "fill",
        "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
        "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: At the time of immersion of Gandhiji's ashes ____________________.",
        "Complete the following sentence with information from the text: At the time of immersion of Gandhiji's ashes ____________________.",
        "a huge crowd had gathered at the bank of the Ganges. (গান্ধীজির চিতাভস্ম বিসর্জনের সময় গঙ্গার তীরে এক বিশাল জনসমাগম হয়েছিল।)",
        "a huge crowd had gathered at the bank of the Ganges.",
        80, "High Priority",
        stepsBn=["পাঠ্যাংশের বাক্য: 'The ashes were immersed in the Ganges where a huge crowd had gathered at the bank.' — বাক্যের প্রদত্ত অংশের সঙ্গে ব্যাকরণগত সামঞ্জস্য রেখে মূল অংশটি বসাতে হবে।"],
        stepsEn=["Match the stem smoothly with the passage fact: 'a huge crowd had gathered at the bank of the Ganges.'"],
        repeatedYears=[2018, 2023],
    ))

    qs.append(make_q(
        YEAR, "1b-ii", "1B(ii)", "A-Seen", 1, "fill",
        "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
        "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: When Gandhiji passed away, the magic ____________________.",
        "Complete the following sentence with information from the text: When Gandhiji passed away, the magic ____________________.",
        "circle had vanished, leaving the narrator unprotected. (গান্ধীজি প্রয়াত হলে সেই জাদুবলয়টি মিলিয়ে গিয়েছিল, যা কথককে অরক্ষিত করে রেখেছিল।)",
        "circle had vanished, leaving the narrator unprotected.",
        85, "High Priority",
        stepsBn=["পাঠ্যাংশের 'leaving me unprotected'-কে তৃতীয় পুরুষে (third person) পরিবর্তন করে 'leaving the narrator unprotected' লিখলে পূর্ণ নম্বর নিশ্চিত হয়।"],
        stepsEn=["Convert first-person 'me' from the passage into third-person 'the narrator' so the completed sentence is grammatically sound."],
        examinerTipBn="উত্তম পুরুষের ('I/me/we') বাক্য সম্পূর্ণ করার সময় বোর্ডের পরীক্ষকেরা তৃতীয় পুরুষে ('the narrator/she/they') পরিবর্তন করার ওপর গুরুত্ব দেন।",
        examinerTipEn="Always shift first-person pronouns ('me') to third-person ('the narrator' / 'her') when the prompt is framed in third person.",
        repeatedYears=[2018, 2023],
    ))

    qs.append(make_q(
        YEAR, "1b-iii", "1B(iii)", "A-Seen", 1, "fill",
        "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
        "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: Even if Bapu was gone ____________________.",
        "Complete the following sentence with information from the text: Even if Bapu was gone ____________________.",
        "the narrator and other young people were still there, young, strong and proud to bear his banner before them. (বাপু চলে গেলেও কথক ও অন্যান্য তরুণ-তরুণীরা তখনও ছিলেন — তরুণ, দৃঢ় ও তাঁর পতাকা বহন করতে গর্বিত।)",
        "the narrator and other young people were still there, young, strong and proud to bear his banner before them.",
        83, "High Priority",
        stepsBn=["পাঠ্যাংশের শেষ বাক্য 'We were still there, young, strong and proud to bear his banner before us.' থেকে 'We/us'-কে 'the narrator and other young people / them' (অথবা 'they / them')-এ রূপান্তর করে লিখতে হবে।"],
        stepsEn=["Adapt the closing line ('We were still there, young, strong and proud to bear his banner before us') into third person to fit the stem."],
        repeatedYears=[2018, 2023],
    ))

    qs.append(make_q(
        YEAR, "1c-i", "1C(i)", "A-Seen", 2, "comprehension",
        "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
        "পাঠ্যাংশ থেকে তথ্য নিয়ে তালিকা (Statement / Reason) সম্পূর্ণ করো:\nStatement (বিবৃতি): People stopped weeping for Gandhiji.\nReason (কারণ): [শূন্যস্থান পূরণ করো]",
        "Fill in the chart with information from the text:\nStatement: People stopped weeping for Gandhiji.\nReason: ____________________",
        "Reason: They could feel Gandhiji's presence amid the flowers and the songs. (কারণ তারা ফুল ও ভজনের মাঝে গান্ধীজির উপস্থিতি অনুভব করতে পারছিল।)",
        "Reason: They could feel Gandhiji's presence amid the flowers and the songs.",
        88, "Must-Do Board Classic",
        stepsBn=["পাঠ্যাংশে স্পষ্ট কারণ দেওয়া আছে: 'People did not weep anymore for they could feel Gandhiji's presence amid the flowers and the songs.' এখানে 'for' শব্দের অর্থ 'কারণ' (because)।"],
        stepsEn=["In the passage, 'for' introduces the exact reason: 'People did not weep anymore for they could feel Gandhiji's presence amid the flowers and the songs.'"],
        examinerTipBn="Cause-Effect বা Statement-Reason চার্টে 'because/for' লেখার দরকার নেই; সরাসরি মূল কারণ বা বিবৃতিটি পূর্ণ বাক্যে লেখো।",
        examinerTipEn="In Statement/Reason charts, write the exact factual clause directly without awkward trailing fragments.",
        repeatedYears=[2018, 2023],
        tableData={
            "headers": ["Statement", "Reason"],
            "rows": [
                ["People stopped weeping for Gandhiji.", "They could feel Gandhiji's presence amid the flowers and the songs."],
            ],
            "caption": "Q1C(i) Statement–Reason Chart (2 Marks)",
        },
    ))

    qs.append(make_q(
        YEAR, "1c-ii", "1C(ii)", "A-Seen", 2, "comprehension",
        "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
        "পাঠ্যাংশ থেকে তথ্য নিয়ে তালিকা (Statement / Reason) সম্পূর্ণ করো:\nStatement (বিবৃতি): [শূন্যস্থান পূরণ করো]\nReason (কারণ): Gandhiji brought ordinary folk out of indifference.",
        "Fill in the chart with information from the text:\nStatement: ____________________\nReason: Gandhiji brought ordinary folk out of indifference.",
        "Statement: Millions of people would have been ordinary folk but for Bapu. (বাপু না থাকলে লক্ষ লক্ষ মানুষ কেবল সাধারণ মানুষই থেকে যেত।)",
        "Statement: Millions of people would have been ordinary folk but for Bapu.",
        88, "Must-Do Board Classic",
        stepsBn=["পাঠ্যাংশের তৃতীয় অনুচ্ছেদে আছে: 'Millions of people would have been ordinary folk but for Bapu. He brought them out of indifference and awakened them to one another's suffering.' প্রদত্ত Reason-টির সরাসরি Statement হলো এই বাক্যটি।"],
        stepsEn=["The text links these two consecutive ideas: 'Millions of people would have been ordinary folk but for Bapu.' followed by the reason 'He brought them out of indifference...'"],
        repeatedYears=[2018, 2023],
        tableData={
            "headers": ["Statement", "Reason"],
            "rows": [
                ["Millions of people would have been ordinary folk but for Bapu.", "Gandhiji brought ordinary folk out of indifference."],
            ],
            "caption": "Q1C(ii) Statement–Reason Chart (2 Marks)",
        },
    ))

    # =========================================================================
    # SECTION A — SEEN POEM (Q2: 8 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "2a-a", "2A(a)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
        "সঠিক উত্তরটি বেছে নাও: The colour associated with the mist and dawn in the poem is — (কবিতায় কুয়াশা ও ভোরের সঙ্গে কোন রঙের উল্লেখ রয়েছে?)",
        "Tick the right answer: The colour associated with the mist and dawn in the poem is —",
        "(iii) grey (ধূসর) — প্রথম স্তবকের শেষ লাইনে আছে: 'And a grey mist on the sea's face, and a grey dawn breaking.'",
        "(iii) grey",
        85, "High Priority",
        passage=POEM_PASSAGE_2023,
        optionsBn=["(i) white (সাদা)", "(ii) blue (নীল)", "(iii) grey (ধূসর)", "(iv) black (কালো)"],
        optionsEn=["(i) white", "(ii) blue", "(iii) grey", "(iv) black"],
        correctOptionIndex=2,
        stepsBn=["কবিতার চতুর্থ লাইনে 'grey mist' এবং 'grey dawn'—দুই ক্ষেত্রেই 'grey' (ধূসর) রঙের উল্লেখ আছে।"],
        stepsEn=["Line 4 directly states: 'And a grey mist on the sea's face, and a grey dawn breaking.'"],
        repeatedYears=[2018, 2023, 2025],
    ))

    qs.append(make_q(
        YEAR, "2a-b", "2A(b)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
        "সঠিক উত্তরটি বেছে নাও: The call that the poet cannot deny, is the call of the — (কবি যে ডাক অস্বীকার করতে পারেন না, তা কিসের ডাক?)",
        "Tick the right answer: The call that the poet cannot deny, is the call of the —",
        "(ii) running tides (প্রবহমান জোয়ারের) — দ্বিতীয় স্তবকে আছে: 'for the call of the running tide / Is a wild call and a clear call that may not be denied'.",
        "(ii) running tides",
        87, "High Priority",
        optionsBn=["(i) white clouds (সাদা মেঘ)", "(ii) running tides (প্রবহমান জোয়ার)", "(iii) lonely sea (নির্জন সমুদ্র)", "(iv) grey mist (ধূসর কুয়াশা)"],
        optionsEn=["(i) white clouds", "(ii) running tides", "(iii) lonely sea", "(iv) grey mist"],
        correctOptionIndex=1,
        stepsBn=["দ্বিতীয় স্তবকের প্রথম ও দ্বিতীয় লাইন অনুযায়ী প্রবহমান জোয়ারের ('running tide') বন্য ও স্পষ্ট ডাক কবি কিছুতেই উপেক্ষা করতে পারেন না।"],
        stepsEn=["Stanza 2 lines 1–2 state that 'the call of the running tide / Is a wild call and a clear call that may not be denied.'"],
        repeatedYears=[2018, 2023, 2025],
    ))

    qs.append(make_q(
        YEAR, "2a-c", "2A(c)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
        "সঠিক উত্তরটি বেছে নাও: \"The vagrant gypsy life\" in the third stanza of the poem actually refers to the wandering life of a — (তৃতীয় স্তবকের 'ভবঘুরে যাযাবর জীবন' আসলে কার ভ্রমণশীল জীবনকে নির্দেশ করে?)",
        "Tick the right answer: \"The vagrant gypsy life\" in the third stanza of the poem actually refers to the wandering life of a —",
        "(iv) sailor (নাবিকের) — কবি এখানে যাযাবর জীবনের উপমার মাধ্যমে এক নাবিকের মুক্ত, ভ্রমণশীল সমুদ্রজীবনকে বুঝিয়েছেন।",
        "(iv) sailor",
        90, "Must-Do Board Classic",
        optionsBn=["(i) vagabond (ভবঘুরে)", "(ii) warrior (যোদ্ধা)", "(iii) gypsy (যাযাবর)", "(iv) sailor (নাবিক)"],
        optionsEn=["(i) vagabond", "(ii) warrior", "(iii) gypsy", "(iv) sailor"],
        correctOptionIndex=3,
        stepsBn=["এখানে 'gypsy' শব্দটি আক্ষরিক অর্থে নয়, রূপক (metaphor) হিসেবে ব্যবহৃত হয়েছে — নাবিক (sailor) যেমন এক সমুদ্র থেকে অন্য সমুদ্রে ঘুরে বেড়ায়, সেই জীবনকেই বোঝানো হয়েছে।"],
        stepsEn=["The phrase is a metaphor comparing the restless, free, wandering life of a sailor/mariner to that of a gypsy."],
        repeatedYears=[2018, 2023, 2025],
    ))

    qs.append(make_q(
        YEAR, "2a-d", "2A(d)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
        "সঠিক উত্তরটি বেছে নাও: The intensity of the poet's desire to go on a voyage is expressed by — (সমুদ্রযাত্রায় যাওয়ার ব্যাপারে কবির তীব্র আকাঙ্ক্ষা কীভাবে প্রকাশিত হয়েছে?)",
        "Tick the right answer: The intensity of the poet's desire to go on a voyage is expressed by —",
        "(i) repeating the same phrase \"I must go down...\" (প্রতিটি স্তবকের শুরুতে 'I must go down...' বাক্যাংশটির পুনরাবৃত্তির মাধ্যমে।)",
        "(i) repeating the same phrase \"I must go down...\"",
        88, "Must-Do Board Classic",
        optionsBn=[
            "(i) repeating the same phrase \"I must go down...\" ('I must go down...' বাক্যাংশটির পুনরাবৃত্তি করে)",
            "(ii) describing the sea voyage in details (সমুদ্রযাত্রার বিস্তারিত বিবরণ দিয়ে)",
            "(iii) comparing the voyager's life with gypsies (নাবিকের জীবনকে যাযাবরদের সঙ্গে তুলনা করে)",
            "(iv) referring to the running tide and flying clouds (জোয়ার ও উড়ন্ত মেঘের উল্লেখ করে)",
        ],
        optionsEn=[
            "(i) repeating the same phrase \"I must go down...\"",
            "(ii) describing the sea voyage in details",
            "(iii) comparing the voyager's life with gypsies",
            "(iv) referring to the running tide and flying clouds",
        ],
        correctOptionIndex=0,
        stepsBn=["তিনটি স্তবকেরই শুরুতে 'I must go down to the seas again' (refrain/পুনরাবৃত্তি) ব্যবহার করে কবি তাঁর অদম্য সমুদ্রযাত্রার আকাঙ্ক্ষা প্রকাশ করেছেন।"],
        stepsEn=["The refrain 'I must go down to the seas again' opens every stanza, emphasizing the irresistible urgency of the poet's longing."],
        repeatedYears=[2018, 2023, 2025],
    ))

    qs.append(make_q(
        YEAR, "2b-i", "2B(i)", "A-Seen", 2, "short",
        "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
        "প্রশ্নটির উত্তর দাও: Which word in the poem tells you that this is not going to be the first voyage of the poet? Why does the poet ask for a star? (কবিতার কোন শব্দ থেকে বোঝা যায় এটি কবির প্রথম সমুদ্রযাত্রা নয়? কবি একটি তারা কেন চেয়েছেন?)",
        "Answer the following question: Which word in the poem tells you that this is not going to be the first voyage of the poet? Why does the poet ask for a star?",
        "ইংরেজি উত্তর: The word \"again\" (in the repeated line \"I must go down to the seas again\") tells us that this is not going to be the poet's first voyage. The poet asks for a star to steer (guide) his tall ship across the sea.\n\nবাংলা ব্যাখ্যা: কবিতার 'again' (আবার) শব্দটি প্রমাণ করে কবি আগেও সমুদ্রযাত্রা করেছেন। আর কবি একটি নক্ষত্র (star) চেয়েছেন তাঁর জাহাজটির দিকনির্দেশ বা পরিচালনা (steer) করার জন্য।",
        "The word \"again\" (in the repeated line \"I must go down to the seas again\") tells us that this is not going to be the poet's first voyage. The poet asks for a star to steer (guide) his tall ship across the sea.",
        94, "Must-Do Board Classic",
        stepsBn=["অংশ ১ (১ নম্বর): 'again' শব্দটি স্পষ্টভাবে উদ্ধৃত করো।", "অংশ ২ (১ নম্বর): কবিতার দ্বিতীয় লাইন 'a star to steer her by' অনুসারে 'to steer/guide his ship' লেখো।"],
        stepsEn=["Part 1 (1 mark): Quote the exact word 'again' from 'I must go down to the seas again'.", "Part 2 (1 mark): State that he needs the star to steer/guide his tall ship."],
        examinerTipBn="দুই অংশের প্রশ্নে (১+১=২) উভয় অংশের উত্তর স্পষ্টভাবে আলাদা বাক্যে লিখলে পুরো ২ নম্বর নিশ্চিত হয়।",
        examinerTipEn="This 2-mark question has two 1-mark parts; answer both crisply in separate sentences.",
        repeatedYears=[2018, 2023, 2025],
    ))

    qs.append(make_q(
        YEAR, "2b-ii", "2B(ii)", "A-Seen", 2, "short",
        "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
        "প্রশ্নটির উত্তর দাও: What does the poet ask for at the end of his journey? (কবি তাঁর যাত্রার শেষে কী চান?)",
        "Answer the following question: What does the poet ask for at the end of his journey?",
        "ইংরেজি উত্তর: At the end of his journey (\"when the long trick's over\"), the poet asks for a quiet sleep and a sweet dream.\n\nবাংলা ব্যাখ্যা: দীর্ঘ সমুদ্রযাত্রা (এবং রূপক অর্থে জীবনযাত্রা) শেষে কবি শান্ত ঘুম (quiet sleep) এবং একটি মধুর স্বপ্ন (a sweet dream) কামনা করেছেন।",
        "At the end of his journey (\"when the long trick's over\"), the poet asks for a quiet sleep and a sweet dream.",
        96, "Must-Do Board Classic",
        stepsBn=["কবিতার একদম শেষ লাইন: 'And quiet sleep and a sweet dream when the long trick's over.' (এখানে 'long trick' অর্থ দীর্ঘ সমুদ্রযাত্রা বা নাবিকের দায়িত্বকাল)।"],
        stepsEn=["The closing line states: 'And quiet sleep and a sweet dream when the long trick's over.' ('long trick' means the long voyage/duty at the helm)."],
        examinerTipBn="এই প্রশ্নটি ২০২৩ এবং ২০২৫—দুই বছরই প্রায় হুবহু এসেছে! 'quiet sleep' (বানান সতর্কতা: quite নয়, quiet!) ও 'a sweet dream' অবশ্যই উল্লেখ করবে।",
        examinerTipEn="Repeated almost verbatim in 2023 and 2025! Check the spelling of 'quiet' (not 'quite').",
        repeatedYears=[2018, 2023, 2025],
    ))

    # =========================================================================
    # SECTION A — UNSEEN PASSAGE (Q3: 20 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "3a-i", "3A(i)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — সুন্দরবনে ম্যানগ্রোভ রোপণ", "Unseen Passage — Sunderbans Mangrove Plantation",
        "সঠিক উত্তরটি বেছে নাও: An initiative for mangrove plantation has taken place in the Sunderbans by the — (সুন্দরবনে ম্যানগ্রোভ বৃক্ষরোপণের উদ্যোগটি কোন দপ্তর নিয়েছে?)",
        "Tick the right answer: An initiative for mangrove plantation has taken place in the Sunderbans by the —",
        "(b) forest department (বন দপ্তর)",
        "(b) forest department",
        78, "Important",
        passage=UNSEEN_PASSAGE_2023,
        optionsBn=["(a) irrigation department (সেচ দপ্তর)", "(b) forest department (বন দপ্তর)", "(c) agriculture department (কৃষি দপ্তর)", "(d) pisciculture department (মৎস্যচাষ দপ্তর)"],
        optionsEn=["(a) irrigation department", "(b) forest department", "(c) agriculture department", "(d) pisciculture department"],
        correctOptionIndex=1,
        stepsBn=["অনুচ্ছেদের প্রথম বাক্যেই আছে: '...mangrove plantation have been done in the Sunderbans by the forest department...'"],
        stepsEn=["Sentence 1 states the mangrove plantation was done 'by the forest department'."],
    ))

    qs.append(make_q(
        YEAR, "3a-ii", "3A(ii)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — সুন্দরবনে ম্যানগ্রোভ রোপণ", "Unseen Passage — Sunderbans Mangrove Plantation",
        "সঠিক উত্তরটি বেছে নাও: Mangrove plantation initiative aimed at protecting Sunderbans from storms and — (ম্যানগ্রোভ রোপণের লক্ষ্য হলো সুন্দরবনকে ঝড় এবং আর কিসের হাত থেকে রক্ষা করা?)",
        "Tick the right answer: Mangrove plantation initiative aimed at protecting Sunderbans from storms and —",
        "(d) soil erosion (মৃত্তিকা ক্ষয়)",
        "(d) soil erosion",
        78, "Important",
        optionsBn=["(a) human greed (মানুষের লোভ)", "(b) Amphan (আমফান)", "(c) pisciculture ponds (মৎস্যচাষের পুকুর)", "(d) soil erosion (মৃত্তিকা ক্ষয়)"],
        optionsEn=["(a) human greed", "(b) Amphan", "(c) pisciculture ponds", "(d) soil erosion"],
        correctOptionIndex=3,
        stepsBn=["প্রথম বাক্যে বলা আছে: 'in order to protect the delta from soil erosion as well as storms and cyclones.'"],
        stepsEn=["The passage states the plantation aims 'to protect the delta from soil erosion as well as storms and cyclones.'"],
    ))

    qs.append(make_q(
        YEAR, "3a-iii", "3A(iii)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — সুন্দরবনে ম্যানগ্রোভ রোপণ", "Unseen Passage — Sunderbans Mangrove Plantation",
        "সঠিক উত্তরটি বেছে নাও: The area covered with mangrove under this initiative measures less than — (এই উদ্যোগের আওতায় ম্যানগ্রোভ আচ্ছাদিত এলাকার পরিমাণ কত হেক্টরের কম?)",
        "Tick the right answer: The area covered with mangrove under this initiative measures less than —",
        "(a) 4000 hectares (৪০০০ হেক্টর) — যেহেতু অনুচ্ছেদে 'More than 3,500 hectares' বলা হয়েছে, তাই যুক্তিগতভাবে তা ৪০০০ হেক্টরের কম।",
        "(a) 4000 hectares",
        85, "High Priority",
        optionsBn=["(a) 4000 hectares (৪০০০ হেক্টর)", "(b) 3000 hectares (৩০০০ হেক্টর)", "(c) 2000 hectares (২০০০ হেক্টর)", "(d) 2500 hectares (২৫০০ হেক্টর)"],
        optionsEn=["(a) 4000 hectares", "(b) 3000 hectares", "(c) 2000 hectares", "(d) 2500 hectares"],
        correctOptionIndex=0,
        stepsBn=["৩,৫০০ হেক্টরের বেশি এলাকা মানে তা অবশ্যই ৩০০০, ২৫০০ বা ২০০০ হেক্টরের কম হতে পারে না; একমাত্র যুক্তিসঙ্গত বিকল্প হলো ৪০০০ হেক্টরের কম।"],
        stepsEn=["'More than 3,500 hectares' cannot be less than 3000, 2500, or 2000; therefore, it logically measures less than 4000 hectares."],
        examinerTipBn="মাধ্যমিকের অপঠিত MCQ-তে প্রায়ই সংখ্যা নিয়ে এই ধরনের যুক্তিভিত্তিক (more than / less than / about) প্রশ্ন আসে।",
        examinerTipEn="WBBSE unseen MCQs frequently test numerical inference (e.g., 'more than 3,500' -> 'less than 4,000').",
    ))

    qs.append(make_q(
        YEAR, "3a-iv", "3A(iv)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — সুন্দরবনে ম্যানগ্রোভ রোপণ", "Unseen Passage — Sunderbans Mangrove Plantation",
        "সঠিক উত্তরটি বেছে নাও: The number of cyclones named in this passage is — (এই অনুচ্ছেদে মোট কয়টি ঘূর্ণিঝড়ের নাম উল্লেখ আছে?)",
        "Tick the right answer: The number of cyclones named in this passage is —",
        "(c) two (দুটি) — আমফান (Amphan) ও ইয়াস (Yaas)।",
        "(c) two",
        79, "Important",
        optionsBn=["(a) three (তিনটি)", "(b) one (একটি)", "(c) two (দুটি)", "(d) many (অনেকগুলি)"],
        optionsEn=["(a) three", "(b) one", "(c) two", "(d) many"],
        correctOptionIndex=2,
        stepsBn=["অনুচ্ছেদে দুটি ঘূর্ণিঝড়ের নাম রয়েছে: প্রথম ও তৃতীয় অনুচ্ছেদে 'Amphan' এবং তৃতীয় অনুচ্ছেদে 'Yaas'।"],
        stepsEn=["Exactly two cyclones are named in the passage: Amphan and Yaas."],
    ))

    qs.append(make_q(
        YEAR, "3a-v", "3A(v)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — সুন্দরবনে ম্যানগ্রোভ রোপণ", "Unseen Passage — Sunderbans Mangrove Plantation",
        "সঠিক উত্তরটি বেছে নাও: The collaborators helping forest department in this initiative are — (এই উদ্যোগে বন দপ্তরকে কারা সাহায্য করছে?)",
        "Tick the right answer: The collaborators helping forest department in this initiative are —",
        "(b) forest management committees and local women (বন ব্যবস্থাপনা কমিটি ও স্থানীয় মহিলারা)।",
        "(b) forest management committees and local women",
        89, "Must-Do Board Classic",
        optionsBn=[
            "(a) local farmers and local women (স্থানীয় কৃষক ও স্থানীয় মহিলারা)",
            "(b) forest management committees and local women (বন ব্যবস্থাপনা কমিটি ও স্থানীয় মহিলারা)",
            "(c) local farmers and local fishermen (স্থানীয় কৃষক ও স্থানীয় মৎস্যজীবীরা)",
            "(d) all the villagers and forest management committees (সকল গ্রামবাসী ও বন ব্যবস্থাপনা কমিটি)",
        ],
        optionsEn=[
            "(a) local farmers and local women",
            "(b) forest management committees and local women",
            "(c) local farmers and local fishermen",
            "(d) all the villagers and forest management committees",
        ],
        correctOptionIndex=1,
        stepsBn=["দ্বিতীয় অনুচ্ছেদে স্পষ্ট লেখা আছে: 'The department had roped in the help of joint forest management committees and local women to plant mangrove saplings.'"],
        stepsEn=["Paragraph 2 explicitly states: 'The department had roped in the help of joint forest management committees and local women to plant mangrove saplings.'"],
        examinerTipBn="সতর্কতা: অনুচ্ছেদে 'all the villagers' বলা হয়নি; নির্দিষ্ট করে 'joint forest management committees and local women' বলা হয়েছে।",
        examinerTipEn="Read carefully: the passage names 'joint forest management committees and local women', not 'all the villagers'.",
    ))

    qs.append(make_q(
        YEAR, "3a-vi", "3A(vi)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — সুন্দরবনে ম্যানগ্রোভ রোপণ", "Unseen Passage — Sunderbans Mangrove Plantation",
        "সঠিক উত্তরটি বেছে নাও: An appropriate title for the passage would be — (অনুচ্ছেদটির উপযুক্ত শিরোনাম কী হতে পারে?)",
        "Tick the right answer: An appropriate title for the passage would be —",
        "(c) Planting mangroves to protect the Sunderbans (সুন্দরবনকে রক্ষার জন্য ম্যানগ্রোভ রোপণ)।",
        "(c) Planting mangroves to protect the Sunderbans",
        86, "High Priority",
        optionsBn=[
            "(a) An endeavour to protect mangroves (ম্যানগ্রোভ রক্ষার প্রচেষ্টা)",
            "(b) A bid to protect mangroves in Sunderbans (সুন্দরবনে ম্যানগ্রোভ রক্ষার চেষ্টা)",
            "(c) Planting mangroves to protect the Sunderbans (সুন্দরবন রক্ষায় ম্যানগ্রোভ রোপণ)",
            "(d) Plantation of mangroves for protection of life (জীবন রক্ষায় ম্যানগ্রোভ রোপণ)",
        ],
        optionsEn=[
            "(a) An endeavour to protect mangroves",
            "(b) A bid to protect mangroves in Sunderbans",
            "(c) Planting mangroves to protect the Sunderbans",
            "(d) Plantation of mangroves for protection of life",
        ],
        correctOptionIndex=2,
        stepsBn=["পুরো অনুচ্ছেদের মূল বিষয়বস্তু হলো সুন্দরবন বদ্বীপকে ঘূর্ণিঝড় ও ভূমিক্ষয় থেকে বাঁচাতে ব্যাপক ম্যানগ্রোভ রোপণ; তাই (c) সবচেয়ে যথার্থ শিরোনাম।"],
        stepsEn=["The passage centers on planting mangroves across the Sunderbans delta to shield it from cyclones and soil erosion, making (c) the exact fit."],
    ))

    qs.append(make_q(
        YEAR, "3b-i", "3B(i)", "A-Unseen", 2, "tf",
        "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nCyclone Amphan damaged large areas of mangroves in the Sunderbans. (ঘূর্ণিঝড় আমফান সুন্দরবনের বিস্তীর্ণ ম্যানগ্রোভ অরণ্যের ক্ষতি করেছিল।)",
        "State whether the statement is 'True' (T) or 'False' (F) and quote a supporting sentence/phrase from the passage:\nCyclone Amphan damaged large areas of mangroves in the Sunderbans.",
        "উত্তর: T (সত্য)\nSupporting Statement: \"Large swathes of mangroves had got damaged in the Sunderbans when cyclone Amphan struck.\"\n\nবাংলা ব্যাখ্যা: 'large swathes' অর্থ বিস্তীর্ণ অঞ্চল — ঘূর্ণিঝড় আমফানের আঘাতে সুন্দরবনের বিস্তীর্ণ ম্যানগ্রোভ ক্ষতিগ্রস্ত হয়েছিল।",
        "T (True)\nSupporting Statement: \"Large swathes of mangroves had got damaged in the Sunderbans when cyclone Amphan struck.\"",
        84, "High Priority",
        stepsBn=["বিবৃতি যাচাই: 'large areas' = 'large swathes', তাই এটি True (T) (১ নম্বর)।", "সহায়ক বাক্য: অনুচ্ছেদ থেকে হুবহু বাক্যটি উদ্ধৃত করো (১ নম্বর)।"],
        stepsEn=["Verify: 'large areas' directly paraphrases 'large swathes' -> True (1 mark).", "Quote the exact sentence from paragraph 1 verbatim (1 mark)."],
    ))

    qs.append(make_q(
        YEAR, "3b-ii", "3B(ii)", "A-Unseen", 2, "tf",
        "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nCyclones are the only cause of the damage of the mangroves in the Sunderbans. (সুন্দরবনের ম্যানগ্রোভ ধ্বংসের একমাত্র কারণ হলো ঘূর্ণিঝড়।)",
        "State whether the statement is 'True' (T) or 'False' (F) and quote a supporting sentence/phrase from the passage:\nCyclones are the only cause of the damage of the mangroves in the Sunderbans.",
        "উত্তর: F (মিথ্যা)\nSupporting Statement: \"Other factors like cutting down forests to make way for pisciculture ponds and farming fields have also played a part in this.\"\n\nবাংলা ব্যাখ্যা: বিবৃতিতে 'only cause' (একমাত্র কারণ) বলা হয়েছে, যা ভুল; মাছের ভেড়ি ও চাষের জমির জন্য গাছ কাটাও এর অন্যতম কারণ।",
        "F (False)\nSupporting Statement: \"Other factors like cutting down forests to make way for pisciculture ponds and farming fields have also played a part in this.\"",
        89, "Must-Do Board Classic",
        stepsBn=["'only' শব্দের প্রতি সতর্ক থাকো! অনুচ্ছেদে অন্যান্য কারণের ('Other factors...') কথা বলা হয়েছে, তাই বিবৃতিটি False (F)।"],
        stepsEn=["Watch for absolute words like 'only'. Because cutting down forests for ponds and farms also damaged mangroves, the statement is False (F)."],
        examinerTipBn="T/F প্রশ্নে 'only', 'never', 'always', 'no' শব্দগুলি প্রায়ই বিবৃতিটিকে False করে তোলে—মনোযোগ দিয়ে যাচাই করো।",
        examinerTipEn="Extreme qualifiers like 'only' in True/False statements are frequent WBBSE traps; always verify against the text.",
    ))

    qs.append(make_q(
        YEAR, "3b-iii", "3B(iii)", "A-Unseen", 2, "tf",
        "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nPlanting mangrove saplings has generated employment for many villagers. (ম্যানগ্রোভ চারা রোপণের ফলে বহু গ্রামবাসীর কর্মসংস্থান সৃষ্টি হয়েছে।)",
        "State whether the statement is 'True' (T) or 'False' (F) and quote a supporting sentence/phrase from the passage:\nPlanting mangrove saplings has generated employment for many villagers.",
        "উত্তর: T (সত্য)\nSupporting Statement: \"The forest department has also managed to generate employment for more than 12,500 villagers.\"\n\nবাংলা ব্যাখ্যা: ১২,৫০০-র বেশি গ্রামবাসীর কর্মসংস্থান হয়েছে বলে শেষ বাক্যে উল্লেখ আছে।",
        "T (True)\nSupporting Statement: \"The forest department has also managed to generate employment for more than 12,500 villagers.\"",
        82, "High Priority",
        stepsBn=["শেষ অনুচ্ছেদের শেষ বাক্য অনুযায়ী ১২,৫০০-র বেশি গ্রামবাসীর কর্মসংস্থান হয়েছে, যা 'many villagers'-এর সাথে মিলে যায় -> True (T)।"],
        stepsEn=["The final sentence confirms employment for 'more than 12,500 villagers', proving the statement True (T)."],
    ))

    qs.append(make_q(
        YEAR, "3c-i", "3C(i)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: How many migrant labourers returned to the Sunderbans during Covid-induced lockdown and what alternative livelihood did they take in? (কোভিড লকডাউনের সময় কতজন পরিযায়ী শ্রমিক সুন্দরবনে ফিরে এসেছিল এবং তারা কী বিকল্প জীবিকা গ্রহণ করেছিল?)",
        "Answer the following question: How many migrant labourers returned to the Sunderbans during Covid-induced lockdown and what alternative livelihood did they take in?",
        "ইংরেজি উত্তর: Many tens of thousands of migrant labourers returned to the Sunderbans during the Covid-induced lockdown. As an alternative livelihood, some of them started farming and fishing in local ponds on a small scale.\n\nবাংলা ব্যাখ্যা: কোভিড লকডাউনের সময় কয়েক দশ হাজার (many tens of thousands) পরিযায়ী শ্রমিক সুন্দরবনে ফিরে এসেছিল এবং বিকল্প জীবিকা হিসেবে তাদের অনেকে ছোট পরিসরে চাষাবাদ ও স্থানীয় পুকুরে মাছ চাষ শুরু করেছিল।",
        "Many tens of thousands of migrant labourers returned to the Sunderbans during the Covid-induced lockdown. As an alternative livelihood, some of them started farming and fishing in local ponds on a small scale.",
        85, "High Priority",
        stepsBn=["প্রথম অংশ (১ নম্বর): অনুচ্ছেদের নির্দিষ্ট সংখ্যাবাচক শব্দগুচ্ছ 'Many tens of thousands' ব্যবহার করো।", "দ্বিতীয় অংশ (১ নম্বর): 'farming and fishing in local ponds on a small scale' উল্লেখ করো।"],
        stepsEn=["Part 1 (1 mark): Use the exact quantifier from the text: 'Many tens of thousands'.", "Part 2 (1 mark): Mention 'farming and fishing in local ponds on a small scale'."],
    ))

    qs.append(make_q(
        YEAR, "3c-ii", "3C(ii)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: What were the impacts of migrant labourers' alternative livelihood on Sunderbans' nature? (পরিযায়ী শ্রমিকদের বিকল্প জীবিকার ফলে সুন্দরবনের প্রকৃতির ওপর কী প্রভাব পড়েছিল?)",
        "Answer the following question: What were the impacts of migrant labourers' alternative livelihood on Sunderbans' nature?",
        "ইংরেজি উত্তর: To make way for their small-scale farming fields and local fishing ponds, large swathes of mangroves were cut down, leaving the Sunderbans exposed to the vagaries of storms as well as soil erosion.\n\nবাংলা ব্যাখ্যা: ছোট আকারের চাষের জমি ও মাছের পুকুর তৈরির জন্য বিস্তীর্ণ ম্যানগ্রোভ কেটে ফেলা হয়েছিল, যার ফলে এলাকাটি ঝড়ের তাণ্ডব ও ভূমিক্ষয়ের মুখে অরক্ষিত হয়ে পড়ে।",
        "To make way for their small-scale farming fields and local fishing ponds, large swathes of mangroves were cut down, leaving the Sunderbans exposed to the vagaries of storms as well as soil erosion.",
        84, "High Priority",
        stepsBn=["দ্বিতীয় অনুচ্ছেদ থেকে দুটি মূল প্রভাব লেখো: (১) বিস্তীর্ণ ম্যানগ্রোভ কেটে ফেলা, এবং (২) অঞ্চলটি ঝড় ও ভূমিক্ষয়ের সামনে অরক্ষিত হয়ে পড়া।"],
        stepsEn=["Include both impacts from paragraph 2: large swathes of mangroves were cut down, and the area became exposed to storms and soil erosion."],
    ))

    qs.append(make_q(
        YEAR, "3c-iii", "3C(iii)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: Name two areas of Sunderbans where mangrove saplings have been planted. (সুন্দরবনের এমন দুটি জায়গার নাম লেখো যেখানে ম্যানগ্রোভ চারা রোপণ করা হয়েছে।)",
        "Answer the following question: Name two areas of Sunderbans where mangrove saplings have been planted.",
        "ইংরেজি উত্তর: Two areas of the Sunderbans where mangrove saplings have been planted are Lothian Island and G Plot (another area mentioned is Frasergunj).\n\nবাংলা ব্যাখ্যা: লোথিয়ান দ্বীপ (Lothian Island) এবং জি প্লট (G Plot) — এছাড়া ফ্রেজারগঞ্জের (Frasergunj) নামও উল্লেখ আছে; যেকোনো দুটি লিখলেই পূর্ণ নম্বর মিলবে।",
        "Two areas of the Sunderbans where mangrove saplings have been planted are Lothian Island and G Plot (Frasergunj is also mentioned).",
        76, "Important",
        stepsBn=["শেষ অনুচ্ছেদে তিনটি জায়গার নাম আছে: Lothian Island, G Plot এবং Frasergunj। প্রশ্নানুসারে যেকোনো দুটি জায়গার নাম পূর্ণ বাক্যে লেখো।"],
        stepsEn=["Pick any two of the three named sites in paragraph 3: Lothian Island, G Plot, or Frasergunj."],
    ))

    qs.append(make_q(
        YEAR, "3c-iv", "3C(iv)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: Who is Milan Mondal? What did he say about the effect of their effort on the villagers of the area? (মিলন মণ্ডল কে? এলাকার গ্রামবাসীদের ওপর তাঁদের প্রচেষ্টার প্রভাব সম্পর্কে তিনি কী বলেছেন?)",
        "Answer the following question: Who is Milan Mondal? What did he say about the effect of their effort on the villagers of the area?",
        "ইংরেজি উত্তর: Milan Mondal is the Divisional Forest Officer (DFO) of South 24-Parganas. He said that their efforts were paying off because the villagers themselves had realised the importance of the mangrove cover after the Sunderbans was lashed with back-to-back cyclones like Amphan and Yaas.\n\nবাংলা ব্যাখ্যা: মিলন মণ্ডল দক্ষিণ ২৪ পরগনার বিভাগীয় বন আধিকারিক (DFO)। তিনি জানান যে তাঁদের প্রচেষ্টা সফল হচ্ছে, কারণ আমফান ও ইয়াসের মতো পরপর ঘূর্ণিঝড়ের পর গ্রামবাসীরা নিজেরাই ম্যানগ্রোভ আচ্ছাদনের গুরুত্ব উপলব্ধি করেছেন।",
        "Milan Mondal is the Divisional Forest Officer of South 24-Parganas. He said that their efforts were paying off as the villagers themselves had realised the importance of the mangrove cover after the Sunderbans was lashed with back-to-back cyclones, including Amphan and Yaas.",
        85, "High Priority",
        stepsBn=["অংশ ১ (১ নম্বর): Milan Mondal-এর পদবি 'the Divisional Forest Officer of South 24-Parganas' লেখো।", "অংশ ২ (১ নম্বর): তাঁদের প্রচেষ্টা যে ফলপ্রসূ হচ্ছে এবং গ্রামবাসীরা ম্যানগ্রোভের গুরুত্ব বুঝেছে তা পরোক্ষ উক্তিতে (indirect speech) গুছিয়ে লেখো।"],
        stepsEn=["Part 1 (1 mark): Identify him as the Divisional Forest Officer of South 24-Parganas.", "Part 2 (1 mark): State that their efforts were paying off as villagers realised the importance of mangrove cover after cyclones Amphan and Yaas."],
    ))

    # =========================================================================
    # SECTION B — GRAMMAR & VOCABULARY (Q4, Q5, Q6: 20 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "4", "4", "B", 3, "grammar",
        "ব্যাকরণ — ক্রিয়ার সঠিক রূপ (Tense / Verb Forms)", "Grammar — Proper Forms of Verbs",
        "বন্ধনীর বিকল্পগুলি থেকে সঠিক ক্রিয়াপদ বেছে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nThe Tortoise set out to collect all the wisdom in the world, and as he __________ (has been gathering/gathered/had gathered) each piece he put it into a large gourd. This took a long time, and when Tortoise thought he __________ (had collected/collected/collect) all there was, he __________ (decides/had decided/decided) to hide the gourd on top of a tree.",
        "Write the correct alternatives to fill in the blanks (1×3 = 3):\nThe Tortoise set out to collect all the wisdom in the world, and as he __________ (has been gathering/gathered/had gathered) each piece he put it into a large gourd. This took a long time, and when Tortoise thought he __________ (had collected/collected/collect) all there was, he __________ (decides/had decided/decided) to hide the gourd on top of a tree.",
        "সঠিক উত্তর: (1) gathered, (2) had collected, (3) decided\n\nসম্পূর্ণ অনুচ্ছেদ: The Tortoise set out to collect all the wisdom in the world, and as he **gathered** each piece he put it into a large gourd. This took a long time, and when Tortoise thought he **had collected** all there was, he **decided** to hide the gourd on top of a tree.",
        "(1) gathered, (2) had collected, (3) decided\n\nCompleted passage: The Tortoise set out to collect all the wisdom in the world, and as he gathered each piece he put it into a large gourd. This took a long time, and when Tortoise thought he had collected all there was, he decided to hide the gourd on top of a tree.",
        92, "Must-Do Board Classic",
        stepsBn=[
            "প্রথম শূন্যস্থান — 'gathered': গল্পটি অতীত কালে (Past Tense) চলছে এবং 'as he gathered each piece he put it...'—একই সাথে ঘটা দুটি অতীত কাজের জন্য Simple Past বসে।",
            "দ্বিতীয় শূন্যস্থান — 'had collected': কচ্ছপ যখন ভাবল ('thought' — Simple Past), তার আগেই সে সব জ্ঞান সংগ্রহ করে ফেলেছিল; অতীতের দুটি কাজের মধ্যে যেটি আগে ঘটেছে তাতে Past Perfect ('had collected') বসে।",
            "তৃতীয় শূন্যস্থান — 'decided': ভাবার পরের ঘটনা হিসেবে মূল ক্রিয়াটি Simple Past ('decided') হবে।",
        ],
        stepsEn=[
            "Blank 1 — 'gathered': Simple Past matches the simultaneous past action 'put' in a narrative.",
            "Blank 2 — 'had collected': Past Perfect denotes an action completed prior to another past action ('thought').",
            "Blank 3 — 'decided': Simple Past narrates the subsequent main action.",
        ],
        examinerTipBn="গল্পের বিবরণে (Narrative Passage) আগে ঘটে যাওয়া অতীত কাজের জন্য Past Perfect (had + V3) এবং পরপর ঘটা ঘটনার জন্য Simple Past ব্যবহার করো।",
        examinerTipEn="In past-tense narrative passages, use Past Perfect (had + V3) for the earlier completed action and Simple Past for sequential events.",
        repeatedYears=[2023, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5a", "5A", "B", 3, "grammar",
        "ব্যাকরণ — Articles ও Prepositions", "Grammar — Articles and Prepositions",
        "উপযুক্ত Article ও Preposition বসিয়ে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nLife had not been smooth sailing __________ Sudha. In 1981, __________ car she was travelling met with an accident and her right leg had to be amputated below the knee. She walked around __________ crutches.",
        "Fill in the blanks with appropriate articles and prepositions (1×3 = 3):\nLife had not been smooth sailing __________ Sudha. In 1981, __________ car she was travelling met with an accident and her right leg had to be amputated below the knee. She walked around __________ crutches.",
        "সঠিক উত্তর: (1) for, (2) the, (3) on (অথবা with)\n\nসম্পূর্ণ অনুচ্ছেদ: Life had not been smooth sailing **for** Sudha. In 1981, **the** car she was travelling met with an accident and her right leg had to be amputated below the knee. She walked around **on** crutches.",
        "(1) for, (2) the, (3) on (note: 'with' is also sometimes accepted)\n\nCompleted passage: Life had not been smooth sailing for Sudha. In 1981, the car she was travelling met with an accident and her right leg had to be amputated below the knee. She walked around on crutches.",
        91, "Must-Do Board Classic",
        stepsBn=[
            "প্রথম শূন্যস্থান — 'for': 'smooth sailing for someone' (কারও জন্য জীবন মসৃণ হওয়া) অর্থে Preposition 'for' বসে।",
            "দ্বিতীয় শূন্যস্থান — 'the': যে নির্দিষ্ট গাড়িটিতে সুধা ভ্রমণ করছিলেন ('car she was travelling') তাকে নির্দিষ্ট করে বোঝাতে Definite Article 'the' বসে।",
            "তৃতীয় শূন্যস্থান — 'on': ক্রাচে ভর দিয়ে হাঁটার প্রামাণ্য ইংরেজি ব্যবহার হলো 'walk on crutches' (যদিও কোনো কোনো পরীক্ষক 'with crutches'-ও গ্রহণ করেন)।",
        ],
        stepsEn=[
            "Blank 1 — 'for': 'smooth sailing for someone' takes the preposition 'for'.",
            "Blank 2 — 'the': The defining clause 'she was travelling [in]' specifies the exact car, requiring definite article 'the'.",
            "Blank 3 — 'on': The standard English collocation is 'walk on crutches' (though 'with crutches' is occasionally accepted).",
        ],
        examinerTipBn="'walk on crutches' হলো সঠিক ইংরেজি collocation (প্রামাণ্য ব্যবহার)। নির্দিষ্ট বস্তু বা গাড়ির আগে সবসময় 'the' বসবে।",
        examinerTipEn="Prefer the idiomatic collocation 'on crutches' rather than 'with crutches'.",
        repeatedYears=[2023, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5b-i", "5B(i)", "B", 1, "grammar",
        "ব্যাকরণ — Voice Change (বাচ্য পরিবর্তন)", "Grammar — Voice Change",
        "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nPeople on the train sang \"Bhajans\". (Change the voice / বাচ্য পরিবর্তন করো)",
        "Rewrite the following sentence according to the instruction given in brackets:\nPeople on the train sang \"Bhajans\". (Change the voice)",
        "ইংরেজি উত্তর: \"Bhajans\" were sung by people on the train.\n\nবাংলা ব্যাখ্যা: বাক্যটি Simple Past Tense-এ Active Voice-এ আছে। Passive-এর নিয়ম: Object (\"Bhajans\" — বহুবচন) + were + V3 (sung) + by + Subject (people on the train)।",
        "\"Bhajans\" were sung by people on the train.",
        93, "Must-Do Board Classic",
        stepsBn=[
            "Subject = People on the train, Verb = sang (Simple Past), Object = \"Bhajans\" (plural)।",
            "Passive গঠন: Object + was/were + V3 + by + Subject। যেহেতু 'Bhajans' বহুবচন, তাই 'were sung' বসবে।",
        ],
        stepsEn=[
            "Identify Subject ('People on the train'), Simple Past Verb ('sang'), and plural Object ('\"Bhajans\"').",
            "Apply Simple Past Passive: Object + were + past participle ('sung') + by + Subject.",
        ],
        examinerTipBn="পাঠ্যবইয়ের (Bliss) বাক্য থেকেই প্রায়ই Voice Change দেওয়া হয়। 'sing–sang–sung' রূপটি এবং বহুবচনে 'were' বসাতে ভুলো না।",
        examinerTipEn="Note that 'Bhajans' is plural, so it requires 'were sung', not 'was sung'.",
        repeatedYears=[2019, 2022, 2023, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5b-ii", "5B(ii)", "B", 1, "grammar",
        "ব্যাকরণ — Narration Change (উক্তি পরিবর্তন)", "Grammar — Narration Change",
        "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nSamuel said, \"Swaminathan, where is your homework?\" (Change into indirect speech / পরোক্ষ উক্তিতে পরিবর্তন করো)",
        "Rewrite the following sentence according to the instruction given in brackets:\nSamuel said, \"Swaminathan, where is your homework?\" (Change into indirect speech)",
        "ইংরেজি উত্তর: Samuel asked Swaminathan where his homework was.\n\nবাংলা ব্যাখ্যা: এটি Wh-word ('where') যুক্ত Interrogative sentence। 'said' পরিবর্তিত হয়ে 'asked' হবে, সম্বোধন পদ 'Swaminathan' হবে object, এবং 'where'-এর পর Assertive গঠন ('his homework was') বসবে — শেষে অবশ্যই পূর্ণচ্ছেদ (.) হবে।",
        "Samuel asked Swaminathan where his homework was.",
        95, "Must-Do Board Classic",
        stepsBn=[
            "Reporting verb 'said' -> 'asked' এবং ভেতরের Vocative 'Swaminathan' বাইরে object হিসেবে আসবে।",
            "Wh-word 'where' নিজেই linker হবে ('that' বা 'if' বসবে না)।",
            "প্রশ্নবোধক গঠন 'is your homework?' বদলে Assertive Past Tense 'his homework was.' হবে (প্রশ্নচিহ্ন উঠে গিয়ে full stop বসবে)।",
        ],
        stepsEn=[
            "Change reporting verb 'said' to 'asked' and bring vocative 'Swaminathan' out as object.",
            "Keep 'where' as the conjunction; shift tense to Simple Past and restore statement word order: 'where his homework was.'",
        ],
        examinerTipBn="ভুল এড়াও: Indirect Speech-এ Wh-question-এর শেষে কখনোই প্রশ্নবোধক চিহ্ন (?) দেবে না এবং 'where was his homework' (ভুল ক্রম) লিখবে না; সঠিক ক্রম 'where his homework was.'।",
        examinerTipEn="Never write 'where was his homework?' in indirect speech—always use statement word order ('where his homework was') ending with a full stop.",
        repeatedYears=[2019, 2022, 2023, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5b-iii", "5B(iii)", "B", 1, "grammar",
        "ব্যাকরণ — বাক্য রূপান্তর (Compound to Simple)", "Grammar — Transformation of Sentences (Simple Sentence)",
        "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nHe put it in an envelope and sealed it. (Turn into a simple sentence / সরল বাক্যে রূপান্তর করো)",
        "Rewrite the following sentence according to the instruction given in brackets:\nHe put it in an envelope and sealed it. (Turn into a simple sentence)",
        "ইংরেজি উত্তর: Putting it in an envelope, he sealed it.\n\nবাংলা ব্যাখ্যা: দুটি সমাপিকা ক্রিয়া ('put' ও 'sealed')-এর মধ্যে প্রথমটিকে Present Participle ('Putting')-এ পরিণত করে 'and' তুলে দিলেই এক সমাপিকা ক্রিয়াযুক্ত সরল বাক্য (Simple Sentence) তৈরি হয়।",
        "Putting it in an envelope, he sealed it.",
        90, "Must-Do Board Classic",
        stepsBn=[
            "একই কর্তা ('He') পরপর দুটি কাজ করলে প্রথম ক্রিয়াটিকে Present Participle (Verb + ing) করা হয়: 'put' -> 'Putting' (বানানে দ্বিত্ব 't')।",
            "'and' বাদ দিয়ে কমা বসিয়ে দ্বিতীয় অংশটি মূল Clause হিসেবে রাখো: 'Putting it in an envelope, he sealed it.'",
        ],
        stepsEn=[
            "Convert the first finite verb 'put' into a present participle 'Putting' (note double 't'), drop 'and', and keep 'sealed' as the single finite verb.",
        ],
        examinerTipBn="'put' + ing = 'putting' (ডাবল t)। এছাড়া 'Having put it in an envelope, he sealed it.'-ও ব্যাকরণগতভাবে সম্পূর্ণ শুদ্ধ।",
        examinerTipEn="Both 'Putting it in an envelope, he sealed it.' and 'Having put it in an envelope, he sealed it.' are valid simple sentences.",
        repeatedYears=[2020, 2023, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5c-i", "5C(i)", "B", 1, "grammar",
        "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
        "প্রদত্ত তালিকা [call up, make up, call on, give up] থেকে সঠিক Phrasal Verb বেছে নিয়ে নিম্নরেখ শব্দটির পরিবর্তে বসাও (প্রয়োজনে Tense পরিবর্তন করো):\nSahana **visited** you last night to invite you to her birthday party.",
        "Choose the correct phrasal verb from the list [call up, make up, call on, give up] to replace the underlined/bold word (changing form where necessary):\nSahana **visited** you last night to invite you to her birthday party.",
        "সঠিক উত্তর: called on\n\nবাংলা ব্যাখ্যা: 'call on' অর্থ কারও সঙ্গে দেখা করা (visit a person)। মূল ক্রিয়া 'visited' Past Tense-এ থাকায় উত্তর হবে 'called on'। (সতর্কতা: 'call up' অর্থ মনে করা বা ফোন করা, দেখা করা নয়!)",
        "called on",
        93, "Must-Do Board Classic",
        stepsBn=[
            "অর্থ মেলানো: call on = দেখা করা (visit a person); call up = স্মরণ করা / টেলিফোন করা।",
            "Tense মেলানো: 'visited' (Past Tense) -> 'called on'।",
        ],
        stepsEn=[
            "Match meaning: 'call on' = visit a person ('call up' means recall/telephone).",
            "Match tense: Simple Past 'visited' -> 'called on'.",
        ],
        examinerTipBn="'call on' (ব্যক্তির সঙ্গে দেখা করা) বনাম 'call at' (কোনো স্থানে যাওয়া) বনাম 'call up' (মনে করা/ফোন করা) — এই পার্থক্য মাধ্যমিকে খুব আসে!",
        examinerTipEn="Distinguish 'call on' (visit a person) from 'call up' (remember/telephone) and match the Past Tense ('called on').",
        repeatedYears=[2018, 2023, 2025],
    ))

    qs.append(make_q(
        YEAR, "5c-ii", "5C(ii)", "B", 1, "grammar",
        "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
        "প্রদত্ত তালিকা [call up, make up, call on, give up] থেকে সঠিক Phrasal Verb বেছে নিয়ে নিম্নরেখ শব্দগুচ্ছের পরিবর্তে বসাও (প্রয়োজনে Tense পরিবর্তন করো):\nSolving the puzzle was so difficult that I **stopped trying**.",
        "Choose the correct phrasal verb from the list [call up, make up, call on, give up] to replace the underlined/bold words (changing form where necessary):\nSolving the puzzle was so difficult that I **stopped trying**.",
        "সঠিক উত্তর: gave up\n\nবাংলা ব্যাখ্যা: 'give up' অর্থ হাল ছেড়ে দেওয়া বা ত্যাগ করা (stop trying / abandon)। 'stopped' Past Tense-এ থাকায় রূপান্তরিত রূপ হবে 'gave up'।",
        "gave up",
        94, "Must-Do Board Classic",
        stepsBn=[
            "অর্থ মেলানো: give up = চেষ্টা ছেড়ে দেওয়া / ত্যাগ করা (stop trying)।",
            "Tense মেলানো: 'stopped trying' (Past Tense) -> 'gave up'।",
        ],
        stepsEn=[
            "Match meaning: 'give up' = stop trying / abandon.",
            "Match tense: Simple Past 'stopped' -> 'gave up'.",
        ],
        repeatedYears=[2019, 2023, 2026],
    ))

    qs.append(make_q(
        YEAR, "5c-iii", "5C(iii)", "B", 1, "grammar",
        "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
        "প্রদত্ত তালিকা [call up, make up, call on, give up] থেকে সঠিক Phrasal Verb বেছে নিয়ে নিম্নরেখ শব্দটির পরিবর্তে বসাও (প্রয়োজনে Tense পরিবর্তন করো):\nThe man **created** a story to avoid punishment.",
        "Choose the correct phrasal verb from the list [call up, make up, call on, give up] to replace the underlined/bold word (changing form where necessary):\nThe man **created** a story to avoid punishment.",
        "সঠিক উত্তর: made up\n\nবাংলা ব্যাখ্যা: 'make up' অর্থ গল্প বা অজুহাত বানানো (invent/create a story)। 'created' Past Tense-এ থাকায় সঠিক উত্তর 'made up'।",
        "made up",
        89, "High Priority",
        stepsBn=[
            "অর্থ মেলানো: make up = মনগড়া গল্প তৈরি করা (create/invent)।",
            "Tense মেলানো: 'created' (Past Tense) -> 'made up'।",
        ],
        stepsEn=[
            "Match meaning: 'make up' = invent or fabricate a story.",
            "Match tense: Simple Past 'created' -> 'made up'.",
        ],
        repeatedYears=[2020, 2023],
    ))

    qs.append(make_q(
        YEAR, "6-i", "6(i)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(i) loss (ক্ষতি / ক্ষয়)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(i) loss",
        "সঠিক উত্তর: erosion (ক্ষয় / ভূমিক্ষয় — যেমন 'soil erosion'); [দ্রষ্টব্য: অনেক বোর্ড/গাইড সমাধানপত্রে 'damaged' শব্দটিও গৃহীত হয়, তবে অনুচ্ছেদে Noun হিসেবে হুবহু শব্দ হলো 'erosion']।",
        "erosion (Note: 'damaged' is also accepted in some unofficial keys, though 'erosion' is the exact noun present verbatim in paragraph 1 of Q3.)",
        86, "High Priority",
        stepsBn=[
            "৩ নম্বর অনুচ্ছেদের প্রথম অনুচ্ছেদে দুটি প্রাসঙ্গিক শব্দ আছে: 'erosion' (ক্ষয়/loss — Noun) এবং 'damaged' (ক্ষতিগ্রস্ত — Past Participle)।",
            "'loss' একটি Noun হওয়ায় একই পদ (Noun) হিসেবে 'erosion' সবচেয়ে ব্যাকরণসম্মত; অনুচ্ছেদে 'damage' শব্দটি মূল রূপে নেই, আছে 'damaged'।",
        ],
        stepsEn=[
            "Check paragraph 1 of Q3: 'erosion' (noun: gradual loss/wearing away) matches the noun 'loss' exactly in part of speech, while 'damaged' appears only as a past participle.",
        ],
        examinerTipBn="Q6-এ সবসময় অপঠিত অনুচ্ছেদে হুবহু যেমন বানান ও রূপে শব্দটি আছে তেমনটাই লিখবে—নিজে থেকে শব্দ পরিবর্তন করে ('damaged'-কে 'damage' বানিয়ে) লিখবে না।",
        examinerTipEn="Always pick a word that actually appears verbatim in Q3—never alter a passage word into a form absent from the text.",
    ))

    qs.append(make_q(
        YEAR, "6-ii", "6(ii)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(ii) unprotected (অরক্ষিত)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(ii) unprotected",
        "সঠিক উত্তর: exposed (অরক্ষিত / উন্মুক্ত) — অনুচ্ছেদের বাক্যাংশ: 'leaving the area exposed to the vagaries of storms'.",
        "exposed",
        88, "High Priority",
        stepsBn=["দ্বিতীয় অনুচ্ছেদে আছে: '...leaving the area exposed to the vagaries of storms as well as soil erosion.' এখানে 'exposed' অর্থ অরক্ষিত (unprotected)।"],
        stepsEn=["In paragraph 2: 'leaving the area exposed to the vagaries of storms' — 'exposed' means unprotected/vulnerable."],
    ))

    qs.append(make_q(
        YEAR, "6-iii", "6(iii)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iii) a person who moves from one place to another (যিনি এক স্থান থেকে অন্য স্থানে জীবিকার সন্ধানে যান)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iii) a person who moves from one place to another",
        "সঠিক উত্তর: migrant (পরিযায়ী) — অনুচ্ছেদের বাক্যাংশ: 'many tens of thousands of migrant labourers'.",
        "migrant",
        87, "High Priority",
        stepsBn=["দ্বিতীয় অনুচ্ছেদে 'migrant labourers' কথাটি আছে। 'migrant' অর্থ পরিযায়ী ব্যক্তি (সতর্কতা: 'migrate' ক্রিয়াপদটি অনুচ্ছেদে নেই, তাই সেটি লিখলে ভুল হবে)।"],
        stepsEn=["Paragraph 2 mentions 'migrant labourers'; 'migrant' means a person who moves from one place to another."],
    ))

    qs.append(make_q(
        YEAR, "6-iv", "6(iv)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iv) work (কাজ / কর্মসংস্থান)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iv) work",
        "সঠিক উত্তর: employment (কর্মসংস্থান / কাজ) — অনুচ্ছেদের শেষ বাক্য: 'managed to generate employment for more than 12,500 villagers'.",
        "employment",
        84, "High Priority",
        stepsBn=["শেষ অনুচ্ছেদের শেষ বাক্যে 'employment' শব্দটি আছে, যার অর্থ কাজ বা কর্মসংস্থান। (দ্বিতীয় অনুচ্ছেদে 'livelihood'-ও জীবিকা অর্থে রয়েছে, তবে 'work'-এর সরাসরি প্রতিশব্দ 'employment')।"],
        stepsEn=["The closing sentence states: 'managed to generate employment for more than 12,500 villagers.' — 'employment' directly matches 'work'."],
    ))

    # =========================================================================
    # SECTION C — WRITING SKILLS (Q7, Q8, Q9: 30 Marks)
    # =========================================================================
    bio_2023_en = (
        "Sukumar Ray\n\n"
        "Sukumar Ray, the legendary Bengali writer, poet, and humourist, was born on 30th October, 1887, "
        "to Upendrakishore Ray Chowdhury and Bidhumukhi Devi. A brilliant student, he attended City College School "
        "and later graduated with double honours in Physics and Chemistry from Presidency College, Kolkata. "
        "Subsequently, he went to England for advanced training in photography and printing technology. "
        "A man of versatile genius, he was a celebrated writer, illustrator, photographer, and the publisher of "
        "'Sandesh', the iconic Bengali children's magazine. He earned immortal fame for pioneering \"nonsense\" "
        "literature in Bengali through timeless masterpieces like 'Abol Tabol', 'Pagla Dashu', and 'HaJaBaRaLa'. "
        "This literary luminary breathed his last on 10th September, 1923, leaving behind an evergreen legacy."
    )
    qs.append(make_q(
        YEAR, "7", "7", "C", 10, "writing",
        "লিখন দক্ষতা — জীবনী রচনা (Biography)", "Writing Skills — Biography",
        "নিচের সংকেতগুলির সাহায্যে মহান বাঙালি লেখক ও কবি সুকুমার রায়ের একটি সংক্ষিপ্ত জীবনী (প্রায় ১০০ শব্দের মধ্যে) লেখো:\n[Birth: 30 October, 1887 — Parents: Upendrakishore Ray Chowdhury and Bidhumukhi Devi — Education: Attended City College School — Graduated with double honours in Physics and Chemistry from Presidency College — trained in photography and printing technology from England — Profession: Writer, illustrator, photographer, publisher of 'Sandesh', the famous children's magazine — Notable works: Notable for writing \"nonsense\" rhymes in Bengali e.g. Abol Tabol, Pagla Dashu, HaJaBaRaLa etc. — Death: September 10, 1923]",
        "Write a short biography (in about 100 words) of Sukumar Ray, the great Bengali writer and poet, on the basis of the points given below:\n[Birth: 30 October, 1887 — Parents: Upendrakishore Ray Chowdhury and Bidhumukhi Devi — Education: Attended City College School — Graduated with double honours in Physics and Chemistry from Presidency College — trained in photography and printing technology from England — Profession: Writer, illustrator, photographer, publisher of 'Sandesh', the famous children's magazine — Notable works: Notable for writing \"nonsense\" rhymes in Bengali e.g. Abol Tabol, Pagla Dashu, HaJaBaRaLa etc. — Death: September 10, 1923]",
        "বাংলা নির্দেশিকা ও কাঠামো:\n"
        "• শিরোনাম (Title): Sukumar Ray (বড় অক্ষরে বা স্পষ্ট শিরোনাম)।\n"
        "• কাল (Tense): মৃত ব্যক্তির জীবনী সর্বদা Simple Past Tense-এ লিখতে হয় (was born, graduated, went, earned, breathed his last)।\n"
        "• জরুরি শব্দভাণ্ডার: versatile genius (বহুমুখী প্রতিভা), pioneering (অগ্রণী ভূমিকা পালন), timeless masterpieces (কালজয়ী সৃষ্টি), breathed his last (শেষ নিঃশ্বাস ত্যাগ করেন)।\n\n"
        "আদর্শ ইংরেজি উত্তর (Model Biography):\n" + bio_2023_en,
        bio_2023_en,
        92, "Must-Do Board Classic",
        stepsBn=[
            "প্রথম বাক্যে নাম, পরিচয়, জন্মতারিখ ও পিতামাতার নাম যুক্ত করো।",
            "দ্বিতীয় ও তৃতীয় বাক্যে শিক্ষাজীবন (City College School, Presidency College-এ পদার্থবিজ্ঞান ও রসায়নে ডাবল অনার্স এবং ইংল্যান্ডে প্রশিক্ষণ) সাজিয়ে লেখো।",
            "চতুর্থ ও পঞ্চম বাক্যে কর্মজীবন ('Sandesh' পত্রিকা, লেখক-চিত্রকর-আলোকচিত্রী) ও কালজয়ী সাহিত্যকীর্তি (Abol Tabol, Pagla Dashu, HaJaBaRaLa) উল্লেখ করো।",
            "শেষ বাক্যে প্রয়াণতারিখ (10th September, 1923) ও তাঁর চিরন্তন অবদানের কথা দিয়ে উপসংহার টানো।",
        ],
        stepsEn=[
            "Start with a clear title and introduce the person's fame, birth date, and parents.",
            "Cover educational milestones smoothly in chronological order using past tense.",
            "Highlight his multi-faceted career and landmark works using linking phrases.",
            "Conclude gracefully with the date of death and enduring literary legacy.",
        ],
        examinerTipBn="জীবনীতে প্রদত্ত প্রতিটি পয়েন্ট অবশ্যই অন্তর্ভুক্ত করবে এবং তারিখ ভুল করবে না (30 October 1887 এবং 10 September 1923)। অযথা ২০০ শব্দ না লিখে ১০০–১২০ শব্দের মধ্যে ঝরঝরে ভাষায় লেখো।",
        examinerTipEn="Cover every single hint in chronological order using Simple Past tense; keep the length crisp (~110 words).",
        repeatedYears=[2018, 2023],
    ))

    letter_2023_en = (
        "To\n"
        "The Editor\n"
        "The Telegraph\n"
        "6, Prafulla Sarkar Street\n"
        "Kolkata – 700001\n\n"
        "Subject: Frequent accidents due to rash driving in our locality\n\n"
        "Sir,\n\n"
        "Through the columns of your esteemed daily, I wish to voice my deep concern over the alarming rise "
        "in road accidents caused by rash driving in our locality. Reckless drivers, especially young bikers "
        "and heavy commercial vehicles, routinely flout traffic signals and speed limits even near schools and busy markets. "
        "As a result, pedestrians—particularly schoolchildren and elderly citizens—live in constant fear, and "
        "several fatal mishaps have occurred in recent weeks.\n\n"
        "I earnestly urge the traffic police and civic authorities to install speed breakers, deploy CCTV cameras, "
        "impose heavy fines on violators, and launch road-safety awareness drives immediately to save precious lives.\n\n"
        "Thanking you,\n\n"
        "Yours faithfully,\n"
        "Anirban Sen\n"
        "AE Block, Salt Lake\n"
        "Kolkata – 700064\n"
        "Date: 28th February, 2023"
    )
    qs.append(make_q(
        YEAR, "8", "8", "C", 10, "writing",
        "লিখন দক্ষতা — সম্পাদকীয় পত্র (Editorial Letter)", "Writing Skills — Letter to the Editor",
        "তোমার এলাকায় বেপরোয়া গাড়ি চালানোর ফলে ঘনঘন দুর্ঘটনা সম্পর্কে উদ্বেগ প্রকাশ করে একটি ইংরেজি দৈনিক পত্রিকার সম্পাদকের কাছে চিঠি (প্রায় ১০০ শব্দের মধ্যে) লেখো।",
        "Write a letter (within 100 words) to the editor of an English daily expressing concern about the frequent accidents due to rash driving in your area.",
        "বাংলা নির্দেশিকা ও কাঠামো (WBBSE Editorial Letter Format):\n"
        "• প্রাপকের ঠিকানা: 'The Editor' লিখে অবশ্যই একটি **ইংরেজি দৈনিক** পত্রিকার নাম দেবে (যেমন The Telegraph / The Statesman / The Times of India — কখনোই আনন্দবাজারের মতো বাংলা পত্রিকার নাম লিখবে না!)।\n"
        "• Subject Line: সংক্ষিপ্ত ও স্পষ্ট বিষয়।\n"
        "• মূল অংশ: দুটি ছোট অনুচ্ছেদ — (১) সমস্যার বিবরণ ও ভোগান্তি, (২) প্রশাসনের কাছে সুনির্দিষ্ট প্রতিকারের আবেদন।\n"
        "• সমাপ্তি: 'Thanking you,' -> 'Yours faithfully,' -> নিজের নাম, ঠিকানা ও তারিখ।\n\n"
        "আদর্শ ইংরেজি উত্তর (Model Editorial Letter):\n" + letter_2023_en,
        letter_2023_en,
        96, "Must-Do Board Classic",
        stepsBn=[
            "শুরুতে To / The Editor / ইংরেজি দৈনিকের নাম (The Telegraph) ও কলকাতার ঠিকানা লেখো।",
            "Subject ও Salutation ('Sir,') লেখার পর প্রমিত সূচনা বাক্য ('Through the columns of your esteemed daily...') ব্যবহার করো।",
            "বেপরোয়া গতি, ট্রাফিক আইন অমান্য ও পথচারীদের বিপদের কথা সংক্ষেপে তুলে ধরে স্পিড ব্রেকার, সিসিটিভি ও কড়া জরিমানার দাবি জানাও।",
            "শেষে 'Yours faithfully,' লিখে নাম, ঠিকানা ও তারিখ দাও।",
        ],
        stepsEn=[
            "Address an authentic English daily (e.g., The Telegraph or The Statesman—never a Bengali daily).",
            "Write a crisp Subject line and open formally ('Through the columns of your esteemed daily...').",
            "Present the problem in paragraph 1 and concrete remedies in paragraph 2, closing with 'Yours faithfully,' + sender details and date.",
        ],
        examinerTipBn="সম্পাদকীয় চিঠিতে ফরম্যাটের জন্য ২ নম্বর, বিষয়বস্তুর জন্য ৪ নম্বর এবং ভাষা-ব্যাকরণের জন্য ৪ নম্বর থাকে। অবশ্যই একটি ইংরেজি দৈনিকের নাম লিখবে!",
        examinerTipEn="WBBSE awards marks separately for format (2), content (4), and expression (4). Always name a genuine English daily.",
        repeatedYears=[2019, 2023, 2025],
    ))

    para_2023_en = (
        "Celebration of Independence Day in Our School\n\n"
        "Independence Day is celebrated in our school every year on 15th August with deep patriotic fervour and pride. "
        "All students, teachers, and non-teaching staff assemble on the decorated school ground by 7:30 a.m. "
        "The programme begins at 8:00 a.m. when our Headmaster hoists the National Tricolour, followed by the collective "
        "singing of the National Anthem, 'Jana Gana Mana'. After a crisp march-past by students, the Headmaster delivers "
        "an inspiring speech recalling the supreme sacrifices of our freedom fighters. Next, students present patriotic songs, "
        "recitations, dances, and a short drama. Sweets are distributed at the end. Celebrating this glorious day instils "
        "love for the motherland and reminds us of our duty to build a strong, united India."
    )
    qs.append(make_q(
        YEAR, "9", "9", "C", 10, "writing",
        "লিখন দক্ষতা — অনুচ্ছেদ রচনা (Paragraph)", "Writing Skills — Paragraph Writing",
        "প্রদত্ত সংকেতগুলি ব্যবহার করে তোমাদের বিদ্যালয়ে কীভাবে স্বাধীনতা দিবস উদ্‌যাপন করো সে সম্পর্কে একটি অনুচ্ছেদ (প্রায় ১০০ শব্দের মধ্যে) লেখো:\n[Time of attendance — participants — programmes — significance of celebrating the day.]",
        "Write a paragraph (within 100 words) about how you celebrate Independence Day in your school. You may use the following points:\n[Time of attendance — participants — programmes — significance of celebrating the day.]",
        "বাংলা নির্দেশিকা ও কাঠামো:\n"
        "• শিরোনাম (Title): Celebration of Independence Day in Our School।\n"
        "• কাল (Tense): প্রশ্নে 'how you celebrate' (তোমরা কীভাবে উদ্‌যাপন করো) বলা হয়েছে — অর্থাৎ প্রতি বছরের নিয়মিত অনুষ্ঠানের বিবরণ দিতে **Simple Present Tense** (is celebrated, assemble, hoists, present, instils) ব্যবহার করা সবচেয়ে শুদ্ধ!\n"
        "• একটি মাত্র অনুচ্ছেদে (single paragraph) সব কটি পয়েন্ট গুছিয়ে লেখো।\n\n"
        "আদর্শ ইংরেজি উত্তর (Model Paragraph):\n" + para_2023_en,
        para_2023_en,
        90, "Must-Do Board Classic",
        stepsBn=[
            "শিরোনাম দিয়ে সূচনা বাক্যে ১৫ই আগস্ট বিদ্যালয়ে স্বাধীনতা দিবস উদ্‌যাপনের পরিবেশ তুলে ধরো।",
            "উপস্থিতির সময় (7:30 a.m.) ও অংশগ্রহণকারী (students, teachers, staff) উল্লেখ করো।",
            "পতাকা উত্তোলন, জাতীয় সংগীত, প্রধান শিক্ষকের ভাষণ ও সাংস্কৃতিক অনুষ্ঠানের ধারাবাহিক বিবরণ দাও।",
            "শেষ বাক্যে দিনটির তাৎপর্য (দেশপ্রেম ও জাতির প্রতি কর্তব্যবোধ জাগ্রত করা) লিখে অনুচ্ছেদটি শেষ করো।",
        ],
        stepsEn=[
            "Keep the paragraph in a single unified block with a clear heading.",
            "Use Simple Present tense because the prompt asks 'how you celebrate' (a habitual annual event).",
            "Weave all four hints seamlessly—attendance time, participants, programmes, and national significance.",
        ],
        examinerTipBn="Paragraph Writing কখনোই একাধিক অনুচ্ছেদে (multi-paragraph essay-র মতো) ভাঙবে না; একটি সুসংবদ্ধ অনুচ্ছেদেই সব পয়েন্ট লিখতে হয়।",
        examinerTipEn="Always write a Paragraph as ONE cohesive paragraph (not split into an essay) and match the tense of the prompt ('celebrate' -> Simple Present).",
        repeatedYears=[2020, 2023, 2025],
    ))

    return make_paper(YEAR, qs)
