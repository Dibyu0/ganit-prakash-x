# -*- coding: utf-8 -*-
"""WBBSE Madhyamik 2020 — English (Second Language) complete verified paper."""

from _pyq_english_common import make_paper, make_q

SEEN_PROSE_2020 = """1. Read the passage carefully and answer the questions that follow:
[From 'The Cat' (Unit 3) — Andrew Barton Paterson]

When the family has finished tea, and gathers round the fire, the cat casually goes out of the room. True life now begins for him. He saunters down his own backyard, springs to the top of the fence, drops lightly down to the other side. He trots across and skips to the roof of an empty shed. His movement becomes lithe and pantherlike. He looks keenly from side to side and moves noiselessly, for he has so many enemies — dogs and small boys with stones.

On top of the shed, the cat arches his back and rakes his claws once or twice through the soft bark of the old roof. He stretches himself a few times to see if every muscle is in full working order. Then, drooping his head nearly to his paws, he sends across a call to his kindred. Before long they come, gliding, graceful shadows. No longer are they the meek creatures who an hour ago were mewing for fish and milk. They are now grim fighters.

Just think how much more he gets out of his life than you do out of yours! And the sports they have, too! As they get older they go in for sport to the suburban backyards. These backyards that are dull to us, are to them hunting grounds where they have more gallant adventure than King Arthur's knights ever had."""

SEEN_POEM_2020 = """2. Read the poem and answer the questions that follow:
[From 'The Snail' — William Cowper]

To grass, or leaf, or fruit, or wall
The snail sticks close, nor fears to fall
As if he grew there, house and all,
                        Together.

Within that house secure he hides
When danger imminent betides
Of storm, or other harm besides
                        Of weather.

Give but his horns the slightest touch,
His self-collecting pow'r is such,
He shrinks into his house with much
                        Displeasure.

Where'er he dwells, he dwells alone,
Except himself has chattels none,
Well satisfied to be his own
                        Whole treasure."""

UNSEEN_2020 = """3. Read the following passage and answer the questions that follow:

Mother nature has been very generous to us by giving us so many resources of water — rainwater, rivers, lakes, melting glaciers and ground water. The demand for water is ever increasing but the supply is far from adequate.

Given the lack of water in rivers, people have been resorting to pumping out ground water for personal consumption and for farming. As a result, ground water table has fallen to alarming levels. Moreover, harmful fertilisers used for growing crops have contaminated ground water so that in many places it is not fit for drinking.

It is time to wake up. Every drop of water is a source of life. It is high time we realise that water resources are not permanent. Soon, we as a family, society and nation will be struggling to get a drop of clean potable water. We have to focus on water conservation and stop polluting our water resources.

Each one of us also needs to do our bit by avoiding use of plastic, recycling waste products and keeping our surroundings clean. Every town, every village should have an eco-friendly garbage sorting and disposal system. Every school and college should initiate programmes educating youngsters about the importance of our natural resources, especially water and air. We have to train new generations to adopt an eco-friendly way of life.

[Adapted from an article published in The Times of India, dated June 26, 2019]"""


def build_2020() -> dict:
    Y = 2020
    qs = [
        # ================= SECTION A: SEEN PROSE (12 Marks) =================
        make_q(
            Y, "1a-a", "1A(a)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: When the family gathers round the fire, the cat goes out of the room — (পরিবারের সবাই আগুনের চারপাশে বসলে বিড়ালটি কীভাবে ঘর থেকে বেরিয়ে যায়?)",
            "Write the correct alternative to complete the sentence: When the family gathers round the fire, the cat goes out of the room —",
            "(iii) casually (সহজভাবে / নির্বিকারভাবে) — প্রথম বাক্য: 'the cat casually goes out of the room.'",
            "(iii) casually",
            85, "High Priority",
            passage=SEEN_PROSE_2020,
            optionsBn=["(i) cautiously (সতর্কভাবে)", "(ii) smartly (চটপটেভাবে)", "(iii) casually (নির্বিকারভাবে)", "(iv) noiselessly (নিঃশব্দে)"],
            optionsEn=["(i) cautiously", "(ii) smartly", "(iii) casually", "(iv) noiselessly"],
            correctOptionIndex=2,
            stepsBn=["প্রথম অনুচ্ছেদের প্রথম বাক্যে সরাসরি লেখা আছে: 'the cat casually goes out of the room.'"],
            stepsEn=["Sentence 1 directly states: 'the cat casually goes out of the room.'"],
            repeatedYears=[2020, 2025],
        ),
        make_q(
            Y, "1a-b", "1A(b)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Sauntering down his own backyard, the cat jumps to the top of the — (নিজের বাড়ির পিছনের উঠোন দিয়ে হাঁটতে হাঁটতে বিড়ালটি কিসের ওপরে লাফিয়ে ওঠে?)",
            "Write the correct alternative to complete the sentence: Sauntering down his own backyard, the cat jumps to the top of the —",
            "(i) fence (বেড়ার ওপরে) — পাঠ্যাংশের বাক্য: 'He saunters down his own backyard, springs to the top of the fence'.",
            "(i) fence",
            83, "High Priority",
            optionsBn=["(i) fence (বেড়া)", "(ii) roof (ছাদ)", "(iii) other side (অপর প্রান্ত)", "(iv) shed (চালাঘর)"],
            optionsEn=["(i) fence", "(ii) roof", "(iii) other side", "(iv) shed"],
            correctOptionIndex=0,
            stepsBn=["প্রথম অনুচ্ছেদ: 'He saunters down his own backyard, springs to the top of the fence' ('springs' = jumps)।"],
            stepsEn=["'Springs to the top of the fence' matches 'jumps to the top of the fence'."],
            repeatedYears=[2020, 2025],
        ),
        make_q(
            Y, "1a-c", "1A(c)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The cat looks keenly from side to side and moves — (বিড়ালটি চারদিকে তীক্ষ্ণ দৃষ্টিতে তাকায় এবং কীভাবে চলাফেরা করে?)",
            "Write the correct alternative to complete the sentence: The cat looks keenly from side to side and moves —",
            "(iv) noiselessly (নিঃশব্দে) — পাঠ্যাংশের বাক্য: 'He looks keenly from side to side and moves noiselessly'.",
            "(iv) noiselessly",
            84, "High Priority",
            optionsBn=["(i) carefully (সাবধানে)", "(ii) anxiously (উদ্বিগ্নভাবে)", "(iii) fearfully (ভীতভাবে)", "(iv) noiselessly (নিঃশব্দে)"],
            optionsEn=["(i) carefully", "(ii) anxiously", "(iii) fearfully", "(iv) noiselessly"],
            correctOptionIndex=3,
            stepsBn=["প্রথম অনুচ্ছেদের শেষ বাক্য: 'He looks keenly from side to side and moves noiselessly...'।"],
            stepsEn=["Paragraph 1 states verbatim: 'He looks keenly from side to side and moves noiselessly'."],
            repeatedYears=[2020, 2025],
        ),
        make_q(
            Y, "1a-d", "1A(d)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: On top of the shed the cat — (চালাঘরের ছাদে উঠে বিড়ালটি কী করে?)",
            "Write the correct alternative to complete the sentence: On top of the shed the cat —",
            "(ii) arches his back (তার পিঠ ধনুকের মতো বাঁকায়) — দ্বিতীয় অনুচ্ছেদ: 'On top of the shed, the cat arches his back...'",
            "(ii) arches his back",
            83, "High Priority",
            optionsBn=["(i) mews (মিউ মিউ করে)", "(ii) arches his back (পিঠ ধনুকের মতো বাঁকায়)", "(iii) goes to sleep (ঘুমাতে যায়)", "(iv) fights (লড়াই করে)"],
            optionsEn=["(i) mews", "(ii) arches his back", "(iii) goes to sleep", "(iv) fights"],
            correctOptionIndex=1,
            stepsBn=["দ্বিতীয় অনুচ্ছেদের প্রথম বাক্য: 'On top of the shed, the cat arches his back and rakes his claws...'।"],
            stepsEn=["Paragraph 2 opens with: 'On top of the shed, the cat arches his back'."],
            repeatedYears=[2020, 2025],
        ),
        make_q(
            Y, "1a-e", "1A(e)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: As the cats get older they go in for sport to the — (বিড়ালগুলি বড় হওয়ার সঙ্গে সঙ্গে খেলাধুলার জন্য কোথায় যায়?)",
            "Write the correct alternative to complete the sentence: As the cats get older they go in for sport to the —",
            "(iv) suburban backyard (শহরতলির বাড়ির পিছনের উঠোনে) — তৃতীয় অনুচ্ছেদ: 'As they get older they go in for sport to the suburban backyards.'",
            "(iv) suburban backyard",
            84, "High Priority",
            optionsBn=[
                "(i) neighbouring house (প্রতিবেশীর বাড়ি)",
                "(ii) old roof (পুরোনো ছাদ)",
                "(iii) empty shed (ফাঁকা চালাঘর)",
                "(iv) suburban backyard (শহরতলির উঠোন)",
            ],
            optionsEn=["(i) neighbouring house", "(ii) old roof", "(iii) empty shed", "(iv) suburban backyard"],
            correctOptionIndex=3,
            stepsBn=["তৃতীয় অনুচ্ছেদে আছে: 'As they get older they go in for sport to the suburban backyards.'"],
            stepsEn=["Paragraph 3 states verbatim: 'they go in for sport to the suburban backyards'."],
            repeatedYears=[2020, 2025],
        ),
        make_q(
            Y, "1b-i", "1B(i)", "A-Seen", 1, "fill",
            "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: The family gathers round the fire after ____________________.",
            "Complete the following sentence with information from the text: The family gathers round the fire after ____________________.",
            "finishing tea (অথবা: it has finished tea). (চা খাওয়া শেষ করে পরিবারটি আগুনের চারপাশে জড়ো হয়।)",
            "finishing tea (or: it has finished tea).",
            84, "High Priority",
            stepsBn=["প্রথম বাক্য: 'When the family has finished tea, and gathers round the fire' — 'after'-এর পর Gerund ('finishing tea') বা Present Perfect ('it has finished tea') বসালে ব্যাকরণ নিখুঁত থাকে।"],
            stepsEn=["Keep tense harmony with 'gathers' (Simple Present): 'after finishing tea' or 'after it has finished tea'."],
            examinerTipBn="প্রশ্নে 'gathers' Present Tense-এ থাকায় 'after they had finished' (Past Perfect) লিখবে না—সঠিক রূপ 'finishing tea' বা 'it has finished tea'!",
            examinerTipEn="Avoid mixing Past Perfect ('had finished') with Simple Present 'gathers'; write 'finishing tea' or 'it has finished tea'.",
            repeatedYears=[2020, 2025],
        ),
        make_q(
            Y, "1b-ii", "1B(ii)", "A-Seen", 1, "fill",
            "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: The cat skips to the roof of an empty shed where his movement becomes ____________________.",
            "Complete the following sentence with information from the text: The cat skips to the roof of an empty shed where his movement becomes ____________________.",
            "lithe and pantherlike. (খালি চালাঘরের ছাদে লাফিয়ে উঠে তার চলাফেরা চিতাবাঘের মতো নমনীয় ও ক্ষিপ্র হয়ে ওঠে।)",
            "lithe and pantherlike.",
            83, "High Priority",
            stepsBn=["প্রথম অনুচ্ছেদে আছে: 'He trots across and skips to the roof of an empty shed. His movement becomes lithe and pantherlike.'"],
            stepsEn=["From paragraph 1 verbatim: 'lithe and pantherlike.'"],
            repeatedYears=[2020, 2025],
        ),
        make_q(
            Y, "1b-iii", "1B(iii)", "A-Seen", 1, "fill",
            "পঠিত গদ্য — The Cat", "Seen Prose — The Cat",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: The cat stretches himself a few times to feel if ____________________.",
            "Complete the following sentence with information from the text: The cat stretches himself a few times to feel if ____________________.",
            "every muscle is in full working order. (প্রতিটি পেশি ঠিকঠাক কাজ করছে কি না তা পরখ করতে বিড়ালটি কয়েকবার গা-মোড়া দেয়।)",
            "every muscle is in full working order.",
            83, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদ: 'He stretches himself a few times to see if every muscle is in full working order.'"],
            stepsEn=["Paragraph 2 states verbatim: 'every muscle is in full working order.'"],
            repeatedYears=[2020, 2025],
        ),
        make_q(
            Y, "1c-i", "1C(i)", "A-Seen", 2, "tf",
            "পঠিত গদ্য — সত্য/মিথ্যা ও সহায়ক বাক্য", "Seen Prose — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং পাঠ্যাংশ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nThe cat sends across a call to his kindred by stretching himself a few times. (বিড়ালটি কয়েকবার গা-মোড়া দিয়ে তার স্বজাতিদের ডেকে পাঠায়।)",
            "State whether the statement is True ('T') or False ('F') and provide sentences/phrases/words in support of your answer:\nThe cat sends across a call to his kindred by stretching himself a few times.",
            "উত্তর: F (মিথ্যা)\nSupporting Statement: \"Then, drooping his head nearly to his paws, he sends across a call to his kindred.\"\n\nবাংলা ব্যাখ্যা: বিড়ালটি গা-মোড়া দিয়ে নয়, বরং মাথাটি থাবার কাছাকাছি নামিয়ে এনে ('drooping his head nearly to his paws') স্বজাতিদের ডাকে।",
            "F (False)\nSupporting Statement: \"Then, drooping his head nearly to his paws, he sends across a call to his kindred.\"",
            87, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদে স্পষ্ট বলা আছে সে মাথা থাবার কাছে নামিয়ে ডেকে পাঠায়, গা-মোড়া দিয়ে নয় -> False (F)।"],
            stepsEn=["The cat calls his kindred by 'drooping his head nearly to his paws', not by stretching -> False (F)."],
            repeatedYears=[2020, 2025],
        ),
        make_q(
            Y, "1c-ii", "1C(ii)", "A-Seen", 2, "tf",
            "পঠিত গদ্য — সত্য/মিথ্যা ও সহায়ক বাক্য", "Seen Prose — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং পাঠ্যাংশ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nThe cats behave as gallantly as King Arthur's knights. (বিড়ালগুলি রাজা আর্থারের নাইটদের সমান বীরত্বপূর্ণ আচরণ করে।)",
            "State whether the statement is True ('T') or False ('F') and provide sentences/phrases/words in support of your answer:\nThe cats behave as gallantly as King Arthur's knights.",
            "উত্তর: F (মিথ্যা)\nSupporting Statement: \"These backyards that are dull to us, are to them hunting grounds where they have more gallant adventure than King Arthur's knights ever had.\"\n\nবাংলা ব্যাখ্যা: বিবৃতিতে সমান বীরত্বের ('as gallantly as') কথা বলা হয়েছে, কিন্তু পাঠ্যাংশ অনুযায়ী বিড়ালদের অভিযান রাজা আর্থারের নাইটদের চেয়েও বেশি বীরত্বপূর্ণ ('more gallant adventure than') -> তাই বিবৃতিটি মিথ্যা (F)।",
            "F (False)\nSupporting Statement: \"These backyards that are dull to us, are to them hunting grounds where they have more gallant adventure than King Arthur's knights ever had.\"",
            90, "Must-Do Board Classic",
            stepsBn=["'as gallantly as' (সমান) বনাম পাঠ্যাংশের 'more gallant adventure than' (অধিকতর বীরত্বপূর্ণ) — এই তুলনামূলক পার্থক্যের কারণে বিবৃতিটি False (F)।"],
            stepsEn=["The passage states they have 'more gallant adventure than King Arthur's knights ever had', disproving equal degree 'as gallantly as' -> False (F)."],
            examinerTipBn="তুলনামূলক শব্দের ('as...as' বনাম 'more...than') সূক্ষ্ম পার্থক্য ধরতে পারাই মাধ্যমিকের T/F-এ পূর্ণ নম্বর পাওয়ার চাবিকাঠি!",
            examinerTipEn="Watch degree-of-comparison traps: 'as gallantly as' is contradicted by 'more gallant ... than'.",
            repeatedYears=[2020, 2025],
        ),

        # ================= SECTION A: SEEN POEM (8 Marks) =================
        make_q(
            Y, "2a-a", "2A(a)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — The Snail", "Seen Poem — The Snail",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The snail is not afraid to — (শামুক কী করতে ভয় পায় না?)",
            "Write the correct alternative to complete the sentence: The snail is not afraid to —",
            "(iii) fall (পড়ে যেতে) — দ্বিতীয় পঙ্‌ক্তি: 'The snail sticks close, nor fears to fall'।",
            "(iii) fall",
            86, "High Priority",
            passage=SEEN_POEM_2020,
            optionsBn=["(i) fight (লড়াই করতে)", "(ii) hide (লুকাতে)", "(iii) fall (পড়ে যেতে)", "(iv) touch (স্পর্শ করতে)"],
            optionsEn=["(i) fight", "(ii) hide", "(iii) fall", "(iv) touch"],
            correctOptionIndex=2,
            stepsBn=["প্রথম স্তবকের দ্বিতীয় পঙ্‌ক্তি: 'The snail sticks close, nor fears to fall' ('nor fears' = is not afraid)।"],
            stepsEn=["Line 2 states: 'The snail sticks close, nor fears to fall'."],
            repeatedYears=[2020, 2026],
        ),
        make_q(
            Y, "2a-b", "2A(b)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — The Snail", "Seen Poem — The Snail",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The snail faces imminent danger when there is — (কিসের উপস্থিতিতে শামুক আসন্ন বিপদের সম্মুখীন হয়?)",
            "Write the correct alternative to complete the sentence: The snail faces imminent danger when there is —",
            "(i) storm (ঝড়) — দ্বিতীয় স্তবক: 'When danger imminent betides / Of storm, or other harm besides / Of weather.'",
            "(i) storm",
            87, "High Priority",
            optionsBn=["(i) storm (ঝড়)", "(ii) rain (বৃষ্টি)", "(iii) thunder (বজ্রধ্বনি)", "(iv) lightning (বিদ্যুৎ চমক)"],
            optionsEn=["(i) storm", "(ii) rain", "(iii) thunder", "(iv) lightning"],
            correctOptionIndex=0,
            stepsBn=["দ্বিতীয় স্তবকে স্পষ্ট বলা আছে: 'When danger imminent betides / Of storm...'।"],
            stepsEn=["Stanza 2 names 'storm' directly as the imminent danger."],
            repeatedYears=[2020, 2026],
        ),
        make_q(
            Y, "2a-c", "2A(c)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — The Snail", "Seen Poem — The Snail",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: With the slightest touch the snail shrinks into his house with much — (সামান্যতম স্পর্শেই শামুক অত্যন্ত কী নিয়ে নিজের খোলসের ভেতর গুটিয়ে যায়?)",
            "Write the correct alternative to complete the sentence: With the slightest touch the snail shrinks into his house with much —",
            "(ii) displeasure (অসন্তোষ / বিরক্তি নিয়ে) — তৃতীয় স্তবক: 'He shrinks into his house with much / Displeasure.'",
            "(ii) displeasure",
            89, "Must-Do Board Classic",
            optionsBn=["(i) delight (আনন্দ)", "(ii) displeasure (অসন্তোষ)", "(iii) defiance (অবজ্ঞা)", "(iv) pain (ব্যথা)"],
            optionsEn=["(i) delight", "(ii) displeasure", "(iii) defiance", "(iv) pain"],
            correctOptionIndex=1,
            stepsBn=["তৃতীয় স্তবকের শেষ দুটি পঙ্‌ক্তি হুবহু: 'He shrinks into his house with much / Displeasure.' (সতর্কতা: কিছু ওয়েবসাইটে ভুল করে 'pain' লেখা থাকে!)।"],
            stepsEn=["Stanza 3 ends verbatim with 'He shrinks into his house with much / Displeasure.'"],
            repeatedYears=[2020, 2026],
        ),
        make_q(
            Y, "2a-d", "2A(d)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — The Snail", "Seen Poem — The Snail",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: In the house the snail lives — (নিজের ঘরে শামুক কীভাবে বাস করে?)",
            "Write the correct alternative to complete the sentence: In the house the snail lives —",
            "(i) alone (একাকী) — চতুর্থ স্তবক: 'Where'er he dwells, he dwells alone,'।",
            "(i) alone",
            85, "High Priority",
            optionsBn=["(i) alone (একাকী)", "(ii) with others (অন্যদের সাথে)", "(iii) with chattels (সম্পত্তির সাথে)", "(iv) with family (পরিবারের সাথে)"],
            optionsEn=["(i) alone", "(ii) with others", "(iii) with chattels", "(iv) with family"],
            correctOptionIndex=0,
            stepsBn=["চতুর্থ স্তবকের প্রথম পঙ্‌ক্তি: 'Where'er he dwells, he dwells alone,'।"],
            stepsEn=["Line 13 states verbatim: 'Where'er he dwells, he dwells alone'."],
            repeatedYears=[2020, 2026],
        ),
        make_q(
            Y, "2b-i", "2B(i)", "A-Seen", 2, "short",
            "পঠিত কবিতা — The Snail (সংক্ষিপ্ত প্রশ্নোত্তর)", "Seen Poem — The Snail (Short Questions)",
            "নিচের প্রশ্নটির উত্তর দাও: What does the snail stick close to? (শামুক কিসের সঙ্গে নিবিড়ভাবে লেগে থাকে?)",
            "Answer the following question: What does the snail stick close to?",
            "ইংরেজি উত্তর: The snail sticks close to grass, leaf, fruit, or wall, as if it grew there along with its house.\n\nবাংলা ব্যাখ্যা: শামুক ঘাস, পাতা, ফল বা দেওয়ালের সঙ্গে এতটাই নিবিড়ভাবে লেগে থাকে যেন সে নিজের ঘরসহ সেখানেই বেড়ে উঠেছে।",
            "The snail sticks close to grass, leaf, fruit, or wall.",
            85, "High Priority",
            stepsBn=["প্রথম স্তবকের প্রথম পঙ্‌ক্তি থেকে চারটি বস্তুর নামই (grass, leaf, fruit, wall) Simple Present Tense ('sticks close to')-এ উল্লেখ করো।"],
            stepsEn=["Name all four surfaces from line 1: grass, leaf, fruit, or wall."],
            repeatedYears=[2020, 2026],
        ),
        make_q(
            Y, "2b-ii", "2B(ii)", "A-Seen", 2, "short",
            "পঠিত কবিতা — The Snail (সংক্ষিপ্ত প্রশ্নোত্তর)", "Seen Poem — The Snail (Short Questions)",
            "নিচের প্রশ্নটির উত্তর দাও: What does the snail do when it faces danger? (বিপদের সম্মুখীন হলে শামুক কী করে?)",
            "Answer the following question: What does the snail do when it faces danger?",
            "ইংরেজি উত্তর: When the snail faces imminent danger of storm or other harm of weather, it hides itself securely within its house (shell).\n\nবাংলা ব্যাখ্যা: ঝড় বা বিরূপ আবহাওয়ার আসন্ন বিপদের সম্মুখীন হলে শামুক নিজেকে নিরাপদে তার ঘর অর্থাৎ খোলসের ভেতর লুকিয়ে ফেলে।",
            "When the snail faces imminent danger of storm or other harm of weather, it hides itself securely within its house.",
            87, "High Priority",
            stepsBn=["দ্বিতীয় স্তবক ('Within that house secure he hides / When danger imminent betides / Of storm, or other harm besides / Of weather.') অবলম্বনে Simple Present Tense-এ পূর্ণ উত্তর লেখো।"],
            stepsEn=["Paraphrase stanza 2 concisely in Simple Present: it hides securely within its house whenever danger of storm or bad weather approaches."],
            repeatedYears=[2020, 2026],
        ),

        # ================= SECTION A: UNSEEN PASSAGE (20 Marks) =================
        make_q(
            Y, "3a-i", "3A(i)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — জল সংরক্ষণ ও পরিবেশবান্ধব জীবন", "Unseen Passage — Water Conservation",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: The demand for water is increasing but the supply of water is — (জলের চাহিদা বাড়ছে কিন্তু জলের জোগান—)",
            "Tick the right answer: The demand for water is increasing but the supply of water is —",
            "(c) inadequate (অপর্যাপ্ত) — প্রথম অনুচ্ছেদ: 'the supply is far from adequate' (= inadequate)।",
            "(c) inadequate",
            82, "High Priority",
            passage=UNSEEN_2020,
            optionsBn=["(a) adequate (পর্যাপ্ত)", "(b) surplus (উদ্বৃত্ত)", "(c) inadequate (অপর্যাপ্ত)", "(d) plentiful (প্রচুর)"],
            optionsEn=["(a) adequate", "(b) surplus", "(c) inadequate", "(d) plentiful"],
            correctOptionIndex=2,
            stepsBn=["'far from adequate' কথাটির অর্থ হলো 'inadequate' (অপর্যাপ্ত)।"],
            stepsEn=["'Far from adequate' directly means 'inadequate'."],
        ),
        make_q(
            Y, "3a-ii", "3A(ii)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — জল সংরক্ষণ ও পরিবেশবান্ধব জীবন", "Unseen Passage — Water Conservation",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: People have been resorting to pumping out ground water due to — (কিসের কারণে মানুষ ভূগর্ভস্থ জল পাম্প করে তুলতে বাধ্য হচ্ছে?)",
            "Tick the right answer: People have been resorting to pumping out ground water due to —",
            "(a) lack of water in the rivers (নদীগুলিতে জলের অভাবের কারণে)।",
            "(a) lack of water in the rivers",
            81, "High Priority",
            optionsBn=[
                "(a) lack of water in the rivers (নদীতে জলের অভাব)",
                "(b) scanty rainfall (স্বল্প বৃষ্টিপাত)",
                "(c) drying up of wells (কুয়ো শুকিয়ে যাওয়া)",
                "(d) melting glaciers (হিমবাহ গলে যাওয়া)",
            ],
            optionsEn=[
                "(a) lack of water in the rivers",
                "(b) scanty rainfall",
                "(c) drying up of wells",
                "(d) melting glaciers",
            ],
            correctOptionIndex=0,
            stepsBn=["দ্বিতীয় অনুচ্ছেদের প্রথম বাক্য: 'Given the lack of water in rivers, people have been resorting to pumping out ground water...'।"],
            stepsEn=["Paragraph 2 opens with: 'Given the lack of water in rivers, people have been resorting to pumping out ground water'."],
        ),
        make_q(
            Y, "3a-iii", "3A(iii)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — জল সংরক্ষণ ও পরিবেশবান্ধব জীবন", "Unseen Passage — Water Conservation",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: The ground water table has — (ভূগর্ভস্থ জলস্তর কী হয়েছে?)",
            "Tick the right answer: The ground water table has —",
            "(b) dropped (নেমে গেছে) — দ্বিতীয় অনুচ্ছেদ: 'ground water table has fallen to alarming levels' ('fallen' = 'dropped')।",
            "(b) dropped",
            81, "High Priority",
            optionsBn=["(a) risen (উঠেছে)", "(b) dropped (নেমে গেছে)", "(c) increased (বেড়েছে)", "(d) remained stable (স্থির রয়েছে)"],
            optionsEn=["(a) risen", "(b) dropped", "(c) increased", "(d) remained stable"],
            correctOptionIndex=1,
            stepsBn=["'has fallen to alarming levels' — এখানে 'fallen'-এর সমার্থক 'dropped'।"],
            stepsEn=["'Has fallen' matches 'dropped'."],
        ),
        make_q(
            Y, "3a-iv", "3A(iv)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — জল সংরক্ষণ ও পরিবেশবান্ধব জীবন", "Unseen Passage — Water Conservation",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: Ground water is contaminated by — (ভূগর্ভস্থ জল কিসের দ্বারা দূষিত হচ্ছে?)",
            "Tick the right answer: Ground water is contaminated by —",
            "(c) harmful fertilisers (ক্ষতিকর রাসায়নিক সার দ্বারা)।",
            "(c) harmful fertilisers",
            82, "High Priority",
            optionsBn=[
                "(a) irrigation (জলসেচ)",
                "(b) construction of roads (রাস্তা নির্মাণ)",
                "(c) harmful fertilisers (ক্ষতিকর সার)",
                "(d) pumping out of water (জল তোলা)",
            ],
            optionsEn=["(a) irrigation", "(b) construction of roads", "(c) harmful fertilisers", "(d) pumping out of water"],
            correctOptionIndex=2,
            stepsBn=["দ্বিতীয় অনুচ্ছেদের শেষ বাক্য: 'harmful fertilisers used for growing crops have contaminated ground water...'।"],
            stepsEn=["Paragraph 2 states: 'harmful fertilisers used for growing crops have contaminated ground water'."],
        ),
        make_q(
            Y, "3a-v", "3A(v)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — জল সংরক্ষণ ও পরিবেশবান্ধব জীবন", "Unseen Passage — Water Conservation",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: It is high time we realise that water resources are — (আমাদের উপলব্ধি করার উপযুক্ত সময় এসেছে যে জলসম্পদ—)",
            "Tick the right answer: It is high time we realise that water resources are —",
            "(c) impermanent (অস্থায়ী / চিরস্থায়ী নয়) — তৃতীয় অনুচ্ছেদ: 'water resources are not permanent' (= impermanent)।",
            "(c) impermanent",
            84, "High Priority",
            optionsBn=["(a) permanent (স্থায়ী)", "(b) potable (পানযোগ্য)", "(c) impermanent (অস্থায়ী)", "(d) abundant (প্রচুর)"],
            optionsEn=["(a) permanent", "(b) potable", "(c) impermanent", "(d) abundant"],
            correctOptionIndex=2,
            stepsBn=["তৃতীয় অনুচ্ছেদে আছে: 'It is high time we realise that water resources are not permanent.' ('not permanent' = impermanent)।"],
            stepsEn=["'Not permanent' directly equals 'impermanent'."],
        ),
        make_q(
            Y, "3a-vi", "3A(vi)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — জল সংরক্ষণ ও পরিবেশবান্ধব জীবন", "Unseen Passage — Water Conservation",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: Each one of us must avoid the use of — (আমাদের প্রত্যেকের কিসের ব্যবহার বর্জন করা উচিত?)",
            "Tick the right answer: Each one of us must avoid the use of —",
            "(d) plastic (প্লাস্টিক) — চতুর্থ অনুচ্ছেদ: 'Each one of us also needs to do our bit by avoiding use of plastic'।",
            "(d) plastic",
            80, "High Priority",
            optionsBn=["(a) copper (তামা)", "(b) paper (কাগজ)", "(c) jute (পাট)", "(d) plastic (প্লাস্টিক)"],
            optionsEn=["(a) copper", "(b) paper", "(c) jute", "(d) plastic"],
            correctOptionIndex=3,
            stepsBn=["চতুর্থ অনুচ্ছেদের প্রথম বাক্যে আছে: 'by avoiding use of plastic'।"],
            stepsEn=["Paragraph 4 opens with 'avoiding use of plastic'."],
        ),
        make_q(
            Y, "3b-i", "3B(i)", "A-Unseen", 2, "tf",
            "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nPeople have been resorting to pumping out ground water for construction work. (নির্মাণকাজের জন্য মানুষ ভূগর্ভস্থ জল পাম্প করে তুলছে।)",
            "State whether the statement is 'True' (T) or 'False' (F) and pick out suitable line(s) or phrase(s) from the passage in support of your answer:\nPeople have been resorting to pumping out ground water for construction work.",
            "উত্তর: F (মিথ্যা)\nSupporting Statement: \"Given the lack of water in rivers, people have been resorting to pumping out ground water for personal consumption and for farming.\"\n\nবাংলা ব্যাখ্যা: নির্মাণকাজের ('construction work') জন্য নয়, বরং ব্যক্তিগত ব্যবহার ও চাষাবাদের ('for personal consumption and for farming') জন্য ভূগর্ভস্থ জল তোলা হচ্ছে।",
            "F (False)\nSupporting Statement: \"Given the lack of water in rivers, people have been resorting to pumping out ground water for personal consumption and for farming.\"",
            85, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদে 'for personal consumption and for farming' বলা আছে, 'construction work' নয় -> False (F)।"],
            stepsEn=["Ground water is pumped 'for personal consumption and for farming', not construction work -> False (F)."],
        ),
        make_q(
            Y, "3b-ii", "3B(ii)", "A-Unseen", 2, "tf",
            "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nWater is valuable because it is a source of life. (জল মূল্যবান কারণ এটি জীবনের উৎস।)",
            "State whether the statement is 'True' (T) or 'False' (F) and pick out suitable line(s) or phrase(s) from the passage in support of your answer:\nWater is valuable because it is a source of life.",
            "উত্তর: T (সত্য)\nSupporting Statement: \"Every drop of water is a source of life.\"\n\nবাংলা ব্যাখ্যা: প্রতিটি ফোঁটা জল জীবনের উৎস—অতএব বিবৃতিটি সত্য (T)।",
            "T (True)\nSupporting Statement: \"Every drop of water is a source of life.\"",
            83, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদের দ্বিতীয় বাক্য: 'Every drop of water is a source of life.' -> True (T)।"],
            stepsEn=["Paragraph 3 states verbatim: 'Every drop of water is a source of life.' -> True (T)."],
        ),
        make_q(
            Y, "3b-iii", "3B(iii)", "A-Unseen", 2, "tf",
            "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nSoon, it will be easy for us to get clean potable water. (শীঘ্রই বিশুদ্ধ পানীয় জল পাওয়া আমাদের জন্য সহজ হয়ে উঠবে।)",
            "State whether the statement is 'True' (T) or 'False' (F) and pick out suitable line(s) or phrase(s) from the passage in support of your answer:\nSoon, it will be easy for us to get clean potable water.",
            "উত্তর: F (মিথ্যা)\nSupporting Statement: \"Soon, we as a family, society and nation will be struggling to get a drop of clean potable water.\"\n\nবাংলা ব্যাখ্যা: বিশুদ্ধ পানীয় জল পাওয়া সহজ হবে না, বরং এক ফোঁটা পানীয় জলের জন্য আমাদের সংগ্রাম করতে হবে ('will be struggling')।",
            "F (False)\nSupporting Statement: \"Soon, we as a family, society and nation will be struggling to get a drop of clean potable water.\"",
            85, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদে 'will be struggling to get a drop of clean potable water' কথাটি 'easy'-র সরাসরি বিপরীত -> False (F)।"],
            stepsEn=["'Will be struggling to get a drop of clean potable water' directly contradicts 'easy' -> False (F)."],
        ),
        make_q(
            Y, "3c-i", "3C(i)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: How has Mother Nature been generous to us? (প্রকৃতি মাতা কীভাবে আমাদের প্রতি উদার হয়েছেন?)",
            "Answer the following question: How has Mother Nature been generous to us?",
            "ইংরেজি উত্তর: Mother Nature has been very generous to us by giving us so many resources of water — rainwater, rivers, lakes, melting glaciers, and ground water.\n\nবাংলা ব্যাখ্যা: প্রকৃতি মাতা আমাদের বৃষ্টির জল, নদনদী, হ্রদ, গলিত হিমবাহ ও ভূগর্ভস্থ জলের মতো বহু জলসম্পদ দান করে আমাদের প্রতি উদারতা দেখিয়েছেন।",
            "Mother Nature has been very generous to us by giving us many resources of water — rainwater, rivers, lakes, melting glaciers, and ground water.",
            83, "High Priority",
            stepsBn=["প্রথম বাক্য থেকে পাঁচটি জলসম্পদের নামই (rainwater, rivers, lakes, melting glaciers, ground water) উল্লেখ করো।"],
            stepsEn=["List all five water resources mentioned in sentence 1: rainwater, rivers, lakes, melting glaciers, and ground water."],
        ),
        make_q(
            Y, "3c-ii", "3C(ii)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: What should be our immediate focus regarding water? (জল সম্পর্কে আমাদের তাৎক্ষণিক লক্ষ্য কী হওয়া উচিত?)",
            "Answer the following question: What should be our immediate focus regarding water?",
            "ইংরেজি উত্তর: Regarding water, our immediate focus should be on water conservation and stopping the pollution of our water resources.\n\nবাংলা ব্যাখ্যা: জল সম্পর্কে আমাদের তাৎক্ষণিক লক্ষ্য হওয়া উচিত জল সংরক্ষণ এবং জলসম্পদ দূষণ বন্ধ করা।",
            "Regarding water, our immediate focus should be on water conservation and stopping the pollution of our water resources.",
            85, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদের শেষ বাক্য ('We have to focus on water conservation and stop polluting our water resources') থেকে দুটি দিকই উল্লেখ করো।"],
            stepsEn=["Include both points from the closing sentence of paragraph 3: water conservation and stopping pollution of water resources."],
        ),
        make_q(
            Y, "3c-iii", "3C(iii)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: What should every town and every village have to keep the surroundings clean? (চারপাশ পরিষ্কার রাখার জন্য প্রতিটি শহর ও গ্রামে কী থাকা উচিত?)",
            "Answer the following question: What should every town and every village have to keep the surroundings clean?",
            "ইংরেজি উত্তর: Every town and every village should have an eco-friendly garbage sorting and disposal system to keep the surroundings clean.\n\nবাংলা ব্যাখ্যা: চারপাশ পরিষ্কার রাখার জন্য প্রতিটি শহর ও গ্রামে পরিবেশবান্ধব বর্জ্য পৃথকীকরণ ও নিষ্কাশন ব্যবস্থা (eco-friendly garbage sorting and disposal system) থাকা উচিত।",
            "Every town and every village should have an eco-friendly garbage sorting and disposal system to keep the surroundings clean.",
            86, "High Priority",
            stepsBn=["চতুর্থ অনুচ্ছেদের দ্বিতীয় বাক্য: 'Every town, every village should have an eco-friendly garbage sorting and disposal system.' — হুবহু মূল ব্যবস্থাটির নাম লেখো।"],
            stepsEn=["Cite the exact system named in paragraph 4: 'an eco-friendly garbage sorting and disposal system'."],
        ),
        make_q(
            Y, "3c-iv", "3C(iv)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: What kind of programmes should every school and college initiate? (প্রতিটি বিদ্যালয় ও মহাবিদ্যালয়ের কী ধরনের কর্মসূচি গ্রহণ করা উচিত?)",
            "Answer the following question: What kind of programmes should every school and college initiate?",
            "ইংরেজি উত্তর: Every school and college should initiate programmes educating youngsters about the importance of our natural resources, especially water and air, and training them to adopt an eco-friendly way of life.\n\nবাংলা ব্যাখ্যা: প্রতিটি স্কুল ও কলেজের উচিত তরুণদের আমাদের প্রাকৃতিক সম্পদ—বিশেষত জল ও বায়ুর গুরুত্ব সম্পর্কে শিক্ষিত করা এবং পরিবেশবান্ধব জীবনযাত্রায় প্রশিক্ষিত করার কর্মসূচি গ্রহণ করা।",
            "Every school and college should initiate programmes educating youngsters about the importance of our natural resources, especially water and air, and training them to adopt an eco-friendly way of life.",
            85, "High Priority",
            stepsBn=["চতুর্থ অনুচ্ছেদের শেষ দুটি বাক্যের মূল ভাব ('educating youngsters about the importance of our natural resources, especially water and air') স্পষ্টভাবে লেখো।"],
            stepsEn=["State the programmes directly from paragraph 4: educating youngsters about natural resources (especially water and air) and an eco-friendly way of life."],
        ),

        # ================= SECTION B: GRAMMAR & VOCABULARY (20 Marks) =================
        make_q(
            Y, "4", "4", "B", 3, "grammar",
            "ব্যাকরণ — ক্রিয়ার সঠিক রূপ (Tense / Verb Forms)", "Grammar — Proper Forms of Verbs",
            "বন্ধনীর বিকল্পগুলি থেকে সঠিক ক্রিয়াপদ বেছে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nRina who __________ (have been/has been/is being) ill for a month __________ (will visit/visited/had visited) the doctor last Monday. The doctor __________ (advised/had advised/will advise) her complete bed rest.",
            "Write the correct alternatives to fill in the blanks (1×3 = 3):\nRina who __________ (have been/has been/is being) ill for a month __________ (will visit/visited/had visited) the doctor last Monday. The doctor __________ (advised/had advised/will advise) her complete bed rest.",
            "সঠিক উত্তর: (1) has been, (2) visited, (3) advised\n\nসম্পূর্ণ অনুচ্ছেদ: Rina who **has been** ill for a month **visited** the doctor last Monday. The doctor **advised** her complete bed rest.",
            "(1) has been, (2) visited, (3) advised\n\nCompleted passage: Rina who has been ill for a month visited the doctor last Monday. The doctor advised her complete bed rest.",
            92, "Must-Do Board Classic",
            stepsBn=[
                "প্রথম শূন্যস্থান — 'has been': 'Rina' একবচন (3rd person singular) এবং 'for a month' (সময়কাল) থাকায় Present Perfect 'has been' বসে ('have been' বহুবচনের জন্য)।",
                "দ্বিতীয় শূন্যস্থান — 'visited': নির্দিষ্ট অতীত সময় 'last Monday' থাকায় Simple Past Tense ('visited') বসে।",
                "তৃতীয় শূন্যস্থান — 'advised': ডাক্তারের কাছে যাওয়ার পরের ঘটনা হিসেবে Simple Past ('advised') বসে।"
            ],
            stepsEn=[
                "Blank 1 — 'has been': Singular subject 'Rina' + duration 'for a month' -> Present Perfect 'has been'.",
                "Blank 2 — 'visited': Definite past time marker 'last Monday' requires Simple Past 'visited'.",
                "Blank 3 — 'advised': Subsequent past event takes Simple Past 'advised'."
            ],
            examinerTipBn="'last Monday', 'yesterday', 'ago' ইত্যাদি নির্দিষ্ট অতীত সময়ের উল্লেখ থাকলে সর্বদা Simple Past Tense বসে—Past Perfect নয়!",
            examinerTipEn="Definite past time markers ('last Monday', 'yesterday', 'ago') always require Simple Past tense.",
            repeatedYears=[2017, 2018, 2019, 2020, 2022, 2023],
        ),
        make_q(
            Y, "5a", "5A", "B", 3, "grammar",
            "ব্যাকরণ — Articles ও Prepositions", "Grammar — Articles and Prepositions",
            "উপযুক্ত Article ও Preposition বসিয়ে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nWrestling is one of __________ oldest sports in the world. Ancient cave drawings of people wrestling with one another have been found __________ Europe. It is __________ serious sport.",
            "Fill in the blanks with appropriate articles and prepositions (1×3 = 3):\nWrestling is one of __________ oldest sports in the world. Ancient cave drawings of people wrestling with one another have been found __________ Europe. It is __________ serious sport.",
            "সঠিক উত্তর: (1) the, (2) in, (3) a\n\nসম্পূর্ণ অনুচ্ছেদ: Wrestling is one of **the** oldest sports in the world. Ancient cave drawings of people wrestling with one another have been found **in** Europe. It is **a** serious sport.",
            "(1) the, (2) in, (3) a\n\nCompleted passage: Wrestling is one of the oldest sports in the world. Ancient cave drawings of people wrestling with one another have been found in Europe. It is a serious sport.",
            91, "Must-Do Board Classic",
            stepsBn=[
                "প্রথম শূন্যস্থান — 'the': Superlative Degree ('oldest')-এর আগে সর্বদা Definite Article 'the' বসে ('one of the oldest')।",
                "দ্বিতীয় শূন্যস্থান — 'in': মহাদেশ বা দেশের নামের আগে Preposition 'in' বসে ('in Europe')।",
                "তৃতীয় শূন্যস্থান — 'a': ব্যঞ্জনধ্বনি দিয়ে শুরু একবচন Noun phrase 'serious sport'-এর আগে 'a' বসে।"
            ],
            stepsEn=[
                "Blank 1 — 'the': Definite article before superlative 'oldest'.",
                "Blank 2 — 'in': Preposition 'in' precedes continents and countries ('in Europe').",
                "Blank 3 — 'a': Indefinite article before consonant-initial 'serious sport'."
            ],
            repeatedYears=[2017, 2018, 2019, 2020, 2022, 2025],
        ),
        make_q(
            Y, "5b-i", "5B(i)", "B", 1, "grammar",
            "ব্যাকরণ — Voice Change (বাচ্য পরিবর্তন)", "Grammar — Voice Change",
            "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nThe authorities postponed the cricket match. (Change the voice / বাচ্য পরিবর্তন করো)",
            "Rewrite the following sentence according to the instruction given in brackets:\nThe authorities postponed the cricket match. (Change the voice)",
            "ইংরেজি উত্তর: The cricket match was postponed by the authorities.\n\nবাংলা ব্যাখ্যা: Simple Past Active ('postponed') -> Passive: Object ('The cricket match') + was + V3 ('postponed') + by + Subject ('the authorities')।",
            "The cricket match was postponed by the authorities.",
            91, "Must-Do Board Classic",
            stepsBn=[
                "Object = 'the cricket match' (একবচন), Verb = 'postponed' (Simple Past)।",
                "Passive রূপ: 'The cricket match was postponed by the authorities.'"
            ],
            stepsEn=["Simple Past Passive: Object + was + past participle + by + Subject."],
            repeatedYears=[2017, 2018, 2019, 2020, 2022, 2023],
        ),
        make_q(
            Y, "5b-ii", "5B(ii)", "B", 1, "grammar",
            "ব্যাকরণ — Narration Change (উক্তি পরিবর্তন)", "Grammar — Narration Change",
            "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\n\"Is there anybody there?\" said the traveller. (Change into Indirect Speech / পরোক্ষ উক্তিতে পরিবর্তন করো)",
            "Rewrite the following sentence according to the instruction given in brackets:\n\"Is there anybody there?\" said the traveller. (Change into Indirect Speech)",
            "ইংরেজি উত্তর: The traveller asked if there was anybody there. (অথবা: The traveller asked whether there was anybody there.)\n\nবাংলা ব্যাখ্যা: Auxiliary verb ('Is') দিয়ে শুরু Yes/No প্রশ্ন হওয়ায় Linker 'if' বা 'whether' বসবে, এবং 'Is there' বদলে Assertive Past ক্রমে 'there was' হবে।",
            "The traveller asked if there was anybody there. (Also acceptable: The traveller asked whether there was anybody there.)",
            94, "Must-Do Board Classic",
            stepsBn=[
                "Yes/No Interrogative হওয়ায় 'said' -> 'asked' এবং Linker হিসেবে 'if' (বা 'whether') বসবে।",
                "প্রশ্নবোধক ক্রম 'Is there anybody there?' বদলে Assertive Past ক্রমে 'there was anybody there.' হবে।"
            ],
            stepsEn=[
                "For a Yes/No question, use 'asked if/whether' and restore statement word order in Simple Past: 'if there was anybody there.'"
            ],
            examinerTipBn="ভুল এড়াও: কখনোই 'if there anybody was' লিখবে না—Introductory 'there'-এর ঠিক পরেই verb 'was' বসে: 'if there was anybody there.'!",
            examinerTipEn="Keep introductory 'there' right before the verb ('if there was anybody there'), never 'if there anybody was'.",
            repeatedYears=[2017, 2018, 2019, 2020, 2022, 2023],
        ),
        make_q(
            Y, "5b-iii", "5B(iii)", "B", 1, "grammar",
            "ব্যাকরণ — পদ পরিবর্তন (Interchange of Parts of Speech)", "Grammar — Transformation using Adjective Form",
            "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nWe should not show **cruelty** to animals. (Rewrite using the adjective form of the word underlined / নিম্নরেখ শব্দটির Adjective রূপ ব্যবহার করে বাক্যটি পুনরায় লেখো)",
            "Rewrite the following sentence according to the instruction given in brackets:\nWe should not show **cruelty** to animals. (Rewrite using the adjective form of the word underlined)",
            "ইংরেজি উত্তর: We should not be cruel to animals.\n\nবাংলা ব্যাখ্যা: 'cruelty' (Noun)-এর Adjective রূপ হলো 'cruel'। মূল অর্থ অপরিবর্তিত রেখে 'show cruelty' বদলে 'be cruel' লিখলেই সঠিক বাক্য গঠিত হয়।",
            "We should not be cruel to animals.",
            92, "Must-Do Board Classic",
            stepsBn=[
                "'cruelty' (Noun) -> Adjective রূপ: 'cruel'।",
                "'should not show cruelty' -> 'should not be cruel' ('be' verb-এর পর Adjective 'cruel' + Preposition 'to')।"
            ],
            stepsEn=["Convert noun 'cruelty' to adjective 'cruel', replacing 'show cruelty' with 'be cruel'."],
            repeatedYears=[2020, 2023, 2025],
        ),
        make_q(
            Y, "5c-i", "5C(i)", "B", 1, "grammar",
            "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
            "প্রদত্ত তালিকা [take back, go through, give away, go after] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দটির পরিবর্তে বসাও:\nThe dog **followed** the thief.",
            "Choose the correct phrasal verb from the list [take back, go through, give away, go after] to replace the underlined/bold word (changing form where necessary):\nThe dog **followed** the thief.",
            "সঠিক উত্তর: went after\n\nবাংলা ব্যাখ্যা: 'go after' অর্থ পিছু নেওয়া বা অনুসরণ করা (follow / chase)। 'followed' Past Tense-এ থাকায় উত্তর হবে 'went after'।",
            "went after",
            91, "Must-Do Board Classic",
            stepsBn=[
                "অর্থ মেলানো: go after = পিছু ধাওয়া করা / অনুসরণ করা (follow)।",
                "Tense মেলানো: 'followed' (V2) -> 'went after'।"
            ],
            stepsEn=["'Go after' = 'follow/chase'; match Simple Past tense -> 'went after'."],
            repeatedYears=[2020],
        ),
        make_q(
            Y, "5c-ii", "5C(ii)", "B", 1, "grammar",
            "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
            "প্রদত্ত তালিকা [take back, go through, give away, go after] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দটির পরিবর্তে বসাও:\nHave you **read** this book?",
            "Choose the correct phrasal verb from the list [take back, go through, give away, go after] to replace the underlined/bold word (changing form where necessary):\nHave you **read** this book?",
            "সঠিক উত্তর: gone through\n\nবাংলা ব্যাখ্যা: 'go through' অর্থ মনোযোগ দিয়ে পড়া (read carefully)। বাক্যটি Present Perfect Tense ('Have you + V3')-এ থাকায় 'go'-এর Past Participle রূপ 'gone through' বসবে ('go through' লিখলে ভুল!)।",
            "gone through",
            94, "Must-Do Board Classic",
            stepsBn=[
                "অর্থ মেলানো: go through = পড়া (read)।",
                "Tense মেলানো: 'Have you read (V3)' -> 'go–went–gone' -> 'gone through'।"
            ],
            stepsEn=["'Go through' = 'read'; after auxiliary 'Have', use Past Participle 'gone through' (not base form 'go through')."],
            examinerTipBn="সতর্কতা: 'read'-এর তিনটি রূপই বানানে এক (read–read–read), তাই অনেকেই ভুলে 'go through' লিখে ফেলে! কিন্তু 'Have' থাকায় এটি V3, ফলে অবশ্যই 'gone through' হবে!",
            examinerTipEn="Classic trap: 'read' looks like V1, but after 'Have' it is V3—so 'go through' MUST become 'gone through'!",
            repeatedYears=[2020],
        ),
        make_q(
            Y, "5c-iii", "5C(iii)", "B", 1, "grammar",
            "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
            "প্রদত্ত তালিকা [take back, go through, give away, go after] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দটির পরিবর্তে বসাও:\nThe chief guest **distributed** the prizes.",
            "Choose the correct phrasal verb from the list [take back, go through, give away, go after] to replace the underlined/bold word (changing form where necessary):\nThe chief guest **distributed** the prizes.",
            "সঠিক উত্তর: gave away\n\nবাংলা ব্যাখ্যা: 'give away' অর্থ বিতরণ করা (distribute)। 'distributed' Past Tense-এ থাকায় উত্তর হবে 'gave away'।",
            "gave away",
            92, "Must-Do Board Classic",
            stepsBn=[
                "অর্থ মেলানো: give away = পুরস্কার ইত্যাদি বিতরণ করা (distribute); take back = ফিরিয়ে নেওয়া (অতিরিক্ত)।",
                "Tense মেলানো: 'distributed' (V2) -> 'gave away'।"
            ],
            stepsEn=["'Give away' = 'distribute'; match Simple Past tense -> 'gave away'."],
            repeatedYears=[2020],
        ),
        make_q(
            Y, "6-i", "6(i)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(i) kind (উদার / দয়ালু)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(i) kind",
            "সঠিক উত্তর: generous (উদার / বদান্য) — প্রথম বাক্য: 'Mother nature has been very generous to us'.",
            "generous",
            85, "High Priority",
            stepsBn=["৩ নম্বর অনুচ্ছেদের প্রথম বাক্যেই আছে: 'Mother nature has been very generous to us' — 'generous' অর্থ উদার বা দয়ালু (kind)।"],
            stepsEn=["Sentence 1 of Q3 uses 'generous', directly matching 'kind'."],
        ),
        make_q(
            Y, "6-ii", "6(ii)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(ii) disturbing (উদ্বেগজনক)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(ii) disturbing",
            "সঠিক উত্তর: alarming (উদ্বেগজনক) — দ্বিতীয় অনুচ্ছেদ: 'ground water table has fallen to alarming levels'.",
            "alarming",
            86, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদে আছে: 'fallen to alarming levels' — 'alarming' অর্থ ভীতিকর বা উদ্বেগজনক (disturbing)।"],
            stepsEn=["Paragraph 2 contains 'alarming' ('alarming levels'), matching 'disturbing'."],
        ),
        make_q(
            Y, "6-iii", "6(iii)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iii) polluted (দূষিত)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iii) polluted",
            "সঠিক উত্তর: contaminated (দূষিত) — দ্বিতীয় অনুচ্ছেদ: 'harmful fertilisers ... have contaminated ground water'.",
            "contaminated",
            88, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদে 'contaminated' শব্দটি Past Participle রূপে 'polluted'-এর হুবহু সমার্থক।"],
            stepsEn=["Paragraph 2 uses 'contaminated', the exact synonym of 'polluted'."],
        ),
        make_q(
            Y, "6-iv", "6(iv)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iv) process of getting rid of something (কোনো কিছু অপসারণ বা নিষ্কাশন করার প্রক্রিয়া)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iv) process of getting rid of something",
            "সঠিক উত্তর: disposal (নিষ্কাশন / অপসারণ) — চতুর্থ অনুচ্ছেদের বাক্যাংশ: 'an eco-friendly garbage sorting and disposal system' (সতর্কতা: অনেক ওয়েবসাইটে ভুল করে 'recycling' লেখা আছে!)।",
            "disposal",
            94, "Must-Do Board Classic",
            stepsBn=[
                "চতুর্থ অনুচ্ছেদে আছে: 'an eco-friendly garbage sorting and disposal system'।",
                "অভিধান অনুযায়ী 'disposal'-এর হুবহু অর্থ: 'the action or process of getting rid of something'।",
                "ভুল এড়াও: 'recycling' অর্থ পুনর্ব্যবহারযোগ্য করা, অপসারণ করা নয়!"
            ],
            stepsEn=[
                "In paragraph 4, 'disposal' literally means 'the process of getting rid of something' (whereas 'recycling' means processing waste for reuse—many unofficial sites get this wrong!)."
            ],
            examinerTipBn="ভীষণ গুরুত্বপূর্ণ সতর্কতা: বহু ওয়েবসাইটে ভুল করে 'recycling' উত্তর লেখা আছে! কিন্তু 'getting rid of something'-এর প্রকৃত ইংরেজি প্রতিশব্দ 'disposal' (৪র্থ অনুচ্ছেদ)।",
            examinerTipEn="Beware wrong scraped keys saying 'recycling'—the exact word for 'process of getting rid of something' is 'disposal'.",
        ),

        # ================= SECTION C: WRITING SKILLS (30 Marks) =================
        make_q(
            Y, "7", "7", "C", 10, "writing",
            "লিখন দক্ষতা — সংবাদপত্র প্রতিবেদন (Newspaper Report)", "Writing Skills — Newspaper Report",
            "গতকাল ঘটে যাওয়া একটি দুর্ঘটনা সম্পর্কে নিচের সংকেতগুলির ভিত্তিতে একটি সংবাদপত্র প্রতিবেদন (১০০ শব্দের মধ্যে) লেখো:\n[Date and time — place — cause of the accident — consequences — measures taken]",
            "Write a newspaper report (within 100 words) about an accident that took place yesterday. Write the report on the basis of the points given below:\n[Date and time — place — cause of the accident — consequences — measures taken]",
            "বাংলা নির্দেশিকা ও কাঠামো:\n• Headline (শিরোনাম): সংক্ষিপ্ত ও আকর্ষণীয় (যেমন: Two Killed, Ten Injured in Bus-Truck Collision on NH-2)।\n• By-line: By a Staff Reporter।\n• Dateline: স্থান ও তারিখ (যেমন: Burdwan, February 19:)।\n• মূল বিবরণ: (১) গতকালের সময় ও স্থান, (২) দুর্ঘটনার কারণ (বেপরোয়া গতি ও ঘন কুয়াশা), (৩) হতাহতের বিবরণ ও যানজট, (৪) স্থানীয় মানুষ ও পুলিশের উদ্ধারকাজ, হাসপাতালে ভর্তি এবং তদন্ত শুরু।\n\nআদর্শ ইংরেজি উত্তর (Model Newspaper Report):\nTwo Killed, Eight Injured in Bus-Lorry Collision\nBy a Staff Reporter\n\nBurdwan, February 19: Two passengers were killed on the spot and eight others were seriously injured in a head-on collision between a speeding private bus and a goods lorry on NH-2 near Shaktigarh at around 7:30 a.m. yesterday. According to eyewitnesses, reckless overtaking by the bus driver amidst dense morning fog led to the tragic mishap.\n\nThe impact mangled the front portion of the bus and disrupted highway traffic for over an hour. Local residents rushed to rescue the trapped passengers before police arrived at the scene. The injured were shifted to Burdwan Medical College and Hospital, where two remain critical. Police have seized both vehicles, cleared the highway, and launched a search for the absconding bus driver.",
            "Two Killed, Eight Injured in Bus-Lorry Collision\nBy a Staff Reporter\n\nBurdwan, February 19: Two passengers were killed on the spot and eight others were seriously injured in a head-on collision between a speeding private bus and a goods lorry on NH-2 near Shaktigarh at around 7:30 a.m. yesterday. According to eyewitnesses, reckless overtaking by the bus driver amidst dense morning fog led to the tragic mishap.\n\nThe impact mangled the front portion of the bus and disrupted highway traffic for over an hour. Local residents rushed to rescue the trapped passengers before police arrived at the scene. The injured were shifted to Burdwan Medical College and Hospital, where two remain critical. Police have seized both vehicles, cleared the highway, and launched a search for the absconding bus driver.",
            95, "Must-Do Board Classic",
            stepsBn=[
                "Headline, By-line ('By a Staff Reporter') এবং Dateline ('Burdwan, February 19:') সঠিকভাবে বসাও।",
                "দুর্ঘটনার সময় ('yesterday' উল্লেখ রেখে), স্থান ও কারণ প্রথম অনুচ্ছেদে স্পষ্ট করো।",
                "হতাহতের সংখ্যা, যানজট এবং স্থানীয় মানুষ ও পুলিশের উদ্ধার ও আইনি পদক্ষেপ দ্বিতীয় অনুচ্ছেদে লেখো।"
            ],
            stepsEn=[
                "Open with Headline + By-line + Dateline, and ensure the accident took place 'yesterday' as specified in the prompt.",
                "Cover all five hints crisply in objective third-person Past Tense."
            ],
            examinerTipBn="প্রশ্নে 'took place yesterday' বলা আছে—তাই প্রতিবেদনে অবশ্যই 'yesterday' (অর্থাৎ Dateline-এর আগের দিন) উল্লেখ করবে!",
            examinerTipEn="Since the prompt specifies 'yesterday', anchor the incident to 'yesterday' relative to your Dateline.",
            repeatedYears=[2018, 2020, 2024, 2025],
        ),
        make_q(
            Y, "8", "8", "C", 10, "writing",
            "লিখন দক্ষতা — ব্যক্তিগত পত্র (Informal Letter)", "Writing Skills — Informal Letter to a Friend",
            "সম্প্রতি তুমি যোগ দিয়েছ এমন একটি সাংস্কৃতিক অনুষ্ঠানের বিবরণ জানিয়ে তোমার বন্ধুকে একটি চিঠি (১০০ শব্দের মধ্যে) লেখো:\n[Name of the programme — venue — date — description of performances — your feelings]",
            "Write a letter (within 100 words) to your friend describing a cultural programme you have attended recently. Your letter should include the following points:\n[Name of the programme — venue — date — description of performances — your feelings]",
            "বাংলা নির্দেশিকা ও কাঠামো:\n• ডানদিকে উপরে নিজের ঠিকানা ও তারিখ, বামদিকে 'My dear ...,'।\n• প্রদত্ত ৫টি পয়েন্টই স্পষ্টভাবে উল্লেখ করো: অনুষ্ঠানের নাম (যেমন Rabindra Sandhya / Basanta Utsav), স্থান (Rabindra Sadan / Town Hall), তারিখ, পরিবেশনার বিবরণ (রবীন্দ্রসংগীত, নৃত্যনাট্য, আবৃত্তি) এবং তোমার অনুভূতি।\n• শেষে ডানদিকে 'Yours ever,' + প্রথম নাম এবং বামদিকে খামের ভেতর বন্ধুর সম্পূর্ণ ঠিকানা।\n\nআদর্শ ইংরেজি উত্তর (Model Informal Letter):\n28, College Road\nKrishnanagar, Nadia – 741101\n19th February, 2020\n\nMy dear Riya,\n\nI hope you are keeping well. I am writing to share my delightful experience of a cultural programme I attended recently.\n\nLast Sunday, on 16th February, I attended 'Basanta Utsav', a vibrant cultural evening held at the Krishnanagar Town Hall. The auditorium was tastefully decorated with marigolds and earthen lamps. The programme began with a soulful chorus of Rabindrasangeet, followed by expressive Bengali recitations, graceful classical dances, and a captivating dance-drama based on Tagore's 'Chitrangada'. Every artist performed with remarkable skill and devotion.\n\nI felt deeply refreshed and proud of our rich cultural heritage. I truly missed your company there. Convey my regards to your parents.\n\nYours ever,\nAnanya\n\n[Stamp / Envelope]\nRiya Sen\nC/o Sri Alok Sen\n15, Park Lane, Siliguri\nDist. – Darjeeling, PIN – 734001",
            "28, College Road\nKrishnanagar, Nadia – 741101\n19th February, 2020\n\nMy dear Riya,\n\nI hope you are keeping well. I am writing to share my delightful experience of a cultural programme I attended recently.\n\nLast Sunday, on 16th February, I attended 'Basanta Utsav', a vibrant cultural evening held at the Krishnanagar Town Hall. The auditorium was tastefully decorated with marigolds and earthen lamps. The programme began with a soulful chorus of Rabindrasangeet, followed by expressive Bengali recitations, graceful classical dances, and a captivating dance-drama based on Tagore's 'Chitrangada'. Every artist performed with remarkable skill and devotion.\n\nI felt deeply refreshed and proud of our rich cultural heritage. I truly missed your company there. Convey my regards to your parents.\n\nYours ever,\nAnanya\n\n[Stamp / Envelope]\nRiya Sen\nC/o Sri Alok Sen\n15, Park Lane, Siliguri\nDist. – Darjeeling, PIN – 734001",
            91, "Must-Do Board Classic",
            stepsBn=[
                "প্রেরকের ঠিকানা ও তারিখ দিয়ে 'My dear ...,' সম্ভাষণ লেখো।",
                "অনুষ্ঠানের নাম, স্থান, তারিখ (চিঠির তারিখের কয়েক দিন আগের!), পরিবেশনার বৈচিত্র্য এবং নিজের মধুর অনুভূতি লেখো।",
                "'Yours ever,' + প্রথম নাম এবং খামের বক্সে বন্ধুর ঠিকানা দিয়ে শেষ করো।"
            ],
            stepsEn=[
                "Follow standard informal letter structure including top-right sender details and bottom-left envelope box.",
                "Ensure the event date precedes the letter date and cover all five hints vividly."
            ],
            examinerTipBn="চিঠির তারিখ (যেমন 19th February) যেন অনুষ্ঠানের তারিখের (যেমন 16th February) পরের হয়—তারিখের সামঞ্জস্য পরীক্ষকেরা খেয়াল করেন!",
            examinerTipEn="Make sure the cultural event date is earlier than the date of your letter.",
            repeatedYears=[2017, 2020, 2022, 2024, 2026],
        ),
        make_q(
            Y, "9", "9", "C", 10, "writing",
            "লিখন দক্ষতা — অনুচ্ছেদ রচনা (Paragraph)", "Writing Skills — Paragraph Writing",
            "নিচের সংকেতগুলির ভিত্তিতে 'তোমার জীবনের সবচেয়ে স্মরণীয় দিন' (The Most Memorable Day in My Life) বিষয়ে একটি অনুচ্ছেদ (১০০ শব্দের মধ্যে) লেখো:\n[Date/Day — a description of the day — your role on that day — why is the day memorable to you?]",
            "Write a paragraph (within 100 words) on 'The Most Memorable Day in Your Life', based on the following points:\n[Date/Day — a description of the day — your role on that day — why is the day memorable to you?]",
            "বাংলা নির্দেশিকা ও কাঠামো:\n• শিরোনাম (Title): The Most Memorable Day in My Life ('Your' বদলে অবশ্যই 'My' লিখবে!)।\n• কাল (Tense): অতীতের স্মরণীয় ঘটনার বিবরণ দিতে Simple Past Tense ব্যবহার করো।\n• একটি মাত্র অনুচ্ছেদে ৪টি পয়েন্টই (তারিখ/দিন, দিনের বিবরণ, সেই দিনে তোমার ভূমিকা এবং কেন দিনটি স্মরণীয়) সুন্দরভাবে সাজাও।\n\nআদর্শ ইংরেজি উত্তর (Model Paragraph):\nThe Most Memorable Day in My Life\n\nEvery person cherishes some special days, and for me, the most memorable day in my life was Sunday, 15th December, 2019, when our school celebrated its Annual Prize Distribution Ceremony. The school campus was beautifully decorated with colourful festoons and flowers, and the District Magistrate graced the occasion as Chief Guest. On that proud day, I played a double role: I anchored the opening cultural session confidently and later stepped onto the stage to receive the First Prize for academic excellence as well as the Best Debater trophy. Hearing the thunderous applause of my teachers, classmates, and beaming parents filled my heart with indescribable joy. The day remains unforgettable because it boosted my self-confidence and inspired me to strive harder for my future goals.",
            "The Most Memorable Day in My Life\n\nEvery person cherishes some special days, and for me, the most memorable day in my life was Sunday, 15th December, 2019, when our school celebrated its Annual Prize Distribution Ceremony. The school campus was beautifully decorated with colourful festoons and flowers, and the District Magistrate graced the occasion as Chief Guest. On that proud day, I played a double role: I anchored the opening cultural session confidently and later stepped onto the stage to receive the First Prize for academic excellence as well as the Best Debater trophy. Hearing the thunderous applause of my teachers, classmates, and beaming parents filled my heart with indescribable joy. The day remains unforgettable because it boosted my self-confidence and inspired me to strive harder for my future goals.",
            90, "Must-Do Board Classic",
            stepsBn=[
                "শিরোনামে 'Your' বদলে 'My' লেখো: 'The Most Memorable Day in My Life'।",
                "নির্দিষ্ট দিন ও তারিখ উল্লেখ করে অনুষ্ঠানের পরিবেশ বর্ণনা করো।",
                "সেই দিনে তোমার সক্রিয় ভূমিকা ('your role on that day') এবং দিনটি কেন আজীবন স্মরণীয় তা স্পষ্ট করে একটি অনুচ্ছেদে শেষ করো।"
            ],
            stepsEn=[
                "Change 'Your' in the title to 'My', write in a single unified paragraph in Past Tense, and explicitly highlight your personal role and why the day stays unforgettable."
            ],
            examinerTipBn="শিরোনামে 'Your Life' লিখে ফেলো না—নিজের অভিজ্ঞতা লেখার সময় অবশ্যই 'The Most Memorable Day in My Life' লিখবে, এবং একটি মাত্র অনুচ্ছেদে সীমাবদ্ধ রাখবে।",
            examinerTipEn="Always adapt the prompt title to first person ('The Most Memorable Day in My Life') and keep it as one cohesive paragraph.",
            repeatedYears=[2020, 2023, 2025],
        ),
    ]
    return make_paper(Y, qs)
