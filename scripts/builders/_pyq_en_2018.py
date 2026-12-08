# -*- coding: utf-8 -*-
"""WBBSE Madhyamik 2018 — English (Second Language) complete verified paper."""

from _pyq_english_common import make_paper, make_q

SEEN_PROSE_2018 = """1. Read the passage carefully and answer the questions that follow:
[From 'The Passing Away of Bapu' (Unit 2) — Nayantara Sehgal]

It is the last time we shall be walking with Bapu.

It was an agonizing walk. Thousands silently watched the procession. Bapu lay on an open truck covered with flowers. Thousands of people wept, trying to touch Bapu's feet. It was impossible to move in the thick crowd.

As I moved forward slowly I understood I was not merely in the midst of grieving people. This was even more than the funeral procession of India's beloved leader. I was among people for whom walking with Bapu had a special meaning. We had walked with Bapu over the rough and smooth of India's recent history. We could not now accept the fact that the man who had led us over many difficult paths, was never going to walk with us again. Bapu's slight figure had walked, staff in hand, over a large part of India. To walk is to make slow progress. It is to think with clarity and closely look at all that is around you, from small insects to the horizon in the distance. Moreover, to walk was often the only way open to the average Indian. It required no vehicle except his own body and cost him nothing but his energy."""

SEEN_POEM_2018 = """2. Read the poem and answer the questions that follow:
[From 'Sea Fever' (Stanzas 2 & 3) — John Masefield]

I must go down to the seas again, for the call of the running tide
Is a wild call and a clear call that may not be denied;
And all I ask is a windy day with the white clouds flying,
And the flung spray and the blown spume, and the sea-gulls crying.

I must go down to the seas again, to the vagrant gypsy life,
To the gull's way and the whale's way where the wind's like a whetted knife;
And all I ask is a merry yarn from a laughing fellow-rover,
And quiet sleep and a sweet dream when the long trick's over."""

UNSEEN_2018 = """3. Read the following passage and answer the questions that follow:

For the second year in a row, tiger population in the Indian Sundarbans has shown an increase. This year, a camera-trap exercise has captured at least six more tigers in the mangroves.

According to a forester associated with the exercise, 87 unique frames were captured by the camera-traps in the mangroves, including the tiger reserve area and the South 24 Parganas forest division. The count was 81 last year. The latest exercise was conducted between December 2016 and June 2017.

The mangroves is home to at least 87 tigers, with the possibility of more big cats being present, said the forester. He further added, "It's not possible to photograph all the tigers in a forest."

While the average figure is yet to be analysed, officials expect the number to be around 90 this time, compared to last year's 81. "The trend is positive, but we are still in the process of analysing the final figure that will also be checked by the Wildlife Institute of India," said the Chief Wildlife Warden Ravikant Sinha.

He, however, added that the cubs which were camera-trapped last year have grown up and have probably been photographed again this year. This, he observes, can be a reason behind the positive trend.

Sources revealed that while 62 tigers were photographed in the tiger reserve area — seven more than last year — 25 were clicked in the South 24 Parganas division, the forests outside the core area. Pictures of three cubs were also captured, though they were not included in the final figure.

All eyes are now on the 1,500 sq. km South 24 Parganas forest division that has added, at least, eight tigers in the last five years. It recorded seventeen tigers when the camera-trap exercise was first conducted in 2012.

[Adapted from a report published in The Times of India, dated June 30, 2017]"""


def build_2018() -> dict:
    Y = 2018
    qs = [
        # ================= SECTION A: SEEN PROSE (12 Marks) =================
        make_q(
            Y, "1a-a", "1A(a)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The last walk with Bapu was — (বাপুর সঙ্গে শেষ পদযাত্রা কেমন ছিল?)",
            "Write the correct alternative to complete the sentence: The last walk with Bapu was —",
            "(ii) painful (বেদনাদায়ক) — পাঠ্যাংশে 'an agonizing walk' বলা হয়েছে; 'agonizing' শব্দের সমার্থক 'painful'।",
            "(ii) painful",
            88, "High Priority",
            passage=SEEN_PROSE_2018,
            optionsBn=["(i) pleasant (মনোরম)", "(ii) painful (বেদনাদায়ক)", "(iii) strange (অদ্ভুত)", "(iv) delightful (আনন্দদায়ক)"],
            optionsEn=["(i) pleasant", "(ii) painful", "(iii) strange", "(iv) delightful"],
            correctOptionIndex=1,
            stepsBn=["দ্বিতীয় অনুচ্ছেদের প্রথম বাক্য: 'It was an agonizing walk.' — 'agonizing' অর্থ অত্যন্ত যন্ত্রণাদায়ক বা 'painful'।"],
            stepsEn=["Paragraph 2 opens with 'It was an agonizing walk'; 'agonizing' directly means 'painful'."],
            repeatedYears=[2018, 2023],
        ),
        make_q(
            Y, "1a-b", "1A(b)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: According to the narrator, walking with Bapu was — (কথকের মতে বাপুর সঙ্গে হাঁটা কেমন বিষয় ছিল?)",
            "Write the correct alternative to complete the sentence: According to the narrator, walking with Bapu was —",
            "(iii) not a commonplace affair (সাধারণ বা মামুলি বিষয় ছিল না) — পাঠ্যাংশে বলা হয়েছে 'walking with Bapu had a special meaning'।",
            "(iii) not a commonplace affair",
            90, "Must-Do Board Classic",
            optionsBn=[
                "(i) quite boring (বেশ একঘেয়ে)",
                "(ii) a usual affair (একটি সাধারণ ব্যাপার)",
                "(iii) not a commonplace affair (মামুলি ব্যাপার নয় / বিশেষ অর্থবহ)",
                "(iv) meaningless (অর্থহীন)",
            ],
            optionsEn=[
                "(i) quite boring",
                "(ii) a usual affair",
                "(iii) not a commonplace affair",
                "(iv) meaningless",
            ],
            correctOptionIndex=2,
            stepsBn=["তৃতীয় অনুচ্ছেদে আছে: 'for whom walking with Bapu had a special meaning.' 'special meaning' = 'not a commonplace affair'।"],
            stepsEn=["'Had a special meaning' directly corresponds to 'not a commonplace affair'."],
            repeatedYears=[2018, 2023],
        ),
        make_q(
            Y, "1a-c", "1A(c)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: While walking, Bapu used to carry a — (হাঁটার সময় বাপু হাতে কী রাখতেন?)",
            "Write the correct alternative to complete the sentence: While walking, Bapu used to carry a —",
            "(i) staff (লাঠি) — পাঠ্যাংশে বলা আছে 'Bapu's slight figure had walked, staff in hand, over a large part of India.'",
            "(i) staff",
            85, "High Priority",
            optionsBn=["(i) staff (লাঠি)", "(ii) flag (পতাকা)", "(iii) book (বই)", "(iv) bag (ব্যাগ)"],
            optionsEn=["(i) staff", "(ii) flag", "(iii) book", "(iv) bag"],
            correctOptionIndex=0,
            stepsBn=["তৃতীয় অনুচ্ছেদে আছে: 'Bapu's slight figure had walked, staff in hand...'।"],
            stepsEn=["The text states verbatim: 'Bapu's slight figure had walked, staff in hand'."],
            repeatedYears=[2018, 2023],
        ),
        make_q(
            Y, "1a-d", "1A(d)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The narrator comments that to walk is to make — (কথকের মন্তব্য অনুযায়ী হাঁটার অর্থ কী করা?)",
            "Write the correct alternative to complete the sentence: The narrator comments that to walk is to make —",
            "(iv) slow progress (ধীরগতিতে অগ্রগতি করা) — পাঠ্যাংশের বাক্য: 'To walk is to make slow progress.'",
            "(iv) slow progress",
            84, "High Priority",
            optionsBn=[
                "(i) a tiresome journey (ক্লান্তিকর ভ্রমণ)",
                "(ii) no progress (কোনো অগ্রগতি নয়)",
                "(iii) rapid progress (দ্রুত অগ্রগতি)",
                "(iv) slow progress (ধীর অগ্রগতি)",
            ],
            optionsEn=["(i) a tiresome journey", "(ii) no progress", "(iii) rapid progress", "(iv) slow progress"],
            correctOptionIndex=3,
            stepsBn=["তৃতীয় অনুচ্ছেদে সরাসরি লেখা আছে: 'To walk is to make slow progress.'"],
            stepsEn=["The text says explicitly: 'To walk is to make slow progress.'"],
            repeatedYears=[2018, 2023],
        ),
        make_q(
            Y, "1a-e", "1A(e)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: According to the narrator, walk required — (কথকের মতে হাঁটার জন্য কী প্রয়োজন ছিল?)",
            "Write the correct alternative to complete the sentence: According to the narrator, walk required —",
            "(iii) one's own body and energy (নিজের শরীর ও শক্তি) — শেষ বাক্য: 'It required no vehicle except his own body and cost him nothing but his energy.'",
            "(iii) one's own body and energy",
            86, "High Priority",
            optionsBn=[
                "(i) a lot of money (প্রচুর টাকা)",
                "(ii) vehicle (যানবাহন)",
                "(iii) one's own body and energy (নিজের শরীর ও শক্তি)",
                "(iv) a walking stick (একটি হাঁটার লাঠি)",
            ],
            optionsEn=["(i) a lot of money", "(ii) vehicle", "(iii) one's own body and energy", "(iv) a walking stick"],
            correctOptionIndex=2,
            stepsBn=["শেষ বাক্যে আছে: 'It required no vehicle except his own body and cost him nothing but his energy.'"],
            stepsEn=["The closing sentence confirms walking required only 'his own body' and 'his energy'."],
            repeatedYears=[2018, 2023],
        ),
        make_q(
            Y, "1b-i", "1B(i)", "A-Seen", 1, "fill",
            "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: Bapu was being carried ____________________.",
            "Complete the following sentence with information from the text: Bapu was being carried ____________________.",
            "on an open truck covered with flowers. (বাপুকে ফুলে ঢাকা একটি খোলা ট্রাকে নিয়ে যাওয়া হচ্ছিল।)",
            "on an open truck covered with flowers.",
            83, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদে আছে: 'Bapu lay on an open truck covered with flowers.' — এখানে preposition 'on' ব্যবহার করবে।"],
            stepsEn=["Use the exact phrase from paragraph 2: 'on an open truck covered with flowers.'"],
            repeatedYears=[2018, 2023],
        ),
        make_q(
            Y, "1b-ii", "1B(ii)", "A-Seen", 1, "fill",
            "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: Thousands of people were eager to ____________________.",
            "Complete the following sentence with information from the text: Thousands of people were eager to ____________________.",
            "touch Bapu's feet. (হাজার হাজার মানুষ বাপুর পা স্পর্শ করতে ব্যাকুল ছিল।)",
            "touch Bapu's feet.",
            81, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদ: 'Thousands of people wept, trying to touch Bapu's feet.' — 'eager to'-এর পর V1 ('touch Bapu's feet') বসাও।"],
            stepsEn=["Match 'eager to' with the bare infinitive from paragraph 2: 'touch Bapu's feet.'"],
            repeatedYears=[2018, 2023],
        ),
        make_q(
            Y, "1b-iii", "1B(iii)", "A-Seen", 1, "fill",
            "পঠিত গদ্য — The Passing Away of Bapu", "Seen Prose — The Passing Away of Bapu",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: India's recent history was both ____________________.",
            "Complete the following sentence with information from the text: India's recent history was both ____________________.",
            "rough and smooth. (ভারতের সাম্প্রতিক ইতিহাস ছিল বন্ধুর ও মসৃণ উভয়ই।)",
            "rough and smooth.",
            82, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদ: 'We had walked with Bapu over the rough and smooth of India's recent history.'"],
            stepsEn=["From paragraph 3: 'the rough and smooth of India's recent history' -> 'rough and smooth.'"],
            repeatedYears=[2018, 2023],
        ),
        make_q(
            Y, "1c-i", "1C(i)", "A-Seen", 2, "comprehension",
            "পঠিত গদ্য — Statement ও Reason তালিকা", "Seen Prose — Statement & Reason Chart",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে তালিকা (Statement / Reason) সম্পূর্ণ করো:\nStatement (বিবৃতি): It was impossible to move.\nReason (কারণ): [শূন্যস্থান পূরণ করো]",
            "Fill in the chart with information from the text:\nStatement: It was impossible to move.\nReason: ____________________",
            "Reason: The crowd was very thick (there was a thick crowd). (কারণ সেখানে মানুষের ভিড় ছিল অত্যন্ত ঘন।)",
            "The crowd was thick (there was a thick crowd).",
            86, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদের শেষ বাক্য: 'It was impossible to move in the thick crowd.' — অর্থাৎ চলাফেরা অসম্ভব হওয়ার কারণ ছিল ঘন ভিড়।"],
            stepsEn=["Paragraph 2 states: 'It was impossible to move in the thick crowd.' -> Reason: 'The crowd was thick.'"],
            repeatedYears=[2018, 2023],
            tableData={
                "headers": ["Statement", "Reason"],
                "rows": [["It was impossible to move.", "The crowd was thick."]],
                "caption": "Q1C(i) Statement–Reason Chart (2 Marks)",
            },
        ),
        make_q(
            Y, "1c-ii", "1C(ii)", "A-Seen", 2, "comprehension",
            "পঠিত গদ্য — Statement ও Reason তালিকা", "Seen Prose — Statement & Reason Chart",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে তালিকা (Statement / Reason) সম্পূর্ণ করো:\nStatement (বিবৃতি): Walking is making slow progress.\nReason (কারণ): [শূন্যস্থান পূরণ করো]",
            "Fill in the chart with information from the text:\nStatement: Walking is making slow progress.\nReason: ____________________",
            "Reason: It is to think with clarity and closely look at all that is around you, from small insects to the horizon in the distance. (কারণ হাঁটা হলো স্বচ্ছভাবে চিন্তা করা এবং ছোট কীটপতঙ্গ থেকে দূরের দিগন্ত পর্যন্ত চারপাশের সবকিছু খুঁটিয়ে দেখা।)",
            "It is to think with clarity and closely look at all that is around one, from small insects to the horizon in the distance.",
            87, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদে 'To walk is to make slow progress.'-এর ঠিক পরের বাক্যটিই এর ব্যাখ্যা/কারণ: 'It is to think with clarity and closely look at all that is around you, from small insects to the horizon in the distance.'"],
            stepsEn=["The sentence immediately following 'To walk is to make slow progress' explains why: 'It is to think with clarity and closely look at all that is around you, from small insects to the horizon in the distance.'"],
            repeatedYears=[2018, 2023],
            tableData={
                "headers": ["Statement", "Reason"],
                "rows": [[
                    "Walking is making slow progress.",
                    "It is to think with clarity and closely look at all that is around one, from small insects to the horizon in the distance.",
                ]],
                "caption": "Q1C(ii) Statement–Reason Chart (2 Marks)",
            },
        ),

        # ================= SECTION A: SEEN POEM (8 Marks) =================
        make_q(
            Y, "2a-a", "2A(a)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The call of the running tide — (প্রবহমান জোয়ারের আহ্বান কেমন?)",
            "Write the correct alternative to complete the sentence: The call of the running tide —",
            "(ii) cannot be denied (অস্বীকার করা যায় না) — কবিতায় আছে 'that may not be denied'।",
            "(ii) cannot be denied",
            91, "Must-Do Board Classic",
            passage=SEEN_POEM_2018,
            optionsBn=[
                "(i) can be easily denied (সহজেই অস্বীকার করা যায়)",
                "(ii) cannot be denied (অস্বীকার করা যায় না)",
                "(iii) is not at all attractive (মোটেই আকর্ষণীয় নয়)",
                "(iv) is most discouraging (অত্যন্ত নিরুৎসাহজনক)",
            ],
            optionsEn=[
                "(i) can be easily denied",
                "(ii) cannot be denied",
                "(iii) is not at all attractive",
                "(iv) is most discouraging",
            ],
            correctOptionIndex=1,
            stepsBn=["দ্বিতীয় পঙ্‌ক্তি: 'Is a wild call and a clear call that may not be denied;' — 'may not be denied' = 'cannot be denied'।"],
            stepsEn=["Line 2 says 'a clear call that may not be denied', matching 'cannot be denied'."],
            repeatedYears=[2018, 2023, 2025],
        ),
        make_q(
            Y, "2a-b", "2A(b)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The poet would like to hear the cry of the — (কবি কোন পাখির ডাক শুনতে চান?)",
            "Write the correct alternative to complete the sentence: The poet would like to hear the cry of the —",
            "(iv) seagull (গাঙচিল) — চতুর্থ পঙ্‌ক্তি: 'and the sea-gulls crying.'",
            "(iv) seagull",
            85, "High Priority",
            optionsBn=["(i) nightingale (নাইটিঙ্গেল)", "(ii) skylark (স্কাইলার্ক)", "(iii) cuckoo (কোকিল)", "(iv) seagull (গাঙচিল)"],
            optionsEn=["(i) nightingale", "(ii) skylark", "(iii) cuckoo", "(iv) seagull"],
            correctOptionIndex=3,
            stepsBn=["প্রথম স্তবকের শেষ পঙ্‌ক্তিতে আছে: 'and the sea-gulls crying.'"],
            stepsEn=["Line 4 explicitly mentions 'the sea-gulls crying'."],
            repeatedYears=[2018, 2023, 2025],
        ),
        make_q(
            Y, "2a-c", "2A(c)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The poet likes to lead a gypsy life because it is — (কবি যাযাবর জীবন পছন্দ করেন কারণ এটি—)",
            "Write the correct alternative to complete the sentence: The poet likes to lead a gypsy life because it is —",
            "(i) a carefree life full of adventures (দুঃসাহসিকতায় ভরা ভাবনাহীন মুক্ত জীবন)।",
            "(i) a carefree life full of adventures",
            89, "Must-Do Board Classic",
            optionsBn=[
                "(i) a carefree life full of adventures (রোমাঞ্চকর ও ভাবনাহীন জীবন)",
                "(ii) full of responsibilities (দায়িত্বপূর্ণ)",
                "(iii) full of luxury (বিলাসবহুল)",
                "(iv) dull and uninteresting (নীরস ও অনাগ্রহী)",
            ],
            optionsEn=[
                "(i) a carefree life full of adventures",
                "(ii) full of responsibilities",
                "(iii) full of luxury",
                "(iv) dull and uninteresting",
            ],
            correctOptionIndex=0,
            stepsBn=["'vagrant gypsy life' বলতে বাঁধনহারা, ভাবনাহীন ও রোমাঞ্চে ভরা সমুদ্রযাত্রার জীবনকে বোঝানো হয়েছে।"],
            stepsEn=["The 'vagrant gypsy life' symbolizes a free, wandering, carefree life full of maritime adventure."],
            repeatedYears=[2018, 2023, 2025],
        ),
        make_q(
            Y, "2a-d", "2A(d)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — Sea Fever", "Seen Poem — Sea Fever",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The wind on the sea is like a whetted — (সমুদ্রের বাতাস শাণিত কিসের মতো?)",
            "Write the correct alternative to complete the sentence: The wind on the sea is like a whetted —",
            "(iv) knife (ছুরি) — কবিতার পঙ্‌ক্তি: 'where the wind's like a whetted knife;'।",
            "(iv) knife",
            86, "High Priority",
            optionsBn=["(i) sword (তরবারি)", "(ii) arrow (তীর)", "(iii) spear (বর্শা)", "(iv) knife (ছুরি)"],
            optionsEn=["(i) sword", "(ii) arrow", "(iii) spear", "(iv) knife"],
            correctOptionIndex=3,
            stepsBn=["দ্বিতীয় স্তবকের দ্বিতীয় পঙ্‌ক্তি: 'where the wind's like a whetted knife;'।"],
            stepsEn=["Line 6 states verbatim: 'where the wind's like a whetted knife'."],
            repeatedYears=[2018, 2023, 2025],
        ),
        make_q(
            Y, "2b-i", "2B(i)", "A-Seen", 2, "tf",
            "পঠিত কবিতা — সত্য/মিথ্যা ও সহায়ক বাক্য", "Seen Poem — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং কবিতা থেকে সহায়ক পঙ্‌ক্তি/শব্দগুচ্ছ উদ্ধৃত করো:\nThe poet is not going out to the sea for the first time. (কবি প্রথমবারের মতো সমুদ্রে যাচ্ছেন না।)",
            "State whether the statement is 'True' (T) or 'False' (F) and provide sentences/phrases/words in support of your answer:\nThe poet is not going out to the sea for the first time.",
            "উত্তর: T (সত্য)\nSupporting Statement: \"I must go down to the seas again...\"\n\nবাংলা ব্যাখ্যা: 'again' (আবার) শব্দটি প্রমাণ করে কবি আগেও সমুদ্রে গিয়েছেন—এটি তাঁর প্রথম সমুদ্রযাত্রা নয়।",
            "T (True)\nSupporting Statement: \"I must go down to the seas again...\"",
            90, "Must-Do Board Classic",
            stepsBn=["'not going ... for the first time' (প্রথমবার যাচ্ছেন না) — কবিতার 'go down to the seas again' ('আবার') কথাটি এটি সত্য বলে প্রমাণ করে -> True (T)।"],
            stepsEn=["The word 'again' in 'I must go down to the seas again' confirms it is not his first voyage -> True (T)."],
            repeatedYears=[2018, 2023, 2025],
        ),
        make_q(
            Y, "2b-ii", "2B(ii)", "A-Seen", 2, "tf",
            "পঠিত কবিতা — সত্য/মিথ্যা ও সহায়ক বাক্য", "Seen Poem — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং কবিতা থেকে সহায়ক পঙ্‌ক্তি/শব্দগুচ্ছ উদ্ধৃত করো:\nThe poet does not want to sleep when the journey is over. (যাত্রা শেষে কবি ঘুমাতে চান না।)",
            "State whether the statement is 'True' (T) or 'False' (F) and provide sentences/phrases/words in support of your answer:\nThe poet does not want to sleep when the journey is over.",
            "উত্তর: F (মিথ্যা)\nSupporting Statement: \"And quiet sleep and a sweet dream when the long trick's over.\"\n\nবাংলা ব্যাখ্যা: দীর্ঘ সমুদ্রযাত্রা ('long trick') শেষে কবি শান্ত ঘুম ও মিষ্টি স্বপ্ন ('quiet sleep and a sweet dream') চান।",
            "F (False)\nSupporting Statement: \"And quiet sleep and a sweet dream when the long trick's over.\"",
            88, "High Priority",
            stepsBn=["শেষ পঙ্‌ক্তিতে কবি স্পষ্টভাবে 'quiet sleep and a sweet dream'-এর আকাঙ্ক্ষা প্রকাশ করেছেন -> বিবৃতিটি False (F)।"],
            stepsEn=["The final line shows the poet explicitly wishes for 'quiet sleep and a sweet dream when the long trick's over' -> False (F)."],
            repeatedYears=[2018, 2023, 2025],
        ),

        # ================= SECTION A: UNSEEN PASSAGE (20 Marks) =================
        make_q(
            Y, "3a-i", "3A(i)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — সুন্দরবনের বাঘশুমারি", "Unseen Passage — Sundarbans Tiger Population",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: For two successive years the number of tigers in the Indian Sundarbans has — (পরপর দুই বছর ভারতীয় সুন্দরবনে বাঘের সংখ্যা—)",
            "Tick the right answer: For two successive years the number of tigers in the Indian Sundarbans has —",
            "(c) increased (বেড়েছে) — প্রথম বাক্য: 'For the second year in a row, tiger population in the Indian Sundarbans has shown an increase.'",
            "(c) increased",
            82, "High Priority",
            passage=UNSEEN_2018,
            optionsBn=[
                "(a) been captured (বন্দী হয়েছে)",
                "(b) decreased (কমেছে)",
                "(c) increased (বেড়েছে)",
                "(d) remained the same (একই রয়েছে)",
            ],
            optionsEn=["(a) been captured", "(b) decreased", "(c) increased", "(d) remained the same"],
            correctOptionIndex=2,
            stepsBn=["প্রথম বাক্যে 'For the second year in a row' (= for two successive years) বাঘের সংখ্যা বৃদ্ধি ('an increase') পাওয়ার কথা বলা হয়েছে।"],
            stepsEn=["Sentence 1 states: 'For the second year in a row, tiger population ... has shown an increase.'"],
        ),
        make_q(
            Y, "3a-ii", "3A(ii)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — সুন্দরবনের বাঘশুমারি", "Unseen Passage — Sundarbans Tiger Population",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: 87 unique photographs of tigers were captured by — (বাঘের ৮৭টি স্বতন্ত্র ছবি কার মাধ্যমে তোলা হয়েছিল?)",
            "Tick the right answer: 87 unique photographs of tigers were captured by —",
            "(b) the camera-traps (ক্যামেরা-ট্র্যাপের মাধ্যমে)।",
            "(b) the camera-traps",
            80, "High Priority",
            optionsBn=["(a) a forester (একজন বনকর্মী)", "(b) the camera-traps (ক্যামেরা-ট্র্যাপ)", "(c) officials (আধিকারিকেরা)", "(d) hunters (শিকারিরা)"],
            optionsEn=["(a) a forester", "(b) the camera-traps", "(c) officials", "(d) hunters"],
            correctOptionIndex=1,
            stepsBn=["দ্বিতীয় অনুচ্ছেদে আছে: '87 unique frames were captured by the camera-traps in the mangroves...'।"],
            stepsEn=["Paragraph 2 states: '87 unique frames were captured by the camera-traps'."],
        ),
        make_q(
            Y, "3a-iii", "3A(iii)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — সুন্দরবনের বাঘশুমারি", "Unseen Passage — Sundarbans Tiger Population",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: The mangroves shelter — (ম্যানগ্রোভ অরণ্য কতগুলি বাঘের আশ্রয়স্থল?)",
            "Tick the right answer: The mangroves shelter —",
            "(a) 87 tigers (৮৭টি বাঘ) — অনুচ্ছেদ অনুযায়ী নিশ্চিতভাবে অন্তত ৮৭টি বাঘের ছবি ক্যামেরা-ট্র্যাপে ধরা পড়েছে (আরও বাঘ থাকার কেবল সম্ভাবনা বলা হয়েছে, নিশ্চিত নয়)।",
            "(a) 87 tigers",
            85, "High Priority",
            optionsBn=["(a) 87 tigers (৮৭টি বাঘ)", "(b) 81 tigers (৮১টি বাঘ)", "(c) 25 tigers (২৫টি বাঘ)", "(d) more than 87 tigers (৮৭টির বেশি বাঘ)"],
            optionsEn=["(a) 87 tigers", "(b) 81 tigers", "(c) 25 tigers", "(d) more than 87 tigers"],
            correctOptionIndex=0,
            stepsBn=["তৃতীয় অনুচ্ছেদে আছে: 'The mangroves is home to at least 87 tigers, with the possibility of more big cats being present' — অর্থাৎ নিশ্চিত সংখ্যা ৮৭টি (আরও থাকার কেবল সম্ভাবনা আছে)।"],
            stepsEn=["Paragraph 3 confirms 'at least 87 tigers', with only a 'possibility' of more—so confirmed count is '(a) 87 tigers'."],
        ),
        make_q(
            Y, "3a-iv", "3A(iv)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — সুন্দরবনের বাঘশুমারি", "Unseen Passage — Sundarbans Tiger Population",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: Ravikant Sinha is — (রবিকান্ত সিনহা কে?)",
            "Tick the right answer: Ravikant Sinha is —",
            "(a) the Chief Wildlife Warden (প্রধান বন্যপ্রাণী সংরক্ষক / চিফ ওয়াইল্ডলাইফ ওয়ার্ডেন)।",
            "(a) the Chief Wildlife Warden",
            79, "Important",
            optionsBn=[
                "(a) the Chief Wildlife Warden (প্রধান বন্যপ্রাণী ওয়ার্ডেন)",
                "(b) a photographer (একজন আলোকচিত্রী)",
                "(c) a journalist (একজন সাংবাদিক)",
                "(d) a minor forest official (একজন নিম্নপদস্থ বন আধিকারিক)",
            ],
            optionsEn=[
                "(a) the Chief Wildlife Warden",
                "(b) a photographer",
                "(c) a journalist",
                "(d) a minor forest official",
            ],
            correctOptionIndex=0,
            stepsBn=["চতুর্থ অনুচ্ছেদে আছে: 'said the Chief Wildlife Warden Ravikant Sinha.'"],
            stepsEn=["Paragraph 4 identifies him directly as 'the Chief Wildlife Warden Ravikant Sinha'."],
        ),
        make_q(
            Y, "3a-v", "3A(v)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — সুন্দরবনের বাঘশুমারি", "Unseen Passage — Sundarbans Tiger Population",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: The number of tigers photographed last year was — (গত বছর কতগুলি বাঘের ছবি তোলা হয়েছিল?)",
            "Tick the right answer: The number of tigers photographed last year was —",
            "(a) 81 (৮১টি) — দ্বিতীয় ও চতুর্থ অনুচ্ছেদে স্পষ্ট লেখা আছে 'The count was 81 last year' / 'last year's 81'।",
            "(a) 81",
            80, "High Priority",
            optionsBn=["(a) 81 (৮১)", "(b) 90 (৯০)", "(c) 55 (৫৫)", "(d) 62 (৬২)"],
            optionsEn=["(a) 81", "(b) 90", "(c) 55", "(d) 62"],
            correctOptionIndex=0,
            stepsBn=["দ্বিতীয় অনুচ্ছেদ: 'The count was 81 last year.'"],
            stepsEn=["Paragraph 2 states: 'The count was 81 last year.'"],
        ),
        make_q(
            Y, "3a-vi", "3A(vi)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — সুন্দরবনের বাঘশুমারি", "Unseen Passage — Sundarbans Tiger Population",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: The camera-trap exercise was conducted for the first time in — (ক্যামেরা-ট্র্যাপ সমীক্ষা প্রথম কবে পরিচালিত হয়েছিল?)",
            "Tick the right answer: The camera-trap exercise was conducted for the first time in —",
            "(b) 2012 (২০১২ সালে) — শেষ বাক্য: 'when the camera-trap exercise was first conducted in 2012.'",
            "(b) 2012",
            82, "High Priority",
            optionsBn=["(a) 2016 (২০১৬)", "(b) 2012 (২০১২)", "(c) 2017 (২০১৭)", "(d) 1986 (১৯৮৬)"],
            optionsEn=["(a) 2016", "(b) 2012", "(c) 2017", "(d) 1986"],
            correctOptionIndex=1,
            stepsBn=["শেষ অনুচ্ছেদের শেষ বাক্য: 'It recorded seventeen tigers when the camera-trap exercise was first conducted in 2012.'"],
            stepsEn=["The final sentence confirms: 'when the camera-trap exercise was first conducted in 2012.'"],
        ),
        make_q(
            Y, "3b-i", "3B(i)", "A-Unseen", 2, "tf",
            "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nThe camera-traps were laid only in the forest division of the South 24 Parganas. (ক্যামেরা-ট্র্যাপগুলি কেবল দক্ষিণ ২৪ পরগনা বনবিভাগেই পাতা হয়েছিল।)",
            "State whether the statement is 'True' (T) or 'False' (F) and pick out suitable line(s) or phrase(s) from the passage in support of your answer:\nThe camera-traps were laid only in the forest division of the South 24 Parganas.",
            "উত্তর: F (মিথ্যা)\nSupporting Statement: \"87 unique frames were captured by the camera-traps in the mangroves, including the tiger reserve area and the South 24 Parganas forest division.\"\n\nবাংলা ব্যাখ্যা: বিবৃতিতে 'only' (কেবল) বলা আছে, কিন্তু ক্যামেরা-ট্র্যাপ ব্যাঘ্র প্রকল্প এলাকা (tiger reserve area) এবং দক্ষিণ ২৪ পরগনা বনবিভাগ উভয় স্থানেই বসানো হয়েছিল।",
            "F (False)\nSupporting Statement: \"87 unique frames were captured by the camera-traps in the mangroves, including the tiger reserve area and the South 24 Parganas forest division.\"",
            87, "High Priority",
            stepsBn=["'only' শব্দটি বিবৃতিটিকে মিথ্যা করেছে; অনুচ্ছেদে tiger reserve area এবং South 24 Parganas forest division দুটিরই উল্লেখ আছে -> False (F)।"],
            stepsEn=["Camera-traps covered BOTH the tiger reserve area and the South 24 Parganas forest division, refuting 'only' -> False (F)."],
        ),
        make_q(
            Y, "3b-ii", "3B(ii)", "A-Unseen", 2, "tf",
            "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nAccording to a forester, it is impossible to photograph all the tigers in a forest. (একজন বনকর্মীর মতে, কোনো অরণ্যের সমস্ত বাঘের ছবি তোলা অসম্ভব।)",
            "State whether the statement is 'True' (T) or 'False' (F) and pick out suitable line(s) or phrase(s) from the passage in support of your answer:\nAccording to a forester, it is impossible to photograph all the tigers in a forest.",
            "উত্তর: T (সত্য)\nSupporting Statement: \"He further added, 'It's not possible to photograph all the tigers in a forest.'\"\n\nবাংলা ব্যাখ্যা: 'not possible' এবং 'impossible' সমার্থক—অতএব বিবৃতিটি সত্য (T)।",
            "T (True)\nSupporting Statement: \"He further added, 'It's not possible to photograph all the tigers in a forest.'\"",
            84, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদে বনকর্মীর সরাসরি উদ্ধৃতি আছে: 'It's not possible to photograph all the tigers in a forest.' -> True (T)।"],
            stepsEn=["Paragraph 3 quotes the forester verbatim: 'It's not possible to photograph all the tigers in a forest.' -> True (T)."],
        ),
        make_q(
            Y, "3b-iii", "3B(iii)", "A-Unseen", 2, "tf",
            "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nThe average number of tigers has not yet been calculated. (বাঘের গড় সংখ্যা এখনো পর্যন্ত নির্ণয়/বিশ্লেষণ করা হয়নি।)",
            "State whether the statement is 'True' (T) or 'False' (F) and pick out suitable line(s) or phrase(s) from the passage in support of your answer:\nThe average number of tigers has not yet been calculated.",
            "উত্তর: T (সত্য)\nSupporting Statement: \"While the average figure is yet to be analysed, officials expect the number to be around 90 this time, compared to last year's 81.\"\n\nবাংলা ব্যাখ্যা: 'is yet to be analysed' কথার অর্থই হলো এখনো বিশ্লেষণ/হিসাব করা বাকি আছে ('has not yet been calculated')—তাই বিবৃতিটি সম্পূর্ণ সত্য (T)।",
            "T (True)\nSupporting Statement: \"While the average figure is yet to be analysed, officials expect the number to be around 90 this time, compared to last year's 81.\"",
            92, "Must-Do Board Classic",
            stepsBn=[
                "'is yet to be analysed' = এখনো বিশ্লেষণ/নির্ণয় করা হয়নি ('has not yet been calculated')।",
                "অতএব বিবৃতিটি নিঃসন্দেহে True (T)!"
            ],
            stepsEn=[
                "'Is yet to be analysed' means it has NOT yet been calculated/analysed, directly confirming the statement as True (T)."
            ],
            examinerTipBn="সতর্কতা: অনেক অনলাইন ওয়েবসাইটে ভুল করে উত্তর 'F' ছাপা হয়েছে! ইংরেজিতে 'yet to be done' অর্থ 'এখনো করা হয়নি'—তাই 'has not yet been calculated' বিবৃতিটি ১০০% True (T)!",
            examinerTipEn="Watch out: several online answer keys erroneously mark this 'F' despite quoting 'is yet to be analysed', which literally confirms 'has not yet been calculated' -> True (T).",
        ),
        make_q(
            Y, "3c-i", "3C(i)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: Which trend, according to the reporter, is positive? (প্রতিবেদকের মতে কোন প্রবণতাটি ইতিবাচক?)",
            "Answer the following question: Which trend, according to the reporter, is positive?",
            "ইংরেজি উত্তর: According to the reporter, the steady increase in the tiger population in the Indian Sundarbans for the second year in a row is a positive trend.\n\nবাংলা ব্যাখ্যা: প্রতিবেদকের মতে, ভারতীয় সুন্দরবনে পরপর দুই বছর ধরে বাঘের সংখ্যা বৃদ্ধি পাওয়ার প্রবণতাটিই ইতিবাচক।",
            "According to the reporter, the increase in the tiger population in the Indian Sundarbans for the second consecutive year is a positive trend.",
            85, "High Priority",
            stepsBn=["প্রথম ও চতুর্থ অনুচ্ছেদ যুক্ত করে লেখো—ভারতীয় সুন্দরবনে পরপর দ্বিতীয় বছর বাঘের সংখ্যা বৃদ্ধিই সেই 'positive trend'।"],
            stepsEn=["Connect paragraph 1 and paragraph 4: the consecutive two-year increase in the Sundarbans tiger population is the positive trend."],
        ),
        make_q(
            Y, "3c-ii", "3C(ii)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: What is the observation of the Chief Wildlife Warden regarding the increase in tiger population? (বাঘের সংখ্যা বৃদ্ধি সম্পর্কে প্রধান বন্যপ্রাণী ওয়ার্ডেনের পর্যবেক্ষণ কী?)",
            "Answer the following question: What is the observation of the Chief Wildlife Warden regarding the increase in tiger population?",
            "ইংরেজি উত্তর: The Chief Wildlife Warden, Ravikant Sinha, observes that the cubs which were camera-trapped last year have grown up and have probably been photographed again this year, which could be a reason behind the positive trend.\n\nবাংলা ব্যাখ্যা: প্রধান বন্যপ্রাণী ওয়ার্ডেন রবিকান্ত সিনহা পর্যবেক্ষণ করেছেন যে গত বছর ক্যামেরা-ট্র্যাপে ধরা পড়া বাঘের শাবকগুলি বড় হয়ে উঠেছে এবং সম্ভবত এ বছর আবার তাদের ছবি উঠেছে—এটিই সংখ্যা বৃদ্ধির কারণ হতে পারে।",
            "The Chief Wildlife Warden, Ravikant Sinha, observes that the cubs camera-trapped last year have grown up and have probably been photographed again this year, which can be a reason behind the increase.",
            86, "High Priority",
            stepsBn=["পঞ্চম অনুচ্ছেদ থেকে শাবকদের বড় হয়ে পুনরায় ক্যামেরাবন্দী হওয়ার পর্যবেক্ষণটি স্পষ্টভাবে লেখো।"],
            stepsEn=["Summarize paragraph 5: last year's camera-trapped cubs have grown up and were probably photographed again this year."],
        ),
        make_q(
            Y, "3c-iii", "3C(iii)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: How many tigers were clicked in the tiger reserve area and how many in the forests outside the core area? (ব্যাঘ্র প্রকল্প এলাকায় কতগুলি এবং কোর এরিয়ার বাইরের অরণ্যে কতগুলি বাঘের ছবি তোলা হয়েছিল?)",
            "Answer the following question: How many tigers were clicked in the tiger reserve area and how many in the forests outside the core area?",
            "ইংরেজি উত্তর: 62 tigers were photographed in the tiger reserve area and 25 tigers were clicked in the forests outside the core area (South 24 Parganas division).\n\nবাংলা ব্যাখ্যা: ব্যাঘ্র প্রকল্প এলাকায় ৬২টি এবং কোর এরিয়ার বাইরের অরণ্যে (দক্ষিণ ২৪ পরগনা বনবিভাগে) ২৫টি বাঘের ছবি তোলা হয়েছিল।",
            "62 tigers were clicked in the tiger reserve area and 25 tigers were clicked in the forests outside the core area (South 24 Parganas division).",
            82, "High Priority",
            stepsBn=["ষষ্ঠ অনুচ্ছেদ থেকে দুটি সংখ্যা সঠিকভাবে লেখো: tiger reserve area = 62, forests outside the core area = 25।"],
            stepsEn=["Give both figures clearly from paragraph 6: 62 in the tiger reserve area and 25 outside the core area."],
        ),
        make_q(
            Y, "3c-iv", "3C(iv)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: State the number of tigers added to the tiger population in the last five years in the South 24 Parganas forest division. (গত পাঁচ বছরে দক্ষিণ ২৪ পরগনা বনবিভাগে বাঘের সংখ্যায় কতগুলি বাঘ যুক্ত হয়েছে?)",
            "Answer the following question: State the number of tigers added to the tiger population in the last five years in the South 24 Parganas forest division.",
            "ইংরেজি উত্তর: At least eight tigers have been added to the tiger population in the last five years in the South 24 Parganas forest division.\n\nবাংলা ব্যাখ্যা: গত পাঁচ বছরে দক্ষিণ ২৪ পরগনা বনবিভাগে অন্তত আটটি বাঘ যুক্ত হয়েছে।",
            "At least eight tigers have been added to the tiger population in the last five years in the South 24 Parganas forest division.",
            81, "High Priority",
            stepsBn=["শেষ অনুচ্ছেদের প্রথম বাক্য: 'South 24 Parganas forest division that has added, at least, eight tigers in the last five years.'"],
            stepsEn=["From the final paragraph: 'at least eight tigers' have been added in the last five years."],
        ),

        # ================= SECTION B: GRAMMAR & VOCABULARY (20 Marks) =================
        make_q(
            Y, "4", "4", "B", 3, "grammar",
            "ব্যাকরণ — ক্রিয়ার সঠিক রূপ (Tense / Verb Forms)", "Grammar — Proper Forms of Verbs",
            "বন্ধনীর বিকল্পগুলি থেকে সঠিক ক্রিয়াপদ বেছে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nAlthough children __________ (love/has loved/are loving) outdoor games, their parents __________ (is considering/consider/has considered) their interest as harmful and meaningless. A child who spends time and energy in outdoor activities __________ (grows/had grown/is growing) up to be healthy and strong.",
            "Write the correct alternatives to fill in the blanks (1×3 = 3):\nAlthough children __________ (love/has loved/are loving) outdoor games, their parents __________ (is considering/consider/has considered) their interest as harmful and meaningless. A child who spends time and energy in outdoor activities __________ (grows/had grown/is growing) up to be healthy and strong.",
            "সঠিক উত্তর: (1) love, (2) consider, (3) grows\n\nসম্পূর্ণ অনুচ্ছেদ: Although children **love** outdoor games, their parents **consider** their interest as harmful and meaningless. A child who spends time and energy in outdoor activities **grows** up to be healthy and strong.",
            "(1) love, (2) consider, (3) grows\n\nCompleted passage: Although children love outdoor games, their parents consider their interest as harmful and meaningless. A child who spends time and energy in outdoor activities grows up to be healthy and strong.",
            91, "Must-Do Board Classic",
            stepsBn=[
                "সম্পূর্ণ অনুচ্ছেদটি একটি সাধারণ সত্য বা চিরন্তন অভ্যাস প্রকাশ করছে, তাই তিনটি শূন্যস্থানেই Simple Present Tense বসবে।",
                "প্রথম শূন্যস্থান — 'love': 'children' বহুবচন হওয়ায় 'love' বসে (এবং 'love' stative verb হওয়ায় সাধারণত Continuous হয় না)।",
                "দ্বিতীয় শূন্যস্থান — 'consider': 'parents' বহুবচন হওয়ায় 'consider' বসে।",
                "তৃতীয় শূন্যস্থান — 'grows': 'A child' একবচন (3rd person singular) এবং 'spends' Present Tense হওয়ায় 'grows' বসে।"
            ],
            stepsEn=[
                "The entire passage states general truths in Simple Present tense.",
                "Blank 1 — 'love' (plural subject 'children'; stative verb).",
                "Blank 2 — 'consider' (plural subject 'parents').",
                "Blank 3 — 'grows' (singular subject 'A child' matching 'spends')."
            ],
            repeatedYears=[2017, 2018, 2019, 2020, 2022, 2025],
        ),
        make_q(
            Y, "5a", "5A", "B", 3, "grammar",
            "ব্যাকরণ — Articles ও Prepositions", "Grammar — Articles and Prepositions",
            "উপযুক্ত Article ও Preposition বসিয়ে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nIn __________ evenings they would sit together __________ the dining table and rearrange the stamps. He had __________ album for each country.",
            "Fill in the blanks with appropriate articles and prepositions (1×3 = 3):\nIn __________ evenings they would sit together __________ the dining table and rearrange the stamps. He had __________ album for each country.",
            "সঠিক উত্তর: (1) the, (2) at, (3) an\n\nসম্পূর্ণ অনুচ্ছেদ: In **the** evenings they would sit together **at** the dining table and rearrange the stamps. He had **an** album for each country.",
            "(1) the, (2) at, (3) an\n\nCompleted passage: In the evenings they would sit together at the dining table and rearrange the stamps. He had an album for each country.",
            92, "Must-Do Board Classic",
            stepsBn=[
                "প্রথম শূন্যস্থান — 'the': দিনের অংশের আগে 'in the morning / in the evenings' রূপে 'the' বসে।",
                "দ্বিতীয় শূন্যস্থান — 'at': টেবিলের পাশে বসে খাওয়া বা কাজ করার জন্য 'at the dining table' (কখনোই 'on' নয়!) বসে।",
                "তৃতীয় শূন্যস্থান — 'an': 'album' স্বরধ্বনি (vowel sound) দিয়ে শুরু হওয়ায় 'an' বসে।"
            ],
            stepsEn=[
                "Blank 1 — 'the': Idiomatic time phrase 'in the evenings'.",
                "Blank 2 — 'at': People sit 'at the dining table' (not 'on').",
                "Blank 3 — 'an': Indefinite article before vowel-initial 'album'."
            ],
            examinerTipBn="'sit at the table' (টেবিলের ধারে চেয়ারে বসা) আর 'sit on the table' (টেবিলের ওপরে উঠে বসা) — এই সূক্ষ্ম পার্থক্যটি মনে রেখো!",
            examinerTipEn="Always use 'sit at the dining table', never 'on the dining table'.",
            repeatedYears=[2017, 2018, 2019, 2020, 2022, 2023],
        ),
        make_q(
            Y, "5b-i", "5B(i)", "B", 1, "grammar",
            "ব্যাকরণ — বাক্য সংযোজন (Relative Clause)", "Grammar — Joining using Relative Clause",
            "নির্দেশানুযায়ী বাক্য দুটিকে যুক্ত করো:\nGarbage causes pollution. It may be used as a source of energy. (Join into a single sentence using a relative clause / Relative Clause ব্যবহার করে একটি বাক্যে যুক্ত করো)",
            "Rewrite the following sentences according to the instruction given in brackets:\nGarbage causes pollution. It may be used as a source of energy. (Join into a single sentence using a relative clause)",
            "ইংরেজি উত্তর: Garbage, which causes pollution, may be used as a source of energy. (অথবা: Garbage, which may be used as a source of energy, causes pollution.)\n\nবাংলা ব্যাখ্যা: অপ্রাণিবাচক বিশেষ্য 'Garbage'-এর জন্য Relative Pronoun 'which' ব্যবহার করে দুটি বাক্যকে একটি Complex Sentence-এ যুক্ত করা হয়েছে।",
            "Garbage, which causes pollution, may be used as a source of energy.",
            92, "Must-Do Board Classic",
            stepsBn=[
                "উভয় বাক্যে অভিন্ন বস্তুবাচক কর্তা 'Garbage' (= 'It')।",
                "'It'-কে তুলে দিয়ে Relative Pronoun 'which' বসাও এবং 'causes' (একবচন verb) ঠিক রাখো: 'Garbage, which causes pollution, may be used as a source of energy.'"
            ],
            stepsEn=[
                "Replace 'It' with the non-human relative pronoun 'which' right after 'Garbage' to form a relative clause."
            ],
            repeatedYears=[2017, 2018, 2019],
        ),
        make_q(
            Y, "5b-ii", "5B(ii)", "B", 1, "grammar",
            "ব্যাকরণ — Voice Change (বাচ্য পরিবর্তন)", "Grammar — Voice Change",
            "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nThe teacher delivered a lecture to a group of students. (Change the voice / বাচ্য পরিবর্তন করো)",
            "Rewrite the following sentence according to the instruction given in brackets:\nThe teacher delivered a lecture to a group of students. (Change the voice)",
            "ইংরেজি উত্তর: A lecture was delivered to a group of students by the teacher. (অথবা: A lecture was delivered by the teacher to a group of students.)\n\nবাংলা ব্যাখ্যা: এখানে মূল Object হলো একবচন 'a lecture', তাই Simple Past Passive-এ 'was delivered' বসবে ('were delivered' নয়!)।",
            "A lecture was delivered to a group of students by the teacher.",
            91, "Must-Do Board Classic",
            stepsBn=[
                "Subject = The teacher, Verb = delivered (Simple Past), Object = a lecture (একবচন)।",
                "Passive গঠন: A lecture + was delivered + to a group of students + by the teacher।"
            ],
            stepsEn=[
                "The direct object 'a lecture' is singular, so apply Simple Past Passive: 'A lecture was delivered to a group of students by the teacher.'"
            ],
            examinerTipBn="'students' বহুবচন দেখে ভুলেও 'were delivered' লিখবে না—কর্তা হলো একবচন 'A lecture', তাই 'was delivered' হবে!",
            examinerTipEn="Agree the verb with singular subject 'A lecture' ('was delivered'), not with 'students'.",
            repeatedYears=[2017, 2018, 2019, 2020, 2022, 2023],
        ),
        make_q(
            Y, "5b-iii", "5B(iii)", "B", 1, "grammar",
            "ব্যাকরণ — Narration Change (উক্তি পরিবর্তন)", "Grammar — Narration Change",
            "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nThe trainer said, \"Why is everybody late today?\" (Change into Indirect Speech / পরোক্ষ উক্তিতে পরিবর্তন করো)",
            "Rewrite the following sentence according to the instruction given in brackets:\nThe trainer said, \"Why is everybody late today?\" (Change into Indirect Speech)",
            "ইংরেজি উত্তর: The trainer asked why everybody was late that day.\n\nবাংলা ব্যাখ্যা: Wh-word 'why' যুক্ত প্রশ্নবোধক বাক্যে 'said' -> 'asked', 'is' -> 'was', সময়সূচক শব্দ 'today' -> 'that day' এবং Assertive ক্রম ('everybody was late') হয়ে শেষে পূর্ণচ্ছেদ (.) বসবে।",
            "The trainer asked why everybody was late that day.",
            94, "Must-Do Board Classic",
            stepsBn=[
                "'said' -> 'asked'; Wh-word 'why' নিজেই linker হবে।",
                "'is everybody late' বদলে Assertive Past 'everybody was late' এবং 'today' বদলে 'that day' হবে।"
            ],
            stepsEn=[
                "Change 'said' to 'asked', keep 'why', shift 'is' to 'was' in statement order ('everybody was late'), and convert 'today' to 'that day'."
            ],
            examinerTipBn="'today' -> 'that day' পরিবর্তন করতে ভুললে পুরো ১ নম্বর কাটা যেতে পারে!",
            examinerTipEn="Never forget time-word conversion: 'today' -> 'that day'.",
            repeatedYears=[2017, 2018, 2019, 2020, 2022, 2023],
        ),
        make_q(
            Y, "5c-i", "5C(i)", "B", 1, "grammar",
            "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
            "প্রদত্ত তালিকা [make out, give up, give off, set out] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দগুচ্ছের পরিবর্তে বসাও:\nThey **started their journey** early in the morning.",
            "Choose the correct phrasal verb from the list [make out, give up, give off, set out] to replace the underlined/bold words (changing form where necessary):\nThey **started their journey** early in the morning.",
            "সঠিক উত্তর: set out\n\nবাংলা ব্যাখ্যা: 'set out' অর্থ যাত্রা শুরু করা (start a journey)। 'started' Past Tense-এ থাকলেও 'set'-এর Past রূপ 'set'-ই হয়, তাই উত্তর 'set out'।",
            "set out",
            90, "Must-Do Board Classic",
            stepsBn=[
                "অর্থ মেলানো: set out = যাত্রা শুরু করা (start a journey)।",
                "Tense মেলানো: set–set–set (তিনটি রূপই এক) -> 'set out'।"
            ],
            stepsEn=["'Set out' means 'start a journey'; past tense of 'set' remains 'set' -> 'set out'."],
            repeatedYears=[2018],
        ),
        make_q(
            Y, "5c-ii", "5C(ii)", "B", 1, "grammar",
            "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
            "প্রদত্ত তালিকা [make out, give up, give off, set out] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দটির পরিবর্তে বসাও:\nI cannot **understand** what you are saying.",
            "Choose the correct phrasal verb from the list [make out, give up, give off, set out] to replace the underlined/bold word (changing form where necessary):\nI cannot **understand** what you are saying.",
            "সঠিক উত্তর: make out\n\nবাংলা ব্যাখ্যা: 'make out' অর্থ বুঝতে পারা (understand)। 'cannot'-এর পর V1 বসে, তাই 'make out' অপরিবর্তিত থাকবে।",
            "make out",
            91, "Must-Do Board Classic",
            stepsBn=[
                "অর্থ মেলানো: make out = বুঝতে পারা (understand)।",
                "রূপ মেলানো: Modal 'cannot'-এর পর V1 -> 'make out'।"
            ],
            stepsEn=["'Make out' means 'understand'; keep base form after 'cannot'."],
            repeatedYears=[2018],
        ),
        make_q(
            Y, "5c-iii", "5C(iii)", "B", 1, "grammar",
            "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
            "প্রদত্ত তালিকা [make out, give up, give off, set out] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দটির পরিবর্তে বসাও:\nThe man **abandoned** evil company.",
            "Choose the correct phrasal verb from the list [make out, give up, give off, set out] to replace the underlined/bold word (changing form where necessary):\nThe man **abandoned** evil company.",
            "সঠিক উত্তর: gave up\n\nবাংলা ব্যাখ্যা: 'give up' অর্থ ত্যাগ করা বা পরিত্যাগ করা (abandon)। 'abandoned' Simple Past Tense-এ থাকায় সঠিক পরিবর্তিত রূপ হবে 'gave up' ('give up' লিখলে নম্বর কাটা যাবে!)।",
            "gave up",
            96, "Must-Do Board Classic",
            stepsBn=[
                "অর্থ মেলানো: give up = ত্যাগ করা (abandon); give off = নির্গত করা (emit — অতিরিক্ত)।",
                "Tense মেলানো: 'abandoned' (Past Tense) -> 'gave up'।"
            ],
            stepsEn=["'Give up' means 'abandon'; match Simple Past tense of 'abandoned' -> 'gave up'."],
            examinerTipBn="'give up' মাধ্যমিকের সর্বাধিক পুনরাবৃত্ত Phrasal Verb (২০১৮, ২০১৯, ২০২৩, ২০২৬)—সর্বদা মূল ক্রিয়ার Tense দেখে give/gave/given পরিবর্তন করবে!",
            examinerTipEn="'Give up' is WBBSE's #1 most repeated phrasal verb (2018, 2019, 2023, 2026); always inflect its tense ('gave up').",
            repeatedYears=[2018, 2019, 2023, 2026],
        ),
        make_q(
            Y, "6-i", "6(i)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(i) recorded in camera (ক্যামেরায় ধারণকৃত)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(i) recorded in camera",
            "সঠিক উত্তর: photographed (অথবা camera-trapped / clicked) — অনুচ্ছেদের বাক্যাংশ: '62 tigers were photographed' এবং 'the cubs which were camera-trapped'।",
            "photographed (also acceptable: camera-trapped / clicked)",
            87, "High Priority",
            stepsBn=[
                "'recorded in camera' (Past Participle রূপ) — অনুচ্ছেদে একই রূপে থাকা সঠিক শব্দ 'photographed' বা 'camera-trapped' (বা 'clicked')।",
                "সতর্কতা: 'camera-traps' (Noun) লিখবে না, কারণ প্রদত্ত অর্থটি Past Participle রূপে আছে।"
            ],
            stepsEn=[
                "Match the past-participle form 'recorded in camera' with 'photographed' or 'camera-trapped' verbatim from paragraphs 5–6 (avoid the noun 'camera-traps')."
            ],
        ),
        make_q(
            Y, "6-ii", "6(ii)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(ii) studied and explained (বিশ্লেষণ ও ব্যাখ্যা করা হয়েছে এমন)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(ii) studied and explained",
            "সঠিক উত্তর: analysed (বিশ্লেষিত) — অনুচ্ছেদের বাক্যাংশ: 'While the average figure is yet to be analysed'.",
            "analysed",
            86, "High Priority",
            stepsBn=["চতুর্থ অনুচ্ছেদে আছে: 'While the average figure is yet to be analysed' — 'analysed' অর্থ studied and explained (ব্রিটিশ বানান: analysed)।"],
            stepsEn=["Paragraph 4 uses 'analysed', meaning examined/studied and explained in detail."],
        ),
        make_q(
            Y, "6-iii", "6(iii)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iii) definite and sure (সুনির্দিষ্ট ও নিশ্চিত)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iii) definite and sure",
            "সঠিক উত্তর: positive (নিশ্চিত / সুনির্দিষ্ট — যেমন 'The trend is positive'); [দ্রষ্টব্য: কিছু সমাধানপত্রে 'final'-ও উল্লেখ থাকে, তবে অক্সফোর্ড অভিধান অনুযায়ী 'definite and sure'-এর হুবহু সংজ্ঞা হলো 'positive' — ভুলেও 'possible' লিখবে না!]।",
            "positive (Note: 'definite and sure' is the exact dictionary gloss of 'positive'; never write 'possible', which means uncertain/probable.)",
            92, "Must-Do Board Classic",
            stepsBn=[
                "চতুর্থ অনুচ্ছেদে আছে: 'The trend is positive...'।",
                "Oxford Dictionary অনুযায়ী 'positive' শব্দের একটি প্রধান অর্থ হলো 'definite and sure' (সুনির্দিষ্ট ও নিশ্চিত)।",
                "সতর্কতা: অনেক অনলাইন সাইটে ভুল করে 'possible' লেখা আছে—'possible' অর্থ 'সম্ভব', 'definite and sure' নয়!"
            ],
            stepsEn=[
                "In paragraph 4, 'positive' directly matches the dictionary definition 'definite and sure' (some unofficial sites mistakenly print 'possible', which is incorrect)."
            ],
            examinerTipBn="সতর্কতা: বহু অনলাইন নোটে ভুল করে 'possible' লেখা আছে! 'definite and sure'-এর প্রকৃত সমার্থক হলো 'positive' (অনুচ্ছেদের ৪র্থ প্যারায়)।",
            examinerTipEn="Beware wrong scraped keys listing 'possible'—'definite and sure' corresponds to 'positive' in paragraph 4.",
        ),
        make_q(
            Y, "6-iv", "6(iv)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iv) a person in charge of a particular place (কোনো নির্দিষ্ট স্থানের তত্ত্বাবধানের দায়িত্বে থাকা ব্যক্তি)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iv) a person in charge of a particular place",
            "সঠিক উত্তর: warden (তত্ত্বাবধায়ক / রক্ষক) — অনুচ্ছেদের বাক্যাংশ: 'the Chief Wildlife Warden Ravikant Sinha' (ভুলেও কেবল 'chief' লিখবে না!)।",
            "warden",
            91, "Must-Do Board Classic",
            stepsBn=[
                "চতুর্থ অনুচ্ছেদে 'Chief Wildlife Warden' পদবিটি আছে।",
                "অভিধান অনুযায়ী 'warden' শব্দের হুবহু অর্থ: 'a person who is in charge of a particular place' (কোনো নির্দিষ্ট স্থানের দায়িত্বপ্রাপ্ত তত্ত্বাবধায়ক)।"
            ],
            stepsEn=[
                "From 'Chief Wildlife Warden' in paragraph 4: 'warden' literally means 'a person in charge of a particular place' (not merely 'chief')."
            ],
            examinerTipBn="সতর্কতা: অনেক ওয়েবসাইটে ভুল করে 'chief' লেখা থাকে, কিন্তু 'chief' অর্থ প্রধান—কোনো স্থানের দায়িত্বে থাকা ব্যক্তিকে বলে 'warden'!",
            examinerTipEn="The exact word for 'a person in charge of a particular place' is 'warden', not 'chief'.",
        ),

        # ================= SECTION C: WRITING SKILLS (30 Marks) =================
        make_q(
            Y, "7", "7", "C", 10, "writing",
            "লিখন দক্ষতা — সরকারি অভিযোগ পত্র (Formal Letter to Police)", "Writing Skills — Formal Letter (Police Complaint)",
            "তোমার এলাকায় তোমার মোবাইল ফোন হারিয়ে যাওয়ার অভিযোগ জানিয়ে স্থানীয় থানার ভারপ্রাপ্ত আধিকারিকের (Inspector-in-Charge) কাছে একটি চিঠি (প্রায় ১০০ শব্দের মধ্যে) লেখো। ফোনটির বিবরণ এবং কীভাবে সেটি হারিয়েছে তা উল্লেখ করো।",
            "Write a letter to the Inspector-in-Charge of your local police station complaining about the loss of your mobile phone in your area. Give details of the phone and the way in which it was lost.",
            "বাংলা নির্দেশিকা ও কাঠামো (Official Police Complaint / GD Letter Format):\n• প্রাপক: To / The Inspector-in-Charge / থানার নাম / জেলা ও পিন।\n• Subject: Loss of my mobile phone (সংক্ষিপ্ত ও স্পষ্ট)।\n• মূল বিবরণ: (১) কবে, কখন ও কোন জায়গায় ফোনটি হারিয়েছে, (২) ফোনের জরুরি তথ্য — Brand/Model, Colour, IMEI Number, SIM Number, (৩) জিডি (General Diary) নথিভুক্ত করা ও ফোনটি উদ্ধারের বিনীত অনুরোধ।\n• সমাপ্তি: 'Yours faithfully,' + নিজের নাম, ঠিকানা, যোগাযোগ নম্বর ও তারিখ।\n\nআদর্শ ইংরেজি উত্তর (Model Formal Letter):\nTo\nThe Inspector-in-Charge\nSerampore Police Station\nHooghly – 712201\n\nSubject: Complaint regarding the loss of my mobile phone\n\nSir,\n\nI, Soumik Banerjee, a resident of 24, Roy Ghat Lane, Serampore, beg to report the loss of my mobile phone in our locality. Yesterday, on 14th March, 2018, at about 5:30 p.m., I was returning home from tuition by a crowded auto-rickshaw near Serampore Station Road. Upon alighting, I realised that my phone had slipped from my pocket or been lost in transit. Despite searching thoroughly, I could not trace it.\n\nThe details of the lost handset are: Make & Model — Redmi Note 4 (Black); IMEI No. — 864219034512890; SIM Number — 98301XXXXX (Airtel). As it contains vital personal data, I earnestly request you to register a General Diary (GD), issue an acknowledged copy to help me block the SIM, and take necessary steps to recover the device.\n\nThanking you,\n\nYours faithfully,\nSoumik Banerjee\n24, Roy Ghat Lane, Serampore\nHooghly – 712201\nDate: 15th March, 2018",
            "To\nThe Inspector-in-Charge\nSerampore Police Station\nHooghly – 712201\n\nSubject: Complaint regarding the loss of my mobile phone\n\nSir,\n\nI, Soumik Banerjee, a resident of 24, Roy Ghat Lane, Serampore, beg to report the loss of my mobile phone in our locality. Yesterday, on 14th March, 2018, at about 5:30 p.m., I was returning home from tuition by a crowded auto-rickshaw near Serampore Station Road. Upon alighting, I realised that my phone had slipped from my pocket or been lost in transit. Despite searching thoroughly, I could not trace it.\n\nThe details of the lost handset are: Make & Model — Redmi Note 4 (Black); IMEI No. — 864219034512890; SIM Number — 98301XXXXX (Airtel). As it contains vital personal data, I earnestly request you to register a General Diary (GD), issue an acknowledged copy to help me block the SIM, and take necessary steps to recover the device.\n\nThanking you,\n\nYours faithfully,\nSoumik Banerjee\n24, Roy Ghat Lane, Serampore\nHooghly – 712201\nDate: 15th March, 2018",
            93, "Must-Do Board Classic",
            stepsBn=[
                "উপরে প্রাপকের ঠিকানা (The Inspector-in-Charge, স্থানীয় থানা) এবং স্পষ্ট Subject লেখো।",
                "প্রথম অনুচ্ছেদে ফোনটি কখন, কোথায় ও কীভাবে হারিয়েছে তা সংক্ষেপে লেখো।",
                "দ্বিতীয় অনুচ্ছেদে ফোনের ব্র্যান্ড, মডেল, রঙ, IMEI নম্বর ও সিম নম্বর উল্লেখ করে GD নথিভুক্ত করার আবেদন জানাও।",
                "শেষে 'Yours faithfully,' লিখে নিজের নাম, ঠিকানা ও তারিখ দাও।"
            ],
            stepsEn=[
                "Address the Inspector-in-Charge of a local police station with a clear Subject line.",
                "State clearly when, where, and how the phone was lost.",
                "Provide key device details (brand/model, colour, IMEI, SIM) and request GD registration and recovery."
            ],
            examinerTipBn="মোবাইল হারানোর থানায় চিঠিতে Brand/Model, IMEI No., SIM No. এবং কীভাবে হারিয়েছে—এই চারটি তথ্য অবশ্যই উল্লেখ করবে!",
            examinerTipEn="Always include model, IMEI number, SIM number, and exact circumstances of the loss to secure full content marks.",
            repeatedYears=[2018],
        ),
        make_q(
            Y, "8", "8", "C", 10, "writing",
            "লিখন দক্ষতা — জীবনী রচনা (Biography)", "Writing Skills — Biography",
            "নিচের সংকেতগুলি ব্যবহার করে বিরাট কোহলির একটি জীবনী (১০০ শব্দের মধ্যে) লেখো:\n[Date of Birth: 5 November, 1988, Delhi — Father: Prem Kohli, criminal lawyer — Mother: Saroj Kohli, homemaker — Showed interest in cricket at the age of three — Enrolled at West Delhi Cricket Academy, when nine — Right-hand batsman, right-arm medium pacer, outstanding fielder — Test debut 2011 — captain of the Indian team 2014 — More than 5000 runs in Test matches — more than 8000 runs in One Day International Matches — Received Arjuna Award: 2013]",
            "Write a biography of Virat Kohli (within 100 words) using the following points:\n[Date of Birth: 5 November, 1988, Delhi — Father: Prem Kohli, criminal lawyer — Mother: Saroj Kohli, homemaker — Showed interest in cricket at the age of three — Enrolled at West Delhi Cricket Academy, when nine — Right-hand batsman, right-arm medium pacer, outstanding fielder — Test debut 2011 — captain of the Indian team 2014 — More than 5000 runs in Test matches — more than 8000 runs in One Day International Matches — Received Arjuna Award: 2013]",
            "বাংলা নির্দেশিকা ও কাঠামো:\n• শিরোনাম (Title): Virat Kohli।\n• কাল (Tense): বিরাট কোহলি জীবিত ব্যক্তিত্ব—তাই তাঁর বর্তমান পরিচয় Present Tense-এ ('is one of India's finest cricketers') এবং অতীতের জন্ম, প্রশিক্ষণ, অভিষেক ও পুরস্কার Simple Past Tense-এ ('was born', 'showed', 'made', 'became', 'received') লিখবে!\n• প্রতিটি সংকেত কালানুক্রমিকভাবে (chronologically) গুছিয়ে একটি সুসংবদ্ধ অনুচ্ছেদে লেখো।\n\nআদর্শ ইংরেজি উত্তর (Model Biography):\nVirat Kohli\n\nVirat Kohli is one of the finest Indian cricketers and an inspiring youth icon. He was born on 5th November, 1988, in Delhi. His father, Prem Kohli, was a criminal lawyer, and his mother, Saroj Kohli, is a homemaker. Virat showed a keen interest in cricket at the tender age of three and was enrolled at the West Delhi Cricket Academy when he was nine. A talented right-hand batsman, right-arm medium pacer, and outstanding fielder, he made his Test debut in 2011 and became the captain of the Indian Test team in 2014. A prolific run-scorer, he has scored more than 5,000 runs in Test matches and over 8,000 runs in One Day International matches. In recognition of his brilliance, he received the prestigious Arjuna Award in 2013.",
            "Virat Kohli\n\nVirat Kohli is one of the finest Indian cricketers and an inspiring youth icon. He was born on 5th November, 1988, in Delhi. His father, Prem Kohli, was a criminal lawyer, and his mother, Saroj Kohli, is a homemaker. Virat showed a keen interest in cricket at the tender age of three and was enrolled at the West Delhi Cricket Academy when he was nine. A talented right-hand batsman, right-arm medium pacer, and outstanding fielder, he made his Test debut in 2011 and became the captain of the Indian Test team in 2014. A prolific run-scorer, he has scored more than 5,000 runs in Test matches and over 8,000 runs in One Day International matches. In recognition of his brilliance, he received the prestigious Arjuna Award in 2013.",
            92, "Must-Do Board Classic",
            stepsBn=[
                "শিরোনাম দিয়ে সূচনা বাক্যে বিরাট কোহলির পরিচয় ও জন্মতারিখ (5th November, 1988, Delhi) লেখো।",
                "পিতামাতার পরিচয়, ৩ বছরে ক্রিকেটে আগ্রহ এবং ৯ বছরে West Delhi Cricket Academy-তে ভর্তি হওয়ার কথা যুক্ত করো।",
                "খেলার ধরন (right-hand batsman, right-arm medium pacer, outstanding fielder), ২০১১-এ টেস্ট অভিষেক, ২০১৪-এ অধিনায়কত্ব, রান-সংখ্যা এবং ২০১৩-র অর্জুন পুরস্কার দিয়ে শেষ করো।"
            ],
            stepsEn=[
                "Use Simple Present for living identity ('is') and Simple Past / Present Perfect for past milestones and achievements.",
                "Weave every single hint smoothly in chronological order without skipping any stat or year."
            ],
            examinerTipBn="জীবিত ব্যক্তির জীবনীতে 'was a cricketer' নয়, 'is a cricketer' লিখবে; তবে অতীতের নির্দিষ্ট সালের ঘটনা (2011, 2013, 2014) অবশ্যই Simple Past Tense-এ লিখবে।",
            examinerTipEn="For a living personality, introduce them in Simple Present ('is'), while using Simple Past for dated past events.",
            repeatedYears=[2018, 2023],
        ),
        make_q(
            Y, "9", "9", "C", 10, "writing",
            "লিখন দক্ষতা — সংবাদপত্র প্রতিবেদন (Newspaper Report)", "Writing Skills — Newspaper Report",
            "তোমার স্থানীয় বাজারে অগ্নিকাণ্ডের ওপর একটি সংবাদপত্র প্রতিবেদন (১০০ শব্দের মধ্যে) লেখো। নিচের সংকেতগুলি ব্যবহার করতে পারো:\n[Date and time — place — cause of fire — damages — actions taken]",
            "Write a newspaper report (within 100 words) on the outbreak of fire in your local market. You may use the following points:\n[Date and time — place — cause of fire — damages — actions taken]",
            "বাংলা নির্দেশিকা ও কাঠামো (WBBSE Newspaper Report Format):\n• শিরোনাম (Headline): সংক্ষিপ্ত, আকর্ষণীয় এবং Present/Passive রূপে (যেমন: Devastating Fire Guts Local Market in Howrah)।\n• By-line: By a Staff Reporter।\n• Dateline: স্থান ও তারিখ (যেমন: Howrah, March 16:)।\n• মূল অংশ: (১) কবে, কখন ও কোথায় আগুন লাগে, (২) আগুনের সম্ভাব্য কারণ (electric short circuit), (৩) ক্ষয়ক্ষতির বিবরণ, (৪) দমকল ও পুলিশের তৎপরতা এবং তদন্তের নির্দেশ।\n\nআদর্শ ইংরেজি উত্তর (Model Newspaper Report):\nDevastating Fire Guts Shops in Local Market\nBy a Staff Reporter\n\nHowrah, March 16: A devastating fire broke out at Shibpur Bazaar in Howrah around 2:30 a.m. yesterday, reducing at least twelve shops to ashes. Preliminary investigation by fire officials indicates that an electrical short circuit in a garment stall triggered the blaze, which spread rapidly due to inflammable goods stored inside.\n\nAlthough no casualties were reported as the market was closed at that late hour, property and merchandise worth several lakhs of rupees were completely destroyed. Five fire tenders rushed to the spot immediately and battled the flames for nearly three hours to bring the fire under control. Local police cordoned off the area, and the administration has ordered a probe into fire-safety lapses.",
            "Devastating Fire Guts Shops in Local Market\nBy a Staff Reporter\n\nHowrah, March 16: A devastating fire broke out at Shibpur Bazaar in Howrah around 2:30 a.m. yesterday, reducing at least twelve shops to ashes. Preliminary investigation by fire officials indicates that an electrical short circuit in a garment stall triggered the blaze, which spread rapidly due to inflammable goods stored inside.\n\nAlthough no casualties were reported as the market was closed at that late hour, property and merchandise worth several lakhs of rupees were completely destroyed. Five fire tenders rushed to the spot immediately and battled the flames for nearly three hours to bring the fire under control. Local police cordoned off the area, and the administration has ordered a probe into fire-safety lapses.",
            95, "Must-Do Board Classic",
            stepsBn=[
                "আকর্ষণীয় Headline, By-line ('By a Staff Reporter') এবং Dateline ('Place, Date:') দিয়ে প্রতিবেদন শুরু করো।",
                "প্রথম অনুচ্ছেদে সময়, স্থান এবং আগুনের কারণ (electrical short circuit) স্পষ্ট করো।",
                "দ্বিতীয় অনুচ্ছেদে ক্ষয়ক্ষতি (দোকান ও কয়েক লক্ষ টাকার সামগ্রী ধ্বংস, তবে প্রাণহানি নেই) এবং দমকল ও পুলিশের গৃহীত পদক্ষেপ লেখো।"
            ],
            stepsEn=[
                "Include all three mandatory WBBSE report elements: crisp Headline, By-line ('By a Staff Reporter'), and Dateline ('Place, Date:').",
                "Report objectively in third-person Past Tense covering date/time, place, cause, damages, and firefighting/police action."
            ],
            examinerTipBn="Newspaper Report-এ কখনোই 'I' বা 'we' (উত্তম পুরুষ) ব্যবহার করবে না এবং Headline + By-line + Dateline দিতে ভুলবে না!",
            examinerTipEn="Never use first person ('I/we') in a newspaper report; Headline + By-line + Dateline carry dedicated format marks.",
            repeatedYears=[2018, 2020, 2024, 2025],
        ),
    ]
    return make_paper(Y, qs)
