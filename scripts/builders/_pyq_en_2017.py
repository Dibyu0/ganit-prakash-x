# -*- coding: utf-8 -*-
"""WBBSE Madhyamik 2017 — English (Second Language) complete verified paper."""

from _pyq_english_common import make_paper, make_q

SEEN_PROSE_2017 = """1. Read the passage carefully and answer the questions that follow:
[From 'Our Runaway Kite' (Unit 2) — Lucy Maud Montgomery]

It is always lovely on the Big Half Moon in summer. When it is fine, the harbour is blue and calm, with little wind and ripples. Every summer, we had some hobby. The last summer before Dick and Mimi came, we were crazy about kites. A boy on the mainland showed Claude how to make them. Back on the island we made plenty of kites. Claude would go around to the other side of the island and we would play shipwrecked mariners signalling to each other with kites.

We had a kite that was big and covered with lovely red paper. We pasted gold tinsel stars all over it and had written our names full on it — Claude Leete and Philippa Leete, Big Half Moon lighthouse.

One day there was a grand wind for kite-flying. I'm not sure how it happened, but as I was bringing the kite from the house, I tripped and fell over the rocks. My elbow went clear through the kite, making a big hole.

We had to hurry to fix the kite if we wanted to send it up before the wind fell. We rushed into the lighthouse to get some paper. We knew there was no more red paper. We took the first thing that came handy — an old letter lying on the bookcase in the sitting room. We patched the kite up with the letter, a sheet on each side, and dried it by the fire. We started out, and up went the kite like a bird."""

SEEN_POEM_2017 = """2. Read the following poem and answer the questions that follow:
[From 'Fable' — Ralph Waldo Emerson]

The mountain and the squirrel
Had a quarrel:
And the former called the latter 'Little Prig.'
Bun replied,
'You are doubtless very big;
But all sorts of things and weather
Must be taken in together,
To make up a year
And a sphere.
And I think it no disgrace
To occupy my place.
If I'm not so large as you,
You are not so small as I,
And not half so spry.
I'll not deny you make
A very pretty squirrel track;
Talents differ; all is well and wisely put;
If I cannot carry forests on my back,
Neither can you crack a nut.'"""

UNSEEN_2017 = """3. Read the following passage and answer the questions that follow:

P.V. Sindhu, India's latest badminton superstar, spoke freely and frankly to the press. She impressed everyone with her charming manner, infectious smile and friendly jokes. The Rio Olympics silver medalist is a lively 21-year-old with a sharp brain and fierce dedication to her work. She recalled her days at Gopichand's Academy.

She told the press that she started her training at 4:30 a.m. every day and she wished to continue to stick to that same schedule. She was full of praise for Gopichand's Academy. "I can tell you," she said with great excitement, "the infrastructure and everything has been perfect and we have been getting all the facilities. Whatever we have wanted has been there."

When she was asked how she felt to be a woman achiever, she replied, "It's really a great feeling." She added that all the women participants from India performed really well because she believed that coming to the Olympics itself was a very big achievement.

Sindhu was asked to comment on her feelings on the day of the final match. She said that she was confident and even her coach Gopichand believed that she could do it. On National Sports Day, 29th August, Sindhu along with Deepa Karmakar and Sakshi Malik received the Rajiv Gandhi Khel Ratna Award.

[Adapted from an interview published in The Times of India, dated 31st August 2016]"""


def build_2017() -> dict:
    Y = 2017
    qs = [
        # ================= SECTION A: SEEN PROSE (12 Marks) =================
        make_q(
            Y, "1a-a", "1A(a)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The Big Half Moon looked lovely during — (কোন ঋতুতে বিগ হাফ মুন দ্বীপটিকে মনোরম দেখায়?)",
            "Write the correct alternative to complete the sentence: The Big Half Moon looked lovely during —",
            "(ii) summer (গ্রীষ্মকালে) — পাঠ্যাংশের প্রথম বাক্যেই বলা আছে গ্রীষ্মকালে বিগ হাফ মুন সবসময়ই মনোরম।",
            "(ii) summer",
            86, "High Priority",
            passage=SEEN_PROSE_2017,
            optionsBn=["(i) spring (বসন্ত)", "(ii) summer (গ্রীষ্ম)", "(iii) autumn (শরৎ)", "(iv) winter (শীত)"],
            optionsEn=["(i) spring", "(ii) summer", "(iii) autumn", "(iv) winter"],
            correctOptionIndex=1,
            stepsBn=["প্রথম বাক্যে স্পষ্ট লেখা আছে: 'It is always lovely on the Big Half Moon in summer.'"],
            stepsEn=["The opening line states directly: 'It is always lovely on the Big Half Moon in summer.'"],
            repeatedYears=[2017, 2022, 2026],
        ),
        make_q(
            Y, "1a-b", "1A(b)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The narrator and his playmates pretended to be — (কথক ও তাঁর সঙ্গী খেলায় কী সাজার অভিনয় করত?)",
            "Write the correct alternative to complete the sentence: The narrator and his playmates pretended to be —",
            "(iv) shipwrecked mariners (জাহাজডুবি হওয়া নাবিক) — তারা ঘুড়ি উড়িয়ে সংকেত পাঠিয়ে জাহাজডুবি হওয়া নাবিকদের মতো খেলত।",
            "(iv) shipwrecked mariners",
            84, "High Priority",
            optionsBn=[
                "(i) robbers (ডাকাত)",
                "(ii) adventurers (অভিযাত্রী)",
                "(iii) mountaineers (পর্বতারোহী)",
                "(iv) shipwrecked mariners (জাহাজডুবি হওয়া নাবিক)",
            ],
            optionsEn=["(i) robbers", "(ii) adventurers", "(iii) mountaineers", "(iv) shipwrecked mariners"],
            correctOptionIndex=3,
            stepsBn=["প্রথম অনুচ্ছেদের শেষ বাক্য: 'we would play shipwrecked mariners signalling to each other with kites.'"],
            stepsEn=["Paragraph 1 ends with: 'we would play shipwrecked mariners signalling to each other with kites.'"],
            repeatedYears=[2017, 2022, 2026],
        ),
        make_q(
            Y, "1a-c", "1A(c)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The part of the narrator's body that went through the kite was his — (কথকের শরীরের কোন অংশটি ঘুড়ি ভেদ করে ঢুকে গিয়েছিল?)",
            "Write the correct alternative to complete the sentence: The part of the narrator's body that went through the kite was his —",
            "(i) elbow (কনুই) — পাথরে হোঁচট খেয়ে পড়ে যাওয়ার সময় কথকের কনুই ঘুড়ি ফুঁড়ে ঢুকে বড় ছিদ্র তৈরি করেছিল।",
            "(i) elbow",
            85, "High Priority",
            optionsBn=["(i) elbow (কনুই)", "(ii) ankle (গোড়ালি)", "(iii) knee (হাঁটু)", "(iv) fingers (আঙুল)"],
            optionsEn=["(i) elbow", "(ii) ankle", "(iii) knee", "(iv) fingers"],
            correctOptionIndex=0,
            stepsBn=["তৃতীয় অনুচ্ছেদে আছে: 'My elbow went clear through the kite, making a big hole.'"],
            stepsEn=["Paragraph 3 explicitly states: 'My elbow went clear through the kite, making a big hole.'"],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "1a-d", "1A(d)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The narrator of the text is — (পাঠ্যাংশটির কথক কে?)",
            "Write the correct alternative to complete the sentence: The narrator of the text is —",
            "(iii) Philippa (ফিলিপা) — ঘুড়িতে ক্লড ও ফিলিপা লিট-এর নাম লেখা ছিল; ক্লডকে তৃতীয় পুরুষে ('Claude') বলা হয়েছে, তাই উত্তম পুরুষের ('I') কথক হলেন ফিলিপা।",
            "(iii) Philippa",
            91, "Must-Do Board Classic",
            optionsBn=["(i) Dick (ডিক)", "(ii) Mimi (মিমি)", "(iii) Philippa (ফিলিপা)", "(iv) Claude (ক্লড)"],
            optionsEn=["(i) Dick", "(ii) Mimi", "(iii) Philippa", "(iv) Claude"],
            correctOptionIndex=2,
            stepsBn=[
                "পাঠ্যাংশে কথক ক্লডের কথা নাম ধরে বলেছেন ('Claude would go around...'), আর ঘুড়িতে লেখা দুটি নাম হলো 'Claude Leete and Philippa Leete'।",
                "অতএব কথক অবশ্যই Philippa (ফিলিপা)।"
            ],
            stepsEn=[
                "The narrator refers to Claude in the third person and says 'we had written our names full on it — Claude Leete and Philippa Leete', proving the narrator is Philippa."
            ],
            examinerTipBn="পাঠ্যাংশে সরাসরি 'My name is Philippa' লেখা নেই—যুক্তি দিয়ে বের করতে হয় বলেই এই প্রশ্নটি বোর্ডে খুব গুরুত্বপূর্ণ!",
            examinerTipEn="This is an inference MCQ: since Claude is named in third person and both names on the kite are Claude and Philippa, the narrator is Philippa.",
            repeatedYears=[2017, 2022, 2026],
        ),
        make_q(
            Y, "1a-e", "1A(e)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The kite was mended with a — (ঘুড়িটি কী দিয়ে মেরামত করা হয়েছিল?)",
            "Write the correct alternative to complete the sentence: The kite was mended with a —",
            "(ii) letter (চিঠি) — লাল কাগজ শেষ হয়ে যাওয়ায় বসার ঘরের বুককেসে পড়ে থাকা একটি পুরোনো চিঠি দিয়ে ঘুড়িটি জোড়া দেওয়া হয়েছিল।",
            "(ii) letter",
            88, "High Priority",
            optionsBn=[
                "(i) red paper (লাল কাগজ)",
                "(ii) letter (চিঠি)",
                "(iii) leaflet (প্রচারপত্র)",
                "(iv) newspaper (সংবাদপত্র)",
            ],
            optionsEn=["(i) red paper", "(ii) letter", "(iii) leaflet", "(iv) newspaper"],
            correctOptionIndex=1,
            stepsBn=["চতুর্থ অনুচ্ছেদ: 'We patched the kite up with the letter, a sheet on each side...' ('mend' এবং 'patch up' সমার্থক)।"],
            stepsEn=["Paragraph 4 says: 'We patched the kite up with the letter, a sheet on each side...'"],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "1b-i", "1B(i)", "A-Seen", 1, "fill",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: The visitors to the island last summer were ____________________.",
            "Complete the following sentence with information from the text: The visitors to the island last summer were ____________________.",
            "Dick and Mimi. (গত গ্রীষ্মে দ্বীপে আসা অতিথিরা ছিল ডিক এবং মিমি।)",
            "Dick and Mimi.",
            82, "High Priority",
            stepsBn=["প্রথম অনুচ্ছেদে আছে: 'The last summer before Dick and Mimi came, we were crazy about kites.'"],
            stepsEn=["From paragraph 1: 'The last summer before Dick and Mimi came...' -> 'Dick and Mimi.'"],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "1b-ii", "1B(ii)", "A-Seen", 1, "fill",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: The name of the lighthouse was ____________________.",
            "Complete the following sentence with information from the text: The name of the lighthouse was ____________________.",
            "Big Half Moon lighthouse. (বাতিঘরটির নাম ছিল বিগ হাফ মুন লাইটহাউস।)",
            "Big Half Moon lighthouse.",
            80, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদে ঘুড়ির গায়ে লেখা ঠিকানা থেকে পাওয়া যায়: 'Big Half Moon lighthouse'."],
            stepsEn=["Paragraph 2 gives the exact name written on the kite: 'Big Half Moon lighthouse'."],
            repeatedYears=[2017, 2022, 2026],
        ),
        make_q(
            Y, "1b-iii", "1B(iii)", "A-Seen", 1, "fill",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: They hurried to fix the kite because ____________________.",
            "Complete the following sentence with information from the text: They hurried to fix the kite because ____________________.",
            "they wanted to send it up before the wind fell. (বাতাস পড়ে যাওয়ার আগেই তারা ঘুড়িটি আকাশে ওড়াতে চেয়েছিল।)",
            "they wanted to send it up before the wind fell.",
            85, "High Priority",
            stepsBn=["চতুর্থ অনুচ্ছেদের প্রথম বাক্য: 'We had to hurry to fix the kite if we wanted to send it up before the wind fell.' — 'we'-কে 'they'-তে রূপান্তর করে লিখতে হবে।"],
            stepsEn=["Convert first-person 'we' from paragraph 4 into third-person 'they': 'they wanted to send it up before the wind fell.'"],
            examinerTipBn="প্রশ্নটি 'They' (তৃতীয় পুরুষ) দিয়ে শুরু হওয়ায় উত্তরও অবশ্যই 'they wanted...' দিয়ে লিখবে, 'we wanted...' নয়!",
            examinerTipEn="Always shift 'we' in the passage to 'they' to agree with the third-person prompt subject.",
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "1c-i", "1C(i)", "A-Seen", 2, "tf",
            "পঠিত গদ্য — সত্য/মিথ্যা ও সহায়ক বাক্য", "Seen Prose — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং পাঠ্যাংশ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nIn summer the island is rough and windy. (গ্রীষ্মকালে দ্বীপটি উত্তাল ও ঝোড়ো থাকে।)",
            "State whether the statement is True ('T') or False ('F') and provide a supporting sentence/phrase from the text:\nIn summer the island is rough and windy.",
            "উত্তর: F (মিথ্যা)\nSupporting Statement: \"When it is fine, the harbour is blue and calm, with little wind and ripples.\"\n\nবাংলা ব্যাখ্যা: গ্রীষ্মকালে আবহাওয়া ভালো থাকলে পোতাশ্রয়টি নীল ও শান্ত থাকে, বাতাস ও ঢেউ খুব সামান্য থাকে—উত্তাল ও ঝোড়ো নয়।",
            "F (False)\nSupporting Statement: \"When it is fine, the harbour is blue and calm, with little wind and ripples.\"",
            87, "High Priority",
            stepsBn=[
                "বিবৃতিতে বলা আছে 'rough and windy', কিন্তু পাঠ্যাংশে বলা আছে 'blue and calm, with little wind and ripples'।",
                "সরাসরি বিরোধিতা প্রমাণ করে এমন বাক্যটি উদ্ধৃত করলেই পূর্ণ ২ নম্বর (১+১) পাওয়া যায়।"
            ],
            stepsEn=[
                "The text contradicts 'rough and windy' directly with 'calm, with little wind and ripples', proving the statement False (F)."
            ],
            examinerTipBn="শুধু 'It is always lovely on the Big Half Moon in summer' লিখলে 'rough and windy'-র সরাসরি খণ্ডন হয় না; অবশ্যই 'calm, with little wind'-যুক্ত বাক্যটিই উদ্ধৃত করবে।",
            examinerTipEn="Quote the line mentioning 'calm, with little wind' rather than the first sentence so it directly disproves 'rough and windy'.",
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "1c-ii", "1C(ii)", "A-Seen", 2, "tf",
            "পঠিত গদ্য — সত্য/মিথ্যা ও সহায়ক বাক্য", "Seen Prose — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং পাঠ্যাংশ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nThe names of Claude and Philippa were written on the kite. (ক্লড এবং ফিলিপার নাম ঘুড়িটির ওপর লেখা ছিল।)",
            "State whether the statement is True ('T') or False ('F') and provide a supporting sentence/phrase from the text:\nThe names of Claude and Philippa were written on the kite.",
            "উত্তর: T (সত্য)\nSupporting Statement: \"We pasted gold tinsel stars all over it and had written our names full on it — Claude Leete and Philippa Leete, Big Half Moon lighthouse.\"\n\nবাংলা ব্যাখ্যা: দ্বিতীয় অনুচ্ছেদে স্পষ্ট উল্লেখ আছে যে ঘুড়ির গায়ে ক্লড লিট এবং ফিলিপা লিট-এর পুরো নাম লেখা ছিল।",
            "T (True)\nSupporting Statement: \"We pasted gold tinsel stars all over it and had written our names full on it — Claude Leete and Philippa Leete, Big Half Moon lighthouse.\"",
            83, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদের দ্বিতীয় বাক্যেই ক্লড ও ফিলিপার পুরো নাম লেখার প্রমাণ রয়েছে -> True (T)।"],
            stepsEn=["Paragraph 2 explicitly confirms both Claude Leete and Philippa Leete wrote their full names on the kite -> True (T)."],
            repeatedYears=[2017, 2022],
        ),

        # ================= SECTION A: SEEN POEM (8 Marks) =================
        make_q(
            Y, "2a-a", "2A(a)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — Fable", "Seen Poem — Fable",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: 'Little Prig' refers to — ('Little Prig' বলতে কাকে বোঝানো হয়েছে?)",
            "Write the correct alternative to complete the sentence: 'Little Prig' refers to —",
            "(ii) the squirrel (কাঠবিড়ালিকে) — পর্বত বিদ্রূপ করে কাঠবিড়ালিকে 'Little Prig' বলেছিল।",
            "(ii) the squirrel",
            91, "Must-Do Board Classic",
            passage=SEEN_POEM_2017,
            optionsBn=[
                "(i) the mountain (পর্বত)",
                "(ii) the squirrel (কাঠবিড়ালি)",
                "(iii) the forest (অরণ্য)",
                "(iv) a nut (একটি বাদাম)",
            ],
            optionsEn=["(i) the mountain", "(ii) the squirrel", "(iii) the forest", "(iv) a nut"],
            correctOptionIndex=1,
            stepsBn=["কবিতার প্রথম তিনটি পঙ্‌ক্তি: 'The mountain and the squirrel / Had a quarrel: / And the former called the latter \"Little Prig.\"' এখানে 'the former' = পর্বত এবং 'the latter' = কাঠবিড়ালি।"],
            stepsEn=["In 'And the former called the latter \"Little Prig\"', 'the latter' refers to the second-named creature, the squirrel."],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "2a-b", "2A(b)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — Fable", "Seen Poem — Fable",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The mountain is — (পর্বতটি কেমন?)",
            "Write the correct alternative to complete the sentence: The mountain is —",
            "(iii) very big (খুবই বিশাল) — কাঠবিড়ালি স্বীকার করেছে, 'You are doubtless very big.'",
            "(iii) very big",
            83, "High Priority",
            optionsBn=[
                "(i) very wise (খুব জ্ঞানী)",
                "(ii) quite lively (বেশ প্রাণবন্ত)",
                "(iii) very big (খুবই বড়)",
                "(iv) very pretty (খুব সুন্দর)",
            ],
            optionsEn=["(i) very wise", "(ii) quite lively", "(iii) very big", "(iv) very pretty"],
            correctOptionIndex=2,
            stepsBn=["পঞ্চম পঙ্‌ক্তিতে কাঠবিড়ালি পর্বতকে বলেছে: 'You are doubtless very big;'।"],
            stepsEn=["Line 5 directly states: 'You are doubtless very big;'."],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "2a-c", "2A(c)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — Fable", "Seen Poem — Fable",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The quarrel was between — (ঝগড়াটি কাদের মধ্যে হয়েছিল?)",
            "Write the correct alternative to complete the sentence: The quarrel was between —",
            "(iv) the mountain and the squirrel (পর্বত এবং কাঠবিড়ালির মধ্যে)।",
            "(iv) the mountain and the squirrel",
            88, "High Priority",
            optionsBn=[
                "(i) the forest and the squirrel (অরণ্য ও কাঠবিড়ালি)",
                "(ii) a nut and the squirrel (বাদাম ও কাঠবিড়ালি)",
                "(iii) talent and wisdom (প্রতিভা ও জ্ঞান)",
                "(iv) the mountain and the squirrel (পর্বত ও কাঠবিড়ালি)",
            ],
            optionsEn=[
                "(i) the forest and the squirrel",
                "(ii) a nut and the squirrel",
                "(iii) talent and wisdom",
                "(iv) the mountain and the squirrel",
            ],
            correctOptionIndex=3,
            stepsBn=["কবিতার সূচনা পঙ্‌ক্তি: 'The mountain and the squirrel / Had a quarrel:'।"],
            stepsEn=["Lines 1–2 open with: 'The mountain and the squirrel / Had a quarrel:'."],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "2a-d", "2A(d)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — Fable", "Seen Poem — Fable",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Unlike the squirrel the mountain can — (কাঠবিড়ালির বিপরীতে পর্বত কী করতে পারে?)",
            "Write the correct alternative to complete the sentence: Unlike the squirrel the mountain can —",
            "(i) carry forests on its back (পিঠে অরণ্য ধারণ করতে পারে) — কাঠবিড়ালি বলেছে, 'If I cannot carry forests on my back, / Neither can you crack a nut.'",
            "(i) carry forests on its back",
            90, "Must-Do Board Classic",
            optionsBn=[
                "(i) carry forests on its back (পিঠে বনভূমি বহন করতে)",
                "(ii) crack a nut (বাদাম ভাঙতে)",
                "(iii) move about happily (আনন্দে ঘুরে বেড়াতে)",
                "(iv) make a sphere (পৃথিবী গড়তে)",
            ],
            optionsEn=[
                "(i) carry forests on its back",
                "(ii) crack a nut",
                "(iii) move about happily",
                "(iv) make a sphere",
            ],
            correctOptionIndex=0,
            stepsBn=["শেষ দুটি পঙ্‌ক্তি: 'If I cannot carry forests on my back, / Neither can you crack a nut.' — অর্থাৎ পর্বত পিঠে অরণ্য বহন করতে পারে, যা কাঠবিড়ালি পারে না।"],
            stepsEn=["The closing couplet contrasts their abilities: the mountain can carry forests on its back, whereas the squirrel can crack a nut."],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "2b-i", "2B(i)", "A-Seen", 2, "short",
            "পঠিত কবিতা — Fable (সংক্ষিপ্ত প্রশ্নোত্তর)", "Seen Poem — Fable (Short Questions)",
            "নিচের প্রশ্নটির উত্তর দাও: How does the mountain make fun of the squirrel? (পর্বত কীভাবে কাঠবিড়ালিকে নিয়ে উপহাস করে?)",
            "Answer the following question: How does the mountain make fun of the squirrel?",
            "ইংরেজি উত্তর: The mountain makes fun of the squirrel by calling it 'Little Prig', mocking its small size and implying that it is a self-righteous, insignificant creature.\n\nবাংলা ব্যাখ্যা: পর্বত কাঠবিড়ালিকে 'Little Prig' (ক্ষুদে নীতিবাগীশ) বলে ডেকে তার ক্ষুদ্র আকৃতিকে উপহাস করে।",
            "The mountain makes fun of the squirrel by calling it 'Little Prig', mocking its small size and implying that it is an insignificant, self-righteous creature.",
            87, "High Priority",
            stepsBn=[
                "কবিতার তৃতীয় পঙ্‌ক্তিতে আছে: 'And the former called the latter \"Little Prig.\"'",
                "প্রশ্নটি Simple Present Tense ('does ... make')-এ আছে, তাই উত্তরও Present Tense ('makes fun ... by calling')-এ লিখতে হবে।"
            ],
            stepsEn=[
                "Cite the exact mockery phrase 'Little Prig' from line 3 and answer in Simple Present tense matching the question."
            ],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "2b-ii", "2B(ii)", "A-Seen", 2, "short",
            "পঠিত কবিতা — Fable (সংক্ষিপ্ত প্রশ্নোত্তর)", "Seen Poem — Fable (Short Questions)",
            "নিচের প্রশ্নটির উত্তর দাও: Mention two qualities of the mountain. (পর্বতের দুটি গুণের উল্লেখ করো।)",
            "Answer the following question: Mention two qualities of the mountain.",
            "ইংরেজি উত্তর: Two qualities of the mountain mentioned in the poem are: (i) it can carry vast forests on its back because of its huge size, and (ii) it makes a very pretty squirrel track.\n\nবাংলা ব্যাখ্যা: কবিতায় উল্লিখিত পর্বতের দুটি গুণ হলো—(১) এটি বিশাল হওয়ায় নিজের পিঠে অরণ্য ধারণ করতে পারে, এবং (২) এটি কাঠবিড়ালির চলাচলের জন্য খুব সুন্দর পথ (pretty squirrel track) তৈরি করে দেয়।",
            "Two qualities of the mountain mentioned in the poem are: (i) it is huge enough to carry forests on its back, and (ii) it makes a very pretty squirrel track.",
            89, "Must-Do Board Classic",
            stepsBn=[
                "কবিতার পঙ্‌ক্তি ১৫–১৬ ('you make / A very pretty squirrel track') এবং পঙ্‌ক্তি ১৮ ('carry forests on my back') থেকে দুটি ইতিবাচক গুণ লেখো।",
                "সতর্কতা: 'not half so spry' হলো পর্বতের দুর্বলতা, গুণ নয়—তাই সেটি গুণ হিসেবে লিখবে না।"
            ],
            stepsEn=[
                "State two positive attributes from the poem: carrying forests on its back and making a very pretty squirrel track (avoid listing 'not spry', which is a limitation rather than a quality)."
            ],
            examinerTipBn="অনেক অনলাইন সমাধানে ভুল করে 'not spry' (চটপটে নয়) লেখা থাকে, কিন্তু সেটি দোষ/সীমাবদ্ধতা; গুণ হিসেবে অবশ্যই 'carry forests on its back' এবং 'make a very pretty squirrel track' লিখবে।",
            examinerTipEn="List genuine qualities from the poem ('carry forests on its back' and 'make a very pretty squirrel track')—never list a lack of agility as a quality.",
            repeatedYears=[2017, 2022],
        ),

        # ================= SECTION A: UNSEEN PASSAGE (20 Marks) =================
        make_q(
            Y, "3a-i", "3A(i)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — P.V. Sindhu (Rio Olympics)", "Unseen Passage — P.V. Sindhu",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: P.V. Sindhu is the latest superstar in the field of — (পি. ভি. সিন্ধু কোন খেলার সাম্প্রতিক সুপারস্টার?)",
            "Tick the right answer: P.V. Sindhu is the latest superstar in the field of —",
            "(b) badminton (ব্যাডমিন্টন) — অনুচ্ছেদের প্রথম বাক্যেই সিন্ধুকে 'India's latest badminton superstar' বলা হয়েছে।",
            "(b) badminton",
            80, "High Priority",
            passage=UNSEEN_2017,
            optionsBn=[
                "(a) table-tennis (টেবিল-টেনিস)",
                "(b) badminton (ব্যাডমিন্টন)",
                "(c) lawn tennis (লন টেনিস)",
                "(d) hockey (হকি)",
            ],
            optionsEn=["(a) table-tennis", "(b) badminton", "(c) lawn tennis", "(d) hockey"],
            correctOptionIndex=1,
            stepsBn=["প্রথম বাক্য: 'P.V. Sindhu, India's latest badminton superstar...'।"],
            stepsEn=["Sentence 1 identifies her as 'India's latest badminton superstar'."],
        ),
        make_q(
            Y, "3a-ii", "3A(ii)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — P.V. Sindhu (Rio Olympics)", "Unseen Passage — P.V. Sindhu",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: P.V. Sindhu is — (পি. ভি. সিন্ধুর বয়স কত?)",
            "Tick the right answer: P.V. Sindhu is —",
            "(c) 21 years old (২১ বছর বয়সি) — অনুচ্ছেদে তাঁকে 'a lively 21-year-old' বলা হয়েছে।",
            "(c) 21 years old",
            78, "Important",
            optionsBn=["(a) 24 years old (২৪ বছর)", "(b) 43 years old (৪৩ বছর)", "(c) 21 years old (২১ বছর)", "(d) 17 years old (১৭ বছর)"],
            optionsEn=["(a) 24 years old", "(b) 43 years old", "(c) 21 years old", "(d) 17 years old"],
            correctOptionIndex=2,
            stepsBn=["প্রথম অনুচ্ছেদে আছে: 'The Rio Olympics silver medalist is a lively 21-year-old...'।"],
            stepsEn=["Paragraph 1 describes her as 'a lively 21-year-old'."],
        ),
        make_q(
            Y, "3a-iii", "3A(iii)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — P.V. Sindhu (Rio Olympics)", "Unseen Passage — P.V. Sindhu",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: Sindhu was trained at — (সিন্ধু কোথায় প্রশিক্ষণ নিয়েছিলেন?)",
            "Tick the right answer: Sindhu was trained at —",
            "(a) Gopichand's Academy (গোপীচাঁদের অ্যাকাডেমিতে)।",
            "(a) Gopichand's Academy",
            80, "High Priority",
            optionsBn=[
                "(a) Gopichand's Academy (গোপীচাঁদের অ্যাকাডেমি)",
                "(b) Sports Authority of India (স্পোর্টস অথরিটি অব ইন্ডিয়া)",
                "(c) a local badminton club (একটি স্থানীয় ব্যাডমিন্টন ক্লাব)",
                "(d) National Sports Academy (ন্যাশনাল স্পোর্টস অ্যাকাডেমি)",
            ],
            optionsEn=[
                "(a) Gopichand's Academy",
                "(b) Sports Authority of India",
                "(c) a local badminton club",
                "(d) National Sports Academy",
            ],
            correctOptionIndex=0,
            stepsBn=["অনুচ্ছেদে স্পষ্ট লেখা আছে: 'She recalled her days at Gopichand's Academy.'"],
            stepsEn=["Paragraphs 1 and 2 confirm she trained at Gopichand's Academy."],
        ),
        make_q(
            Y, "3a-iv", "3A(iv)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — P.V. Sindhu (Rio Olympics)", "Unseen Passage — P.V. Sindhu",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: Every day Sindhu started her training — (প্রতিদিন সিন্ধু কখন তাঁর অনুশীলন শুরু করতেন?)",
            "Tick the right answer: Every day Sindhu started her training —",
            "(b) early in the morning (খুব ভোরে) — তিনি প্রতিদিন ভোর ৪:৩০-এ ('at 4:30 a.m.') অনুশীলন শুরু করতেন।",
            "(b) early in the morning",
            82, "High Priority",
            optionsBn=[
                "(a) in the afternoon (বিকেলে)",
                "(b) early in the morning (খুব ভোরে)",
                "(c) in the evening (সন্ধ্যায়)",
                "(d) at midday (দুপুরে)",
            ],
            optionsEn=["(a) in the afternoon", "(b) early in the morning", "(c) in the evening", "(d) at midday"],
            correctOptionIndex=1,
            stepsBn=["দ্বিতীয় অনুচ্ছেদে 'at 4:30 a.m. every day' লেখা আছে, যার অর্থ 'early in the morning' (খুব ভোরে)।"],
            stepsEn=["4:30 a.m. corresponds to 'early in the morning'."],
        ),
        make_q(
            Y, "3a-v", "3A(v)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — P.V. Sindhu (Rio Olympics)", "Unseen Passage — P.V. Sindhu",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: National Sports Day is observed on — (জাতীয় ক্রীড়া দিবস কবে পালিত হয়?)",
            "Tick the right answer: National Sports Day is observed on —",
            "(a) 29th August (২৯শে আগস্ট) — শেষ বাক্যে আছে 'On National Sports Day, 29th August...'।",
            "(a) 29th August",
            80, "High Priority",
            optionsBn=["(a) 29th August (২৯শে আগস্ট)", "(b) 15th August (১৫ই আগস্ট)", "(c) 5th September (৫ই সেপ্টেম্বর)", "(d) 2nd October (২রা অক্টোবর)"],
            optionsEn=["(a) 29th August", "(b) 15th August", "(c) 5th September", "(d) 2nd October"],
            correctOptionIndex=0,
            stepsBn=["শেষ বাক্য: 'On National Sports Day, 29th August, Sindhu along with Deepa Karmakar and Sakshi Malik received the Rajiv Gandhi Khel Ratna Award.'"],
            stepsEn=["The closing sentence explicitly dates National Sports Day as '29th August'."],
        ),
        make_q(
            Y, "3a-vi", "3A(vi)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — P.V. Sindhu (Rio Olympics)", "Unseen Passage — P.V. Sindhu",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: The above passage is an adaptation from — (উপরের অনুচ্ছেদটি কিসের রূপান্তরিত অংশ?)",
            "Tick the right answer: The above passage is an adaptation from —",
            "(d) an interview (একটি সাক্ষাৎকার) — অনুচ্ছেদের নিচে উৎস নির্দেশিকায় স্পষ্ট লেখা আছে 'Adapted from an interview published in The Times of India'।",
            "(d) an interview",
            86, "High Priority",
            optionsBn=["(a) a story (একটি গল্প)", "(b) a report (একটি প্রতিবেদন)", "(c) an article (একটি প্রবন্ধ)", "(d) an interview (একটি সাক্ষাৎকার)"],
            optionsEn=["(a) a story", "(b) a report", "(c) an article", "(d) an interview"],
            correctOptionIndex=3,
            stepsBn=["অনুচ্ছেদের একদম নিচের উৎস লাইনটি (credit line) লক্ষ করো: 'Adapted from an interview published in The Times of India, dated 31st August 2016'।"],
            stepsEn=["Check the source note at the bottom of the unseen passage: 'Adapted from an interview published in The Times of India'."],
            examinerTipBn="অপঠিত অনুচ্ছেদের নিচের উৎস-নির্দেশিকা (Adapted from...) সবসময় মনোযোগ দিয়ে পড়বে—প্রায়ই ৬ষ্ঠ MCQ-টি ওখান থেকেই আসে!",
            examinerTipEn="Always read the source credit line at the end of the unseen passage; WBBSE frequently tests whether it is a report, article, or interview.",
        ),
        make_q(
            Y, "3b-i", "3B(i)", "A-Unseen", 2, "tf",
            "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nWhile speaking to the press Sindhu was nervous and shy. (সাংবাদিকদের সঙ্গে কথা বলার সময় সিন্ধু স্নায়ুচাপে ভুগছিলেন ও লাজুক ছিলেন।)",
            "State whether the statement is 'True' (T) or 'False' (F) and pick out a suitable line or phrase from the passage in support of your answer:\nWhile speaking to the press Sindhu was nervous and shy.",
            "উত্তর: F (মিথ্যা)\nSupporting Statement: \"P.V. Sindhu, India's latest badminton superstar, spoke freely and frankly to the press.\"\n\nবাংলা ব্যাখ্যা: সিন্ধু সাংবাদিকদের সঙ্গে অকপটে ও স্বচ্ছন্দে ('freely and frankly') কথা বলেছিলেন, লাজুক বা নার্ভাস ছিলেন না।",
            "F (False)\nSupporting Statement: \"P.V. Sindhu, India's latest badminton superstar, spoke freely and frankly to the press.\"",
            86, "High Priority",
            stepsBn=["প্রথম বাক্যের 'spoke freely and frankly to the press' কথাটি 'nervous and shy'-এর সরাসরি বিপরীত, তাই বিবৃতিটি False (F)।"],
            stepsEn=["'Spoke freely and frankly to the press' directly contradicts 'nervous and shy' -> False (F)."],
        ),
        make_q(
            Y, "3b-ii", "3B(ii)", "A-Unseen", 2, "tf",
            "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nSindhu was full of admiration for Gopichand's Academy. (সিন্ধু গোপীচাঁদের অ্যাকাডেমির প্রশংসায় পঞ্চমুখ ছিলেন।)",
            "State whether the statement is 'True' (T) or 'False' (F) and pick out a suitable line or phrase from the passage in support of your answer:\nSindhu was full of admiration for Gopichand's Academy.",
            "উত্তর: T (সত্য)\nSupporting Statement: \"She was full of praise for Gopichand's Academy.\"\n\nবাংলা ব্যাখ্যা: 'full of praise' এবং 'full of admiration' সমার্থক—অতএব বিবৃতিটি সত্য (T)।",
            "T (True)\nSupporting Statement: \"She was full of praise for Gopichand's Academy.\"",
            84, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদে সরাসরি আছে: 'She was full of praise for Gopichand's Academy.' ('praise' = admiration)।"],
            stepsEn=["Paragraph 2 states verbatim: 'She was full of praise for Gopichand's Academy.' -> True (T)."],
        ),
        make_q(
            Y, "3b-iii", "3B(iii)", "A-Unseen", 2, "tf",
            "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nAs a woman achiever she felt excited. (একজন সফল নারী হিসেবে তিনি রোমাঞ্চিত ও গর্বিত বোধ করেছিলেন।)",
            "State whether the statement is 'True' (T) or 'False' (F) and pick out a suitable line or phrase from the passage in support of your answer:\nAs a woman achiever she felt excited.",
            "উত্তর: T (সত্য)\nSupporting Statement: \"When she was asked how she felt to be a woman achiever, she replied, 'It's really a great feeling.'\"\n\nবাংলা ব্যাখ্যা: সফল নারী হিসেবে তাঁর অনুভূতি জানতে চাওয়া হলে তিনি বলেছিলেন 'It's really a great feeling', যা তাঁর উচ্ছ্বাস প্রমাণ করে।",
            "T (True)\nSupporting Statement: \"When she was asked how she felt to be a woman achiever, she replied, 'It's really a great feeling.'\"",
            82, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদে তাঁর উত্তর 'It's really a great feeling' প্রমাণ করে যে তিনি অত্যন্ত আনন্দিত ও রোমাঞ্চিত ছিলেন -> True (T)।"],
            stepsEn=["Her response 'It's really a great feeling' in paragraph 3 confirms her excitement -> True (T)."],
        ),
        make_q(
            Y, "3c-i", "3C(i)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: How did Sindhu impress everyone? (সিন্ধু কীভাবে সবাইকে মুগ্ধ করেছিলেন?)",
            "Answer the following question: How did Sindhu impress everyone?",
            "ইংরেজি উত্তর: Sindhu impressed everyone with her charming manner, infectious smile, and friendly jokes.\n\nবাংলা ব্যাখ্যা: সিন্ধু তাঁর মনোহর আচরণ, সংক্রামক হাসি এবং বন্ধুত্বপূর্ণ রসিকতার মাধ্যমে সবাইকে মুগ্ধ করেছিলেন।",
            "Sindhu impressed everyone with her charming manner, infectious smile, and friendly jokes.",
            83, "High Priority",
            stepsBn=["প্রথম অনুচ্ছেদের দ্বিতীয় বাক্য থেকে তিনটি গুণই (charming manner, infectious smile, friendly jokes) Past Tense ('impressed')-এ উল্লেখ করো।"],
            stepsEn=["Include all three qualities from sentence 2 in Simple Past tense ('impressed')."],
        ),
        make_q(
            Y, "3c-ii", "3C(ii)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: Mention the two special qualities that Sindhu has. (সিন্ধুর দুটি বিশেষ গুণের কথা উল্লেখ করো।)",
            "Answer the following question: Mention the two special qualities that Sindhu has.",
            "ইংরেজি উত্তর: The two special qualities that Sindhu has are a sharp brain and fierce dedication to her work.\n\nবাংলা ব্যাখ্যা: সিন্ধুর দুটি বিশেষ গুণ হলো তাঁর তীক্ষ্ণ মেধা (sharp brain) এবং কাজের প্রতি প্রবল নিষ্ঠা (fierce dedication to her work)।",
            "The two special qualities that Sindhu has are a sharp brain and fierce dedication to her work.",
            85, "High Priority",
            stepsBn=["প্রথম অনুচ্ছেদের তৃতীয় বাক্য: 'a lively 21-year-old with a sharp brain and fierce dedication to her work.' — দুটি বিশেষ গুণ স্পষ্টভাবে লেখো।"],
            stepsEn=["State both traits from paragraph 1 verbatim: 'a sharp brain' and 'fierce dedication to her work'."],
        ),
        make_q(
            Y, "3c-iii", "3C(iii)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: What is Sindhu's opinion about the women participants from India at the Rio Olympics? (রিও অলিম্পিকে ভারতের নারী প্রতিযোগীদের সম্পর্কে সিন্ধুর মতামত কী?)",
            "Answer the following question: What is Sindhu's opinion about the women participants from India at the Rio Olympics?",
            "ইংরেজি উত্তর: Sindhu's opinion is that all the women participants from India performed really well at the Rio Olympics, because she believed that coming to the Olympics itself was a very big achievement.\n\nবাংলা ব্যাখ্যা: সিন্ধুর মতে ভারতের সকল নারী প্রতিযোগী খুব ভালো প্রদর্শন করেছেন, কারণ তিনি বিশ্বাস করেন অলিম্পিকে পৌঁছানো নিজেই একটি বিশাল সাফল্য।",
            "Sindhu's opinion is that all the women participants from India performed really well, because she believed that coming to the Olympics itself was a very big achievement.",
            84, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদের দ্বিতীয় বাক্যের দুটি অংশই লেখো: (১) সবাই খুব ভালো খেলেছেন, এবং (২) অলিম্পিকে অংশগ্রহণই একটি বড় সাফল্য।"],
            stepsEn=["Include both parts of Sindhu's view from paragraph 3: they performed really well, and reaching the Olympics itself was a big achievement."],
        ),
        make_q(
            Y, "3c-iv", "3C(iv)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: How did Sindhu feel on the day of the final match? (ফাইনাল ম্যাচের দিন সিন্ধুর অনুভূতি কেমন ছিল?)",
            "Answer the following question: How did Sindhu feel on the day of the final match?",
            "ইংরেজি উত্তর: On the day of the final match, Sindhu felt confident, and she added that even her coach Gopichand believed she could do it.\n\nবাংলা ব্যাখ্যা: ফাইনাল ম্যাচের দিন সিন্ধু আত্মবিশ্বাসী ছিলেন এবং তাঁর কোচ গোপীচাঁদও বিশ্বাস করতেন যে তিনি তা করতে পারবেন।",
            "On the day of the final match, Sindhu felt confident, and even her coach Gopichand believed that she could do it.",
            82, "High Priority",
            stepsBn=["চতুর্থ অনুচ্ছেদের দ্বিতীয় বাক্য থেকে 'confident' এবং তাঁর কোচ গোপীচাঁদের বিশ্বাসের কথাটি গুছিয়ে লেখো।"],
            stepsEn=["Paraphrase paragraph 4 cleanly: she felt confident and her coach Gopichand also believed she could do it."],
        ),

        # ================= SECTION B: GRAMMAR & VOCABULARY (20 Marks) =================
        make_q(
            Y, "4", "4", "B", 3, "grammar",
            "ব্যাকরণ — ক্রিয়ার সঠিক রূপ (Tense / Verb Forms)", "Grammar — Proper Forms of Verbs",
            "বন্ধনীর বিকল্পগুলি থেকে সঠিক ক্রিয়াপদ বেছে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nMinara Begum, who __________ (was coaching/has been coaching/is coaching) national-level gymnasts for 30 years, __________ (is surprised/has been surprised/was surprised) to receive a call from a parent soon after Deepa Karmakar __________ (will finish/was finished/finished) fourth in the Olympics.",
            "Write the correct alternatives to fill in the blanks (1×3 = 3):\nMinara Begum, who __________ (was coaching/has been coaching/is coaching) national-level gymnasts for 30 years, __________ (is surprised/has been surprised/was surprised) to receive a call from a parent soon after Deepa Karmakar __________ (will finish/was finished/finished) fourth in the Olympics.",
            "সঠিক উত্তর: (1) has been coaching, (2) was surprised, (3) finished\n\nসম্পূর্ণ বাক্য: Minara Begum, who **has been coaching** national-level gymnasts for 30 years, **was surprised** to receive a call from a parent soon after Deepa Karmakar **finished** fourth in the Olympics.",
            "(1) has been coaching, (2) was surprised, (3) finished\n\nCompleted sentence: Minara Begum, who has been coaching national-level gymnasts for 30 years, was surprised to receive a call from a parent soon after Deepa Karmakar finished fourth in the Olympics.",
            93, "Must-Do Board Classic",
            stepsBn=[
                "প্রথম শূন্যস্থান — 'has been coaching': 'for 30 years' (দীর্ঘ সময় ধরে অতীত থেকে বর্তমান পর্যন্ত চলমান কাজ) থাকায় Present Perfect Continuous Tense বসে।",
                "দ্বিতীয় শূন্যস্থান — 'was surprised': অতীতের একটি নির্দিষ্ট মুহূর্তে ফোন পেয়ে তিনি বিস্মিত হয়েছিলেন, তাই Simple Past ('was surprised') বসে।",
                "তৃতীয় শূন্যস্থান — 'finished': দীপা কর্মকার নিজেই চতুর্থ স্থান অর্জন করেছিলেন (Active Voice, Simple Past), তাই 'finished' হবে ('was finished' Passive ভুল)।"
            ],
            stepsEn=[
                "Blank 1 — 'has been coaching': 'for 30 years' indicates duration continuing into the present (Present Perfect Continuous).",
                "Blank 2 — 'was surprised': Simple Past expresses her reaction at that specific past moment.",
                "Blank 3 — 'finished': Active Simple Past after 'soon after' describes Deepa Karmakar's completed Olympic event."
            ],
            examinerTipBn="'for + সময়কাল' (যেমন for 30 years) বা 'since + নির্দিষ্ট সময়' দেখলেই Present Perfect / Present Perfect Continuous Tense-এর কথা আগে ভাববে।",
            examinerTipEn="Time markers like 'for 30 years' signal Present Perfect Continuous ('has been coaching').",
            repeatedYears=[2017, 2018, 2019, 2020, 2022, 2023],
        ),
        make_q(
            Y, "5a", "5A", "B", 3, "grammar",
            "ব্যাকরণ — Articles ও Prepositions", "Grammar — Articles and Prepositions",
            "উপযুক্ত Article ও Preposition বসিয়ে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nWhen John arrived __________ Mumbai __________ train, there was not __________ single penny in his pocket.",
            "Fill in the blanks with appropriate articles and prepositions (1×3 = 3):\nWhen John arrived __________ Mumbai __________ train, there was not __________ single penny in his pocket.",
            "সঠিক উত্তর: (1) in, (2) by, (3) a\n\nসম্পূর্ণ বাক্য: When John arrived **in** Mumbai **by** train, there was not **a** single penny in his pocket.",
            "(1) in, (2) by, (3) a\n\nCompleted sentence: When John arrived in Mumbai by train, there was not a single penny in his pocket.",
            92, "Must-Do Board Classic",
            stepsBn=[
                "প্রথম শূন্যস্থান — 'in': বড় শহর বা দেশের ক্ষেত্রে 'arrive in' বসে (ছোট স্থান বা স্টেশনের আগে 'arrive at' বসে)।",
                "দ্বিতীয় শূন্যস্থান — 'by': যানবাহনের মাধ্যম বোঝাতে 'by train / by bus / by air' (মাঝে কোনো article না থাকলে) বসে।",
                "তৃতীয় শূন্যস্থান — 'a': একবচন গণনাযোগ্য বিশেষ্য 'single penny'-এর আগে ব্যঞ্জনধ্বনি থাকায় 'a' বসে ('not a single penny' প্রচলিত প্রয়োগ)।"
            ],
            stepsEn=[
                "Blank 1 — 'in': Use 'arrive in' before big cities or countries ('arrive at' is used for stations or small places).",
                "Blank 2 — 'by': Mode of travel without a determiner takes 'by' ('by train').",
                "Blank 3 — 'a': Indefinite article before consonant-initial 'single penny'."
            ],
            examinerTipBn="'arrive in' (বড় শহর/দেশ) বনাম 'arrive at' (স্টেশন/ছোট জায়গা) এবং 'by train' (কোনো article নেই) — এগুলি মাধ্যমিকের চিরন্তন নিয়ম!",
            examinerTipEn="Remember: 'arrive in' + city/country vs. 'arrive at' + station/venue; 'by train' takes no article.",
            repeatedYears=[2017, 2018, 2019, 2020, 2022, 2024],
        ),
        make_q(
            Y, "5b-i", "5B(i)", "B", 1, "grammar",
            "ব্যাকরণ — বাক্য সংযোজন (Joining into Complex Sentence)", "Grammar — Joining into a Complex Sentence",
            "নির্দেশানুযায়ী বাক্য দুটিকে যুক্ত করো:\nIt was raining. The children could not go out to play. (Join into a complex sentence / জটিল বাক্যে যুক্ত করো)",
            "Rewrite the following sentences according to the instruction given in brackets:\nIt was raining. The children could not go out to play. (Join into a complex sentence)",
            "ইংরেজি উত্তর: As it was raining, the children could not go out to play. (অথবা: The children could not go out to play because it was raining.)\n\nবাংলা ব্যাখ্যা: কারণ বোঝাতে 'As', 'Since' বা 'Because' (Subordinating Conjunction) ব্যবহার করলে একটি Principal Clause ও একটি Subordinate Adverbial Clause তৈরি হয়—যাকে Complex Sentence বলে।",
            "As it was raining, the children could not go out to play. (Also acceptable: The children could not go out to play because/as/since it was raining.)",
            95, "Must-Do Board Classic",
            stepsBn=[
                "প্রথম বাক্যটি কারণ ('It was raining') এবং দ্বিতীয়টি ফল ('The children could not go out to play')।",
                "Complex Sentence গড়তে Subordinating Conjunction ('As' / 'Since' / 'Because') বসাও: 'As it was raining, the children could not go out to play.'",
                "সতর্কতা: 'so' বা 'therefore' ব্যবহার করলে সেটি Compound Sentence হয়ে যাবে, Complex নয়!"
            ],
            stepsEn=[
                "Link cause and effect with a subordinating conjunction ('As', 'Since', or 'Because') to create a dependent adverb clause of reason.",
                "Do NOT use 'so'—'It was raining, so the children could not go out to play' is a compound sentence, not complex."
            ],
            examinerTipBn="সতর্কতা: বহু ওয়েবসাইটে ভুল করে 'It was raining, so...' উত্তর দেওয়া থাকে! কিন্তু 'so' হলো Coordinating Conjunction (Compound Sentence)। Complex Sentence চাইলে অবশ্যই 'As / Since / Because' লিখবে!",
            examinerTipEn="Crucial trap: 'so' forms a compound sentence and earns zero marks here; always use 'as', 'since', or 'because' for a complex sentence.",
            repeatedYears=[2017, 2018, 2019, 2022],
        ),
        make_q(
            Y, "5b-ii", "5B(ii)", "B", 1, "grammar",
            "ব্যাকরণ — Voice Change (বাচ্য পরিবর্তন)", "Grammar — Voice Change",
            "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nMy friend gave me a story book. (Change the voice / বাচ্য পরিবর্তন করো)",
            "Rewrite the following sentence according to the instruction given in brackets:\nMy friend gave me a story book. (Change the voice)",
            "ইংরেজি উত্তর: I was given a story book by my friend. (অথবা: A story book was given to me by my friend.)\n\nবাংলা ব্যাখ্যা: বাক্যটিতে দুটি Object আছে—Indirect Object ('me') এবং Direct Object ('a story book')। যেকোনো একটিকে Subject করে Simple Past Passive (was + given) করা যায়; অপর Object-টি Retained Object হিসেবে থেকে যায়।",
            "I was given a story book by my friend. (Also acceptable: A story book was given to me by my friend.)",
            93, "Must-Do Board Classic",
            stepsBn=[
                "Verb 'gave' (Simple Past) এবং দুটি Object: 'me' ও 'a story book'।",
                "পদ্ধতি ১: 'me' -> 'I' + was given + a story book (Retained Object) + by my friend।",
                "পদ্ধতি ২: 'A story book' + was given + to me + by my friend।"
            ],
            stepsEn=[
                "Since 'gave' is ditransitive with two objects ('me' and 'a story book'), either object can become the passive subject: 'I was given a story book by my friend.' or 'A story book was given to me by my friend.'"
            ],
            repeatedYears=[2017, 2018, 2019, 2020, 2022, 2023, 2025],
        ),
        make_q(
            Y, "5b-iii", "5B(iii)", "B", 1, "grammar",
            "ব্যাকরণ — Narration Change (উক্তি পরিবর্তন)", "Grammar — Narration Change",
            "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nThe policeman said to the thief, \"Where have you kept the stolen goods?\" (Change into indirect speech / পরোক্ষ উক্তিতে পরিবর্তন করো)",
            "Rewrite the following sentence according to the instruction given in brackets:\nThe policeman said to the thief, \"Where have you kept the stolen goods?\" (Change into indirect speech)",
            "ইংরেজি উত্তর: The policeman asked the thief where he had kept the stolen goods.\n\nবাংলা ব্যাখ্যা: Wh-word ('Where') যুক্ত Interrogative Sentence। 'said to' বদলে 'asked' হবে, 'where' নিজেই linker হবে, Present Perfect ('have kept') বদলে Past Perfect ('had kept') হবে এবং বাক্যের ক্রম Assertive ('he had kept') হয়ে শেষে পূর্ণচ্ছেদ (.) বসবে।",
            "The policeman asked the thief where he had kept the stolen goods.",
            95, "Must-Do Board Classic",
            stepsBn=[
                "Reporting verb: 'said to' -> 'asked'।",
                "Linker: Wh-word 'where' (কোনো 'that' বা 'if' বসবে না)।",
                "Pronoun ও Tense: 'you' -> 'he' (the thief), 'have kept' (Present Perfect) -> 'had kept' (Past Perfect)। শেষে '?' উঠে '.' বসবে।"
            ],
            stepsEn=[
                "Change 'said to' to 'asked', keep 'where' as conjunction, shift Present Perfect 'have kept' to Past Perfect 'had kept', and restore statement order ending with a full stop."
            ],
            examinerTipBn="Indirect Speech-এ কখনোই 'where had he kept?' লিখবে না; সর্বদা Subject ('he') আগে এবং Auxiliary Verb ('had') পরে বসবে!",
            examinerTipEn="Always place subject before verb ('where he had kept'), never inverted question order ('where had he kept?').",
            repeatedYears=[2017, 2018, 2019, 2020, 2022, 2023, 2024],
        ),
        make_q(
            Y, "5c-i", "5C(i)", "B", 1, "grammar",
            "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
            "প্রদত্ত তালিকা [put on, put off, turn down, come round] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দটির পরিবর্তে বসাও:\nThe patient will **recover** within a week.",
            "Choose the correct phrasal verb from the list [put on, put off, turn down, come round] to replace the underlined/bold word (changing form where necessary):\nThe patient will **recover** within a week.",
            "সঠিক উত্তর: come round\n\nবাংলা ব্যাখ্যা: 'come round' অর্থ সুস্থ হয়ে ওঠা বা সেরে ওঠা (recover)। 'will'-এর পর ক্রিয়ার মূল রূপ (base form) বসে, তাই 'come round'-ই অপরিবর্তিত থাকবে।",
            "come round",
            91, "Must-Do Board Classic",
            stepsBn=[
                "অর্থ মেলানো: come round = সেরে ওঠা / জ্ঞান ফিরে পাওয়া (recover)।",
                "রূপ মেলানো: Modal 'will'-এর পরে V1 বসে -> 'come round'।"
            ],
            stepsEn=[
                "'Come round' means 'recover'; after modal 'will', retain base form 'come round'."
            ],
            repeatedYears=[2017],
        ),
        make_q(
            Y, "5c-ii", "5C(ii)", "B", 1, "grammar",
            "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
            "প্রদত্ত তালিকা [put on, put off, turn down, come round] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দটির পরিবর্তে বসাও:\nPlease do not **reject** my proposal.",
            "Choose the correct phrasal verb from the list [put on, put off, turn down, come round] to replace the underlined/bold word (changing form where necessary):\nPlease do not **reject** my proposal.",
            "সঠিক উত্তর: turn down\n\nবাংলা ব্যাখ্যা: 'turn down' অর্থ প্রত্যাখ্যান করা (reject / refuse)। 'do not'-এর পর মূল ক্রিয়াপদ (base form) 'turn down' বসবে।",
            "turn down",
            90, "Must-Do Board Classic",
            stepsBn=[
                "অর্থ মেলানো: turn down = প্রত্যাখ্যান করা (reject)।",
                "রূপ মেলানো: 'do not'-এর পর V1 -> 'turn down'।"
            ],
            stepsEn=[
                "'Turn down' means 'reject/refuse'; after 'do not', keep base form 'turn down'."
            ],
            repeatedYears=[2017],
        ),
        make_q(
            Y, "5c-iii", "5C(iii)", "B", 1, "grammar",
            "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
            "প্রদত্ত তালিকা [put on, put off, turn down, come round] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দটির পরিবর্তে বসাও:\nHe **wore** a white shirt.",
            "Choose the correct phrasal verb from the list [put on, put off, turn down, come round] to replace the underlined/bold word (changing form where necessary):\nHe **wore** a white shirt.",
            "সঠিক উত্তর: put on\n\nবাংলা ব্যাখ্যা: 'put on' অর্থ পরিধান করা (wear)। 'wore' Past Tense-এ থাকলেও 'put'-এর তিনটি রূপই এক (put–put–put), তাই সঠিক উত্তর 'put on' (ভুলেও 'putted on' লিখবে না!)।",
            "put on",
            93, "Must-Do Board Classic",
            stepsBn=[
                "অর্থ মেলানো: put on = পরা (wear); put off = স্থগিত রাখা (postpone — অতিরিক্ত)।",
                "Tense মেলানো: 'wore' (V2) -> 'put' (V2-ও 'put') -> 'put on'।"
            ],
            stepsEn=[
                "'Put on' means 'wear'; since the past tense of 'put' is 'put', the answer is 'put on'."
            ],
            examinerTipBn="মনে রাখো: put–put–put এবং set–set–set! এদের সাথে কখনোই '-ed' যোগ হয় না। 'put on' ২০২৬ সালেও মাধ্যমিকে পুনরাবৃত্তি হয়েছে।",
            examinerTipEn="Remember irregular zero-change verbs: put–put–put (never 'putted'). 'Put on' recurred in Madhyamik 2026.",
            repeatedYears=[2017, 2026],
        ),
        make_q(
            Y, "6-i", "6(i)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(i) very pleasant and attractive (অত্যন্ত মনোরম ও আকর্ষণীয়)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(i) very pleasant and attractive",
            "সঠিক উত্তর: charming (মনোহর / আকর্ষণীয়) — অনুচ্ছেদের বাক্যাংশ: 'with her charming manner'.",
            "charming",
            85, "High Priority",
            stepsBn=["৩ নম্বর অনুচ্ছেদের প্রথম অনুচ্ছেদে আছে: 'She impressed everyone with her charming manner...' — 'charming' অর্থ very pleasant and attractive।"],
            stepsEn=["Paragraph 1 of Q3 contains 'charming' ('charming manner'), matching 'very pleasant and attractive'."],
        ),
        make_q(
            Y, "6-ii", "6(ii)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(ii) basic systems and services for an organization (কোনো প্রতিষ্ঠানের মূল পরিকাঠামো ও পরিষেবা)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(ii) basic systems and services for an organization",
            "সঠিক উত্তর: infrastructure (পরিকাঠামো) — অনুচ্ছেদের বাক্যাংশ: 'the infrastructure and everything has been perfect'.",
            "infrastructure",
            88, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদে আছে: 'the infrastructure and everything has been perfect...' — 'infrastructure' অর্থ পরিকাঠামো।"],
            stepsEn=["Paragraph 2 of Q3 uses 'infrastructure', meaning basic systems and facilities of an organisation."],
        ),
        make_q(
            Y, "6-iii", "6(iii)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iii) something done successfully (সফলভাবে সম্পন্ন কোনো কীর্তি বা সাফল্য)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iii) something done successfully",
            "সঠিক উত্তর: achievement (সাফল্য / কৃতিত্ব) — অনুচ্ছেদের বাক্যাংশ: 'coming to the Olympics itself was a very big achievement'.",
            "achievement",
            86, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদের শেষ শব্দ 'achievement' (সঠিক বানান লক্ষ করো: a-c-h-i-e-v-e-m-e-n-t)।"],
            stepsEn=["Paragraph 3 ends with 'achievement', directly matching 'something done successfully'."],
        ),
        make_q(
            Y, "6-iv", "6(iv)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iv) feeling sure about one's ability (নিজের সামর্থ্য সম্পর্কে নিশ্চিত বোধ করা)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iv) feeling sure about one's ability",
            "সঠিক উত্তর: confident (আত্মবিশ্বাসী) — অনুচ্ছেদের বাক্যাংশ: 'She said that she was confident'.",
            "confident",
            85, "High Priority",
            stepsBn=["চতুর্থ অনুচ্ছেদে আছে: 'She said that she was confident...' — 'confident' অর্থ নিজের ক্ষমতার ওপর নিশ্চিত বা আত্মবিশ্বাসী।"],
            stepsEn=["Paragraph 4 of Q3 contains 'confident', matching 'feeling sure about one's ability'."],
        ),

        # ================= SECTION C: WRITING SKILLS (30 Marks) =================
        make_q(
            Y, "7", "7", "C", 10, "writing",
            "লিখন দক্ষতা — গল্প লিখন (Story Writing)", "Writing Skills — Story Writing",
            "নিচের সংকেতগুলির সাহায্যে একটি গল্প (প্রায় ১০০ শব্দের মধ্যে) লেখো এবং একটি উপযুক্ত শিরোনাম দাও:\n[Shepherd tends sheep near a forest — raises false alarm of a wolf — villagers rush to his rescue — shepherd enjoys — one day wolf really comes — shepherd cries for help — nobody comes — wolf kills sheep]",
            "Write a story (in about 100 words) with the help of the points given below and add a suitable title:\n[Shepherd tends sheep near a forest — raises false alarm of a wolf — villagers rush to his rescue — shepherd enjoys — one day wolf really comes — shepherd cries for help — nobody comes — wolf kills sheep]",
            "বাংলা নির্দেশিকা ও কাঠামো:\n• শিরোনাম (Title): The Shepherd Boy and the Wolf (অথবা The Liar Shepherd — শিরোনামের জন্য ১–২ নম্বর থাকে)।\n• কাল (Tense): গল্প সর্বদা Past Tense-এ লিখতে হয় (tended, shouted, rushed, laughed, appeared, killed)।\n• প্রাণবন্ততা: দু-একটি সংক্ষিপ্ত প্রত্যক্ষ উক্তি (\"Wolf! Wolf! Help!\") এবং শেষে একটি ছোট্ট নীতিবাক্য (Moral) যোগ করলে বোর্ডে সর্বোচ্চ নম্বর মেলে।\n\nআদর্শ ইংরেজি উত্তর (Model Story):\nThe Shepherd Boy and the Wolf\n\nOnce upon a time, a mischievous shepherd boy used to tend his flock of sheep near a dense forest. One day, just for fun, he cried out loudly, \"Wolf! Wolf! Save my sheep!\" Hearing his desperate cries, the nearby villagers rushed to the spot with sticks to rescue him. Finding no wolf there, they realised he had fooled them, while the boy laughed heartily at their plight. He repeated this wicked prank twice more, and each time the villagers felt cheated.\n\nOne afternoon, a fierce wolf actually came out of the forest and attacked the flock. The terrified boy screamed for help at the top of his voice, but the villagers thought he was lying again and nobody came. The wolf killed many of his sheep, leaving the boy weeping in bitter regret.\n\nMoral: Nobody believes a liar, even when he speaks the truth.",
            "The Shepherd Boy and the Wolf\n\nOnce upon a time, a mischievous shepherd boy used to tend his flock of sheep near a dense forest. One day, just for fun, he cried out loudly, \"Wolf! Wolf! Save my sheep!\" Hearing his desperate cries, the nearby villagers rushed to the spot with sticks to rescue him. Finding no wolf there, they realised he had fooled them, while the boy laughed heartily at their plight. He repeated this wicked prank twice more, and each time the villagers felt cheated.\n\nOne afternoon, a fierce wolf actually came out of the forest and attacked the flock. The terrified boy screamed for help at the top of his voice, but the villagers thought he was lying again and nobody came. The wolf killed many of his sheep, leaving the boy weeping in bitter regret.\n\nMoral: Nobody believes a liar, even when he speaks the truth.",
            94, "Must-Do Board Classic",
            stepsBn=[
                "উপযুক্ত শিরোনাম দিয়ে গল্পের সূচনা করো (রাখাল বালক ও বনের ধারে ভেড়া চরানো)।",
                "মিথ্যা চিৎকার ('Wolf! Wolf!'), গ্রামবাসীদের লাঠি নিয়ে ছুটে আসা এবং রাখালের মজা পাওয়ার ঘটনা ধারাবাহিকভাবে লেখো।",
                "শেষ অংশে সত্যিই নেকড়ে আসার ঘটনা, গ্রামবাসীদের অবিশ্বাস ও ভেড়া হারানোর করুণ পরিণতি তুলে ধরো।",
                "সবশেষে এক লাইনে নীতিবাক্য (Moral) যোগ করো।"
            ],
            stepsEn=[
                "Add a crisp title and narrate chronologically in Past Tense.",
                "Include every single hint with a brief direct quote for vividness.",
                "End with a clear one-line moral."
            ],
            examinerTipBn="গল্প লিখনে শিরোনাম (Title) বাধ্যতামূলক—প্রশ্নে আলাদাভাবে শিরোনামের নম্বর (সাধারণত ২ নম্বর) ধার্য থাকে। 'sheep'-এর বহুবচনও 'sheep' ('sheeps' লিখবে না!)।",
            examinerTipEn="Title carries dedicated marks; also note that the plural of 'sheep' is 'sheep' (never 'sheeps' or 'ship').",
            repeatedYears=[2017, 2019, 2022, 2026],
        ),
        make_q(
            Y, "8", "8", "C", 10, "writing",
            "লিখন দক্ষতা — ব্যক্তিগত পত্র (Informal Letter)", "Writing Skills — Informal Letter to a Friend",
            "গ্রামে বসবাসকারী তোমার এক বন্ধুকে তুমি যে স্থানে বাস করো সেই জায়গার বিবরণ জানিয়ে একটি চিঠি (প্রায় ১০০ শব্দের মধ্যে) লেখো:\n[The name of the place you live in — district where situated — the people around you — sights worth seeing — why you like the place]",
            "Write a letter (in about 100 words) to a friend living in a village about the place you live in. You may use the following points:\n[The name of the place you live in — district where situated — the people around you — sights worth seeing — why you like the place]",
            "বাংলা নির্দেশিকা ও কাঠামো (WBBSE Informal Letter Format):\n• ডানদিকে উপরে প্রেরকের (নিজের) সংক্ষিপ্ত ঠিকানা ও তারিখ।\n• বামদিকে সম্ভাষণ: 'My dear Arnab,' / 'Dear Ritika,'।\n• মূল চিঠিতে প্রদত্ত ৫টি পয়েন্টই (স্থানের নাম, জেলা, প্রতিবেশী মানুষজন, দর্শনীয় স্থান এবং কেন জায়গাটি প্রিয়) সহজ-সুন্দর ইংরেজিতে সাজিয়ে লেখো।\n• ডানদিকে নিচে 'Yours ever,' + শুধু নিজের প্রথম নাম এবং বামদিকে খামের (Stamp) ভেতর **গ্রামে বসবাসকারী বন্ধুর** ঠিকানা (Vill., P.O., Dist., PIN) অবশ্যই লিখবে!\n\nআদর্শ ইংরেজি উত্তর (Model Informal Letter):\n14, Netaji Subhas Road\nSerampore, Hooghly – 712201\n18th March, 2017\n\nMy dear Arnab,\n\nI hope this letter finds you and your family in good health. In your last letter you wanted to know about my town, so I am writing to tell you about it.\n\nI live in Serampore, a historic riverside town situated in the Hooghly district of West Bengal. The people around us are warm-hearted, cultured, and always ready to help one another. Our town boasts several sights worth seeing, such as the famous Serampore College, St. Olav's Church, Goswami Rajbari, and the scenic Hooghly riverbank. I love this place deeply because it blends rich colonial heritage with peaceful neighbourhood life, good schools, and easy rail connectivity to Kolkata.\n\nPlease visit me during the Puja holidays so I can show you around. Convey my regards to your parents.\n\nYours ever,\nSubham\n\n[Stamp / Envelope]\nArnab Mandal\nC/o Sri Pradip Mandal\nVill. – Palashi, P.O. – Kaliganj\nDist. – Nadia, PIN – 741156",
            "14, Netaji Subhas Road\nSerampore, Hooghly – 712201\n18th March, 2017\n\nMy dear Arnab,\n\nI hope this letter finds you and your family in good health. In your last letter you wanted to know about my town, so I am writing to tell you about it.\n\nI live in Serampore, a historic riverside town situated in the Hooghly district of West Bengal. The people around us are warm-hearted, cultured, and always ready to help one another. Our town boasts several sights worth seeing, such as the famous Serampore College, St. Olav's Church, Goswami Rajbari, and the scenic Hooghly riverbank. I love this place deeply because it blends rich colonial heritage with peaceful neighbourhood life, good schools, and easy rail connectivity to Kolkata.\n\nPlease visit me during the Puja holidays so I can show you around. Convey my regards to your parents.\n\nYours ever,\nSubham\n\n[Stamp / Envelope]\nArnab Mandal\nC/o Sri Pradip Mandal\nVill. – Palashi, P.O. – Kaliganj\nDist. – Nadia, PIN – 741156",
            91, "Must-Do Board Classic",
            stepsBn=[
                "উপরে ডানদিকে নিজের ঠিকানা ও তারিখ এবং বামদিকে 'My dear ...,' দিয়ে শুরু করো।",
                "জায়গার নাম (Serampore), জেলা (Hooghly), মানুষজনের স্বভাব, দর্শনীয় স্থান ও ভালো লাগার কারণ—৫টি পয়েন্টই কভার করো।",
                "শেষে 'Yours ever,' + নিজের প্রথম নাম এবং খামের বক্সে বন্ধুর **গ্রামের** ঠিকানা লেখো।"
            ],
            stepsEn=[
                "Follow standard WBBSE informal letter layout: sender's address & date at top-right, salutation, body covering all 5 hints, subscription ('Yours ever,'), and recipient's village address in the envelope box."
            ],
            examinerTipBn="প্রশ্নে 'friend living in a village' বলা হয়েছে—তাই খামের ঠিকানায় অবশ্যই গ্রামের ঠিকানা (Vill., P.O., Dist.) দেবে, শহরের ঠিকানা নয়!",
            examinerTipEn="Because the prompt specifies a friend living in a village, ensure the envelope address is a village address (Vill., P.O., Dist.).",
            repeatedYears=[2017, 2020, 2022, 2024, 2026],
        ),
        make_q(
            Y, "9", "9", "C", 10, "writing",
            "লিখন দক্ষতা — পদ্ধতি রচনা (Process Writing)", "Writing Skills — Process Writing (ORS Preparation)",
            "নিচের ফ্লো-চার্টটি ব্যবহার করে শরীরের জলের ভারসাম্য বজায় রাখার (রিহাইড্রেশন) মিশ্রণ তৈরির পদ্ধতি সম্পর্কে একটি অনুচ্ছেদ (প্রায় ১০০ শব্দের মধ্যে) লেখো:\n[Wash hands, pots, spoons, glass — boil one litre water in pot — cool — add six level teaspoons of sugar + half teaspoon of common salt — stir well — ready]",
            "Use the following flow-chart to write a paragraph (in about 100 words) on the preparation of a mixture useful for rehydration or maintaining balance of water in the body:\n[Wash hands, pots, spoons, glass — boil one litre water in pot — cool — add six level teaspoons of sugar + half teaspoon of common salt — stir well — ready]",
            "বাংলা নির্দেশিকা ও কাঠামো (WBBSE Process Writing Golden Rules):\n• শিরোনাম (Title): Preparation of a Rehydration Mixture (ORS)।\n• বাচ্য ও কাল (Voice & Tense): মাধ্যমিকে Process Writing সবসময় **Simple Present Passive Voice** (is/are + V3 — যেমন are washed, is boiled, is cooled, are added, is stirred)-এ লিখতে হয়; Imperative ('Wash hands...') এড়িয়ে চলো!\n• সংযোজক শব্দ (Linkers): 'At first', 'Next', 'Then', 'After that', 'Thereafter', 'Finally' ব্যবহার করলে লেখাটি প্রাঞ্জল হয়।\n\nআদর্শ ইংরেজি উত্তর (Model Process Paragraph):\nPreparation of a Rehydration Mixture (ORS)\n\nA homemade rehydration mixture, commonly known as Oral Rehydration Solution (ORS), is very useful for restoring water and salt balance in the body during dehydration. It can be prepared easily at home through a few hygienic steps. At first, hands, pots, spoons, and a clean glass are washed thoroughly with soap and safe water. Next, one litre of clean drinking water is poured into a pot and boiled properly to kill germs. Then, the boiled water is allowed to cool down to room temperature. After that, six level teaspoons of sugar and half a teaspoon of common salt are added to the cooled water. Thereafter, the mixture is stirred well with a clean spoon until the sugar and salt dissolve completely. Finally, the rehydration mixture is ready to be served to the patient.",
            "Preparation of a Rehydration Mixture (ORS)\n\nA homemade rehydration mixture, commonly known as Oral Rehydration Solution (ORS), is very useful for restoring water and salt balance in the body during dehydration. It can be prepared easily at home through a few hygienic steps. At first, hands, pots, spoons, and a clean glass are washed thoroughly with soap and safe water. Next, one litre of clean drinking water is poured into a pot and boiled properly to kill germs. Then, the boiled water is allowed to cool down to room temperature. After that, six level teaspoons of sugar and half a teaspoon of common salt are added to the cooled water. Thereafter, the mixture is stirred well with a clean spoon until the sugar and salt dissolve completely. Finally, the rehydration mixture is ready to be served to the patient.",
            92, "Must-Do Board Classic",
            stepsBn=[
                "একটি স্পষ্ট শিরোনাম এবং ১–২ বাক্যের ভূমিকা (মিশ্রণটির উপকারিতা) দিয়ে শুরু করো।",
                "ফ্লো-চার্টের প্রতিটি ধাপ Simple Present Passive Voice-এ ('are washed', 'is boiled', 'is cooled', 'are added', 'is stirred') পরপর সাজাও।",
                "প্রতিটি ধাপের শুরুতে উপযুক্ত Linker ('At first', 'Next', 'Then', 'After that', 'Finally') ব্যবহার করো এবং একটি মাত্র অনুচ্ছেদে লেখো।"
            ],
            stepsEn=[
                "Begin with a clear title and a brief introductory sentence.",
                "Convert every flow-chart step into Simple Present Passive Voice ('is/are + past participle') joined by sequence linkers ('At first', 'Next', 'Then', 'After that', 'Finally').",
                "Keep the entire process in one cohesive paragraph."
            ],
            examinerTipBn="WBBSE Process Writing-এ Passive Voice (is/are + V3) এবং Linkers ব্যবহার করলে পূর্ণ ১০-এর মধ্যে ৯–১০ নম্বর নিশ্চিত হয়! বানানে 'litre' (ব্রিটিশ বানান) ব্যবহার করো।",
            examinerTipEn="Always use Simple Present Passive Voice (is/are + V3) and sequence linkers—avoid instructional imperative sentences ('First wash...').",
            repeatedYears=[2017],
        ),
    ]
    return make_paper(Y, qs)
