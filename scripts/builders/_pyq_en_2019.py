# -*- coding: utf-8 -*-
"""WBBSE Madhyamik 2019 — English (Second Language) complete verified paper."""

from _pyq_english_common import make_paper, make_q

SEEN_PROSE_2019 = """1. Read the passage carefully and answer the questions that follow:
[From 'Father's Help' (Unit 2) — R.K. Narayan]

"What have you written, Father?" Swami asked apprehensively.
"Nothing for you. Give it to your headmaster and go to your class."
"Have you written anything about our teacher Samuel?"
"Yes. Plenty of things."
"What has he done, Father?"
"Everything is there in the letter. Give it to your headmaster."

Swami went to school feeling that he was the worst boy on earth. His conscience bothered him. He wasn't at all sure if his description of Samuel had been accurate. He felt he had mixed up the real and the imagined.

Swami stopped on the roadside to make up his mind about Samuel. Samuel was not such a bad man after all. Personally he was much more friendly than the other teachers. Swami also felt Samuel had a special regard for him.

Swami's head was dizzy with confusion. He could not decide if Samuel really deserved the allegations made against him in the letter. The more he thought of Samuel, the more Swami grieved for him. To recall Samuel's dark face, his thin moustache, unshaven cheek and yellow coat filled Swaminathan with sorrow."""

SEEN_POEM_2019 = """2. Read the poem and answer the questions that follow:
[From 'My Own True Family' — Ted Hughes]

Once I crept in an oakwood — I was looking for a stag.
I met an old woman there — all knobbly stick and rag.
She said: 'I have your secret here inside my little bag.'

Then she began to cackle and I began to quake.
She opened up her little bag and I came twice awake —
Surrounded by a staring tribe and me tied to a stake.

They said: 'We are the oak-trees and your own true family.
We are chopped down, we are torn up, you do not blink an eye.
Unless you make a promise now — now you are going to die.'

'Whenever you see an oak-tree felled, swear now you will plant two.
Unless you swear the black oak bark will wrinkle over you
And root you among the oaks where you were born but never grew.'

This was my dream beneath the boughs, the dream that altered me.
When I came out of the oakwood, back to human company,
My walk was the walk of a human child, but my heart was a tree."""

UNSEEN_2019 = """3. Read the following passage and answer the questions that follow:

It is a known fact that children generally emulate the adults. When a child imitates an elder smoking by holding a pencil between his/her tiny fingers, most of us find it quite cute. We fail to realise that this harmless imitation often results in actual smoking when they grow up. So it is time to take a pause and think about its consequences. According to WHO data, tobacco kills more than seven million people each year. While more than six million of those deaths are the result of direct tobacco use, many non-smokers die because they are exposed to second-hand smoke.

Over eighty percent of individuals, who start smoking during adolescence, will continue to smoke in adulthood, while one-third of them will die prematurely due to smoking-related diseases like cancer, heart disease and chronic lung diseases. Experimentation by children can rapidly escalate into heavy smoking. Experts say that unless urgent action is taken immediately, the annual death toll could rise to more than eight million by 2030. This sure is a gloomy and cheerless world that we are leaving behind to our future generations. So it is time to motivate youngsters to stay away from this deadly habit.

Dr Shyama Chona, the educationist, says, "The best way to motivate them to stay away from smoking is to involve them in some activities." She suggests that schools can organise events like sports, drama and story-telling sessions. Such participatory learning is very effective because it dissuades kids from smoking, when they themselves propagate its bad effects. Parents have a big role to play when it comes to influencing their kids. Theatre director Arvind Gaur says that a smoking parent can never tell his/her child not to smoke because that would be too hypocritical.

[Adapted from an article published in The Times of India, dated March 14, 2018]"""


def build_2019() -> dict:
    Y = 2019
    qs = [
        # ================= SECTION A: SEEN PROSE (12 Marks) =================
        make_q(
            Y, "1a-a", "1A(a)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Swami's father wrote the letter to Swami's — (স্বামীর বাবা চিঠিটি কাকে লিখেছিলেন?)",
            "Write the correct alternative to complete the sentence: Swami's father wrote the letter to Swami's —",
            "(ii) headmaster (প্রধান শিক্ষককে) — বাবা স্বামীকে বলেছিলেন, 'Give it to your headmaster and go to your class.'",
            "(ii) headmaster",
            86, "High Priority",
            passage=SEEN_PROSE_2019,
            optionsBn=["(i) friends (বন্ধুদের)", "(ii) headmaster (প্রধান শিক্ষককে)", "(iii) teacher (শিক্ষককে)", "(iv) mother (মাকে)"],
            optionsEn=["(i) friends", "(ii) headmaster", "(iii) teacher", "(iv) mother"],
            correctOptionIndex=1,
            stepsBn=["সংলাপে বাবা দু-বার বলেছেন: 'Give it to your headmaster.'"],
            stepsEn=["Father instructs Swami twice: 'Give it to your headmaster.'"],
            repeatedYears=[2019, 2024],
        ),
        make_q(
            Y, "1a-b", "1A(b)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The letter made Swami feel — (চিঠিটি স্বামীকে কেমন অনুভূতি দিয়েছিল?)",
            "Write the correct alternative to complete the sentence: The letter made Swami feel —",
            "(iv) worried (উদ্বিগ্ন / চিন্তিত) — স্বামী শঙ্কিতভাবে ('apprehensively') বাবাকে প্রশ্ন করেছিল এবং পথে তার বিবেক তাকে দংশন করছিল।",
            "(iv) worried",
            88, "High Priority",
            optionsBn=["(i) happy (আনন্দিত)", "(ii) sad (দুঃখিত)", "(iii) excited (উত্তেজিত)", "(iv) worried (উদ্বিগ্ন)"],
            optionsEn=["(i) happy", "(ii) sad", "(iii) excited", "(iv) worried"],
            correctOptionIndex=3,
            stepsBn=["'Swami asked apprehensively' ('apprehensively' = শঙ্কিত বা উদ্বিগ্নভাবে) এবং 'His conscience bothered him' থেকে বোঝা যায় চিঠিটি তাকে উদ্বিগ্ন (worried) করে তুলেছিল।"],
            stepsEn=["'Apprehensively' and 'His conscience bothered him' show that the letter made Swami feel worried."],
            repeatedYears=[2019, 2024],
        ),
        make_q(
            Y, "1a-c", "1A(c)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Swami stopped on his way to school to decide whether Samuel was a/an — (স্কুলে যাওয়ার পথে স্বামী দাঁড়িয়ে পড়ে কী ঠিক করতে চাইল?)",
            "Write the correct alternative to complete the sentence: Swami stopped on his way to school to decide whether Samuel was a/an —",
            "(i) bad person (খারাপ মানুষ) — রাস্তার ধারে দাঁড়িয়ে স্বামী স্যামুয়েল সম্পর্কে স্থির সিদ্ধান্ত নিতে চাইল যে স্যামুয়েল সত্যিই খারাপ মানুষ কি না ('Samuel was not such a bad man after all')।",
            "(i) bad person",
            87, "High Priority",
            optionsBn=[
                "(i) bad person (খারাপ মানুষ)",
                "(ii) good and friendly person (ভালো ও বন্ধুত্বপূর্ণ মানুষ)",
                "(iii) honest person (সৎ মানুষ)",
                "(iv) dishonest person (অসৎ মানুষ)",
            ],
            optionsEn=["(i) bad person", "(ii) good and friendly person", "(iii) honest person", "(iv) dishonest person"],
            correctOptionIndex=0,
            stepsBn=["তৃতীয় অনুচ্ছেদ: 'Swami stopped on the roadside to make up his mind about Samuel. Samuel was not such a bad man after all.'"],
            stepsEn=["Paragraph 3 immediately answers Swami's doubt: 'Samuel was not such a bad man after all.'"],
            repeatedYears=[2019, 2024],
        ),
        make_q(
            Y, "1a-d", "1A(d)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: Swami felt dizzy because he was — (স্বামীর মাথা ঝিমঝিম করছিল কারণ সে ছিল—)",
            "Write the correct alternative to complete the sentence: Swami felt dizzy because he was —",
            "(iv) puzzled (বিভ্রান্ত / কিংকর্তব্যবিমূঢ়) — পাঠ্যাংশে আছে 'Swami's head was dizzy with confusion'; 'confusion' = 'puzzled'।",
            "(iv) puzzled",
            89, "Must-Do Board Classic",
            optionsBn=["(i) excited (উত্তেজিত)", "(ii) indifferent (উদাসীন)", "(iii) afraid (ভীত)", "(iv) puzzled (বিভ্রান্ত)"],
            optionsEn=["(i) excited", "(ii) indifferent", "(iii) afraid", "(iv) puzzled"],
            correctOptionIndex=3,
            stepsBn=["চতুর্থ অনুচ্ছেদের প্রথম বাক্য: 'Swami's head was dizzy with confusion.' এখানে 'confusion'-এর সমার্থক 'puzzled'।"],
            stepsEn=["'Dizzy with confusion' directly equates to being 'puzzled'."],
            repeatedYears=[2019, 2024],
        ),
        make_q(
            Y, "1a-e", "1A(e)", "A-Seen", 1, "mcq",
            "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The more Swami thought of Samuel the more — (স্বামী যতই স্যামুয়েলের কথা ভাবছিল, ততই—)",
            "Write the correct alternative to complete the sentence: The more Swami thought of Samuel the more —",
            "(i) aggrieved he felt (সে ব্যথিত ও শোকাহত বোধ করছিল) — পাঠ্যাংশে আছে 'the more Swami grieved for him'।",
            "(i) aggrieved he felt",
            88, "High Priority",
            optionsBn=[
                "(i) aggrieved he felt (সে ব্যথিত বোধ করছিল)",
                "(ii) cheerful he felt (সে প্রফুল্ল বোধ করছিল)",
                "(iii) disappointed he felt (সে হতাশ বোধ করছিল)",
                "(iv) angry he felt (সে রাগান্বিত বোধ করছিল)",
            ],
            optionsEn=["(i) aggrieved he felt", "(ii) cheerful he felt", "(iii) disappointed he felt", "(iv) angry he felt"],
            correctOptionIndex=0,
            stepsBn=["চতুর্থ অনুচ্ছেদ: 'The more he thought of Samuel, the more Swami grieved for him.' ('grieved' -> 'aggrieved')।"],
            stepsEn=["'The more Swami grieved for him' directly corresponds to 'aggrieved he felt'."],
            repeatedYears=[2019, 2024],
        ),
        make_q(
            Y, "1b-i", "1B(i)", "A-Seen", 1, "fill",
            "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: Swami's father asked him to ____________________.",
            "Complete the following sentence with information from the text: Swami's father asked him to ____________________.",
            "give the letter to his headmaster and go to his class. (স্বামীর বাবা তাকে চিঠিটি প্রধান শিক্ষককে দিয়ে শ্রেণিকক্ষে যেতে বলেছিলেন।)",
            "give the letter to his headmaster and go to his class.",
            83, "High Priority",
            stepsBn=["সংলাপ থেকে 'Give it to your headmaster and go to your class'-কে তৃতীয় পুরুষে ('the letter', 'his headmaster', 'his class') রূপান্তর করে লেখো।"],
            stepsEn=["Shift 'it/your' into third person: 'give the letter to his headmaster and go to his class.'"],
            repeatedYears=[2019, 2024],
        ),
        make_q(
            Y, "1b-ii", "1B(ii)", "A-Seen", 1, "fill",
            "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: While going to school Swami felt ____________________.",
            "Complete the following sentence with information from the text: While going to school Swami felt ____________________.",
            "that he was the worst boy on earth. (স্কুলে যাওয়ার সময় স্বামীর মনে হচ্ছিল যে সে পৃথিবীর সবচেয়ে খারাপ ছেলে।)",
            "that he was the worst boy on earth.",
            85, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদের প্রথম বাক্য: 'Swami went to school feeling that he was the worst boy on earth.'"],
            stepsEn=["Paragraph 2 states verbatim: 'that he was the worst boy on earth.'"],
            repeatedYears=[2019, 2024],
        ),
        make_q(
            Y, "1b-iii", "1B(iii)", "A-Seen", 1, "fill",
            "পঠিত গদ্য — Father's Help", "Seen Prose — Father's Help",
            "পাঠ্যাংশ থেকে তথ্য নিয়ে বাক্যটি সম্পূর্ণ করো: Other teachers were not as ____________________.",
            "Complete the following sentence with information from the text: Other teachers were not as ____________________.",
            "friendly as Samuel. (অন্যান্য শিক্ষকেরা স্যামুয়েলের মতো অতটা বন্ধুত্বপূর্ণ ছিলেন না।)",
            "friendly as Samuel.",
            86, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদ: 'Personally he was much more friendly than the other teachers.' — Comparative-কে Positive Degree ('not as friendly as Samuel')-তে রূপান্তরিত করা হয়েছে।"],
            stepsEn=["Paragraph 3 says Samuel 'was much more friendly than the other teachers' -> 'Other teachers were not as friendly as Samuel.'"],
            repeatedYears=[2019, 2024],
        ),
        make_q(
            Y, "1c-i", "1C(i)", "A-Seen", 2, "short",
            "পঠিত গদ্য — Father's Help (সংক্ষিপ্ত প্রশ্নোত্তর)", "Seen Prose — Father's Help (Short Questions)",
            "নিচের প্রশ্নটির উত্তর দাও: Why did Swami's conscience bother him? (স্বামীর বিবেক কেন তাকে দংশন করছিল?)",
            "Answer the following question: Why did Swami's conscience bother him?",
            "ইংরেজি উত্তর: Swami's conscience bothered him because he was not at all sure if his description of Samuel had been accurate, and he felt he had mixed up the real and the imagined.\n\nবাংলা ব্যাখ্যা: স্বামীর বিবেক তাকে দংশন করছিল কারণ সে মোটেও নিশ্চিত ছিল না যে স্যামুয়েল সম্পর্কে তার দেওয়া বিবরণ সঠিক ছিল কি না—তার মনে হয়েছিল সে বাস্তব আর কল্পনা মিশিয়ে ফেলেছে।",
            "Swami's conscience bothered him because he was not at all sure if his description of Samuel had been accurate, and he felt he had mixed up the real and the imagined.",
            89, "Must-Do Board Classic",
            stepsBn=["দ্বিতীয় অনুচ্ছেদের শেষ দুটি বাক্য একত্র করে 'because' দিয়ে পূর্ণ উত্তর লেখো যাতে পুরো ২ নম্বর নিশ্চিত হয়।"],
            stepsEn=["Combine both sentences following 'His conscience bothered him' in paragraph 2 for a complete 2-mark answer."],
            repeatedYears=[2019, 2024],
        ),
        make_q(
            Y, "1c-ii", "1C(ii)", "A-Seen", 2, "short",
            "পঠিত গদ্য — Father's Help (সংক্ষিপ্ত প্রশ্নোত্তর)", "Seen Prose — Father's Help (Short Questions)",
            "নিচের প্রশ্নটির উত্তর দাও: How did Swami recall Samuel's appearance? (স্বামী কীভাবে স্যামুয়েলের চেহারার কথা স্মরণ করেছিল?)",
            "Answer the following question: How did Swami recall Samuel's appearance?",
            "ইংরেজি উত্তর: Swami sorrowfully recalled Samuel's dark face, his thin moustache, unshaven cheek, and yellow coat.\n\nবাংলা ব্যাখ্যা: স্বামী বেদনাভরা মনে স্যামুয়েলের শ্যামলা মুখ, পাতলা গোঁফ, না কামানো গাল এবং হলুদ কোটের কথা স্মরণ করেছিল।",
            "Swami sorrowfully recalled Samuel's dark face, his thin moustache, unshaven cheek, and yellow coat.",
            88, "High Priority",
            stepsBn=["শেষ বাক্য থেকে স্যামুয়েলের চেহারার চারটি বৈশিষ্ট্যই (dark face, thin moustache, unshaven cheek, yellow coat) এবং স্বামীর দুঃখের অনুভূতি উল্লেখ করো।"],
            stepsEn=["Mention all four physical details from the final sentence (dark face, thin moustache, unshaven cheek, yellow coat) along with Swami's sorrow."],
            repeatedYears=[2019, 2024],
        ),

        # ================= SECTION A: SEEN POEM (8 Marks) =================
        make_q(
            Y, "2a-a", "2A(a)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — My Own True Family", "Seen Poem — My Own True Family",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The young child met — (ছোট্ট শিশুটি ওক বনে কার সঙ্গে দেখা করেছিল?)",
            "Write the correct alternative to complete the sentence: The young child met —",
            "(iii) an old woman (এক বৃদ্ধার সঙ্গে) — দ্বিতীয় পঙ্‌ক্তি: 'I met an old woman there — all knobbly stick and rag.'",
            "(iii) an old woman",
            86, "High Priority",
            passage=SEEN_POEM_2019,
            optionsBn=["(i) a forester (একজন বনরক্ষী)", "(ii) an old man (একজন বৃদ্ধ)", "(iii) an old woman (একজন বৃদ্ধা)", "(iv) a stag (একটি পুরুষ হরিণ)"],
            optionsEn=["(i) a forester", "(ii) an old man", "(iii) an old woman", "(iv) a stag"],
            correctOptionIndex=2,
            stepsBn=["প্রথম স্তবকের দ্বিতীয় পঙ্‌ক্তি: 'I met an old woman there — all knobbly stick and rag.'"],
            stepsEn=["Line 2 states directly: 'I met an old woman there'."],
            repeatedYears=[2019, 2024],
        ),
        make_q(
            Y, "2a-b", "2A(b)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — My Own True Family", "Seen Poem — My Own True Family",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The old woman was — (বৃদ্ধাটি দেখতে কেমন ছিলেন?)",
            "Write the correct alternative to complete the sentence: The old woman was —",
            "(iv) unsteady and poorly dressed (নড়বড়ে ও জীর্ণবস্ত্র পরিহিতা) — 'all knobbly stick and rag' অর্থ গিঁটযুক্ত লাঠি হাতে (অর্থাৎ নড়বড়ে) ও ছেঁড়া কাপড় পরা।",
            "(iv) unsteady and poorly dressed",
            91, "Must-Do Board Classic",
            optionsBn=[
                "(i) very smart (খুবই চটপটে)",
                "(ii) looking nervous (উদ্বিগ্ন দেখাচ্ছিল)",
                "(iii) richly dressed (দামি পোশাক পরা)",
                "(iv) unsteady and poorly dressed (নড়বড়ে ও জীর্ণবস্ত্র পরা)",
            ],
            optionsEn=[
                "(i) very smart",
                "(ii) looking nervous",
                "(iii) richly dressed",
                "(iv) unsteady and poorly dressed",
            ],
            correctOptionIndex=3,
            stepsBn=["'knobbly stick' তাঁর দুর্বল-নড়বড়ে হাঁটার (unsteady) এবং 'rag' তাঁর জীর্ণ পোশাকের (poorly dressed) প্রতীক।"],
            stepsEn=["'Knobbly stick' implies she was unsteady and 'rag' implies she was poorly dressed."],
            repeatedYears=[2019, 2024],
        ),
        make_q(
            Y, "2a-c", "2A(c)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — My Own True Family", "Seen Poem — My Own True Family",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: The oak-trees complained that — (ওক গাছেরা কী অভিযোগ করেছিল?)",
            "Write the correct alternative to complete the sentence: The oak-trees complained that —",
            "(ii) they are chopped down, torn up but the humans remain indifferent (তাদের কেটে ফেলা হয় ও উপড়ে ফেলা হয়, অথচ মানুষ নির্বিকার থাকে)।",
            "(ii) they are chopped down, torn up but the humans remain indifferent",
            90, "Must-Do Board Classic",
            optionsBn=[
                "(i) the old woman cackled (বৃদ্ধাটি কর্কশ হাসি হাসছিল)",
                "(ii) they are chopped down, torn up but the humans remain indifferent (তাদের কেটে ও উপড়ে ফেলা হয় অথচ মানুষ নির্বিকার থাকে)",
                "(iii) they are not watered everyday (তাদের প্রতিদিন জল দেওয়া হয় না)",
                "(iv) they are tied to a stake (তাদের খুঁটিতে বাঁধা হয়)",
            ],
            optionsEn=[
                "(i) the old woman cackled",
                "(ii) they are chopped down, torn up but the humans remain indifferent",
                "(iii) they are not watered everyday",
                "(iv) they are tied to a stake",
            ],
            correctOptionIndex=1,
            stepsBn=["তৃতীয় স্তবক: 'We are chopped down, we are torn up, you do not blink an eye.' ('do not blink an eye' = remain indifferent / নির্বিকার থাকা)।"],
            stepsEn=["Stanza 3 states: 'We are chopped down, we are torn up, you do not blink an eye' (= humans remain indifferent)."],
            repeatedYears=[2019, 2024],
        ),
        make_q(
            Y, "2a-d", "2A(d)", "A-Seen", 1, "mcq",
            "পঠিত কবিতা — My Own True Family", "Seen Poem — My Own True Family",
            "সঠিক বিকল্প বেছে বাক্যটি সম্পূর্ণ করো: A 'staring tribe' refers to — ('staring tribe' বা স্থির দৃষ্টিতে তাকিয়ে থাকা গোষ্ঠী বলতে কাদের বোঝানো হয়েছে?)",
            "Write the correct alternative to complete the sentence: A 'staring tribe' refers to —",
            "(iv) the oak-trees (ওক গাছেদের) — পরের স্তবকেই তারা পরিচয় দেয়, 'We are the oak-trees and your own true family.'",
            "(iv) the oak-trees",
            89, "Must-Do Board Classic",
            optionsBn=[
                "(i) local inhabitants (স্থানীয় বাসিন্দারা)",
                "(ii) the primitive people (আদিম মানুষেরা)",
                "(iii) homeless people (গৃহহীন মানুষেরা)",
                "(iv) the oak-trees (ওক গাছেরা)",
            ],
            optionsEn=["(i) local inhabitants", "(ii) the primitive people", "(iii) homeless people", "(iv) the oak-trees"],
            correctOptionIndex=3,
            stepsBn=["দ্বিতীয় ও তৃতীয় স্তবক: 'Surrounded by a staring tribe ... They said: \"We are the oak-trees and your own true family.\"'"],
            stepsEn=["The 'staring tribe' immediately introduces itself in line 7 as 'the oak-trees'."],
            repeatedYears=[2019, 2024],
        ),
        make_q(
            Y, "2b-i", "2B(i)", "A-Seen", 2, "tf",
            "পঠিত কবিতা — সত্য/মিথ্যা ও সহায়ক বাক্য", "Seen Poem — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং কবিতা থেকে সহায়ক পঙ্‌ক্তি উদ্ধৃত করো:\nThe oak-trees told the child in his dream that whenever an oak tree is cut down he should plant two oak saplings. (ওক গাছেরা স্বপ্নে শিশুটিকে বলেছিল যে যখনই একটি ওক গাছ কাটা হবে, তখনই তাকে দুটি ওক চারা রোপণ করতে হবে।)",
            "State whether the statement is 'True' (T) or 'False' (F) and provide sentences/phrases/words in support of your answer:\nThe oak-trees told the child in his dream that whenever an oak tree is cut down he should plant two oak saplings.",
            "উত্তর: T (সত্য)\nSupporting Statement: \"Whenever you see an oak-tree felled, swear now you will plant two.\"\n\nবাংলা ব্যাখ্যা: চতুর্থ স্তবকের প্রথম পঙ্‌ক্তিতেই ওক গাছেরা একটি গাছ কাটা পড়লে দুটি গাছ রোপণ করার শপথ নিতে বলেছিল -> বিবৃতিটি সত্য (T)।",
            "T (True)\nSupporting Statement: \"Whenever you see an oak-tree felled, swear now you will plant two.\"",
            89, "Must-Do Board Classic",
            stepsBn=["চতুর্থ স্তবকে আছে: 'Whenever you see an oak-tree felled, swear now you will plant two.' ('felled' = cut down) -> True (T)।"],
            stepsEn=["Line 10 directly commands the child to swear to plant two oak trees whenever one is felled -> True (T)."],
            repeatedYears=[2019, 2024],
        ),
        make_q(
            Y, "2b-ii", "2B(ii)", "A-Seen", 2, "tf",
            "পঠিত কবিতা — সত্য/মিথ্যা ও সহায়ক বাক্য", "Seen Poem — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং কবিতা থেকে সহায়ক পঙ্‌ক্তি উদ্ধৃত করো:\nWhen the child woke up from his dream he forgot all about the oak-trees. (স্বপ্ন থেকে জেগে ওঠার পর শিশুটি ওক গাছেদের কথা সব ভুলে গিয়েছিল।)",
            "State whether the statement is 'True' (T) or 'False' (F) and provide sentences/phrases/words in support of your answer:\nWhen the child woke up from his dream he forgot all about the oak-trees.",
            "উত্তর: F (মিথ্যা)\nSupporting Statement: \"This was my dream beneath the boughs, the dream that altered me. ... My walk was the walk of a human child, but my heart was a tree.\"\n\nবাংলা ব্যাখ্যা: শিশুটি ওক গাছেদের ভোলেনি; বরং স্বপ্নটি তাকে সম্পূর্ণ বদলে দিয়েছিল—তার হাঁটা মানবশিশুর হলেও হৃদয়টি হয়ে উঠেছিল এক বৃক্ষের।",
            "F (False)\nSupporting Statement: \"This was my dream beneath the boughs, the dream that altered me.\" (or \"My walk was the walk of a human child, but my heart was a tree.\")",
            88, "High Priority",
            stepsBn=["শেষ স্তবক প্রমাণ করে যে স্বপ্নটি শিশুটিকে গভীরভাবে পরিবর্তন করেছিল ('the dream that altered me' / 'my heart was a tree'), সে ভোলেনি -> False (F)।"],
            stepsEn=["The final stanza proves the dream permanently altered the child ('my heart was a tree'), refuting 'forgot' -> False (F)."],
            repeatedYears=[2019, 2024],
        ),

        # ================= SECTION A: UNSEEN PASSAGE (20 Marks) =================
        make_q(
            Y, "3a-i", "3A(i)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — ধূমপানের ক্ষতিকর প্রভাব", "Unseen Passage — Hazards of Smoking",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: We find it cute when — (কোন দৃশ্যটি আমাদের কাছে মিষ্টি বা কিউট মনে হয়?)",
            "Tick the right answer: We find it cute when —",
            "(c) a child copies an elder smoking by holding a pencil between his/her tiny fingers (যখন কোনো শিশু ছোট্ট আঙুলের মাঝে পেনসিল ধরে বড়দের ধূমপানের অনুকরণ করে)।",
            "(c) a child copies an elder smoking by holding a pencil between his/her tiny fingers",
            82, "High Priority",
            passage=UNSEEN_2019,
            optionsBn=[
                "(a) a child imitates an adult (একটি শিশু বড়দের অনুকরণ করে)",
                "(b) an adult imitates a child (একজন বড় মানুষ শিশুকে অনুকরণ করে)",
                "(c) a child copies an elder smoking by holding a pencil between his/her tiny fingers (একটি শিশু ছোট্ট আঙুলে পেনসিল ধরে বড়দের ধূমপান নকল করে)",
                "(d) a child actually smokes (একটি শিশু সত্যি সত্যি ধূমপান করে)",
            ],
            optionsEn=[
                "(a) a child imitates an adult",
                "(b) an adult imitates a child",
                "(c) a child copies an elder smoking by holding a pencil between his/her tiny fingers",
                "(d) a child actually smokes",
            ],
            correctOptionIndex=2,
            stepsBn=["প্রথম অনুচ্ছেদের দ্বিতীয় বাক্যে হুবহু এই বর্ণনাটি রয়েছে।"],
            stepsEn=["Sentence 2 of paragraph 1 states this explicitly ('copies' = 'imitates')."],
        ),
        make_q(
            Y, "3a-ii", "3A(ii)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — ধূমপানের ক্ষতিকর প্রভাব", "Unseen Passage — Hazards of Smoking",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: According to WHO data, each year direct use of tobacco kills — (WHO-এর তথ্য অনুযায়ী প্রতি বছর প্রত্যক্ষ তামাক সেবনে কত মানুষ মারা যায়?)",
            "Tick the right answer: According to WHO data, each year direct use of tobacco kills —",
            "(d) more than six million people (৬০ লক্ষেরও বেশি মানুষ) — মোট তামাকজনিত মৃত্যু ৭০ লক্ষের বেশি, কিন্তু প্রত্যক্ষ তামাক সেবনে ('direct tobacco use') মৃত্যু ৬০ লক্ষের বেশি!",
            "(d) more than six million people",
            93, "Must-Do Board Classic",
            optionsBn=[
                "(a) seven million people (৭০ লক্ষ মানুষ)",
                "(b) more than seven million people (৭০ লক্ষের বেশি মানুষ)",
                "(c) less than six million people (৬০ লক্ষের কম মানুষ)",
                "(d) more than six million people (৬০ লক্ষের বেশি মানুষ)",
            ],
            optionsEn=[
                "(a) seven million people",
                "(b) more than seven million people",
                "(c) less than six million people",
                "(d) more than six million people",
            ],
            correctOptionIndex=3,
            stepsBn=[
                "প্রথম অনুচ্ছেদের শেষ দুটি বাক্য মন দিয়ে পড়ো: 'tobacco kills more than seven million people each year. While more than six million of those deaths are the result of direct tobacco use...'",
                "প্রশ্নে নির্দিষ্টভাবে 'direct use of tobacco' জানতে চাওয়া হয়েছে, তাই উত্তর '(d) more than six million people'।"
            ],
            stepsEn=[
                "Read carefully: total tobacco deaths exceed 7 million, whereas 'more than six million of those deaths are the result of direct tobacco use' -> '(d) more than six million people'."
            ],
            examinerTipBn="সতর্কতা: অনেক অনলাইন সমাধানে ভুল করে '(b) more than seven million people' দেওয়া আছে! ৭০ লক্ষের বেশি হলো মোট (প্রত্যক্ষ + পরোক্ষ) মৃত্যু; প্রত্যক্ষ ('direct use') মৃত্যু হলো ৬০ লক্ষের বেশি!",
            examinerTipEn="Crucial trap: 7 million+ is total deaths (direct + second-hand); the question asks specifically for 'direct use of tobacco' -> 'more than six million people'.",
        ),
        make_q(
            Y, "3a-iii", "3A(iii)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — ধূমপানের ক্ষতিকর প্রভাব", "Unseen Passage — Hazards of Smoking",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: In the opinion of experts urgent action should be taken — (বিশেষজ্ঞদের মতে জরুরি পদক্ষেপ কখন নেওয়া উচিত?)",
            "Tick the right answer: In the opinion of experts urgent action should be taken —",
            "(a) immediately (অবিলম্বে / এখনই) — দ্বিতীয় অনুচ্ছেদ: 'unless urgent action is taken immediately'।",
            "(a) immediately",
            80, "High Priority",
            optionsBn=["(a) immediately (অবিলম্বে)", "(b) after one year (এক বছর পর)", "(c) by 2030 (২০৩০ সালের মধ্যে)", "(d) by the parents (অভিভাবকদের দ্বারা)"],
            optionsEn=["(a) immediately", "(b) after one year", "(c) by 2030", "(d) by the parents"],
            correctOptionIndex=0,
            stepsBn=["দ্বিতীয় অনুচ্ছেদে আছে: 'Experts say that unless urgent action is taken immediately...'।"],
            stepsEn=["Paragraph 2 explicitly says: 'unless urgent action is taken immediately'."],
        ),
        make_q(
            Y, "3a-iv", "3A(iv)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — ধূমপানের ক্ষতিকর প্রভাব", "Unseen Passage — Hazards of Smoking",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: Dr Shyama Chona is — (ড. শ্যামা চোনা কে?)",
            "Tick the right answer: Dr Shyama Chona is —",
            "(d) an educationist (একজন শিক্ষাবিদ) — তৃতীয় অনুচ্ছেদ: 'Dr Shyama Chona, the educationist, says...'।",
            "(d) an educationist",
            79, "Important",
            optionsBn=[
                "(a) a medical practitioner (একজন চিকিৎসক)",
                "(b) a psychologist (একজন মনোবিদ)",
                "(c) a social worker (একজন সমাজকর্মী)",
                "(d) an educationist (একজন শিক্ষাবিদ)",
            ],
            optionsEn=["(a) a medical practitioner", "(b) a psychologist", "(c) a social worker", "(d) an educationist"],
            correctOptionIndex=3,
            stepsBn=["তৃতীয় অনুচ্ছেদের প্রথম বাক্য: 'Dr Shyama Chona, the educationist, says...'।"],
            stepsEn=["Paragraph 3 identifies her verbatim as 'the educationist'."],
        ),
        make_q(
            Y, "3a-v", "3A(v)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — ধূমপানের ক্ষতিকর প্রভাব", "Unseen Passage — Hazards of Smoking",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: 'Deadly habit' in the passage refers to — (অনুচ্ছেদে 'deadly habit' বা মারাত্মক অভ্যাস বলতে কী বোঝানো হয়েছে?)",
            "Tick the right answer: 'Deadly habit' in the passage refers to —",
            "(b) smoking (ধূমপান)।",
            "(b) smoking",
            81, "High Priority",
            optionsBn=["(a) sports (খেলাধুলা)", "(b) smoking (ধূমপান)", "(c) play-acting (নাট্যাভিনয়)", "(d) story-telling (গল্প বলা)"],
            optionsEn=["(a) sports", "(b) smoking", "(c) play-acting", "(d) story-telling"],
            correctOptionIndex=1,
            stepsBn=["দ্বিতীয় অনুচ্ছেদের শেষ বাক্য: 'So it is time to motivate youngsters to stay away from this deadly habit' — এখানে ধূমপানের কথাই বলা হয়েছে।"],
            stepsEn=["Context in paragraphs 2–3 confirms 'this deadly habit' refers directly to 'smoking'."],
        ),
        make_q(
            Y, "3a-vi", "3A(vi)", "A-Unseen", 1, "mcq",
            "অপঠিত অনুচ্ছেদ — ধূমপানের ক্ষতিকর প্রভাব", "Unseen Passage — Hazards of Smoking",
            "সঠিক উত্তরটিতে টিক চিহ্ন দাও: A smoking parent can — (ধূমপায়ী অভিভাবক কী করতে পারেন না?)",
            "Tick the right answer: A smoking parent can —",
            "(c) never tell his child not to smoke (কখনই তাঁর সন্তানকে ধূমপান না করতে বলতে পারেন না, কারণ তা ভণ্ডামি হয়ে দাঁড়াবে)।",
            "(c) never tell his child not to smoke",
            84, "High Priority",
            optionsBn=[
                "(a) always tell his child to smoke (সর্বদা সন্তানকে ধূমপান করতে বলতে পারেন)",
                "(b) tell his child to be hypocritical (সন্তানকে ভণ্ড হতে বলতে পারেন)",
                "(c) never tell his child not to smoke (কখনই সন্তানকে ধূমপান না করতে বলতে পারেন না)",
                "(d) tell his child to be honest and truthful (সন্তানকে সৎ ও সত্যবাদী হতে বলতে পারেন)",
            ],
            optionsEn=[
                "(a) always tell his child to smoke",
                "(b) tell his child to be hypocritical",
                "(c) never tell his child not to smoke",
                "(d) tell his child to be honest and truthful",
            ],
            correctOptionIndex=2,
            stepsBn=["শেষ বাক্যে স্পষ্ট আছে: 'a smoking parent can never tell his/her child not to smoke because that would be too hypocritical.'"],
            stepsEn=["The final sentence explicitly states: 'a smoking parent can never tell his/her child not to smoke'."],
        ),
        make_q(
            Y, "3b-i", "3B(i)", "A-Unseen", 2, "tf",
            "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nA child never imitates an elder smoking. (কোনো শিশু কখনোই বড়দের ধূমপান অনুকরণ করে না।)",
            "State whether the statement is 'True' (T) or 'False' (F) and pick out suitable line(s) or phrase(s) from the passage in support of your answer:\nA child never imitates an elder smoking.",
            "উত্তর: F (মিথ্যা)\nSupporting Statement: \"When a child imitates an elder smoking by holding a pencil between his/her tiny fingers, most of us find it quite cute.\"\n\nবাংলা ব্যাখ্যা: শিশুরা ছোট্ট আঙুলের ফাঁকে পেনসিল ধরে বড়দের ধূমপান অনুকরণ করে, তাই 'never imitates' কথাটি মিথ্যা (F)।",
            "F (False)\nSupporting Statement: \"When a child imitates an elder smoking by holding a pencil between his/her tiny fingers, most of us find it quite cute.\"",
            84, "High Priority",
            stepsBn=["'never' শব্দটির কারণে বিবৃতিটি মিথ্যা (F); প্রথম অনুচ্ছেদের দ্বিতীয় বাক্যে শিশুর অনুকরণের স্পষ্ট উল্লেখ আছে।"],
            stepsEn=["Paragraph 1 directly describes a child imitating an elder smoking, disproving 'never' -> False (F)."],
        ),
        make_q(
            Y, "3b-ii", "3B(ii)", "A-Unseen", 2, "tf",
            "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nMany non-smokers die because of passive smoking. (পরোক্ষ ধূমপানের কারণে বহু অধূমপায়ী মারা যান।)",
            "State whether the statement is 'True' (T) or 'False' (F) and pick out suitable line(s) or phrase(s) from the passage in support of your answer:\nMany non-smokers die because of passive smoking.",
            "উত্তর: T (সত্য)\nSupporting Statement: \"...many non-smokers die because they are exposed to second-hand smoke.\"\n\nবাংলা ব্যাখ্যা: 'second-hand smoke' এবং 'passive smoking' (পরোক্ষ ধূমপান) একই অর্থবহ—অতএব বিবৃতিটি সত্য (T)।",
            "T (True)\nSupporting Statement: \"...many non-smokers die because they are exposed to second-hand smoke.\"",
            86, "High Priority",
            stepsBn=["প্রথম অনুচ্ছেদের শেষ বাক্যাংশে 'exposed to second-hand smoke' (= passive smoking)-এর কারণে বহু অধূমপায়ীর মৃত্যুর কথা বলা হয়েছে -> True (T)।"],
            stepsEn=["'Second-hand smoke' is synonymous with 'passive smoking', confirming the statement as True (T)."],
        ),
        make_q(
            Y, "3b-iii", "3B(iii)", "A-Unseen", 2, "tf",
            "অপঠিত অনুচ্ছেদ — সত্য/মিথ্যা ও সহায়ক বাক্য", "Unseen Passage — True/False with Supporting Statement",
            "বিবৃতিটি সত্য ('T') না মিথ্যা ('F') লেখো এবং অনুচ্ছেদ থেকে সহায়ক বাক্য উদ্ধৃত করো:\nOur future generations will be left in a dark and hopeless world due to smoking. (ধূমপানের ফলে আমাদের ভবিষ্যৎ প্রজন্মের জন্য এক অন্ধকার ও হতাশাজনক পৃথিবী পড়ে থাকবে।)",
            "State whether the statement is 'True' (T) or 'False' (F) and pick out suitable line(s) or phrase(s) from the passage in support of your answer:\nOur future generations will be left in a dark and hopeless world due to smoking.",
            "উত্তর: T (সত্য)\nSupporting Statement: \"This sure is a gloomy and cheerless world that we are leaving behind to our future generations.\"\n\nবাংলা ব্যাখ্যা: 'gloomy and cheerless' অর্থই হলো অন্ধকার ও হতাশাজনক ('dark and hopeless') -> বিবৃতিটি সত্য (T)।",
            "T (True)\nSupporting Statement: \"This sure is a gloomy and cheerless world that we are leaving behind to our future generations.\"",
            85, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদে 'a gloomy and cheerless world' কথাটি 'a dark and hopeless world'-এর সাথে পুরোপুরি মিলে যায় -> True (T)।"],
            stepsEn=["'Gloomy and cheerless world' directly matches 'dark and hopeless world' -> True (T)."],
        ),
        make_q(
            Y, "3c-i", "3C(i)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: How does a child imitate an elder smoking? (একটি শিশু কীভাবে বড়দের ধূমপানের অনুকরণ করে?)",
            "Answer the following question: How does a child imitate an elder smoking?",
            "ইংরেজি উত্তর: A child imitates an elder smoking by holding a pencil between his or her tiny fingers.\n\nবাংলা ব্যাখ্যা: একটি শিশু তার ছোট্ট আঙুলের মাঝে একটি পেনসিল ধরে বড়দের ধূমপানের অনুকরণ করে।",
            "A child imitates an elder smoking by holding a pencil between his or her tiny fingers.",
            82, "High Priority",
            stepsBn=["প্রথম অনুচ্ছেদের দ্বিতীয় বাক্য থেকে মূল পদ্ধতিটি ('by holding a pencil between his/her tiny fingers') Simple Present Tense-এ লেখো।"],
            stepsEn=["Answer directly in Simple Present from sentence 2: 'by holding a pencil between his or her tiny fingers'."],
        ),
        make_q(
            Y, "3c-ii", "3C(ii)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: Name some of the smoking-related diseases. (ধূমপানজনিত কয়েকটি রোগের নাম লেখো।)",
            "Answer the following question: Name some of the smoking-related diseases.",
            "ইংরেজি উত্তর: Some of the smoking-related diseases are cancer, heart disease, and chronic lung diseases.\n\nবাংলা ব্যাখ্যা: ধূমপানজনিত কয়েকটি রোগ হলো ক্যান্সার, হৃদরোগ এবং দীর্ঘস্থায়ী ফুসফুসের রোগ (chronic lung diseases)।",
            "Some of the smoking-related diseases are cancer, heart disease, and chronic lung diseases.",
            81, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদের প্রথম বাক্য থেকে তিনটি রোগের নামই (cancer, heart disease, chronic lung diseases) উল্লেখ করো।"],
            stepsEn=["List all three diseases stated in paragraph 2: cancer, heart disease, and chronic lung diseases."],
        ),
        make_q(
            Y, "3c-iii", "3C(iii)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: Why should urgent action be taken immediately to stop smoking? (ধূমপান বন্ধ করতে অবিলম্বে জরুরি পদক্ষেপ নেওয়া উচিত কেন?)",
            "Answer the following question: Why should urgent action be taken immediately to stop smoking?",
            "ইংরেজি উত্তর: Urgent action should be taken immediately to stop smoking because otherwise the annual death toll from tobacco could rise to more than eight million by 2030.\n\nবাংলা ব্যাখ্যা: অবিলম্বে জরুরি পদক্ষেপ না নিলে ২০৩০ সালের মধ্যে তামাকজনিত বার্ষিক মৃত্যুর সংখ্যা ৮০ লক্ষ ছাড়িয়ে যেতে পারে।",
            "Urgent action should be taken immediately to stop smoking because otherwise the annual death toll could rise to more than eight million by 2030.",
            85, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদে বিশেষজ্ঞদের সতর্কবাণী ('annual death toll could rise to more than eight million by 2030') স্পষ্টভাবে লেখো।"],
            stepsEn=["State the exact consequence given by experts in paragraph 2: the annual death toll could exceed eight million by 2030."],
        ),
        make_q(
            Y, "3c-iv", "3C(iv)", "A-Unseen", 2, "short",
            "অপঠিত অনুচ্ছেদ — সংক্ষিপ্ত প্রশ্নোত্তর", "Unseen Passage — Short Questions",
            "নিচের প্রশ্নটির উত্তর দাও: How can children be motivated to stay away from smoking? (শিশুদের কীভাবে ধূমপান থেকে দূরে থাকতে অনুপ্রাণিত করা যেতে পারে?)",
            "Answer the following question: How can children be motivated to stay away from smoking?",
            "ইংরেজি উত্তর: Children can be motivated to stay away from smoking by involving them in participatory school activities such as sports, drama, and story-telling sessions, where they themselves propagate the bad effects of smoking.\n\nবাংলা ব্যাখ্যা: বিদ্যালয়ে খেলাধুলা, নাটক এবং গল্প বলার আসরের মতো অংশগ্রহণমূলক কর্মকাণ্ডে যুক্ত করলে শিশুরা নিজেরাই ধূমপানের কুফল প্রচার করবে এবং তা থেকে দূরে থাকতে অনুপ্রাণিত হবে।",
            "Children can be motivated to stay away from smoking by involving them in participatory school activities like sports, drama, and story-telling sessions, where they themselves propagate its bad effects.",
            86, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদে ড. শ্যামা চোনার পরামর্শ (sports, drama, story-telling sessions এবং participatory learning) গুছিয়ে লেখো।"],
            stepsEn=["Combine Dr Shyama Chona's points from paragraph 3: involving children in sports, drama, and story-telling sessions as participatory learning."],
        ),

        # ================= SECTION B: GRAMMAR & VOCABULARY (20 Marks) =================
        make_q(
            Y, "4", "4", "B", 3, "grammar",
            "ব্যাকরণ — ক্রিয়ার সঠিক রূপ (Tense / Verb Forms)", "Grammar — Proper Forms of Verbs",
            "বন্ধনীর বিকল্পগুলি থেকে সঠিক ক্রিয়াপদ বেছে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nWhen Mrs Gupta __________ (return/returned/was returning) home she noticed at once that thieves __________ (enter/have entered/had entered) her house during her absence. The local police station __________ (had informed/was informed/was informing) immediately.",
            "Write the correct alternatives to fill in the blanks (1×3 = 3):\nWhen Mrs Gupta __________ (return/returned/was returning) home she noticed at once that thieves __________ (enter/have entered/had entered) her house during her absence. The local police station __________ (had informed/was informed/was informing) immediately.",
            "সঠিক উত্তর: (1) returned, (2) had entered, (3) was informed\n\nসম্পূর্ণ অনুচ্ছেদ: When Mrs Gupta **returned** home she noticed at once that thieves **had entered** her house during her absence. The local police station **was informed** immediately.\n(দ্রষ্টব্য: কিছু অনলাইন গাইডে ১ম শূন্যস্থানে 'was returning' লেখা থাকে, কিন্তু বাড়ি ফিরে পৌঁছানোর মুহূর্তেই ('returned') চুরি হয়ে গেছে তা লক্ষ্য করা যায়—তাই 'returned' ব্যাকরণগত ও যুক্তিগতভাবে সর্বাধিক শুদ্ধ।)",
            "(1) returned, (2) had entered, (3) was informed\n\nCompleted passage: When Mrs Gupta returned home she noticed at once that thieves had entered her house during her absence. The local police station was informed immediately.",
            94, "Must-Do Board Classic",
            stepsBn=[
                "প্রথম শূন্যস্থান — 'returned': বাড়ি ফিরে এসে ('returned') তিনি তৎক্ষণাৎ লক্ষ্য করলেন ('noticed') — পরপর দুটি অতীত ঘটনার প্রথমটিতে Simple Past 'returned' সবচেয়ে যথার্থ।",
                "দ্বিতীয় শূন্যস্থান — 'had entered': তিনি ফেরার আগেই চোরেরা ঘরে ঢুকে পড়েছিল; অতীতের দুটি ঘটনার মধ্যে আগের কাজটি Past Perfect ('had entered') হয়।",
                "তৃতীয় শূন্যস্থান — 'was informed': থানা নিজে খবর দেয়নি, থানাকে খবর দেওয়া হয়েছিল (Simple Past Passive Voice -> 'was informed')।"
            ],
            stepsEn=[
                "Blank 1 — 'returned': She noticed the burglary upon arriving back home (Simple Past 'returned' matches 'noticed at once').",
                "Blank 2 — 'had entered': Past Perfect denotes an action completed before another past event ('noticed').",
                "Blank 3 — 'was informed': Simple Past Passive voice because the police station received the report."
            ],
            examinerTipBn="৩য় শূন্যস্থানে 'The local police station' জড়/প্রতিষ্ঠান—তাই Active ('had informed') নয়, Passive Voice ('was informed') বসবে! ১ম শূন্যস্থানেও 'returned' অর্থগতভাবে সেরা।",
            examinerTipEn="Notice Passive Voice in Blank 3 ('was informed') and Past Perfect before Simple Past in Blank 2 ('had entered').",
            repeatedYears=[2017, 2019, 2022, 2023],
        ),
        make_q(
            Y, "5a", "5A", "B", 3, "grammar",
            "ব্যাকরণ — Articles ও Prepositions", "Grammar — Articles and Prepositions",
            "উপযুক্ত Article ও Preposition বসিয়ে শূন্যস্থান পূরণ করো (১×৩ = ৩):\nSunil, __________ young diver, jumped __________ the river and saved the child __________ drowning.",
            "Fill in the blanks with appropriate articles and prepositions (1×3 = 3):\nSunil, __________ young diver, jumped __________ the river and saved the child __________ drowning.",
            "সঠিক উত্তর: (1) a, (2) into, (3) from\n\nসম্পূর্ণ বাক্য: Sunil, **a** young diver, jumped **into** the river and saved the child **from** drowning.",
            "(1) a, (2) into, (3) from\n\nCompleted sentence: Sunil, a young diver, jumped into the river and saved the child from drowning.",
            92, "Must-Do Board Classic",
            stepsBn=[
                "প্রথম শূন্যস্থান — 'a': 'young' ব্যঞ্জনধ্বনি (consonant sound /j/) দিয়ে শুরু হওয়ায় একবচন Noun-এর আগে 'a' বসে।",
                "দ্বিতীয় শূন্যস্থান — 'into': বাইরে থেকে ভেতরের দিকে গতিশীল ঝাঁপ বোঝাতে 'jump into' বসে ('in' স্থিতি বোঝায়, গতি নয়)।",
                "তৃতীয় শূন্যস্থান — 'from': বিপদ থেকে রক্ষা করা অর্থে Appropriate Preposition হলো 'save someone from something'।"
            ],
            stepsEn=[
                "Blank 1 — 'a': Indefinite article before consonant sound 'young'.",
                "Blank 2 — 'into': Preposition of inward motion ('jumped into the river', not 'in').",
                "Blank 3 — 'from': Fixed collocation 'save (someone) from (danger/drowning)'."
            ],
            examinerTipBn="'in' (ভেতরে স্থির থাকা) বনাম 'into' (বাইরে থেকে ভেতরে গতিশীল প্রবেশ) এবং 'save ... from' — মাধ্যমিকে প্রায় প্রতি বছর এই নিয়ম থেকে প্রশ্ন আসে!",
            examinerTipEn="Use 'into' for motion entering water ('jumped into the river') and 'from' with 'save' ('saved ... from drowning').",
            repeatedYears=[2017, 2018, 2019, 2020, 2022],
        ),
        make_q(
            Y, "5b-i", "5B(i)", "B", 1, "grammar",
            "ব্যাকরণ — Voice Change (বাচ্য পরিবর্তন)", "Grammar — Voice Change",
            "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\nHe has worked out the answer carefully. (Change the voice / বাচ্য পরিবর্তন করো)",
            "Rewrite the following sentence according to the instruction given in brackets:\nHe has worked out the answer carefully. (Change the voice)",
            "ইংরেজি উত্তর: The answer has been worked out carefully by him.\n\nবাংলা ব্যাখ্যা: বাক্যটি Present Perfect Tense-এ আছে (has + V3)। Passive নিয়ম: Object ('The answer') + has been + V3 ('worked out') + carefully + by him।",
            "The answer has been worked out carefully by him.",
            93, "Must-Do Board Classic",
            stepsBn=[
                "Tense: Present Perfect ('has worked out') -> Passive-এ 'has/have + been + V3' বসে।",
                "Phrasal verb 'worked out'-এর 'out' অংশটি কখনোই বাদ দেবে না: 'The answer has been worked out carefully by him.'"
            ],
            stepsEn=[
                "Apply Present Perfect Passive ('has been + past participle') while preserving the particle 'out' of 'worked out'."
            ],
            examinerTipBn="Phrasal verb ('work out')-এর Voice Change করার সময় 'out' preposition-টি অবশ্যই ধরে রাখবে—বাদ দিলে নম্বর কাটা যায়!",
            examinerTipEn="Never drop the particle 'out' when passivizing the phrasal verb 'work out'.",
            repeatedYears=[2017, 2018, 2019, 2020, 2022, 2023],
        ),
        make_q(
            Y, "5b-ii", "5B(ii)", "B", 1, "grammar",
            "ব্যাকরণ — বাক্য সংযোজন (Adverb Clause)", "Grammar — Joining using an Adverb Clause",
            "নির্দেশানুযায়ী বাক্য দুটিকে যুক্ত করো:\nYou do not take care of your health. You may fall ill. (Join into a single sentence using an adverb clause / Adverb Clause ব্যবহার করে একটি বাক্যে যুক্ত করো)",
            "Rewrite the following sentences according to the instruction given in brackets:\nYou do not take care of your health. You may fall ill. (Join into a single sentence using an adverb clause)",
            "ইংরেজি উত্তর: If you do not take care of your health, you may fall ill. (অথবা: Unless you take care of your health, you may fall ill.)\n\nবাংলা ব্যাখ্যা: শর্তসূচক Adverb Clause of Condition গড়তে 'If' (অথবা 'Unless', যাতে 'do not' উঠে যায়) ব্যবহার করা হয়।",
            "If you do not take care of your health, you may fall ill. (Also acceptable: Unless you take care of your health, you may fall ill.)",
            92, "Must-Do Board Classic",
            stepsBn=[
                "প্রথম বাক্যটি শর্ত (condition) এবং দ্বিতীয়টি তার সম্ভাব্য ফল।",
                "'If' বসিয়ে সহজ উত্তর: 'If you do not take care of your health, you may fall ill.'",
                "'Unless' বসালে 'not' বাদ দিতে হয়: 'Unless you take care of your health, you may fall ill.' (কখনোই 'Unless you do not...' লিখবে না!)"
            ],
            stepsEn=[
                "Introduce an adverb clause of condition with 'If' ('If you do not...') or 'Unless' ('Unless you take care...')."
            ],
            examinerTipBn="'Unless' নিজেই নাবোধক (If...not), তাই 'Unless' ব্যবহার করলে কখনোই 'do not' রাখবে না! সবচেয়ে নিরাপদ উত্তর: 'If you do not take care of your health, you may fall ill.'",
            examinerTipEn="Avoid double negation with 'unless' (never 'Unless you do not...'); 'If you do not...' is the cleanest board answer.",
            repeatedYears=[2017, 2019],
        ),
        make_q(
            Y, "5b-iii", "5B(iii)", "B", 1, "grammar",
            "ব্যাকরণ — Narration Change (উক্তি পরিবর্তন)", "Grammar — Narration Change",
            "নির্দেশানুযায়ী বাক্যটি রূপান্তর করো:\n\"What have you written, Sachin?\" the teacher said. (Change into Indirect Speech / পরোক্ষ উক্তিতে পরিবর্তন করো)",
            "Rewrite the following sentence according to the instruction given in brackets:\n\"What have you written, Sachin?\" the teacher said. (Change into Indirect Speech)",
            "ইংরেজি উত্তর: The teacher asked Sachin what he had written.\n\nবাংলা ব্যাখ্যা: সম্বোধন পদ 'Sachin'-কে Reporting verb 'asked'-এর Object বানাতে হবে, Wh-word 'what' Linker থাকবে, Present Perfect ('have written') বদলে Past Perfect ('had written') হবে এবং Assertive ক্রম ('what he had written.') বসবে।",
            "The teacher asked Sachin what he had written.",
            95, "Must-Do Board Classic",
            stepsBn=[
                "Reporting verb: 'the teacher said' -> 'The teacher asked Sachin' (ভেতরের Vocative 'Sachin' বাইরে object হলো)।",
                "Linker: 'what'; Pronoun ও Tense: 'you' -> 'he', 'have written' -> 'had written'।",
                "Assertive ক্রম ও পূর্ণচ্ছেদ: 'The teacher asked Sachin what he had written.'"
            ],
            stepsEn=[
                "Bring vocative 'Sachin' outside as object of 'asked', retain 'what', shift Present Perfect 'have written' to Past Perfect 'had written', and end with a full stop."
            ],
            repeatedYears=[2017, 2018, 2019, 2022, 2023],
        ),
        make_q(
            Y, "5c-i", "5C(i)", "B", 1, "grammar",
            "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
            "প্রদত্ত তালিকা [look into, come by, look for, give up] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দটির পরিবর্তে বসাও:\nKshudiram **sacrificed** his life for his motherland.",
            "Choose the correct phrasal verb from the list [look into, come by, look for, give up] to replace the underlined/bold word (changing form where necessary):\nKshudiram **sacrificed** his life for his motherland.",
            "সঠিক উত্তর: gave up\n\nবাংলা ব্যাখ্যা: 'give up' অর্থ উৎসর্গ বা ত্যাগ করা (sacrifice / abandon)। 'sacrificed' Simple Past Tense-এ থাকায় উত্তর হবে 'gave up'।",
            "gave up",
            96, "Must-Do Board Classic",
            stepsBn=[
                "অর্থ মেলানো: give up = উৎসর্গ করা / ত্যাগ করা (sacrifice)।",
                "Tense মেলানো: 'sacrificed' (V2) -> 'gave up'।"
            ],
            stepsEn=["'Give up' = 'sacrifice'; match Past Tense 'sacrificed' -> 'gave up'."],
            repeatedYears=[2018, 2019, 2023, 2026],
        ),
        make_q(
            Y, "5c-ii", "5C(ii)", "B", 1, "grammar",
            "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
            "প্রদত্ত তালিকা [look into, come by, look for, give up] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দটির পরিবর্তে বসাও:\nPolice is **investigating** the case.",
            "Choose the correct phrasal verb from the list [look into, come by, look for, give up] to replace the underlined/bold word (changing form where necessary):\nPolice is **investigating** the case.",
            "সঠিক উত্তর: looking into\n\nবাংলা ব্যাখ্যা: 'look into' অর্থ তদন্ত করা (investigate)। মূল ক্রিয়া 'investigating' Present Participle (-ing) রূপে থাকায় উত্তর হবে 'looking into'।",
            "looking into",
            91, "Must-Do Board Classic",
            stepsBn=[
                "অর্থ মেলানো: look into = তদন্ত করা (investigate)।",
                "রূপ মেলানো: 'investigating' (-ing রূপ) -> 'looking into'।"
            ],
            stepsEn=["'Look into' = 'investigate'; preserve the -ing form -> 'looking into'."],
            repeatedYears=[2019],
        ),
        make_q(
            Y, "5c-iii", "5C(iii)", "B", 1, "grammar",
            "ব্যাকরণ — Phrasal Verbs", "Grammar — Phrasal Verbs",
            "প্রদত্ত তালিকা [look into, come by, look for, give up] থেকে সঠিক Phrasal Verb বেছে নিম্নরেখ শব্দটির পরিবর্তে বসাও:\nI am trying to **find** a job.",
            "Choose the correct phrasal verb from the list [look into, come by, look for, give up] to replace the underlined/bold word (changing form where necessary):\nI am trying to **find** a job.",
            "সঠিক উত্তর: look for\n\nবাংলা ব্যাখ্যা: 'look for' অর্থ খোঁজা (search for / try to find)। 'trying to'-এর পর Infinitive হিসেবে ক্রিয়ার মূল রূপ (V1) বসে, তাই 'look for' হবে ('looking for' নয়!)।",
            "look for",
            93, "Must-Do Board Classic",
            stepsBn=[
                "অর্থ মেলানো: look for = খোঁজা (find / search for); come by = পেয়ে যাওয়া (অতিরিক্ত)।",
                "রূপ মেলানো: 'to + find' (Infinitive V1) -> 'look for'।"
            ],
            stepsEn=["'Look for' replaces 'find' in 'trying to find'; after infinitive marker 'to', use base form 'look for' (not 'looking for')."],
            examinerTipBn="সতর্কতা: 'I am trying' দেখে ভুলেও 'looking for' লিখবে না! নিম্নরেখ শব্দ 'find' বসেছে 'to'-এর পরে, তাই মূল রূপ 'look for'-ই সঠিক!",
            examinerTipEn="Do not get fooled by 'am trying'—the underlined word 'find' follows 'to', so base form 'look for' is required.",
            repeatedYears=[2019],
        ),
        make_q(
            Y, "6-i", "6(i)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(i) imitate (অনুকরণ করা)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(i) imitate",
            "সঠিক উত্তর: emulate (অনুকরণ করা) — অনুচ্ছেদের প্রথম বাক্য: 'children generally emulate the adults'.",
            "emulate",
            88, "High Priority",
            stepsBn=["৩ নম্বর অনুচ্ছেদের প্রথম বাক্যেই আছে: 'children generally emulate the adults' — 'emulate' অর্থ imitate (অনুকরণ করা)।"],
            stepsEn=["Sentence 1 of Q3 contains 'emulate', directly meaning 'imitate'."],
        ),
        make_q(
            Y, "6-ii", "6(ii)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(ii) increase rapidly (দ্রুত বৃদ্ধি পাওয়া)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(ii) increase rapidly",
            "সঠিক উত্তর: escalate (দ্রুত বেড়ে যাওয়া) — অনুচ্ছেদের বাক্য: 'Experimentation by children can rapidly escalate into heavy smoking.'",
            "escalate",
            89, "High Priority",
            stepsBn=["দ্বিতীয় অনুচ্ছেদে আছে: 'rapidly escalate into heavy smoking' — 'escalate' অর্থ দ্রুত বৃদ্ধি পাওয়া বা তীব্রতর হওয়া।"],
            stepsEn=["Paragraph 2 of Q3 uses 'escalate', meaning 'increase rapidly'."],
        ),
        make_q(
            Y, "6-iii", "6(iii)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iii) discourage (নিরুৎসাহিত করা)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iii) discourage",
            "সঠিক উত্তর: dissuades (অনুচ্ছেদের হুবহু রূপ; মূল শব্দ: dissuade) — বাক্যাংশ: 'it dissuades kids from smoking'.",
            "dissuades (base form: dissuade)",
            88, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদে আছে: 'because it dissuades kids from smoking' — 'dissuade' অর্থ নিরুৎসাহিত করা বা বিরত করা (discourage)।"],
            stepsEn=["Paragraph 3 contains 'dissuades' (base verb 'dissuade'), meaning 'discourage'."],
        ),
        make_q(
            Y, "6-iv", "6(iv)", "B", 2, "vsa",
            "শব্দভাণ্ডার — অপঠিত অনুচ্ছেদ থেকে সমার্থক শব্দ", "Vocabulary — Words from Unseen Passage (Q3)",
            "৩ নম্বর প্রশ্নের অপঠিত অনুচ্ছেদ থেকে নিচের অর্থটির সমার্থক শব্দটি খুঁজে লেখো:\n(iv) spread and promote an idea widely (কোনো ধারণা ব্যাপকভাবে প্রচার করা)",
            "Find out the word from the unseen passage in Question No. 3 matching the given meaning:\n(iv) spread and promote an idea widely",
            "সঠিক উত্তর: propagate (ব্যাপকভাবে প্রচার করা) — অনুচ্ছেদের বাক্যাংশ: 'when they themselves propagate its bad effects'.",
            "propagate",
            87, "High Priority",
            stepsBn=["তৃতীয় অনুচ্ছেদে আছে: 'when they themselves propagate its bad effects' — 'propagate' অর্থ কোনো ধারণা ব্যাপকভাবে প্রচার করা।"],
            stepsEn=["Paragraph 3 uses 'propagate', matching 'spread and promote an idea widely'."],
        ),

        # ================= SECTION C: WRITING SKILLS (30 Marks) =================
        make_q(
            Y, "7", "7", "C", 10, "writing",
            "লিখন দক্ষতা — গল্প লিখন (Story Writing)", "Writing Skills — Story Writing",
            "নিচের সংকেতগুলির সাহায্যে একটি গল্প (১০০ শব্দের মধ্যে) লেখো এবং একটি উপযুক্ত শিরোনাম দাও:\n[Three children collecting green mangoes near railway track — one sees a crack on rails — hears a train coming — senses danger — tears his red shirt — three pieces — waves like flags — driver stops — accident avoided — children rewarded]",
            "Write a story (within 100 words) using the given hints. Give a title to the story:\n[Three children collecting green mangoes near railway track — one sees a crack on rails — hears a train coming — senses danger — tears his red shirt — three pieces — waves like flags — driver stops — accident avoided — children rewarded]",
            "বাংলা নির্দেশিকা ও কাঠামো:\n• শিরোনাম (Title): Presence of Mind Saves a Train (অথবা Three Brave Children)।\n• কাল (Tense): পুরো গল্পটি Past Tense-এ ধারাবাহিকভাবে লেখো।\n• জরুরি শব্দভাণ্ডার: noticed a wide crack (বড় ফাটল দেখতে পেল), oncoming express train (আগমনরত এক্সপ্রেস ট্রেন), presence of mind (উপস্থিত বুদ্ধি), averted a major disaster (বড় দুর্ঘটনা এড়ানো গেল), railway authorities (রেল কর্তৃপক্ষ)।\n\nআদর্শ ইংরেজি উত্তর (Model Story):\nPresence of Mind Saves a Train\n\nOne hot summer afternoon, three village children were collecting green mangoes from an orchard near a railway track. Suddenly, one of them noticed a wide crack on the iron rails. Moments later, they heard the rumble of an approaching passenger train and immediately sensed imminent danger. Showing remarkable presence of mind, the eldest boy quickly tore his bright red shirt into three pieces and handed one to each of his friends.\n\nStanding at a safe distance beside the track, all three children began waving the red pieces like danger flags. Seeing the frantic red signals, the alert train driver applied the emergency brakes and brought the train to a screeching halt just before the cracked rail. Thus, a major tragedy was averted, and the railway authorities proudly rewarded the brave children for their courage and quick wit.",
            "Presence of Mind Saves a Train\n\nOne hot summer afternoon, three village children were collecting green mangoes from an orchard near a railway track. Suddenly, one of them noticed a wide crack on the iron rails. Moments later, they heard the rumble of an approaching passenger train and immediately sensed imminent danger. Showing remarkable presence of mind, the eldest boy quickly tore his bright red shirt into three pieces and handed one to each of his friends.\n\nStanding at a safe distance beside the track, all three children began waving the red pieces like danger flags. Seeing the frantic red signals, the alert train driver applied the emergency brakes and brought the train to a screeching halt just before the cracked rail. Thus, a major tragedy was averted, and the railway authorities proudly rewarded the brave children for their courage and quick wit.",
            94, "Must-Do Board Classic",
            stepsBn=[
                "উপযুক্ত শিরোনাম দিয়ে রেললাইনের ধারে তিন শিশুর কাঁচা আম কুড়ানোর দৃশ্য দিয়ে গল্প শুরু করো।",
                "রেললাইনে ফাটল দেখা, ট্রেনের শব্দ শোনা ও বিপদ আঁচ করে লাল জামা তিন টুকরো করার দ্রুত বুদ্ধির বর্ণনা দাও।",
                "লাল পতাকার মতো ওড়ানো, চালকের ট্রেন থামানো, দুর্ঘটনা এড়ানো এবং শিশুদের পুরস্কৃত হওয়ার কথা দিয়ে গল্প শেষ করো।"
            ],
            stepsEn=[
                "Add an impactful title and build suspense cleanly in Past Tense.",
                "Cover every hint sequentially and conclude with the children's reward."
            ],
            examinerTipBn="প্রতিটি সংকেত যেন গল্পে স্বাভাবিকভাবে যুক্ত থাকে এবং শিরোনাম দিতে কখনোই ভুলবে না!",
            examinerTipEn="Ensure every hint—including tearing the red shirt into three pieces—appears naturally in the narrative.",
            repeatedYears=[2017, 2019, 2022, 2026],
        ),
        make_q(
            Y, "8", "8", "C", 10, "writing",
            "লিখন দক্ষতা — সম্পাদকীয় পত্র (Editorial Letter)", "Writing Skills — Letter to the Editor",
            "প্লাস্টিক ক্যারিব্যাগ কেন নিষিদ্ধ করা উচিত তার কারণ উল্লেখ করে একটি ইংরেজি দৈনিক পত্রিকার সম্পাদকের কাছে চিঠি (১০০ শব্দের মধ্যে) লেখো:\n[Large scale use of plastic carry bags — choking sewerage system — waterlogging on roads — drains overflowing — pollution of land and ocean — must be banned to save environment — use of substitutes like jute bags and paper bags]",
            "Write a letter (within 100 words) to the editor of an English daily stating reasons why plastic carry bags should be banned. Your letter may include the following points:\n[Large scale use of plastic carry bags — choking sewerage system — waterlogging on roads — drains overflowing — pollution of land and ocean — must be banned to save environment — use of substitutes like jute bags and paper bags]",
            "বাংলা নির্দেশিকা ও কাঠামো (WBBSE Editorial Letter Format):\n• প্রাপক: To / The Editor / The Statesman বা The Telegraph (অবশ্যই ইংরেজি দৈনিক!) / কলকাতার ঠিকানা।\n• Subject: Urgent need to ban plastic carry bags।\n• মূল অংশ: (১) প্লাস্টিকের ব্যাপক ব্যবহার, নর্দমা বন্ধ হওয়া, রাস্তায় জল জমা ও স্থল-সমুদ্র দূষণ, (২) পরিবেশ বাঁচাতে কঠোর নিষেধাজ্ঞা এবং পাট ও কাগজের ব্যাগ (eco-friendly substitutes) ব্যবহারের আবেদন।\n• সমাপ্তি: 'Thanking you,' -> 'Yours faithfully,' -> নিজের নাম, ঠিকানা ও তারিখ।\n\nআদর্শ ইংরেজি উত্তর (Model Editorial Letter):\nTo\nThe Editor\nThe Telegraph\n6, Prafulla Sarkar Street\nKolkata – 700001\n\nSubject: Urgent need to ban plastic carry bags\n\nSir,\n\nThrough the columns of your esteemed daily, I wish to express my deep concern over the indiscriminate, large-scale use of plastic carry bags. Being non-biodegradable, discarded plastic bags choke the sewerage system, causing drains to overflow and leading to severe waterlogging on roads during the monsoon. Worse still, plastic waste severely pollutes both land and oceans, threatening soil fertility and aquatic life.\n\nTo save our environment from ecological disaster, the government must enforce a complete ban on plastic carry bags immediately. Citizens should also adopt eco-friendly substitutes like jute bags, cloth bags, and paper bags in daily life.\n\nThanking you,\n\nYours faithfully,\nRituparna Das\n12, Station Road, Barrackpore\nNorth 24 Parganas – 700120\nDate: 20th February, 2019",
            "To\nThe Editor\nThe Telegraph\n6, Prafulla Sarkar Street\nKolkata – 700001\n\nSubject: Urgent need to ban plastic carry bags\n\nSir,\n\nThrough the columns of your esteemed daily, I wish to express my deep concern over the indiscriminate, large-scale use of plastic carry bags. Being non-biodegradable, discarded plastic bags choke the sewerage system, causing drains to overflow and leading to severe waterlogging on roads during the monsoon. Worse still, plastic waste severely pollutes both land and oceans, threatening soil fertility and aquatic life.\n\nTo save our environment from ecological disaster, the government must enforce a complete ban on plastic carry bags immediately. Citizens should also adopt eco-friendly substitutes like jute bags, cloth bags, and paper bags in daily life.\n\nThanking you,\n\nYours faithfully,\nRituparna Das\n12, Station Road, Barrackpore\nNorth 24 Parganas – 700120\nDate: 20th February, 2019",
            96, "Must-Do Board Classic",
            stepsBn=[
                "ইংরেজি দৈনিক (The Telegraph / The Statesman) ও Subject লাইন সঠিকভাবে লেখো।",
                "প্রথম অনুচ্ছেদে নর্দমা বন্ধ হওয়া, জল জমা, ড্রেন উপচে পড়া এবং মাটি ও সমুদ্র দূষণের কথা লেখো।",
                "দ্বিতীয় অনুচ্ছেদে নিষেধাজ্ঞার দাবি এবং পাট ও কাগজের ব্যাগের বিকল্প ব্যবহারের পরামর্শ দিয়ে 'Yours faithfully,'-সহ শেষ করো।"
            ],
            stepsEn=[
                "Use standard WBBSE Editorial Letter format addressed to an English daily.",
                "Integrate all 7 hints smoothly across two concise paragraphs."
            ],
            examinerTipBn="চিঠির শেষে 'Yours faithfully,' (apostrophe ছাড়া 'Yours'!) এবং নিজের নাম, ঠিকানা ও তারিখ দিতে ভুলবে না।",
            examinerTipEn="Never write an apostrophe in 'Yours faithfully,' and always include sender's name, address, and date.",
            repeatedYears=[2019, 2023, 2025],
        ),
        make_q(
            Y, "9", "9", "C", 10, "writing",
            "লিখন দক্ষতা — বিজ্ঞপ্তি লিখন (Notice Writing)", "Writing Skills — Notice Writing",
            "তোমাদের বিদ্যালয় একটি আন্তঃবিদ্যালয় নাট্য প্রতিযোগিতার আয়োজন করতে চলেছে। মনে করো তুমি তোমার বিদ্যালয়ের কালচারাল সেক্রেটারি (Cultural Secretary)। ছাত্রছাত্রীদের প্রতিযোগিতায় অংশগ্রহণের আহ্বান জানিয়ে একটি নোটিশ (১০০ শব্দের মধ্যে) লেখো। প্রতিযোগিতার তারিখ, সময় ও স্থান উল্লেখ করো। নোটিশটি অবশ্যই প্রধান শিক্ষক/প্রধান শিক্ষিকা কর্তৃক প্রতিস্বাক্ষরিত (countersigned) হতে হবে।",
            "Your school is going to host an inter-school drama competition. Suppose you are the Cultural Secretary of your school. Write a notice (within 100 words) calling students to participate in the competition. Mention the time, date and venue of the competition. Your notice should be countersigned by the Headmistress / Headmaster of your school.",
            "বাংলা নির্দেশিকা ও কাঠামো (WBBSE Notice Format — পূর্ণ ১০ নম্বর পাওয়ার চাবিকাঠি):\n• উপরে মাঝখানে বড় অক্ষরে বিদ্যালয়ের নাম, তার নিচে 'NOTICE', বামদিকে Ref. No. এবং ডানদিকে Date।\n• মাঝখানে সুস্পষ্ট শিরোনাম (Heading): Inter-School Drama Competition।\n• মূল অংশে অবশ্যই থাকবে: অনুষ্ঠানের তারিখ (Date), সময় (Time), স্থান (Venue), কীভাবে ও কার কাছে কবে নাগাদ নাম জমা দিতে হবে।\n• নিচে ডানদিকে নিজের নাম ও পদবি ('Cultural Secretary') এবং বামদিকে অবশ্যই 'Countersigned by / Headmaster' (প্রশ্নে স্পষ্ট নির্দেশ আছে!)।\n\nআদর্শ ইংরেজি উত্তর (Model Notice):\nABC HIGH SCHOOL\nNOTICE\n\nRef. No.: CC/2019/12                                        Date: 20th February, 2019\n\nInter-School Drama Competition\n\nAll students are hereby informed that our school is going to host an Inter-School Drama Competition on 15th March, 2019, from 11:00 a.m. onwards in the School Auditorium. Ten reputed schools of our district will take part in this cultural event.\n\nWilling students from Classes VIII to XII who wish to represent our school team are requested to submit their names to the undersigned by 28th February, 2019, for audition and rehearsal. Each drama will have a maximum duration of twenty minutes. For further details, students may contact the Cultural Committee.\n\nCountersigned by                                                Sd/-\nHeadmaster                                                       Sayan Chatterjee\nABC High School                                                  Cultural Secretary\n                                                                 ABC High School",
            "ABC HIGH SCHOOL\nNOTICE\n\nRef. No.: CC/2019/12                                        Date: 20th February, 2019\n\nInter-School Drama Competition\n\nAll students are hereby informed that our school is going to host an Inter-School Drama Competition on 15th March, 2019, from 11:00 a.m. onwards in the School Auditorium. Ten reputed schools of our district will take part in this cultural event.\n\nWilling students from Classes VIII to XII who wish to represent our school team are requested to submit their names to the undersigned by 28th February, 2019, for audition and rehearsal. Each drama will have a maximum duration of twenty minutes. For further details, students may contact the Cultural Committee.\n\nCountersigned by                                                Sd/-\nHeadmaster                                                       Sayan Chatterjee\nABC High School                                                  Cultural Secretary\n                                                                 ABC High School",
            95, "Must-Do Board Classic",
            stepsBn=[
                "একটি বক্সের ভেতরে বিদ্যালয়ের নাম, 'NOTICE', Ref. No., Date এবং Heading লেখো।",
                "প্রতিযোগিতার তারিখ (Date), সময় (Time) এবং স্থান (Venue) স্পষ্টভাবে উল্লেখ করো।",
                "নাম জমা দেওয়ার শেষ তারিখ ('to the undersigned by...') এবং নিচে ডানদিকে Cultural Secretary ও বামদিকে 'Countersigned by Headmaster' অবশ্যই লেখো।"
            ],
            stepsEn=[
                "Follow official WBBSE Notice layout: School Name, NOTICE, Ref. No., Date, Heading, body with Date/Time/Venue & registration deadline, Cultural Secretary signature (right), and Headmaster's countersignature (left)."
            ],
            examinerTipBn="খেয়াল রেখো: বিজ্ঞপ্তির তারিখ (Date of Notice) < নাম জমা দেওয়ার শেষ তারিখ < প্রতিযোগিতার তারিখ — তারিখগুলির এই ক্রম ঠিক না থাকলে নম্বর কাটা যায়! আর 'Countersigned by Headmaster' লিখতে একদম ভুলবে না।",
            examinerTipEn="Ensure chronological date logic (Notice Date < Submission Deadline < Event Date) and include the mandatory Headmaster's countersignature.",
            repeatedYears=[2019, 2022, 2024, 2026],
        ),
    ]
    return make_paper(Y, qs)
