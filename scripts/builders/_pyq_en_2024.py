# -*- coding: utf-8 -*-
"""WBBSE Madhyamik 2024 English (Second Language) — Complete 90-Mark Solved Paper Builder."""

from _pyq_english_common import make_paper, make_q

YEAR = 2024

PROSE_PASSAGE_2024 = (
    "1. Read the passage carefully and answer the questions that follow:\n"
    "[From 'Father's Help' (Unit 3) — R. K. Narayan]\n\n"
    "As he entered the school gate, an idea occurred to him. He would deliver the letter to the headmaster "
    "at the end of the day. There was a chance Samuel might do something during the course of the day to justify the letter.\n\n"
    "Swami stood at the entrance to his class. Samuel was teaching arithmetic. He looked at Swami. "
    "Swami hoped Samuel would scold him severely.\n"
    "\"You are half an hour late,\" Samuel said.\n"
    "\"I have a headache, sir,\" Swami said.\n"
    "\"Then why did you come at all?\"\n"
    "This was an unexpected question from Samuel. Swami said, \"My father said I shouldn't miss school, sir.\"\n"
    "Samuel looked impressed. \"Your father is quite right. We want more parents like him.\"\n"
    "\"Oh, you poor man!\" Swami thought, \"You don't know what my father has done to you.\"\n"
    "\"All right, go to your seat.\"\n\n"
    "Swami sat down, feeling sad. He had never met anyone as good as Samuel.\n"
    "The teacher was inspecting the home lessons.\n"
    "To Swami's thinking, this was the time when Samuel got most angry. But today Samuel appeared very gentle.\n"
    "\"Swaminathan, where is your homework?\"\n"
    "\"I have not done my homework, sir,\" Swami said."
)

POEM_PASSAGE_2024 = (
    "2. Read the poem and answer the questions that follow:\n"
    "[From 'My Own True Family' — Ted Hughes]\n\n"
    "Once I crept in an oakwood — I was looking for a stag.\n"
    "I met an old woman there — all knobbly stick and rag.\n"
    "She said: 'I have your secret here inside my little bag.'\n\n"
    "Then she began to cackle and I began to quake.\n"
    "She opened up her little bag and I came twice awake —\n"
    "Surrounded by a staring tribe and me tied to a stake.\n\n"
    "They said: 'We are the oak-trees and your own true family.\n"
    "We are chopped down, we are torn up, you do not blink an eye.\n"
    "Unless you make a promise now — now you are going to die.'\n\n"
    "'Whenever you see an oak-tree felled, swear now you will plant two.\n"
    "Unless you swear the black oak bark will wrinkle over you\n"
    "And root you among the oaks where you were born but never grew.'\n\n"
    "This was my dream beneath the boughs, the dream that altered me.\n"
    "When I came out of the oakwood, back to human company,\n"
    "My walk was the walk of a human child, but my heart was a tree."
)

UNSEEN_PASSAGE_2024 = (
    "3. Read the passage carefully and answer the questions that follow:\n\n"
    "The neglected irrigation canal passing through the heart of the Champdani town has become a matter of great concern "
    "for the residents. It is posing a threat to the environment of the town. The heavily-silted irrigation canal with "
    "practically no flow of water except during monsoons, is full of weeds, dirt and filth. Stagnation of water at "
    "different pockets of the irrigation canal has become a favourable breeding ground for mosquitoes, flies and rodents.\n\n"
    "Moreover during the high tide and monsoons, when the Hooghly river is in a spate, the lock gates of the DVC irrigation "
    "canal are opened to allow back flow of water. The heavily-silted irrigation canal, with no capacity to hold excess flow "
    "of water, overflows, inundating a large part of Champdani town.\n\n"
    "The drainage system fails to empty since the irrigation canal water finds its way into the residential areas through "
    "drains. The local civic body Chairman, Mr. Suresh Mishra, said, \"The canal has been neglected for years. Intensive "
    "dredging must be conducted to restore the irrigation canal to its original depth. The dense layer of weeds, filth and "
    "dirt needs to be cleared off to stop stagnation of water. The DVC needs to pay attention towards the repairing and "
    "maintenance of the canal and lock gates so that they can withstand the massive water pressure during monsoons when "
    "the Hooghly river is in a spate.\""
)


def build_2024() -> dict:
    qs = []

    # =========================================================================
    # SECTION A — SEEN PROSE (Q1: 12 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "1a-a", "1A(a)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Swami decided to deliver the letter to the headmaster — (স্বামী প্রধান শিক্ষককে চিঠিটি কখন দেওয়ার সিদ্ধান্ত নিল?)",
        "Write the correct alternative in the given space to complete the sentence: Swami decided to deliver the letter to the headmaster —",
        "(iii) at the end of the day (দিনের শেষে / ছুটির সময়)",
        "(iii) at the end of the day",
        85, "High Priority",
        passage=PROSE_PASSAGE_2024,
        optionsBn=["(i) in the lunch break (টিফিনের সময়)", "(ii) after the assembly (প্রার্থনা সভার পর)", "(iii) at the end of the day (দিনের শেষে)", "(iv) as soon as possible (যত তাড়াতাড়ি সম্ভব)"],
        optionsEn=["(i) in the lunch break", "(ii) after the assembly", "(iii) at the end of the day", "(iv) as soon as possible"],
        correctOptionIndex=2,
        stepsBn=["পাঠ্যাংশের দ্বিতীয় বাক্যেই স্পষ্ট আছে: 'He would deliver the letter to the headmaster at the end of the day.'"],
        stepsEn=["Sentence 2 directly states: 'He would deliver the letter to the headmaster at the end of the day.'"],
        repeatedYears=[2019, 2024],
    ))

    qs.append(make_q(
        YEAR, "1a-b", "1A(b)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Samuel got most angry while he — (স্যামুয়েল কখন সবচেয়ে বেশি রেগে যেতেন?)",
        "Write the correct alternative in the given space to complete the sentence: Samuel got most angry while he —",
        "(ii) checked the homework (বাড়ির কাজ পরীক্ষা করার সময়) — পাঠ্যাংশে 'inspecting the home lessons' বলা হয়েছে।",
        "(ii) checked the homework",
        86, "High Priority",
        optionsBn=["(i) taught the class (ক্লাসে পড়ানোর সময়)", "(ii) checked the homework (বাড়ির কাজ দেখার সময়)", "(iii) corrected mistakes in the classwork (শ্রেণিকাজের ভুল সংশোধনের সময়)", "(iv) checked the handwriting (হাতের লেখা দেখার সময়)"],
        optionsEn=["(i) taught the class", "(ii) checked the homework", "(iii) corrected mistakes in the classwork", "(iv) checked the handwriting"],
        correctOptionIndex=1,
        stepsBn=["পাঠ্যাংশে আছে: 'The teacher was inspecting the home lessons. To Swami's thinking, this was the time when Samuel got most angry.'"],
        stepsEn=["The text says inspecting 'home lessons' (homework) was 'the time when Samuel got most angry.'"],
        repeatedYears=[2019, 2024],
    ))

    qs.append(make_q(
        YEAR, "1a-c", "1A(c)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: When Swami stood at the entrance of his class, Samuel was teaching — (স্বামী যখন শ্রেণিকক্ষের দরজায় দাঁড়াল, স্যামুয়েল তখন কী পড়াচ্ছিলেন?)",
        "Write the correct alternative in the given space to complete the sentence: When Swami stood at the entrance of his class, Samuel was teaching —",
        "(i) Mathematics (গণিত) — পাঠ্যাংশে 'arithmetic' (পাটিগণিত) বলা হয়েছে, যা গণিতেরই শাখা।",
        "(i) Mathematics",
        84, "High Priority",
        optionsBn=["(i) Mathematics (গণিত)", "(ii) History (ইতিহাস)", "(iii) English (ইংরেজি)", "(iv) Geography (ভূগোল)"],
        optionsEn=["(i) Mathematics", "(ii) History", "(iii) English", "(iv) Geography"],
        correctOptionIndex=0,
        stepsBn=["পাঠ্যাংশে বলা হয়েছে 'Samuel was teaching arithmetic.' পাটিগণিত (arithmetic) গণিতের (Mathematics) অংশ।"],
        stepsEn=["The text says 'Samuel was teaching arithmetic', which is a branch of Mathematics."],
        repeatedYears=[2019, 2024],
    ))

    qs.append(make_q(
        YEAR, "1a-d", "1A(d)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Swami gave the excuse of headache for — (স্বামী কিসের অজুহাত হিসেবে মাথাব্যথার কথা বলেছিল?)",
        "Write the correct alternative in the given space to complete the sentence: Swami gave the excuse of headache for —",
        "(iv) arriving in school half an hour late that day (সেদিন আধ ঘণ্টা দেরিতে স্কুলে পৌঁছানোর জন্য)",
        "(iv) arriving in school half an hour late that day",
        83, "High Priority",
        optionsBn=[
            "(i) being absent from class the previous day (আগের দিন অনুপস্থিত থাকার জন্য)",
            "(ii) his irregularity in attendance last week (গত সপ্তাহের অনিয়মিত উপস্থিতির জন্য)",
            "(iii) protecting his father from Samuel's anger (স্যামুয়েলের রাগ থেকে বাবাকে বাঁচাতে)",
            "(iv) arriving in school half an hour late that day (সেদিন আধ ঘণ্টা দেরিতে স্কুলে আসার জন্য)",
        ],
        optionsEn=[
            "(i) being absent from class the previous day",
            "(ii) his irregularity in attendance last week",
            "(iii) protecting his father from Samuel's anger",
            "(iv) arriving in school half an hour late that day",
        ],
        correctOptionIndex=3,
        stepsBn=["স্যামুয়েল বললেন 'You are half an hour late', যার উত্তরে স্বামী অজুহাত দিল 'I have a headache, sir.'"],
        stepsEn=["When Samuel pointed out 'You are half an hour late', Swami immediately offered the excuse 'I have a headache, sir.'"],
        repeatedYears=[2019, 2024],
    ))

    qs.append(make_q(
        YEAR, "1a-e", "1A(e)", "A-Seen", 1, "mcq",
        "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: \"We want more parents like him.\" Here \"him\" refers to — (এখানে 'him' বলতে কাকে বোঝানো হয়েছে?)",
        "Write the correct alternative in the given space to complete the sentence: \"We want more parents like him.\" Here \"him\" refers to —",
        "(iii) Swami's father (স্বামীর বাবা)",
        "(iii) Swami's father",
        84, "High Priority",
        optionsBn=["(i) The headmaster (প্রধান শিক্ষক)", "(ii) Samuel (স্যামুয়েল)", "(iii) Swami's father (স্বামীর বাবা)", "(iv) Samuel's father (স্যামুয়েলের বাবা)"],
        optionsEn=["(i) The headmaster", "(ii) Samuel", "(iii) Swami's father", "(iv) Samuel's father"],
        correctOptionIndex=2,
        stepsBn=["স্যামুয়েল স্বামীর বাবার প্রশংসা করে বলেন: 'Your father is quite right. We want more parents like him.' — তাই 'him' = Swami's father।"],
        stepsEn=["Samuel says 'Your father is quite right. We want more parents like him.' Hence 'him' refers to Swami's father."],
        repeatedYears=[2019, 2024],
    ))

    qs.append(make_q(
        YEAR, "1b-i", "1B(i)", "A-Seen", 1, "fill",
        "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
        "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: An idea occurred to Swami when ____________________.",
        "Complete the following sentence with information from the text: An idea occurred to Swami when ____________________.",
        "he entered the school gate. (সে যখন বিদ্যালয়ের গেট দিয়ে প্রবেশ করল, তখন তার মাথায় একটি বুদ্ধি এল।)",
        "he entered the school gate.",
        80, "High Priority",
        stepsBn=["পাঠ্যাংশের প্রথম বাক্য: 'As he entered the school gate, an idea occurred to him.'"],
        stepsEn=["Direct from line 1: 'As he entered the school gate, an idea occurred to him.'"],
        repeatedYears=[2019, 2024],
    ))

    qs.append(make_q(
        YEAR, "1b-ii", "1B(ii)", "A-Seen", 1, "fill",
        "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
        "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: Swami decided to deliver the letter to the headmaster at the end of the day because ____________________.",
        "Complete the following sentence with information from the text: Swami decided to deliver the letter to the headmaster at the end of the day because ____________________.",
        "there was a chance Samuel might do something during the course of the day to justify the letter. (কারণ সারাদিনের মধ্যে স্যামুয়েল এমন কিছু করতে পারতেন যাতে চিঠির অভিযোগটি ন্যায্য প্রমাণিত হয়।)",
        "there was a chance Samuel might do something during the course of the day to justify the letter.",
        86, "High Priority",
        stepsBn=["প্রথম অনুচ্ছেদের শেষ বাক্য থেকেই সরাসরি কারণটি লিখতে হবে।"],
        stepsEn=["Sentence 3 of paragraph 1 states the exact reason: 'There was a chance Samuel might do something during the course of the day to justify the letter.'"],
        repeatedYears=[2019, 2024],
    ))

    qs.append(make_q(
        YEAR, "1b-iii", "1B(iii)", "A-Seen", 1, "fill",
        "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
        "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: Samuel was impressed with Swami's father for ____________________.",
        "Complete the following sentence with information from the text: Samuel was impressed with Swami's father for ____________________.",
        "saying that Swami should not miss school (even though he had a headache). (মাথাব্যথা থাকা সত্ত্বেও স্বামী যেন স্কুল কামাই না করে তা বলার জন্য স্যামুয়েল স্বামীর বাবার ওপর মুগ্ধ হয়েছিলেন।)",
        "saying that Swami should not miss school (even though he had a headache).",
        84, "High Priority",
        stepsBn=["Preposition 'for'-এর পরে Verb-এর সঙ্গে '-ing' (Gerund) বসে — তাই 'saying that Swami should not miss school' অথবা 'insisting that Swami should not miss school' লেখাই ব্যাকরণগতভাবে নিখুঁত।"],
        stepsEn=["Because the stem ends with preposition 'for', follow with a gerund phrase: 'saying/insisting that Swami should not miss school.'"],
        examinerTipBn="শূন্যস্থানের আগে 'for' থাকলে সবসময় verb+ing (gerund) দিয়ে বাক্য সম্পূর্ণ করবে।",
        examinerTipEn="After the preposition 'for', always continue with a gerund (-ing) form so the completed sentence is grammatically seamless.",
        repeatedYears=[2019, 2024],
    ))

    qs.append(make_q(
        YEAR, "1c-i", "1C(i)", "A-Seen", 2, "tf",
        "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং পাঠ্যাংশ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nSwami felt sympathy for Samuel when he appreciated Swami's father for sending Swami to school. (স্যামুয়েল যখন স্বামীকে স্কুলে পাঠানোর জন্য স্বামীর বাবার প্রশংসা করলেন, তখন স্যামুয়েলের প্রতি স্বামীর সহানুভূতি জাগল।)",
        "State whether the statement is 'True' (T) or 'False' (F) and provide a supporting sentence/phrase from the passage:\nSwami felt sympathy for Samuel when he appreciated Swami's father for sending Swami to school.",
        "উত্তর: T (সত্য)\nSupporting Statement: \"Oh, you poor man!\" Swami thought, \"You don't know what my father has done to you.\"\n\nবাংলা ব্যাখ্যা: স্যামুয়েল স্বামীর বাবার প্রশংসা করলে স্বামী মনে মনে দুঃখ ও সহানুভূতি বোধ করে ভাবল—'আহা বেচারা মানুষ! আপনি জানেন না আমার বাবা আপনার বিরুদ্ধে কী করেছেন!'",
        "T (True)\nSupporting Statement: \"Oh, you poor man!\" Swami thought, \"You don't know what my father has done to you.\"",
        88, "Must-Do Board Classic",
        stepsBn=["'Oh, you poor man!' উক্তিটি স্যামুয়েলের প্রতি স্বামীর গভীর সহানুভূতি ও অনুশোচনার প্রমাণ -> True (T)।"],
        stepsEn=["Swami's inner exclamation '\"Oh, you poor man!\"' clearly proves his sympathy for Samuel -> True (T)."],
        repeatedYears=[2019, 2024],
    ))

    qs.append(make_q(
        YEAR, "1c-ii", "1C(ii)", "A-Seen", 2, "tf",
        "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং পাঠ্যাংশ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nSamuel appeared very angry as he was inspecting the home lessons on the day Swami came late to his class. (যেদিন স্বামী দেরিতে ক্লাসে এল, সেদিন বাড়ির কাজ দেখার সময় স্যামুয়েলকে খুব রাগান্বিত দেখাচ্ছিল।)",
        "State whether the statement is 'True' (T) or 'False' (F) and provide a supporting sentence/phrase from the passage:\nSamuel appeared very angry as he was inspecting the home lessons on the day Swami came late to his class.",
        "উত্তর: F (মিথ্যা)\nSupporting Statement: \"But today Samuel appeared very gentle.\" (অথবা সম্পূর্ণ অংশ: \"To Swami's thinking, this was the time when Samuel got most angry. But today Samuel appeared very gentle.\")\n\nবাংলা ব্যাখ্যা: সাধারণত বাড়ির কাজ দেখার সময় স্যামুয়েল রেগে যেতেন, কিন্তু সেদিন তাঁকে অত্যন্ত কোমল বা শান্ত (very gentle) দেখাচ্ছিল।",
        "F (False)\nSupporting Statement: \"To Swami's thinking, this was the time when Samuel got most angry. But today Samuel appeared very gentle.\"",
        87, "High Priority",
        stepsBn=["পাঠ্যাংশের শেষ দিকে স্পষ্ট আছে যে সেদিন স্যামুয়েল মোটেই রেগে ছিলেন না, বরং 'very gentle' ছিলেন -> False (F)।"],
        stepsEn=["The text contrasts Samuel's usual anger with that day: 'But today Samuel appeared very gentle.' -> False (F)."],
        repeatedYears=[2019, 2024],
    ))

    # =========================================================================
    # SECTION A — SEEN POEM (Q2: 8 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "2a-a", "2A(a)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — My Own True Family", "Seen Poem — My Own True Family",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The poet crept in — (কবি চুপিচুপি কোথায় ঢুকেছিলেন?)",
        "Tick the correct alternative to complete the sentence: The poet crept in —",
        "(iv) an oakwood (একটি ওক বনে)",
        "(iv) an oakwood",
        84, "High Priority",
        passage=POEM_PASSAGE_2024,
        optionsBn=["(i) a garden (একটি বাগানে)", "(ii) a burrow (একটি গর্তে)", "(iii) an orchard (একটি ফলের বাগানে)", "(iv) an oakwood (একটি ওক বনে)"],
        optionsEn=["(i) a garden", "(ii) a burrow", "(iii) an orchard", "(iv) an oakwood"],
        correctOptionIndex=3,
        stepsBn=["কবিতার প্রথম লাইনেই আছে: 'Once I crept in an oakwood — I was looking for a stag.'"],
        stepsEn=["Line 1 directly states: 'Once I crept in an oakwood — I was looking for a stag.'"],
        repeatedYears=[2019, 2024],
    ))

    qs.append(make_q(
        YEAR, "2a-b", "2A(b)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — My Own True Family", "Seen Poem — My Own True Family",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The old woman appeared to be — (বৃদ্ধা মহিলাটিকে কেমন দেখাচ্ছিল?)",
        "Tick the correct alternative to complete the sentence: The old woman appeared to be —",
        "(ii) unsteady (নড়বড়ে / অস্থির) — 'all knobbly stick and rag' থেকে বোঝা যায় তিনি গাঁটযুক্ত লাঠির ওপর ভর দিয়ে নড়বড়ে অবস্থায় ছিলেন।",
        "(ii) unsteady",
        88, "Must-Do Board Classic",
        optionsBn=["(i) unjust (অন্যায়কারী)", "(ii) unsteady (নড়বড়ে / অস্থির)", "(iii) unmindful (অমনোযোগী)", "(iv) unfortunate (দুর্ভাগা)"],
        optionsEn=["(i) unjust", "(ii) unsteady", "(iii) unmindful", "(iv) unfortunate"],
        correctOptionIndex=1,
        stepsBn=["WBBSE Bliss পাঠ্যবইয়ের Word Nest ও কবিতার দ্বিতীয় লাইন ('all knobbly stick and rag') অনুযায়ী লাঠিতে ভর দিয়ে দাঁড়ানো বৃদ্ধাটি ছিলেন দুর্বল ও নড়বড়ে (unsteady)।"],
        stepsEn=["'all knobbly stick and rag' portrays a frail old woman leaning on a knotted walking stick, appearing physically unsteady."],
        repeatedYears=[2019, 2024],
    ))

    qs.append(make_q(
        YEAR, "2a-c", "2A(c)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — My Own True Family", "Seen Poem — My Own True Family",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: \"You do not blink an eye\" — এই অভিব্যক্তিটি বোঝায় যে মানুষ —",
        "Tick the correct alternative to complete the sentence: \"You do not blink an eye\" — the expression suggests that human beings are —",
        "(i) indifferent (উদাসীন) — ওক গাছ কেটে উপড়ে ফেললেও মানুষ চোখের পলক পর্যন্ত ফেলে না, অর্থাৎ সম্পূর্ণ উদাসীন থাকে।",
        "(i) indifferent",
        90, "Must-Do Board Classic",
        optionsBn=["(i) indifferent (উদাসীন)", "(ii) aggressive (আক্রমণাত্মক)", "(iii) caring (যত্নশীল)", "(iv) alert (সতর্ক)"],
        optionsEn=["(i) indifferent", "(ii) aggressive", "(iii) caring", "(iv) alert"],
        correctOptionIndex=0,
        stepsBn=["'not blink an eye' একটি বাগধারা, যার অর্থ কোনো মর্মান্তিক ঘটনা দেখেও কোনো প্রতিক্রিয়া বা সহানুভূতি না দেখানো — অর্থাৎ উদাসীন (indifferent) থাকা।"],
        stepsEn=["The idiom 'not blink an eye' denotes showing zero shock, concern, or sympathy—meaning human beings are indifferent."],
        repeatedYears=[2019, 2024],
    ))

    qs.append(make_q(
        YEAR, "2a-d", "2A(d)", "A-Seen", 1, "mcq",
        "পঠিত কবিতা — My Own True Family", "Seen Poem — My Own True Family",
        "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The poem explores the theme of — (কবিতাটির মূল বিষয়বস্তু কী?)",
        "Tick the correct alternative to complete the sentence: The poem explores the theme of —",
        "(iii) the integral relationship between human beings and nature (মানুষ ও প্রকৃতির অবিচ্ছেদ্য সম্পর্ক)",
        "(iii) the integral relationship between human beings and nature",
        89, "Must-Do Board Classic",
        optionsBn=[
            "(i) conservation of forest and wild animals (অরণ্য ও বন্যপ্রাণী সংরক্ষণ)",
            "(ii) dreams and realities in the life of modern human beings (আধুনিক মানুষের জীবনে স্বপ্ন ও বাস্তবতা)",
            "(iii) the integral relationship between human beings and nature (মানুষ ও প্রকৃতির অবিচ্ছেদ্য সম্পর্ক)",
            "(iv) insecurities and ailments of an old woman (এক বৃদ্ধার নিরাপত্তাহীনতা ও অসুস্থতা)",
        ],
        optionsEn=[
            "(i) conservation of forest and wild animals",
            "(ii) dreams and realities in the life of modern human beings",
            "(iii) the integral relationship between human beings and nature",
            "(iv) insecurities and ailments of an old woman",
        ],
        correctOptionIndex=2,
        stepsBn=["ওক গাছগুলি নিজেদের মানুষের 'own true family' বলে এবং শেষে কবির হৃদয় বৃক্ষের হৃদয়ে পরিণত হয় — এটি মানুষ ও প্রকৃতির গভীর অবিচ্ছেদ্য সম্পর্কের (integral relationship) প্রতীক।"],
        stepsEn=["By calling trees humanity's 'own true family' and turning the poet's heart into a tree, Ted Hughes explores the integral bond between humans and nature."],
        repeatedYears=[2019, 2024],
    ))

    qs.append(make_q(
        YEAR, "2b-i", "2B(i)", "A-Seen", 2, "short",
        "পঠিত কবিতা — My Own True Family", "Seen Poem — My Own True Family",
        "প্রশ্নটির উত্তর দাও: How did the oak-trees threaten the poet if he failed to promise to plant two oak-trees in place of every felled oak-tree? (প্রতিটি কাটা ওক গাছের বদলে দুটি গাছ লাগানোর প্রতিশ্রুতি না দিলে ওক গাছেরা কবিকে কীভাবে হুমকি দিয়েছিল?)",
        "Answer the following question: How did the oak-trees threaten the poet if he failed to promise to plant two oak-trees in place of every felled oak-tree?",
        "ইংরেজি উত্তর: The oak-trees threatened the poet that if he failed to swear to plant two oak-trees whenever he saw one felled, he would die, and the black oak bark would wrinkle over him and root him among the oaks where he was born but never grew.\n\nবাংলা ব্যাখ্যা: ওক গাছেরা হুমকি দিয়েছিল যে কবি প্রতিশ্রুতি না করলে তাঁর মৃত্যু হবে এবং কালো ওক গাছের বাকল তাঁর শরীর ঢেকে দিয়ে তাঁকে ওক বনের মাটিতে শিকড় গেড়ে আটকে রাখবে, যেখানে তাঁর জন্ম হলেও তিনি কখনো বেড়ে ওঠেননি।",
        "The oak-trees threatened the poet that if he failed to swear to plant two oak-trees whenever he saw one felled, he would die, and the black oak bark would wrinkle over him and root him among the oaks where he was born but never grew.",
        94, "Must-Do Board Classic",
        stepsBn=["কবিতার চতুর্থ স্তবক থেকে মূল হুমকিটি পরোক্ষ উক্তিতে (Past Tense: 'would wrinkle over him', 'would root him') গুছিয়ে লেখো।"],
        stepsEn=["Convert lines 11–12 into indirect past tense: 'the black oak bark would wrinkle over him and root him among the oaks where he was born but never grew.'"],
        examinerTipBn="'Unless you swear' অংশের ভবিষ্যৎ কাল ('will wrinkle') প্রশ্নের অতীত কালের ('How did... threaten') সঙ্গে মিলিয়ে অবশ্যই 'would wrinkle' ও 'would root' করবে।",
        examinerTipEn="Maintain tense agreement: since the question uses past tense ('did... threaten'), convert 'will wrinkle' to 'would wrinkle'.",
        repeatedYears=[2019, 2024],
    ))

    qs.append(make_q(
        YEAR, "2b-ii", "2B(ii)", "A-Seen", 2, "short",
        "পঠিত কবিতা — My Own True Family", "Seen Poem — My Own True Family",
        "প্রশ্নটির উত্তর দাও: How did the dream alter the poet? (স্বপ্নটি কবিকে কীভাবে বদলে দিয়েছিল?)",
        "Answer the following question: How did the dream alter the poet?",
        "ইংরেজি উত্তর: The dream deeply transformed the poet's inner self by awakening his sense of kinship with trees. When he came out of the oakwood back to human company, his walk remained that of a human child, but his heart became that of a tree.\n\nবাংলা ব্যাখ্যা: স্বপ্নটি কবির অন্তরকে গভীরভাবে বদলে দিয়েছিল এবং প্রকৃতির প্রতি তাঁর আত্মীয়তাবোধ জাগিয়ে তুলেছিল। ওক বন থেকে মানুষের সমাজে ফিরে আসার পর তাঁর হাঁটাচলা মানবশিশুর মতো থাকলেও তাঁর হৃদয় হয়ে উঠেছিল একটি বৃক্ষের হৃদয়।",
        "The dream deeply transformed the poet's inner self by awakening his sense of kinship with trees. When he came out of the oakwood back to human company, his walk remained that of a human child, but his heart became that of a tree.",
        95, "Must-Do Board Classic",
        stepsBn=["শেষ স্তবকের মূল ভাবনাটি ('walk of a human child, but my heart was a tree') তৃতীয় পুরুষে ('his walk... his heart') লেখো।"],
        stepsEn=["Paraphrase the final stanza in third person: outwardly his walk was that of a human child, but inwardly his heart had become a tree."],
        repeatedYears=[2019, 2024],
    ))

    # =========================================================================
    # SECTION A — UNSEEN PASSAGE (Q3: 20 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "3a-i", "3A(i)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — চাঁপদানি শহরের অবহেলিত সেচখাল", "Unseen Passage — Neglected Irrigation Canal of Champdani",
        "সঠিক উত্তরটি বেছে নাও: The passage is about — (অনুচ্ছেদটি কী বিষয়ে রচিত?)",
        "Tick the right answer: The passage is about —",
        "(d) the impact of a neglected canal on Champdani (চাঁপদানি শহরের ওপর একটি অবহেলিত খালের প্রভাব)",
        "(d) the impact of a neglected canal on Champdani",
        82, "High Priority",
        passage=UNSEEN_PASSAGE_2024,
        optionsBn=[
            "(a) a neglected irrigation canal of DVC (ডিভিসি-র একটি অবহেলিত সেচখাল)",
            "(b) the town Champdani and its residents (চাঁপদানি শহর ও তার বাসিন্দারা)",
            "(c) the drainage system of Champdani (চাঁপদানির নিকাশি ব্যবস্থা)",
            "(d) the impact of a neglected canal on Champdani (চাঁপদানির ওপর একটি অবহেলিত খালের প্রভাব)",
        ],
        optionsEn=[
            "(a) a neglected irrigation canal of DVC",
            "(b) the town Champdani and its residents",
            "(c) the drainage system of Champdani",
            "(d) the impact of a neglected canal on Champdani",
        ],
        correctOptionIndex=3,
        stepsBn=["পুরো অনুচ্ছেদে চাঁপদানি শহরের ওপর অবহেলিত খালটির পরিবেশগত ক্ষতি, মশা-মাছির বংশবিস্তার, বন্যা ও নিকাশি বিপর্যয়ের প্রভাব বর্ণনা করা হয়েছে।"],
        stepsEn=["The entire passage describes how the neglected canal damages Champdani's environment, drainage, and residential areas."],
    ))

    qs.append(make_q(
        YEAR, "3a-ii", "3A(ii)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — চাঁপদানি শহরের অবহেলিত সেচখাল", "Unseen Passage — Neglected Irrigation Canal of Champdani",
        "সঠিক উত্তরটি বেছে নাও: Residents of the town are concerned that the canal is becoming — (শহরের বাসিন্দারা উদ্বিগ্ন কারণ খালটি কীসে পরিণত হচ্ছে?)",
        "Tick the right answer: Residents of the town are concerned that the canal is becoming —",
        "(b) a threat to the environment of the town (শহরের পরিবেশের পক্ষে এক বিপদ)",
        "(b) a threat to the environment of the town",
        78, "Important",
        optionsBn=[
            "(a) useless for transportation within the town (শহরের পরিবহণের অনুপযোগী)",
            "(b) a threat to the environment of the town (শহরের পরিবেশের পক্ষে এক বিপদ)",
            "(c) dry throughout the year irrespective of seasons (সারা বছর শুষ্ক)",
            "(d) more useful for irrigation only during the monsoons (শুধু বর্ষায় সেচের উপযোগী)",
        ],
        optionsEn=[
            "(a) useless for transportation within the town",
            "(b) a threat to the environment of the town",
            "(c) dry throughout the year irrespective of seasons",
            "(d) more useful for irrigation only during the monsoons",
        ],
        correctOptionIndex=1,
        stepsBn=["প্রথম অনুচ্ছেদের দ্বিতীয় বাক্যেই আছে: 'It is posing a threat to the environment of the town.'"],
        stepsEn=["Paragraph 1 sentence 2 directly states: 'It is posing a threat to the environment of the town.'"],
    ))

    qs.append(make_q(
        YEAR, "3a-iii", "3A(iii)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — চাঁপদানি শহরের অবহেলিত সেচখাল", "Unseen Passage — Neglected Irrigation Canal of Champdani",
        "সঠিক উত্তরটি বেছে নাও: The canal has become a favourable breeding ground for mosquitoes, flies and rodents because — (খালটি মশা, মাছি ও ইঁদুরের অনুকূল প্রজননস্থল হয়ে উঠেছে কারণ —)",
        "Tick the right answer: The canal has become a favourable breeding ground for mosquitoes, flies and rodents because —",
        "(d) there is stagnant water in different pockets (বিভিন্ন অংশে জল জমে থাকায়)",
        "(d) there is stagnant water in different pockets",
        81, "High Priority",
        optionsBn=[
            "(a) there is no water in the canal (খালে কোনো জল নেই)",
            "(b) the canal is full of dirt and filth (খালটি নোংরা ও আবর্জনায় পূর্ণ)",
            "(c) the canal overflows during monsoons (বর্ষায় খাল উপচে পড়ে)",
            "(d) there is stagnant water in different pockets (বিভিন্ন অংশে জল বদ্ধ হয়ে আছে)",
        ],
        optionsEn=[
            "(a) there is no water in the canal",
            "(b) the canal is full of dirt and filth",
            "(c) the canal overflows during monsoons",
            "(d) there is stagnant water in different pockets",
        ],
        correctOptionIndex=3,
        stepsBn=["প্রথম অনুচ্ছেদের শেষ বাক্য: 'Stagnation of water at different pockets of the irrigation canal has become a favourable breeding ground for mosquitoes, flies and rodents.'"],
        stepsEn=["The last line of paragraph 1 explicitly attributes breeding to 'Stagnation of water at different pockets of the irrigation canal'."],
    ))

    qs.append(make_q(
        YEAR, "3a-iv", "3A(iv)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — চাঁপদানি শহরের অবহেলিত সেচখাল", "Unseen Passage — Neglected Irrigation Canal of Champdani",
        "সঠিক উত্তরটি বেছে নাও: The canal was dug for the purpose of — (খালটি কী উদ্দেশ্যে খনন করা হয়েছিল?)",
        "Tick the right answer: The canal was dug for the purpose of —",
        "(b) irrigation (জলসেচ)",
        "(b) irrigation",
        76, "Important",
        optionsBn=["(a) drainage (নিকাশি)", "(b) irrigation (জলসেচ)", "(c) drinking water (পানীয় জল)", "(d) transportation (পরিবহণ)"],
        optionsEn=["(a) drainage", "(b) irrigation", "(c) drinking water", "(d) transportation"],
        correctOptionIndex=1,
        stepsBn=["বারবার খালটিকে 'irrigation canal' (সেচখাল) বলা হয়েছে, অর্থাৎ এটি জলসেচের উদ্দেশ্যে খনন করা হয়েছিল।"],
        stepsEn=["The text consistently refers to it as an 'irrigation canal'."],
    ))

    qs.append(make_q(
        YEAR, "3a-v", "3A(v)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — চাঁপদানি শহরের অবহেলিত সেচখাল", "Unseen Passage — Neglected Irrigation Canal of Champdani",
        "সঠিক উত্তরটি বেছে নাও: The siltation at the canal-bed caused — (খালের তলদেশে পলি জমার ফলে কী ঘটেছে?)",
        "Tick the right answer: The siltation at the canal-bed caused —",
        "(b) loss of capacity to hold water (জল ধারণক্ষমতা হ্রাস)",
        "(b) loss of capacity to hold water",
        82, "High Priority",
        optionsBn=[
            "(a) increased capacity to hold water (জল ধারণক্ষমতা বৃদ্ধি)",
            "(b) loss of capacity to hold water (জল ধারণক্ষমতা হ্রাস)",
            "(c) breeding of mosquitoes and flies (মশা ও মাছির বংশবৃদ্ধি)",
            "(d) back flow of water during monsoons (বর্ষায় জলের উল্টো প্রবাহ)",
        ],
        optionsEn=[
            "(a) increased capacity to hold water",
            "(b) loss of capacity to hold water",
            "(c) breeding of mosquitoes and flies",
            "(d) back flow of water during monsoons",
        ],
        correctOptionIndex=1,
        stepsBn=["দ্বিতীয় অনুচ্ছেদে আছে: 'The heavily-silted irrigation canal, with no capacity to hold excess flow of water, overflows...'"],
        stepsEn=["Paragraph 2 explicitly links heavy siltation with having 'no capacity to hold excess flow of water'."],
    ))

    qs.append(make_q(
        YEAR, "3a-vi", "3A(vi)", "A-Unseen", 1, "mcq",
        "অপঠিত অনুচ্ছেদ — চাঁপদানি শহরের অবহেলিত সেচখাল", "Unseen Passage — Neglected Irrigation Canal of Champdani",
        "সঠিক উত্তরটি বেছে নাও: An appropriate title for the passage would be — (অনুচ্ছেদটির উপযুক্ত শিরোনাম কী হবে?)",
        "Tick the right answer: An appropriate title for the passage would be —",
        "(b) Neglected irrigation canal posing health hazards (স্বাস্থ্যঝুঁকি সৃষ্টিকারী অবহেলিত সেচখাল)",
        "(b) Neglected irrigation canal posing health hazards",
        85, "High Priority",
        optionsBn=[
            "(a) A canal losing its flow due to filth and dirt (আবর্জনায় প্রবাহ হারানো একটি খাল)",
            "(b) Neglected irrigation canal posing health hazards (স্বাস্থ্যঝুঁকি সৃষ্টিকারী অবহেলিত সেচখাল)",
            "(c) Irrigation canal inundating towns in monsoon (বর্ষায় শহর প্লাবিত করা সেচখাল)",
            "(d) Stagnant water causing health hazards (জমা জলে স্বাস্থ্যঝুঁকি)",
        ],
        optionsEn=[
            "(a) A canal losing its flow due to filth and dirt",
            "(b) Neglected irrigation canal posing health hazards",
            "(c) Irrigation canal inundating towns in monsoon",
            "(d) Stagnant water causing health hazards",
        ],
        correctOptionIndex=1,
        stepsBn=["বিকল্প (b) অনুচ্ছেদের সামগ্রিক বিষয়বস্তু—অবহেলিত সেচখাল এবং তার ফলে পরিবেশ ও জনস্বাস্থ্যের বিপদ—সবচেয়ে সুন্দরভাবে প্রকাশ করে।"],
        stepsEn=["Option (b) best encapsulates both the neglected irrigation canal and the environmental/health threats it creates."],
    ))

    qs.append(make_q(
        YEAR, "3b-i", "3B(i)", "A-Unseen", 2, "tf",
        "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nThe lock gates of the DVC irrigation canal are opened during monsoons only. (ডিভিসি সেচখালের লকগেটগুলি কেবল বর্ষাকালেই খোলা হয়।)",
        "State whether the statement is 'True' (T) or 'False' (F) and write a suitable supporting line/phrase from the passage:\nThe lock gates of the DVC irrigation canal are opened during monsoons only.",
        "উত্তর: F (মিথ্যা)\nSupporting Statement: \"Moreover during the high tide and monsoons, when the Hooghly river is in a spate, the lock gates of the DVC irrigation canal are opened to allow back flow of water.\"\n\nবাংলা ব্যাখ্যা: বিবৃতিতে 'monsoons only' (কেবল বর্ষাকালে) বলা হয়েছে, যা ভুল! অনুচ্ছেদে স্পষ্ট লেখা আছে 'during the high tide and monsoons' (জোয়ার এবং বর্ষা উভয় সময়েই) লকগেট খোলা হয়।",
        "F (False)\nSupporting Statement: \"Moreover during the high tide and monsoons, when the Hooghly river is in a spate, the lock gates of the DVC irrigation canal are opened to allow back flow of water.\"",
        94, "Must-Do Board Classic",
        stepsBn=[
            "বিবৃতিতে 'only' (কেবলমাত্র) শব্দটি আছে। অনুচ্ছেদ অনুযায়ী 'high tide' (জোয়ার) এবং 'monsoons' (বর্ষা) উভয় সময়েই লকগেট খোলা হয়।",
            "তাই বিবৃতিটি অবশ্যই False (F) — অনেক ওয়েবসাইটে ভুল করে এটি True লেখা থাকে!",
        ],
        stepsEn=[
            "The statement restricts opening to 'monsoons only', whereas the passage specifies 'during the high tide and monsoons'.",
            "Therefore it is strictly False (F).",
        ],
        examinerTipBn="সতর্কতা: অনেক অনলাইন সমাধানে 'only' শব্দটি এড়িয়ে ভুল করে 'T' লেখা হয়েছে। 'high tide AND monsoons' থাকায় এটি নিশ্চিতভাবেই False ('F')!",
        examinerTipEn="Classic WBBSE 'only' trap: the lock gates open during BOTH high tide and monsoons, so 'during monsoons only' is False.",
    ))

    qs.append(make_q(
        YEAR, "3b-ii", "3B(ii)", "A-Unseen", 2, "tf",
        "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nThe canal disrupts the drainage system in the residential areas during monsoons. (বর্ষাকালে খালটি আবাসিক এলাকার নিকাশি ব্যবস্থাকে ব্যাহত করে।)",
        "State whether the statement is 'True' (T) or 'False' (F) and write a suitable supporting line/phrase from the passage:\nThe canal disrupts the drainage system in the residential areas during monsoons.",
        "উত্তর: T (সত্য)\nSupporting Statement: \"The drainage system fails to empty since the irrigation canal water finds its way into the residential areas through drains.\"\n\nবাংলা ব্যাখ্যা: খালের জল ড্রেন দিয়ে আবাসিক এলাকায় ঢুকে পড়ায় নিকাশি ব্যবস্থা অচল হয়ে পড়ে, তাই বিবৃতিটি সত্য (T)।",
        "T (True)\nSupporting Statement: \"The drainage system fails to empty since the irrigation canal water finds its way into the residential areas through drains.\"",
        83, "High Priority",
        stepsBn=["তৃতীয় অনুচ্ছেদের প্রথম বাক্য থেকেই স্পষ্ট যে নিকাশি ব্যবস্থা জল বার করতে ব্যর্থ হয় -> True (T)।"],
        stepsEn=["Paragraph 3 sentence 1 directly confirms that the drainage system fails to empty -> True (T)."],
    ))

    qs.append(make_q(
        YEAR, "3b-iii", "3B(iii)", "A-Unseen", 2, "tf",
        "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
        "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nAccording to the Chairman of DVC the canal has been neglected for years. (ডিভিসি-র চেয়ারম্যানের মতে খালটি বছরের পর বছর ধরে অবহেলিত।)",
        "State whether the statement is 'True' (T) or 'False' (F) and write a suitable supporting line/phrase from the passage:\nAccording to the Chairman of DVC the canal has been neglected for years.",
        "উত্তর: F (মিথ্যা)\nSupporting Statement: \"The local civic body Chairman, Mr. Suresh Mishra, said, 'The canal has been neglected for years.'\"\n\nবাংলা ব্যাখ্যা: এই মন্তব্যটি DVC-র চেয়ারম্যান করেননি; করেছেন স্থানীয় পুরসভার চেয়ারম্যান (local civic body Chairman) শ্রী সুরেশ মিশ্র! তাই বিবৃতিটি নিশ্চিতভাবে মিথ্যা (F)।",
        "F (False)\nSupporting Statement: \"The local civic body Chairman, Mr. Suresh Mishra, said, 'The canal has been neglected for years.'\"",
        95, "Must-Do Board Classic",
        stepsBn=[
            "বক্তার পরিচয় ভালো করে যাচাই করো: বিবৃতিতে বলা আছে 'Chairman of DVC', কিন্তু অনুচ্ছেদে বলা আছে 'The local civic body Chairman, Mr. Suresh Mishra'।",
            "ভুল পদবি উল্লেখ থাকায় বিবৃতিটি False (F)।",
        ],
        stepsEn=[
            "Mr. Suresh Mishra is the Chairman of the local civic body (municipality), NOT the Chairman of DVC.",
            "Hence the statement is strictly False (F).",
        ],
        examinerTipBn="খুবই চতুর বোর্ড প্রশ্ন! 'Chairman of DVC' বনাম 'local civic body Chairman'—এই সূক্ষ্ম পার্থক্য ধরতে পারলে পুরো ২ নম্বর নিশ্চিত।",
        examinerTipEn="Sharp WBBSE trap: always verify the exact designation ('local civic body Chairman' vs 'Chairman of DVC').",
    ))

    qs.append(make_q(
        YEAR, "3c-i", "3C(i)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: What causes the inundation of a large part of Champdani town? (চাঁপদানি শহরের এক বিরাট অংশ প্লাবিত হওয়ার কারণ কী?)",
        "Answer the following question: What causes the inundation of a large part of Champdani town?",
        "ইংরেজি উত্তর: During high tide and monsoons, when the Hooghly river is in a spate, the lock gates of the DVC irrigation canal are opened to allow back flow of water. Since the heavily-silted canal has no capacity to hold the excess water, it overflows and inundates a large part of Champdani town.\n\nবাংলা ব্যাখ্যা: জোয়ার ও বর্ষার সময় হুগলি নদী ফুলে উঠলে জলের উল্টো প্রবাহের জন্য ডিভিসি খালের লকগেট খুলে দেওয়া হয়। পলি জমে গভীরতা কমে যাওয়ায় খালটি বাড়তি জল ধরে রাখতে না পেরে উপচে পড়ে এবং চাঁপদানির বিস্তীর্ণ এলাকা প্লাবিত করে।",
        "During high tide and monsoons, when the Hooghly river is in a spate, the lock gates of the DVC irrigation canal are opened to allow back flow of water. Since the heavily-silted canal has no capacity to hold the excess water, it overflows and inundates a large part of Champdani town.",
        86, "High Priority",
        stepsBn=["দ্বিতীয় অনুচ্ছেদ থেকে দুটি ধাপ যুক্ত করে লেখো: (১) জোয়ার/বর্ষায় লকগেট খুলে দেওয়া ও জলের উল্টো প্রবাহ, এবং (২) পলি জমে জলধারণ ক্ষমতা না থাকায় খাল উপচে পড়া।"],
        stepsEn=["Combine both causes from paragraph 2: opening of DVC lock gates during high tide/monsoon spate + the heavily-silted canal's inability to hold excess water."],
    ))

    qs.append(make_q(
        YEAR, "3c-ii", "3C(ii)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: Who is Suresh Mishra? Whose responsibility is it to maintain this irrigation canal? (সুরেশ মিশ্র কে? এই সেচখালটির রক্ষণাবেক্ষণের দায়িত্ব কার?)",
        "Answer the following question: Who is Suresh Mishra? Whose responsibility is it to maintain this irrigation canal?",
        "ইংরেজি উত্তর: Mr. Suresh Mishra is the Chairman of the local civic body of Champdani. It is the responsibility of the DVC (Damodar Valley Corporation) to repair and maintain this irrigation canal and its lock gates.\n\nবাংলা ব্যাখ্যা: সুরেশ মিশ্র হলেন চাঁপদানি স্থানীয় পুরসভার চেয়ারম্যান। এই সেচখাল ও লকগেট রক্ষণাবেক্ষণের দায়িত্ব DVC-র।",
        "Mr. Suresh Mishra is the Chairman of the local civic body of Champdani. It is the responsibility of the DVC to repair and maintain this irrigation canal and its lock gates.",
        84, "High Priority",
        stepsBn=["অংশ ১ (১ নম্বর): Suresh Mishra = local civic body Chairman।", "অংশ ২ (১ নম্বর): রক্ষণাবেক্ষণের দায়িত্ব = DVC।"],
        stepsEn=["Part 1 (1 mark): Local civic body Chairman of Champdani.", "Part 2 (1 mark): The DVC."],
    ))

    qs.append(make_q(
        YEAR, "3c-iii", "3C(iii)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: What is needed to increase the depth of the canal and stop stagnation of water? (খালের গভীরতা বাড়াতে এবং জলের বদ্ধতা দূর করতে কী প্রয়োজন?)",
        "Answer the following question: What is needed to increase the depth of the canal and stop stagnation of water?",
        "ইংরেজি উত্তর: Intensive dredging is needed to restore and increase the depth of the canal, and the dense layer of weeds, filth, and dirt needs to be cleared off to stop the stagnation of water.\n\nবাংলা ব্যাখ্যা: খালের গভীরতা ফিরিয়ে আনতে ব্যাপক পলি উত্তোলন (intensive dredging) প্রয়োজন এবং জলের বদ্ধতা দূর করতে আগাছা, ময়লা ও আবর্জনার ঘন স্তর পরিষ্কার করা দরকার।",
        "Intensive dredging is needed to restore and increase the depth of the canal, and the dense layer of weeds, filth, and dirt needs to be cleared off to stop the stagnation of water.",
        85, "High Priority",
        stepsBn=["অংশ ১ (১ নম্বর): গভীরতা বাড়াতে 'intensive dredging'।", "অংশ ২ (১ নম্বর): জল জমা বন্ধ করতে 'clearing off the dense layer of weeds, filth and dirt'।"],
        stepsEn=["Part 1 (1 mark): Intensive dredging to restore depth.", "Part 2 (1 mark): Clearing off the dense layer of weeds, filth, and dirt to stop stagnation."],
    ))

    qs.append(make_q(
        YEAR, "3c-iv", "3C(iv)", "A-Unseen", 2, "short",
        "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
        "নিচের প্রশ্নটির উত্তর দাও: Why does DVC need to pay attention towards repairing and maintenance of the irrigation canal and the lock gates? (সেচখাল ও লকগেটগুলির মেরামত ও রক্ষণাবেক্ষণে ডিভিসি-র নজর দেওয়া কেন প্রয়োজন?)",
        "Answer the following question: Why does DVC need to pay attention towards repairing and maintenance of the irrigation canal and the lock gates?",
        "ইংরেজি উত্তর: The DVC needs to pay attention towards repairing and maintaining the irrigation canal and the lock gates so that they can withstand the massive water pressure during monsoons when the Hooghly river is in a spate.\n\nবাংলা ব্যাখ্যা: বর্ষাকালে হুগলি নদী যখন প্রবল জলোচ্ছ্বাসে ফুলে ওঠে, তখন জলের বিপুল চাপ সহ্য করার জন্যই ডিভিসি-র খাল ও লকগেট মেরামত ও রক্ষণাবেক্ষণে নজর দেওয়া প্রয়োজন।",
        "The DVC needs to pay attention towards repairing and maintaining the irrigation canal and the lock gates so that they can withstand the massive water pressure during monsoons when the Hooghly river is in a spate.",
        83, "High Priority",
        stepsBn=["শেষ বাক্যের 'so that...' অংশটি হুবহু স্পষ্টভাবে গুছিয়ে লেখো।"],
        stepsEn=["Answer directly from the closing sentence: 'so that they can withstand the massive water pressure during monsoons when the Hooghly river is in a spate.'"],
    ))

    # =========================================================================
    # SECTION B — GRAMMAR & VOCABULARY (Q4, Q5, Q6: 20 Marks)
    # =========================================================================
    qs.append(make_q(
        YEAR, "4", "4", "B", 3, "grammar",
        "ব্যাকরণ — ক্রিয়ার সঠিক রূপ (Tense / Verb Forms)", "Grammar — Proper Forms of Verbs",
        "বন্ধনীর বিকল্পগুলি থেকে সঠিক ক্রিয়াপদ বেছে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nAs the temperature __________ (had soared/soars/has been soaring) so high, it __________ (is advised/advised/advises) to take cool showers many times a day. People __________ (drink/drank/should drink) plenty of water.",
        "Write the correct alternatives to fill in the blanks (1×3 = 3):\nAs the temperature __________ (had soared/soars/has been soaring) so high, it __________ (is advised/advised/advises) to take cool showers many times a day. People __________ (drink/drank/should drink) plenty of water.",
        "সঠিক উত্তর: (1) has been soaring (অথবা soars), (2) is advised, (3) should drink\n\nসম্পূর্ণ অনুচ্ছেদ: As the temperature **has been soaring** so high, it **is advised** to take cool showers many times a day. People **should drink** plenty of water.",
        "(1) has been soaring (Note: 'soars' is also grammatically plausible), (2) is advised, (3) should drink\n\nCompleted passage: As the temperature has been soaring so high, it is advised to take cool showers many times a day. People should drink plenty of water.",
        92, "Must-Do Board Classic",
        stepsBn=[
            "প্রথম শূন্যস্থান — 'has been soaring': তাপমাত্রা বেশ কিছু সময় ধরে ক্রমাগত অনেকটা বেড়ে চলেছে ('so high') — এই চলমান বর্তমান অবস্থা বোঝাতে Present Perfect Continuous ('has been soaring') সবচেয়ে যথার্থ।",
            "দ্বিতীয় শূন্যস্থান — 'is advised': 'it' (অব্যক্তিবাচক কর্তা) নিজে উপদেশ দেয় না, বরং উপদেশ দেওয়া হয় — তাই Simple Present Passive ('is advised') বসে।",
            "তৃতীয় শূন্যস্থান — 'should drink': স্বাস্থ্যগত পরামর্শ বা কর্তব্য বোঝাতে Modal Auxiliary 'should' + মূল ক্রিয়া ('should drink') ব্যবহৃত হয়।",
        ],
        stepsEn=[
            "Blank 1 — 'has been soaring': Present Perfect Continuous captures the ongoing intense rise in temperature continuing into the present.",
            "Blank 2 — 'is advised': Impersonal passive construction ('it is advised to...').",
            "Blank 3 — 'should drink': Modal 'should' expresses health advice/recommendation.",
        ],
        examinerTipBn="Impersonal Passive গঠন ('it is advised / it is requested / it is hoped') মাধ্যমিকের Q4-এ খুব জনপ্রিয়!",
        examinerTipEn="Watch for impersonal passive constructions like 'it is advised' and advisory modals like 'should drink'.",
        repeatedYears=[2023, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5a", "5A", "B", 3, "grammar",
        "ব্যাকরণ — Articles ও Prepositions", "Grammar — Articles and Prepositions",
        "উপযুক্ত Article ও Preposition বসিয়ে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nWe must consider __________ unemployment problem with great seriousness and try to solve it __________ the earliest opportunity. This would be beneficial __________ our younger generation.",
        "Fill in the blanks with appropriate articles and prepositions (1×3 = 3):\nWe must consider __________ unemployment problem with great seriousness and try to solve it __________ the earliest opportunity. This would be beneficial __________ our younger generation.",
        "সঠিক উত্তর: (1) the, (2) at, (3) to (অথবা for)\n\nসম্পূর্ণ অনুচ্ছেদ: We must consider **the** unemployment problem with great seriousness and try to solve it **at** the earliest opportunity. This would be beneficial **to** our younger generation.",
        "(1) the, (2) at, (3) to (note: 'for' is also widely accepted)\n\nCompleted passage: We must consider the unemployment problem with great seriousness and try to solve it at the earliest opportunity. This would be beneficial to our younger generation.",
        91, "Must-Do Board Classic",
        stepsBn=[
            "প্রথম শূন্যস্থান — 'the': নির্দিষ্ট একটি সামাজিক সমস্যা ('unemployment problem') বোঝাতে Definite Article 'the' বসে।",
            "দ্বিতীয় শূন্যস্থান — 'at': 'at the earliest opportunity' (যত দ্রুত সম্ভব সুযোগে) একটি নির্দিষ্ট Prepositional phrase।",
            "তৃতীয় শূন্যস্থান — 'to': প্রামাণ্য Appropriate Preposition হলো 'beneficial to' (উপকারী — যেমন beneficial to health / beneficial to our younger generation); যদিও 'for'-ও অনেকে গ্রহণ করেন।",
        ],
        stepsEn=[
            "Blank 1 — 'the': Definite article before a specific problem ('the unemployment problem').",
            "Blank 2 — 'at': Fixed phrase 'at the earliest opportunity'.",
            "Blank 3 — 'to': Traditional appropriate preposition 'beneficial to' (though 'for' is also accepted).",
        ],
        examinerTipBn="WBBSE Appropriate Preposition তালিকা থেকে 'beneficial to' এবং 'at the earliest opportunity' অবশ্যই মনে রাখবে!",
        examinerTipEn="Remember fixed collocations: 'at the earliest opportunity' and 'beneficial to'.",
        repeatedYears=[2023, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5b-i", "5B(i)", "B", 1, "grammar",
        "ব্যাকরণ — বাক্য রূপান্তর (Simple to Complex)", "Grammar — Transformation (Too...to -> So...that)",
        "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nI am too tired to walk. (Turn into a complex sentence / জটিল বাক্যে রূপান্তর করো)",
        "Rewrite the following sentence according to the instruction given in brackets:\nI am too tired to walk. (Turn into a complex sentence)",
        "ইংরেজি উত্তর: I am so tired that I cannot walk.\n\nবাংলা ব্যাখ্যা: 'too + adjective + to + verb' যুক্ত Simple sentence-কে Complex sentence করার সূত্র: 'too'-এর বদলে 'so', এবং 'to + verb'-এর বদলে 'that + subject + cannot/could not + verb'। এখানে Present Tense ('am') থাকায় 'cannot walk' বসবে।",
        "I am so tired that I cannot walk.",
        96, "Must-Do Board Classic",
        stepsBn=[
            "'too' -> 'so' বসাও: 'I am so tired...'",
            "'to walk' -> 'that + I + cannot walk' (মূল বাক্য Present Tense 'am' হওয়ায় 'cannot', Past হলে 'could not' হতো)।",
        ],
        stepsEn=[
            "Replace 'too' with 'so' and replace the infinitive 'to walk' with 'that I cannot walk' (using 'cannot' to match present tense 'am').",
        ],
        examinerTipBn="'too...to' <-> 'so...that...cannot/could not' রূপান্তর মাধ্যমিকের সবচেয়ে গুরুত্বপূর্ণ ব্যাকরণ নিয়ম (২০২৪ ও ২০২৫ পরপর এসেছে!)।",
        examinerTipEn="Master the 'too...to' <-> 'so...that...cannot/could not' conversion—it recurs almost every year!",
        repeatedYears=[2018, 2024, 2025],
    ))

    qs.append(make_q(
        YEAR, "5b-ii", "5B(ii)", "B", 1, "grammar",
        "ব্যাকরণ — Voice Change (বাচ্য পরিবর্তন)", "Grammar — Voice Change",
        "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nThe students are staging a play. (Change the voice / বাচ্য পরিবর্তন করো)",
        "Rewrite the following sentence according to the instruction given in brackets:\nThe students are staging a play. (Change the voice)",
        "ইংরেজি উত্তর: A play is being staged by the students.\n\nবাংলা ব্যাখ্যা: বাক্যটি Present Continuous Tense-এ Active Voice-এ আছে। Passive সূত্র: Object (A play — একবচন) + is + being + V3 (staged) + by + Subject (the students)।",
        "A play is being staged by the students.",
        93, "Must-Do Board Classic",
        stepsBn=[
            "Present Continuous Active: Subject + am/is/are + V-ing + Object।",
            "Passive: Object ('A play') + is being + V3 ('staged') + by + Subject ('the students')।",
        ],
        stepsEn=[
            "Present Continuous Passive rule: Object ('A play') + is being + past participle ('staged') + by + Subject ('the students').",
        ],
        examinerTipBn="Continuous Tense-এর Passive-এ 'being' বসাতে কখনোই ভুলবে না; আর 'A play' একবচন হওয়ায় 'are' বদলে 'is' হবে!",
        examinerTipEn="Always include 'being' in Continuous Passive, and switch 'are' to singular 'is' to agree with 'A play'.",
        repeatedYears=[2019, 2022, 2023, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5b-iii", "5B(iii)", "B", 1, "grammar",
        "ব্যাকরণ — Narration Change (Imperative Sentence)", "Grammar — Narration Change (Imperative)",
        "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nThe mother said to the boy, \"Do not waste time on mobile phone.\" (Turn into indirect speech / পরোক্ষ উক্তিতে পরিবর্তন করো)",
        "Rewrite the following sentence according to the instruction given in brackets:\nThe mother said to the boy, \"Do not waste time on mobile phone.\" (Turn into indirect speech)",
        "ইংরেজি উত্তর: The mother advised the boy not to waste time on mobile phone. (অথবা: The mother forbade the boy to waste time on mobile phone.)\n\nবাংলা ব্যাখ্যা: এটি নিষেধসূচক বা উপদেশমূলক Imperative Sentence। 'said to'-এর বদলে 'advised' বসালে 'Do not' -> 'not to' হয়; আর 'forbade' (নিষেধ করলেন) বসালে কেবল 'to' বসে (দ্বৈত 'not' বসে না)।",
        "The mother advised the boy not to waste time on mobile phone. (Alternative: The mother forbade the boy to waste time on mobile phone.)",
        94, "Must-Do Board Classic",
        stepsBn=[
            "পদ্ধতি ১ (সবচেয়ে নিরাপদ): 'said to' -> 'advised', এবং 'Do not waste' -> 'not to waste'।",
            "পদ্ধতি ২: 'said to' -> 'forbade', এবং 'Do not waste' -> 'to waste' ('forbade'-এর সাথে 'not' বসালে ভুল হবে!)।",
        ],
        stepsEn=[
            "Method 1: Use reporting verb 'advised' + 'not to waste'.",
            "Method 2: Use 'forbade' + 'to waste' (never write 'forbade... not to').",
        ],
        examinerTipBn="'not to waste' (সঠিক) বনাম 'to not waste' (অপ্রামাণ্য) এবং 'forbade + not' (ডাবল নেগেটিভ — ভুল!) — এই দুটি ভুল এড়িয়ে চলো।",
        examinerTipEn="Always place 'not' before 'to' ('not to waste'), and never use 'not' after 'forbade'.",
        repeatedYears=[2019, 2022, 2023, 2024, 2025, 2026],
    ))

    qs.append(make_q(
        YEAR, "5c-i", "5C(i)", "B", 1, "grammar",
        "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
        "প্রদত্ত তালিকা [pass away, keep away, hold back, make off] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দের পরিবর্তে বসাও (প্রয়োজনে Tense পরিবর্তন করো):\nThe robbers **escaped** with the ornaments.",
        "Choose the correct phrasal verb from the list [pass away, keep away, hold back, make off] to replace the underlined/bold word (changing form where necessary):\nThe robbers **escaped** with the ornaments.",
        "সঠিক উত্তর: made off\n\nবাংলা ব্যাখ্যা: 'make off' অর্থ পালিয়ে যাওয়া (escape/run away with stolen goods)। মূল ক্রিয়া 'escaped' Past Tense-এ থাকায় উত্তর অবশ্যই 'made off' হবে ('make off' লিখলে নম্বর কাটা যাবে!)।",
        "made off",
        94, "Must-Do Board Classic",
        stepsBn=[
            "অর্থ মেলানো: make off = পালিয়ে যাওয়া (escape)।",
            "Tense পরিবর্তন: 'escaped' (V2, Simple Past) -> 'made off'।",
        ],
        stepsEn=[
            "Match meaning: 'make off' = escape / flee.",
            "Match tense: 'escaped' (Past Tense) -> 'made off' (do NOT leave it as 'make off').",
        ],
        examinerTipBn="সতর্কতা: অনেক ওয়েবসাইটে ভুল করে Tense না বদলে 'make off' লিখে দিয়েছে! প্রশ্নে 'changing the form where necessary' বলা আছে, তাই 'made off' লিখতেই হবে।",
        examinerTipEn="Never forget tense conversion: 'escaped' is Past Tense, so 'make off' MUST become 'made off'.",
        repeatedYears=[2024],
    ))

    qs.append(make_q(
        YEAR, "5c-ii", "5C(ii)", "B", 1, "grammar",
        "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
        "প্রদত্ত তালিকা [pass away, keep away, hold back, make off] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দের পরিবর্তে বসাও (প্রয়োজনে Tense পরিবর্তন করো):\nThe old man **died** in his sleep.",
        "Choose the correct phrasal verb from the list [pass away, keep away, hold back, make off] to replace the underlined/bold word (changing form where necessary):\nThe old man **died** in his sleep.",
        "সঠিক উত্তর: passed away\n\nবাংলা ব্যাখ্যা: 'pass away' অর্থ মারা যাওয়া (die)। মূল ক্রিয়া 'died' Past Tense-এ থাকায় সঠিক উত্তর 'passed away'।",
        "passed away",
        95, "Must-Do Board Classic",
        stepsBn=[
            "অর্থ মেলানো: pass away = মৃত্যুবরণ করা (die)।",
            "Tense পরিবর্তন: 'died' (Simple Past) -> 'passed away'।",
        ],
        stepsEn=[
            "Match meaning: 'pass away' = die.",
            "Match tense: Simple Past 'died' -> 'passed away'.",
        ],
        repeatedYears=[2017, 2020, 2024],
    ))

    qs.append(make_q(
        YEAR, "5c-iii", "5C(iii)", "B", 1, "grammar",
        "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
        "প্রদত্ত তালিকা [pass away, keep away, hold back, make off] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দের পরিবর্তে বসাও (প্রয়োজনে Tense পরিবর্তন করো):\nYou must not **hide** anything from the police.",
        "Choose the correct phrasal verb from the list [pass away, keep away, hold back, make off] to replace the underlined/bold word (changing form where necessary):\nYou must not **hide** anything from the police.",
        "সঠিক উত্তর: hold back\n\nবাংলা ব্যাখ্যা: 'hold back' অর্থ গোপন করা বা লুকিয়ে রাখা (hide/conceal information)। Modal 'must not'-এর পর মূল রূপ (base form) বসে, তাই 'hold back' অপরিবর্তিত থাকবে। (সতর্কতা: 'keep away' অর্থ দূরে থাকা, লুকানো নয়!)",
        "hold back",
        94, "Must-Do Board Classic",
        stepsBn=[
            "অর্থ মেলানো: hold back = তথ্য গোপন করা / লুকানো (hide/conceal); অন্যদিকে keep away = দূরে থাকা (avoid/stay away)।",
            "Modal 'must not'-এর পরে V1 (base form) 'hold back' বসবে।",
        ],
        stepsEn=[
            "Match meaning: 'hold back' = conceal / hide information ('keep away' means stay at a distance).",
            "Keep base form after modal 'must not': 'hold back'.",
        ],
        examinerTipBn="সতর্কতা: অনেক অনলাইন সাইটে ভুল করে 'keep away' লেখা আছে; কিন্তু 'hide something from someone'-এর সঠিক Phrasal Verb হলো 'hold back'!",
        examinerTipEn="Correction alert: 'hide' = 'hold back' (NOT 'keep away', which means stay away from).",
        repeatedYears=[2024],
    ))

    qs.append(make_q(
        YEAR, "6-i", "6(i)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(i) risk or hazard (বিপদ বা ঝুঁকি)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(i) risk or hazard",
        "সঠিক উত্তর: threat (বিপদ / হুমকি) — অনুচ্ছেদের বাক্যাংশ: 'posing a threat to the environment of the town'.",
        "threat",
        85, "High Priority",
        stepsBn=["প্রথম অনুচ্ছেদে আছে: 'It is posing a threat to the environment of the town.' এখানে 'threat' অর্থ বিপদ বা ঝুঁকি (risk/hazard)।"],
        stepsEn=["Paragraph 1 states 'posing a threat to the environment'; 'threat' directly matches 'risk or hazard'."],
    ))

    qs.append(make_q(
        YEAR, "6-ii", "6(ii)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(ii) a sudden forceful flow (হঠাৎ প্রবল জলস্রোত বা বান)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(ii) a sudden forceful flow",
        "সঠিক উত্তর: spate (নদীর প্রবল স্রোত / জলোচ্ছ্বাস) — অনুচ্ছেদের বাক্যাংশ: 'when the Hooghly river is in a spate'.",
        "spate",
        88, "High Priority",
        stepsBn=["দ্বিতীয় ও তৃতীয় অনুচ্ছেদে 'in a spate' কথাটি আছে। 'spate' অর্থ নদীর হঠাৎ প্রবল জলস্রোত।"],
        stepsEn=["Paragraphs 2 and 3 use 'when the Hooghly river is in a spate' — 'spate' means a sudden forceful flood/rush of water."],
    ))

    qs.append(make_q(
        YEAR, "6-iii", "6(iii)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iii) flooding (প্লাবিত করা / জলমগ্ন করা)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iii) flooding",
        "সঠিক উত্তর: inundating (প্লাবিত করা) — অনুচ্ছেদের হুবহু শব্দ: 'overflows, inundating a large part of Champdani town'. (সতর্কতা: 'inundation' শব্দটি অনুচ্ছেদে নেই; হুবহু শব্দ 'inundating' লিখতে হবে!)",
        "inundating",
        93, "Must-Do Board Classic",
        stepsBn=[
            "দ্বিতীয় অনুচ্ছেদে আছে: '...overflows, inundating a large part of Champdani town.'",
            "প্রশ্নের সংকেত 'flooding' (-ing যুক্ত রূপ) এবং অনুচ্ছেদের হুবহু শব্দ 'inundating' (-ing যুক্ত রূপ) — তাই 'inundation' নয়, হুবহু 'inundating' লিখতে হবে!",
        ],
        stepsEn=[
            "Paragraph 2 literally contains 'inundating' (matching the -ing form 'flooding'); the noun 'inundation' does NOT appear in the passage.",
        ],
        examinerTipBn="জরুরি সতর্কতা: Q6-এ অনুচ্ছেদে উপস্থিত হুবহু শব্দটিই বসাতে হয়। এখানে 'inundation' অনুচ্ছেদে নেই—সঠিক উত্তর 'inundating'!",
        examinerTipEn="Always copy the exact word form present in Q3: the passage uses 'inundating', not 'inundation'.",
    ))

    qs.append(make_q(
        YEAR, "6-iv", "6(iv)", "B", 2, "vsa",
        "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
        "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iv) removal of sediment from the bottom of a river (নদী বা খালের তলদেশ থেকে পলি উত্তোলন)",
        "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iv) removal of sediment from the bottom of a river",
        "সঠিক উত্তর: dredging (পলি উত্তোলন / খনন) — অনুচ্ছেদের বাক্যাংশ: 'Intensive dredging must be conducted'.",
        "dredging",
        86, "High Priority",
        stepsBn=["তৃতীয় অনুচ্ছেদে স্পষ্ট আছে: 'Intensive dredging must be conducted to restore the irrigation canal to its original depth.'"],
        stepsEn=["Paragraph 3 states 'Intensive dredging must be conducted' — 'dredging' means clearing silt/sediment from a riverbed or canal."],
    ))

    # =========================================================================
    # SECTION C — WRITING SKILLS (Q7, Q8, Q9: 30 Marks)
    # =========================================================================
    letter_2024_en = (
        "14, Bidhan Sarani\n"
        "Kolkata – 700006\n"
        "5th February, 2024\n\n"
        "Dear Rohan,\n\n"
        "I hope you and your family are keeping well. Since you have been living in Bengaluru for years, "
        "I am writing to share the magic of my favourite festival in West Bengal — Durga Puja. "
        "Celebrated every autumn for five glorious days, it transforms Bengal into a dazzling carnival of art, "
        "devotion, and joy. Streets glow with colourful lights and creative theme-based pandals. "
        "The rhythmic beat of the 'dhak', the fragrance of 'shiuli' flowers, morning 'Pushpanjali', evening 'Dhunuchi' dance, "
        "and pandal-hopping in new clothes create an unmatched festive spirit. "
        "Families reunite and savour delicious festive food together.\n\n"
        "I sincerely hope you visit Kolkata this autumn so we can celebrate Durga Puja together!\n\n"
        "Yours lovingly,\n"
        "Subham\n\n"
        "[Envelope / Stamp Box]\n"
        "To:\n"
        "Rohan Mukherjee\n"
        "C/O Mr. Alok Mukherjee\n"
        "Indiranagar, Bengaluru – 560038"
    )
    qs.append(make_q(
        YEAR, "7", "7", "C", 10, "writing",
        "লিখন দক্ষতা — ব্যক্তিগত পত্র (Informal Letter)", "Writing Skills — Informal Letter to a Friend",
        "দূরে বসবাসকারী তোমার বন্ধুকে পশ্চিমবঙ্গে তোমার সবচেয়ে প্রিয় উৎসবের বর্ণনা দিয়ে একটি চিঠি (প্রায় ১০০ শব্দের মধ্যে) লেখো।",
        "Write a letter (within 100 words) to your friend who stays far away, describing your most favourite festival in West Bengal.",
        "বাংলা নির্দেশিকা ও কাঠামো (WBBSE Personal Letter Format):\n"
        "• উপরের ডান কোণে: প্রেরকের (তোমার নিজের) ঠিকানা ও তারিখ।\n"
        "• বাম দিকে সম্বোধন: 'Dear <বন্ধুর নাম>,'।\n"
        "• মূল অংশ (প্রায় ১০০ শব্দ): কুশল বিনিময় -> প্রিয় উৎসব দুর্গাপূজার পরিবেশ, ঢাকের বাদ্যি, শিউলি ফুল, প্যান্ডেল, অঞ্জলি, নতুন পোশাক ও খাওয়া-দাওয়ার প্রাণবন্ত বর্ণনা -> আগামী বছর কলকাতায় আসার আমন্ত্রণ।\n"
        "• নিচের ডান দিকে: 'Yours lovingly,' / 'Your loving friend,' ও তোমার প্রথম নাম (পদবি নয়)।\n"
        "• নিচের বাম দিকে বক্সের মধ্যে: প্রাপকের (বন্ধুর) সম্পূর্ণ ঠিকানা (Stamp Box)।\n\n"
        "আদর্শ ইংরেজি উত্তর (Model Informal Letter):\n" + letter_2024_en,
        letter_2024_en,
        93, "Must-Do Board Classic",
        stepsBn=[
            "উপরে প্রেরকের ঠিকানা ও তারিখ, তারপর 'Dear Rohan,' দিয়ে শুরু করো।",
            "দুর্গাপূজার মূল আকর্ষণ—শরতের আকাশ, থিম প্যান্ডেল, ঢাকের আওয়াজ, পুষ্পাঞ্জলি, ধুনুচি নাচ ও পারিবারিক মিলন—সংক্ষিপ্ত ও প্রাঞ্জল ভাষায় লেখো।",
            "শেষে বন্ধুকে নিমন্ত্রণ জানিয়ে 'Yours lovingly,' + প্রথম নাম এবং নিচে বামদিকে বন্ধুর পূর্ণ ঠিকানা (Stamp Box) দিতে ভুলবে না।",
        ],
        stepsEn=[
            "Follow strict WBBSE informal letter layout: sender's address & date, friendly salutation, lively body (~100 words), warm subscription + first name, and recipient's address box.",
            "Include vivid cultural details of Durga Puja (autumn season, theme pandals, dhak, shiuli flowers, Pushpanjali, family reunion).",
        ],
        examinerTipBn="ব্যক্তিগত চিঠিতে নিচে প্রাপকের ঠিকানাসহ 'Stamp Box' (Envelope) আঁকলে এবং শেষে নিজের শুধু প্রথম নাম (যেমন Subham) লিখলে WBBSE পরীক্ষকেরা পূর্ণ ফরম্যাট নম্বর দেন।",
        examinerTipEn="Always include the recipient's postal address box at the bottom left and sign only your first name in informal letters.",
        repeatedYears=[2017, 2020, 2022, 2024, 2026],
    ))

    report_2024_en = (
        "Tragic Triple-Train Collision in Balasore Kills 285, Injures Over 1,000\n"
        "By a Staff Reporter\n\n"
        "Balasore, June 3, 2023: At least 285 passengers lost their lives and over 1,000 sustained serious injuries "
        "in a horrific train accident at Bahanaga near Balasore in Odisha around 7:15 p.m. on Friday, 2nd June. "
        "According to railway officials, the Shalimar–Chennai Coromandel Express rammed into a stationary goods train "
        "due to a signalling error, causing several coaches to derail and collide with another passing train. "
        "Cries of trapped passengers echoed across the dark site. Local residents were the first to rush to the spot, "
        "soon joined by NDRF teams, fire brigades, and the Indian Army, who carried out relentless rescue and relief operations "
        "and shifted the injured to nearby hospitals. Deeply shocked by the tragedy, the Government has announced ex-gratia "
        "compensation for the bereaved families and the injured, and ordered a high-level inquiry."
    )
    qs.append(make_q(
        YEAR, "8", "8", "C", 10, "writing",
        "লিখন দক্ষতা — সংবাদপত্রের প্রতিবেদন (Newspaper Report)", "Writing Skills — Newspaper Report",
        "২রা জুন ২০২৩ ওড়িশার বালাসোরে করমণ্ডল এক্সপ্রেস একটি মালগাড়িকে ধাক্কা মেরে যে ভয়াবহ ট্রেন দুর্ঘটনা ঘটেছিল, নিচের সংকেতগুলি ব্যবহার করে তার ওপর একটি সংবাদপত্রের প্রতিবেদন (প্রায় ১০০ শব্দের মধ্যে) লেখো:\n[Date: 2nd June; Time: 7.15 p.m. — Place: Bahanaga near Balasore — Cause: Error in signal — Casualties: 285 deaths and 1000 injured — Relief work by locals and NDRF along with army — Compensation: Announced by Government.]",
        "Write a newspaper report (in about 100 words) about a train accident that took place in Balasore, Odisha, when Coromandel Express rammed into a goods train on 2nd June, 2023. You may use the following points:\n[Date: 2nd June; Time 7.15 p.m. — Place: Bahanaga near Balasore — Cause: Error in signal — Casualties: 285 death and 1000 injured — Relief work by locals and NDRF along with army — Compensation: Announced by Government.]",
        "বাংলা নির্দেশিকা ও কাঠামো (WBBSE Newspaper Report Format):\n"
        "• শিরোনাম (Headline): আকর্ষণীয়, সংক্ষিপ্ত এবং সাধারণত Present Tense-এ (যেমন: Tragic Train Collision in Balasore Kills 285...)।\n"
        "• Byline: শিরোনামের নিচে 'By a Staff Reporter' (অথবা 'By Our Special Correspondent')।\n"
        "• Place ও Date: ঘটনা ২রা জুন সন্ধ্যা ৭:১৫-তে ঘটেছে, তাই খবরের কাগজে প্রকাশিত হবে পরের দিন — 'Balasore, June 3, 2023:'!\n"
        "• মূল প্রতিবেদন: Past Tense ও Passive Voice-এর প্রাধান্য — কী ঘটল, কোথায়-কখন, কারণ (signalling error), হতাহতের সংখ্যা (285 dead, 1,000 injured), উদ্ধারকার্য (locals, NDRF, Army) এবং সরকারি ক্ষতিপূরণ।\n\n"
        "আদর্শ ইংরেজি উত্তর (Model Newspaper Report):\n" + report_2024_en,
        report_2024_en,
        96, "Must-Do Board Classic",
        stepsBn=[
            "উপরে মূল ঘটনা ও হতাহতের সংখ্যা উল্লেখ করে স্পষ্ট Headline দাও এবং নিচে 'By a Staff Reporter' লেখো।",
            "বাম দিকে 'Balasore, June 3, 2023:' লিখে প্রথম বাক্যেই সবচেয়ে বড় তথ্য (২৮৫ মৃত, ১০০০ আহত, স্থান ও সময়) উপস্থাপন করো।",
            "পরবর্তী বাক্যগুলিতে সিগন্যালের ত্রুটি, স্থানীয় মানুষ-NDRF-সেনাবাহিনীর উদ্ধারকার্য ও সরকারি ক্ষতিপূরণের কথা গুছিয়ে লেখো।",
        ],
        stepsEn=[
            "Give a crisp Present-Tense headline followed by 'By a Staff Reporter' and dateline 'Balasore, June 3, 2023:' (the day after the evening crash).",
            "Follow the inverted-pyramid news style: lead with casualties, location, and time, then state the cause, rescue operations, and government compensation.",
        ],
        examinerTipBn="সংবাদ প্রতিবেদনে তারিখ সবসময় ঘটনার পরের দিনের (এখানে 3rd June 2023) দেবে, কারণ সন্ধ্যা ৭:১৫-এর দুর্ঘটনা পরের দিনের খবরের কাগজে ছাপা হয়!",
        examinerTipEn="Always date a newspaper report the day AFTER an evening incident (June 3 for a 7:15 p.m. June 2 accident), and include 'By a Staff Reporter'.",
        repeatedYears=[2018, 2020, 2024, 2025],
    ))

    notice_2024_en = (
        "ABC HIGH SCHOOL\n"
        "NOTICE\n\n"
        "Ref. No.: SC/2024/12\n"
        "Date: 5th February, 2024\n\n"
        "Inter-Class Sit-and-Draw Competition\n\n"
        "All students of Classes VII to X are hereby notified that the Student Council of our school is going to "
        "organise a Sit-and-Draw Competition on 20th February, 2024, from 11:00 a.m. to 1:00 p.m. in the School Auditorium. "
        "The theme of the competition is \"Save Nature, Save Future\". Drawing sheets will be provided by the school, "
        "while participants must bring their own colours and brushes. Attractive prizes and certificates will be awarded "
        "to the top three winners from each group.\n\n"
        "Interested students are requested to register their names with the undersigned on or before 15th February, 2024. "
        "For further details, please contact the Student Council room during recess.\n\n"
        "Countersigned by\n"
        "Headmaster\n"
        "ABC High School\n\n"
        "Sd/-\n"
        "Ritam Chatterjee\n"
        "Secretary, Student Council"
    )
    qs.append(make_q(
        YEAR, "9", "9", "C", 10, "writing",
        "লিখন দক্ষতা — বিজ্ঞপ্তি লিখন (Notice Writing)", "Writing Skills — Notice Writing",
        "তোমাদের বিদ্যালয় সপ্তম থেকে দশম শ্রেণির ছাত্রছাত্রীদের জন্য একটি বসে আঁকো (Sit-and-Draw) প্রতিযোগিতার আয়োজন করতে চলেছে। ছাত্র সংসদের সম্পাদক (Secretary of the Student Council) হিসেবে ছাত্রছাত্রীদের জানিয়ে একটি বিজ্ঞপ্তি (প্রায় ১০০ শব্দের মধ্যে) লেখো। বিজ্ঞপ্তিতে প্রতিযোগিতার তারিখ ও সময়, নাম নথিভুক্ত করার শেষ তারিখ এবং আঁকার বিষয় (theme) অবশ্যই উল্লেখ থাকবে।",
        "Your school is going to organise a sit-and-draw competition for students of Class VII–X. As the Secretary of the Student Council, write a notice (in about 100 words) informing students about this competition. Your notice must mention date and time of the competition, the last date to register students' name and the theme of the drawing.",
        "বাংলা নির্দেশিকা ও কাঠামো (WBBSE Notice Format):\n"
        "• একটি চারকোনা বক্সের মধ্যে সম্পূর্ণ Notice-টি লিখবে।\n"
        "• শীর্ষে মাঝখানে: বিদ্যালয়ের নাম -> তার নিচে বড় অক্ষরে 'NOTICE'।\n"
        "• বাম দিকে: Ref. No. (স্মারক সংখ্যা) এবং ডান দিকে: প্রকাশের তারিখ (প্রতিযোগিতার অন্তত ১০–১৫ দিন আগের তারিখ!)।\n"
        "• মাঝখানে Heading: 'Inter-Class Sit-and-Draw Competition'।\n"
        "• মূল অংশে ৪টি আবশ্যিক তথ্য: (১) প্রতিযোগিতার তারিখ ও সময়, (২) স্থান, (৩) আঁকার বিষয়/Theme, (৪) নাম লেখানোর শেষ তারিখ (প্রতিযোগিতার কয়েক দিন আগে!)।\n"
        "• নিচে ডান দিকে: তোমার নাম ও পদবি ('Secretary, Student Council'); নিচে বাম দিকে: 'Countersigned by / Headmaster'।\n\n"
        "আদর্শ ইংরেজি উত্তর (Model Notice):\n" + notice_2024_en,
        notice_2024_en,
        96, "Must-Do Board Classic",
        stepsBn=[
            "বিদ্যালয়ের নাম, 'NOTICE', Ref. No., Date এবং স্পষ্ট শিরোনাম লেখো।",
            "তিনটি তারিখের যৌক্তিক ক্রম ঠিক রাখো: Notice প্রকাশের তারিখ (5 Feb) < নাম জমা দেওয়ার শেষ তারিখ (15 Feb) < প্রতিযোগিতার তারিখ (20 Feb)।",
            "বাম নিচে Headmaster-এর Countersignature এবং ডান নিচে Secretary, Student Council-এর স্বাক্ষর বসাও।",
        ],
        stepsEn=[
            "Include all official WBBSE Notice elements: School Name, 'NOTICE', Ref. No., Date, Heading, Body, Signature & Designation, and Headmaster's Countersignature.",
            "Ensure chronological logic across the three dates: Issue Date (5 Feb) < Registration Deadline (15 Feb) < Event Date (20 Feb).",
        ],
        examinerTipBn="বিদ্যালয়ের Notice-এ 'Countersigned by Headmaster' এবং তিনটি তারিখের সঠিক ধারাবাহিকতা (Issue < Last Date < Event Date) বজায় রাখলে ১০-এ ৯–১০ পাওয়া খুব সহজ!",
        examinerTipEn="Always keep the three dates strictly sequential (Issue Date < Registration Deadline < Event Date) and include 'Countersigned by Headmaster'.",
        repeatedYears=[2019, 2022, 2024, 2026],
    ))

    return make_paper(YEAR, qs)
