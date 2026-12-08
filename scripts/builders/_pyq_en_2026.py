# -*- coding: utf-8 -*-
"""WBBSE Madhyamik 2026 English (Second Language) — Complete 90-Mark Solved Paper Builder."""

from _pyq_english_common import make_paper, make_q

YEAR = 2026

PROSE_PASSAGE_2026 = (
    "1. Read the passage carefully and answer the questions that follow:\n"
    "[From 'Our Runaway Kite' (Unit 1) — Lucy Maud Montgomery]\n\n"
    "Of course, there was nobody for us to play with on the Big Half Moon. We just had to make the most of each other, and we did.\n\n"
    "We live on the Big Half Moon island. We are Father and Claude and I and Aunt Esther and Mimi and Dick. "
    "It used to be only Father and Claude and I. It is all on account of the kite that there are more of us. "
    "This is what I want to tell you about.\n\n"
    "Father is the keeper of the Big Half Moon Lighthouse. I am eleven years old. Claude is twelve. "
    "In winter, when the harbour is frozen over, we all move over to the mainland. As soon as spring comes, "
    "back we sail to our own dear island.\n\n"
    "The funny part used to be that people always pitied us when the time came for us to return. "
    "They said we must be so lonesome over there, with no other children near us. Of course Claude and I would "
    "have liked to have someone to play with us. It is hard to run pirate caves and things like that with only two. "
    "But we used to quarrel a good deal with the mainland children in winter. So it was perhaps just as well that "
    "there were none of them on the Big Half Moon. Claude and I never quarrelled.\n\n"
    "To be sure, Father didn't seem to have any relations except us. This used to puzzle Claude and me. "
    "Everybody on the mainland had relations. Why hadn't we? Was it because we lived on an island? "
    "We thought it would be so jolly to have an uncle and aunt and some cousins. Once we asked Father about it, "
    "but he looked so sorrowful that we wished we hadn't. He said it was all his fault. "
    "Claude and I didn't understand what he meant."
)

POEM_PASSAGE_2026 = (
    "2. Read the poem and answer the questions that follow:\n"
    "[From 'The Snail' — William Cowper]\n\n"
    "To grass, or leaf, or fruit, or wall\n"
    "The snail sticks close, nor fears to fall\n"
    "As if he grew there, house and all,\n"
    "Together.\n\n"
    "Within that house secure he hides\n"
    "When danger imminent betides\n"
    "Of storm, or other harm besides\n"
    "Of weather.\n\n"
    "Give but his horns the slightest touch,\n"
    "His self-collecting pow'r is such,\n"
    "He shrinks into his house with much\n"
    "Displeasure.\n\n"
    "Where'er he dwells, he dwells alone,\n"
    "Except himself has chattels none,\n"
    "Well satisfied to be his own\n"
    "Whole treasure.\n\n"
    "Thus, hermit-like, his life he leads,\n"
    "Nor partner of his banquet needs,\n"
    "And if he meets one, only feeds\n"
    "The faster."
)

UNSEEN_PASSAGE_2026 = (
    "3. Read the passage carefully and answer the questions that follow:\n\n"
    "Every year, the third Sunday in July will be celebrated as the \"Kingfisher Day\" in Bengal. "
    "Starting today, the third Sunday of every July will also see Bengal birders undertaking a survey "
    "to know status and distribution of Kingfishers in Bengal. The decision was taken during the Bengal Birders' "
    "Meet on Sunday. While white-throated Kingfisher is the state bird of Bengal, the state is also home to 11 more species of Kingfisher.\n\n"
    "\"The Birdwatchers' Society (BWS) is proud to propose that beginning this year, the week starting from the third Sunday "
    "will be observed as 'Kingfisher Census Week' across Bengal. This will focus on documenting the distribution and diversity "
    "of Kingfishers,\" said Suhas Banerjee of BWS.\n\n"
    "\"Kingfishers are critical indicators of fresh water eco-system health. Species that rely on muddy ponds and river-banks "
    "are uniquely adapted, yet they face mounting threats from habitat loss and degradation. Targeted conservation efforts "
    "are essential to secure their future,\" said Ardhendu Das, ecologist and BWS member.\n\n"
    "\"Bengal holds the unique distinction of having recorded all 12 species of Kingfishers found in India — an ecological "
    "honour that makes this initiative all the more significant. As awareness grows, we envision Kingfisher Day evolving "
    "into a national movement,\" added Banerjee.\n\n"
    "The Birdwatchers' Society in association with eBird and Bird Count India kicked off two-day Bengal Birders' Meet 2025 "
    "on Saturday, the 19th of July. This year, the meet is being held with over 350 participants. Among the speakers are "
    "eminent conservationist and ornithologist Asad Rahmani, wildlife ecologist Aparajita Dutta, Sunderbans Tiger Reserve "
    "deputy field director Justin-Jones, DFO Malda Jiju Jasper, Aswin Viswanathan of Nature Conservation Foundation, "
    "Major B. S. Parihar and IFS Milan Mandal.\n"
    "[Adapted from an article published in 'The Times of India' dated 20th July 2025]"
)


def build_2026() -> dict:
    qs = []

    # =========================================================================
    # SECTION A — SEEN PROSE (Q1: 12 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "1a-a", "1A(a)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Big Half Moon is the name of a/an — (বিগ হাফ মুন কিসের নাম?)",
        "Write the correct alternative in the given space to complete the sentence: Big Half Moon is the name of a/an —",
        "(iii) island (দ্বীপ) — 'We live on the Big Half Moon island.'",
        "(iii) island",
        85, "High Priority",
        passage=PROSE_PASSAGE_2026,
        optionsBn=["(i) hotel (হোটেল)", "(ii) city (শহর)", "(iii) island (দ্বীপ)", "(iv) tower (মিনার)"],
        optionsEn=["(i) hotel", "(ii) city", "(iii) island", "(iv) tower"],
        correctOptionIndex=2,
        stepsBn=["দ্বিতীয় অনুচ্ছেদের প্রথম বাক্যেই আছে: 'We live on the Big Half Moon island.'"],
        stepsEn=["Paragraph 2 explicitly states: 'We live on the Big Half Moon island.'"],
        repeatedYears=[2017, 2022, 2026],
    ))

    qs.append(make_q(
        YEAR, "1a-b", "1A(b)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The age of Claude is — (ক্লডের বয়স কত?)",
        "Write the correct alternative in the given space to complete the sentence: The age of Claude is —",
        "(ii) twelve years (বারো বছর) — কথক ফিলিপ্পার বয়স ১১ বছর, আর ক্লডের বয়স ১২ বছর।",
        "(ii) twelve years",
        82, "High Priority",
        optionsBn=["(i) eleven years (এগারো বছর)", "(ii) twelve years (বারো বছর)", "(iii) fifteen years (পনেরো বছর)", "(iv) ten years (দশ বছর)"],
        optionsEn=["(i) eleven years", "(ii) twelve years", "(iii) fifteen years", "(iv) ten years"],
        correctOptionIndex=1,
        stepsBn=["তৃতীয় অনুচ্ছেদে আছে: 'I am eleven years old. Claude is twelve.'"],
        stepsEn=["Paragraph 3 directly says: 'I am eleven years old. Claude is twelve.'"],
        repeatedYears=[2017, 2022, 2026],
    ))

    qs.append(make_q(
        YEAR, "1a-c", "1A(c)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Esther is the — (এস্থার আসলে কে?)",
        "Write the correct alternative in the given space to complete the sentence: Esther is the —",
        "(iv) sister of the narrator's father (কথকের বাবার বোন / পিসিমা)",
        "(iv) sister of the narrator's father",
        86, "High Priority",
        optionsBn=[
            "(i) cousin of Claude and the narrator (ক্লড ও কথকের তুতো বোন)",
            "(ii) mother of the narrator and Claude (কথক ও ক্লডের মা)",
            "(iii) neighbour of the narrator's father (কথকের বাবার প্রতিবেশী)",
            "(iv) sister of the narrator's father (কথকের বাবার বোন)",
        ],
        optionsEn=[
            "(i) cousin of Claude and the narrator",
            "(ii) mother of the narrator and Claude",
            "(iii) neighbour of the narrator's father",
            "(iv) sister of the narrator's father",
        ],
        correctOptionIndex=3,
        stepsBn=["পাঠ্যাংশে 'Aunt Esther' (পিসিমা এস্থার) বলা হয়েছে — গল্প অনুযায়ী তিনি কথকের বাবার বোন।"],
        stepsEn=["In the passage she is 'Aunt Esther', Father's sister (Aunt to Claude and the narrator)."],
        repeatedYears=[2017, 2022, 2026],
    ))

    qs.append(make_q(
        YEAR, "1a-d", "1A(d)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Claude and the narrator used to quarrel — (ক্লড এবং কথক কাদের সাথে ঝগড়া করত?)",
        "Write the correct alternative in the given space to complete the sentence: Claude and the narrator used to quarrel —",
        "(i) with the mainland children (মূল ভূখণ্ডের শিশুদের সাথে) — নিজেদের মধ্যে তারা কখনো ঝগড়া করত না।",
        "(i) with the mainland children",
        84, "High Priority",
        optionsBn=[
            "(i) with the mainland children (মূল ভূখণ্ডের শিশুদের সাথে)",
            "(ii) among themselves only (শুধুমাত্র নিজেদের মধ্যে)",
            "(iii) with their cousins (তাদের তুতো ভাইবোনদের সাথে)",
            "(iv) with other children of the island (দ্বীপের অন্যান্য শিশুদের সাথে)",
        ],
        optionsEn=[
            "(i) with the mainland children",
            "(ii) among themselves only",
            "(iii) with their cousins",
            "(iv) with other children of the island",
        ],
        correctOptionIndex=0,
        stepsBn=["চতুর্থ অনুচ্ছেদে আছে: 'But we used to quarrel a good deal with the mainland children in winter... Claude and I never quarrelled.'"],
        stepsEn=["Paragraph 4 states: 'we used to quarrel a good deal with the mainland children in winter.'"],
        repeatedYears=[2017, 2022, 2026],
    ))

    qs.append(make_q(
        YEAR, "1a-e", "1A(e)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Father looked sad when — (বাবা কখন দুঃখিত দেখাতেন?)",
        "Write the correct alternative in the given space to complete the sentence: Father looked sad when —",
        "(iv) he was asked about relatives (তাঁকে যখন আত্মীয়স্বজনদের কথা জিজ্ঞাসা করা হয়েছিল)",
        "(iv) he was asked about relatives",
        85, "High Priority",
        optionsBn=[
            "(i) the children felt lonely (শিশুরা একাকী বোধ করলে)",
            "(ii) aunt Esther was found (পিসিমা এস্থারের খোঁজ মিললে)",
            "(iii) the family left the island (পরিবার দ্বীপ ছেড়ে গেলে)",
            "(iv) he was asked about relatives (তাঁকে আত্মীয়দের সম্পর্কে জিজ্ঞাসা করা হলে)",
        ],
        optionsEn=[
            "(i) the children felt lonely",
            "(ii) aunt Esther was found",
            "(iii) the family left the island",
            "(iv) he was asked about relatives",
        ],
        correctOptionIndex=3,
        stepsBn=["শেষ অনুচ্ছেদে আছে: 'Once we asked Father about it [relations], but he looked so sorrowful that we wished we hadn't.' ('sorrowful' = sad)।"],
        stepsEn=["The final paragraph states: 'Once we asked Father about it [relations], but he looked so sorrowful...'"],
        repeatedYears=[2017, 2022, 2026],
    ))

    qs.append(make_q(
        YEAR, "1b-i", "1B(i)", "A-Seen", 1, "fill",
        "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
        "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: The father of the two children worked as ____________________.",
        "Complete the following sentence with information from the text: The father of the two children worked as ____________________.",
        "the keeper of the Big Half Moon Lighthouse. (দুই শিশুর বাবা বিগ হাফ মুন লাইটহাউসের রক্ষক হিসেবে কাজ করতেন।)",
        "the keeper of the Big Half Moon Lighthouse.",
        80, "High Priority",
        stepsBn=["তৃতীয় অনুচ্ছেদের প্রথম বাক্য: 'Father is the keeper of the Big Half Moon Lighthouse.'"],
        stepsEn=["Directly from paragraph 3: 'the keeper of the Big Half Moon Lighthouse.'"],
        repeatedYears=[2017, 2022, 2026],
    ))

    qs.append(make_q(
        YEAR, "1b-ii", "1B(ii)", "A-Seen", 1, "fill",
        "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
        "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: The family used to move over to the mainland because ____________________.",
        "Complete the following sentence with information from the text: The family used to move over to the mainland because ____________________.",
        "in winter the harbour was frozen over. (কারণ শীতকালে পোতাশ্রয়টি বরফে জমে যেত।)",
        "in winter the harbour was frozen over.",
        83, "High Priority",
        stepsBn=["তৃতীয় অনুচ্ছেদে আছে: 'In winter, when the harbour is frozen over, we all move over to the mainland.' — 'used to' (Past) থাকায় 'was frozen over' লেখা সবচেয়ে ব্যাকরণসম্মত।"],
        stepsEn=["Match the past-tense stem ('used to move') smoothly: 'in winter the harbour was frozen over.'"],
        repeatedYears=[2017, 2022, 2026],
    ))

    qs.append(make_q(
        YEAR, "1b-iii", "1B(iii)", "A-Seen", 1, "fill",
        "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
        "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: People of the mainland pitied the narrator's family when ____________________.",
        "Complete the following sentence with information from the text: People of the mainland pitied the narrator's family when ____________________.",
        "the time came for them to return to the Big Half Moon island. (যখন তাদের বিগ হাফ মুন দ্বীপে ফিরে যাওয়ার সময় আসত।)",
        "the time came for them to return to the Big Half Moon island.",
        84, "High Priority",
        stepsBn=["চতুর্থ অনুচ্ছেদে 'for us to return' আছে; তৃতীয় পুরুষে পরিবর্তন করে 'for them to return to the island' লিখতে হবে।"],
        stepsEn=["Shift 'us' to third-person 'them': 'the time came for them to return to the Big Half Moon island.'"],
        repeatedYears=[2017, 2022, 2026],
    ))

    qs.append(make_q(
        YEAR, "1c-i", "1C(i)", "A-Seen", 2, "tf",
        "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং পাঠ্যাংশ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nThe family found their relative because of the kite. (ঘুড়িটির কারণেই পরিবারটি তাদের আত্মীয়দের খুঁজে পেয়েছিল।)",
        "State whether the statement is 'True' (T) or 'False' (F) and provide a supporting sentence/phrase from the passage:\nThe family found their relative because of the kite.",
        "উত্তর: T (সত্য)\nSupporting Statement: \"It is all on account of the kite that there are more of us.\"\n\nবাংলা ব্যাখ্যা: 'on account of' অর্থ কারণে (because of) — ঘুড়ির কারণেই তাদের পরিবারের সদস্য সংখ্যা বেড়েছিল (পিসিমা এস্থার ও তাঁর ছেলেমেয়েরা ফিরে এসেছিল)।",
        "T (True)\nSupporting Statement: \"It is all on account of the kite that there are more of us.\"",
        87, "High Priority",
        stepsBn=["দ্বিতীয় অনুচ্ছেদে 'It is all on account of the kite that there are more of us.' বিবৃতিটিকে সমর্থন করে -> True (T)।"],
        stepsEn=["'on account of the kite' = because of the kite -> True (T)."],
        repeatedYears=[2017, 2022, 2026],
    ))

    qs.append(make_q(
        YEAR, "1c-ii", "1C(ii)", "A-Seen", 2, "tf",
        "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং পাঠ্যাংশ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nNo family living on the mainland had relatives. (মূল ভূখণ্ডে বসবাসকারী কোনো পরিবারেরই আত্মীয়স্বজন ছিল না।)",
        "State whether the statement is 'True' (T) or 'False' (F) and provide a supporting sentence/phrase from the passage:\nNo family living on the mainland had relatives.",
        "উত্তর: F (মিথ্যা)\nSupporting Statement: \"Everybody on the mainland had relations.\"\n\nবাংলা ব্যাখ্যা: ঠিক উল্টোটা — মূল ভূখণ্ডের প্রত্যেকেরই আত্মীয়স্বজন ('relations') ছিল; কেবল কথকদের ছিল না।",
        "F (False)\nSupporting Statement: \"Everybody on the mainland had relations.\"",
        85, "High Priority",
        stepsBn=["শেষ অনুচ্ছেদে স্পষ্ট বলা আছে 'Everybody on the mainland had relations.' — তাই 'No family' বিবৃতিটি False (F)।"],
        stepsEn=["The text directly contradicts 'No family' with 'Everybody on the mainland had relations.' -> False (F)."],
        repeatedYears=[2017, 2022, 2026],
    ))

    # =========================================================================
    # SECTION A — SEEN POEM (Q2: 8 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "2a-a", "2A(a)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — The Snail", "Seen Poem — The Snail",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The snail sticks to the wall as if — (শামুকটি দেওয়ালে এমনভাবে লেগে থাকে যেন —)",
        "Tick the correct alternative to complete the sentence: The snail sticks to the wall as if —",
        "(i) he grew there (সে সেখানেই জন্মেছে / বেড়ে উঠেছে)",
        "(i) he grew there",
        85, "High Priority",
        passage=POEM_PASSAGE_2026,
        optionsBn=["(i) he grew there (সে সেখানেই বেড়ে উঠেছে)", "(ii) it is afraid to fall (সে পড়ে যাওয়ার ভয় পায়)", "(iii) he is fond of it (সে এটিকে ভালোবাসে)", "(iv) it is his house (এটি তার বাড়ি)"],
        optionsEn=["(i) he grew there", "(ii) it is afraid to fall", "(iii) he is fond of it", "(iv) it is his house"],
        correctOptionIndex=0,
        stepsBn=["প্রথম স্তবকে আছে: 'The snail sticks close, nor fears to fall / As if he grew there, house and all, Together.'"],
        stepsEn=["Stanza 1 line 3 directly states: 'As if he grew there, house and all'."],
        repeatedYears=[2020, 2026],
    ))

    qs.append(make_q(
        YEAR, "2a-b", "2A(b)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — The Snail", "Seen Poem — The Snail",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: With the slightest touch the snail shrinks with — (সামান্যতম স্পর্শেই শামুকটি কিসের সাথে নিজেকে গুটিয়ে নেয়?)",
        "Tick the correct alternative to complete the sentence: With the slightest touch the snail shrinks with —",
        "(iii) displeasure (অসন্তোষের সাথে)",
        "(iii) displeasure",
        86, "High Priority",
        optionsBn=["(i) disappointment (হতাশা)", "(ii) delight (আনন্দ)", "(iii) displeasure (অসন্তোষ)", "(iv) defiance (অবাধ্যতা)"],
        optionsEn=["(i) disappointment", "(ii) delight", "(iii) displeasure", "(iv) defiance"],
        correctOptionIndex=2,
        stepsBn=["তৃতীয় স্তবকে আছে: 'He shrinks into his house with much / Displeasure.'"],
        stepsEn=["Stanza 3 lines 3–4 read verbatim: 'He shrinks into his house with much / Displeasure.'"],
        repeatedYears=[2020, 2026],
    ))

    qs.append(make_q(
        YEAR, "2a-c", "2A(c)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — The Snail", "Seen Poem — The Snail",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The phrase \"danger imminent\" in the second stanza refers to dangers — (দ্বিতীয় স্তবকে 'danger imminent' বলতে কেমন বিপদকে বোঝানো হয়েছে?)",
        "Tick the correct alternative to complete the sentence: The phrase \"danger imminent\" in the second stanza refers to dangers —",
        "(ii) likely to happen soon (আসন্ন / শীঘ্রই ঘটতে চলেছে এমন বিপদ)",
        "(ii) likely to happen soon",
        90, "Must-Do Board Classic",
        optionsBn=[
            "(i) that cannot be faced (যা মোকাবিলা করা যায় না)",
            "(ii) likely to happen soon (যা শীঘ্রই ঘটতে চলেছে / আসন্ন)",
            "(iii) being faced at present (যা বর্তমানে চলছে)",
            "(iv) that happened in the past (যা অতীতে ঘটেছিল)",
        ],
        optionsEn=[
            "(i) that cannot be faced",
            "(ii) likely to happen soon",
            "(iii) being faced at present",
            "(iv) that happened in the past",
        ],
        correctOptionIndex=1,
        stepsBn=["'imminent' শব্দের অর্থ আসন্ন বা খুব শীঘ্রই ঘটতে চলেছে এমন (about to happen / likely to happen soon)।"],
        stepsEn=["'Imminent' means about to occur very soon ('likely to happen soon')."],
        repeatedYears=[2020, 2026],
    ))

    qs.append(make_q(
        YEAR, "2a-d", "2A(d)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — The Snail", "Seen Poem — The Snail",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Wherever the snail lives, it lives — (শামুক যেখানেই বাস করুক না কেন, সে কীভাবে বাস করে?)",
        "Tick the correct alternative to complete the sentence: Wherever the snail lives, it lives —",
        "(iv) with none (একা / কারও সঙ্গ ছাড়াই) — 'Where'er he dwells, he dwells alone'।",
        "(iv) with none",
        86, "High Priority",
        optionsBn=["(i) with family (পরিবারের সাথে)", "(ii) with chattels (জিনিসপত্রের সাথে)", "(iii) with friends (বন্ধুদের সাথে)", "(iv) with none (কারও সাথেই নয় / একা)"],
        optionsEn=["(i) with family", "(ii) with chattels", "(iii) with friends", "(iv) with none"],
        correctOptionIndex=3,
        stepsBn=["চতুর্থ স্তবকের প্রথম লাইন: 'Where'er he dwells, he dwells alone' — অর্থাৎ সে সম্পূর্ণ একা ('with none') বাস করে।"],
        stepsEn=["Stanza 4 line 1 states: 'Where'er he dwells, he dwells alone', meaning it lives with none."],
        repeatedYears=[2020, 2026],
    ))

    qs.append(make_q(
        YEAR, "2b-i", "2B(i)", "A-Seen", 2, "short",
        "পঠিত কবিতা — The Snail", "Seen Poem — The Snail",
        "প্রশ্নটির উত্তর দাও: What does the snail do when it meets another snail? (যখন শামুকটির সাথে আরেকটি শামুকের দেখা হয়, তখন সে কী করে?)",
        "Answer the following question: What does the snail do when it meets another snail?",
        "ইংরেজি উত্তর: The snail does not need any partner for his meal; when he meets another snail while eating, he only feeds the faster.\n\nবাংলা ব্যাখ্যা: শামুক তার ভোজের জন্য কোনো সঙ্গী চায় না; খাওয়ার সময় অন্য কোনো শামুকের সাথে দেখা হলে সে আরও দ্রুত খেতে শুরু করে ('only feeds the faster')।",
        "The snail does not need any partner for his meal; when he meets another snail while eating, he only feeds the faster.",
        90, "Must-Do Board Classic",
        stepsBn=["পঞ্চম স্তবকের শেষ দুই লাইন: 'Nor partner of his banquet needs, / And if he meets one, only feeds / The faster.'"],
        stepsEn=["From stanza 5 lines 2–4: 'Nor partner of his banquet needs, / And if he meets one, only feeds / The faster.'"],
        repeatedYears=[2026],
    ))

    qs.append(make_q(
        YEAR, "2b-ii", "2B(ii)", "A-Seen", 2, "short",
        "পঠিত কবিতা — The Snail", "Seen Poem — The Snail",
        "প্রশ্নটির উত্তর দাও: With whose life is the life of the snail compared and what similarity can be found in their lives? (শামুকের জীবনকে কার জীবনের সাথে তুলনা করা হয়েছে এবং তাদের জীবনে কী সাদৃশ্য পাওয়া যায়?)",
        "Answer the following question: With whose life is the life of the snail compared and what similarity can be found in their lives?",
        "ইংরেজি উত্তর: The life of the snail is compared with the life of a hermit. Just like a hermit, the snail lives a solitary life all alone, owns no worldly possessions (\"chattels none\"), needs no companion for his meals, and remains completely self-satisfied with himself.\n\nবাংলা ব্যাখ্যা: শামুকের জীবনকে একজন সন্ন্যাসীর (hermit) জীবনের সাথে তুলনা করা হয়েছে। সন্ন্যাসীর মতোই শামুক সম্পূর্ণ নির্জনে একা বাস করে, তার কোনো পার্থিব সম্পত্তি নেই এবং সে নিজের মধ্যেই পরিতৃপ্ত থাকে।",
        "The life of the snail is compared with the life of a hermit. Just like a hermit, the snail lives a solitary life all alone, owns no worldly possessions (\"chattels none\"), needs no companion for his meals, and remains completely self-satisfied with himself.",
        93, "Must-Do Board Classic",
        stepsBn=["অংশ ১ (১ নম্বর): 'hermit' (সন্ন্যাসী)-এর জীবনের সাথে তুলনা করা হয়েছে ('hermit-like, his life he leads')।", "অংশ ২ (১ নম্বর): একাকী নির্জন জীবনযাপন, পার্থিব জিনিসপত্রহীনতা ও আত্মতুষ্টি — এই সাদৃশ্যগুলি লেখো।"],
        stepsEn=["Part 1 (1 mark): Compared to a 'hermit'.", "Part 2 (1 mark): Both live in solitude without worldly possessions, needing no partner and staying self-content."],
        repeatedYears=[2020, 2026],
    ))

    # =========================================================================
    # SECTION A — UNSEEN PASSAGE (Q3: 20 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "3a-a", "3A(a)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — বাংলায় মাছরাঙা দিবস ও পক্ষীপর্যবেক্ষক সম্মেলন", "Unseen Passage — Kingfisher Day & Bengal Birders' Meet 2025",
        "সঠিক উত্তরটি বেছে নাও: Kingfisher Day is going to be celebrated in Bengal on the — (বাংলায় কবে 'কিংফিশার ডে' পালিত হবে?)",
        "Tick the right answer: Kingfisher Day is going to be celebrated in Bengal on the —",
        "(ii) third Sunday of July (জুলাই মাসের তৃতীয় রবিবার)",
        "(ii) third Sunday of July",
        81, "High Priority",
        passage=UNSEEN_PASSAGE_2026,
        optionsBn=["(i) third Sunday of August (আগস্টের তৃতীয় রবিবার)", "(ii) third Sunday of July (জুলাইয়ের তৃতীয় রবিবার)", "(iii) third Saturday of July (জুলাইয়ের তৃতীয় শনিবার)", "(iv) first Sunday of July (জুলাইয়ের প্রথম রবিবার)"],
        optionsEn=["(i) third Sunday of August", "(ii) third Sunday of July", "(iii) third Saturday of July", "(iv) first Sunday of July"],
        correctOptionIndex=1,
        stepsBn=["প্রথম বাক্যেই আছে: 'Every year, the third Sunday in July will be celebrated as the \"Kingfisher Day\" in Bengal.'"],
        stepsEn=["Sentence 1 explicitly names 'the third Sunday in July'."],
    ))

    qs.append(make_q(
        YEAR, "3a-b", "3A(b)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — বাংলায় মাছরাঙা দিবস ও পক্ষীপর্যবেক্ষক সম্মেলন", "Unseen Passage — Kingfisher Day & Bengal Birders' Meet 2025",
        "সঠিক উত্তরটি বেছে নাও: Bengal birders will undertake a survey to know the — (বাংলার পক্ষীপর্যবেক্ষকেরা কী জানার জন্য সমীক্ষা চালাবেন?)",
        "Tick the right answer: Bengal birders will undertake a survey to know the —",
        "(iii) status and distribution of Kingfishers all over Bengal (সমগ্র বাংলা জুড়ে মাছরাঙাদের অবস্থান ও বণ্টন)",
        "(iii) status and distribution of Kingfishers all over Bengal",
        82, "High Priority",
        optionsBn=[
            "(i) habitat loss and degradation of Kingfishers across Bengal (বাংলা জুড়ে মাছরাঙার আবাসস্থলের ক্ষয়)",
            "(ii) effect of habitat loss of the Kingfishers in India (ভারতে মাছরাঙার আবাসস্থল ক্ষয়ের প্রভাব)",
            "(iii) status and distribution of Kingfishers all over Bengal (সমগ্র বাংলায় মাছরাঙাদের বর্তমান অবস্থা ও বণ্টন)",
            "(iv) distribution of Kingfishers in different parts of India (ভারতের বিভিন্ন অংশে মাছরাঙার বণ্টন)",
        ],
        optionsEn=[
            "(i) habitat loss and degradation of Kingfishers across Bengal",
            "(ii) effect of habitat loss of the Kingfishers in India",
            "(iii) status and distribution of Kingfishers all over Bengal",
            "(iv) distribution of Kingfishers in different parts of India",
        ],
        correctOptionIndex=2,
        stepsBn=["প্রথম অনুচ্ছেদের দ্বিতীয় বাক্যে আছে: 'undertaking a survey to know status and distribution of Kingfishers in Bengal.'"],
        stepsEn=["Sentence 2 states verbatim: 'undertaking a survey to know status and distribution of Kingfishers in Bengal.'"],
    ))

    qs.append(make_q(
        YEAR, "3a-c", "3A(c)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — বাংলায় মাছরাঙা দিবস ও পক্ষীপর্যবেক্ষক সম্মেলন", "Unseen Passage — Kingfisher Day & Bengal Birders' Meet 2025",
        "সঠিক উত্তরটি বেছে নাও: The number of associations involved in organizing Bengal Birders' Meet 2025 is — (বেঙ্গল বার্ডার্স মিট ২০২৫ আয়োজনে মোট কয়টি সংস্থা যুক্ত রয়েছে?)",
        "Tick the right answer: The number of associations involved in organizing Bengal Birders' Meet 2025 is —",
        "(i) three (তিনটি) — (১) The Birdwatchers' Society, (২) eBird এবং (৩) Bird Count India।",
        "(i) three",
        86, "High Priority",
        optionsBn=["(i) three (তিনটি)", "(ii) ten (দশটি)", "(iii) two (দুটি)", "(iv) four (চারটি)"],
        optionsEn=["(i) three", "(ii) ten", "(iii) two", "(iv) four"],
        correctOptionIndex=0,
        stepsBn=["শেষ অনুচ্ছেদে তিনটি সংস্থার নাম আছে: (1) The Birdwatchers' Society, (2) eBird, এবং (3) Bird Count India। মোট = ৩টি।"],
        stepsEn=["Count the three organizing bodies in paragraph 5: The Birdwatchers' Society + eBird + Bird Count India = 3."],
    ))

    qs.append(make_q(
        YEAR, "3a-d", "3A(d)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — বাংলায় মাছরাঙা দিবস ও পক্ষীপর্যবেক্ষক সম্মেলন", "Unseen Passage — Kingfisher Day & Bengal Birders' Meet 2025",
        "সঠিক উত্তরটি বেছে নাও: Bengal Birders' Meet started on a — (বেঙ্গল বার্ডার্স মিট কোন বারে শুরু হয়েছিল?)",
        "Tick the right answer: Bengal Birders' Meet started on a —",
        "(iv) Saturday (শনিবার) — ১৯শে জুলাই শনিবার দু-দিনের সম্মেলন শুরু হয়েছিল।",
        "(iv) Saturday",
        83, "High Priority",
        optionsBn=["(i) Sunday (রবিবার)", "(ii) Friday (শুক্রবার)", "(iii) Monday (সোমবার)", "(iv) Saturday (শনিবার)"],
        optionsEn=["(i) Sunday", "(ii) Friday", "(iii) Monday", "(iv) Saturday"],
        correctOptionIndex=3,
        stepsBn=["শেষ অনুচ্ছেদে আছে: 'kicked off two-day Bengal Birders' Meet 2025 on Saturday, the 19th of July.' (সতর্কতা: সিদ্ধান্ত নেওয়া হয়েছিল রবিবার, কিন্তু সম্মেলন শুরু হয়েছিল শনিবার!)।"],
        stepsEn=["Paragraph 5 states the two-day meet 'kicked off... on Saturday, the 19th of July' (the decision was taken on Sunday, day 2)."],
    ))

    qs.append(make_q(
        YEAR, "3a-e", "3A(e)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — বাংলায় মাছরাঙা দিবস ও পক্ষীপর্যবেক্ষক সম্মেলন", "Unseen Passage — Kingfisher Day & Bengal Birders' Meet 2025",
        "সঠিক উত্তরটি বেছে নাও: Ardhendu Das is a BWS member and an — (অর্ধেন্দু দাস BWS-এর সদস্য এবং একজন —)",
        "Tick the right answer: Ardhendu Das is a BWS member and an —",
        "(iii) ecologist (বাস্তুতন্ত্রবিদ / ecologist)",
        "(iii) ecologist",
        80, "High Priority",
        optionsBn=["(i) ornithologist (পক্ষীবিজ্ঞানী)", "(ii) anthropologist (নৃতত্ত্ববিদ)", "(iii) ecologist (বাস্তুতন্ত্রবিদ)", "(iv) economist (অর্থনীতিবিদ)"],
        optionsEn=["(i) ornithologist", "(ii) anthropologist", "(iii) ecologist", "(iv) economist"],
        correctOptionIndex=2,
        stepsBn=["তৃতীয় অনুচ্ছেদের শেষে আছে: 'said Ardhendu Das, ecologist and BWS member.'"],
        stepsEn=["Paragraph 3 explicitly identifies him as 'Ardhendu Das, ecologist and BWS member.'"],
    ))

    qs.append(make_q(
        YEAR, "3a-f", "3A(f)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — বাংলায় মাছরাঙা দিবস ও পক্ষীপর্যবেক্ষক সম্মেলন", "Unseen Passage — Kingfisher Day & Bengal Birders' Meet 2025",
        "সঠিক উত্তরটি বেছে নাও: The number of participants in Bengal Birders' Meet 2025 was — (বেঙ্গল বার্ডার্স মিট ২০২৫-এ অংশগ্রহণকারীর সংখ্যা কত ছিল?)",
        "Tick the right answer: The number of participants in Bengal Birders' Meet 2025 was —",
        "(i) more than three hundred and fifty (সাড়ে তিনশোর বেশি) — অনুচ্ছেদে 'over 350 participants' বলা হয়েছে।",
        "(i) more than three hundred and fifty",
        81, "High Priority",
        optionsBn=[
            "(i) more than three hundred and fifty (সাড়ে তিনশোর বেশি)",
            "(ii) less than three hundred and fifty (সাড়ে তিনশোর কম)",
            "(iii) more than four hundred and fifty (সাড়ে চারশোর বেশি)",
            "(iv) less than two hundred and fifty (আড়াইশোর কম)",
        ],
        optionsEn=[
            "(i) more than three hundred and fifty",
            "(ii) less than three hundred and fifty",
            "(iii) more than four hundred and fifty",
            "(iv) less than two hundred and fifty",
        ],
        correctOptionIndex=0,
        stepsBn=["শেষ অনুচ্ছেদে আছে: 'with over 350 participants' — 'over 350' = more than three hundred and fifty।"],
        stepsEn=["'over 350 participants' directly paraphrases 'more than three hundred and fifty'."],
    ))

    qs.append(make_q(
        YEAR, "3b-i", "3B(i)", "A-Unseen", 2, "tf",
        "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nThe Birdwatchers' Society of Bengal hopes that observing 'Kingfisher Day' will become a national movement in future. (বাংলার বার্ডওয়াচার্স সোসাইটি আশা করে ভবিষ্যতে 'কিংফিশার ডে' পালন একটি জাতীয় আন্দোলনে পরিণত হবে।)",
        "State whether the statement is 'True' (T) or 'False' (F) and write a suitable supporting line/phrase from the passage:\nThe Birdwatchers' Society of Bengal hopes that observing 'Kingfisher Day' will become a national movement in future.",
        "উত্তর: T (সত্য)\nSupporting Statement: \"As awareness grows, we envision Kingfisher Day evolving into a national movement,\" added Banerjee.\n\nবাংলা ব্যাখ্যা: BWS-এর সুহাস বন্দ্যোপাধ্যায় আশা প্রকাশ করেছেন ('envision') যে সচেতনতা বাড়ার সঙ্গে সঙ্গে এটি একটি জাতীয় আন্দোলনে রূপ নেবে -> সত্য (T)।",
        "T (True)\nSupporting Statement: \"As awareness grows, we envision Kingfisher Day evolving into a national movement,\" added Banerjee.",
        84, "High Priority",
        stepsBn=["চতুর্থ অনুচ্ছেদে 'envision Kingfisher Day evolving into a national movement' বিবৃতিটিকে সমর্থন করে -> True (T)।"],
        stepsEn=["'envision' means imagine/hope for the future, matching the statement exactly -> True (T)."],
    ))

    qs.append(make_q(
        YEAR, "3b-ii", "3B(ii)", "A-Unseen", 2, "tf",
        "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nKingfishers are critical indicators of only urban ecosystem health. (মাছরাঙারা শুধুমাত্র শহুরে বাস্তুতন্ত্রের স্বাস্থ্যের গুরুত্বপূর্ণ সূচক।)",
        "State whether the statement is 'True' (T) or 'False' (F) and write a suitable supporting line/phrase from the passage:\nKingfishers are critical indicators of only urban ecosystem health.",
        "উত্তর: F (মিথ্যা)\nSupporting Statement: \"Kingfishers are critical indicators of fresh water eco-system health.\"\n\nবাংলা ব্যাখ্যা: মাছরাঙা শহুরে ('urban') নয়, বরং মিষ্টি জলের বাস্তুতন্ত্রের ('fresh water eco-system') স্বাস্থ্যের গুরুত্বপূর্ণ সূচক -> মিথ্যা (F)।",
        "F (False)\nSupporting Statement: \"Kingfishers are critical indicators of fresh water eco-system health.\"",
        87, "High Priority",
        stepsBn=["তৃতীয় অনুচ্ছেদের প্রথম বাক্যে 'fresh water eco-system' বলা আছে, 'only urban ecosystem' নয় -> False (F)।"],
        stepsEn=["Paragraph 3 states 'fresh water eco-system health', directly contradicting 'only urban ecosystem health' -> False (F)."],
    ))

    qs.append(make_q(
        YEAR, "3b-iii", "3B(iii)", "A-Unseen", 2, "tf",
        "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nJiju Jasper is an eminent conservationist and ornithologist. (জিজু জ্যাসপার একজন বিশিষ্ট সংরক্ষণবিদ ও পক্ষীবিজ্ঞানী।)",
        "State whether the statement is 'True' (T) or 'False' (F) and write a suitable supporting line/phrase from the passage:\nJiju Jasper is an eminent conservationist and ornithologist.",
        "উত্তর: F (মিথ্যা)\nSupporting Statement: \"Among the speakers are eminent conservationist and ornithologist Asad Rahmani, wildlife ecologist Aparajita Dutta, Sunderbans Tiger Reserve deputy field director Justin-Jones, DFO Malda Jiju Jasper...\"\n\nবাংলা ব্যাখ্যা: বিশিষ্ট সংরক্ষণবিদ ও পক্ষীবিজ্ঞানী হলেন আসাদ রহমানি; জিজু জ্যাসপার হলেন মালদার DFO (Divisional Forest Officer) -> তাই বিবৃতিটি মিথ্যা (F)।",
        "F (False)\nSupporting Statement: \"Among the speakers are eminent conservationist and ornithologist Asad Rahmani, wildlife ecologist Aparajita Dutta, Sunderbans Tiger Reserve deputy field director Justin-Jones, DFO Malda Jiju Jasper...\"",
        88, "Must-Do Board Classic",
        stepsBn=["শেষ বাক্যে প্রতিটি বক্তার পদবি ঠিক তার নামের আগে লেখা আছে: আসাদ রহমানি = eminent conservationist and ornithologist; আর জিজু জ্যাসপার = DFO Malda -> False (F)।"],
        stepsEn=["The passage identifies Asad Rahmani as the eminent conservationist and ornithologist, whereas Jiju Jasper is DFO Malda -> False (F)."],
    ))

    qs.append(make_q(
        YEAR, "3c-i", "3C(i)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: Which Kingfisher is the state bird of Bengal? How many other species of Kingfishers can be found in Bengal? (কোন মাছরাঙা বাংলার রাজ্যপাখি? বাংলায় আরও কতগুলি প্রজাতির মাছরাঙা দেখা যায়?)",
        "Answer the following question: Which Kingfisher is the state bird of Bengal? How many other species of Kingfishers can be found in Bengal?",
        "ইংরেজি উত্তর: The white-throated Kingfisher is the state bird of Bengal. Eleven (11) other species of Kingfishers can be found in Bengal.\n\nবাংলা ব্যাখ্যা: সাদা-গলা মাছরাঙা (white-throated Kingfisher) হলো বাংলার রাজ্যপাখি। এছাড়া আরও ১১টি প্রজাতির মাছরাঙা বাংলায় পাওয়া যায় (মোট ১২টি)।",
        "The white-throated Kingfisher is the state bird of Bengal. Eleven (11) other species of Kingfishers can be found in Bengal.",
        85, "High Priority",
        stepsBn=["অংশ ১ (১ নম্বর): white-throated Kingfisher। অংশ ২ (১ নম্বর): 11 other species (সতর্কতা: প্রশ্নে 'other species' জিজ্ঞেস করেছে, তাই 12 নয়, 11 লিখবে!)।"],
        stepsEn=["Part 1 (1 mark): White-throated Kingfisher. Part 2 (1 mark): 11 other species (do not confuse with total 12)."],
    ))

    qs.append(make_q(
        YEAR, "3c-ii", "3C(ii)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: What will be the focus of 'Kingfisher Census Week'? ('কিংফিশার সেন্সাস উইক'-এর মূল লক্ষ্য কী হবে?)",
        "Answer the following question: What will be the focus of 'Kingfisher Census Week'?",
        "ইংরেজি উত্তর: 'Kingfisher Census Week' will focus on documenting the distribution and diversity of Kingfishers across Bengal.\n\nবাংলা ব্যাখ্যা: সমগ্র বাংলা জুড়ে মাছরাঙাদের বণ্টন (distribution) এবং বৈচিত্র্য (diversity) নথিভুক্ত করাই হবে 'কিংফিশার সেন্সাস উইক'-এর মূল লক্ষ্য।",
        "'Kingfisher Census Week' will focus on documenting the distribution and diversity of Kingfishers across Bengal.",
        83, "High Priority",
        stepsBn=["দ্বিতীয় অনুচ্ছেদ থেকে সরাসরি লেখো: 'documenting the distribution and diversity of Kingfishers across Bengal.'"],
        stepsEn=["Quote/adapt from paragraph 2: 'documenting the distribution and diversity of Kingfishers across Bengal.'"],
    ))

    qs.append(make_q(
        YEAR, "3c-iii", "3C(iii)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: Which ecological honour does Bengal have? What is essential to secure the future of Kingfishers? (বাংলার কোন বাস্তুতান্ত্রিক গৌরব রয়েছে? মাছরাঙাদের ভবিষ্যৎ সুরক্ষিত করতে কী অপরিহার্য?)",
        "Answer the following question: Which ecological honour does Bengal have? What is essential to secure the future of Kingfishers?",
        "ইংরেজি উত্তর: Bengal has the unique ecological honour of having recorded all 12 species of Kingfishers found in India. Targeted conservation efforts are essential to secure the future of Kingfishers.\n\nবাংলা ব্যাখ্যা: ভারতে প্রাপ্ত ১২টি প্রজাতির মাছরাঙার সব কটিকেই নথিভুক্ত করার অনন্য বাস্তুতান্ত্রিক গৌরব বাংলার রয়েছে। মাছরাঙাদের ভবিষ্যৎ সুরক্ষার জন্য সুনির্দিষ্ট সংরক্ষণ প্রচেষ্টা (targeted conservation efforts) অপরিহার্য।",
        "Bengal has the unique ecological honour of having recorded all 12 species of Kingfishers found in India. Targeted conservation efforts are essential to secure the future of Kingfishers.",
        86, "High Priority",
        stepsBn=["অংশ ১ (১ নম্বর, অনুচ্ছেদ ৪): ভারতে প্রাপ্ত সব ১২টি প্রজাতির মাছরাঙা বাংলায় নথিভুক্ত হয়েছে।", "অংশ ২ (১ নম্বর, অনুচ্ছেদ ৩): 'Targeted conservation efforts' অপরিহার্য।"],
        stepsEn=["Part 1 (1 mark, para 4): Recording all 12 species of Kingfishers found in India.", "Part 2 (1 mark, para 3): Targeted conservation efforts."],
    ))

    qs.append(make_q(
        YEAR, "3c-iv", "3C(iv)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: Write the names of two speakers who attended the Bengal Birders' Meet 2025. (বেঙ্গল বার্ডার্স মিট ২০২৫-এ উপস্থিত দুজন বক্তার নাম লেখো।)",
        "Answer the following question: Write the names of two speakers who attended the Bengal Birders' Meet 2025.",
        "ইংরেজি উত্তর: Two speakers who attended the Bengal Birders' Meet 2025 are Asad Rahmani and Aparajita Dutta. (অন্যান্য বক্তা: Justin-Jones, Jiju Jasper, Aswin Viswanathan, Major B. S. Parihar, IFS Milan Mandal — যেকোনো দুটি নাম লিখলেই চলবে।)",
        "Two speakers who attended the Bengal Birders' Meet 2025 are Asad Rahmani and Aparajita Dutta (any two of the seven listed speakers).",
        77, "Important",
        stepsBn=["শেষ অনুচ্ছেদের শেষ বাক্য থেকে যেকোনো দুজন বক্তার নাম নির্ভুল বানানে পূর্ণ বাক্যে লেখো।"],
        stepsEn=["Choose any two names accurately from the final sentence of paragraph 5."],
    ))

    # =========================================================================
    # SECTION B — GRAMMAR & VOCABULARY (Q4, Q5, Q6: 20 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "4", "4", "B", 3, "grammar",
        "ব্যাকরণ — ক্রিয়ার সঠিক রূপ (Tense / Verb Forms)", "Grammar — Proper Forms of Verbs",
        "বন্ধনীর বিকল্পগুলি থেকে সঠিক ক্রিয়াপদ বেছে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nOne day the Giant __________ (comes/came/was coming) back. He __________ (had been/has been/was) to visit his friend the Cornish Ogre and __________ (was staying/had stayed/had been staying) with him for seven years.",
        "Choose the correct alternatives to fill in the blanks (1×3 = 3):\nOne day the Giant __________ (comes/came/was coming) back. He __________ (had been/has been/was) to visit his friend the Cornish Ogre and __________ (was staying/had stayed/had been staying) with him for seven years.",
        "সঠিক উত্তর: (1) came, (2) had been, (3) had stayed\n\nসম্পূর্ণ অনুচ্ছেদ: One day the Giant **came** back. He **had been** to visit his friend the Cornish Ogre and **had stayed** with him for seven years.",
        "(1) came, (2) had been, (3) had stayed\n\nCompleted passage: One day the Giant came back. He had been to visit his friend the Cornish Ogre and had stayed with him for seven years.",
        94, "Must-Do Board Classic",
        stepsBn=[
            "প্রথম শূন্যস্থান — 'came': 'One day' দিয়ে অতীত গল্পের ঘটনা শুরু হওয়ায় Simple Past ('came') বসবে।",
            "দ্বিতীয় শূন্যস্থান — 'had been': দৈত্য ফিরে আসার ('came') আগেই তার বন্ধুর বাড়ি গিয়েছিল — আগে ঘটে যাওয়া অতীত কাজের জন্য Past Perfect ('had been')।",
            "তৃতীয় শূন্যস্থান — 'had stayed': এটি অস্কার ওয়াইল্ডের 'The Selfish Giant' গল্পের হুবহু বাক্য ('had been to visit... and had stayed with him for seven years') — তার সাত বছরের থাকা ফিরে আসার আগেই সম্পূর্ণ হয়েছিল, তাই সমান্তরাল Past Perfect 'had stayed' সবচেয়ে নির্ভুল!",
        ],
        stepsEn=[
            "Blank 1 — 'came': Simple Past for the main narrative event ('One day...').",
            "Blank 2 — 'had been': Past Perfect for the prior completed visit before returning.",
            "Blank 3 — 'had stayed': Verbatim from Oscar Wilde's 'The Selfish Giant' — Past Perfect parallel with 'had been' for the completed seven-year stay before his return.",
        ],
        examinerTipBn="সতর্কতা: এটি Oscar Wilde-এর 'The Selfish Giant'-এর হুবহু অংশ — ফিরে আসার আগে সাত বছরের অবস্থান শেষ হয়ে গিয়েছিল বলে 'had stayed' হলো প্রকৃত প্রামাণ্য উত্তর!",
        examinerTipEn="Verbatim from Oscar Wilde's 'The Selfish Giant': 'came... had been... and had stayed with him for seven years.'",
        repeatedYears=[2023, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5a", "5A", "B", 3, "grammar",
        "ব্যাকরণ — Articles ও Prepositions", "Grammar — Articles and Prepositions",
        "উপযুক্ত Article ও Preposition বসিয়ে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nOn 4th August 2023 __________ Indian women's archery team achieved a historic feat __________ securing the gold medal __________ the World Archery Championship in Berlin.",
        "Fill in the blanks with appropriate articles and prepositions (1×3 = 3):\nOn 4th August 2023 __________ Indian women's archery team achieved a historic feat __________ securing the gold medal __________ the World Archery Championship in Berlin.",
        "সঠিক উত্তর: (1) the, (2) by, (3) in (অথবা at)\n\nসম্পূর্ণ অনুচ্ছেদ: On 4th August 2023, **the** Indian women's archery team achieved a historic feat **by** securing the gold medal **in** the World Archery Championship in Berlin.",
        "(1) the, (2) by, (3) in (note: 'at' is also acceptable)\n\nCompleted passage: On 4th August 2023, the Indian women's archery team achieved a historic feat by securing the gold medal in the World Archery Championship in Berlin.",
        91, "Must-Do Board Classic",
        stepsBn=[
            "প্রথম শূন্যস্থান — 'the': নির্দিষ্ট একটি জাতীয় দল ('Indian women's archery team') বোঝাতে Definite Article 'the' বসে।",
            "দ্বিতীয় শূন্যস্থান — 'by': কীভাবে কৃতিত্ব অর্জন করেছে (উপায় / মাধ্যম + verb-ing 'securing') বোঝাতে Preposition 'by' বসে।",
            "তৃতীয় শূন্যস্থান — 'in': কোনো বড় প্রতিযোগিতা বা চ্যাম্পিয়নশিপে ('in the World Archery Championship') অর্থে 'in' (অথবা 'at') বসে।",
        ],
        stepsEn=[
            "Blank 1 — 'the': Definite article before a specific national team.",
            "Blank 2 — 'by': 'by + gerund' ('by securing') expresses the means by which the feat was achieved.",
            "Blank 3 — 'in': Standard preposition for major tournaments ('in the World Archery Championship'; 'at' is also accepted).",
        ],
        repeatedYears=[2023, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5b-i", "5B(i)", "B", 1, "grammar",
        "ব্যাকরণ — বাক্য সংযোজন (Joining into a Single Sentence)", "Grammar — Joining into a Single Sentence",
        "নির্দেশানুযায়ী বাক্য দুটিকে একটি বাক্যে যুক্ত করো:\nMy father lives in a big house. The house is near the river. (Join into a single sentence)",
        "Rewrite the following sentences according to the instruction given in brackets:\nMy father lives in a big house. The house is near the river. (Join into a single sentence)",
        "ইংরেজি উত্তর: My father lives in a big house which is near the river. (অথবা সরল বাক্যে: My father lives in a big house near the river.)\n\nবাংলা ব্যাখ্যা: এখানে যেকোনো একটি বাক্যে যুক্ত করতে বলা হয়েছে (Simple/Complex নির্দিষ্ট করা নেই)। 'The house' (বস্তু)-এর পরিবর্তে Relative Pronoun 'which' (অথবা 'that') বসিয়ে জটিল বাক্য করা যায়, অথবা সরাসরি 'near the river' যোগ করে সরল বাক্যও করা যায়—উভয়ই সম্পূর্ণ শুদ্ধ!",
        "My father lives in a big house which is near the river. (Simple sentence alternative: My father lives in a big house near the river.)",
        91, "Must-Do Board Classic",
        stepsBn=[
            "পদ্ধতি ১ (Complex — Relative Clause): দ্বিতীয় বাক্যের 'The house' বাদ দিয়ে 'which' (বস্তুর জন্য) বসাও: 'My father lives in a big house which is near the river.'",
            "পদ্ধতি ২ (Simple — Prepositional Phrase): 'The house is' বাদ দিয়ে 'near the river' যুক্ত করো: 'My father lives in a big house near the river.'",
        ],
        stepsEn=[
            "Since 'single sentence' allows either Complex or Simple, use a relative clause ('which is near the river') or a concise prepositional phrase ('near the river').",
        ],
        repeatedYears=[2020, 2023, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5b-ii", "5B(ii)", "B", 1, "grammar",
        "ব্যাকরণ — Narration Change (Assertive Sentence)", "Grammar — Narration Change (Assertive)",
        "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\n\"You are half an hour late,\" Samuel said. (Change into indirect speech / পরোক্ষ উক্তিতে পরিবর্তন করো)",
        "Rewrite the following sentence according to the instruction given in brackets:\n\"You are half an hour late,\" Samuel said. (Change into indirect speech)",
        "ইংরেজি উত্তর: Samuel said that I was half an hour late. (অথবা 'Father's Help' গল্পের প্রেক্ষিতে স্বামীকে উদ্দেশ্য করে: Samuel told Swami that he was half an hour late / Samuel said that he was half an hour late.)\n\nবাংলা ব্যাখ্যা: Reporting verb 'said'-এর পরে শ্রোতার উল্লেখ না থাকায় প্রচলিত ব্যাকরণ অনুযায়ী শ্রোতাকে উত্তম পুরুষ ('me') ধরে 'You' -> 'I' এবং 'are' -> 'was' হয়।",
        "Samuel said that I was half an hour late. (Contextual alternative from 'Father's Help': Samuel said that he was half an hour late.)",
        94, "Must-Do Board Classic",
        stepsBn=[
            "Assertive sentence-এ Linker 'that' বসাও।",
            "Reporting verb 'said' (Past Tense)-এর পর object না থাকলে 'You' সাধারণত 'I' (অথবা 'he') হয় এবং 'are' বদলে 'was' হয়।",
        ],
        stepsEn=[
            "Use linker 'that'; when no listener object follows 'said', standard WBBSE convention converts 'You' to 'I' (or 'he') and backshifts 'are' to 'was'.",
        ],
        examinerTipBn="পাঠ্যবইয়ের 'Father's Help' অধ্যায় থেকে নেওয়া বাক্য! object উল্লেখ না থাকলে 'Samuel said that I was half an hour late.' লেখাই ব্যাকরণগতভাবে সবচেয়ে নিরাপদ।",
        examinerTipEn="When no object is given after 'said', changing 'You' -> 'I' ('Samuel said that I was half an hour late.') is the safest standard answer.",
        repeatedYears=[2019, 2022, 2023, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5b-iii", "5B(iii)", "B", 1, "grammar",
        "ব্যাকরণ — Voice Change (Special Preposition: filled with)", "Grammar — Voice Change (Prepositional Exception)",
        "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nAt every station sorrowful crowds filled the platform. (Change the voice / বাচ্য পরিবর্তন করো)",
        "Rewrite the following sentence according to the instruction given in brackets:\nAt every station sorrowful crowds filled the platform. (Change the voice)",
        "ইংরেজি উত্তর: At every station the platform was filled with sorrowful crowds. (অথবা: The platform was filled with sorrowful crowds at every station.)\n\nবাংলা ব্যাখ্যা: অত্যন্ত গুরুত্বপূর্ণ ব্যতিক্রম! 'fill' ক্রিয়ার Passive Voice-এ কখনোই 'by' বসে না, সর্বদা **'filled with'** বসে!",
        "At every station the platform was filled with sorrowful crowds.",
        97, "Must-Do Board Classic",
        stepsBn=[
            "Object = 'the platform' (একবচন), Verb = 'filled' (Simple Past) -> 'was filled'।",
            "বিশেষ নিয়ম: 'filled'-এর পর agent-এর আগে 'by' নয়, অবশ্যই Preposition **'with'** বসবে: 'was filled with sorrowful crowds'!",
        ],
        stepsEn=[
            "Simple Past Passive of 'filled' takes the fixed preposition 'with' (NEVER 'by'): 'the platform was filled with sorrowful crowds.'",
        ],
        examinerTipBn="মাধ্যমিকের বিখ্যাত ব্যাকরণ ফাঁদ! 'known to', 'filled with', 'pleased with', 'surprised at'—এই ব্যতিক্রমী Passive Preposition-গুলো মুখস্থ রাখবে ('filled by' লিখলে নম্বর কাটা যাবে!)।",
        examinerTipEn="Classic WBBSE voice trap: NEVER write 'filled by'—always use 'filled with' (like 'known to', 'pleased with', 'covered with').",
        repeatedYears=[2018, 2023, 2026],
    ))

    qs.append(make_q(
        YEAR, "5c-i", "5C(i)", "B", 1, "grammar",
        "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
        "প্রদত্ত তালিকা [put on, give up, give in, bring out] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দের পরিবর্তে বসাও (প্রয়োজনে Tense পরিবর্তন করো):\nNandini has **published** her first novel.",
        "Choose the correct phrasal verb from the list [put on, give up, give in, bring out] to replace the underlined/bold word (changing form where necessary):\nNandini has **published** her first novel.",
        "সঠিক উত্তর: brought out\n\nবাংলা ব্যাখ্যা: 'bring out' অর্থ প্রকাশ করা (publish)। বাক্যে 'has'-এর পর Past Participle (V3) 'published' থাকায় 'bring'-এর V3 রূপ 'brought out' হবে।",
        "brought out",
        94, "Must-Do Board Classic",
        stepsBn=[
            "অর্থ মেলানো: bring out = publish (বই/পত্রিকা প্রকাশ করা)।",
            "Tense/Form মেলানো: 'has published' (Present Perfect -> V3) -> 'brought out'।",
        ],
        stepsEn=[
            "'bring out' = publish; match the past participle after 'has' ('published' -> 'brought out').",
        ],
        repeatedYears=[2019, 2022, 2026],
    ))

    qs.append(make_q(
        YEAR, "5c-ii", "5C(ii)", "B", 1, "grammar",
        "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
        "প্রদত্ত তালিকা [put on, give up, give in, bring out] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দের পরিবর্তে বসাও (প্রয়োজনে Tense পরিবর্তন করো):\nI will **wear** a new dress tomorrow.",
        "Choose the correct phrasal verb from the list [put on, give up, give in, bring out] to replace the underlined/bold word (changing form where necessary):\nI will **wear** a new dress tomorrow.",
        "সঠিক উত্তর: put on\n\nবাংলা ব্যাখ্যা: 'put on' অর্থ পোশাক পরিধান করা (wear)। Modal 'will'-এর পর মূল রূপ 'put on' বসবে।",
        "put on",
        91, "Must-Do Board Classic",
        stepsBn=["অর্থ: put on = wear (পরিধান করা)।", "Modal 'will'-এর পরে V1 (base form) 'put on' অপরিবর্তিত থাকবে।"],
        stepsEn=["'put on' = wear; retain base form after modal 'will'."],
        repeatedYears=[2018, 2026],
    ))

    qs.append(make_q(
        YEAR, "5c-iii", "5C(iii)", "B", 1, "grammar",
        "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
        "প্রদত্ত তালিকা [put on, give up, give in, bring out] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দের পরিবর্তে বসাও (প্রয়োজনে Tense পরিবর্তন করো):\nWe should **abandon** bad habits.",
        "Choose the correct phrasal verb from the list [put on, give up, give in, bring out] to replace the underlined/bold word (changing form where necessary):\nWe should **abandon** bad habits.",
        "সঠিক উত্তর: give up\n\nবাংলা ব্যাখ্যা: 'give up' অর্থ ত্যাগ করা (abandon/stop)। ('give in' অর্থ নতি স্বীকার করা/আত্মসমর্পণ করা, ত্যাগ করা নয়!) Modal 'should'-এর পরে 'give up' বসবে।",
        "give up",
        95, "Must-Do Board Classic",
        stepsBn=["অর্থ: give up = abandon (বদ-অভ্যাস ত্যাগ করা); অন্যদিকে 'give in' = surrender (বশ্যতা স্বীকার করা)।", "Modal 'should'-এর পরে V1 'give up' বসবে।"],
        stepsEn=["'give up' = abandon (do not confuse with 'give in' = surrender); retain base form after 'should'."],
        repeatedYears=[2019, 2023, 2026],
    ))

    qs.append(make_q(
        YEAR, "6-i", "6(i)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(i) The natural home of a plant or an animal (উদ্ভিদ বা প্রাণীর প্রাকৃতিক আবাসস্থল)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(i) The natural home of a plant or an animal",
        "সঠিক উত্তর: habitat (প্রাকৃতিক আবাসস্থল) — অনুচ্ছেদের বাক্যাংশ: 'mounting threats from habitat loss and degradation'.",
        "habitat",
        92, "Must-Do Board Classic",
        stepsBn=["তৃতীয় অনুচ্ছেদে 'habitat loss' শব্দগুচ্ছটি রয়েছে। ২০২৫ সালেও হুবহু একই শব্দ Q6(i)-এ এসেছিল!"],
        stepsEn=["Paragraph 3 contains 'habitat loss'; direct repeat of Madhyamik 2025 Q6(i)!"],
        repeatedYears=[2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "6-ii", "6(ii)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(ii) Variety (বৈচিত্র্য)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(ii) Variety",
        "সঠিক উত্তর: diversity (বৈচিত্র্য) — অনুচ্ছেদের বাক্যাংশ: 'documenting the distribution and diversity of Kingfishers'.",
        "diversity",
        85, "High Priority",
        stepsBn=["দ্বিতীয় অনুচ্ছেদে 'distribution and diversity' কথাটি আছে — 'diversity' অর্থ বৈচিত্র্য (variety)।"],
        stepsEn=["Paragraph 2 states 'distribution and diversity of Kingfishers' — 'diversity' means variety."],
    ))

    qs.append(make_q(
        YEAR, "6-iii", "6(iii)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iii) Preservation (সংরক্ষণ)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iii) Preservation",
        "সঠিক উত্তর: conservation (সংরক্ষণ) — অনুচ্ছেদের বাক্যাংশ: 'Targeted conservation efforts are essential'.",
        "conservation",
        86, "High Priority",
        stepsBn=["তৃতীয় অনুচ্ছেদে আছে: 'Targeted conservation efforts' — 'conservation' অর্থ সংরক্ষণ (preservation)।"],
        stepsEn=["Paragraph 3 mentions 'Targeted conservation efforts' — 'conservation' matches 'preservation'."],
    ))

    qs.append(make_q(
        YEAR, "6-iv", "6(iv)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iv) Famous and respected for outstanding quality (বিশিষ্ট / অসামান্য গুণের জন্য খ্যাতনামা ও শ্রদ্ধেয়)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iv) Famous and respected for outstanding quality",
        "সঠিক উত্তর: eminent (বিশিষ্ট / প্রখ্যাত) — অনুচ্ছেদের বাক্যাংশ: 'eminent conservationist and ornithologist Asad Rahmani'.",
        "eminent",
        88, "High Priority",
        stepsBn=["শেষ অনুচ্ছেদে 'eminent conservationist' কথাটি আছে — 'eminent' অর্থ প্রখ্যাত বা বিশিষ্ট।"],
        stepsEn=["Paragraph 5 refers to 'eminent conservationist and ornithologist Asad Rahmani' — 'eminent' means famous and respected."],
    ))

    # =========================================================================
    # SECTION C — WRITING SKILLS (Q7, Q8, Q9: 30 Marks)
    # =========================================================================
    story_2026_en = (
        "The Greedy Dog\n\n"
        "Once upon a time, a hungry stray dog stole a juicy piece of flesh from a butcher's shop and ran away "
        "to enjoy it in peace. On his way, he had to cross a narrow wooden bridge over a clear, flowing stream. "
        "As he walked across the bridge, he chanced to look down into the shining water and saw his own reflection. "
        "Being foolish, he mistook the shadow for another dog carrying an even bigger piece of flesh in its mouth. "
        "Overcome by greed, he decided to snatch that piece too. He barked fiercely and jumped down into the stream "
        "to attack his imaginary rival. The moment he opened his mouth, his own piece of flesh slipped out and sank "
        "into the deep water. The wet, miserable dog swam ashore, regretting his folly.\n\n"
        "Moral: Greed leads to loss. / Grasp all, lose all."
    )
    qs.append(make_q(
        YEAR, "7", "7", "C", 10, "writing",
        "লিখন দক্ষতা — গল্প লিখন (Story Writing)", "Writing Skills — Story Writing",
        "নিচের সংকেতগুলির সাহায্যে একটি গল্প (প্রায় ১০০ শব্দের মধ্যে) লেখো এবং গল্পটির একটি উপযুক্ত শিরোনাম দাও:\n[A dog crossing a bridge over a stream — a piece of flesh in mouth — sees the image in water — takes it for another dog — becomes greedy — jumps down.]",
        "Write a story (in about 100 words) using the following hints. Give a title to your story:\n[A dog crossing a bridge over a stream — a piece of flesh in mouth — sees the image in water — takes it for another dog — becomes greedy — jumps down.]",
        "বাংলা নির্দেশিকা ও কাঠামো (WBBSE Story Writing Format):\n"
        "• শিরোনাম (Title): গল্পের উপরে স্পষ্ট শিরোনাম — 'The Greedy Dog' (এর জন্য ১–২ নম্বর থাকে!)।\n"
        "• কাল (Tense): গল্প সবসময় **Past Tense**-এ (stole, walked, looked, mistook, jumped, slipped, sank) লিখবে।\n"
        "• নীতিবাক্য (Moral): গল্পের শেষে এক লাইনে 'Moral: Greed leads to loss.' (অথবা 'Grasp all, lose all.') লিখলে পরীক্ষকের দৃষ্টি আকর্ষণ করে এবং পূর্ণ নম্বর মেলে!\n\n"
        "আদর্শ ইংরেজি উত্তর (Model Story):\n" + story_2026_en,
        story_2026_en,
        94, "Must-Do Board Classic",
        stepsBn=[
            "উপযুক্ত শিরোনাম ('The Greedy Dog') দাও।",
            "'Once upon a time...' দিয়ে শুরু করে প্রতিটি সংকেত ধারাবাহিকভাবে Past Tense-এ প্রাণবন্ত ভাষায় সাজাও।",
            "শেষ বাক্যে পরিণতি (নিজের মাংসের টুকরোও হারানো ও অনুশোচনা) লিখে নিচে স্পষ্ট Moral যোগ করো।",
        ],
        stepsEn=[
            "Include a crisp Title at the top, narrate all hints vividly in Past Tense (~115 words), and close with a concise Moral.",
        ],
        examinerTipBn="গল্প লিখনে Title (শিরোনাম) এবং Moral (নীতিবাক্য) কখনোই বাদ দেবে না; এবং Present Tense-এর সংকেতগুলিকে অবশ্যই Past Tense-এ রূপান্তর করবে।",
        examinerTipEn="Always convert present-tense hints into consistent Past Tense and include both a Title and a Moral.",
        repeatedYears=[2017, 2019, 2022, 2026],
    ))

    notice_2026_en = (
        "XYZ HIGH SCHOOL\n"
        "NOTICE\n\n"
        "Ref. No.: SC/2026/08\n"
        "Date: 18th February, 2026\n\n"
        "Grand Magic Show at School\n\n"
        "All students of our school are hereby informed with immense pleasure that our Student Council is going to "
        "organise a thrilling Magic Show performed by the renowned magician P. C. Sarkar (Jr.) next month. "
        "The show will be held on Saturday, 14th March, 2026, from 11:30 a.m. to 1:30 p.m. in the School Auditorium. "
        "It promises to be an enchanting blend of illusion, humour, and wonder for students of all classes.\n\n"
        "Entry tickets are available completely free of cost and can be collected from the respective class teachers "
        "between 5th March and 10th March, 2026. Students are requested to maintain discipline and take their seats by 11:15 a.m.\n\n"
        "Countersigned by\n"
        "Headmaster\n"
        "XYZ High School\n\n"
        "Sd/-\n"
        "Ananya Das\n"
        "Secretary, Student Council"
    )
    qs.append(make_q(
        YEAR, "8", "8", "C", 10, "writing",
        "লিখন দক্ষতা — বিজ্ঞপ্তি লিখন (Notice Writing)", "Writing Skills — Notice Writing",
        "আগামী মাসে এক বিখ্যাত জাদুকর তোমাদের বিদ্যালয়ে আসবেন। ছাত্র সংসদের সম্পাদক (Secretary of the Student Council) হিসেবে ছাত্রছাত্রীদের জন্য একটি বিজ্ঞপ্তি (প্রায় ১০০ শব্দের মধ্যে) লেখো—যাতে জাদু প্রদর্শনীর তারিখ, সময় ও স্থান উল্লেখ থাকবে এবং শ্রেণিশিক্ষকদের কাছ থেকে বিনামূল্যে টিকিট সংগ্রহের কথাও জানানো হবে।",
        "A renowned magician will come to your school next month. As the Secretary of the Student Council, write a notice (in about 100 words) for the students announcing the date, time and place where students can attend the magic show. Mention that tickets are available free of cost from class teachers.",
        "বাংলা নির্দেশিকা ও কাঠামো (WBBSE Notice Format):\n"
        "• সম্পূর্ণ Notice-টি একটি বক্সের মধ্যে সাজিয়ে লেখো।\n"
        "• শীর্ষে: বিদ্যালয়ের নাম -> 'NOTICE' -> বাম দিকে Ref. No. এবং ডান দিকে প্রকাশের তারিখ -> মাঝখানে শিরোনাম ('Grand Magic Show at School')।\n"
        "• আবশ্যিক তথ্য: (১) আগামী মাসের তারিখ (14th March, 2026), (২) সময় (11:30 a.m. to 1:30 p.m.), (৩) স্থান (School Auditorium), এবং (৪) শ্রেণিশিক্ষকদের কাছ থেকে বিনামূল্যে টিকিট সংগ্রহ (free of cost from respective class teachers)।\n"
        "• নিচে বাম দিকে Headmaster-এর Countersignature এবং ডান দিকে Secretary, Student Council-এর স্বাক্ষর।\n\n"
        "আদর্শ ইংরেজি উত্তর (Model Notice):\n" + notice_2026_en,
        notice_2026_en,
        96, "Must-Do Board Classic",
        stepsBn=[
            "প্রশ্নে 'next month' বলা হয়েছে—তাই বিজ্ঞপ্তির তারিখ ফেব্রুয়ারি হলে অনুষ্ঠানের তারিখ অবশ্যই পরের মাস (মার্চ) দেবে!",
            "তারিখ, সময়, স্থান এবং শ্রেণিশিক্ষকদের কাছ থেকে বিনামূল্যে টিকিট পাওয়ার সময়সীমা স্পষ্টভাবে লেখো।",
            "বাম নিচে 'Countersigned by Headmaster' ও ডান নিচে 'Secretary, Student Council' স্বাক্ষর দাও।",
        ],
        stepsEn=[
            "Respect 'next month': date the notice in February and schedule the show in March.",
            "Clearly state date, time, venue, and free ticket collection from class teachers, plus Headmaster's countersignature.",
        ],
        examinerTipBn="প্রশ্নে 'next month' লেখা থাকায় Notice-এর তারিখ ও অনুষ্ঠানের তারিখের মধ্যে মাসের ব্যবধান বজায় রাখা অত্যন্ত জরুরি!",
        examinerTipEn="Make sure the show date actually falls in the month AFTER the notice issue date ('next month').",
        repeatedYears=[2019, 2022, 2024, 2026],
    ))

    letter_2026_en = (
        "22, Park Road\n"
        "Burdwan – 713101\n"
        "10th July, 2026\n\n"
        "Dear Riya,\n\n"
        "I hope you and Aunt and Uncle are doing well. As the monsoon has just arrived, I am writing to advise you "
        "to plant a few saplings every year during the rainy season. With rising global warming, air pollution, and rapid "
        "deforestation, planting trees has become our foremost duty. Trees supply life-giving oxygen, absorb carbon dioxide, "
        "prevent soil erosion, bring rain, and shelter birds and wildlife.\n\n"
        "The rainy season is the best time for tree plantation because regular rainfall keeps the soil soft, moist, and rich "
        "in nutrients. Young saplings strike root quickly without frequent manual watering and enjoy a much higher survival rate. "
        "Let us both plant at least five saplings this monsoon to build a greener, healthier Earth.\n\n"
        "Convey my regards to elders.\n\n"
        "Yours lovingly,\n"
        "Arpita\n\n"
        "[Envelope / Stamp Box]\n"
        "To:\n"
        "Riya Banerjee\n"
        "C/O Mr. Subrata Banerjee\n"
        "College Para, Siliguri – 734001"
    )
    qs.append(make_q(
        YEAR, "9", "9", "C", 10, "writing",
        "লিখন দক্ষতা — ব্যক্তিগত পত্র (Informal Letter)", "Writing Skills — Informal Letter to Cousin",
        "বর্ষাকালে নতুন চারাগাছ রোপণ করার পরামর্শ দিয়ে তোমার তুতো ভাই বা বোনকে একটি চিঠি (প্রায় ১০০ শব্দের মধ্যে) লেখো। চিঠিতে কেন প্রতি বছর গাছ লাগানো উচিত এবং বৃক্ষরোপণের জন্য কেন বর্ষাকালকে বেছে নেওয়া হয়—উভয় কারণ অবশ্যই উল্লেখ করবে।",
        "Write a letter (in about 100 words) to your cousin advising him/her to plant saplings or new plants during the rainy season. Your letter should include reasons why you are advising him/her to plant trees every year and why the rainy season is chosen for tree plantation.",
        "বাংলা নির্দেশিকা ও কাঠামো (WBBSE Personal Letter Format):\n"
        "• উপরের ডান কোণে: প্রেরকের ঠিকানা ও বর্ষাকালের উপযোগী তারিখ (যেমন 10th July, 2026)।\n"
        "• বাম দিকে সম্বোধন: 'Dear Riya,' (তুতো বোন/ভাইয়ের নাম)।\n"
        "• দুটি মূল অংশই স্পষ্টভাবে লিখবে: (১) কেন প্রতি বছর গাছ লাগানো জরুরি (অক্সিজেন, দূষণ ও বিশ্ব উষ্ণায়ন রোধ, ভূমিক্ষয় প্রতিরোধ, জীববৈচিত্র্য রক্ষা), এবং (২) কেন বর্ষাকাল সেরা সময় (নরম ও আর্দ্র মাটি, প্রাকৃতিক বৃষ্টিতে শিকড় সহজে গজানো ও চারা বাঁচার উচ্চ হার)।\n"
        "• নিচের ডান দিকে 'Yours lovingly,' + প্রথম নাম এবং বাম দিকে প্রাপকের ঠিকানা (Stamp Box)।\n\n"
        "আদর্শ ইংরেজি উত্তর (Model Informal Letter):\n" + letter_2026_en,
        letter_2026_en,
        94, "Must-Do Board Classic",
        stepsBn=[
            "উপরে প্রেরকের ঠিকানা ও তারিখ (জুলাই মাস) এবং 'Dear Riya,' দিয়ে শুরু করো।",
            "প্রথম অনুচ্ছেদে প্রতি বছর বৃক্ষরোপণের প্রয়োজনীয়তা (অক্সিজেন, বিশ্ব উষ্ণায়ন ও দূষণ রোধ, ভূমিক্ষয় রোধ) লেখো।",
            "দ্বিতীয় অনুচ্ছেদে বর্ষাকালকে বেছে নেওয়ার বৈজ্ঞানিক কারণ (নরম-ভেজা মাটি, প্রাকৃতিক বৃষ্টি ও চারার বেঁচে থাকার উচ্চ হার) ব্যাখ্যা করো।",
            "শেষে ভালোবাসা জানিয়ে প্রথম নাম এবং নিচে বামদিকে প্রাপকের ঠিকানার বক্স (Stamp Box) দাও।",
        ],
        stepsEn=[
            "Follow full WBBSE informal letter format (sender address & July date, salutation, two crisp paragraphs covering BOTH required reasons, warm close + first name, recipient stamp box).",
        ],
        examinerTipBn="চিঠিতে দুটি আলাদা বিষয় ('কেন প্রতি বছর গাছ লাগাবে' এবং 'কেন বর্ষাকাল উপযুক্ত') স্পষ্টভাবে দুটি ছোট অনুচ্ছেদে লিখলে পরীক্ষকের চোখে পড়া সহজ হয়।",
        examinerTipEn="Dedicate one concise paragraph to WHY we must plant trees every year and a second to WHY the rainy season is ideal.",
        repeatedYears=[2017, 2020, 2022, 2024, 2026],
    ))

    return make_paper(YEAR, qs)
