# -*- coding: utf-8 -*-
"""WBBSE Madhyamik 2026 Life Science (জীবনবিজ্ঞান ও পরিবেশ) — Complete Authentic Solved Paper."""

CH1 = ("জীবজগতে নিয়ন্ত্রণ ও সমন্বয়", "Control and Coordination in Living Organisms")
CH2 = ("জীবনের প্রবহমানতা", "Continuity of Life")
CH3 = ("বংশগতি এবং কয়েকটি সাধারণ জিনগত রোগ", "Heredity and Some Common Genetic Diseases")
CH4 = ("অভিব্যক্তি ও অভিযোজন", "Evolution and Adaptation")
CH5 = ("পরিবেশ, তার সম্পদ এবং তাদের সংরক্ষণ", "Environment, its Resources and their Conservation")

GRP_A = ("A", "বিভাগ 'ক' — বহুবিকল্পীয় প্রশ্ন (MCQ)", "Group A — Multiple Choice Questions (MCQ)")
GRP_B = ("B", "বিভাগ 'খ' — অতি সংক্ষিপ্ত প্রশ্ন (VSA)", "Group B — Very Short Answer Questions (VSA)")
GRP_C = ("C", "বিভাগ 'গ' — সংক্ষিপ্ত উত্তরভিত্তিক প্রশ্ন (SA)", "Group C — Short Answer Questions (SA)")
GRP_D = ("D", "বিভাগ 'ঘ' — দীর্ঘ উত্তরভিত্তিক ও চিত্রাঙ্কন প্রশ্ন (LA)", "Group D — Long Answer & Diagram Questions (LA)")


def _q(slug, qno, grp, marks, qtype, ch, q_bn, q_en, a_bn, a_en,
       score, tier, repeated=None, steps_bn=None, steps_en=None,
       tip_bn=None, tip_en=None, opts_bn=None, opts_en=None, ci=None,
       table=None, diagram=None):
    d = {
        "id": f"pyq-ls-2026-{slug}",
        "qNo": qno,
        "group": grp[0],
        "groupTitleBn": grp[1],
        "groupTitleEn": grp[2],
        "marks": marks,
        "type": qtype,
        "topicBn": ch[0],
        "topicEn": ch[1],
        "questionBn": q_bn,
        "questionEn": q_en,
        "answerBn": a_bn,
        "answerEn": a_en,
        "importanceScore": score,
        "importanceTier": tier,
    }
    if opts_bn is not None:
        d["optionsBn"] = opts_bn
        d["optionsEn"] = opts_en
        d["correctOptionIndex"] = ci
    if steps_bn:
        d["stepsBn"] = steps_bn
    if steps_en:
        d["stepsEn"] = steps_en
    if tip_bn:
        d["examinerTipBn"] = tip_bn
    if tip_en:
        d["examinerTipEn"] = tip_en
    if repeated:
        d["repeatedYears"] = repeated
    if table:
        d["tableData"] = table
    if diagram:
        d["diagram"] = diagram
    return d


def build_2026():
    questions = [
        # ================= GROUP A: 15 MCQs =================
        _q(
            "1.1", "1.1", GRP_A, 1, "mcq", CH1,
            "নিচের কোন জোড়টি সঠিক নয়?",
            "Which of the following pairs is NOT correct?",
            "(গ) সুষুম্নাশীর্ষক — ভারসাম্য রক্ষা",
            "(c) Medulla oblongata — Maintenance of body balance",
            91, "Must-Do Board Classic", [2019, 2025, 2026],
            opts_bn=[
                "গুরুমস্তিষ্ক — স্মৃতি",
                "হাইপোথ্যালামাস — দেহের উষ্ণতা নিয়ন্ত্রণ",
                "সুষুম্নাশীর্ষক — ভারসাম্য রক্ষা",
                "পন্‌স — মূত্রত্যাগ নিয়ন্ত্রণ",
            ],
            opts_en=[
                "Cerebrum — Memory",
                "Hypothalamus — Regulation of body temperature",
                "Medulla oblongata — Maintenance of body balance",
                "Pons — Regulation of micturition",
            ],
            ci=2,
            steps_bn=[
                "দেহের ভারসাম্য রক্ষা করে লঘুমস্তিষ্ক (সেরিবেলাম); সুষুম্নাশীর্ষক (মেডালা অবলংগাটা) হৃৎস্পন্দন, শ্বাসক্রিয়া ও গলাধঃকরণ নিয়ন্ত্রণ করে।",
            ],
            steps_en=[
                "Body balance is maintained by the cerebellum; the medulla oblongata regulates vital functions like heartbeat, breathing, and swallowing.",
            ],
        ),
        _q(
            "1.2", "1.2", GRP_A, 1, "mcq", CH1,
            "কাজের প্রকৃতি অনুযায়ী অপটিক, ভেগাস ও ট্রকলিয়ার স্নায়ু হলো যথাক্রমে —",
            "According to the nature of function, optic, vagus, and trochlear nerves are respectively —",
            "(খ) সংজ্ঞাবহ, মিশ্র, আজ্ঞাবহ",
            "(b) Sensory, Mixed, Motor",
            90, "Must-Do Board Classic", [2018, 2026],
            opts_bn=[
                "মিশ্র, আজ্ঞাবহ, সংজ্ঞাবহ",
                "সংজ্ঞাবহ, মিশ্র, আজ্ঞাবহ",
                "আজ্ঞাবহ, সংজ্ঞাবহ, মিশ্র",
                "মিশ্র, সংজ্ঞাবহ, মিশ্র",
            ],
            opts_en=[
                "Mixed, Motor, Sensory",
                "Sensory, Mixed, Motor",
                "Motor, Sensory, Mixed",
                "Mixed, Sensory, Mixed",
            ],
            ci=1,
            steps_bn=[
                "অপটিক (২য় করোটি স্নায়ু) = সংজ্ঞাবহ (দৃষ্টি); ভেগাস (১০ম করোটি স্নায়ু) = মিশ্র; ট্রকলিয়ার (৪র্থ করোটি স্নায়ু) = আজ্ঞাবহ (অক্ষিগোলকের চলন)।",
            ],
            steps_en=[
                "Optic (CN II) = Sensory (vision); Vagus (CN X) = Mixed; Trochlear (CN IV) = Motor (eye muscle movement).",
            ],
        ),
        _q(
            "1.3", "1.3", GRP_A, 1, "mcq", CH1,
            "A-স্তম্ভে দেওয়া শব্দগুলির সঙ্গে B-স্তম্ভে দেওয়া বাক্যাংশগুলি মেলাও (B-স্তম্ভে একটি অতিরিক্ত বাক্যাংশ দেওয়া আছে):\n"
            "i. ফোটোন্যাস্টিক চলন | a. লজ্জাবতীর পাতা স্পর্শ করলে মুদে যায়।\n"
            "ii. থার্মোন্যাস্টিক চলন | b. সূর্যমুখীর ফুল তীব্র আলোতে ফোটে।\n"
            "iii. সিসমোন্যাস্টিক চলন | c. সূর্যশিশিরের পাতার রোম পোকার দেহের রাসায়নিক পদার্থের প্রভাবে বেঁকে গিয়ে পোকাটিকে আঁকড়ে ধরে।\n"
            "iv. কেমোন্যাস্টিক চলন | d. টিউলিপ ফুল বেশি উষ্ণতায় ফোটে।\n"
            "                       | e. গাছের মূল জলের দিকে এগিয়ে যায়।",
            "Match Column A with Column B (Column B has one extra phrase):\n"
            "i. Photonastic movement | a. Touch-me-not leaves droop on touch.\n"
            "ii. Thermonastic movement | b. Sunflower blooms in bright light.\n"
            "iii. Seismonastic movement | c. Tentacles of sundew leaf bend around an insect due to chemical stimulus.\n"
            "iv. Chemonastic movement | d. Tulip flower blooms at higher temperature.\n"
            "                          | e. Plant root grows toward water.",
            "(গ) i – b, ii – d, iii – a, iv – c",
            "(c) i – b, ii – d, iii – a, iv – c",
            91, "Must-Do Board Classic", [2017, 2023, 2026],
            opts_bn=[
                "i – d, ii – a, iii – c, iv – b",
                "i – c, ii – b, iii – a, iv – e",
                "i – b, ii – d, iii – a, iv – c",
                "i – e, ii – c, iii – d, iv – b",
            ],
            opts_en=[
                "i – d, ii – a, iii – c, iv – b",
                "i – c, ii – b, iii – a, iv – e",
                "i – b, ii – d, iii – a, iv – c",
                "i – e, ii – c, iii – d, iv – b",
            ],
            ci=2,
            steps_bn=[
                "ফোটোন্যাস্টিক (আলো) = সূর্যমুখী (b); থার্মোন্যাস্টিক (উষ্ণতা) = টিউলিপ (d); সিসমোন্যাস্টিক (স্পর্শ) = লজ্জাবতী (a); কেমোন্যাস্টিক (রাসায়নিক) = সূর্যশিশির (c)।",
                "(e) মূলের জলের দিকে বৃদ্ধি হলো হাইড্রোট্রপিক চলন, ন্যাস্টিক নয়।",
            ],
            steps_en=[
                "Photonastic (light) = Sunflower (b); Thermonastic (heat) = Tulip (d); Seismonastic (touch) = Mimosa (a); Chemonastic (chemical) = Drosera (c).",
                "(e) Root growth toward water is hydrotropism, not a nastic movement.",
            ],
        ),
        _q(
            "1.4", "1.4", GRP_A, 1, "mcq", CH2,
            "নিচের কোন ঘটনাটি প্রাণীকোশে মাইটোসিসের টেলোফেজে দেখা যায়?",
            "Which of the following events is observed during mitotic telophase in an animal cell?",
            "(গ) নিউক্লীয় পর্দা ও নিউক্লিওলাস পুনরায় তৈরি হয়",
            "(c) Nuclear membrane and nucleolus reappear",
            93, "Must-Do Board Classic", [2018, 2024, 2025, 2026],
            opts_bn=[
                "নিউক্লীয় পর্দা ও নিউক্লিওলাস অবলুপ্ত হয়",
                "অপত্য ক্রোমোজোম মেরুর দিকে গমন করে",
                "নিউক্লীয় পর্দা ও নিউক্লিওলাস পুনরায় তৈরি হয়",
                "ক্রোমোজোমগুলি কোশের বিষুবতলে সজ্জিত হয়",
            ],
            opts_en=[
                "Nuclear membrane and nucleolus disappear",
                "Daughter chromosomes migrate toward the poles",
                "Nuclear membrane and nucleolus reappear",
                "Chromosomes align along the equatorial plane",
            ],
            ci=2,
            steps_bn=["টেলোফেজে নিউক্লীয় পর্দা ও নিউক্লিওলাস পুনরায় গঠিত হয়; (ক) প্রোফেজ, (খ) অ্যানাফেজ এবং (ঘ) মেটাফেজের বৈশিষ্ট্য।"],
            steps_en=["Nuclear envelope and nucleolus reform in telophase; (a) is prophase, (b) is anaphase, and (d) is metaphase."],
        ),
        _q(
            "1.5", "1.5", GRP_A, 1, "mcq", CH2,
            "স্বপরাগযোগ সম্পর্কে নিচের কোন বক্তব্যটি সঠিক?",
            "Which of the following statements about self-pollination is correct?",
            "(ক) কোনো বাহকের প্রয়োজন হয় না",
            "(a) No pollinating agent is required",
            88, "High Priority", [2024, 2025, 2026],
            opts_bn=[
                "কোনো বাহকের প্রয়োজন হয় না",
                "অধিক সংখ্যায় পরাগরেণুর অপচয় ঘটে",
                "অপত্য জীবে নতুন গুণ দেখা যায়",
                "বেশি হারে বীজ অঙ্কুরিত হয়",
            ],
            opts_en=[
                "No pollinating agent is required",
                "Large quantity of pollen grains is wasted",
                "New traits appear in the offspring",
                "Seeds germinate at a higher rate",
            ],
            ci=0,
            steps_bn=["স্বপরাগযোগে একই ফুলের বা একই গাছের ফুলের মধ্যে পরাগযোগ ঘটায় বাহকের প্রয়োজন হয় না এবং পরাগরেণুর অপচয় কম হয়।"],
            steps_en=["Self-pollination occurs within the same flower or plant, so no external carrier is needed and pollen wastage is minimal."],
        ),
        _q(
            "1.6", "1.6", GRP_A, 1, "mcq", CH2,
            "টেলোমিয়ার সম্পর্কে নিচের কতগুলি বক্তব্য সঠিক?\n"
            "• ক্রোমোজোমের প্রতিটি বাহুর প্রান্তকে টেলোমিয়ার বলা হয়।\n"
            "• এই অংশে অপর কোনো ক্রোমোজোম যুক্ত হতে পারে না।\n"
            "• এই অংশে বেমতন্তু যুক্ত হয়।\n"
            "• এই অংশটি নিউক্লিওলাস গঠনে অংশ নেয়।",
            "How many of the following statements about telomere are correct?\n"
            "• The tip of each arm of a chromosome is called telomere.\n"
            "• No other chromosome can fuse with this region.\n"
            "• Spindle fibres attach to this region.\n"
            "• This region participates in nucleolus formation.",
            "(খ) 2",
            "(b) 2",
            88, "High Priority", [2024, 2025, 2026],
            opts_bn=["4", "2", "3", "1"],
            opts_en=["4", "2", "3", "1"],
            ci=1,
            steps_bn=[
                "প্রথম দুটি বক্তব্য সঠিক (টেলোমিয়ার ক্রোমোজোমের প্রান্তীয় অংশ এবং অন্য ক্রোমোজোমের প্রান্তের সঙ্গে জোড়া লাগা রোধ করে)।",
                "তৃতীয়টি সেন্ট্রোমিয়ারের এবং চতুর্থটি নিউক্লিওলার অর্গানাইজার (NOR)-এর কাজ — তাই সঠিক বক্তব্যের সংখ্যা ২।",
            ],
            steps_en=[
                "The first two statements are correct (telomeres cap chromosome arms and prevent end-to-end fusion).",
                "Statement 3 describes the centromere and statement 4 describes the NOR — so exactly 2 statements are correct.",
            ],
        ),
        _q(
            "1.7", "1.7", GRP_A, 1, "mcq", CH3,
            "মটরগাছের ক্ষেত্রে কোনটি প্রকট গুণ?",
            "Which of the following is a dominant trait in pea plants?",
            "(গ) পরিণত বীজের আকার — গোল",
            "(c) Shape of mature seed — Round",
            89, "High Priority", [2023, 2024, 2025, 2026],
            opts_bn=[
                "কাণ্ডের দৈর্ঘ্য — খর্ব",
                "ফুলের অবস্থান — শীর্ষ",
                "পরিণত বীজের আকার — গোল",
                "পরিণত বীজপত্রের বর্ণ — সবুজ",
            ],
            opts_en=[
                "Stem height — Dwarf",
                "Flower position — Terminal",
                "Shape of mature seed — Round",
                "Colour of mature cotyledon — Green",
            ],
            ci=2,
            steps_bn=["মটরগাছে প্রকট বৈশিষ্ট্যগুলি হলো: দীর্ঘ কাণ্ড, কাক্ষিক ফুল, গোলাকার বীজ ও হলুদ বীজপত্র। বাকি তিনটি (খর্ব, শীর্ষ, সবুজ বীজপত্র) প্রচ্ছন্ন।"],
            steps_en=["Dominant pea traits include tall stem, axial flower, round seed, and yellow cotyledon; dwarf, terminal, and green cotyledon are recessive."],
        ),
        _q(
            "1.8", "1.8", GRP_A, 1, "mcq", CH3,
            r"সাদা, অমসৃণ রোমের ফিনোটাইপযুক্ত গিনিপিগের একটি সম্ভাব্য জিনোটাইপ হলো $bbRr$। এর অপর সম্ভাব্য জিনোটাইপটি কী?",
            r"One possible genotype of a white, rough-haired guinea pig is $bbRr$. What is its other possible genotype?",
            r"(ঘ) $bbRR$",
            r"(d) $bbRR$",
            90, "Must-Do Board Classic", [2023, 2025, 2026],
            opts_bn=[r"$BbRr$", r"$Bbrr$", r"$bbrr$", r"$bbRR$"],
            opts_en=[r"$BbRr$", r"$Bbrr$", r"$bbrr$", r"$bbRR$"],
            ci=3,
            steps_bn=[r"সাদা বর্ণ প্রচ্ছন্ন ($bb$) এবং অমসৃণ লোম প্রকট ($RR$ বা $Rr$); তাই সাদা-অমসৃণ ফিনোটাইপের দুটি জিনোটাইপ হলো $bbRr$ এবং $bbRR$।"],
            steps_en=[r"White coat is recessive ($bb$) and rough hair is dominant ($RR$ or $Rr$), so the two possible genotypes are $bbRr$ and $bbRR$."],
        ),
        _q(
            "1.9", "1.9", GRP_A, 1, "mcq", CH3,
            "নিচের কোন বক্তব্যটি সঠিক?",
            "Which of the following statements is correct?",
            "(গ) হিমোফিলিয়া হলো একটি X-সংযোজিত প্রচ্ছন্ন জিনঘটিত রোগ",
            "(c) Haemophilia is an X-linked recessive genetic disorder",
            93, "Must-Do Board Classic", [2019, 2024, 2025, 2026],
            opts_bn=[
                "বর্ণান্ধতা হলো একটি X-সংযোজিত প্রকট জিনঘটিত রোগ",
                "থ্যালাসেমিয়া হলো একটি X-সংযোজিত প্রচ্ছন্ন জিনঘটিত রোগ",
                "হিমোফিলিয়া হলো একটি X-সংযোজিত প্রচ্ছন্ন জিনঘটিত রোগ",
                "থ্যালাসেমিয়া হলো একটি অটোজোমবাহিত প্রকট জিনঘটিত রোগ",
            ],
            opts_en=[
                "Colour blindness is an X-linked dominant genetic disorder",
                "Thalassemia is an X-linked recessive genetic disorder",
                "Haemophilia is an X-linked recessive genetic disorder",
                "Thalassemia is an autosomal dominant genetic disorder",
            ],
            ci=2,
            steps_bn=["হিমোফিলিয়া ও বর্ণান্ধতা উভয়ই X-ক্রোমোজোম বাহিত প্রচ্ছন্ন জিনঘটিত রোগ, আর থ্যালাসেমিয়া হলো অটোজোমবাহিত প্রচ্ছন্ন জিনঘটিত রোগ।"],
            steps_en=["Both haemophilia and colour blindness are X-linked recessive, whereas thalassemia is autosomal recessive."],
        ),
        _q(
            "1.10", "1.10", GRP_A, 1, "mcq", CH4,
            "নিচে বিবর্তন সম্পর্কিত কয়েকটির ধারণা উল্লেখ করা হলো —\n"
            "• ব্যবহার ও অব্যবহারের সূত্র\n"
            "• যোগ্যতমের উদ্‌বর্তন\n"
            "• অর্জিত গুণাবলির বংশানুসরণ\n"
            "• প্রাকৃতিক নির্বাচন\n"
            "• অস্তিত্বের জন্য সংগ্রাম\n"
            "• অত্যধিক হারে বংশবৃদ্ধি\n"
            "— এদের মধ্যে ডারউইন তত্ত্বের প্রতিপাদ্য বিষয় কটি?",
            "Several concepts of evolution are listed below —\n"
            "• Law of use and disuse\n"
            "• Survival of the fittest\n"
            "• Inheritance of acquired characters\n"
            "• Natural selection\n"
            "• Struggle for existence\n"
            "• Overproduction\n"
            "— How many of these are tenets of Darwin's theory?",
            "(ক) 4",
            "(a) 4",
            92, "Must-Do Board Classic", [2023, 2024, 2025, 2026],
            opts_bn=["4", "2", "6", "3"],
            opts_en=["4", "2", "6", "3"],
            ci=0,
            steps_bn=[
                "ডারউইনের তত্ত্বের ৪টি প্রতিপাদ্য হলো: (১) অত্যধিক হারে বংশবৃদ্ধি, (২) অস্তিত্বের জন্য সংগ্রাম, (৩) প্রাকৃতিক নির্বাচন এবং (৪) যোগ্যতমের উদ্‌বর্তন।",
                "ব্যবহার ও অব্যবহারের সূত্র এবং অর্জিত গুণাবলির বংশানুসরণ হলো ল্যামার্কবাদের অংশ।",
            ],
            steps_en=[
                "The 4 Darwinian tenets are: (1) Overproduction, (2) Struggle for existence, (3) Natural selection, and (4) Survival of the fittest.",
                "Use/disuse and inheritance of acquired characters belong to Lamarckism.",
            ],
        ),
        _q(
            "1.11", "1.11", GRP_A, 1, "mcq", CH4,
            "মিলার ও উরের পরীক্ষায় জীবদেহের কোন মূল উপাদানটি তৈরি হয়েছিল?",
            "Which basic building block of living organisms was synthesized in the Miller and Urey experiment?",
            "(ঘ) অ্যামাইনো অ্যাসিড",
            "(d) Amino acid",
            94, "Must-Do Board Classic", [2017, 2023, 2024, 2025, 2026],
            opts_bn=["ফরম্যালডিহাইড", "হাইড্রোজেন সায়ানাইড", "রাইবোজ শর্করা", "অ্যামাইনো অ্যাসিড"],
            opts_en=["Formaldehyde", "Hydrogen cyanide", "Ribose sugar", "Amino acid"],
            ci=3,
            steps_bn=["মিলার ও উরের পরীক্ষায় গ্লাইসিন, অ্যালানিন, অ্যাসপার্টিক অ্যাসিড প্রভৃতি অ্যামাইনো অ্যাসিড (প্রোটিনের গঠনগত একক) উৎপন্ন হয়েছিল।"],
            steps_en=["Miller and Urey synthesized amino acids such as glycine, alanine, and aspartic acid — the fundamental building blocks of proteins."],
        ),
        _q(
            "1.12", "1.12", GRP_A, 1, "mcq", CH4,
            "ঘোড়ার বিবর্তনের ধারায় আধুনিক ঘোড়ার সামনের আর পিছনের পায়ে কোন কোন পরিবর্তন লক্ষ্য করা যায়?",
            "What modifications are observed in the forelimbs and hindlimbs of the modern horse along its evolutionary line?",
            "(ঘ) খুর আছে, একটি করে আঙুল",
            "(d) Hoof present, single toe in each limb",
            91, "Must-Do Board Classic", [2023, 2024, 2025, 2026],
            opts_bn=[
                "খুর নেই, দুটি করে আঙুল",
                "খুর নেই, তিনটি করে আঙুল",
                "খুর আছে, তিনটি করে আঙুল",
                "খুর আছে, একটি করে আঙুল",
            ],
            opts_en=[
                "No hoof, two toes each",
                "No hoof, three toes each",
                "Hoof present, three toes each",
                "Hoof present, one toe each",
            ],
            ci=3,
            steps_bn=["আধুনিক ঘোড়া ইক্যুয়াসের অগ্র ও পশ্চাৎ উভয় পদের প্রতিটিতে শক্ত খুরযুক্ত একটিমাত্র (৩য়) আঙুল বর্তমান।"],
            steps_en=["Modern Equus possesses a single strong hoofed third toe on every forelimb and hindlimb."],
        ),
        _q(
            "1.13", "1.13", GRP_A, 1, "mcq", CH5,
            "পশ্চিমবঙ্গের জলদাপাড়া, বেথুয়াডহরি ও সুন্দরবনের সংরক্ষিত বনাঞ্চলের প্রকৃতি হলো যথাক্রমে —",
            "The categories of protected forest areas of Jaldapara, Bethuadahari, and Sundarbans in West Bengal are respectively —",
            "(গ) জাতীয় উদ্যান, অভয়ারণ্য, বায়োস্ফিয়ার রিজার্ভ",
            "(c) National Park, Sanctuary, Biosphere Reserve",
            91, "Must-Do Board Classic", [2023, 2024, 2026],
            opts_bn=[
                "অভয়ারণ্য, বায়োস্ফিয়ার রিজার্ভ, অভয়ারণ্য",
                "বায়োস্ফিয়ার রিজার্ভ, জাতীয় উদ্যান, অভয়ারণ্য",
                "জাতীয় উদ্যান, অভয়ারণ্য, বায়োস্ফিয়ার রিজার্ভ",
                "অভয়ারণ্য, জাতীয় উদ্যান, অভয়ারণ্য",
            ],
            opts_en=[
                "Sanctuary, Biosphere Reserve, Sanctuary",
                "Biosphere Reserve, National Park, Sanctuary",
                "National Park, Sanctuary, Biosphere Reserve",
                "Sanctuary, National Park, Sanctuary",
            ],
            ci=2,
            steps_bn=["পশ্চিমবঙ্গে জলদাপাড়া = জাতীয় উদ্যান (একশৃঙ্গ গন্ডারের জন্য বিখ্যাত), বেথুয়াডহরি (নদিয়া) = বন্যপ্রাণী অভয়ারণ্য, সুন্দরবন = বায়োস্ফিয়ার রিজার্ভ।"],
            steps_en=["In West Bengal, Jaldapara is a National Park, Bethuadahari is a Wildlife Sanctuary, and Sundarbans is a Biosphere Reserve."],
        ),
        _q(
            "1.14", "1.14", GRP_A, 1, "mcq", CH5,
            "হিমালয়ের কস্তুরী মৃগ আর সর্পগন্ধা উদ্ভিদ বিপন্ন হবার কারণ হলো যথাক্রমে —",
            "The causes of endangerment of the Himalayan musk deer and Rauvolfia serpentina (Sarpagandha) plant are respectively —",
            "(খ) চোরাশিকার, অতিব্যবহার",
            "(b) Poaching, Over-exploitation",
            90, "Must-Do Board Classic", [2023, 2024, 2025, 2026],
            opts_bn=[
                "বিশ্ব-উষ্ণায়নের কারণে জলবায়ুর পরিবর্তন, দূষণ",
                "চোরাশিকার, অতিব্যবহার",
                "বহিরাগত প্রজাতির অনুপ্রবেশ, বাসস্থান ধ্বংস",
                "বাসস্থান ধ্বংস, চোরাশিকার",
            ],
            opts_en=[
                "Climate change due to global warming, Pollution",
                "Poaching, Over-exploitation",
                "Invasion of exotic species, Habitat destruction",
                "Habitat destruction, Poaching",
            ],
            ci=1,
            steps_bn=["সুগন্ধি কস্তুরী গ্রন্থির লোভে চোরাশিকারের ফলে হিমালয়ের কস্তুরী মৃগ এবং রেসারপিন উপক্ষার সংগ্রহের অতিব্যবহারের ফলে সর্পগন্ধা উদ্ভিদ বিপন্ন।"],
            steps_en=["Himalayan musk deer is poached for its aromatic musk pod, while Rauvolfia serpentina is over-exploited for medicinal reserpine."],
        ),
        _q(
            "1.15", "1.15", GRP_A, 1, "mcq", CH5,
            "মাটি দূষণের একটি ফল হলো —",
            "One consequence of soil pollution is —",
            "(ঘ) জীব-বিবর্ধন",
            "(d) Biomagnification",
            88, "High Priority", [2023, 2025, 2026],
            opts_bn=["বধিরতা", "বিশ্ব-উষ্ণায়ন", "ব্রঙ্কাইটিস", "জীব-বিবর্ধন"],
            opts_en=["Deafness", "Global warming", "Bronchitis", "Biomagnification"],
            ci=3,
            steps_bn=["মাটিতে মিশে থাকা অভঙ্গুর কীটনাশক ও ভারী ধাতু উদ্ভিদ শোষণ করে খাদ্যশৃঙ্খলে প্রবেশ করায় জীব-বিবর্ধন (Biomagnification) ঘটে।"],
            steps_en=["Non-biodegradable pesticides and heavy metals polluting soil are absorbed by plants and concentrated along food chains (biomagnification)."],
        ),

        # ================= GROUP B: 26 VSA ITEMS =================
        _q(
            "2.1", "2.1", GRP_B, 1, "fill", CH1,
            "শূন্যস্থান পূরণ করো: প্রতিবর্ত চাপে ______ হলো কারক অঙ্গ।",
            "Fill in the blank: In a reflex arc, ______ is the effector organ.",
            "পেশি বা গ্রন্থি",
            "muscle or gland",
            88, "High Priority", [2020, 2025, 2026],
        ),
        _q(
            "2.2", "2.2", GRP_B, 1, "fill", CH2,
            "শূন্যস্থান পূরণ করো: ক্রোমাটিন জালিকা ও ক্রোমোজোম হলো ______ অণুর কুণ্ডলীকরণের পৃথক পৃথক অবস্থা।",
            "Fill in the blank: Chromatin reticulum and chromosomes are different coiling states of the ______ molecule.",
            "DNA",
            "DNA",
            88, "High Priority", [2019, 2025, 2026],
        ),
        _q(
            "2.3", "2.3", GRP_B, 1, "fill", CH3,
            "শূন্যস্থান পূরণ করো: মুক্ত ও যুক্ত দুই প্রকার কানের লতির মধ্যে প্রকট বৈশিষ্ট্যটি হলো ______ কানের লতি।",
            "Fill in the blank: Between free and attached earlobes, the dominant trait is ______ earlobe.",
            "মুক্ত",
            "free",
            86, "High Priority", [2024, 2026],
        ),
        _q(
            "2.4", "2.4", GRP_B, 1, "fill", CH4,
            "শূন্যস্থান পূরণ করো: বিজ্ঞানী ওপারিনের মতে, প্রাণ সৃষ্টির আগে পৃথিবীর বায়ুমণ্ডল জারণ বা বিজারণ ক্ষমতার বিচারে ______ প্রকৃতির ছিল।",
            "Fill in the blank: According to Oparin, before the origin of life Earth's primitive atmosphere was ______ in nature.",
            "বিজারক (বিজারণধর্মী)",
            "reducing",
            87, "High Priority", [2018, 2026],
        ),
        _q(
            "2.5", "2.5", GRP_B, 1, "fill", CH5,
            "শূন্যস্থান পূরণ করো: বিশ্ব-উষ্ণায়ন ও জলবায়ু পরিবর্তনের ফলে বিপন্ন হওয়া দক্ষিণমেরু অঞ্চলের একটি পক্ষীজাতীয় প্রজাতি হলো ______।",
            "Fill in the blank: A bird species of the South Polar (Antarctic) region endangered by global warming and climate change is ______.",
            "এম্পেরর পেঙ্গুইন (পেঙ্গুইন)",
            "Emperor penguin (Penguin)",
            84, "Important", [2026],
        ),
        _q(
            "2.6", "2.6", GRP_B, 1, "fill", CH5,
            "শূন্যস্থান পূরণ করো: নাইট্রোসোমোনাস ও নাইট্রোব্যাক্টর নাইট্রোজেন চক্রের ______ ধাপে অংশগ্রহণ করে।",
            "Fill in the blank: Nitrosomonas and Nitrobacter participate in the ______ step of the nitrogen cycle.",
            "নাইট্রিফিকেশন",
            "nitrification",
            91, "Must-Do Board Classic", [2023, 2024, 2025, 2026],
        ),
        _q(
            "2.7", "2.7", GRP_B, 1, "tf", CH1,
            "সত্য অথবা মিথ্যা লেখো: কোরয়েড আলোর প্রতিফলন হ্রাস করে রেটিনায় স্পষ্ট প্রতিবিম্ব গঠনে সাহায্য করে।",
            "State True or False: The choroid reduces internal light reflection and helps form a sharp image on the retina.",
            "সত্য",
            "True",
            87, "High Priority", [2023, 2026],
        ),
        _q(
            "2.8", "2.8", GRP_B, 1, "tf", CH2,
            "সত্য অথবা মিথ্যা লেখো: অযৌন জননে একটিমাত্র জনিতৃ জীব থেকেই অপত্য জীব সৃষ্টি হতে পারে।",
            "State True or False: In asexual reproduction, offspring can be produced from a single parent organism.",
            "সত্য",
            "True",
            86, "High Priority", [2023, 2026],
        ),
        _q(
            "2.9", "2.9", GRP_B, 1, "tf", CH3,
            "সত্য অথবা মিথ্যা লেখো: একটি সংকর দীর্ঘ মটরগাছের সঙ্গে একটি খর্বকায় মটরগাছের সংকরায়ণের ফলে উৎপন্ন অপত্যগুলির মধ্যে খর্বকায় মটরগাছের শতকরা পরিমাণ 100।",
            "State True or False: Crossing a hybrid tall pea plant with a dwarf pea plant yields 100% dwarf offspring.",
            "মিথ্যা",
            "False",
            89, "High Priority", [2025, 2026],
            steps_bn=[r"$Tt \times tt \to 50\%$ সংকর দীর্ঘ ($Tt$) এবং $50\%$ খর্বকায় ($tt$); সুতরাং খর্বকায় মটরগাছের পরিমাণ 50%, 100% নয়।"],
            steps_en=[r"$Tt \times tt$ produces 50% hybrid tall ($Tt$) and 50% dwarf ($tt$), not 100% dwarf."],
        ),
        _q(
            "2.10", "2.10", GRP_B, 1, "tf", CH4,
            "সত্য অথবা মিথ্যা লেখো: সমসংস্থ অঙ্গ অভিসারী বিবর্তনকে নির্দেশ করে।",
            "State True or False: Homologous organs indicate convergent evolution.",
            "মিথ্যা",
            "False",
            90, "Must-Do Board Classic", [2023, 2024, 2026],
            steps_bn=["সমসংস্থ অঙ্গ অপসারী বিবর্তনকে (Divergent evolution) নির্দেশ করে; সমবৃত্তি অঙ্গ অভিসারী বিবর্তন নির্দেশ করে।"],
            steps_en=["Homologous organs indicate divergent evolution; analogous organs indicate convergent evolution."],
        ),
        _q(
            "2.11", "2.11", GRP_B, 1, "tf", CH5,
            "সত্য অথবা মিথ্যা লেখো: তুষারচিতা সুন্দাল্যান্ড হটস্পটের একটি বিপন্ন প্রাণী।",
            "State True or False: Snow leopard is an endangered animal of the Sundaland hotspot.",
            "মিথ্যা",
            "False",
            86, "High Priority", [2024, 2026],
            steps_bn=["তুষারচিতা (Snow leopard) পূর্ব হিমালয় হটস্পটের বিপন্ন প্রাণী, সুন্দাল্যান্ড হটস্পটের নয়।"],
            steps_en=["Snow leopard is an endangered mammal of the Eastern Himalaya hotspot, not Sundaland."],
        ),
        _q(
            "2.12", "2.12", GRP_B, 1, "tf", CH1,
            "সত্য অথবা মিথ্যা লেখো: জিব্বেরেলিন মুকুল ও বীজের সুপ্তাবস্থা ভঙ্গ করে।",
            "State True or False: Gibberellin breaks dormancy of buds and seeds.",
            "সত্য",
            "True",
            89, "High Priority", [2023, 2024, 2026],
        ),
        _q(
            "2.13-18", "2.13–2.18", GRP_B, 5, "match", CH1,
            "A-স্তম্ভের শব্দের সঙ্গে B-স্তম্ভের উপযুক্ত শব্দগুলির সমতা বিধান করে উভয় স্তম্ভের ক্রমিক নং উল্লেখসহ জোড়টি পুনরায় লেখো (যে কোনো পাঁচটি, ১ × ৫ = ৫):",
            "Match Column A with the most appropriate entries in Column B and rewrite the pairs with serial numbers (any five, 1 × 5 = 5):",
            "২.১৩ — (ঙ) | ২.১৪ — (গ) | ২.১৫ — (ক) | ২.১৬ — (ঘ) | ২.১৭ — (খ) | ২.১৮ — (চ)",
            "2.13 — (e) | 2.14 — (c) | 2.15 — (a) | 2.16 — (d) | 2.17 — (b) | 2.18 — (f)",
            92, "Must-Do Board Classic", [2023, 2024, 2025, 2026],
            table={
                "headers": ["A-স্তম্ভ (Column A)", "B-স্তম্ভ (Column B)"],
                "rows": [
                    ["২.১৩ অ্যাডাক্টর পেশি (Adductor muscle)", "(ক) বংশগত রোগ প্রতিরোধ (Prevention of hereditary diseases)"],
                    ["২.১৪ মিয়োসিস (Meiosis)", "(খ) গ্রিনহাউস গ্যাস (Greenhouse gas)"],
                    ["২.১৫ জেনেটিক কাউন্সেলিং (Genetic counselling)", "(গ) ক্রোমোজোম সংখ্যা ধ্রুবক রাখা (Maintaining constant chromosome number)"],
                    ["২.১৬ লাল গ্রন্থি (Red gland)", "(ঘ) মাছের পটকায় গ্যাস মুক্ত করা (Releasing gas into fish swim bladder)"],
                    ["২.১৭ নাইট্রাস অক্সাইড (Nitrous oxide)", "(ঙ) ল্যাটিসিমাস ডরসাই (Latissimus dorsi)"],
                    ["২.১৮ বৃদ্ধির কোশীয় বিভেদন দশা (Cellular differentiation phase of growth)", "(চ) কলা ও অঙ্গ গঠন (Formation of tissues and organs)"],
                    ["—", "(ছ) পাইরিফরমিস (Pyriformis)"],
                ],
                "caption": "অতিরিক্ত বিকল্প: (ছ) পাইরিফরমিস (রোটেটর পেশি)। (Extra distractor: (g) Pyriformis)",
            },
            steps_bn=[
                "২.১৩ অ্যাডাক্টর পেশি — (ঙ) ল্যাটিসিমাস ডরসাই।",
                "২.১৪ মিয়োসিস — (গ) ক্রোমোজোম সংখ্যা ধ্রুবক রাখা।",
                "২.১৫ জেনেটিক কাউন্সেলিং — (ক) বংশগত রোগ প্রতিরোধ।",
                "২.১৬ লাল গ্রন্থি — (ঘ) মাছের পটকায় গ্যাস মুক্ত করা।",
                "২.১৭ নাইট্রাস অক্সাইড — (খ) গ্রিনহাউস গ্যাস।",
                "২.১৮ বৃদ্ধির কোশীয় বিভেদন দশা — (চ) কলা ও অঙ্গ গঠন।",
            ],
            steps_en=[
                "2.13 Adductor muscle — (e) Latissimus dorsi.",
                "2.14 Meiosis — (c) Maintaining constant chromosome number.",
                "2.15 Genetic counselling — (a) Prevention of hereditary diseases.",
                "2.16 Red gland — (d) Releasing gas into fish swim bladder.",
                "2.17 Nitrous oxide — (b) Greenhouse gas.",
                "2.18 Cellular differentiation phase of growth — (f) Formation of tissues and organs.",
            ],
        ),
        _q(
            "2.19", "2.19", GRP_B, 1, "vsa", CH1,
            "বিসদৃশ শব্দটি বেছে লেখো: প্রোল্যাকটিন, ভ্যাসোপ্রেসিন, অ্যাসিটাইলকোলিন, ইনসুলিন।",
            "Choose the odd one out: Prolactin, Vasopressin, Acetylcholine, Insulin.",
            "অ্যাসিটাইলকোলিন",
            "Acetylcholine",
            88, "High Priority", [2020, 2026],
            steps_bn=["প্রোল্যাকটিন, ভ্যাসোপ্রেসিন ও ইনসুলিন হলো অন্তঃক্ষরা গ্রন্থি নিঃসৃত হরমোন; অ্যাসিটাইলকোলিন হলো একটি নিউরোট্রান্সমিটার।"],
            steps_en=["Prolactin, vasopressin, and insulin are endocrine hormones; acetylcholine is a neurotransmitter."],
        ),
        _q(
            "2.20", "2.20", GRP_B, 1, "vsa", CH1,
            "নিউরোগ্লিয়া কোশের একটি কাজ লেখো।",
            "Write one function of neuroglia cells.",
            "নিউরোগ্লিয়া কোশ স্নায়ুতন্ত্রে ধারক কলা হিসেবে নিউরোনকে গঠনগত দৃঢ়তা ও পুষ্টি জোগায়, মায়েলিন আবরণী তৈরিতে সাহায্য করে এবং জীবাণু ভক্ষণ (ফ্যাগোসাইটোসিস) করে।",
            "Neuroglia cells provide structural support and nourishment to neurons, assist in myelin sheath formation, and perform phagocytosis to protect nervous tissue.",
            87, "High Priority", [2019, 2026],
        ),
        _q(
            "2.21", "2.21", GRP_B, 1, "vsa", CH2,
            "নিচের প্রথম শব্দজোড়টির সম্পর্ক বুঝে দ্বিতীয় শব্দজোড়টির শূন্যস্থানে উপযুক্ত শব্দ বসাও:\nপিউরিন : অ্যাডেনিন :: পিরিমিডিন : ______।",
            "Fill in the blank based on the relation of the first pair:\nPurine : Adenine :: Pyrimidine : ______.",
            "থাইমিন (অথবা সাইটোসিন / ইউরাসিল)",
            "Thymine (or Cytosine / Uracil)",
            90, "Must-Do Board Classic", [2020, 2024, 2026],
        ),
        _q(
            "2.22", "2.22", GRP_B, 1, "vsa", CH3,
            r"$BBRR$ ও $bbrr$ জিনোটাইপ সম্পন্ন দুটি জীবের সংকর জননের ক্ষেত্রে $F_2$ জনুতে সৃষ্ট অপত্যদের মধ্যে $BBRR$ ও $BbRr$-এর জিনোটাইপ দুটির অনুপাত $1 : 4$ হলে, ওই জনুতে $BBRr$ ও $BbRR$ জিনোটাইপ দুটির অনুপাত কত?",
            r"In a cross between organisms with genotypes $BBRR$ and $bbrr$, if the ratio of $BBRR$ and $BbRr$ genotypes in $F_2$ is $1 : 4$, what is the ratio of $BBRr$ and $BbRR$ genotypes in that generation?",
            r"$2 : 2$ (অর্থাৎ লঘিষ্ঠ অনুপাতে $1 : 1$)",
            r"$2 : 2$ (i.e., $1 : 1$ in simplest form)",
            91, "Must-Do Board Classic", [2023, 2024, 2026],
            steps_bn=[r"$F_2$ জনুর ১৬টি অপত্যের মধ্যে $BBRr = 2$টি এবং $BbRR = 2$টি; সুতরাং অনুপাত = $2 : 2$ (বা $1 : 1$)।"],
            steps_en=[r"Among the 16 $F_2$ offspring, both $BBRr$ and $BbRR$ occur 2 times each, giving a ratio of $2 : 2$ (simplified to $1 : 1$)."],
        ),
        _q(
            "2.23", "2.23", GRP_B, 1, "vsa", CH3,
            "মটরফুলের কোন বৈশিষ্ট্যের জন্য মটরগাছে স্বপরাগযোগ ও প্রয়োজনে ইতর পরাগযোগ ঘটানো যায়?",
            "Because of which feature of pea flowers can both self-pollination and controlled cross-pollination be performed in pea plants?",
            "মটরফুল উভলিঙ্গ (একই ফুলে পুংস্তবক ও স্ত্রীস্তবক উভয়ই উপস্থিত) হওয়ায় প্রাকৃতিকভাবে স্বপরাগযোগ এবং পুংকেশর অপসারণ (ইমাস্কুলেশন) করে প্রয়োজনে কৃত্রিম ইতর পরাগযোগ ঘটানো যায়।",
            "Pea flowers are bisexual (possessing both stamens and carpels), enabling natural self-pollination as well as artificial cross-pollination via emasculation.",
            89, "High Priority", [2023, 2024, 2026],
        ),
        _q(
            "2.24", "2.24", GRP_B, 1, "vsa", CH4,
            "একই খাদ্যের জন্য দুটি ভিন্ন প্রজাতির পাখির মধ্যে জীবন সংগ্রামের একটি উদাহরণ দাও।",
            "Give an example of struggle for existence between two different species of birds for the same food.",
            "শস্যদানা বা পোকামাকড়ের জন্য শালিক ও চড়ুই পাখির মধ্যে (অথবা বেনেবৌ ও শ্যামা পাখি / মাছের জন্য বক ও মাছরাঙার মধ্যে) আন্তঃপ্রজাতি সংগ্রাম।",
            "Interspecific struggle between sparrows and mynas for grains/insects (or between egrets and kingfishers for fish).",
            84, "Important", [2024, 2025, 2026],
        ),
        _q(
            "2.25", "2.25", GRP_B, 1, "vsa", CH5,
            "নিচের চারটি বিষয়ের মধ্যে তিনটি অপর বিষয়টির অন্তর্ভুক্ত। সেই বিষয়টি খুঁজে বার করো এবং লেখো:\nকৃষিক্ষেত্রের বর্জ্য, জীবাণু, জলদূষণ, ইউট্রফিকেশন",
            "Among the four terms below, one includes the other three. Find and write it:\nAgricultural run-off, Pathogens, Water pollution, Eutrophication",
            "জলদূষণ",
            "Water pollution",
            88, "High Priority", [2023, 2025, 2026],
        ),
        _q(
            "2.26", "2.26", GRP_B, 1, "vsa", CH5,
            "কীটনাশক ও আগাছানাশক পদার্থ ছাড়া পরিবেশের অপর এমন একটি পদার্থের নাম করো যেটি ক্যানসার সৃষ্টি করতে পারে।",
            "Besides pesticides and herbicides, name another environmental substance that can cause cancer.",
            "অ্যাসবেস্টস (অথবা আর্সেনিক / বেনজিন / বেনজোপাইরিন / তামাকের ধোঁয়ার নিকোটিন-টার)।",
            "Asbestos (or Arsenic / Benzene / Benzopyrene / Tobacco tar).",
            87, "High Priority", [2025, 2026],
        ),

        # ================= GROUP C: 17 SHORT QUESTIONS (2M EACH) =================
        _q(
            "3.1", "3.1", GRP_C, 2, "short", CH1,
            "মস্তিষ্ক-সুষুম্নারসের (CSF) যে কোনো একটি অবস্থান ও একটি কাজ লেখো।",
            "Write any one location and one function of Cerebrospinal Fluid (CSF).",
            "অবস্থান: মস্তিষ্কের মেনিনজেসের সাব-অ্যারাকনয়েড স্থান ও নিলয়ে এবং সুষুম্নাকাণ্ডের কেন্দ্রীয় নালীতে থাকে। কাজ: শক-অ্যাবজর্বার হিসেবে মস্তিষ্ক ও সুষুম্নাকাণ্ডকে যান্ত্রিক আঘাত থেকে রক্ষা করে ও পুষ্টি জোগায়।",
            "Location: Found in the subarachnoid space of meninges, ventricles of the brain, and central canal of the spinal cord. Function: Acts as a shock absorber protecting the CNS from mechanical injury and supplies nutrients.",
            90, "Must-Do Board Classic", [2018, 2023, 2026],
            steps_bn=[
                "অবস্থান: মস্তিষ্কের নিলয় (Ventricles), সুষুম্নাকাণ্ডের কেন্দ্রীয় নালী এবং মেনিনজেসের অ্যারাকনয়েড ও পায়াম্যাটারের মধ্যবর্তী সাব-অ্যারাকনয়েড স্থানে CSF থাকে।",
                "কাজ: এটি কুশন বা শক-অ্যাবজর্বার হিসেবে মস্তিষ্ক ও সুষুম্নাকাণ্ডকে বাইরের ঝাঁকুনি ও যান্ত্রিক আঘাত থেকে রক্ষা করে এবং স্নায়ুকোশে অক্সিজেন ও পুষ্টি সরবরাহ করে।",
            ],
            steps_en=[
                "Location: Present in the subarachnoid space (between arachnoid and pia mater), cerebral ventricles, and central canal of the spinal cord.",
                "Function: Cushions and protects the brain and spinal cord from mechanical shock/injury and facilitates nutrient exchange and waste removal.",
            ],
        ),
        _q(
            "3.2", "3.2", GRP_C, 2, "short", CH1,
            "অক্ষিগোলকের নিম্নলিখিত দুটি অংশের একটি করে কাজ লেখো: কর্নিয়া, আইরিস।",
            "Write one function each of the following two parts of the eyeball: Cornea, Iris.",
            "কর্নিয়া স্বচ্ছ প্রতিসারক মাধ্যম হিসেবে আলোকরশ্মিকে প্রতিসরিত করে চোখে প্রবেশ করতে সাহায্য করে; আইরিস তারারন্ধ্রের ব্যাস ছোটো-বড় করে চোখে প্রবেশকারী আলোর পরিমাণ নিয়ন্ত্রণ করে।",
            "Cornea acts as a transparent refractive medium allowing light entry and refraction; Iris controls the amount of light entering the eye by regulating pupil diameter.",
            91, "Must-Do Board Classic", [2019, 2023, 2025, 2026],
            steps_bn=[
                "কর্নিয়া: অক্ষিগোলকের সামনের স্বচ্ছ প্রতিসারক মাধ্যম হিসেবে আলোকরশ্মিকে প্রতিসরিত করে চোখের ভেতরে প্রবেশ করায় এবং চোখকে বাইরের ধুলোবালি থেকে রক্ষা করে।",
                "আইরিস: বৃত্তাকার ও অরীয় পেশির সংকোচন-প্রসারণের মাধ্যমে তারারন্ধ্রের (Pupil) আকার ছোটো-বড় করে তীব্র বা মৃদু আলোতে চোখে প্রবেশকারী আলোর পরিমাণ নিয়ন্ত্রণ করে।",
            ],
            steps_en=[
                "Cornea: Serves as the primary transparent refractive medium bending light rays into the eye and protecting the anterior eyeball.",
                "Iris: Adjusts pupil diameter using circular and radial muscles to regulate the intensity of light entering the eye.",
            ],
        ),
        _q(
            "3.3", "3.3", GRP_C, 2, "short", CH1,
            "গর্ভাবস্থা সূচিত হলে প্রোজেস্টেরন হরমোন কী কী ভূমিকা পালন করে?",
            "What roles does progesterone hormone play once pregnancy begins?",
            "প্রোজেস্টেরন (১) জরায়ুর এন্ডোমেট্রিয়াম স্তর পুরু ও রক্তবাহসমৃদ্ধ করে ভ্রূণ রোপণে ও অমরা গঠনে সাহায্য করে, এবং (২) জরায়ুর সংকোচন রোধ করে গর্ভপাত প্রতিরোধ ও গর্ভাবস্থায় ডিম্বাণু নিঃসরণ ও ঋতুচক্র বন্ধ রাখে।",
            "Progesterone: (1) thickens and vascularizes the uterine endometrium for embryo implantation and placenta development, and (2) inhibits uterine contractions (preventing miscarriage) and suppresses ovulation during pregnancy.",
            88, "High Priority", [2025, 2026],
            steps_bn=[
                "ভ্রূণ রোপণ ও অমরা গঠন: এটি জরায়ুর অন্তঃপ্রাচীর (এন্ডোমেট্রিয়াম)-কে পুরু ও পুষ্টিসমৃদ্ধ করে ভ্রূণ রোপণে এবং অমরা (প্লাসেন্টা) গঠনে ও ভ্রূণের বৃদ্ধিতে সাহায্য করে।",
                "গর্ভধারণ রক্ষা ও স্তনগ্রন্থির বিকাশ: জরায়ুর পেশির অকাল সংকোচন রোধ করে গর্ভপাত আটকায়, গর্ভাবস্থায় পুনরায় ডিম্বাণু নিঃসরণ বন্ধ রাখে এবং দুগ্ধক্ষরণের জন্য স্তনগ্রন্থির বিকাশ ঘটায়।",
            ],
            steps_en=[
                "Implantation & Placenta formation: Maintains a thick, vascular uterine endometrium essential for embryo implantation, placental development, and fetal nourishment.",
                "Maintenance of pregnancy: Keeps uterine smooth muscles relaxed to prevent miscarriage, halts further ovulation/menstruation, and stimulates mammary gland development.",
            ],
        ),
        _q(
            "3.4", "3.4", GRP_C, 2, "short", CH1,
            "মানুষের প্রাত্যহিক জীবনে হাঁচি ও কাশি ঘটার উদ্দেশ্য যথাক্রমে কী কী?",
            "What are the respective purposes of sneezing and coughing in a human's daily life?",
            "হাঁচির উদ্দেশ্য নাসাপথ থেকে ধুলোবালি, পরাগরেণু, জীবাণু ও অতিরিক্ত শ্লেষ্মা প্রবল বেগে বের করে দেওয়া; কাশির উদ্দেশ্য শ্বাসনালী ও ফুসফুস থেকে অবাঞ্ছিত খাদ্যকণা, ধোঁয়া, কফ ও উত্তেজক পদার্থ অপসারণ করে শ্বাসপথ পরিষ্কার রাখা।",
            "Sneezing forcefully clears dust, pollen, irritants, and excess mucus from the nasal passages; coughing forcefully expels foreign particles, phlegm, smoke, or food particles from the trachea and airways to protect the lungs.",
            87, "High Priority", [2023, 2026],
            steps_bn=[
                "হাঁচির উদ্দেশ্য: নাসাপথে প্রবেশ করা ধূলিকণা, পরাগরেণু, ধোঁয়া, ভাইরাস বা অতিরিক্ত শ্লেষ্মাকে প্রবল বায়ুপ্রবাহের মাধ্যমে নাক দিয়ে বের করে নাসাপথ পরিষ্কার ও নিরাপদ রাখা।",
                "কাশির উদ্দেশ্য: শ্বাসনালী বা গলায় ঢুকে পড়া খাদ্যের কণা, জলের ফোঁটা, বিষাক্ত ধোঁয়া বা জমে থাকা কফকে জোরালো বায়ুচাপে বের করে শ্বাসরোধের হাত থেকে ফুসফুসকে রক্ষা করা।",
            ],
            steps_en=[
                "Purpose of sneezing: Rapidly expels dust, allergens, pollen, microbes, and excess mucus from the nasal cavity to keep upper airways clear.",
                "Purpose of coughing: Clears the trachea, bronchi, and throat of trapped food particles, smoke, phlegm, or irritants, preventing choking and lung infection.",
            ],
        ),
        _q(
            "3.5", "3.5", GRP_C, 2, "short", CH2,
            "ফার্ণের জনুক্রমে রেণুধর ও লিঙ্গধর জনুর ধারাবাহিক দশাগুলোর নাম সারণির সাহায্যে লেখো।",
            "Write in a table the sequential stages of the sporophytic and gametophytic generations in the alternation of generations of a fern.",
            r"রেণুধর জনু ($2n$): জাইগোট → ভ্রূণ → পরিণত ফার্ন উদ্ভিদ → সোরাস ও রেণুস্থলী → রেণুমাতৃকোশ। লিঙ্গধর জনু ($n$): রেণু → প্রোথ্যালাস → পুংধানী ও স্ত্রীধানী → শুক্রাণু ও ডিম্বাণু।",
            r"Sporophytic generation ($2n$): Zygote → Embryo → Mature fern plant → Sorus & Sporangium → Spore mother cell. Gametophytic generation ($n$): Spore → Prothallus → Antheridium & Archegonium → Sperm & Ovum.",
            92, "Must-Do Board Classic", [2022, 2023, 2024, 2026],
            table={
                "headers": [r"রেণুধর জনু — ডিপ্লয়েড ($2n$)", r"লিঙ্গধর জনু — হ্যাপ্লয়েড ($n$)"],
                "rows": [
                    ["১. জাইগোট (Zygote)", "১. হ্যাপ্লয়েড রেণু (Spore — মিয়োসিসে সৃষ্ট)"],
                    ["২. ভ্রূণ (Embryo)", "২. প্রোথ্যালাস (Heart-shaped Prothallus)"],
                    ["৩. পূর্ণাঙ্গ ফার্ন উদ্ভিদ (Mature Fern Plant)", "৩. পুংধানী (অ্যান্থেরিডিয়াম) ও স্ত্রীধানী (আর্কিগোনিয়াম)"],
                    ["৪. সোরাস ও রেণুস্থলী (Sorus & Sporangium)", "৪. শুক্রাণু (অ্যান্থেরোজয়েড) ও ডিম্বাণু (গ্যামেট)"],
                    ["৫. রেণুমাতৃকোশ (Spore Mother Cell)", "(শুক্রাণু + ডিম্বাণুর নিষেকে পুনরায় $2n$ জাইগোট সৃষ্টি)"],
                ],
                "caption": "ফার্নের জনুক্রমে রেণুধর ও লিঙ্গধর জনুর ধারাবাহিক দশাসমূহ",
            },
            diagram={
                "type": "science",
                "title": "ফার্নের জনুঃক্রম (Fern Alternation of Generations — WBBSE 2026 Q3.5)",
                "caption": r"ডিপ্লয়েড রেণুধর ($2n$) এবং হ্যাপ্লয়েড লিঙ্গধর ($n$) দশার পর্যায়ক্রমিক চক্র",
                "scene": "fern-lifecycle",
            },
        ),
        _q(
            "3.6", "3.6", GRP_C, 2, "short", CH2,
            "শব্দচিত্রের মাধ্যমে সপুষ্পক উদ্ভিদের যৌন জনন পদ্ধতিটি উপস্থাপন করো।",
            "Present the method of sexual reproduction in flowering plants with the help of a word diagram.",
            r"সপুষ্পক উদ্ভিদের যৌন জনন: পুংকেশরে পরাগরেণু ($n$) ও গর্ভকেশরে ডিম্বাণু ($n$) গঠন → পরাগযোগ → পরাগনালী গঠন → ভ্রূণস্থলীতে প্রবেশ → দ্বিনিষেক (জাইগোট $2n$ ও শস্য $3n$) → ভ্রূণ, বীজ ও ফল গঠন।",
            r"Sexual reproduction in flowering plants: Formation of pollen ($n$) & ovum ($n$) → Pollination → Pollen tube growth → Entry into embryo sac → Double fertilization (Zygote $2n$ & Endosperm $3n$) → Embryo, seed, and fruit formation.",
            91, "Must-Do Board Classic", [2020, 2024, 2026],
            diagram={
                "type": "science",
                "title": "সপুষ্পক উদ্ভিদের যৌন জনন ও নিষেক (Fertilization in Flowering Plants — WBBSE 2026 Q3.6)",
                "caption": "গর্ভমুণ্ডে পরাগরেণুর অঙ্কুরোদ্‌গম, পরাগনালীর বৃদ্ধি ও ডিম্বকে দ্বিনিষেক প্রক্রিয়া",
                "scene": "flower-fertilization",
            },
            steps_bn=[
                r"শব্দচিত্র ধাপ ১: পরাগধানীতে পরাগরেণু ($n$) ও ডিম্বকে ডিম্বাণু ($n$) এবং নির্ণীত নিউক্লিয়াস ($2n$) উৎপত্তি → পরাগযোগ (গর্ভমুণ্ডে পরাগরেণুর স্থানান্তর) → পরাগনালী গঠন ও দুটি পুংগ্যামেট ($n$) সৃষ্টি।",
                r"শব্দচিত্র ধাপ ২: পরাগনালী ডিম্বকরন্ধ্র দিয়ে ভ্রূণস্থলীতে প্রবেশ করে → দ্বিনিষেক [১ম পুংগ্যামেট ($n$) + ডিম্বাণু ($n$) = জাইগোট ($2n$); ২য় পুংগ্যামেট ($n$) + নির্ণীত নিউক্লিয়াস ($2n$) = শস্য নিউক্লিয়াস ($3n$)] → জাইগোট থেকে ভ্রূণ, ডিম্বক থেকে বীজ ও ডিম্বাশয় থেকে ফল সৃষ্টি।",
            ],
            steps_en=[
                r"Word diagram step 1: Production of pollen grains ($n$) in anthers and egg ($n$) + secondary nucleus ($2n$) in embryo sac → Pollination (transfer to stigma) → Pollen tube germination carrying two male gametes ($n$).",
                r"Word diagram step 2: Entry into embryo sac via micropyle → Double fertilization [1st male gamete ($n$) + egg ($n$) = Zygote ($2n$); 2nd male gamete ($n$) + secondary nucleus ($2n$) = Endosperm ($3n$)] → Formation of embryo (from zygote), seed (from ovule), and fruit (from ovary).",
            ],
        ),
        _q(
            "3.7", "3.7", GRP_C, 2, "short", CH2,
            "ক্রোমোজোমের রাসায়নিক উপাদানগুলি একটি ছকের সাহায্যে দেখাও।",
            "Show the chemical constituents of a chromosome with the help of a chart/table.",
            r"ক্রোমোজোমের প্রধান রাসায়নিক উপাদান: (১) নিউক্লিক অ্যাসিড — DNA (~40%) ও RNA (~1.5%); (২) প্রোটিন (~50%) — ক্ষারীয় হিস্টোন ও আম্লিক নন-হিস্টোন; (৩) ধাতব আয়ন ($\text{Ca}^{2+}, \text{Mg}^{2+}$)।",
            r"Main chemical components of a chromosome: (1) Nucleic acids — DNA (~40%) and RNA (~1.5%); (2) Proteins (~50%) — basic histones and acidic non-histones; (3) Metal ions ($\text{Ca}^{2+}, \text{Mg}^{2+}$).",
            92, "Must-Do Board Classic", [2022, 2024, 2026],
            table={
                "headers": ["প্রধান উপাদান (Major Component)", "উপ-বিভাগ ও প্রকার (Sub-types)", "আনুমানিক অনুপাত (Approx. %)"],
                "rows": [
                    ["১. নিউক্লিক অ্যাসিড (Nucleic acid)", "DNA এবং RNA", "DNA প্রায় 40%, RNA প্রায় 1.5%"],
                    ["২. প্রোটিন (Protein)", "ক্ষারীয় হিস্টোন (H1, H2A, H2B, H3, H4) এবং আম্লিক নন-হিস্টোন প্রোটিন", "প্রায় 50%"],
                    ["৩. ধাতব আয়ন (Metal ions)", r"$\text{Ca}^{2+}, \text{Mg}^{2+}, \text{Fe}^{2+}$", "সামান্য পরিমাণ (Trace)"],
                ],
                "caption": "ইউক্যারিওটিক ক্রোমোজোমের রাসায়নিক উপাদানসমূহের ছক",
            },
        ),
        _q(
            "3.8", "3.8", GRP_C, 2, "short", CH3,
            "বংশগতি সম্পর্কিত নীচের শব্দ দুটি ব্যাখ্যা করো — লোকাস, অ্যালিল।",
            "Explain the following two terms related to heredity — Locus, Allele.",
            "লোকাস হলো ক্রোমোজোমের ওপর কোনো নির্দিষ্ট জিনের নির্ধারিত অবস্থানস্থল; অ্যালিল হলো সমসংস্থ ক্রোমোজোমের একই লোকাসে অবস্থিত কোনো নির্দিষ্ট বৈশিষ্ট্য নিয়ন্ত্রণকারী জিনের বিকল্প রূপ।",
            "Locus is the specific physical site of a gene on a chromosome; alleles are alternative forms of the same gene located at the same locus on homologous chromosomes.",
            91, "Must-Do Board Classic", [2018, 2024, 2026],
            steps_bn=[
                "লোকাস (Locus): ক্রোমোজোমের দৈর্ঘ্য বরাবর যে নির্দিষ্ট বিন্দু বা স্থানে কোনো বিশেষ জিন অবস্থান করে, তাকে ওই জিনের লোকাস বলে।",
                r"অ্যালিল (Allele): সমসংস্থ ক্রোমোজোম জোড়ার একই লোকাসে অবস্থিত একটি চারিত্রিক বৈশিষ্ট্যের বিপরীতধর্মী জিনগুলিকে পরস্পরের অ্যালিল বলে। যেমন — মটরগাছের কাণ্ডের দৈর্ঘ্যের জন্য $T$ (দীর্ঘ) ও $t$ (খর্ব) পরস্পরের অ্যালিল।",
            ],
            steps_en=[
                "Locus: The fixed physical position occupied by a specific gene along a chromosome.",
                r"Allele: Alternative forms of a gene at the same locus on homologous chromosomes governing contrasting forms of a character (e.g., $T$ for tall and $t$ for dwarf stem in pea).",
            ],
        ),
        _q(
            "3.9", "3.9", GRP_C, 2, "short", CH3,
            "মানুষের ক্ষেত্রে সন্তানের লিঙ্গ নির্ধারণে পিতার ভূমিকা একটি ক্রসের মাধ্যমে মূল্যায়ন করো।",
            "Evaluate the role of the father in determining the sex of a child in humans through a genetic cross.",
            r"মাতা সর্বদা কেবল $X$ ডিম্বাণু তৈরি করেন, কিন্তু পিতা সমান অনুপাতে $X$ ও $Y$ শুক্রাণু তৈরি করেন; তাই পিতার $X$ শুক্রাণু নিষিক্ত করলে কন্যা ($XX$) এবং $Y$ শুক্রাণু নিষিক্ত করলে পুত্র ($XY$) জন্মায় — অর্থাৎ পিতার ভূমিকাই মুখ্য।",
            r"The mother produces only $X$-bearing ova whereas the father produces both $X$ and $Y$ sperms in a $1:1$ ratio; hence paternal $X$ gives a daughter ($XX$) and paternal $Y$ gives a son ($XY$), proving the father plays the decisive role.",
            95, "Must-Do Board Classic", [2020, 2023, 2024, 2026],
            table={
                "headers": [r"গ্যামেট (মাতা \ পিতা)", r"$22A + X$ (শুক্রাণু)", r"$22A + Y$ (শুক্রাণু)"],
                "rows": [
                    [r"$22A + X$ (ডিম্বাণু)", r"$44A + XX$ (কন্যা সন্তান — 50%)", r"$44A + XY$ (পুত্র সন্তান — 50%)"],
                ],
                "caption": r"মানব লিঙ্গ নির্ধারণ ক্রস: মাতা ($44A+XX$) × পিতা ($44A+XY$)",
            },
            steps_bn=[
                r"মানুষের দেহকোশে মাতার যৌন ক্রোমোজোম $XX$ (হোমোগ্যামেটিক — সকল ডিম্বাণু $22A+X$) এবং পিতার যৌন ক্রোমোজোম $XY$ (হেটেরোগ্যামেটিক — ৫০% শুক্রাণু $22A+X$ ও ৫০% শুক্রাণু $22A+Y$)।",
                r"নিষেকের ফলে $X$ শুক্রাণু + $X$ ডিম্বাণু = $XX$ (কন্যা) এবং $Y$ শুক্রাণু + $X$ ডিম্বাণু = $XY$ (পুত্র) উৎপন্ন হয়; ফলে সন্তানের লিঙ্গ সম্পূর্ণরূপে পিতার শুক্রাণুর ওপরই নির্ভর করে।",
            ],
            steps_en=[
                r"Females are homogametic ($44A + XX$, forming only $22A + X$ ova) while males are heterogametic ($44A + XY$, forming 50% $22A + X$ and 50% $22A + Y$ sperms).",
                r"Fertilization by $X$-sperm yields a daughter ($XX$) and by $Y$-sperm yields a son ($XY$); thus the father's sperm solely determines the child's sex.",
            ],
        ),
        _q(
            "3.10", "3.10", GRP_C, 2, "short", CH3,
            "যদি একজন বর্ণান্ধতার বাহক মহিলা কোনো স্বাভাবিক দৃষ্টিসম্পন্ন পুরুষকে বিবাহ করেন এবং তাদের একটি পুত্র ও একটি কন্যাসন্তান হয়, তাহলে ওই পুত্র ও কন্যার প্রত্যেকের মধ্যে বর্ণান্ধতা প্রকাশিত হবার সম্ভাবনা কত, একটি ক্রসের মাধ্যমে দেখাও।",
            "If a carrier woman for colour blindness marries a man with normal vision and they have one son and one daughter, show through a cross the probability of colour blindness being expressed in each of the son and the daughter.",
            r"বাহক মাতা ($X^C X^c$) × স্বাভাবিক পিতা ($X^C Y$) ক্রসে: পুত্রসন্তানটির বর্ণান্ধ ($X^c Y$) হওয়ার সম্ভাবনা 50% এবং কন্যাসন্তানটির বর্ণান্ধ হওয়ার সম্ভাবনা 0% (যদিও কন্যাটির বাহক $X^C X^c$ হওয়ার সম্ভাবনা 50%)।",
            r"In carrier mother ($X^C X^c$) × normal father ($X^C Y$): the son has a 50% probability of being colour-blind ($X^c Y$), while the daughter has a 0% probability of being colour-blind (50% normal $X^C X^C$, 50% normal-vision carrier $X^C X^c$).",
            94, "Must-Do Board Classic", [2017, 2023, 2025, 2026],
            table={
                "headers": [r"গ্যামেট (মাতা \ পিতা)", r"$X^C$ (শুক্রাণু)", r"$Y$ (শুক্রাণু)"],
                "rows": [
                    [r"$X^C$ (ডিম্বাণু)", r"$X^C X^C$ (স্বাভাবিক কন্যা)", r"$X^C Y$ (স্বাভাবিক পুত্র)"],
                    [r"$X^c$ (ডিম্বাণু)", r"$X^C X^c$ (বাহক কন্যা — স্বাভাবিক দৃষ্টি)", r"$X^c Y$ (বর্ণান্ধ পুত্র)"],
                ],
                "caption": r"বর্ণান্ধতার বাহক মাতা ($X^C X^c$) × স্বাভাবিক পিতা ($X^C Y$)-এর চেকারবোর্ড",
            },
            steps_bn=[
                r"ধরি, স্বাভাবিক দৃষ্টির প্রকট জিন $X^C$ এবং বর্ণান্ধতার প্রচ্ছন্ন জিন $X^c$। বাহক মাতা = $X^C X^c$ এবং স্বাভাবিক পিতা = $X^C Y$।",
                r"উপরের চেকারবোর্ড অনুযায়ী: পুত্রদের মধ্যে অর্ধেক স্বাভাবিক ($X^C Y$) ও অর্ধেক বর্ণান্ধ ($X^c Y$) — তাই পুত্রটির মধ্যে বর্ণান্ধতা প্রকাশের সম্ভাবনা 50%।",
                r"কন্যাদের মধ্যে অর্ধেক সম্পূর্ণ স্বাভাবিক ($X^C X^C$) ও অর্ধেক বাহক ($X^C X^c$), অর্থাৎ কেউই বর্ণান্ধ নয় — তাই কন্যাটির মধ্যে বর্ণান্ধতা প্রকাশের সম্ভাবনা 0%।",
            ],
            steps_en=[
                r"Let $X^C$ be the normal dominant allele and $X^c$ the recessive colour-blindness allele. Carrier mother = $X^C X^c$, normal father = $X^C Y$.",
                r"From the checkerboard: sons are 50% normal ($X^C Y$) and 50% colour-blind ($X^c Y$) — so the son's probability of expressing colour blindness is 50%.",
                r"Daughters are 50% completely normal ($X^C X^C$) and 50% phenotypically normal carriers ($X^C X^c$) — so the daughter's probability of expressing colour blindness is 0%.",
            ],
        ),
        _q(
            "3.11", "3.11", GRP_C, 2, "short", CH4,
            "লবণ সহনে সুন্দরী গাছের লবণগ্রন্থির ভূমিকা ব্যাখ্যা করো।",
            "Explain the role of salt glands of the Sundari tree in salt tolerance.",
            "সুন্দরী গাছ লবণাক্ত মাটি থেকে জলের সঙ্গে প্রচুর লবণ শোষণ করে; এর পাতার ত্বকে অবস্থিত লবণগ্রন্থি অতিরিক্ত লবণ কোশ থেকে বাইরে নির্গত করে দেহের অভিস্রবণীয় ভারসাম্য রক্ষা করে ও লবণের বিষক্রিয়া প্রতিরোধ করে।",
            "Growing in saline mangrove soil, the Sundari tree absorbs excess salt with water; specialized salt glands in its leaf epidermis actively excrete excess salt onto the leaf surface, maintaining osmotic balance and preventing salt toxicity.",
            91, "Must-Do Board Classic", [2017, 2024, 2026],
            steps_bn=[
                "অতিরিক্ত লবণ নির্গমন: লবণাম্বু পরিবেশে জন্মানো সুন্দরী (Heritiera fomes) উদ্ভিদ মূলের মাধ্যমে জলের সঙ্গে অতিরিক্ত সোডিয়াম ক্লোরাইড শোষণ করে। পাতার বহিঃত্বকে অবস্থিত বিশেষ লবণগ্রন্থি এই অতিরিক্ত লবণকে পাতার উপরিভাগে রেচিত করে দেয়।",
                "অভিস্রবণীয় ভারসাম্য ও কোশ সুরক্ষা: এর ফলে উদ্ভিদ কোশে লবণের ঘনত্ব বিপজ্জনক মাত্রায় পৌঁছাতে পারে না, প্রোটোপ্লাজম লবণের বিষক্রিয়া থেকে রক্ষা পায় এবং জলশোষণ স্বাভাবিক থাকে।",
            ],
            steps_en=[
                "Active salt excretion: Sundari trees (Heritiera fomes) inhabit saline coastal soils and take up excess NaCl with water; epidermal salt glands on leaves actively pump out excess salt onto the leaf exterior.",
                "Osmotic protection: This prevents toxic salt accumulation in cells, protects protoplasmic enzymes, and maintains cellular water-salt homeostasis.",
            ],
        ),
        _q(
            "3.12", "3.12", GRP_C, 2, "short", CH4,
            "ডারউইনের অভিব্যক্তি সংক্রান্ত তত্ত্বের নিম্নলিখিত দুটি প্রতিপাদ্য বিষয় ব্যাখ্যা করো: অত্যধিক হারে বংশবৃদ্ধি, প্রাকৃতিক নির্বাচন।",
            "Explain the following two postulates of Darwin's theory of evolution: Overproduction, Natural selection.",
            "অত্যধিক হারে বংশবৃদ্ধি: প্রতিটি জীবের জ্যামিতিক হারে বিপুল অপত্য উৎপাদনের সহজাত প্রবণতা আছে (যেমন স্যামন মাছ ও ঝিনুক)। প্রাকৃতিক নির্বাচন: অনুকূল প্রকরণযুক্ত যোগ্যতম জীবেরা প্রকৃতির দ্বারা নির্বাচিত হয়ে টিকে থাকে ও বংশবিস্তার করে।",
            "Overproduction: Every organism tends to multiply at a geometric rate far exceeding available resources (e.g., salmon, oysters). Natural selection: Nature selects organisms possessing advantageous variations to survive and reproduce while eliminating less fit ones.",
            92, "Must-Do Board Classic", [2023, 2024, 2026],
            steps_bn=[
                "অত্যধিক হারে বংশবৃদ্ধি (Overproduction): ডারউইনের মতে, জীবজগতের প্রতিটি প্রজাতিই জ্যামিতিক হারে প্রচুর সংখ্যক অপত্য সৃষ্টি করে। যেমন — একটি স্ত্রী স্যামন মাছ এক ঋতুতে প্রায় ৩ কোটি ডিম পাড়ে এবং একটি ঝিনুক বছরে কোটি কোটি ডিম্বাণু ছাড়ে।",
                "প্রাকৃতিক নির্বাচন (Natural selection): সীমিত খাদ্য ও বাসস্থানের জন্য জীবনসংগ্রামে যেসব জীব অনুকূল প্রকরণযুক্ত, প্রকৃতি তাদেরই বেঁচে থাকা ও প্রজননের জন্য নির্বাচিত করে ('যোগ্যতমের উদ্‌বর্তন') এবং প্রতিকূল বৈশিষ্ট্যযুক্ত জীবেরা ধীরে ধীরে বিলুপ্ত হয়।",
            ],
            steps_en=[
                "Overproduction: Organisms possess an inherent tendency to reproduce geometrically in enormous numbers (e.g., a female salmon lays ~30 million eggs per season; an oyster releases millions of eggs yearly).",
                "Natural selection: In the struggle for existence, organisms with beneficial heritable variations are favoured by nature to survive and leave more offspring, while unadapted forms perish.",
            ],
        ),
        _q(
            "3.13", "3.13", GRP_C, 2, "short", CH4,
            "মৌমাছি তার ওয়াগ্‌ল নৃত্যের মাধ্যমে কীভাবে মৌচাক ও সূর্যের অবস্থানের সাপেক্ষে খাদ্যের উৎসের অবস্থান প্রকাশ করে?",
            "How does a honeybee communicate the location of a food source relative to the hive and the Sun through its waggle dance?",
            "খাদ্য ১০০ মিটারের বেশি দূরে থাকলে মৌমাছি উল্লম্ব মৌচাকে ইংরেজি '8' আকৃতিতে নেচে উদর আন্দোলিত করে; উদর কম্পনের গতি দূরত্ব জানায় এবং মধ্যবর্তী সরলরেখার ঊর্ধ্বমুখী বা নিম্নমুখী কৌণিক অভিমুখ সূর্যের সাপেক্ষে খাদ্যের দিক নির্দেশ করে।",
            "When food is >100 m away, the bee dances in a figure-'8' on the vertical comb, waggling its abdomen along the central run; waggle frequency indicates distance from the hive, and the angle of the run relative to vertical encodes direction relative to the Sun.",
            92, "Must-Do Board Classic", [2023, 2025, 2026],
            steps_bn=[
                "মৌচাকের সাপেক্ষে দূরত্ব প্রকাশ: খাদ্যের উৎস ১০০ মিটারের বেশি দূরে হলে সন্ধানী কর্মী মৌমাছি ইংরেজি '8' আকৃতির গতিপথে নাচে এবং মাঝের সরলরৈখিক পথে উদর আন্দোলিত (ওয়াগ্‌ল) করে। প্রতি একক সময়ে ওয়াগ্‌ল চক্রের সংখ্যা কম হলে খাদ্য বেশি দূরে এবং বেশি হলে অপেক্ষাকৃত কাছে বোঝায়।",
                "সূর্যের সাপেক্ষে দিক নির্দেশ: উল্লম্ব মৌচাকে ওয়াগ্‌ল নৃত্যের সরলরৈখিক অভিমুখ সরাসরি ঊর্ধ্বমুখী হলে খাদ্য সূর্যের দিকে, নিম্নমুখী হলে সূর্যের ঠিক বিপরীত দিকে, আর উল্লম্ব রেখার সঙ্গে যে কোণ করে নাচে, সূর্যের সঙ্গে ঠিক সেই কোণে খাদ্যের উৎস অবস্থিত থাকে।",
            ],
            steps_en=[
                "Distance relative to the hive: For food beyond 100 m, the scout bee executes a figure-'8' dance waggling its abdomen on the straight central run; slower waggle cycles (fewer turns per unit time) signal greater distance.",
                "Direction relative to the Sun: On the vertical comb, an upward waggle run signals food directly toward the Sun, a downward run signals food directly opposite to the Sun, and an angled run indicates the exact angle to fly relative to the Sun's azimuth.",
            ],
        ),
        _q(
            "3.14", "3.14", GRP_C, 2, "short", CH5,
            "মানব স্বাস্থ্য ও জীবজগতের ওপর শব্দদূষণের একটি করে প্রভাব লেখো।",
            "Write one effect each of noise pollution on human health and on the living world (wildlife).",
            "মানব স্বাস্থ্যে প্রভাব: তীব্র শব্দের প্রভাবে অন্তঃকর্ণের ককলিয়ার কোশ ক্ষতিগ্রস্ত হয়ে আংশিক বা স্থায়ী বধিরতা ও উচ্চ রক্তচাপ ঘটে। জীবজগতে প্রভাব: অতিরিক্ত শব্দে বন্যপ্রাণী ও পাখির প্রজনন, যোগাযোগ ও পরিযান ব্যাহত হয় এবং আবাসস্থল ত্যাগ করে।",
            "On human health: Chronic loud noise damages inner-ear hair cells causing hearing loss/deafness and raises blood pressure/stress. On wildlife: Disrupts communication, breeding, foraging, and migration of birds and wild animals, forcing habitat abandonment.",
            87, "High Priority", [2019, 2025, 2026],
            steps_bn=[
                "মানব স্বাস্থ্যের ওপর প্রভাব: দীর্ঘদিন ধরে ৮৫–৯০ ডেসিবেলের বেশি তীব্র শব্দের সংস্পর্শে থাকলে অন্তঃকর্ণের ককলিয়া ও কানের পর্দা ক্ষতিগ্রস্ত হয়ে স্থায়ী বধিরতা দেখা দেয় এবং রক্তচাপ, হৃৎস্পন্দন ও মানসিক উদ্বেগ বৃদ্ধি পায়।",
                "জীবজগতের ওপর প্রভাব: অতিরিক্ত শব্দের কারণে পাখি ও বন্যপ্রাণীদের প্রজনন, ডিম ফোটানো, শিকার-সতর্কতা সংকেত আদান-প্রদান ও পরিযান মারাত্মকভাবে ব্যাহত হয় এবং অনেক প্রাণী নিরাপদ আশ্রয়ের খোঁজে এলাকা ছেড়ে চলে যায়।",
            ],
            steps_en=[
                "Effect on human health: Prolonged exposure above 85–90 dB damages the cochlea and eardrum causing permanent deafness, besides triggering hypertension, insomnia, and stress.",
                "Effect on living world: Excess noise disrupts avian vocal communication, nesting, breeding, and migration routes, driving wild animals away from their natural habitats.",
            ],
        ),
        _q(
            "3.15", "3.15", GRP_C, 2, "short", CH5,
            "\"সুন্দরবনের একটি পরিবেশগত সমস্যা হলো দূষণ\" — সুন্দরবন অঞ্চলে দূষণের চারটি উৎস চিহ্নিত করো।",
            "\"Pollution is an environmental problem of the Sundarbans\" — identify four sources of pollution in the Sundarbans region.",
            "সুন্দরবন অঞ্চলে দূষণের ৪টি প্রধান উৎস: (১) যন্ত্রচালিত নৌকা, লঞ্চ ও জাহাজ থেকে নির্গত তেল ও গ্রিজ; (২) পর্যটকদের ফেলা প্লাস্টিক ও অপচনশীল আবর্জনা; (৩) পার্শ্ববর্তী কৃষিজমির রাসায়নিক সার ও কীটনাশক; (৪) নিকটবর্তী শহর ও শিল্পাঞ্চলের শোধনহীন নিকাশি বর্জ্য।",
            "Four key sources of pollution in the Sundarbans: (1) Oil and grease leaks from motorized boats, launches, and cargo vessels; (2) Plastic and non-biodegradable tourist litter; (3) Agricultural chemical fertilizers and pesticides washed in by rain; (4) Untreated municipal sewage and industrial effluents carried downstream by rivers.",
            88, "High Priority", [2023, 2024, 2026],
            steps_bn=[
                "১. জলযান ও তেল নিঃসরণ: নদী ও খাঁড়িতে চলাচলকারী ভুটভুটি, লঞ্চ ও পণ্যবাহী জাহাজ থেকে নির্গত পোড়া তেল, ডিজেল ও গ্রিজ জলে মিশে জলজ জীবের ক্ষতি করে।",
                "২. পর্যটন বর্জ্য ও প্লাস্টিক: পর্যটকদের ফেলা প্লাস্টিকের বোতল, পলিথিন ও খাদ্যের প্যাকেট ম্যানগ্রোভ মাটি ও জলাশয় দূষিত করে।",
                "৩. কৃষিজ রাসায়নিক বর্জ্য: সংলগ্ন দ্বীপের চাষের জমি থেকে রাসায়নিক সার, কীটনাশক ও আগাছানাশক বৃষ্টির জলে ধুয়ে খাঁড়ির জলে মেশে।",
                "৪. শহর ও শিল্পাঞ্চলের বর্জ্য: কলকাতা ও আশপাশের শিল্পাঞ্চলের শোধনহীন নর্দমার জল ও ভারী ধাতুযুক্ত শিল্পবর্জ্য হুগলি-বিদ্যাধরী নদীপথে সুন্দরবনে এসে পড়ে।",
            ],
            steps_en=[
                "1. Motorized vessels & oil spills: Diesel, burnt oil, and grease leaked from ferries, trawlers, and cargo ships pollute estuarine waters.",
                "2. Tourist plastic waste: Discarded plastic bottles, polythene bags, and food wrappers choke mangrove roots and aquatic fauna.",
                "3. Agricultural run-off: Chemical fertilizers and pesticides from adjacent farmlands wash into tidal creeks.",
                "4. Urban sewage & industrial effluents: Untreated municipal wastewater and heavy-metal effluents from upstream cities and factories flow into the Sundarbans delta.",
            ],
        ),
        _q(
            "3.16", "3.16", GRP_C, 2, "short", CH5,
            "নাইট্রোজেন চক্র ব্যাহত হলে যে যে সমস্যা সৃষ্টি হয় তার দুটি উল্লেখ করো।",
            "Mention two problems that arise when the nitrogen cycle is disrupted.",
            "(১) বায়ুতে নাইট্রাস অক্সাইড ও নাইট্রোজেন অক্সাইড বেড়ে বিশ্ব উষ্ণায়ন ও অম্লবৃষ্টি ঘটে; (২) জলাশয়ে অতিরিক্ত নাইট্রেট মিশে ইউট্রফিকেশন ও অ্যালগাল ব্লুম ঘটে এবং জলজ প্রাণীর মৃত্যু হয়।",
            "(1) Elevated atmospheric nitrous oxide and nitrogen oxides drive global warming and acid rain; (2) Excess nitrates leaching into water bodies trigger eutrophication, algal blooms, and aquatic mortality.",
            91, "Must-Do Board Classic", [2023, 2024, 2025, 2026],
            steps_bn=[
                r"বিশ্ব উষ্ণায়ন ও অম্লবৃষ্টি: নাইট্রোজেন চক্রের ভারসাম্য নষ্ট হলে বায়ুমণ্ডলে গ্রিনহাউস গ্যাস $\text{N}_2\text{O}$ বেড়ে বিশ্ব উষ্ণায়ন ঘটায় এবং $\text{NO}_2$ বৃষ্টির জলে মিশে নাইট্রিক অ্যাসিড ($\text{HNO}_3$) সৃষ্টি করে অম্লবৃষ্টি ঘটায়।",
                "ইউট্রফিকেশন ও জলজ বাস্তুতন্ত্র ধ্বংস: কৃষিজমি থেকে অতিরিক্ত নাইট্রেট জলাশয়ে ধুয়ে এসে অ্যালগাল ব্লুম তৈরি করে, ফলে জলে অক্সিজেনের ঘাটতি দেখা দেয় ও মাছ-সহ জলজ প্রাণী মারা যায়।",
            ],
            steps_en=[
                r"Global warming & Acid rain: Excess $\text{N}_2\text{O}$ intensifies greenhouse warming while atmospheric $\text{NO}_2$ dissolves in rain to form nitric acid ($\text{HNO}_3$), causing acid rain.",
                "Eutrophication: Excess nitrate run-off stimulates algal blooms in lakes and ponds, depleting dissolved oxygen and killing fish and aquatic life.",
            ],
        ),
        _q(
            "3.17", "3.17", GRP_C, 2, "short", CH5,
            "কুমির ও রেড পান্ডা প্রতিটির সংরক্ষণের পদ্ধতিগুলি যথাক্রমে ব্যাখ্যা করো।",
            "Briefly explain the conservation methods for Crocodile and Red Panda respectively.",
            "কুমির সংরক্ষণ: 'প্রজেক্ট ক্রোকোডাইল'-এর অধীনে সুন্দরবন ও ভিতরকণিকায় অভয়ারণ্য সৃষ্টি এবং ক্যাপটিভ ব্রিডিং ('গ্রো অ্যান্ড রিলিজ') পদ্ধতিতে ডিম ফুটিয়ে বাচ্চা বড় করে প্রকৃতিতে ছাড়া হয়। রেড পান্ডা সংরক্ষণ: সিঙ্গালিলা ও নেওড়া ভ্যালির মতো সংরক্ষিত বনে বাঁশবন রক্ষা, চোরাশিকার রোধ এবং দার্জিলিং চিড়িয়াখানায় ক্যাপটিভ ব্রিডিং করা হয়।",
            "Crocodile conservation: Under Project Crocodile, establishing sanctuaries (Sundarbans, Bhitarkanika) and 'Grow and Release' captive breeding/rearing of hatchlings before wild release. Red Panda conservation: Protecting Himalayan bamboo forests in parks like Singalila and Neora Valley, preventing poaching, and captive breeding at Darjeeling Zoo.",
            91, "Must-Do Board Classic", [2020, 2024, 2025, 2026],
            steps_bn=[
                "কুমির সংরক্ষণ পদ্ধতি: ১৯৭৫ সালে UNDP ও FAO-এর সহায়তায় 'প্রজেক্ট ক্রোকোডাইল' চালু করে সুন্দরবনের ভগবতপুর ও ওড়িশার ভিতরকণিকায় প্রজনন কেন্দ্র গড়ে তোলা হয়েছে; এখানে প্রাকৃতিক বাসা থেকে ডিম সংগ্রহ করে কৃত্রিমভাবে ফোটানো ও বড় করে (ক্যাপটিভ ব্রিডিং / Grow & Release) নিরাপদ জলাশয়ে ছেড়ে দেওয়া হয়।",
                "রেড পান্ডা সংরক্ষণ পদ্ধতি: পূর্ব হিমালয়ের সিঙ্গালিলা, নেওড়া ভ্যালি ও কাঞ্চনজঙ্ঘা জাতীয় উদ্যানে বাঁশবন ও চিরহরিৎ অরণ্য সংরক্ষণ, চোরাশিকার রোধ এবং দার্জিলিং-এর পদ্মজা নাইডু হিমালয়ান জুওলজিক্যাল পার্কে ক্যাপটিভ ব্রিডিং-এর মাধ্যমে সংখ্যা বাড়িয়ে বনে পুনর্বাসন করা হয়।",
            ],
            steps_en=[
                "Crocodile conservation: Launched in 1975 under Project Crocodile (with UNDP/FAO), centres like Bhagabatpur (Sundarbans) and Bhitarkanika collect eggs from the wild, hatch and rear young crocodiles in captivity ('Grow and Release'), and release them into protected sanctuaries.",
                "Red Panda conservation: Preserving bamboo habitats in Singalila, Neora Valley, and Khangchendzonga National Parks, enforcing anti-poaching patrols, and running captive breeding and reintroduction at Padmaja Naidu Himalayan Zoological Park, Darjeeling.",
            ],
        ),

        # ================= GROUP D: 6 MAIN + 6 OR (12 QUESTIONS, 5M EACH) =================
        _q(
            "4.1", "4.1", GRP_D, 5, "diagram", CH1,
            "মানুষের স্নায়ুকোশের একটি বিজ্ঞানসম্মত চিত্র অঙ্কন করো এবং নিম্নলিখিত অংশগুলো চিহ্নিত করো (৩ + ২ = ৫):\n(ক) সোয়ান কোশ  (খ) ডেনড্রাইট  (গ) মায়েলিন শিথ  (ঘ) র‍্যানভিয়ারের পর্ব",
            "Draw a neat scientific diagram of a human neuron and label the following parts (3 + 2 = 5):\n(a) Schwann cell  (b) Dendrite  (c) Myelin sheath  (d) Node of Ranvier",
            "মানুষের একটি আদর্শ স্নায়ুকোশের (নিউরোন) পরিচ্ছন্ন বিজ্ঞানসম্মত চিত্র অঙ্কন করে (ক) সোয়ান কোশ, (খ) ডেনড্রাইট, (গ) মায়েলিন শিথ এবং (ঘ) র‍্যানভিয়ারের পর্ব সঠিকভাবে চিহ্নিত করতে হবে।",
            "Draw a neat scientific diagram of a human myelinated neuron and accurately label (a) Schwann cell, (b) Dendrite, (c) Myelin sheath, and (d) Node of Ranvier.",
            98, "Must-Do Board Classic", [2018, 2022, 2024, 2026],
            diagram={
                "type": "science",
                "title": "মানুষের স্নায়ুকোশ / নিউরোন (Human Neuron — WBBSE 2026 Q4.1)",
                "caption": "বোর্ড-নির্ধারিত ৪টি চিহ্নিত অংশ: [ক] সোয়ান কোশ, [খ] ডেনড্রাইট, [গ] মায়েলিন শিথ, [ঘ] র‍্যানভিয়ারের পর্ব",
                "scene": "neuron",
                "labels": [
                    {"id": "schwann", "bn": "সোয়ান কোশ [ক]", "en": "Schwann cell [a]"},
                    {"id": "dendron", "bn": "ডেনড্রাইট [খ]", "en": "Dendrite [b]"},
                    {"id": "myelin", "bn": "মায়েলিন শিথ [গ]", "en": "Myelin sheath [c]"},
                    {"id": "ranvier", "bn": "র‍্যানভিয়ারের পর্ব [ঘ]", "en": "Node of Ranvier [d]"},
                ],
            },
            steps_bn=[
                "ডেনড্রাইট [খ]: তারকাকার কোশদেহের (সাইটন) ডেনড্রন থেকে নির্গত সূক্ষ্ম শাখাগুলিকে (খ) ডেনড্রাইট হিসেবে চিহ্নিত করো।",
                "মায়েলিন শিথ [গ]: দীর্ঘ অ্যাক্সনের চারপাশে খণ্ডিত লিপিডময় আবরণীকে (গ) মায়েলিন শিথ হিসেবে চিহ্নিত করো।",
                "সোয়ান কোশ [ক]: মায়েলিন শিথের ওপর নিউক্লিয়াসযুক্ত চ্যাপ্টা কোশকে (ক) সোয়ান কোশ হিসেবে চিহ্নিত করো।",
                "র‍্যানভিয়ারের পর্ব [ঘ]: দুটি মায়েলিন খণ্ডের মাঝের অনাবৃত খাঁজটিকে (ঘ) র‍্যানভিয়ারের পর্ব হিসেবে চিহ্নিত করো।",
            ],
            steps_en=[
                "Dendrite [b]: Label the fine terminal branches arising from dendrons of the star-shaped cyton as (b) Dendrite.",
                "Myelin sheath [c]: Label the segmented fatty insulating layer wrapping the long axon as (c) Myelin sheath.",
                "Schwann cell [a]: Label the nucleated cell overlying the myelin segment as (a) Schwann cell.",
                "Node of Ranvier [d]: Label the unmyelinated constriction gap between consecutive myelin segments as (d) Node of Ranvier.",
            ],
            tip_bn="ডেনড্রাইট চিহ্নিত করার সময় ডেনড্রনের সূক্ষ্ম শাখা-প্রশাখার অগ্রভাগে নির্দেশক রেখা বসাবে এবং কোশদেহের ভেতর নিউক্লিয়াস ও নিজল দানা স্পষ্ট করে আঁকবে।",
            tip_en="Point the leader line for Dendrite directly to the fine outer branches of a dendron, and clearly draw the nucleus, Nissl granules, and axon terminal.",
        ),
        _q(
            "4.1-or", "4.1 (অথবা / OR)", GRP_D, 5, "diagram", CH2,
            "একটি ইউক্যারিওটিক ক্রোমোজোমের বিজ্ঞানসম্মত চিত্র অঙ্কন করো এবং নিম্নলিখিত অংশগুলো চিহ্নিত করো (৩ + ২ = ৫):\n(ক) ক্রোমাটিড  (খ) মুখ্য খাঁজ  (গ) নিউক্লিওলার অর্গানাইজার  (ঘ) টেলোমিয়ার",
            "Draw a neat scientific diagram of a eukaryotic chromosome and label the following parts (3 + 2 = 5):\n(a) Chromatid  (b) Primary constriction  (c) Nucleolar organiser  (d) Telomere",
            "একটি ইউক্যারিওটিক ক্রোমোজোমের পরিচ্ছন্ন চিত্র অঙ্কন করে (ক) ক্রোমাটিড, (খ) মুখ্য খাঁজ (সেন্ট্রোমিয়ার), (গ) নিউক্লিওলার অর্গানাইজার (গৌণ খাঁজ) এবং (ঘ) টেলোমিয়ার চিহ্নিত করতে হবে।",
            "Draw a neat scientific diagram of a eukaryotic chromosome and accurately label (a) Chromatid, (b) Primary constriction (centromere), (c) Nucleolar organiser (secondary constriction), and (d) Telomere.",
            97, "Must-Do Board Classic", [2019, 2022, 2024, 2026],
            diagram={
                "type": "science",
                "title": "ইউক্যারিওটিক ক্রোমোজোম (Eukaryotic Chromosome — WBBSE 2026 Q4.1 OR)",
                "caption": "বোর্ড-নির্ধারিত ৪টি চিহ্নিত অংশ: [ক] ক্রোমাটিড, [খ] মুখ্য খাঁজ, [গ] নিউক্লিওলার অর্গানাইজার, [ঘ] টেলোমিয়ার",
                "scene": "chromosome",
                "labels": [
                    {"id": "chromatid", "bn": "ক্রোমাটিড [ক]", "en": "Chromatid [a]"},
                    {"id": "centromere", "bn": "মুখ্য খাঁজ (সেন্ট্রোমিয়ার) [খ]", "en": "Primary constriction (Centromere) [b]"},
                    {"id": "secondary", "bn": "নিউক্লিওলার অর্গানাইজার [গ]", "en": "Nucleolar organiser [c]"},
                    {"id": "telomere", "bn": "টেলোমিয়ার [ঘ]", "en": "Telomere [d]"},
                ],
            },
            steps_bn=[
                "ক্রোমাটিড [ক]: ক্রোমোজোমের দৈর্ঘ্য বরাবর দুটি সমান্তরাল সিস্টার অর্ধাংশের একটিকে (ক) ক্রোমাটিড হিসেবে চিহ্নিত করো।",
                "মুখ্য খাঁজ [খ]: দুটি ক্রোমাটিডের সংযোগস্থলে অবস্থিত অরঞ্জিত সংকোচন বা সেন্ট্রোমিয়ার অঞ্চলকে (খ) মুখ্য খাঁজ হিসেবে চিহ্নিত করো।",
                "নিউক্লিওলার অর্গানাইজার [গ]: স্যাটেলাইটের ঠিক নীচে অবস্থিত গৌণ খাঁজটিকে (গ) নিউক্লিওলার অর্গানাইজার (NOR) হিসেবে চিহ্নিত করো।",
                "টেলোমিয়ার [ঘ]: ক্রোমোজোমের বাহুর প্রান্তীয় অংশটিকে (ঘ) টেলোমিয়ার হিসেবে চিহ্নিত করো।",
            ],
            steps_en=[
                "Chromatid [a]: Label one of the two longitudinal parallel sister halves of the chromosome as (a) Chromatid.",
                "Primary constriction [b]: Label the pinched centromeric junction uniting the two chromatids as (b) Primary constriction.",
                "Nucleolar organiser [c]: Label the secondary constriction immediately beneath the satellite as (c) Nucleolar organiser (NOR).",
                "Telomere [d]: Label the protective terminal tip of the chromosome arm as (d) Telomere.",
            ],
        ),
        _q(
            "4.2", "4.2", GRP_D, 5, "long", CH2,
            "জীবজগতের পাঁচটি অযৌন জনন পদ্ধতি উপযুক্ত উদাহরণসহ বর্ণনা করো। (১ × ৫ = ৫)",
            "Describe five methods of asexual reproduction in the living world with suitable examples. (1 × 5 = 5)",
            "জীবজগতের পাঁচটি প্রধান অযৌন জনন পদ্ধতি হলো: (১) বিভাজন (অ্যামিবা, প্লাসমোডিয়াম), (২) কোরকোদ্‌গম (ইস্ট, হাইড্রা), (৩) খণ্ডীভবন (স্পাইরোগাইরা), (৪) পুনরুৎপাদন (প্ল্যানেরিয়া) এবং (৫) রেণু উৎপাদন (মস, ফার্ন, মিউকর)।",
            "The five major modes of asexual reproduction are: (1) Fission (Amoeba, Plasmodium), (2) Budding (Yeast, Hydra), (3) Fragmentation (Spirogyra), (4) Regeneration (Planaria), and (5) Sporulation / Spore formation (Moss, Fern, Mucor).",
            93, "Must-Do Board Classic", [2019, 2023, 2025, 2026],
            steps_bn=[
                "১. বিভাজন (Fission): এককোশী জীবের মাতৃকোশ সমান দুই ভাগে (দ্বিবিভাজন — অ্যামিবা, ব্যাকটেরিয়া) অথবা প্রতিকূল পরিবেশে সিস্টের মধ্যে বহু ভাগে (বহুবিভাজন — প্লাসমোডিয়াম, অ্যামিবা) বিভক্ত হয়ে নতুন অপত্য সৃষ্টি করে।",
                "২. কোরকোদ্‌গম (Budding): জনিতৃ জীবদেহের উপরিভাগে একটি ছোটো কোরক বা বাড উৎপন্ন হয়ে বৃদ্ধি পায় এবং মাতৃদেহ থেকে বিচ্ছিন্ন হয়ে নতুন অপত্য জীব গঠন করে। উদাহরণ — ইস্ট ও হাইড্রা।",
                "৩. খণ্ডীভবন (Fragmentation): সূত্রাকার জনিতৃ জীবের দেহ আঘাত বা জলস্রোতে একাধিক খণ্ডে ভেঙে যায় এবং প্রতিটি খণ্ড মাইটোসিস বিভাজনের দ্বারা পূর্ণাঙ্গ নতুন জীবে পরিণত হয়। উদাহরণ — স্পাইরোগাইরা শৈবাল।",
                "৪. পুনরুৎপাদন (Regeneration): জনিতৃ জীবের দেহ একাধিক খণ্ডে বিচ্ছিন্ন হলে প্রতিটি বিচ্ছিন্ন খণ্ডের কোশ বিভাজিত ও বিভেদিত হয়ে সম্পূর্ণ নতুন অপত্য জীব সৃষ্টি করে। উদাহরণ — প্ল্যানেরিয়া ও স্পঞ্জ।",
                "৫. রেণু উৎপাদন (Spore formation / Sporulation): রেণুস্থলীতে উৎপন্ন এককোশী চলরেণু (জুস্পোর) বা অচলরেণু বাতাস বা জলের মাধ্যমে ছড়িয়ে পড়ে এবং অনুকূল পরিবেশে অঙ্কুরিত হয়ে নতুন উদ্ভিদ গঠন করে। উদাহরণ — মিউকর, পেনিসিলিয়াম, মস ও ফার্ন।",
            ],
            steps_en=[
                "1. Fission: The parent unicellular organism divides into two equal daughter cells (binary fission — Amoeba, bacteria) or many daughter cells within a cyst (multiple fission — Plasmodium, Amoeba).",
                "2. Budding: A small outgrowth (bud) forms on the parent body, grows, and detaches to develop into an independent individual (e.g., Yeast, Hydra).",
                "3. Fragmentation: The filamentous parent body breaks into two or more fragments, each growing mitotically into a new complete organism (e.g., Spirogyra).",
                "4. Regeneration: Detached body parts of an organism regenerate missing tissues to form complete new individuals (e.g., Planaria, sponges).",
                "5. Spore formation (Sporulation): Specialized unicellular spores (zoospores, conidia, or sporangiospores) disperse and germinate under favourable conditions into new individuals (e.g., Mucor, Penicillium, moss, fern).",
            ],
        ),
        _q(
            "4.2-or", "4.2 (অথবা / OR)", GRP_D, 5, "long", CH2,
            "মাইটোসিস ও মিয়োসিসের মধ্যে নিম্নলিখিত তিনটি বিষয়ে পার্থক্য নিরূপণ করো — সংঘটনের স্থান, ক্রোমোজোম বিভাজনের প্রকৃতি, উৎপন্ন কোশের সংখ্যা। পাথরকুচির অঙ্গজ বংশবিস্তার কীভাবে সম্পন্ন হয়? (৩ + ২ = ৫)",
            "Distinguish between mitosis and meiosis on the basis of the following three criteria — Site of occurrence, Nature of chromosome division, Number of cells produced. How does vegetative propagation occur in Bryophyllum (Patharkuchi)? (3 + 2 = 5)",
            "মাইটোসিস দেহকোশে ঘটে (সমবিভাজন, ২টি অপত্য কোশ); মিয়োসিস জনন মাতৃকোশে ঘটে (হ্রাসবিভাজন, ৪টি অপত্য কোশ)। পাথরকুচির পাতার কিনারার খাঁজ থেকে অস্থানিক পত্রাশ্রয়ী মুকুল ও মূল সৃষ্টি হয়ে নতুন চারাগাছ জন্মায়।",
            "Mitosis occurs in somatic cells (equational, 2 daughter cells), while meiosis occurs in reproductive mother cells (reductional, 4 daughter cells). Bryophyllum propagates vegetatively via adventitious epiphyllous buds and roots emerging along its leaf notches.",
            94, "Must-Do Board Classic", [2018, 2022, 2026],
            table={
                "headers": ["পার্থক্যের বিষয় (Criterion)", "মাইটোসিস (Mitosis)", "মিয়োসিস (Meiosis)"],
                "rows": [
                    ["১. সংঘটনের স্থান (Site of occurrence)", "উদ্ভিদ ও প্রাণীর দেহকোশে (ভাজক কলা, ভ্রূণ ও দেহমাতৃকোশে) ঘটে।", "উদ্ভিদের রেণুমাতৃকোশ এবং প্রাণীর শুক্রাশয় ও ডিম্বাশয়ের জনন মাতৃকোশে ঘটে।"],
                    ["২. ক্রোমোজোম বিভাজনের প্রকৃতি (Nature of chromosome division)", r"সমবিভাজন — প্রতিটি ক্রোমোজোম একবার বিভক্ত হয় এবং অপত্য কোশে ক্রোমোজোম সংখ্যা মাতৃকোশের সমান ($2n$) থাকে।", r"হ্রাসবিভাজন — ক্রোমোজোম একবার বিভক্ত হলেও নিউক্লিয়াস দু-বার বিভক্ত হওয়ায় অপত্য কোশে ক্রোমোজোম সংখ্যা অর্ধেক ($n$) হয়।"],
                    ["৩. উৎপন্ন কোশের সংখ্যা (Number of daughter cells)", "একটি মাতৃকোশ থেকে ২টি অপত্য কোশ উৎপন্ন হয়।", "একটি মাতৃকোশ থেকে ৪টি অপত্য কোশ উৎপন্ন হয়।"],
                ],
                "caption": "মাইটোসিস ও মিয়োসিস কোশবিভাজনের তুলনামূলক পার্থক্য",
            },
            steps_bn=[
                "মাইটোসিস ও মিয়োসিসের পার্থক্য: উপরের সারণিতে নির্ধারিত তিনটি বিষয়ের ভিত্তিতে স্পষ্ট পার্থক্য দেখানো হয়েছে।",
                "পাথরকুচির অঙ্গজ বংশবিস্তার — পত্রাশ্রয়ী মুকুল গঠন: পাথরকুচি (Bryophyllum) উদ্ভিদের রসালো পাতার কিনারার খাঁজগুলিতে অস্থানিক ভাজক কলা থেকে পত্রাশ্রয়ী মুকুল (Epiphyllous buds) জন্মায়।",
                "নতুন উদ্ভিদ সৃষ্টি: পাতাটি আর্দ্র মাটির সংস্পর্শে এলে ওই মুকুলগুলির গোড়া থেকে অস্থানিক মূল ও উপরে ক্ষুদ্র বিটপ বের হয়; পরে পাতাটি পচে গেলে প্রতিটি মুকুল স্বতন্ত্র নতুন পাথরকুচি গাছে পরিণত হয়।",
            ],
            steps_en=[
                "Differences between mitosis and meiosis: Tabulated cleanly across all three specified criteria above.",
                "Vegetative propagation in Bryophyllum — Epiphyllous buds: Adventitious foliar (epiphyllous) buds develop from meristematic tissue located in the marginal notches of fleshy Bryophyllum leaves.",
                "Development of new plantlets: When a leaf falls onto moist soil, adventitious roots and tiny shoots grow from each marginal bud; once the parent leaf decays, each bud establishes itself as an independent new Bryophyllum plant.",
            ],
        ),
        _q(
            "4.3", "4.3", GRP_D, 5, "long", CH3,
            "সন্ধ্যামালতী ফুলের পাপড়ির রঙের ক্ষেত্রে অসম্পূর্ণ প্রকটতার ঘটনাটি ব্যাখ্যা করো। হিমোফিলিয়ায় আক্রান্ত একজন মহিলার সঙ্গে একজন স্বাভাবিক পুরুষের বিবাহ হলে ও তাদের দুটি পুত্রসন্তান হলে ওই দুটি পুত্রসন্তানের হিমোফিলিয়ায় আক্রান্ত হবার সম্ভাবনা কত শতাংশ? (৩ + ২ = ৫)",
            "Explain the phenomenon of incomplete dominance with respect to petal colour in the four-o'clock plant (Mirabilis jalapa). If a haemophilic woman marries a normal man and they have two sons, what percentage probability is there for those two sons to be affected by haemophilia? (3 + 2 = 5)",
            r"সন্ধ্যামালতী ফুলে লাল ($RR$) × সাদা ($rr$) সংকরায়ণে $F_1$-এ সব গোলাপি ($Rr$) এবং $F_2$-তে ফিনোটাইপ ও জিনোটাইপ উভয় অনুপাতই $1:2:1$ (১ লাল : ২ গোলাপি : ১ সাদা) হয়। হিমোফিলিক মাতা ($X^h X^h$) × স্বাভাবিক পিতা ($X^H Y$) বিবাহে তাঁদের দুটি পুত্রসন্তানেরই হিমোফিলিয়ায় আক্রান্ত ($X^h Y$) হওয়ার সম্ভাবনা 100%।",
            r"In four-o'clock plant, crossing Red ($RR$) × White ($rr$) yields all Pink ($Rr$) in $F_1$ and identical $1:2:1$ phenotypic and genotypic ratios in $F_2$ (1 Red : 2 Pink : 1 White). For a haemophilic mother ($X^h X^h$) and normal father ($X^H Y$), the probability of their two sons being haemophilic ($X^h Y$) is 100%.",
            96, "Must-Do Board Classic", [2017, 2022, 2023, 2024, 2026],
            table={
                "headers": [r"$F_2$ চেকারবোর্ড (সন্ধ্যামালতী: $Rr \times Rr$)", r"$R$", r"$r$"],
                "rows": [
                    [r"$R$", r"$RR$ (লাল ফুল — 25%)", r"$Rr$ (গোলাপি ফুল — 25%)"],
                    [r"$r$", r"$Rr$ (গোলাপি ফুল — 25%)", r"$rr$ (সাদা ফুল — 25%)"],
                ],
                "caption": r"অসম্পূর্ণ প্রকটতার $F_2$ চেকারবোর্ড: ফিনোটাইপ ও জিনোটাইপ উভয় অনুপাতই $1 : 2 : 1$",
            },
            steps_bn=[
                r"অসম্পূর্ণ প্রকটতার ব্যাখ্যা: যখন প্রকট অ্যালিল প্রচ্ছন্ন অ্যালিলের ওপর সম্পূর্ণ প্রকটতা প্রকাশ করতে না পেরে $F_1$ জনুতে উভয়ের মধ্যবর্তী একটি মিশ্র বৈশিষ্ট্য প্রকাশ করে, তাকে অসম্পূর্ণ প্রকটতা বলে।",
                r"সন্ধ্যামালতীর ক্রস: বিশুদ্ধ লাল ($RR$) × বিশুদ্ধ সাদা ($rr$) $\to$ $F_1$ জনুতে সকল ফুল গোলাপি ($Rr$) হয়। $F_1 \times F_1$ ($Rr \times Rr$) স্বপরাগযোগে উপরের চেকারবোর্ড অনুযায়ী $F_2$ ফিনোটাইপ (লাল : গোলাপি : সাদা) এবং জিনোটাইপ ($RR : Rr : rr$) উভয় অনুপাতই $1 : 2 : 1$ হয়।",
                r"হিমোফিলিয়া ক্রস: হিমোফিলিয়া আক্রান্ত মাতার জিনোটাইপ $X^h X^h$ (সকল ডিম্বাণু $X^h$) এবং স্বাভাবিক পিতার জিনোটাইপ $X^H Y$ (শুক্রাণু $X^H$ ও $Y$)।",
                r"ফলাফল: পুত্রসন্তান সর্বদা মাতার কাছ থেকে একটি $X^h$ এবং পিতার কাছ থেকে $Y$ ক্রোমোজোম লাভ করে, ফলে প্রতিটি পুত্রের জিনোটাইপ হবে $X^h Y$ (হিমোফিলিক)। অতএব দুটি পুত্রসন্তানেরই হিমোফিলিয়ায় আক্রান্ত হওয়ার সম্ভাবনা 100% (কন্যারা সকলেই হবে বাহক $X^H X^h$)।",
            ],
            steps_en=[
                "Incomplete dominance: Occurs when neither allele is completely dominant over the other, so heterozygotes express an intermediate blended phenotype.",
                r"Four-o'clock cross: Pure Red ($RR$) × Pure White ($rr$) $\to$ $F_1$: All Pink ($Rr$). Selfing $Rr \times Rr$ yields 1 Red ($RR$) : 2 Pink ($Rr$) : 1 White ($rr$), making both $F_2$ phenotypic and genotypic ratios $1 : 2 : 1$.",
                r"Haemophilia cross: Haemophilic mother has genotype $X^h X^h$ (all ova carry $X^h$) and normal father has $X^H Y$ (sperms carry $X^H$ or $Y$).",
                r"Outcome: Every son inherits $X^h$ from his mother and $Y$ from his father, giving genotype $X^h Y$ (haemophilic). Hence the probability for both sons to be haemophilic is 100%.",
            ],
        ),
        _q(
            "4.3-or", "4.3 (অথবা / OR)", GRP_D, 5, "long", CH3,
            r"মেন্ডেলের দ্বিসংকর জনন সংক্রান্ত ফলাফল থেকে প্রাপ্ত সূত্রটি বিবৃত করো। বিশুদ্ধ দীর্ঘ ও গোলাকার বীজযুক্ত মটরগাছের জিনোটাইপ $TTRR$ এবং বিশুদ্ধ খর্ব ও কুঞ্চিত বীজযুক্ত মটরগাছের জিনোটাইপ $ttrr$ হলে তাদের সংকরায়ণের ফলে $F_2$ জনুতে যে যে ফিনোটাইপ উৎপন্ন হয় সেগুলি উল্লেখ করো, এবং তাদের ফিনোটাইপিক অনুপাত ও প্রতিটি ফিনোটাইপের সংশ্লিষ্ট জিনোটাইপগুলি লেখো। (২ + ৩ = ৫)",
            r"State Mendel's law derived from the dihybrid cross experiment. If a pure tall, round-seeded pea plant ($TTRR$) is crossed with a pure dwarf, wrinkled-seeded pea plant ($ttrr$), list all phenotypes produced in the $F_2$ generation along with their phenotypic ratio and the corresponding genotypes for each phenotype. (2 + 3 = 5)",
            r"সূত্র: স্বাধীন বিন্যাসের সূত্র (দ্বিতীয় সূত্র)। $F_2$ জনুর ৪টি ফিনোটাইপ ও অনুপাত = দীর্ঘ-গোলাকার (9) : দীর্ঘ-কুঞ্চিত (3) : খর্ব-গোলাকার (3) : খর্ব-কুঞ্চিত (1) অর্থাৎ $9 : 3 : 3 : 1$। সংশ্লিষ্ট ৯টি জিনোটাইপ নিচের সারণিতে দেখানো হয়েছে।",
            r"Law: Law of Independent Assortment (Second Law). The 4 $F_2$ phenotypes in ratio $9 : 3 : 3 : 1$ are Tall-Round (9), Tall-Wrinkled (3), Dwarf-Round (3), and Dwarf-Wrinkled (1), with all 9 corresponding genotypes tabulated below.",
            95, "Must-Do Board Classic", [2019, 2022, 2024, 2026],
            table={
                "headers": [r"$F_2$ ফিনোটাইপ (Phenotype)", "অনুপাত (Ratio / 16)", "সংশ্লিষ্ট জিনোটাইপ ও সংখ্যা (Corresponding Genotypes & Counts)"],
                "rows": [
                    ["১. দীর্ঘ ও গোলাকার বীজ (Tall & Round)", "9", r"$TTRR$ (1), $TTRr$ (2), $TtRR$ (2), $TtRr$ (4)"],
                    ["২. দীর্ঘ ও কুঞ্চিত বীজ (Tall & Wrinkled)", "3", r"$TTrr$ (1), $Ttrr$ (2)"],
                    ["৩. খর্ব ও গোলাকার বীজ (Dwarf & Round)", "3", r"$ttRR$ (1), $ttRr$ (2)"],
                    ["৪. খর্ব ও কুঞ্চিত বীজ (Dwarf & Wrinkled)", "1", r"$ttrr$ (1)"],
                ],
                "caption": r"$TTRR \times ttrr$ সংকরায়ণের $F_2$ জনুতে প্রাপ্ত ফিনোটাইপ, ফিনোটাইপিক অনুপাত ($9:3:3:1$) এবং প্রতিটি ফিনোটাইপের জিনোটাইপসমূহ",
            },
            steps_bn=[
                "মেন্ডেলের দ্বিতীয় সূত্র (স্বাধীন বিন্যাসের সূত্র / Law of Independent Assortment): দুই বা ততোধিক জোড়া বিপরীতধর্মী বৈশিষ্ট্যযুক্ত দুটি জীবের মধ্যে সংকরায়ণ ঘটালে, গ্যামেট গঠনকালে প্রতিটি বৈশিষ্ট্যের জিনজোড়া কেবল পরস্পর থেকে পৃথকই হয় না, বরং অন্য বৈশিষ্ট্যের জিনজোড়ার থেকে সম্পূর্ণ স্বাধীনভাবে সম্ভাব্য সকল প্রকার সমন্বয়ে অপত্যে সঞ্চারিত হয়।",
                r"সংকরায়ণ ধাপ: $P$ জনু: $TTRR$ (দীর্ঘ-গোলাকার) × $ttrr$ (খর্ব-কুঞ্চিত) $\to$ গ্যামেট: $TR, tr$ $\to$ $F_1$ জনু: সকল অপত্য $TtRr$ (সংকর দীর্ঘ-গোলাকার)।",
                r"$F_1 \times F_1$ ($TtRr \times TtRr$) থেকে ৪ প্রকার গ্যামেট ($TR, Tr, tR, tr$) তৈরি হয়ে মোট ১৬টি অপত্য সৃষ্টি করে।",
                r"$F_2$ ফিনোটাইপ অনুপাত ও জিনোটাইপ: উপরের সারণি অনুযায়ী দীর্ঘ-গোলাকার : দীর্ঘ-কুঞ্চিত : খর্ব-গোলাকার : খর্ব-কুঞ্চিত = $9 : 3 : 3 : 1$ এবং মোট ৯ প্রকার জিনোটাইপ ($1:2:2:4:1:2:1:2:1$) পাওয়া যায়।",
            ],
            steps_en=[
                "Mendel's Second Law (Law of Independent Assortment): When two or more pairs of contrasting characters are combined in a hybrid cross, the alleles of each pair segregate independently of the alleles of other pairs during gamete formation, assorting in all possible combinations.",
                r"Cross steps: $P$: $TTRR$ (Tall-Round) × $ttrr$ (Dwarf-Wrinkled) $\to$ Gametes: $TR$ and $tr$ $\to$ $F_1$: All $TtRr$ (Tall-Round).",
                r"$F_1 \times F_1$ ($TtRr \times TtRr$) generates 4 gamete types ($TR, Tr, tR, tr$) producing 16 offspring combinations.",
                r"$F_2$ phenotypes, ratio, and genotypes: As tabulated above, Tall-Round : Tall-Wrinkled : Dwarf-Round : Dwarf-Wrinkled = $9 : 3 : 3 : 1$, corresponding to the 9 listed genotypes summing to 16.",
            ],
        ),
        _q(
            "4.4", "4.4", GRP_D, 5, "long", CH4,
            "জীবনের জৈব-রাসায়নিক উৎপত্তি সংক্রান্ত মিলার ও উরের পরীক্ষাটি বর্ণনা করে এর তাৎপর্য উল্লেখ করো। নিম্নলিখিত শব্দ দুটি ব্যাখ্যা করো — গরম তরল স্যুপ, কোয়াসারভেট। (৩ + ২ = ৫)",
            "Describe the Miller and Urey experiment regarding the biochemical origin of life and mention its significance. Explain the following two terms — Hot dilute soup, Coacervate. (3 + 2 = 5)",
            r"১৯৫৩ সালে মিলার ও উরে বিজারক গ্যাস মিশ্রণে ($\text{CH}_4 : \text{NH}_3 : \text{H}_2 = 2:2:1$) ও জলীয় বাষ্পে উচ্চ তড়িৎক্ষরণ ঘটিয়ে গ্লাইসিন, অ্যালানিন প্রভৃতি অ্যামাইনো অ্যাসিড সংশ্লেষ করেন, যা ওপারিন-হ্যালডেন তত্ত্বকে প্রমাণ করে। 'গরম তরল স্যুপ' হলো জৈব যৌগসমৃদ্ধ আদি সমুদ্রজল এবং 'কোয়াসারভেট' হলো পর্দাবেষ্টিত কোলয়েড প্রোটোসেল পূর্বসূরি।",
            r"In 1953, Miller and Urey passed high-voltage electric sparks through a reducing gas mixture ($\text{CH}_4 : \text{NH}_3 : \text{H}_2 = 2:2:1$) and water vapour, synthesizing amino acids (glycine, alanine) and experimentally validating the Oparin-Haldane hypothesis. 'Hot dilute soup' was the organic-rich primordial ocean, and 'coacervates' were membrane-bound colloidal droplets preceding protocells.",
            95, "Must-Do Board Classic", [2017, 2023, 2024, 2025, 2026],
            steps_bn=[
                r"মিলার ও উরের পরীক্ষা ব্যবস্থা: ১৯৫৩ সালে শিকাগো বিশ্ববিদ্যালয়ে স্ট্যানলি মিলার ও হ্যারল্ড উরে একটি বদ্ধ কাচযন্ত্রে আদি পৃথিবীর বিজারক পরিবেশ সৃষ্টি করেন। বড় ফ্লাস্কে $2:2:1$ অনুপাতে মিথেন ($\text{CH}_4$), অ্যামোনিয়া ($\text{NH}_3$) ও হাইড্রোজেন ($\text{H}_2$) গ্যাস নিয়ে ছোটো ফ্লাস্ক থেকে ফুটন্ত জলীয় বাষ্প ($\text{H}_2\text{O}$) চালনা করা হয় এবং টাংস্টেন তড়িদ্দ্বারের মাধ্যমে প্রায় ৭৫,০০০ ভোল্টের নিরবচ্ছিন্ন তড়িৎক্ষরণ (কৃত্রিম বজ্রপাত) এক সপ্তাহ ধরে ঘটানো হয়।",
                "পর্যবেক্ষণ ও তাৎপর্য: শীতকের মাধ্যমে ঘনীভূত তরল বিশ্লেষণ করে তাঁরা গ্লাইসিন, অ্যালানিন, অ্যাসপার্টিক অ্যাসিড প্রভৃতি অ্যামাইনো অ্যাসিড ও জৈব অ্যাসিড পান। তাৎপর্য — এই পরীক্ষা প্রমাণ করে যে অক্সিজেনহীন আদি পৃথিবীতে অজৈব উপাদান থেকে প্রাকৃতিক শক্তির প্রভাবে জীবদেহের মূল জৈব অণু সৃষ্টি হয়েছিল (ওপারিন-হ্যালডেন মতবাদের পরীক্ষামূলক প্রমাণ)।",
                "গরম তরল স্যুপ (Hot dilute soup): বিজ্ঞানী হ্যালডেনের মতে, আদি পৃথিবীতে সৃষ্ট শর্করা, অ্যামাইনো অ্যাসিড, ফ্যাটি অ্যাসিড ও নিউক্লিওটাইডের মতো সরল জৈব যৌগগুলি বৃষ্টির জলের সঙ্গে আদি সমুদ্রের উত্তপ্ত জলে মিশে যে জৈব যৌগসমৃদ্ধ তরল মিশ্রণ তৈরি করেছিল, তাকে গরম তরল স্যুপ বলে।",
                "কোয়াসারভেট (Coacervate): বিজ্ঞানী ওপারিনের মতে, গরম তরল স্যুপে থাকা বৃহৎ জৈব অণুগুলি (প্রোটিন, লিপিড, শর্করা) পরস্পরের আকর্ষণে একত্রিত হয়ে দ্বিস্তরী লিপিড পর্দাবেষ্টিত যে কোলয়েড জাতীয় ক্ষুদ্র বিন্দু তৈরি করেছিল, যা বৃদ্ধি ও বিভাজনে সক্ষম ছিল, তাকে কোয়াসারভেট বলে। এ থেকেই আদিকোশের সৃষ্টি হয়।",
            ],
            steps_en=[
                r"Experimental setup: In 1953, Stanley Miller and Harold Urey simulated primitive Earth in a sealed glass apparatus containing $\text{CH}_4$, $\text{NH}_3$, and $\text{H}_2$ in a $2:2:1$ ratio plus boiling water vapour ($\text{H}_2\text{O}$), subjecting the mixture to continuous ~75,000 V electric sparks via tungsten electrodes for a week.",
                "Result & Significance: Analysis of the condensed liquid revealed amino acids (glycine, alanine, aspartic acid) and simple organic acids. Significance — provided direct experimental proof for the Oparin-Haldane biochemical origin of life from inorganic precursors.",
                "Hot dilute soup: Coined by J. B. S. Haldane to describe the warm primordial ocean water laden with dissolved simple organic molecules (amino acids, sugars, fatty acids) where chemical evolution proceeded.",
                "Coacervate: Proposed by Oparin — microscopic membrane-bound colloidal aggregates of proteins, lipids, and carbohydrates formed in the primordial soup, capable of absorbing nutrients, growing, and budding as precursors to protocells.",
            ],
        ),
        _q(
            "4.4-or", "4.4 (অথবা / OR)", GRP_D, 5, "long", CH4,
            "শিম্পাঞ্জির খাদ্যসংগ্রহ সংক্রান্ত সমস্যা সমাধানের দুটি কৌশল বর্ণনা করো। জিরাফের গ্রীবা লম্বা হওয়ার ঘটনা ডারউইনের অভিব্যক্তি সংক্রান্ত তত্ত্বের সাহায্যে ব্যাখ্যা করো। (২ + ৩ = ৫)",
            "Describe two problem-solving strategies used by chimpanzees for collecting food. Explain the elongation of the giraffe's neck using Darwin's theory of evolution. (2 + 3 = 5)",
            "শিম্পাঞ্জি পাতা ছাড়ানো ডাল দিয়ে উইপোকা শিকার করে এবং পাথরের নেহাই ও হাতুড়ি ব্যবহার করে শক্ত বাদামের খোলা ভাঙে। ডারউইনের মতে আদি জিরাফদের মধ্যে গ্রীবার দৈর্ঘ্যের প্রকরণ ছিল; খাদ্যসংগ্রামে লম্বা গলার জিরাফেরা প্রাকৃতিক নির্বাচনের মাধ্যমে টিকে গিয়ে আধুনিক লম্বা গলার জিরাফের উদ্ভব ঘটিয়েছে।",
            "Chimpanzees fish termites with stripped twigs and crack hard nuts using stone anvils and hammers. According to Darwin, ancestral giraffes had heritable variations in neck length; natural selection favoured longer-necked individuals during food scarcity, gradually evolving modern long-necked giraffes.",
            93, "Must-Do Board Classic", [2023, 2025, 2026],
            steps_bn=[
                "শিম্পাঞ্জির কৌশল ১ (উইপোকা শিকার): শিম্পাঞ্জি গাছের একটি সরু ডাল ভেঙে পাতা ও ছাল ছাড়িয়ে নেয় এবং সেটি উইঢিবির গর্তে প্রবেশ করায়; উইপোকা কাঠির গায়ে বেয়ে উঠলে ডালটি টেনে বের করে উইপোকা খায়।",
                "শিম্পাঞ্জির কৌশল ২ (শক্ত বাদাম ভাঙা): এরা শক্ত বাদামের খোলা ভাঙার জন্য একটি চ্যাপ্টা পাথরকে নেহাই (Anvil) এবং অপর একটি শক্ত কাঠ বা পাথরকে হাতুড়ি (Hammer) হিসেবে ব্যবহার করে আঘাত করে বাদামের শাঁস বের করে খায়।",
                "জিরাফের লম্বা গ্রীবা — ডারউইনের ব্যাখ্যা ১ (প্রকরণ): ডারউইনের মতে, আদি জিরাফ গোষ্ঠীর মধ্যে বংশগত প্রকরণের ফলে ছোটো, মাঝারি ও লম্বা — বিভিন্ন দৈর্ঘ্যের গ্রীবাযুক্ত জিরাফ ছিল।",
                "ডারউইনের ব্যাখ্যা ২ (অস্তিত্বের সংগ্রাম ও প্রাকৃতিক নির্বাচন): নিচু ঘাস ও ঝোপঝাড় কমে গিয়ে খাদ্যাভাব দেখা দিলে উঁচু গাছের পাতা খাওয়ার জন্য সংগ্রাম শুরু হয়। লম্বা গলার জিরাফেরা সহজেই উঁচু ডালের পাতা খেতে পারায় প্রাকৃতিক নির্বাচনের দ্বারা নির্বাচিত হয়ে বেঁচে থাকে ('যোগ্যতমের উদ্‌বর্তন') ও বেশি অপত্য জন্ম দেয়; ছোটো গলার জিরাফেরা খাদ্যাভাবে বিলুপ্ত হয়।",
                "ডারউইনের ব্যাখ্যা ৩ (নতুন প্রজাতির উদ্ভব): প্রজন্মের পর প্রজন্ম লম্বা গলার অনুকূল প্রকরণ সঞ্চারিত হয়ে আজকের লম্বা গ্রীবাযুক্ত জিরাফ প্রজাতির উদ্ভব ঘটেছে।",
            ],
            steps_en=[
                "Chimpanzee strategy 1 (Termite fishing): Breaks off a slender twig, strips its leaves, inserts it into a termite mound, waits for termites to cling on, and pulls it out to eat them.",
                "Chimpanzee strategy 2 (Nut cracking): Places hard-shelled nuts on a flat stone anvil and strikes them open with another stone or sturdy wooden club used as a hammer.",
                "Darwin's explanation 1 (Variation): Ancestral giraffe populations exhibited natural heritable variations in neck length — short, medium, and long.",
                "Darwin's explanation 2 (Struggle & Natural selection): During scarcity of ground vegetation, taller-necked giraffes reached higher foliage, survived better ('survival of the fittest'), and left more offspring, whereas shorter-necked ones starved and died out.",
                "Darwin's explanation 3 (Speciation): Inheritance and accumulation of the favourable long-neck trait over countless generations led to modern long-necked giraffes.",
            ],
        ),
        _q(
            "4.5", "4.5", GRP_D, 5, "long", CH5,
            "নাইট্রোজেন চক্রটি একটি শব্দচিত্রের মাধ্যমে উপস্থাপন করো। বায়ুদূষণকারী ভাসমান কণা ও গ্রিনহাউস গ্যাসের প্রতিটির দুটি করে উৎস একটি সারণির সাহায্যে লেখো। (৩ + ২ = ৫)",
            "Present the nitrogen cycle with the help of a word diagram. Write two sources each of air-polluting suspended particulate matter (SPM) and greenhouse gases in a table. (3 + 2 = 5)",
            r"নাইট্রোজেন চক্র: বায়ুমণ্ডলীয় $\text{N}_2 \to$ নাইট্রোজেন স্থিতিকরণ $\to$ অ্যামোনিফিকেশন $\to$ নাইট্রিফিকেশন $\to$ ডিনাইট্রিফিকেশন $\to$ মুক্ত $\text{N}_2$। SPM ও গ্রিনহাউস গ্যাসের উৎসসমূহ নিচের সারণিতে দেখানো হয়েছে।",
            r"Nitrogen cycle: Atmospheric $\text{N}_2 \to$ Nitrogen fixation $\to$ Ammonification $\to$ Nitrification $\to$ Denitrification $\to$ Atmospheric $\text{N}_2$. Sources of SPM and greenhouse gases are tabulated below.",
            95, "Must-Do Board Classic", [2017, 2020, 2023, 2026],
            table={
                "headers": ["বায়ুদূষকের প্রকার (Air Pollutant)", "দুটি প্রধান উৎস (Two Major Sources)"],
                "rows": [
                    ["১. ভাসমান কণা (SPM)", "(ক) তাপবিদ্যুৎ কেন্দ্র, সিমেন্ট কারখানা ও যানবাহনের ধোঁয়া ও ফ্লাই-অ্যাশ; (খ) রাস্তাঘাট ও নির্মাণকাজ থেকে ওড়া ধূলিকণা, কয়লার গুঁড়ো ও পরাগরেণু।"],
                    ["২. গ্রিনহাউস গ্যাস (Greenhouse Gases)", r"(ক) কলকারখানা ও যানবাহনে জীবাশ্ম জ্বালানির দহন ($\text{CO}_2, \text{N}_2\text{O}$); (খ) ধানক্ষেত, জলাভূমি ও গবাদি পশুর বর্জ্য ($\text{CH}_4$) এবং রেফ্রিজারেটর/এসি (CFC)।"],
                ],
                "caption": "বায়ুদূষণকারী ভাসমান কণা (SPM) ও গ্রিনহাউস গ্যাসের উৎসসমূহ",
            },
            steps_bn=[
                r"নাইট্রোজেন চক্রের শব্দচিত্র — ধাপ ১ (নাইট্রোজেন স্থিতিকরণ): বায়ুমণ্ডলীয় $\text{N}_2$ —(বজ্রপাত / রাইজোবিয়াম, অ্যাজোটোব্যাক্টর, অ্যানাবিনা / শিল্পজ পদ্ধতি)→ মাটির অ্যামোনিয়া ও নাইট্রেট ($\text{NO}_3^-$) → উদ্ভিদ কর্তৃক শোষণ ও উদ্ভিদ-প্রাণীর প্রোটিন গঠন।",
                r"ধাপ ২ (অ্যামোনিফিকেশন): মৃত উদ্ভিদ-প্রাণী ও রেচন বর্জ্য —(ব্যাসিলাস মাইকয়েডিস)→ অ্যামোনিয়া ($\text{NH}_3$) ও অ্যামোনিয়াম লবণ।",
                r"ধাপ ৩ (নাইট্রিফিকেশন): $\text{NH}_3$ —(নাইট্রোসোমোনাস)→ নাইট্রাইট ($\text{NO}_2^-$) —(নাইট্রোব্যাক্টর)→ নাইট্রেট ($\text{NO}_3^-$)।",
                r"ধাপ ৪ (ডিনাইট্রিফিকেশন): মাটির নাইট্রেট ($\text{NO}_3^-$) —(সিউডোমোনাস, থায়োব্যাসিলাস)→ বায়ুমণ্ডলীয় মুক্ত $\text{N}_2$।",
                "উৎস সারণি: উপরের সারণিতে SPM এবং গ্রিনহাউস গ্যাসের দুটি করে প্রধান উৎস দেখানো হয়েছে।",
            ],
            steps_en=[
                r"Nitrogen cycle word diagram — Step 1 (Nitrogen fixation): Atmospheric $\text{N}_2$ —(Lightning / Rhizobium, Azotobacter, Anabaena / industrial)→ Soil ammonia & nitrates ($\text{NO}_3^-$) → Plant assimilation & plant/animal proteins.",
                r"Step 2 (Ammonification): Dead remains & nitrogenous wastes —(Bacillus mycoides)→ Ammonia ($\text{NH}_3$).",
                r"Step 3 (Nitrification): $\text{NH}_3$ —(Nitrosomonas)→ Nitrite ($\text{NO}_2^-$) —(Nitrobacter)→ Nitrate ($\text{NO}_3^-$).",
                r"Step 4 (Denitrification): Soil nitrates ($\text{NO}_3^-$) —(Pseudomonas, Thiobacillus)→ Atmospheric free $\text{N}_2$.",
                "Pollutant sources: Tabulated above with two primary sources each for SPM and greenhouse gases.",
            ],
        ),
        _q(
            "4.5-or", "4.5 (অথবা / OR)", GRP_D, 5, "long", CH5,
            "জনসংখ্যার ক্রমাগত বৃদ্ধির ফলে সৃষ্ট যে-কোনো পাঁচটি সমস্যা বর্ণনা করো। (১ × ৫ = ৫)",
            "Describe any five problems caused by the continuous growth of human population. (1 × 5 = 5)",
            "জনসংখ্যার ক্রমাগত বৃদ্ধির পাঁচটি প্রধান সমস্যা: (১) প্রাকৃতিক সম্পদের অতিব্যবহার ও হ্রাস, (২) অরণ্য ধ্বংস ও বাস্তুতন্ত্রের ক্ষয়, (৩) কৃষিজমির হ্রাসপ্রাপ্তি, (৪) মিষ্টি জলের অভাব, এবং (৫) জলাভূমি ধ্বংস ও পরিবেশ দূষণ/বিশ্ব উষ্ণায়ন।",
            "Five major problems of continuous population growth: (1) Over-exploitation and depletion of natural resources, (2) Deforestation and ecosystem loss, (3) Reduction of agricultural land, (4) Scarcity of fresh water, and (5) Destruction of wetlands and environmental pollution/global warming.",
            91, "Must-Do Board Classic", [2023, 2024, 2025, 2026],
            steps_bn=[
                "১. প্রাকৃতিক সম্পদের অতিব্যবহার ও হ্রাস: ক্রমবর্ধমান জনসংখ্যার খাদ্য, জ্বালানি ও শিল্পদ্রব্যের চাহিদা মেটাতে কয়লা, খনিজ তেল, ধাতব খনিজ ও বনজ সম্পদের নির্বিচার ব্যবহারে সঞ্চয় দ্রুত শেষ হয়ে আসছে।",
                "২. অরণ্য ধ্বংস ও বাস্তুতন্ত্রের ক্ষয়: বাসস্থান, রাস্তাঘাট, শিল্প ও চাষের জমির প্রয়োজনে বিপুল হারে অরণ্য কেটে ফেলায় বন্যপ্রাণীর বাসস্থান নষ্ট হচ্ছে, ভূমিক্ষয় বাড়ছে এবং বাস্তুতন্ত্রের ভারসাম্য ভেঙে পড়ছে।",
                "৩. কৃষিজমির হ্রাসপ্রাপ্তি: দ্রুত নগরায়ণ, নতুন কলকারখানা ও আবাসন প্রকল্প নির্মাণের জন্য উর্বর চাষযোগ্য জমি ব্যবহৃত হওয়ায় আবাদি জমির পরিমাণ ক্রমশ কমে খাদ্যসংকট দেখা দিচ্ছে।",
                "৪. মিষ্টি জলের অভাব: পানীয় জল, সেচ ও শিল্পে অতিরিক্ত জল ব্যবহার এবং ভৌমজল উত্তোলনের ফলে ভূগর্ভস্থ জলস্তর দ্রুত নেমে যাচ্ছে এবং বিশ্বজুড়ে পানীয় ও মিষ্টি জলের তীব্র অভাব তৈরি হয়েছে।",
                "৫. জলাভূমি ধ্বংস ও বায়ু-জল দূষণ / বিশ্ব উষ্ণায়ন: আবাসন ও উন্নয়নের জন্য জলাভূমি বুজিয়ে ফেলায় বন্যার ঝুঁকি বাড়ছে; পাশাপাশি যানবাহন ও শিল্পবর্জ্য থেকে মারাত্মক বায়ু ও জলদূষণ এবং গ্রিনহাউস গ্যাস বেড়ে বিশ্ব উষ্ণায়ন ঘটছে।",
            ],
            steps_en=[
                "1. Over-exploitation & depletion of natural resources: Surging demand for energy, minerals, timber, and food is rapidly exhausting finite fossil fuels and natural reserves.",
                "2. Deforestation & ecosystem loss: Massive clearing of forests for settlements, industry, and fuel destroys wildlife habitats and upsets ecological balance.",
                "3. Reduction of agricultural land: Rapid urbanization and industrialization convert fertile croplands into cities and factories, straining food security.",
                "4. Scarcity of fresh water: Over-extraction of groundwater for drinking, irrigation, and industry is lowering water tables and causing acute freshwater shortages.",
                "5. Wetland destruction & pollution / global warming: Filling wetlands increases flood vulnerability, while surging domestic, vehicular, and industrial emissions intensify air/water pollution and global warming.",
            ],
        ),
        _q(
            "4.6", "4.6", GRP_D, 5, "long", CH5,
            "জীববৈচিত্র্য হ্রাসের সঙ্গে সংশ্লিষ্ট নিম্নলিখিত তিনটি কারণ ব্যাখ্যা করো — বাসস্থান ধ্বংস, চোরাশিকার, দূষণ। জীববৈচিত্র্য সংরক্ষণে জয়েন্ট ফরেস্ট ম্যানেজমেন্টের ভূমিকা লেখো। (৩ + ২ = ৫)",
            "Explain the following three causes associated with the loss of biodiversity — Habitat destruction, Poaching, Pollution. Write the role of Joint Forest Management (JFM) in biodiversity conservation. (3 + 2 = 5)",
            "বাসস্থান ধ্বংস (অরণ্যচ্ছেদন ও নগরায়ণ), চোরাশিকার (চামড়া, দাঁত, শিং-এর জন্য অবৈধ শিকার) এবং দূষণ (কীটনাশক, অম্লবৃষ্টি, জলদূষণ) জীববৈচিত্র্য হ্রাসের প্রধান কারণ। JFM স্থানীয় গ্রামবাসী ও বনদপ্তরের যৌথ উদ্যোগে বন রক্ষা, দাবানল ও চোরাশিকার রোধ এবং বনজ সম্পদের সুস্থায়ী ব্যবহারে ভূমিকা রাখে।",
            "Habitat destruction (deforestation/urbanization), poaching (illegal trade in skin, ivory, horns), and pollution (pesticides, acid rain, effluents) drive biodiversity decline. JFM partners local communities with the Forest Department to regenerate forests, prevent fires and poaching, and share forest benefits sustainably.",
            94, "Must-Do Board Classic", [2017, 2023, 2024, 2025, 2026],
            steps_bn=[
                "১. বাসস্থান ধ্বংস (জমির ব্যবহার রীতির পরিবর্তন): অরণ্যচ্ছেদন, নগরায়ণ, শিল্পায়ন, কৃষিজমি সম্প্রসারণ ও জলাভূমি বোজানোর ফলে বন্যপ্রাণীর প্রাকৃতিক আবাসস্থল ও বিচরণক্ষেত্র ধ্বংস হয়ে যাচ্ছে; এর ফলে রয়্যাল বেঙ্গল টাইগার, হাতি ও মেছো বিড়াল বিপন্ন হয়ে পড়েছে।",
                "২. চোরাশিকার: মূল্যবান চামড়া, হাড়, দাঁত, শিং, কস্তুরী ও মাংসের লোভে নির্বিচারে অবৈধ শিকারের ফলে একশৃঙ্গ গন্ডার, বাঘ, এশীয় হাতি, কস্তুরী মৃগ ও রেড পান্ডার সংখ্যা আশঙ্কাজনকভাবে কমে গেছে (এবং অতীতে ডোডো ও থাইলাসিন বিলুপ্ত হয়েছে)।",
                "৩. দূষণ: কৃষিজ কীটনাশক (DDT) জীববিবর্ধনের মাধ্যমে বাজপাখি ও জলজ পাখির প্রজনন নষ্ট করছে, ডাইক্লোফেনাক দূষণে শকুন বিপন্ন হয়েছে, অম্লবৃষ্টি ও তাপীয় দূষণে জলাশয়ের মাছ, উভচর ও ম্যানগ্রোভ ক্ষতিগ্রস্ত হচ্ছে।",
                "JFM-এর ভূমিকা ১ (যৌথ সুরক্ষা ও বন পুনরুদ্ধার): ১৯৭১ সালে পশ্চিমবঙ্গের আরাবারি অরণ্য থেকে শুরু হওয়া JFM-এ স্থানীয় বন সুরক্ষা কমিটি (FPC) ও বনদপ্তর যৌথভাবে অবক্ষয়িত বন পুনরুদ্ধার করে এবং দাবানল ও অনিয়ন্ত্রিত পশুচারণ রোধ করে।",
                "JFM-এর ভূমিকা ২ (চোরাশিকার রোধ ও অর্থনৈতিক অংশীদারিত্ব): স্থানীয় মানুষ অবৈধ বৃক্ষছেদন ও চোরাশিকারের খবর বনদপ্তরকে জানিয়ে বন্যপ্রাণী রক্ষা করে এবং বিনিময়ে অ-কাষ্ঠল বনজ সম্পদ ও কাঠ বিক্রির লভ্যাংশ (২৫%) পেয়ে আর্থিকভাবে উপকৃত হয়।",
            ],
            steps_en=[
                "1. Habitat destruction: Deforestation, urbanization, farming expansion, and wetland reclamation destroy natural habitats, endangering Royal Bengal tigers, elephants, and fishing cats.",
                "2. Poaching: Illegal hunting for skin, bones, ivory, horns, and musk pods severely threatens one-horned rhinos, tigers, Asian elephants, musk deer, and red pandas.",
                "3. Pollution: Pesticides (DDT) bioaccumulate harming predatory birds, diclofenac decimated vultures, and acid rain/industrial effluents kill aquatic life, amphibians, and microbes.",
                "Role of JFM 1 (Forest regeneration & protection): Pioneered in 1971 in Arabari (West Bengal), JFM unites local Forest Protection Committees (FPCs) with the Forest Department to restore degraded forests and curb forest fires and overgrazing.",
                "Role of JFM 2 (Anti-poaching & community incentive): Local villagers alert authorities against illegal felling and poaching, receiving sustainable non-timber forest produce and a share of timber revenue in return.",
            ],
        ),
        _q(
            "4.6-or", "4.6 (অথবা / OR)", GRP_D, 5, "long", CH5,
            "\"সুন্দরবনের পরিবেশগত সমস্যা হলো খাদ্য ও খাদকের সংখ্যাগত ভারসাম্যের ব্যাঘাত\" — তিনটি উদাহরণের সাহায্যে সমস্যাটি ব্যাখ্যা করো। বায়োস্ফিয়ার রিজার্ভের গঠনগত অংশগুলোর নাম লেখো এবং বায়োস্ফিয়ার রিজার্ভের একটি উদাহরণ দাও। (৩ + ২ = ৫)",
            "\"An environmental problem of the Sundarbans is the imbalance in the numbers of prey and predators\" — explain this problem with three examples. Name the structural zones of a Biosphere Reserve and give one example. (3 + 2 = 5)",
            "সুন্দরবনে তৃণভোজী (হরিণ-শূকর) ও বাঘ, মাছ ও কুমির এবং কাঁকড়া-শামুক ও জলজ পাখি/ভোঁদড়ের সংখ্যাগত ভারসাম্য বিঘ্নিত হচ্ছে। বায়োস্ফিয়ার রিজার্ভের তিনটি গঠনগত অংশ হলো: (১) কোর অঞ্চল, (২) বাফার অঞ্চল এবং (৩) ট্রানজিশন অঞ্চল; উদাহরণ — সুন্দরবন (অথবা নীলগিরি)।",
            "In the Sundarbans, prey-predator imbalances involve deer/boar & tigers, fish & estuarine crocodiles, and crabs/snails & otters/waterbirds. A Biosphere Reserve comprises three structural zones: (1) Core zone, (2) Buffer zone, and (3) Transition zone; example — Sundarbans (or Nilgiri).",
            95, "Must-Do Board Classic", [2023, 2024, 2026],
            steps_bn=[
                "উদাহরণ ১ (তৃণভোজী প্রাণী ও রয়্যাল বেঙ্গল টাইগার): চোরাশিকারের ফলে চিতল হরিণ ও বন্যশূকরের সংখ্যা কমে যাওয়ায় প্রধান খাদক বাঘের খাদ্যাভাব দেখা দিচ্ছে, ফলে বাঘ লোকালয়ে ঢুকে মানুষ-বাঘ সংঘাত সৃষ্টি করছে।",
                "উদাহরণ ২ (মাছ ও খাঁড়ির কুমির / শুশুক): খাঁড়ি ও নদীতে অবাধ মৎস্য ও মীন শিকারের ফলে ছোটো ও বড়ো মাছের সংখ্যা কমে যাওয়ায় মাছভুক খাঁড়ির কুমির ও গঙ্গানদীর শুশুকের খাদ্যাভাব ও সংখ্যা হ্রাস ঘটছে।",
                "উদাহরণ ৩ (কাঁকড়া-শামুক ও ভোঁদড় / জলজ পাখি): সুন্দরবনের জলাশয় থেকে অনিয়ন্ত্রিতভাবে কাঁকড়া, চিংড়ি ও শামুক সংগ্রহের ফলে এদের ওপর নির্ভরশীল খাদক প্রাণী — যেমন ভোঁদড়, মেছো বিড়াল, বক ও মাছরাঙার সংখ্যা দ্রুত হ্রাস পাচ্ছে।",
                "বায়োস্ফিয়ার রিজার্ভের তিনটি গঠনগত অংশ: (১) কোর অঞ্চল (Core zone — কেন্দ্রীয় সম্পূর্ণ সংরক্ষিত অঞ্চল, যেখানে মানুষের প্রবেশ নিষিদ্ধ), (২) বাফার অঞ্চল (Buffer zone — কোর অঞ্চলের চারপাশে অবস্থিত, যেখানে সীমিত গবেষণা ও পর্যটন অনুমোদিত), এবং (৩) ট্রানজিশন অঞ্চল (Transition zone — বাইরের অঞ্চল, যেখানে স্থানীয় মানুষের সুস্থায়ী বসতি ও চাষাবাদ চলে)।",
                "উদাহরণ: সুন্দরবন বায়োস্ফিয়ার রিজার্ভ (পশ্চিমবঙ্গ) অথবা নীলগিরি বায়োস্ফিয়ার রিজার্ভ।",
            ],
            steps_en=[
                "Example 1 (Herbivores & Royal Bengal Tiger): Poaching reduces spotted deer and wild boar populations, starving tigers and forcing them into human settlements (human-tiger conflict).",
                "Example 2 (Fish & Estuarine Crocodile / River Dolphin): Unregulated fishing and prawn-seed harvesting deplete fish stocks, threatening fish-eating estuarine crocodiles and Gangetic dolphins.",
                "Example 3 (Crabs/Snails & Otters/Waterbirds): Over-harvesting crabs, shrimps, and molluscs deprives otters, fishing cats, herons, and kingfishers of food, shrinking their numbers.",
                "Three structural zones of a Biosphere Reserve: (1) Core zone (strictly protected innermost area with zero human interference), (2) Buffer zone (surrounding the core; limited research, education, and ecotourism permitted), and (3) Transition zone (outermost zone for sustainable community settlements and livelihoods).",
                "Example: Sundarbans Biosphere Reserve (West Bengal) or Nilgiri Biosphere Reserve.",
            ],
        ),
    ]

    return {
        "subjectId": "life-science",
        "year": 2026,
        "titleBn": "মাধ্যমিক ২০২৬ — জীবনবিজ্ঞান ও পরিবেশ প্রশ্নপত্র ও সমাধান",
        "titleEn": "Madhyamik 2026 — Life Science Question Paper & Solutions",
        "fullMarks": 90,
        "durationBn": "৩ ঘণ্টা ১৫ মিনিট",
        "durationEn": "3 Hours 15 Minutes",
        "boardNoteBn": "পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদ (WBBSE) পরিচালিত ২০২৬ সালের প্রকৃত মাধ্যমিক জীবনবিজ্ঞান প্রশ্নপত্রের (বিভাগ 'ক' থেকে বিভাগ 'ঘ' — সকল 'অথবা' ও চিত্রাঙ্কনসহ) সম্পূর্ণ ও যাচাইকৃত সমাধান।",
        "boardNoteEn": "Complete verified solutions to the official WBBSE Madhyamik 2026 Life Science question paper (Groups A to D, including all OR alternatives and scientific diagrams).",
        "sections": [
            {
                "id": "A",
                "titleBn": "বিভাগ 'ক' — বহুবিকল্পীয় প্রশ্ন (MCQ)",
                "titleEn": "Group A — Multiple Choice Questions (MCQ)",
                "instructionBn": "প্রতিটি প্রশ্নের সঠিক বিকল্প উত্তরটি ক্রমিক সংখ্যাসহ উত্তরপত্রে লেখো। (সকল প্রশ্নের উত্তর দিতে হবে)",
                "instructionEn": "Choose the correct alternative and write it with its serial number. (All questions compulsory)",
                "marksInfoBn": "১ × ১৫ = ১৫",
                "marksInfoEn": "1 × 15 = 15",
            },
            {
                "id": "B",
                "titleBn": "বিভাগ 'খ' — অতি সংক্ষিপ্ত প্রশ্ন (VSA)",
                "titleEn": "Group B — Very Short Answer Questions (VSA)",
                "instructionBn": "নিচের ২৬টি প্রশ্ন থেকে নির্দেশ অনুসারে ২১টি প্রশ্নের উত্তর লেখো (শূন্যস্থান ৫টি, সত্য/মিথ্যা ৫টি, স্তম্ভ মেলানো ৫টি, এক কথায় ৬টি)।",
                "instructionEn": "Answer any 21 questions out of 26 as instructed (5 Fill-in-blanks, 5 True/False, 5 Match Columns, 6 One-word/sentence).",
                "marksInfoBn": "১ × ২১ = ২১",
                "marksInfoEn": "1 × 21 = 21",
            },
            {
                "id": "C",
                "titleBn": "বিভাগ 'গ' — সংক্ষিপ্ত উত্তরভিত্তিক প্রশ্ন (SA)",
                "titleEn": "Group C — Short Answer Questions (SA)",
                "instructionBn": "নিচের ১৭টি প্রশ্ন থেকে যে কোনো ১২টি প্রশ্নের প্রতিটির উত্তর দুই-তিনটি বাক্যে লেখো।",
                "instructionEn": "Answer any 12 questions out of 17 in two to three sentences.",
                "marksInfoBn": "২ × ১২ = ২৪",
                "marksInfoEn": "2 × 12 = 24",
            },
            {
                "id": "D",
                "titleBn": "বিভাগ 'ঘ' — দীর্ঘ উত্তরভিত্তিক ও চিত্রাঙ্কন প্রশ্ন (LA)",
                "titleEn": "Group D — Long Answer & Diagram Questions (LA)",
                "instructionBn": "নীচের ছয়টি বা তার বিকল্প ('অথবা') প্রশ্নের উত্তর লেখো। প্রতিটি প্রশ্নের মান ৫।",
                "instructionEn": "Answer the following six questions or their OR alternatives. Each question carries 5 marks.",
                "marksInfoBn": "৫ × ৬ = ৩০",
                "marksInfoEn": "5 × 6 = 30",
            },
        ],
        "questions": questions,
    }
