# -*- coding: utf-8 -*-
"""WBBSE Madhyamik 2022 — English (Second Language) complete verified paper."""

from _pyq_english_common import make_paper, make_q

SEEN_PROSE_2022 = """1. Read the passage carefully and answer the questions that follow:
[From 'Our Runaway Kite' (Unit 3) — Lucy Maud Montgomery]

A month later a letter came for Father. After he finished reading it, his eyes looked as if he had been crying. "Do you want to know what became of your kite?" he said. Then he sat down beside us and told us the whole story.

Father had a brother and a sister. He had quarrelled with his brother and left home. Years afterward, he felt sorry and when he went back, he found his brother had died and he couldn't find his sister.

The letter Father had just received was from his sister, Aunt Esther, mother of Dick and Mimi. She was a widow who lived hundreds of miles inland. One day, when Dick and Mimi were out in the woods, they discovered the kite on the top of a tree and carried it home. When their mother saw the kite patched with the letter, she turned pale. It was the very letter she had once written to her brother. Philippa was her mother's name and Claude was her father's. She knew who we must be. So she sat down and wrote to Big Half Moon and Father received her letter.

Next day, Father went and brought Aunt Esther and Dick and Mimi with him. They have been here ever since. Aunt Esther is a dear and Dick and Mimi are too jolly for words."""

SEEN_POEM_2022 = """2. Read the poem and answer the questions that follow:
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

UNSEEN_2022 = """3. Read the following passage and answer the questions that follow:

Heavy rain battered North Bengal, throwing life out of gear and triggering multiple landslides that left tourists stranded in the hills. Torrential showers in Darjeeling, Kalimpong and Jalpaiguri districts triggered landslides causing damages to roads and bridges while halting or disrupting traffic in many places, officials said.

The National Disaster Response Force (NDRF) deployed four teams for relief and rescue operation across North Bengal as well as in Sikkim. While three of the rescue teams will work in North Bengal, the remaining one will stay put in Sikkim for relief work.

Around 11 p.m. a landslide occurred at NH-10, near Birik-Dara, that connects Siliguri with Sikkim and Kalimpong. The Algarah-Lava stretch in Kalimpong was also blocked for several hours due to a landslide. Kalimpong Police deployed personnel at all important points, handing out water and snacks to stranded tourists. Civil defence volunteers were also seen providing tea and eatables to visitors stuck on Lava-Algarah road.

Pounded by incessant rainfall for 36 hours several roads in North Bengal were blocked due to landslides, stranding locals and visitors, cutting off traffic. Siliguri-bound passenger vehicles from Sikkim were advised to take Peshok road. Meanwhile the low pressure system over Bihar and its neighbourhood has now developed into a cyclonic circulation, the weather office said, adding that enhanced rainfall activity was likely to continue in North Bengal over the next few days.

[Adapted from an article published in The Indian Express, dated October 21, 2021]"""


def build_2022() -> dict:
    Y = 2022
    qs = [
        # ================= SECTION A: SEEN PROSE (12 Marks) =================
        make_q(
            Y, "1a-a", "1A(a)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Father received a letter — (বাবা কখন একটি চিঠি পেয়েছিলেন?)",
            "Write the correct alternative to complete the sentence: Father received a letter —",
            "(iii) after one month (এক মাস পর) — প্রথম বাক্য: 'A month later a letter came for Father.' ('a month later' = 'after one month')।",
            "(iii) after one month",
            91, "Must-Do Board Classic",
            passage=SEEN_PROSE_2022,
            optionsBn=[
                "(i) one month ago (এক মাস আগে)",
                "(ii) one week ago (এক সপ্তাহ আগে)",
                "(iii) after one month (এক মাস পর)",
                "(iv) after several years (কয়েক বছর পর)",
            ],
            optionsEn=["(i) one month ago", "(ii) one week ago", "(iii) after one month", "(iv) after several years"],
            correctOptionIndex=2,
            stepsBn=["প্রথম অনুচ্ছেদের প্রথম বাক্য: 'A month later a letter came for Father.' — 'A month later' অর্থ 'after one month' (সতর্কতা: কিছু ওয়েবসাইটে ভুল করে 'after several years' দেওয়া থাকে!)।"],
            stepsEn=["Sentence 1 explicitly says: 'A month later a letter came for Father.' -> '(iii) after one month'."],
            examinerTipBn="সতর্কতা: 'Years afterward' ছিল বাবার পুরোনো বাড়িতে ফেরার সময়, চিঠি পাওয়ার সময় নয়! ঘুড়ি ওড়ানোর এক মাস পরে ('A month later') চিঠি এসেছিল -> '(iii) after one month'।",
            examinerTipEn="Do not confuse 'Years afterward' (Father returning home) with 'A month later' (when the letter arrived) -> '(iii) after one month'.",
            repeatedYears=[2017, 2022, 2026],
        ),
        make_q(
            Y, "1a-b", "1A(b)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The letter was from Father's sister — (চিঠিটি বাবার কোন বোনের কাছ থেকে এসেছিল?)",
            "Write the correct alternative to complete the sentence: The letter was from Father's sister —",
            "(iv) Esther (এস্থার) — তৃতীয় অনুচ্ছেদ: 'The letter Father had just received was from his sister, Aunt Esther'.",
            "(iv) Esther",
            84, "High Priority",
            optionsBn=["(i) Philippa (ফিলিপা)", "(ii) Claude (ক্লড)", "(iii) Mimi (মিমি)", "(iv) Esther (এস্থার)"],
            optionsEn=["(i) Philippa", "(ii) Claude", "(iii) Mimi", "(iv) Esther"],
            correctOptionIndex=3,
            stepsBn=["তৃতীয় অনুচ্ছেদের প্রথম বাক্য: 'The letter Father had just received was from his sister, Aunt Esther'."],
            stepsEn=["Paragraph 3 states verbatim: 'from his sister, Aunt Esther'."],
            repeatedYears=[2017, 2022, 2026],
        ),
        make_q(
            Y, "1a-c", "1A(c)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Father left home because he — (বাবা কেন বাড়ি ছেড়েছিলেন?)",
            "Write the correct alternative to complete the sentence: Father left home because he —",
            "(ii) quarrelled with his brother (তাঁর ভাইয়ের সঙ্গে ঝগড়া করেছিলেন)।",
            "(ii) quarrelled with his brother",
            85, "High Priority",
            optionsBn=[
                "(i) did not like his home (বাড়ি পছন্দ করতেন না)",
                "(ii) quarrelled with his brother (ভাইয়ের সঙ্গে ঝগড়া করেছিলেন)",
                "(iii) wanted a new life (নতুন জীবন চেয়েছিলেন)",
                "(iv) got a new job at Big Half Moon (বিগ হাফ মুনে নতুন চাকরি পেয়েছিলেন)",
            ],
            optionsEn=[
                "(i) did not like his home",
                "(ii) quarrelled with his brother",
                "(iii) wanted a new life",
                "(iv) got a new job at Big Half Moon",
            ],
            correctOptionIndex=1,
            stepsBn=["দ্বিতীয় অনুচ্ছেদে আছে: 'He had quarrelled with his brother and left home.'"],
            stepsEn=["Paragraph 2 states directly: 'He had quarrelled with his brother and left home.'"],
            repeatedYears=[2017, 2022, 2026],
        ),
        make_q(
            Y, "1a-d", "1A(d)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: When Father went back home his brother — (বাবা যখন বাড়িতে ফিরে গেলেন তখন তাঁর ভাই—)",
            "Write the correct alternative to complete the sentence: When Father went back home his brother —",
            "(i) had already died (ইতিমধ্যেই মারা গিয়েছিলেন) — দ্বিতীয় অনুচ্ছেদ: 'when he went back, he found his brother had died'।",
            "(i) had already died",
            85, "High Priority",
            optionsBn=[
                "(i) had already died (ইতিমধ্যেই মারা গিয়েছিলেন)",
                "(ii) could not be traced (খুঁজে পাওয়া যায়নি)",
                "(iii) did not meet him (তাঁর সাথে দেখা করেননি)",
                "(iv) welcomed him warmly (তাঁকে উষ্ণ অভ্যর্থনা জানিয়েছিলেন)",
            ],
            optionsEn=["(i) had already died", "(ii) could not be traced", "(iii) did not meet him", "(iv) welcomed him warmly"],
            correctOptionIndex=0,
            stepsBn=["দ্বিতীয় অনুচ্ছেদ: 'when he went back, he found his brother had died and he couldn't find his sister.' (বোনকে খুঁজে পাওয়া যায়নি, আর ভাই মারা গিয়েছিলেন)।"],
            stepsEn=["Paragraph 2 confirms 'he found his brother had died' (it was his sister he couldn't find)."],
            repeatedYears=[2017, 2022, 2026],
        ),
        make_q(
            Y, "1a-e", "1A(e)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The kite was patched with the letter written by — (ঘুড়িটি কার লেখা চিঠি দিয়ে জোড়া দেওয়া হয়েছিল?)",
            "Write the correct alternative to complete the sentence: The kite was patched with the letter written by —",
            "(iv) Esther to her brother (এস্থার তাঁর ভাইকে যে চিঠি লিখেছিলেন) — তৃতীয় অনুচ্ছেদ: 'It was the very letter she had once written to her brother.'",
            "(iv) Esther to her brother",
            90, "Must-Do Board Classic",
            optionsBn=[
                "(i) Philippa to Claude (ফিলিপা ক্লডকে)",
                "(ii) Esther to her husband (এস্থার তাঁর স্বামীকে)",
                "(iii) Father to his sister (বাবা তাঁর বোনকে)",
                "(iv) Esther to her brother (এস্থার তাঁর ভাইকে)",
            ],
            optionsEn=["(i) Philippa to Claude", "(ii) Esther to her husband", "(iii) Father to his sister", "(iv) Esther to her brother"],
            correctOptionIndex=3,
            stepsBn=["তৃতীয় অনুচ্ছেদে স্পষ্ট লেখা আছে: 'It was the very letter she had once written to her brother.' এখানে 'she' হলেন Aunt Esther।"],
            stepsEn=["Paragraph 3 states verbatim: 'It was the very letter she [Esther] had once written to her brother.'"],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "1b-i", "1B(i)", "A-Seen", 1, "fill",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: Though Father left home ____________________.",
            "Complete the following sentence with information from the text: Though Father left home ____________________.",
            ", years afterward he felt sorry and went back. (যদিও বাবা বাড়ি ছেড়েছিলেন, তবু বহু বছর পরে তিনি অনুতপ্ত হয়ে ফিরে গিয়েছিলেন।)",
            ", years afterward he felt sorry and went back.",
            85, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদ: 'Years afterward, he felt sorry and when he went back...' — 'Though'-যুক্ত বাক্যের সঙ্গে সামঞ্জস্য রেখে ', years afterward he felt sorry and went back.' লিখবে।"],
            stepsEn=["Complete the concessive clause smoothly from paragraph 2: ', years afterward he felt sorry and went back.'"],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "1b-ii", "1B(ii)", "A-Seen", 1, "fill",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: In the woods Dick and Mimi ____________________.",
            "Complete the following sentence with information from the text: In the woods Dick and Mimi ____________________.",
            "discovered the kite on the top of a tree and carried it home. (বনের মধ্যে ডিক এবং মিমি একটি গাছের মগডালে ঘুড়িটি খুঁজে পেয়েছিল এবং সেটি বাড়িতে নিয়ে গিয়েছিল।)",
            "discovered the kite on the top of a tree and carried it home.",
            83, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদে আছে: 'One day, when Dick and Mimi were out in the woods, they discovered the kite on the top of a tree and carried it home.'"],
            stepsEn=["Paragraph 3 states verbatim: 'discovered the kite on the top of a tree and carried it home.'"],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "1b-iii", "1B(iii)", "A-Seen", 1, "fill",
            "পঠিত গদ্য — Our Runaway Kite", "Seen Prose — Our Runaway Kite",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: Esther turned pale when ____________________.",
            "Complete the following sentence with information from the text: Esther turned pale when ____________________.",
            "she saw the kite patched with the letter. (চিঠি দিয়ে জোড়া দেওয়া ঘুড়িটি দেখে এস্থার ফ্যাকাশে হয়ে গিয়েছিলেন।)",
            "she saw the kite patched with the letter.",
            85, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদের 'When their mother saw the kite patched with the letter, she turned pale' থেকে 'their mother'-এর বদলে সর্বনাম 'she' বসিয়ে 'she saw the kite patched with the letter.' লিখবে।"],
            stepsEn=["Substitute pronoun 'she' for 'their mother' so the completed sentence reads cleanly: 'she saw the kite patched with the letter.'"],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "1c-i", "1C(i)", "A-Seen", 2, "tf",
            "পঠিত গদ্য — সত্য/মিথ্যা ও সহায়ক বাক্য", "Seen Prose — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং পাঠ্যাংশ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nAunt Esther always lived on the island Big Half Moon. (পিসিমা এস্থার সবসময়ই বিগ হাফ মুন দ্বীপে বাস করতেন।)",
            "State whether the statement is True ('T') or False ('F') and provide sentences/phrases/words in support of your answer:\nAunt Esther always lived on the island Big Half Moon.",
            "উত্তর: F (মিথ্যা)\nSupporting Statement: \"She was a widow who lived hundreds of miles inland.\"\n\nবাংলা ব্যাখ্যা: পিসিমা এস্থার আগে কয়েকশো মাইল ভেতরে মূল ভূখণ্ডে ('hundreds of miles inland') বাস করতেন; পরে বাবা তাঁকে বিগ হাফ মুনে নিয়ে আসেন।",
            "F (False)\nSupporting Statement: \"She was a widow who lived hundreds of miles inland.\"",
            86, "High Priority",
            stepsBn=["'always' শব্দটি বিবৃতিটিকে মিথ্যা করেছে; তৃতীয় অনুচ্ছেদে আছে 'She was a widow who lived hundreds of miles inland.' -> False (F)।"],
            stepsEn=["Aunt Esther originally 'lived hundreds of miles inland', disproving 'always lived on the island Big Half Moon' -> False (F)."],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "1c-ii", "1C(ii)", "A-Seen", 2, "tf",
            "পঠিত গদ্য — সত্য/মিথ্যা ও সহায়ক বাক্য", "Seen Prose — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং পাঠ্যাংশ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nClaude was Esther's father's name. (ক্লড ছিল এস্থারের বাবার নাম।)",
            "State whether the statement is True ('T') or False ('F') and provide sentences/phrases/words in support of your answer:\nClaude was Esther's father's name.",
            "উত্তর: T (সত্য)\nSupporting Statement: \"Philippa was her mother's name and Claude was her father's.\"\n\nবাংলা ব্যাখ্যা: তৃতীয় অনুচ্ছেদে স্পষ্ট উল্লেখ আছে যে ক্লড ছিল এস্থারের বাবার নাম -> বিবৃতিটি সত্য (T)।",
            "T (True)\nSupporting Statement: \"Philippa was her mother's name and Claude was her father's.\"",
            85, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদে সরাসরি লেখা আছে: 'Philippa was her mother's name and Claude was her father's.' -> True (T)।"],
            stepsEn=["Paragraph 3 confirms directly: 'Philippa was her mother's name and Claude was her father's.' -> True (T)."],
            repeatedYears=[2017, 2022],
        ),

        # ================= SECTION A: SEEN POEM (8 Marks) =================
        make_q(
            Y, "2a-a", "2A(a)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — Fable", "Seen Poem — Fable",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The quarrel took place between the squirrel and the — (কাঠবিড়ালির সঙ্গে কার ঝগড়া হয়েছিল?)",
            "Write the correct alternative to complete the sentence: The quarrel took place between the squirrel and the —",
            "(iv) Mountain (পর্বতের সঙ্গে) — সূচনা পঙ্‌ক্তি: 'The mountain and the squirrel / Had a quarrel:'।",
            "(iv) Mountain",
            87, "High Priority",
            passage=SEEN_POEM_2022,
            optionsBn=["(i) Prig (প্রিগ)", "(ii) Bun (বান)", "(iii) Rabbit (খরগোশ)", "(iv) Mountain (পর্বত)"],
            optionsEn=["(i) Prig", "(ii) Bun", "(iii) Rabbit", "(iv) Mountain"],
            correctOptionIndex=3,
            stepsBn=["কবিতার প্রথম দুটি পঙ্‌ক্তি: 'The mountain and the squirrel / Had a quarrel:'।"],
            stepsEn=["Lines 1–2 explicitly name the two disputants: 'The mountain and the squirrel'."],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "2a-b", "2A(b)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — Fable", "Seen Poem — Fable",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: All sorts of things and weather make up a — (সমস্ত রকমের বস্তু ও আবহাওয়া মিলে কী গঠন করে?)",
            "Write the correct alternative to complete the sentence: All sorts of things and weather make up a —",
            "(ii) year and a sphere (একটি বছর এবং একটি গোলক/পৃথিবী)।",
            "(ii) year and a sphere",
            88, "High Priority",
            optionsBn=[
                "(i) sphere and mountain (গোলক ও পর্বত)",
                "(ii) year and a sphere (বছর ও গোলক/পৃথিবী)",
                "(iii) mountain and a squirrel (পর্বত ও কাঠবিড়ালি)",
                "(iv) pretty squirrel track (সুন্দর কাঠবিড়ালির পথ)",
            ],
            optionsEn=["(i) sphere and mountain", "(ii) year and a sphere", "(iii) mountain and a squirrel", "(iv) pretty squirrel track"],
            correctOptionIndex=1,
            stepsBn=["পঙ্‌ক্তি ৬–৯: 'But all sorts of things and weather / Must be taken in together, / To make up a year / And a sphere.'"],
            stepsEn=["Lines 8–9 state verbatim: 'To make up a year / And a sphere.'"],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "2a-c", "2A(c)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — Fable", "Seen Poem — Fable",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The mountain can — (পর্বত কী করতে পারে?)",
            "Write the correct alternative to complete the sentence: The mountain can —",
            "(i) make squirrel track (কাঠবিড়ালির সুন্দর পথ তৈরি করতে পারে) — পঙ্‌ক্তি ১৫–১৬: 'I'll not deny you make / A very pretty squirrel track;'।",
            "(i) make squirrel track",
            88, "High Priority",
            optionsBn=[
                "(i) make squirrel track (কাঠবিড়ালির পথ তৈরি করতে)",
                "(ii) crack nut (বাদাম ভাঙতে)",
                "(iii) move from place to place (এক স্থান থেকে অন্য স্থানে ঘুরতে)",
                "(iv) be very energetic (খুবই কর্মচঞ্চল হতে)",
            ],
            optionsEn=["(i) make squirrel track", "(ii) crack nut", "(iii) move from place to place", "(iv) be very energetic"],
            correctOptionIndex=0,
            stepsBn=["কাঠবিড়ালি স্বীকার করেছে: 'I'll not deny you make / A very pretty squirrel track;'।"],
            stepsEn=["Lines 15–16 credit the mountain with making 'A very pretty squirrel track'."],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "2a-d", "2A(d)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — Fable", "Seen Poem — Fable",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The squirrel claims that the mountain is — (কাঠবিড়ালির দাবি অনুযায়ী পর্বতটি—)",
            "Write the correct alternative to complete the sentence: The squirrel claims that the mountain is —",
            "(iii) not spry like him (তার মতো চটপটে নয়) — পঙ্‌ক্তি ১৩–১৪: 'You are not so small as I, / And not half so spry.'",
            "(iii) not spry like him",
            89, "Must-Do Board Classic",
            optionsBn=[
                "(i) as spry as him (তার মতোই চটপটে)",
                "(ii) not as big as him (তার মতো বড় নয়)",
                "(iii) not spry like him (তার মতো চটপটে নয়)",
                "(iv) equal in size with him (আকারে তার সমান)",
            ],
            optionsEn=["(i) as spry as him", "(ii) not as big as him", "(iii) not spry like him", "(iv) equal in size with him"],
            correctOptionIndex=2,
            stepsBn=["পঙ্‌ক্তি ১৪: 'And not half so spry.' — অর্থাৎ পর্বত কাঠবিড়ালির অর্ধেকও চটপটে নয় ('not spry like him')।"],
            stepsEn=["Line 14 asserts the mountain is 'not half so spry', matching '(iii) not spry like him'."],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "2b-i", "2B(i)", "A-Seen", 2, "short",
            "পঠিত কবিতা — Fable (সংক্ষিপ্ত প্রশ্নোত্তর)", "Seen Poem — Fable (Short Questions)",
            "নিচের প্রশ্নটির উত্তর দাও: Why does the squirrel not consider it a disgrace to occupy his place? (কাঠবিড়ালি নিজের অবস্থান নিয়ে থাকাকে কেন লজ্জাজনক বলে মনে করে না?)",
            "Answer the following question: Why does the squirrel not consider it a disgrace to occupy his place?",
            "ইংরেজি উত্তর: The squirrel does not consider it a disgrace to occupy his place because he believes that all sorts of things and weather—both big and small—must be taken together to make up a year and a sphere, so every creature has its own unique importance.\n\nবাংলা ব্যাখ্যা: কাঠবিড়ালি মনে করে যে ছোট-বড় সমস্ত বস্তু ও আবহাওয়াকে একত্র করেই একটি বছর ও পৃথিবী গঠিত হয়; তাই প্রত্যেকেরই নিজস্ব গুরুত্ব ও অবস্থান রয়েছে—ক্ষুদ্র হওয়া কোনো লজ্জার বিষয় নয়।",
            "The squirrel does not consider it a disgrace to occupy his place because all sorts of things and weather—big or small—must be taken together to make up a year and a sphere, giving every creature its own importance.",
            90, "Must-Do Board Classic",
            stepsBn=["পঙ্‌ক্তি ৬–১১-এর মূল যুক্তিটি ('all sorts of things and weather must be taken in together to make up a year and a sphere') উল্লেখ করে Simple Present Tense-এ উত্তর লেখো।"],
            stepsEn=["Ground your answer directly in lines 6–11: every thing, big or small, contributes to making up a year and a sphere."],
            repeatedYears=[2017, 2022],
        ),
        make_q(
            Y, "2b-ii", "2B(ii)", "A-Seen", 2, "short",
            "পঠিত কবিতা — Fable (সংক্ষিপ্ত প্রশ্নোত্তর)", "Seen Poem — Fable (Short Questions)",
            "নিচের প্রশ্নটির উত্তর দাও: What examples of differing talents does the squirrel give in the poem? (কবিতায় কাঠবিড়ালি বিভিন্ন প্রতিভার কী কী উদাহরণ দিয়েছে?)",
            "Answer the following question: What examples of differing talents does the squirrel give in the poem?",
            "ইংরেজি উত্তর: As examples of differing talents, the squirrel points out that while he cannot carry forests on his back like the mountain, the mountain cannot crack a nut like the squirrel.\n\nবাংলা ব্যাখ্যা: ভিন্ন ভিন্ন প্রতিভার উদাহরণ হিসেবে কাঠবিড়ালি বলে যে সে যেমন পর্বতের মতো পিঠে অরণ্য ধারণ করতে পারে না, তেমনি পর্বতও তার মতো একটি বাদাম ভাঙতে পারে না।",
            "As examples of differing talents, the squirrel states that while he cannot carry forests on his back like the mountain, the mountain cannot crack a nut like the squirrel.",
            91, "Must-Do Board Classic",
            stepsBn=["শেষ দুটি পঙ্‌ক্তি ('If I cannot carry forests on my back, / Neither can you crack a nut.') থেকে উভয়ের ভিন্ন ক্ষমতার উদাহরণ দুটিই লেখো।"],
            stepsEn=["Cite both contrasting talents from the closing couplet: carrying forests on its back (mountain) vs. cracking a nut (squirrel)."],
            repeatedYears=[2017, 2022],
        ),

        # ================= SECTION A: UNSEEN PASSAGE (20 Marks) =================
        make_q(
            Y, "3a-i", "3A(i)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — উত্তরবঙ্গে প্রবল বৃষ্টি ও ধস", "Unseen Passage — North Bengal Landslides",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: The three districts affected by torrential showers are Darjeeling, Kalimpong and — (প্রবল বর্ষণে ক্ষতিগ্রস্ত তিনটি জেলা হলো দার্জিলিং, কালিম্পং এবং—)",
            "Tick the right answer: The three districts affected by torrential showers are Darjeeling, Kalimpong and —",
            "(b) Jalpaiguri (জলপাইগুড়ি) — প্রথম অনুচ্ছেদ: 'Torrential showers in Darjeeling, Kalimpong and Jalpaiguri districts'।",
            "(b) Jalpaiguri",
            81, "High Priority",
            passage=UNSEEN_2022,
            optionsBn=["(a) Cooch Behar (কোচবিহার)", "(b) Jalpaiguri (জলপাইগুড়ি)", "(c) Gangtok (গ্যাংটক)", "(d) Alipurduar (আলিপুরদুয়ার)"],
            optionsEn=["(a) Cooch Behar", "(b) Jalpaiguri", "(c) Gangtok", "(d) Alipurduar"],
            correctOptionIndex=1,
            stepsBn=["প্রথম অনুচ্ছেদের দ্বিতীয় বাক্যে তিনটি জেলার নাম দেওয়া আছে: Darjeeling, Kalimpong এবং Jalpaiguri।"],
            stepsEn=["Paragraph 1 names the three districts directly: Darjeeling, Kalimpong, and Jalpaiguri."],
        ),
        make_q(
            Y, "3a-ii", "3A(ii)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — উত্তরবঙ্গে প্রবল বৃষ্টি ও ধস", "Unseen Passage — North Bengal Landslides",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: Tourists were stranded in the hills due to — (পাহাড়ে পর্যটকেরা কিসের কারণে আটকে পড়েছিলেন?)",
            "Tick the right answer: Tourists were stranded in the hills due to —",
            "(d) multiple landslides (একাধিক ভূমিধসের কারণে)।",
            "(d) multiple landslides",
            82, "High Priority",
            optionsBn=[
                "(a) bad rainfall (খারাপ বৃষ্টিপাত)",
                "(b) heavy thunderstorm (প্রবল বজ্রঝড়)",
                "(c) sudden storm (আকস্মিক ঝড়)",
                "(d) multiple landslides (একাধিক ভূমিধস)",
            ],
            optionsEn=["(a) bad rainfall", "(b) heavy thunderstorm", "(c) sudden storm", "(d) multiple landslides"],
            correctOptionIndex=3,
            stepsBn=["প্রথম বাক্যে আছে: 'triggering multiple landslides that left tourists stranded in the hills.'"],
            stepsEn=["Sentence 1 states verbatim: 'triggering multiple landslides that left tourists stranded in the hills'."],
        ),
        make_q(
            Y, "3a-iii", "3A(iii)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — উত্তরবঙ্গে প্রবল বৃষ্টি ও ধস", "Unseen Passage — North Bengal Landslides",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: For rescue operation in North Bengal and Sikkim NDRF has deployed — (উত্তরবঙ্গ ও সিকিমে উদ্ধারকাজের জন্য NDRF কয়টি দল মোতায়েন করেছে?)",
            "Tick the right answer: For rescue operation in North Bengal and Sikkim NDRF has deployed —",
            "(a) four teams (চারটি দল) — দ্বিতীয় অনুচ্ছেদ: 'deployed four teams for relief and rescue operation across North Bengal as well as in Sikkim.'",
            "(a) four teams",
            81, "High Priority",
            optionsBn=["(a) four teams (চারটি দল)", "(b) three teams (তিনটি দল)", "(c) many teams (অনেক দল)", "(d) two teams (দুটি দল)"],
            optionsEn=["(a) four teams", "(b) three teams", "(c) many teams", "(d) two teams"],
            correctOptionIndex=0,
            stepsBn=["দ্বিতীয় অনুচ্ছেদ: উত্তরবঙ্গে ৩টি ও সিকিমে ১টি—মোট 'four teams' (চারটি দল)।"],
            stepsEn=["Paragraph 2 states NDRF deployed 'four teams' in total (3 in North Bengal + 1 in Sikkim)."],
        ),
        make_q(
            Y, "3a-iv", "3A(iv)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — উত্তরবঙ্গে প্রবল বৃষ্টি ও ধস", "Unseen Passage — North Bengal Landslides",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: NH-10 is the main road linking Siliguri with — (১০ নম্বর জাতীয় সড়ক শিলিগুড়িকে কোন দুটি স্থানের সঙ্গে যুক্ত করে?)",
            "Tick the right answer: NH-10 is the main road linking Siliguri with —",
            "(b) Kalimpong and Sikkim (কালিম্পং ও সিকিম)।",
            "(b) Kalimpong and Sikkim",
            81, "High Priority",
            optionsBn=[
                "(a) Jalpaiguri and Kalimpong (জলপাইগুড়ি ও কালিম্পং)",
                "(b) Kalimpong and Sikkim (কালিম্পং ও সিকিম)",
                "(c) Sikkim and Bhutan (সিকিম ও ভুটান)",
                "(d) Sikkim and Bihar (সিকিম ও বিহার)",
            ],
            optionsEn=["(a) Jalpaiguri and Kalimpong", "(b) Kalimpong and Sikkim", "(c) Sikkim and Bhutan", "(d) Sikkim and Bihar"],
            correctOptionIndex=1,
            stepsBn=["তৃতীয় অনুচ্ছেদের প্রথম বাক্য: 'NH-10, near Birik-Dara, that connects Siliguri with Sikkim and Kalimpong.'"],
            stepsEn=["Paragraph 3 states NH-10 'connects Siliguri with Sikkim and Kalimpong'."],
        ),
        make_q(
            Y, "3a-v", "3A(v)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — উত্তরবঙ্গে প্রবল বৃষ্টি ও ধস", "Unseen Passage — North Bengal Landslides",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: The Algarah-Lava stretch in Kalimpong was blocked for — (কালিম্পংয়ের আলগাড়া-লাভা রাস্তাটি কতক্ষণ অবরুদ্ধ ছিল?)",
            "Tick the right answer: The Algarah-Lava stretch in Kalimpong was blocked for —",
            "(a) several hours (কয়েক ঘণ্টা ধরে)।",
            "(a) several hours",
            79, "Important",
            optionsBn=["(a) several hours (কয়েক ঘণ্টা)", "(b) two hours (দুই ঘণ্টা)", "(c) three hours (তিন ঘণ্টা)", "(d) one hour (এক ঘণ্টা)"],
            optionsEn=["(a) several hours", "(b) two hours", "(c) three hours", "(d) one hour"],
            correctOptionIndex=0,
            stepsBn=["তৃতীয় অনুচ্ছেদ: 'The Algarah-Lava stretch in Kalimpong was also blocked for several hours due to a landslide.'"],
            stepsEn=["Paragraph 3 states verbatim: 'blocked for several hours'."],
        ),
        make_q(
            Y, "3a-vi", "3A(vi)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — উত্তরবঙ্গে প্রবল বৃষ্টি ও ধস", "Unseen Passage — North Bengal Landslides",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: At important points on Lava-Algarah road personnel providing relief were deployed by — (গুরুত্বপূর্ণ মোড়গুলিতে ত্রাণ দেওয়ার জন্য কর্মী কাদের দ্বারা মোতায়েন করা হয়েছিল?)",
            "Tick the right answer: At important points on Lava-Algarah road personnel providing relief were deployed by —",
            "(c) Kalimpong police (কালিম্পং পুলিশ)।",
            "(c) Kalimpong police",
            81, "High Priority",
            optionsBn=["(a) NDRF (এনডিআরএফ)", "(b) Sikkim govt (সিকিম সরকার)", "(c) Kalimpong police (কালিম্পং পুলিশ)", "(d) Algarah police (আলগাড়া পুলিশ)"],
            optionsEn=["(a) NDRF", "(b) Sikkim govt", "(c) Kalimpong police", "(d) Algarah police"],
            correctOptionIndex=2,
            stepsBn=["তৃতীয় অনুচ্ছেদ: 'Kalimpong Police deployed personnel at all important points, handing out water and snacks to stranded tourists.'"],
            stepsEn=["Paragraph 3 states directly: 'Kalimpong Police deployed personnel at all important points'."],
        ),
        make_q(
            Y, "3b-i", "3B(i)", "A-Unseen", 2, "tf",
            "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nLandslides have caused damages to roads and bridges in many places of North Bengal. (ভূমিধসের ফলে উত্তরবঙ্গের বহু জায়গায় রাস্তাঘাট ও সেতুর ক্ষতি হয়েছে।)",
            "State whether the statement is 'True' (T) or 'False' (F) and pick out suitable line(s) or phrase(s) from the passage in support of your answer:\nLandslides have caused damages to roads and bridges in many places of North Bengal.",
            "উত্তর: T (সত্য)\nSupporting Statement: \"Torrential showers in Darjeeling, Kalimpong and Jalpaiguri districts triggered landslides causing damages to roads and bridges while halting or disrupting traffic in many places, officials said.\"\n\nবাংলা ব্যাখ্যা: প্রথম অনুচ্ছেদের দ্বিতীয় বাক্যে রাস্তা ও সেতুর ক্ষতির ('causing damages to roads and bridges') স্পষ্ট প্রমাণ রয়েছে -> বিবৃতিটি সত্য (T)।",
            "T (True)\nSupporting Statement: \"Torrential showers in Darjeeling, Kalimpong and Jalpaiguri districts triggered landslides causing damages to roads and bridges while halting or disrupting traffic in many places, officials said.\"",
            88, "High Priority",
            stepsBn=["অবশ্যই রাস্তা ও সেতুর ক্ষতির উল্লেখযুক্ত দ্বিতীয় বাক্যটিই ('causing damages to roads and bridges...') উদ্ধৃত করবে—প্রথম বাক্যটি নয়!"],
            stepsEn=["Quote sentence 2 specifically because it explicitly mentions 'causing damages to roads and bridges'."],
            examinerTipBn="সতর্কতা: অনেক অনলাইন নোটে ভুল করে প্রথম বাক্যটি ('Throwing life out of gear...') উদ্ধৃত করা হয়েছে, কিন্তু তাতে রাস্তা ও সেতুর উল্লেখই নেই! সঠিক Supporting Statement হলো দ্বিতীয় বাক্যটি।",
            examinerTipEn="Always quote the exact line confirming the specific claim ('damages to roads and bridges'), which is sentence 2, not sentence 1.",
        ),
        make_q(
            Y, "3b-ii", "3B(ii)", "A-Unseen", 2, "tf",
            "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nRoads were blocked in North Bengal due to landslides caused by 48 hours of incessant rain. (৪৮ ঘণ্টার একটানা বৃষ্টিতে ধস নেমে উত্তরবঙ্গের রাস্তা অবরুদ্ধ হয়েছিল।)",
            "State whether the statement is 'True' (T) or 'False' (F) and pick out suitable line(s) or phrase(s) from the passage in support of your answer:\nRoads were blocked in North Bengal due to landslides caused by 48 hours of incessant rain.",
            "উত্তর: F (মিথ্যা)\nSupporting Statement: \"Pounded by incessant rainfall for 36 hours several roads in North Bengal were blocked due to landslides, stranding locals and visitors, cutting off traffic.\"\n\nবাংলা ব্যাখ্যা: ৪৮ ঘণ্টা নয়, ৩৬ ঘণ্টার ('36 hours') একটানা বৃষ্টির কথা অনুচ্ছেদে বলা হয়েছে -> বিবৃতিটি মিথ্যা (F)।",
            "F (False)\nSupporting Statement: \"Pounded by incessant rainfall for 36 hours several roads in North Bengal were blocked due to landslides, stranding locals and visitors, cutting off traffic.\"",
            86, "High Priority",
            stepsBn=["সংখ্যার পার্থক্য লক্ষ করো: প্রশ্নে '48 hours', কিন্তু চতুর্থ অনুচ্ছেদে '36 hours' -> False (F)।"],
            stepsEn=["Paragraph 4 states '36 hours', contradicting '48 hours' -> False (F)."],
        ),
        make_q(
            Y, "3b-iii", "3B(iii)", "A-Unseen", 2, "tf",
            "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nBirik-Dara experienced the landslide in day time. (বিরিক-দারায় দিনের বেলায় ভূমিধস নেমেছিল।)",
            "State whether the statement is 'True' (T) or 'False' (F) and pick out suitable line(s) or phrase(s) from the passage in support of your answer:\nBirik-Dara experienced the landslide in day time.",
            "উত্তর: F (মিথ্যা)\nSupporting Statement: \"Around 11 p.m. a landslide occurred at NH-10, near Birik-Dara, that connects Siliguri with Sikkim and Kalimpong.\"\n\nবাংলা ব্যাখ্যা: রাত ১১টায় ('Around 11 p.m.') ধস নেমেছিল, দিনের বেলায় নয় -> বিবৃতিটি মিথ্যা (F)।",
            "F (False)\nSupporting Statement: \"Around 11 p.m. a landslide occurred at NH-10, near Birik-Dara, that connects Siliguri with Sikkim and Kalimpong.\"",
            85, "High Priority",
            stepsBn=["'11 p.m.' মানে রাত্রি ১১টা (night time), তাই 'in day time' বিবৃতিটি False (F)।"],
            stepsEn=["'Around 11 p.m.' is late night, directly contradicting 'in day time' -> False (F)."],
        ),
        make_q(
            Y, "3c-i", "3C(i)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: What was the effect of torrential rain in three districts of North Bengal? (উত্তরবঙ্গের তিনটি জেলায় প্রবল বৃষ্টির কী প্রভাব পড়েছিল?)",
            "Answer the following question: What was the effect of torrential rain in three districts of North Bengal?",
            "ইংরেজি উত্তর: The torrential rain in Darjeeling, Kalimpong, and Jalpaiguri districts of North Bengal triggered landslides, causing damages to roads and bridges and halting or disrupting traffic in many places.\n\nবাংলা ব্যাখ্যা: উত্তরবঙ্গের দার্জিলিং, কালিম্পং ও জলপাইগুড়ি জেলায় প্রবল বৃষ্টিতে ভূমিধস নেমে রাস্তাঘাট ও সেতুর ক্ষতি হয় এবং বহু স্থানে যান চলাচল স্তব্ধ বা ব্যাহত হয়।",
            "The torrential rain in Darjeeling, Kalimpong, and Jalpaiguri districts triggered landslides, causing damages to roads and bridges and halting or disrupting traffic in many places.",
            84, "High Priority",
            stepsBn=["প্রথম অনুচ্ছেদের দ্বিতীয় বাক্য থেকে তিনটি প্রভাবই (landslides, damages to roads and bridges, halting/disrupting traffic) উল্লেখ করো।"],
            stepsEn=["Mention all effects from sentence 2: triggered landslides, damaged roads and bridges, and halted or disrupted traffic."],
        ),
        make_q(
            Y, "3c-ii", "3C(ii)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: What does NDRF stand for? How did it respond to the disaster in North Bengal and Sikkim? (NDRF-এর পুরো নাম কী? উত্তরবঙ্গ ও সিকিমের বিপর্যয়ে তারা কী পদক্ষেপ নিয়েছিল?)",
            "Answer the following question: What does NDRF stand for? How did it respond to the disaster in North Bengal and Sikkim?",
            "ইংরেজি উত্তর: NDRF stands for the National Disaster Response Force. It responded to the disaster by deploying four teams for relief and rescue operations across North Bengal and Sikkim — three teams to work in North Bengal and the remaining one to stay put in Sikkim for relief work.\n\nবাংলা ব্যাখ্যা: NDRF-এর পূর্ণরূপ National Disaster Response Force। বিপর্যয় মোকাবিলায় তারা উত্তরবঙ্গ ও সিকিম জুড়ে ত্রাণ ও উদ্ধারকাজের জন্য মোট চারটি দল মোতায়েন করে—যার মধ্যে তিনটি উত্তরবঙ্গে এবং বাকি একটি সিকিমে কাজ করবে।",
            "NDRF stands for the National Disaster Response Force. It responded by deploying four teams for relief and rescue operations — three teams to work in North Bengal and the remaining one to stay put in Sikkim for relief work.",
            87, "High Priority",
            stepsBn=[
                "অংশ ১ (১ নম্বর): পূর্ণরূপ 'National Disaster Response Force' নির্ভুল বানানে লেখো।",
                "অংশ ২ (১ নম্বর): ৪টি দল মোতায়েন (৩টি উত্তরবঙ্গে + ১টি সিকিমে) স্পষ্টভাবে উল্লেখ করো।"
            ],
            stepsEn=[
                "Part 1 (1 mark): Expand NDRF accurately as 'National Disaster Response Force'.",
                "Part 2 (1 mark): Detail the deployment of four teams (three in North Bengal, one in Sikkim)."
            ],
        ),
        make_q(
            Y, "3c-iii", "3C(iii)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: How did Kalimpong Police and Civil Defence volunteers try to help stranded tourists? (কালিম্পং পুলিশ ও সিভিল ডিফেন্স স্বেচ্ছাসেবকেরা আটকে পড়া পর্যটকদের কীভাবে সাহায্য করার চেষ্টা করেছিল?)",
            "Answer the following question: How did Kalimpong Police and Civil Defence volunteers try to help stranded tourists?",
            "ইংরেজি উত্তর: Kalimpong Police deployed personnel at all important points to hand out water and snacks to stranded tourists, while Civil Defence volunteers provided tea and eatables to visitors stuck on the Lava-Algarah road.\n\nবাংলা ব্যাখ্যা: কালিম্পং পুলিশ সমস্ত গুরুত্বপূর্ণ স্থানে কর্মী মোতায়েন করে আটকে পড়া পর্যটকদের জল ও হালকা খাবার বিতরণ করেছিল, আর সিভিল ডিফেন্স স্বেচ্ছাসেবকেরা লাভা-আলগাড়া রাস্তায় আটকে পড়া দর্শনার্থীদের চা ও খাবার জুগিয়েছিলেন।",
            "Kalimpong Police deployed personnel at all important points to hand out water and snacks to stranded tourists, while Civil Defence volunteers provided tea and eatables to visitors stuck on the Lava-Algarah road.",
            85, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদের শেষ দুটি বাক্য থেকে কালিম্পং পুলিশ (water and snacks) এবং সিভিল ডিফেন্স স্বেচ্ছাসেবকদের (tea and eatables) ভূমিকা আলাদা করে লেখো।"],
            stepsEn=["Cover both agencies clearly: Kalimpong Police (water and snacks at key points) and Civil Defence volunteers (tea and eatables on Lava-Algarah road)."],
        ),
        make_q(
            Y, "3c-iv", "3C(iv)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: Why does the weather office predict enhanced rainfall activity to continue for a few more days? (আবহাওয়া দপ্তর কেন আরও কয়েক দিন ভারী বৃষ্টিপাত অব্যাহত থাকার পূর্বাভাস দিয়েছে?)",
            "Answer the following question: Why does the weather office predict enhanced rainfall activity to continue for a few more days?",
            "ইংরেজি উত্তর: The weather office predicts enhanced rainfall activity to continue in North Bengal over the next few days because the low-pressure system over Bihar and its neighbourhood has developed into a cyclonic circulation.\n\nবাংলা ব্যাখ্যা: বিহার ও তার পার্শ্ববর্তী অঞ্চলের নিম্নচাপটি ঘূর্ণাবর্তে (cyclonic circulation) পরিণত হওয়ায় আবহাওয়া দপ্তর আরও কয়েক দিন উত্তরবঙ্গে বৃষ্টিপাত বৃদ্ধির পূর্বাভাস দিয়েছে।",
            "The weather office predicts enhanced rainfall activity to continue in North Bengal for the next few days because the low-pressure system over Bihar and its neighbourhood has developed into a cyclonic circulation.",
            86, "High Priority",
            stepsBn=["শেষ বাক্যের সম্পূর্ণ কারণটি—'the low pressure system over Bihar and its neighbourhood has developed into a cyclonic circulation'—অবশ্যই পুরোপুরি উল্লেখ করো।"],
            stepsEn=["Include the full meteorological cause from the closing sentence: the low-pressure system over Bihar and its neighbourhood developing into a cyclonic circulation."],
        ),

        # ================= SECTION B: GRAMMAR & VOCABULARY (20 Marks) =================
        make_q(
            Y, "4", "4", "B", 3, "grammar",
            "ব্যাকরণ — ক্রিয়ার সঠিক রূপ (Tense / Verb Forms)", "Grammar — Proper Forms of Verbs",
            "বন্ধনীর বিকল্পগুলি থেকে সঠিক ক্রিয়াপদ বেছে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nWhen I entered the house something __________ (smelling/smells/smelt) awful. Someone __________ (had been cooking/has cooked/was cooking) and __________ (burn/burnt/has burnt) the meal.",
            "Write the correct alternatives to fill in the blanks (1×3 = 3):\nWhen I entered the house something __________ (smelling/smells/smelt) awful. Someone __________ (had been cooking/has cooked/was cooking) and __________ (burn/burnt/has burnt) the meal.",
            "সঠিক উত্তর: (1) smelt, (2) had been cooking, (3) burnt\n\nসম্পূর্ণ অনুচ্ছেদ: When I entered the house something **smelt** awful. Someone **had been cooking** and **burnt** the meal.",
            "(1) smelt, (2) had been cooking, (3) burnt\n\nCompleted passage: When I entered the house something smelt awful. Someone had been cooking and burnt the meal.",
            93, "Must-Do Board Classic",
            stepsBn=[
                "প্রথম শূন্যস্থান — 'smelt': 'When I entered' (Simple Past)-এর সাথে সামঞ্জস্য রেখে মূল ক্রিয়াটিও Simple Past ('smelt') হবে।",
                "দ্বিতীয় শূন্যস্থান — 'had been cooking': আমি ঘরে ঢোকার আগে থেকেই কেউ রান্না করছিল যার ফল (পোড়া গন্ধ) তখনও ছিল—তাই Past Perfect Continuous ('had been cooking') বসে।",
                "তৃতীয় শূন্যস্থান — 'burnt': অতীতের সমাপ্ত কাজ হিসেবে 'burnt' ('and had burnt' বা Simple Past 'burnt') সঠিক।"
            ],
            stepsEn=[
                "Blank 1 — 'smelt': Simple Past matching 'entered'.",
                "Blank 2 — 'had been cooking': Past Perfect Continuous expresses an action continuing up to a past moment with a visible/smellable result.",
                "Blank 3 — 'burnt': Past form/participle matching the past narrative ('had ... burnt' / 'burnt')."
            ],
            repeatedYears=[2017, 2019, 2022, 2023],
        ),
        make_q(
            Y, "5a", "5A", "B", 3, "grammar",
            "ব্যাকরণ — Articles ও Prepositions", "Grammar — Articles and Prepositions",
            "উপযুক্ত Article ও Preposition বসিয়ে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nMy neighbourhood is __________ very interesting place. My house is located __________ an area which has many stores and offices. The biggest store is only five minutes' walk __________ my house.",
            "Fill in the blanks with appropriate articles and prepositions (1×3 = 3):\nMy neighbourhood is __________ very interesting place. My house is located __________ an area which has many stores and offices. The biggest store is only five minutes' walk __________ my house.",
            "সঠিক উত্তর: (1) a, (2) in, (3) from\n\nসম্পূর্ণ অনুচ্ছেদ: My neighbourhood is **a** very interesting place. My house is located **in** an area which has many stores and offices. The biggest store is only five minutes' walk **from** my house.",
            "(1) a, (2) in, (3) from\n\nCompleted passage: My neighbourhood is a very interesting place. My house is located in an area which has many stores and offices. The biggest store is only five minutes' walk from my house.",
            91, "Must-Do Board Classic",
            stepsBn=[
                "প্রথম শূন্যস্থান — 'a': ব্যঞ্জনধ্বনিযুক্ত 'very interesting place'-এর আগে Indefinite Article 'a' বসে।",
                "দ্বিতীয় শূন্যস্থান — 'in': কোনো এলাকার মধ্যে অবস্থান বোঝাতে 'located in an area' বসে।",
                "তৃতীয় শূন্যস্থান — 'from': কোনো স্থান থেকে দূরত্ব বোঝাতে 'walk from my house' বসে।"
            ],
            stepsEn=[
                "Blank 1 — 'a': Indefinite article before consonant-initial 'very'.",
                "Blank 2 — 'in': 'Located in an area'.",
                "Blank 3 — 'from': Distance measured 'from my house'."
            ],
            repeatedYears=[2017, 2018, 2019, 2020, 2022],
        ),
        make_q(
            Y, "5b-i", "5B(i)", "B", 1, "grammar",
            "ব্যাকরণ — Voice Change (বাচ্য পরিবর্তন)", "Grammar — Voice Change",
            "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nThe poor man carried a heavy load. (Change the voice / বাচ্য পরিবর্তন করো)",
            "Rewrite the following sentence according to the instruction given in brackets:\nThe poor man carried a heavy load. (Change the voice)",
            "ইংরেজি উত্তর: A heavy load was carried by the poor man.\n\nবাংলা ব্যাখ্যা: Simple Past Active ('carried') -> Passive: Object ('A heavy load') + was + V3 ('carried') + by + Subject ('the poor man')।",
            "A heavy load was carried by the poor man.",
            91, "Must-Do Board Classic",
            stepsBn=[
                "Object = 'a heavy load' (একবচন), Verb = 'carried' (Simple Past)।",
                "Passive রূপ: 'A heavy load was carried by the poor man.'"
            ],
            stepsEn=["Apply Simple Past Passive: 'A heavy load was carried by the poor man.'"],
            repeatedYears=[2017, 2018, 2019, 2020, 2022, 2023],
        ),
        make_q(
            Y, "5b-ii", "5B(ii)", "B", 1, "grammar",
            "ব্যাকরণ — Narration Change (উক্তি পরিবর্তন)", "Grammar — Narration Change",
            "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\n\"What has he done, Father?\" said Swami. (Change into indirect speech / পরোক্ষ উক্তিতে পরিবর্তন করো)",
            "Rewrite the following sentence according to the instruction given in brackets:\n\"What has he done, Father?\" said Swami. (Change into indirect speech)",
            "ইংরেজি উত্তর: Swami asked his father what he had done. (অথবা: Swami asked Father what he had done.)\n\nবাংলা ব্যাখ্যা: পাঠ্যবইয়ের ('Father's Help') বাক্য! সম্বোধন পদ 'Father' বাইরে 'asked'-এর object হবে, Wh-word 'what' Linker থাকবে এবং Present Perfect ('has he done') বদলে Assertive Past Perfect ('he had done.') হবে।",
            "Swami asked his father what he had done. (Also acceptable: Swami asked Father what he had done.)",
            95, "Must-Do Board Classic",
            stepsBn=[
                "Reporting verb: 'said Swami' -> 'Swami asked his father' (ভেতরের 'Father' বাইরে object হলো)।",
                "Linker: 'what'; Tense: 'has he done' (Present Perfect) -> 'he had done' (Past Perfect, Assertive ক্রম) এবং শেষে পূর্ণচ্ছেদ (.)।"
            ],
            stepsEn=[
                "Move vocative 'Father' outside as object of 'asked', keep 'what', shift Present Perfect 'has done' to Past Perfect 'had done' in statement order, and end with a full stop."
            ],
            repeatedYears=[2017, 2018, 2019, 2020, 2022, 2023],
        ),
        make_q(
            Y, "5b-iii", "5B(iii)", "B", 1, "grammar",
            "ব্যাকরণ — বাক্য রূপান্তর (Too...to -> So...that)", "Grammar — Transformation ('too...to' to 'so...that')",
            "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nThe people were too stunned to speak in the beginning. (Rewrite the sentence using \"so ... that\" / \"so ... that\" ব্যবহার করে পুনরায় লেখো)",
            "Rewrite the following sentence according to the instruction given in brackets:\nThe people were too stunned to speak in the beginning. (Rewrite the sentence using \"so ... that\")",
            "ইংরেজি উত্তর: The people were so stunned that they could not speak in the beginning.\n\nবাংলা ব্যাখ্যা: 'too + Adjective + to + Verb'-কে 'so + Adjective + that + Subject + could not (Past Tense হওয়ায়) + Verb'-এ রূপান্তরিত করা হয়েছে।",
            "The people were so stunned that they could not speak in the beginning.",
            95, "Must-Do Board Classic",
            stepsBn=[
                "'too' -> 'so' ('so stunned'); 'to' -> 'that + they (The people-এর সর্বনাম) + could not' (মূল verb 'were' Past Tense হওয়ায় 'cannot' নয়, 'could not' বসবে!)।",
                "সম্পূর্ণ উত্তর: 'The people were so stunned that they could not speak in the beginning.'"
            ],
            stepsEn=[
                "Replace 'too ... to' with 'so ... that + pronoun + could not' (using 'could not' to match Past Tense 'were')."
            ],
            examinerTipBn="মূল বাক্যে 'were' (Past Tense) আছে—তাই অবশ্যই 'could not speak' লিখবে, ভুলেও 'cannot speak' লিখবে না!",
            examinerTipEn="Match tense strictly: 'were' (past) requires 'could not', never 'cannot'.",
            repeatedYears=[2022, 2024],
        ),
        make_q(
            Y, "5c-i", "5C(i)", "B", 1, "grammar",
            "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
            "প্রদত্ত তালিকা [take after, carry out, carry on, call off] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দটির পরিবর্তে বসাও:\nHe **continued** as if nothing had happened.",
            "Choose the correct phrasal verb from the list [take after, carry out, carry on, call off] to replace the underlined/bold word (changing form where necessary):\nHe **continued** as if nothing had happened.",
            "সঠিক উত্তর: carried on\n\nবাংলা ব্যাখ্যা: 'carry on' অর্থ চালিয়ে যাওয়া (continue)। 'continued' Simple Past Tense-এ থাকায় উত্তর হবে 'carried on' ('carry out' অর্থ আদেশ পালন করা—অতিরিক্ত)।",
            "carried on",
            92, "Must-Do Board Classic",
            stepsBn=[
                "অর্থ মেলানো: carry on = চালিয়ে যাওয়া (continue); carry out = পালন করা (obey/execute — অতিরিক্ত)।",
                "Tense মেলানো: 'continued' (V2) -> 'carried on'।"
            ],
            stepsEn=["'Carry on' = 'continue'; match Simple Past tense -> 'carried on'."],
            repeatedYears=[2022],
        ),
        make_q(
            Y, "5c-ii", "5C(ii)", "B", 1, "grammar",
            "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
            "প্রদত্ত তালিকা [take after, carry out, carry on, call off] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দটির পরিবর্তে বসাও:\nShe **resembles** her mother.",
            "Choose the correct phrasal verb from the list [take after, carry out, carry on, call off] to replace the underlined/bold word (changing form where necessary):\nShe **resembles** her mother.",
            "সঠিক উত্তর: takes after\n\nবাংলা ব্যাখ্যা: 'take after' অর্থ দেখতে বা স্বভাবে কারও মতো হওয়া (resemble)। কর্তা 'She' (3rd person singular) ও 'resembles' (-s যুক্ত Simple Present) হওয়ায় উত্তর হবে 'takes after'।",
            "takes after",
            93, "Must-Do Board Classic",
            stepsBn=[
                "অর্থ মেলানো: take after = দেখতে একই রকম হওয়া (resemble)।",
                "রূপ মেলানো: 'resembles' (V1 + s) -> 'takes after'।"
            ],
            stepsEn=["'Take after' = 'resemble'; add '-s' for third-person singular 'She' -> 'takes after'."],
            examinerTipBn="'resembles'-এর শেষে '-s' আছে, তাই 'takes after'-এ '-s' বসাতে ভুললে নম্বর কাটা যাবে!",
            examinerTipEn="Always preserve third-person singular '-s': 'resembles' -> 'takes after'.",
            repeatedYears=[2022],
        ),
        make_q(
            Y, "5c-iii", "5C(iii)", "B", 1, "grammar",
            "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
            "প্রদত্ত তালিকা [take after, carry out, carry on, call off] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দটির পরিবর্তে বসাও:\nHave the factory workers **withdrawn** the strike?",
            "Choose the correct phrasal verb from the list [take after, carry out, carry on, call off] to replace the underlined/bold word (changing form where necessary):\nHave the factory workers **withdrawn** the strike?",
            "সঠিক উত্তর: called off\n\nবাংলা ব্যাখ্যা: 'call off' অর্থ প্রত্যাহার করা বা বাতিল করা (withdraw / cancel)। 'Have ... withdrawn' (Present Perfect -> V3) থাকায় উত্তর হবে 'called off'।",
            "called off",
            92, "Must-Do Board Classic",
            stepsBn=[
                "অর্থ মেলানো: call off = ধর্মঘট/অনুষ্ঠান প্রত্যাহার বা বাতিল করা (withdraw/cancel)।",
                "রূপ মেলানো: 'Have + V3 (withdrawn)' -> 'called off'।"
            ],
            stepsEn=["'Call off' = 'withdraw/cancel'; use Past Participle after 'Have' -> 'called off'."],
            repeatedYears=[2022],
        ),
        make_q(
            Y, "6-i", "6(i)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(i) save (উদ্ধার করা / বাঁচানো)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(i) save",
            "সঠিক উত্তর: rescue (উদ্ধার করা) — দ্বিতীয় অনুচ্ছেদ: 'for relief and rescue operation'।",
            "rescue",
            85, "High Priority",
            stepsBn=["৩ নম্বর অনুচ্ছেদের দ্বিতীয় অনুচ্ছেদে 'rescue' শব্দটি আছে, যার অর্থ বিপদ থেকে বাঁচানো বা উদ্ধার করা (save)।"],
            stepsEn=["Paragraph 2 of Q3 contains 'rescue', directly matching 'save'."],
        ),
        make_q(
            Y, "6-ii", "6(ii)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(ii) continuous (অবিরাম / একটানা)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(ii) continuous",
            "সঠিক উত্তর: incessant (অবিরাম / বিরামহীন) — চতুর্থ অনুচ্ছেদ: 'Pounded by incessant rainfall for 36 hours'।",
            "incessant",
            88, "High Priority",
            stepsBn=["চতুর্থ অনুচ্ছেদের প্রথম বাক্যে আছে 'incessant rainfall' — 'incessant' অর্থ বিরামহীন বা continuous।"],
            stepsEn=["Paragraph 4 uses 'incessant' ('incessant rainfall'), matching 'continuous'."],
        ),
        make_q(
            Y, "6-iii", "6(iii)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iii) used effectively (কার্যকরভাবে কাজে লাগানো বা মোতায়েন করা হয়েছে এমন)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iii) used effectively",
            "সঠিক উত্তর: deployed (মোতায়েনকৃত / কার্যকরভাবে নিযুক্ত) — দ্বিতীয় ও তৃতীয় অনুচ্ছেদ: 'NDRF deployed four teams' এবং 'Kalimpong Police deployed personnel'।",
            "deployed",
            89, "High Priority",
            stepsBn=["দ্বিতীয় ও তৃতীয় অনুচ্ছেদে 'deployed' শব্দটি আছে, যার অভিধানগত অর্থ কোনো বাহিনী বা সম্পদ কার্যকরভাবে নিযুক্ত করা ('used effectively')।"],
            stepsEn=["Paragraphs 2 and 3 use 'deployed', matching 'used effectively' (brought into effective action)."],
        ),
        make_q(
            Y, "6-iv", "6(iv)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iv) money or food given to those in need (বিপন্ন মানুষদের প্রদত্ত অর্থ বা খাদ্য সহায়তা)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iv) money or food given to those in need",
            "সঠিক উত্তর: relief (ত্রাণ / সাহায্য) — দ্বিতীয় অনুচ্ছেদ: 'for relief and rescue operation' / 'for relief work'।",
            "relief",
            86, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদে দু-বার 'relief' শব্দটি রয়েছে, যার অর্থ দুর্গত মানুষদের জন্য খাদ্য, অর্থ বা আশ্রয় সহায়তা (ত্রাণ)।"],
            stepsEn=["Paragraph 2 uses 'relief' ('relief work'), matching 'money or food given to those in need'."],
        ),

        # ================= SECTION C: WRITING SKILLS (30 Marks) =================
        make_q(
            Y, "7", "7", "C", 10, "writing",
            "লিখন দক্ষতা — বিজ্ঞপ্তি লিখন (Notice Writing)", "Writing Skills — Notice Writing",
            "মনে করো তুমি তোমার বিদ্যালয় পত্রিকার ছাত্র-সম্পাদক (Student Editor)। পত্রিকার পরবর্তী সংখ্যার জন্য ছাত্রছাত্রীদের কাছ থেকে লেখা ও ছবি আহ্বান করে একটি নোটিশ (১০০ শব্দের মধ্যে) লেখো:\n[Types of contribution (article, story, poem, drawings) — length of the writing and page to be used for submission — last date of submission and whom to submit]",
            "Suppose you are the student editor of your school magazine. Write a notice (within 100 words) inviting contributions from students for the next issue of the magazine. You may use the following points:\n[Types of contribution (article, story, poem, drawings) — length of the writing and page to be used for submission — last date of submission and whom to submit]",
            "বাংলা নির্দেশিকা ও কাঠামো (WBBSE Notice Format):\n• উপরে মাঝখানে বড় অক্ষরে বিদ্যালয়ের নাম, নিচে 'NOTICE', বামদিকে Ref. No. এবং ডানদিকে Date।\n• শিরোনাম: Contributions for the School Magazine।\n• মূল অংশে প্রদত্ত সব কটি সংকেত যুক্ত করো: লেখার ধরন (articles, short stories, poems, drawings), শব্দসীমা (যেমন prose 300 words, poem 20 lines), একপিঠে লেখা A4/foolscap পাতা, জমার শেষ তারিখ এবং কার কাছে জমা দিতে হবে (Student Editor / Teacher-in-Charge)।\n• নিচে ডানদিকে Student Editor-এর স্বাক্ষর এবং বামদিকে Headmaster-এর Countersignature।\n\nআদর্শ ইংরেজি উত্তর (Model Notice):\nXYZ HIGH SCHOOL\nNOTICE\n\nRef. No.: SM/2022/08                                        Date: 10th March, 2022\n\nContributions for the School Magazine\n\nAll students of Classes V to XII are hereby informed that the next annual issue of our school magazine, 'Unmesh', will be published shortly after the summer vacation. Original and unpublished contributions in English or Bengali are invited in the form of articles, short stories, poems, and neat drawings.\n\nProse pieces should not exceed 300 words and poems should be within 24 lines. All entries must be written neatly on one side of A4-size white sheets mentioning the student's full name, class, section, and roll number. Willing students are requested to submit their works to the undersigned or to the Teacher-in-Charge of the Magazine Committee on or before 25th March, 2022.\n\nCountersigned by                                                Sd/-\nHeadmaster                                                       Arkaprava Ghosh\nXYZ High School                                                  Student Editor\n                                                                 Magazine Committee",
            "XYZ HIGH SCHOOL\nNOTICE\n\nRef. No.: SM/2022/08                                        Date: 10th March, 2022\n\nContributions for the School Magazine\n\nAll students of Classes V to XII are hereby informed that the next annual issue of our school magazine, 'Unmesh', will be published shortly after the summer vacation. Original and unpublished contributions in English or Bengali are invited in the form of articles, short stories, poems, and neat drawings.\n\nProse pieces should not exceed 300 words and poems should be within 24 lines. All entries must be written neatly on one side of A4-size white sheets mentioning the student's full name, class, section, and roll number. Willing students are requested to submit their works to the undersigned or to the Teacher-in-Charge of the Magazine Committee on or before 25th March, 2022.\n\nCountersigned by                                                Sd/-\nHeadmaster                                                       Arkaprava Ghosh\nXYZ High School                                                  Student Editor\n                                                                 Magazine Committee",
            95, "Must-Do Board Classic",
            stepsBn=[
                "বিদ্যালয়ের নাম, 'NOTICE', Ref. No., Date এবং Heading দিয়ে শুরু করো।",
                "লেখার ধরন (article, story, poem, drawings), শব্দসীমা, কাগজের ধরন (one side of A4/foolscap sheet), জমার শেষ তারিখ ও প্রাপকের পদবি স্পষ্টভাবে লেখো।",
                "ডানদিকে Student Editor ও বামদিকে Headmaster-এর Countersignature দিয়ে সমাপ্ত করো।"
            ],
            stepsEn=[
                "Include full WBBSE Notice format (School Name, NOTICE, Ref. No., Date, Heading, Student Editor signature, and Headmaster's countersignature).",
                "Cover all hints: contribution types, word limit, one-side A4/foolscap sheet rule, last date, and recipient."
            ],
            examinerTipBn="স্কুল ম্যাগাজিনের নোটিশে 'written on one side of A4/foolscap sheets' (কাগজের একপিঠে লেখা) ও জমার শেষ তারিখ উল্লেখ করলে পরীক্ষকেরা খুব সন্তুষ্ট হন!",
            examinerTipEn="Always specify 'written neatly on one side of A4/foolscap sheets' and ensure the submission deadline comes after the Notice date.",
            repeatedYears=[2019, 2022, 2024, 2026],
        ),
        make_q(
            Y, "8", "8", "C", 10, "writing",
            "লিখন দক্ষতা — গল্প লিখন (Story Writing)", "Writing Skills — Story Writing",
            "নিচের সংকেতগুলি ব্যবহার করে একটি গল্প (১০০ শব্দের মধ্যে) লেখো এবং একটি উপযুক্ত শিরোনাম দাও:\n[The hare laughs at the slow-moving tortoise — tortoise invites the hare for a race — agrees — the hare runs very fast — the tortoise falls behind — confident hare takes a nap — tortoise continues in his own speed — reaches winning post before the hare — the hare loses]",
            "Write a story (within 100 words) using the following hints. Give a title to the story:\n[The hare laughs at the slow-moving tortoise — tortoise invites the hare for a race — agrees — the hare runs very fast — the tortoise falls behind — confident hare takes a nap — tortoise continues in his own speed — reaches winning post before the hare — the hare loses]",
            "বাংলা নির্দেশিকা ও কাঠামো:\n• শিরোনাম (Title): Slow and Steady Wins the Race (অথবা The Hare and the Tortoise)।\n• কাল (Tense): গল্পটি সম্পূর্ণ Past Tense-এ লেখো এবং সামান্য সংলাপ যোগ করলে আরও আকর্ষণীয় হয়।\n• শেষে এক লাইনে Moral যোগ করতে ভুলবে না।\n\nআদর্শ ইংরেজি উত্তর (Model Story):\nSlow and Steady Wins the Race\n\nOnce there lived a proud hare and a gentle tortoise in a forest. One day, the hare mocked the slow-moving tortoise and boasted of his own swiftness. Hurt by his arrogance, the tortoise calmly challenged the hare to a race, and the amused hare readily agreed.\n\nAs soon as the race began, the hare sprinted swiftly and left the tortoise far behind. Overconfident of an easy victory, the hare decided to take a short nap under a shady tree and soon fell fast asleep. Meanwhile, the determined tortoise kept moving steadily at his own pace without stopping. When the hare finally woke up and dashed toward the finish line, the tortoise had already reached the winning post before him. Thus, the boastful hare lost the race in shame.\n\nMoral: Slow and steady wins the race.",
            "Slow and Steady Wins the Race\n\nOnce there lived a proud hare and a gentle tortoise in a forest. One day, the hare mocked the slow-moving tortoise and boasted of his own swiftness. Hurt by his arrogance, the tortoise calmly challenged the hare to a race, and the amused hare readily agreed.\n\nAs soon as the race began, the hare sprinted swiftly and left the tortoise far behind. Overconfident of an easy victory, the hare decided to take a short nap under a shady tree and soon fell fast asleep. Meanwhile, the determined tortoise kept moving steadily at his own pace without stopping. When the hare finally woke up and dashed toward the finish line, the tortoise had already reached the winning post before him. Thus, the boastful hare lost the race in shame.\n\nMoral: Slow and steady wins the race.",
            93, "Must-Do Board Classic",
            stepsBn=[
                "উপযুক্ত শিরোনাম দিয়ে অহংকারী খরগোশ ও ধীরগতির কচ্ছপের পরিচয় দাও।",
                "দৌড়ের চ্যালেঞ্জ, খরগোশের দ্রুত ছুটে এগিয়ে যাওয়া ও অতিরিক্ত আত্মবিশ্বাসে ঘুমিয়ে পড়া বর্ণনা করো।",
                "কচ্ছপের অবিরাম অগ্রগতি, বিজয়রেখায় আগে পৌঁছানো, খরগোশের পরাজয় এবং শেষে নীতিবাক্য (Moral) লেখো।"
            ],
            stepsEn=[
                "Provide a fitting title, write cleanly in Past Tense covering every single hint, and conclude with a memorable moral."
            ],
            examinerTipBn="বানান সতর্কতা: 'hare' (খরগোশ — h-a-r-e), ভুলেও 'hair' বা 'here' লিখবে না! আর 'lose' (হারা — একটি 'o'), 'loose' নয়!",
            examinerTipEn="Watch spelling traps: 'hare' (not 'hair'/'here') and 'lost/loses' (not 'looses').",
            repeatedYears=[2017, 2019, 2022, 2026],
        ),
        make_q(
            Y, "9", "9", "C", 10, "writing",
            "লিখন দক্ষতা — ব্যক্তিগত পত্র (Informal Letter — Covid Safety)", "Writing Skills — Informal Letter to a Friend",
            "তোমার বন্ধুকে কোভিড বিধি কঠোরভাবে মেনে চলার পরামর্শ দিয়ে একটি চিঠি (১০০ শব্দের মধ্যে) লেখো। কোভিড প্রতিরোধে মাস্ক পরা, স্যানিটাইজার ব্যবহার, বারবার হাত ধোয়া এবং শারীরিক দূরত্ব বজায় রাখার কথা উল্লেখ করো।",
            "Write a letter (within 100 words) to your friend advising him or her to maintain Covid rules strictly. Mention wearing of mask, use of sanitizer, frequent handwash, maintaining physical distance as precautions against Covid.",
            "বাংলা নির্দেশিকা ও কাঠামো:\n• ডানদিকে উপরে নিজের ঠিকানা ও তারিখ, বামদিকে 'My dear ...,'।\n• প্রদত্ত চারটি সতর্কতাই স্পষ্টভাবে উল্লেখ করো: (১) wearing of mask, (২) use of sanitizer, (৩) frequent handwash with soap and water, (৪) maintaining physical distance।\n• শেষে 'Yours ever,' + প্রথম নাম এবং খামের বক্সে বন্ধুর ঠিকানা।\n\nআদর্শ ইংরেজি উত্তর (Model Informal Letter):\n45, Station Road\nBarasat, North 24 Parganas – 700124\n14th March, 2022\n\nMy dear Debashis,\n\nI hope you and everyone at home are safe and healthy. Although normal life is gradually returning, the threat of Covid-19 has not completely vanished. Therefore, I am writing to urge you to follow all Covid safety rules strictly.\n\nAlways wear a clean, well-fitting mask whenever you step outside or visit crowded places. Carry an alcohol-based hand sanitizer and use it regularly after touching public surfaces. Wash your hands frequently with soap and water for at least twenty seconds, especially before meals. Most importantly, maintain proper physical distance from others and avoid unnecessary gatherings. Remember, prevention is always better than cure.\n\nTake good care of yourself and convey my regards to your parents.\n\nYours ever,\nSoham\n\n[Stamp / Envelope]\nDebashis Roy\nC/o Sri Tapan Roy\n18, College Street\nKolkata – 700073",
            "45, Station Road\nBarasat, North 24 Parganas – 700124\n14th March, 2022\n\nMy dear Debashis,\n\nI hope you and everyone at home are safe and healthy. Although normal life is gradually returning, the threat of Covid-19 has not completely vanished. Therefore, I am writing to urge you to follow all Covid safety rules strictly.\n\nAlways wear a clean, well-fitting mask whenever you step outside or visit crowded places. Carry an alcohol-based hand sanitizer and use it regularly after touching public surfaces. Wash your hands frequently with soap and water for at least twenty seconds, especially before meals. Most importantly, maintain proper physical distance from others and avoid unnecessary gatherings. Remember, prevention is always better than cure.\n\nTake good care of yourself and convey my regards to your parents.\n\nYours ever,\nSoham\n\n[Stamp / Envelope]\nDebashis Roy\nC/o Sri Tapan Roy\n18, College Street\nKolkata – 700073",
            91, "Must-Do Board Classic",
            stepsBn=[
                "প্রেরকের ঠিকানা ও তারিখ এবং 'My dear ...,' দিয়ে ব্যক্তিগত চিঠির শুরু করো।",
                "চারটি মূল স্বাস্থ্যবিধি—মাস্ক পরা, স্যানিটাইজার ব্যবহার, সাবান দিয়ে বারবার হাত ধোয়া এবং শারীরিক দূরত্ব বজায় রাখা—সাবলীল অনুচ্ছেদে সাজিয়ে লেখো।",
                "'Yours ever,' + প্রথম নাম এবং খামের বক্সে বন্ধুর সম্পূর্ণ ঠিকানা দিয়ে শেষ করো।"
            ],
            stepsEn=[
                "Follow standard informal letter layout with top-right sender address & date and bottom-left envelope box.",
                "Weave all four precautions—mask, sanitizer, frequent handwashing, and physical distancing—naturally into prose rather than raw bullet points."
            ],
            examinerTipBn="ব্যক্তিগত চিঠিতে বুলেট পয়েন্ট ('i, ii, iii') না দিয়ে সাবলীল গদ্য-অনুচ্ছেদে (prose paragraphs) পরামর্শগুলি লিখলে অনেক বেশি নম্বর পাওয়া যায়!",
            examinerTipEn="Write advice smoothly in connected prose paragraphs rather than numbered bullet points in an informal letter.",
            repeatedYears=[2017, 2020, 2022, 2024, 2026],
        ),
    ]
    return make_paper(Y, qs)
