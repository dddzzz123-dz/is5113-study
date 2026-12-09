# -*- coding: utf-8 -*-
"""
IS5113 Complete Official Textbook — Print-Grade Scannable Chapters (M1–M9)
Faithfully matches the PDF's visual rhythm:
- Crisp bullet items with **bold lead-ins** (no dense walls of text)
- Framed Callout Boxes for flagship frameworks (Kohlberg, Rawls, GDPR, LuxeStay, Meta-Problem)
- Clean dark-header comparison tables
- Per-bullet subtle Chinese gloss underneath (toggleable via English Only / Bilingual)
"""

CHAPTERS = [
    # ===================== MODULE 1 =====================
    {
        "id": 1, "code": "Module 1",
        "title": "Introduction to Artificial Intelligence & Ethics",
        "zh_title": "人工智能与伦理学导论",
        "sections": [
            {
                "num": "1.1", "title": "Defining Artificial Intelligence & The Turing Test (1950)",
                "blocks": [
                    {
                        "type": "para",
                        "en": "**Artificial Intelligence (AI)** is the study of intelligence, particularly intelligent machines—understanding and creating entities that think or act rationally. Practically, AI is often compared to human performance, though computers outperform humans in narrow domains like rapid arithmetic.",
                        "zh": "人工智能（AI）旨在理解并创造理性思考或理性行动的智能实体；实践中常以人类表现为参照，但计算机在高速算术等特定领域已超越人类。"
                    },
                    {
                        "type": "para",
                        "en": "The **[[Turing Test]]** (Imitation Game, 1950) evaluates whether a machine can exhibit intelligent behavior indistinguishable from a human through natural language conversation.",
                        "zh": "图灵测试（模仿游戏，1950）通过自然语言对话评估机器能否表现出与人类无法区分的智能行为。"
                    },
                    {
                        "type": "table",
                        "headers": ["Strengths of the Turing Test", "Weaknesses of the Turing Test"],
                        "rows": [
                            ["Tractability and simplicity; broad subject matter.", "Interrogators' subjective judgment introduces inconsistency."],
                            ["Passing requires natural language, reasoning, knowledge, learning, and problem-solving.", "Some human behavior is unintelligent, while some intelligent behavior is inhuman."],
                            ["Can extend beyond cognitive intelligence to include empathy and aesthetic sensitivity.", "Cannot distinguish **'actually' thinking** from merely **'simulating' thinking**."]
                        ]
                    }
                ]
            },
            {
                "num": "1.2", "title": "Mind vs. Intelligence & Cognitive Science vs. Computer Science",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Intelligence",
                                "en": "The ability to acquire and apply knowledge and skills to solve problems, utilizing language, perception, reasoning, and learning.",
                                "zh": "运用语言、感知、推理与学习能力获取并应用知识解决问题的能力。"
                            },
                            {
                                "lead": "[[Mind]]",
                                "en": "A broader range of mental processes including thoughts, emotions, beliefs, and consciousness—comprising three levels: **subjective consciousness**, **creature consciousness**, and **self-consciousness** (recursive self-awareness).",
                                "zh": "更广泛的心理过程，包含思想、情绪、信念与三层意识（主观意识、生物意识、自我意识）。"
                            },
                            {
                                "lead": "[[Cognitive Science]] vs. Computer Science Approach",
                                "en": "Cognitive science aims to explain and model *how humans actually think*. In contrast, the computer science approach is **engineering-oriented**—using any algorithm that achieves optimal results, regardless of whether it mimics human cognition.",
                                "zh": "认知科学旨在建模人类真实思维；计算机科学路径以工程最优结果为导向，不必模仿人类思考方式。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "1.3", "title": "Interdisciplinary Foundations, Technical Pillars & AI Lifecycle",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Eight Interdisciplinary Inspirations",
                                "en": "**Logic** (formal rules), **Mathematics** (probability under uncertainty), **Computer Science** (algorithms), **Economics** (utility, decision & game theory—Herbert Simon & Allen Newell), **Neuroscience** (brain simulation), **Psychology** (belief & intention), **Hardware Engineering** (GPUs & robotics), and **Linguistics** (NLP).",
                                "zh": "八大学科启发：逻辑学、数学、计算机科学、经济学、神经科学、心理学、硬件工程（GPU）与语言学。"
                            },
                            {
                                "lead": "Three Technical Pillars",
                                "en": "**Machine Learning (ML)** (predictive analytics), **Natural Language Processing (NLP)** (chatbots, sentiment), and **Computer Vision** (facial recognition, quality inspection).",
                                "zh": "三大技术支柱：机器学习、自然语言处理、计算机视觉。"
                            },
                            {
                                "lead": "Eight-Step AI Development Lifecycle",
                                "en": "(1) Define problem → (2) Collect data → (3) Preprocess → (4) Select algorithm → (5) Train → (6) Evaluate (**Accuracy, Precision, Recall, F1 Score**) → (7) Tune parameters → (8) Deploy (with continuous feedback loops).",
                                "zh": "八步建模周期：定义问题 → 收集数据 → 预处理 → 选算法 → 训练 → 评估 → 调参 → 部署与持续迭代。"
                            },
                            {
                                "lead": "Four Business Implementation Challenges",
                                "en": "Data quality (unclean data), skill gap, legacy system integration issues, and ethical concerns (bias & distrust).",
                                "zh": "商业落地四大挑战：数据质量、人才缺口、旧系统集成难题、伦理偏见与不信任。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "1.4", "title": "Ethics, Morality, Kohlberg & FATP Pillars",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "[[Morality]] vs. [[Ethics]]",
                                "en": "Morality is a society's or person's rules of conduct (right/wrong ends, good/bad acts). Ethics is the rational, systematic examination of morality providing standards of conduct (e.g., Applied Ethics → AI Ethics).",
                                "zh": "道德是具体行为规范；伦理是对道德进行理性、系统的审视并推导出应用领域的行为准则。"
                            },
                            {
                                "lead": "Key Foundational Concepts",
                                "en": "Moral Relativism, Moral Consistency, **[[Special Pleading]]** (rationalizing exceptions for oneself), **The Golden Rule**, and **[[Veil of Ignorance]]**.",
                                "zh": "核心基础概念：道德相对主义、道德一致性、特殊辩护、黄金法则、无知之幕。"
                            }
                        ]
                    },
                    {
                        "type": "callout",
                        "title": "[[Kohlberg's Moral Development]] (1973) — Three Levels & Six Stages",
                        "items": [
                            {
                                "lead": "Preconventional Level (up to age 9 — Self-Focused)",
                                "en": "Stage 1: Obeying rules to avoid punishment. Stage 2: Actions satisfying one's own needs are seen as good.",
                                "zh": "前习俗水平（自我中心）：阶段1服从规则以避罚；阶段2满足自身需求即为善。"
                            },
                            {
                                "lead": "Conventional Level (age 9 to adolescence — Other-Focused)",
                                "en": "Stage 3: Meeting expectations of parents, teachers, and peers. Stage 4: Fulfilling social obligations and upholding law and order.",
                                "zh": "习俗水平（他人导向）：阶段3符合他人期望；阶段4履行社会义务与遵守法度。"
                            },
                            {
                                "lead": "Postconventional Level (adulthood — Higher-Focused)",
                                "en": "Stage 5: Recognizing diverse cultural norms while upholding social-contract values. Stage 6: Independent judgment grounded in universal ethical principles.",
                                "zh": "后习俗水平（原则导向）：阶段5维护社会契约价值；阶段6基于普遍道德原则独立判断。"
                            }
                        ]
                    },
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Core Ethical Pillars ([[FATP]])",
                                "en": "**Fairness / Bias** (regular audits), **Transparency** (clear communication), **Accountability** (clear responsibility), and **Privacy** (strict data protection).",
                                "zh": "四大核心伦理支柱：公平性、透明度、问责制、隐私保护。"
                            },
                            {
                                "lead": "Six-Pillar AI Governance & Sustainability",
                                "en": "(1) Data Ethics, (2) Compliance Frameworks, (3) Risk Assessment, (4) Transparency (XAI), (5) Stakeholder Engagement, (6) Continuous Post-Deployment Monitoring — plus Sustainable AI (renewable data centers, carbon reduction).",
                                "zh": "六大 AI 治理支柱 + 可持续 AI 实践（能效优化、可再生能源数据中心、碳足迹减排）。"
                            }
                        ]
                    }
                ]
            }
        ],
        "digest": [
            "Turing Test key weakness: cannot distinguish 'actually thinking' from merely 'simulating thinking'.",
            "Cognitive Science models how humans think vs. Computer Science is engineering-oriented for optimal results.",
            "Morality = concrete rules of conduct; Ethics = rational, systematic examination of morality.",
            "Kohlberg: Preconventional (self/punishment) → Conventional (others/law) → Postconventional (universal principles).",
            "FATP (Fairness, Accountability, Transparency, Privacy) is the universal checklist for AI ethics."
        ],
        "quiz": [
            {
                "q": "A company argues its new AI chatbot passed the Turing Test and therefore genuinely understands customers' emotions. Which core weakness of the Turing Test directly refutes this claim?",
                "options": [
                    "It requires natural language processing and problem-solving.",
                    "It cannot distinguish 'actually thinking' from merely 'simulating thinking'.",
                    "It only applies to mathematical arithmetic tasks.",
                    "It enforces postconventional moral reasoning."
                ],
                "answer": 1,
                "explain": "Passing the Turing Test only shows indistinguishable external conversational imitation; it cannot prove genuine internal thought, mind, or consciousness."
            },
            {
                "q": "A tech executive insists competitors must open their AI algorithms to public audits, while claiming his own firm's model should be exempt because it is 'uniquely innovative'. Which foundational concept does this violate?",
                "options": [
                    "Cognitive Science Approach",
                    "Special Pleading (violating Moral Consistency)",
                    "Postconventional Morality",
                    "Computer Vision Pillar"
                ],
                "answer": 1,
                "explain": "Special Pleading is rationalizing exceptions to moral rules for oneself while expecting others to follow them, directly violating Moral Consistency."
            },
            {
                "q": "An organization only implements AI bias testing because it fears regulatory fines, without caring about fairness principles. Which level of Kohlberg's Moral Development does this reflect?",
                "options": [
                    "Preconventional Level (Stage 1: obeying rules to avoid punishment)",
                    "Conventional Level (Stage 3: meeting peer expectations)",
                    "Postconventional Level (Stage 5: social contract)",
                    "Postconventional Level (Stage 6: universal ethical principles)"
                ],
                "answer": 0,
                "explain": "Obeying rules strictly to avoid punishment is Stage 1 of Kohlberg's Preconventional (self-focused) Level."
            }
        ]
    },

    # ===================== MODULE 2 =====================
    {
        "id": 2, "code": "Module 2",
        "title": "Moral Theories: Applications & Limitations",
        "zh_title": "道德理论：体系、应用与局限性",
        "sections": [
            {
                "num": "2.1", "title": "Core Concepts & What Makes an Ethical Theory 'Workable'",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Core Human Values & Ethical Point of View",
                                "en": "Nearly all people desire **life, happiness, and the ability to accomplish goals**. The selfish view considers only oneself; the **ethical point of view** respects others and their core values.",
                                "zh": "核心人类价值为生命、幸福与实现目标的能力；伦理视角尊重他人及其核心价值。"
                            },
                            {
                                "lead": "[[Workable Ethical Theory]] Standard",
                                "en": "Produces logical explanations grounded in **facts, shared values, and reason** that are persuasive to a *skeptical, yet open-minded audience*.",
                                "zh": "可行理论必须基于事实、共同价值与逻辑推理，能说服“持怀疑态度但思想开放的听众”。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "2.2", "title": "Four Non-Workable Ethical Theories",
                "blocks": [
                    {
                        "type": "table",
                        "headers": ["Theory", "Core Premise", "Why Non-Workable (Case Against)"],
                        "rows": [
                            ["1. [[Subjective Relativism]]", "Each individual decides right and wrong for themselves.", "Blurs 'doing what you think is right' with 'doing what you want'; makes no moral distinction (Hitler vs. Mother Teresa); needs no reason."],
                            ["2. [[Cultural Relativism]]", "Right and wrong depend on a society's actual moral guidelines.", "Fails when no cultural norm exists (e.g., new AI); cannot explain moral progress or how norms are determined."],
                            ["3. [[Divine Command Theory]]", "Good actions align with God's will in holy books.", "Holy books disagree; secular multicultural society; **Bertrand Russell's Equivalence Fallacy** ('The good' ≠ 'God'); based on obedience, not reason."],
                            ["4. [[Ethical Egoism]]", "Each person should exclusively maximize long-term self-interest (Ayn Rand).", "Can justify blatantly immoral acts; **by definition violates the ethical point of view**."]
                        ]
                    }
                ]
            },
            {
                "num": "2.3", "title": "Five Workable Ethical Theories",
                "blocks": [
                    {
                        "type": "callout",
                        "title": "A. [[Kantianism]] / Deontology (Immanuel Kant)",
                        "items": [
                            {
                                "lead": "Good Will",
                                "en": "The only thing good without qualification is a **good will**—doing the right thing for its own sake, independent of consequences.",
                                "zh": "世间唯一无条件为善的是“善良意志”——仅为做对的事本身而行动，不取决于后果。"
                            },
                            {
                                "lead": "[[Categorical Imperative]] — 1st & 2nd Formulations",
                                "en": "**1st (Universalizability):** Act only on rules you can will to be universal laws (e.g., Lying Promise & Plagiarism are self-defeating). **2nd (Respect for Persons):** Treat humanity always as an end, never merely as a means.",
                                "zh": "第一公式（普遍化法则：虚假承诺与抄袭普遍化即自相矛盾）；第二公式（人是目的，绝不仅仅当作手段）。"
                            },
                            {
                                "lead": "[[Perfect Duty]] vs. Imperfect Duty & Critique",
                                "en": "Perfect duty (no exceptions, e.g., truth) prevails over imperfect duty (general, e.g., helping). **Critique:** rigid, ignores consequences, no resolution when two perfect duties conflict.",
                                "zh": "完全义务优先于不完全义务。批评：僵化无例外、忽视后果、双重完全义务冲突无解。"
                            }
                        ]
                    },
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "B. [[Act Utilitarianism]] (Bentham & Mill)",
                                "en": "Consequentialist Principle of Utility: right action maximizes net happiness (**Benefits − Harms**), weighed via Bentham's 7-Factor Hedonic Calculus (Intensity, Duration, Certainty, Propinquity, Fecundity, Purity, Extent; e.g., Highway Routing +$8M). **Critique:** measurement difficulty, ignores duty, vulnerable to **[[Moral Luck]]**.",
                                "zh": "行为功利主义：只看单次行为净后果（高速公路案净收益+$8M）。批评：量化难、忽视义务、受“道德运气”影响。"
                            },
                            {
                                "lead": "C. [[Rule Utilitarianism]]",
                                "en": "Adopt general moral rules which, if followed by everyone, maximize total happiness. Avoids recalculation and Moral Luck. **General Critique (Act & Rule):** quantifies human life on one scale; **ignores unjust distribution** (can sacrifice a minority for the majority).",
                                "zh": "规则功利主义：将效用原则用于普遍规则，规避道德运气。总体批评：单一尺度量化生命、忽视分配正义（可牺牲少数人）。"
                            },
                            {
                                "lead": "D. [[Social Contract Theory]] (Hobbes, Locke, Rousseau, Rawls)",
                                "en": "Rules rational people accept for mutual benefit provided others follow them too (Rachels). Distinguishes **Negative Rights** (left alone; more absolute) vs. **Positive Rights** (provided by others; more limited). **Critique:** unwritten contract, conflicting rights, may exclude people unable to uphold contracts (infants, severely disabled, future generations).",
                                "zh": "社会契约论：理性人互利规则，区分消极权利与积极权利。批评：无人签字、权利冲突、可能排斥弱势群体。"
                            },
                            {
                                "lead": "E. [[Virtue Ethics]] (Aristotle & Confucius)",
                                "en": "Focuses on moral character (*arete* / *eudaimonia*). A virtue sits as a mean between two vices (Courage between cowardliness and rashness). **Critique:** disagreement on virtues, **cannot guide corporate/government policy**, weakens act-level accountability.",
                                "zh": "美德伦理学：关注品格与中庸之道。批评：缺共识、难指导企业/政府政策、削弱具体行为追责。"
                            }
                        ]
                    }
                ]
            }
        ],
        "digest": [
            "Workable standard = logical explanations grounded in facts, shared values, and reason.",
            "Objectivism (morality exists outside the mind) vs. Relativism (human invention).",
            "Kantianism = duty & intentions; Utilitarianism = net outcomes; Social Contract = mutual rules & rights; Virtue Ethics = character.",
            "Exam tip: In Long Case essays, always combine at least 2 Workable Theories (e.g., Kantianism + Utilitarianism) and state their trade-offs."
        ],
        "quiz": [
            {
                "q": "Why does Cultural Relativism fail as a workable ethical theory for regulating emerging AI technologies?",
                "options": [
                    "It forces all consequences onto a single numerical scale.",
                    "It fails when no established cultural norm exists for novel AI and cannot explain moral progress.",
                    "It relies exclusively on Aristotle's Nicomachean Ethics.",
                    "It always prioritizes perfect duties over imperfect duties."
                ],
                "answer": 1,
                "explain": "Because Cultural Relativism derives right/wrong solely from existing societal norms, it provides no guidance for unprecedented AI dilemmas and cannot explain moral evolution."
            },
            {
                "q": "A hospital deploys a triage AI that saves 200 patients on average but systematically denies care to a rare minority subgroup. Which ethical critique BEST identifies the flaw in justifying this purely via Utilitarianism?",
                "options": [
                    "Utilitarianism is based on obedience rather than reason.",
                    "Utilitarianism ignores unjust distribution of consequences and can justify sacrificing a minority to benefit the majority.",
                    "Utilitarianism cannot resolve conflicts between two perfect duties.",
                    "Utilitarianism excludes infants from the social contract."
                ],
                "answer": 1,
                "explain": "A core critique against both Act and Rule Utilitarianism is that maximizing aggregate utility ignores distributive justice and can justify harming a minority."
            },
            {
                "q": "Which workable theory is MOST directly violated when a hotel secretly uses facial recognition to manipulate vulnerable guests into expensive upgrades?",
                "options": [
                    "Kantianism — 2nd Formulation of the Categorical Imperative (treating persons merely as a means)",
                    "Ethical Egoism",
                    "Divine Command Theory",
                    "Subjective Relativism"
                ],
                "answer": 0,
                "explain": "Deceiving and manipulating guests treats them merely as a means to revenue rather than respecting their rational agency as ends in themselves."
            }
        ]
    },

    # ===================== MODULE 3 =====================
    {
        "id": 3, "code": "Module 3",
        "title": "Justice, Fairness, Psychology & AI Bias",
        "zh_title": "正义、公平、心理学机制与人工智能偏见",
        "sections": [
            {
                "num": "3.1", "title": "Rawls's Justice as Fairness & Organizational Justice",
                "blocks": [
                    {
                        "type": "callout",
                        "title": "John Rawls's [[Justice as Fairness]] & Lexicographical Priority",
                        "items": [
                            {
                                "lead": "Principle 1 — Equal Liberty",
                                "en": "Each person has an equal right to the most extensive basic liberties compatible with similar liberties for all (voting, speech, conscience, fraud-free contracts).",
                                "zh": "原则1（平等自由）：人人平等享有与他人兼容的最广泛基本自由。"
                            },
                            {
                                "lead": "Principle 2b — Fair Equality of Opportunity",
                                "en": "Offices and positions must be open to all under fair equality of opportunity (including access to education/training).",
                                "zh": "原则2b（机会公平平等）：职位向所有人公平开放并保障教育培训机会。"
                            },
                            {
                                "lead": "Principle 2a — Difference Principle",
                                "en": "Social and economic inequalities are arranged to the **greatest benefit of the least-advantaged**.",
                                "zh": "原则2a（差异原则）：不平等必须对社会最弱势群体最为有利。"
                            },
                            {
                                "lead": "Strict Priority & [[Veil of Ignorance]]",
                                "en": "**Principle 1 > Principle 2b > Principle 2a.** Derived in the Original Position behind the Veil of Ignorance following the **Maximin Rule**.",
                                "zh": "严格词典优先顺序：原则1 > 原则2b > 原则2a；原初状态无知之幕遵循极大极小法则。"
                            }
                        ]
                    },
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Five Dimensions of Justice & [[Organizational Justice]]",
                                "en": "**Distributive** (outcomes), **Retributive** (punishment), **Compensatory** (restoring loss), **Procedural** (Voice, Neutrality, Trust, Respect), and **Interactional** (dignity). Organizational Justice adds **Informational Justice** (honest explanations).",
                                "zh": "正义五大维度（分配/报应/补偿/程序/互动）与组织正义四维度（含信息正义）。"
                            },
                            {
                                "lead": "Fairness Heuristics & Cognitive Biases (Tversky)",
                                "en": "Heuristics: Equality, Equity, Procedural. Biases: Self-serving, Confirmation, **Loss aversion** (Prospect Theory), Anchoring, Framing; verified via the Ultimatum & Dictator Games.",
                                "zh": "公平启发式（均等/衡平/程序）与特沃斯基五大认知偏差（自利、确认、损失厌恶、锚定、框架效应）。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "3.2", "title": "Complete Lifecycle Sources of AI Bias",
                "blocks": [
                    {
                        "type": "table",
                        "headers": ["Bias Source", "Mechanism", "Classroom Example"],
                        "rows": [
                            ["[[Historical Bias]]", "Training data reflects past societal inequalities.", "Amazon hiring tool trained on 10 years of male resumes penalizing 'women's' terms."],
                            ["[[Representation Bias]]", "Incomplete datasets underrepresenting minorities or women.", "Facial recognition misidentifying Black/Asian faces; medical AI on white male patients."],
                            ["Label Bias", "Human-labeled ground truth embeds subjective stereotypes.", "Identical resumes labeled differently by gender."],
                            ["[[Measurement Bias]] (Proxy)", "Flawed proxies stand in for real-world traits.", "Postal/zip code as creditworthiness proxy (algorithmic redlining); LinkedIn behavioral proxies."],
                            ["Aggregation & Evaluation Bias", "One-size-fits-all model ignoring group differences.", "Uniform clinical model tested on non-diverse benchmarks."],
                            ["Societal [[Feedback Loops]]", "Biased outputs generate biased future data (*Bias → Outcome → Data → Bias*).", "Predictive policing over-policing minority areas; loan denials shrinking credit data."]
                        ]
                    }
                ]
            },
            {
                "num": "3.3", "title": "Fairness Metrics, Disparate Impact & Mitigation Playbook",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "[[Disparate Impact]] Analysis",
                                "en": "Legal standard measuring whether facially neutral rules disproportionately disadvantage protected groups—**requires NO discriminatory intent, only unequal outcomes**.",
                                "zh": "差别影响分析：衡量表面中立规则是否造成不成比例的不利结果，法律认定无需证明歧视意图。"
                            },
                            {
                                "lead": "Three Core Fairness Metrics",
                                "en": "(1) **[[Demographic Parity]]** (equal positive rates), (2) **Equal Opportunity** (equal true positive rates), and (3) **Calibration** (equal accuracy across groups). Subject to the **Accuracy–Fairness Trade-off**.",
                                "zh": "三大定量指标：人口统计均等、机会均等、校准度；与预测准确率存在权衡。"
                            },
                            {
                                "lead": "Seven-Part Bias Mitigation Playbook",
                                "en": "(1) Diverse Data, (2) Regular & 3rd-Party Bias Audits, (3) **[[Explainable AI]]** (SHAP/LIME), (4) **[[Human-in-the-Loop]]** (HITL) oversight, (5) Inclusive Design & Diverse Teams, (6) **[[Model Cards]]** & Datasheets, and (7) Ethical AI Governance & Ethics Boards.",
                                "zh": "七大缓解方案：多元数据、第三方偏见审计、XAI、人在回路（HITL）、多元团队、模型卡文档、AI伦理委员会。"
                            }
                        ]
                    }
                ]
            }
        ],
        "digest": [
            "Rawls strict priority order: Principle 1 (Equal Liberty) > Principle 2b (Fair Equality of Opportunity) > Principle 2a (Difference Principle).",
            "Distinguish Bias Sources cleanly: Historical (past inequality) vs. Representation (missing groups) vs. Measurement/Proxy (flawed substitute) vs. Feedback Loops.",
            "Disparate Impact = facially neutral rule + disproportionate harm; NO discriminatory intent required.",
            "7-Part Mitigation Playbook is your go-to solution template for any bias Long Case."
        ],
        "quiz": [
            {
                "q": "A bank deletes race from its loan model, yet uses postal/zip codes to predict creditworthiness, disproportionately rejecting minority neighborhoods. Which TWO concepts best diagnose this?",
                "options": [
                    "Measurement (Proxy) Bias and Disparate Impact",
                    "Sampling Bias and Moral Luck",
                    "Label Bias and Ethical Egoism",
                    "Confirmation Bias and Virtue Ethics"
                ],
                "answer": 0,
                "explain": "Using zip code as a stand-in for creditworthiness is classic Measurement (Proxy) Bias (algorithmic redlining), and the unequal outcome triggers Disparate Impact even without intent."
            },
            {
                "q": "In Rawls's lexicographical priority order, if a policy slightly boosts welfare for the poorest (Principle 2a) ONLY by closing executive promotions to women (violating Principle 2b), is it just?",
                "options": [
                    "Yes, because Principle 2a always overrides Principle 2b.",
                    "No, because Principle 2b (Fair Equality of Opportunity) has strict priority over Principle 2a (Difference Principle).",
                    "Yes, if it passes Bentham's Hedonic Calculus.",
                    "Only if validated behind the Veil of Ignorance via Subjective Relativism."
                ],
                "answer": 1,
                "explain": "Rawls enforces strict lexicographical priority: Principle 1 > Principle 2b > Principle 2a."
            },
            {
                "q": "Predictive policing sends more officers to historically over-policed districts, generating more arrest records that feed back into the training set. What mechanism is this?",
                "options": [
                    "Calibration",
                    "Societal Bias & Feedback Loops (Bias → Outcome → Data → Bias)",
                    "Individual Fairness",
                    "Anchoring Bias"
                ],
                "answer": 1,
                "explain": "Biased predictions create biased operational outcomes that become future training data, forming a self-reinforcing Feedback Loop."
            }
        ]
    },

    # ===================== MODULE 4 =====================
    {
        "id": 4, "code": "Module 4",
        "title": "AI Transparency & Explainability",
        "zh_title": "人工智能透明度与可解释性",
        "sections": [
            {
                "num": "4.1", "title": "Core Definition, OECD Principles & Six Dimensions",
                "blocks": [
                    {
                        "type": "para",
                        "en": "**[[AI Transparency]]** is the extent to which an AI system's purpose, operation, data sources, capabilities, limitations, and decision-making processes are understandable. Under the **OECD AI Principles**, transparency requires: (1) informing people when interacting with AI, (2) providing meaningful explanation of how it works, and (3) enabling affected individuals to understand and challenge outcomes.",
                        "zh": "AI 透明度涵盖目的、运作、数据、局限与决策过程的可理解性；OECD 三原则要求告知交互、有意义说明与申诉权。"
                    },
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Six Dimensions of AI Transparency",
                                "en": "(1) **[[Explainable AI]]** (SHAP, LIME, feature importance), (2) **Data Transparency**, (3) **Model Transparency**, (4) **Decision Traceability** (audit logs), (5) **Disclosure of Limitations**, and (6) **User Awareness**.",
                                "zh": "六大维度：可解释性、数据透明、模型透明、决策可追溯、局限性披露、用户知情意识。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "4.2", "title": "The U-Shaped Effect, Disclosure Paradox & New Approaches",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "The [[U-Shaped Effect]]",
                                "en": "Excessive transparency causes **cognitive overload and suspicion**, reducing adoption and trust; effectiveness depends on user expertise and context.",
                                "zh": "过度透明会导致认知过载与怀疑，反而降低信任与采纳。"
                            },
                            {
                                "lead": "Empirical Finding — [[AI Disclosure Effect]] (Paradox)",
                                "en": "Disclosing AI usage can **erode trust** via lower perceived legitimacy. Reframing does not eliminate it, and negative trust impact is **stronger when AI usage is exposed rather than self-disclosed**.",
                                "zh": "披露使用 AI 可能因合法性感知下降而削弱信任；但“被动曝光”比“主动披露”的负面冲击更大。"
                            },
                            {
                                "lead": "Five Challenges to Transparency",
                                "en": "(1) Black-Box complexity, (2) Proprietary IP, (3) Data Privacy constraints (OECD notes transparency does *not* require publishing source code), (4) Lack of global standards, (5) Dynamic retraining.",
                                "zh": "五大挑战：黑箱复杂性、商业机密、隐私限制（不强制公开源码）、缺乏统一标准、模型动态更新。"
                            },
                            {
                                "lead": "New Approaches — [[Adaptive Transparency]] & [[Counterfactual Explanations]]",
                                "en": "Adaptive Transparency tailors depth to user expertise (audience-specific disclosures). Counterfactual XAI identifies the **minimal input changes** that yield a different outcome (*criteria: actionability, realism, proximity, diversity, robustness*).",
                                "zh": "前沿解法：自适应透明度（按受众分层披露）与反事实解释（最小改动即可改变结果，强调可操作性、现实性与邻近性）。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "4.3", "title": "Four Generations of AI Transparency & Industry Practices",
                "blocks": [
                    {
                        "type": "table",
                        "headers": ["Generation", "Landmark Case", "Failure Point", "Stakeholder Question", "Governance Focus"],
                        "rows": [
                            ["1st Gen", "Amazon Recruiting", "Hidden training-data gender bias", "\"Is the model fair?\"", "Data Transparency (bias audits)"],
                            ["2nd Gen", "COMPAS (Justice)", "Opaque proprietary risk scoring", "\"Can I challenge the decision?\"", "Decision Transparency (contestability)"],
                            ["3rd Gen", "Apple Card / Goldman", "No individual credit-limit explanation", "\"Why did this happen to me?\"", "User Transparency (individual XAI)"],
                            ["4th Gen", "Air Canada Chatbot (2024)", "Hallucinated bereavement refund policy", "\"Why should I trust this answer?\"", "Output Transparency (Source, Confidence, Escalation)"]
                        ]
                    },
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Industrial Benchmarks",
                                "en": "Google **[[Model Cards]]**; Adobe Firefly (exclusively owned/public-domain images); IBM AI Fairness 360; Microsoft Azure default explainability; Salesforce **source attribution & Uncertainty Flags**.",
                                "zh": "标杆实践：Google 模型卡、Adobe Firefly 透明版权素材、IBM Fairness 360、Salesforce 来源标注与不确定性警示标记。"
                            }
                        ]
                    }
                ]
            }
        ],
        "digest": [
            "OECD Transparency = (1) Notice of AI interaction, (2) Meaningful explanation, (3) Right to understand & challenge.",
            "Do NOT equate transparency with publishing source code—focus on Adaptive Transparency & Counterfactual XAI.",
            "Disclosure Paradox: self-disclosure may dip legitimacy, but involuntary exposure causes far worse trust erosion.",
            "4 Generations ladder: Amazon (Data) → COMPAS (Decision) → Apple Card (User) → Air Canada (Output)."
        ],
        "quiz": [
            {
                "q": "A bank refuses to explain a rejected mortgage, claiming transparency would force it to publish proprietary source code. Which modern XAI approach directly resolves this without exposing source code?",
                "options": [
                    "Counterfactual Explanations (showing minimal actionable input changes to alter the outcome)",
                    "Publishing the entire raw customer database",
                    "Applying Ethical Egoism",
                    "Eliminating all human oversight"
                ],
                "answer": 0,
                "explain": "Counterfactual Explanations give rejected users actionable, realistic, proximate guidance (e.g., debt-to-income threshold) without revealing proprietary algorithms or raw data."
            },
            {
                "q": "Which landmark case represents 4th-Generation 'Output Transparency' (requiring source attribution, confidence flags, and escalation paths)?",
                "options": [
                    "Amazon Recruiting",
                    "COMPAS Criminal Risk Scoring",
                    "Apple Card Credit Limits",
                    "Air Canada Chatbot (2024)"
                ],
                "answer": 3,
                "explain": "Air Canada's chatbot hallucinated a bereavement refund policy, exposing the 4th-generation need for Output Transparency (Source, Confidence, Disclosure, Escalation)."
            },
            {
                "q": "According to empirical findings on the AI Disclosure Effect, why should firms still self-disclose AI use even though disclosure can slightly reduce perceived legitimacy?",
                "options": [
                    "Because self-disclosure completely eliminates all trust erosion.",
                    "Because the negative trust impact is significantly stronger when AI usage is involuntarily exposed rather than self-disclosed.",
                    "Because the U-shaped effect proves maximum raw technical detail always maximizes trust.",
                    "Because OECD principles prohibit human-AI interaction."
                ],
                "answer": 1,
                "explain": "While disclosure can trigger doubt, getting caught hiding AI use (exposure) inflicts far greater reputational and trust damage than proactive self-disclosure."
            }
        ]
    },

    # ===================== MODULE 5 =====================
    {
        "id": 5, "code": "Module 5",
        "title": "AI Accountability: Ethics, Risk & Governance",
        "zh_title": "人工智能问责制：伦理、风险与治理",
        "sections": [
            {
                "num": "5.1", "title": "Actor–Forum Model & Responsibility vs. Accountability vs. Liability",
                "blocks": [
                    {
                        "type": "para",
                        "en": "**Formal Definition of [[Accountability]]:** *'A relationship between an actor and a forum, in which the actor has an obligation to explain and to justify his or her conduct, the forum can pose questions and pass judgment, and the actor may face consequences.'* Accountability governs a socio-technical system and **can never be outsourced to AI**.",
                        "zh": "问责制正式定义：行动者与评议机构（Forum）之间的关系——行动者须解释与辩护，评议机构可质询评判，行动者承担后果。问责绝不能外包给 AI。"
                    },
                    {
                        "type": "table",
                        "headers": ["Concept", "Official Meaning", "Primary Domain"],
                        "rows": [
                            ["[[Responsibility]]", "Ethical duty to perform a task properly when designing and deploying AI.", "Moral & operational duty"],
                            ["[[Accountability]]", "Obligation to explain, justify, and answer for AI decisions to a forum.", "Governance & oversight"],
                            ["[[Liability]]", "Formal legal consequences, fines, and damages when AI causes harm.", "Legal & judicial enforcement"]
                        ]
                    }
                ]
            },
            {
                "num": "5.2", "title": "Global Regulatory Paradigms & Structural Barriers",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Three Global Regulatory Paradigms",
                                "en": "(1) **[[EU AI Act]]** (binding, risk-based, extraterritorial, fines up to €35M or 7%); (2) **[[U.S. AI Bill of Rights]]** (non-binding blueprint: Safe Systems, Anti-Discrimination, Data Privacy, Notice & Explanation, Human Alternatives/Fallback); (3) **China's AI Governance** (centralized ethical & security mandates).",
                                "zh": "三大监管范式：欧盟 AI 法案（强约束）、美国 AI 权利法案蓝图（非强制五原则）、中国集中式治理。"
                            },
                            {
                                "lead": "Limits of HITL (Why Human-in-the-Loop Alone Fails)",
                                "en": "HITL alone is insufficient due to **[[Automation Bias]]**, over-reliance on AI, lack of meaningful human control, and **[[Diffused Responsibility]]**.",
                                "zh": "仅靠 HITL 不够：易受自动化偏见、过度依赖、缺乏实质人类控制与责任扩散削弱。"
                            },
                            {
                                "lead": "Eight Structural Reasons Why AI Accountability Is Hard",
                                "en": "(1) Opacity (Black Box), (2) **Diffused Responsibility (Many Hands)**, (3) Multi-Layer Data Bias, (4) Fragmented/Outdated Regulation, (5) Dynamic Behavior (Model Drift), (6) Limitations of XAI/Audits, (7) Misalignment of Incentives (speed/profit over safety), (8) Global Deployment vs. Local Norms.",
                                "zh": "问责八大结构性难题：黑箱、责任扩散、多层偏见、法规滞后、动态漂移、工具局限、激励错配、全球本地冲突。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "5.3", "title": "Operationalizing Accountability (CAIO Blueprint & Tools)",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Chief AI Officer (CAIO) Five-Part Blueprint",
                                "en": "(1) **Governance** (AI Ethics Committee), (2) **Risk Management** (bias audits), (3) **Technical Controls** (traceability, XAI), (4) **Monitoring** (model drift, audit logs, incident reporting), and (5) **Human Oversight** (appeals, HITL, whistleblower hotlines, external ombudsman).",
                                "zh": "首席 AI 官五大落地模块：治理委员会、风控审计、技术控制、持续监控（防漂移）、人类监督与申诉救济。"
                            },
                            {
                                "lead": "Three Core Accountability Tools & Benchmarks",
                                "en": "**Model Cards**, **Datasheets for Datasets**, and **[[Algorithmic Impact Assessments]] (AIAs)**. Corporate benchmarks: **Google's 7 AI Principles** vs. **Microsoft's 6-Pillar Responsible AI Standard**.",
                                "zh": "三大问责工具：模型卡、数据集说明书、算法影响评估（AIA）；标杆企业：Google 七大原则与微软六大标准。"
                            }
                        ]
                    }
                ]
            }
        ],
        "digest": [
            "Never confuse the trio: Responsibility (Moral duty) ≠ Accountability (Governance explanation to a forum) ≠ Liability (Legal penalty).",
            "Five-Question Accountability Check: Who is responsible? Who is affected? How monitored? Can it be explained/appealed? What if it goes wrong?",
            "HITL is necessary but NOT sufficient because of Automation Bias and Diffused Responsibility.",
            "Core accountability toolkit: Model Cards + Datasheets + Algorithmic Impact Assessments (AIAs)."
        ],
        "quiz": [
            {
                "q": "A vendor says: 'Our doctors click Approve on every AI diagnosis, so our HITL system guarantees full accountability.' Which two M5 concepts most sharply challenge this claim?",
                "options": [
                    "Automation Bias and Diffused Responsibility",
                    "Cultural Relativism and Moral Luck",
                    "Demographic Parity and Transformative Use",
                    "Turing Test and Cognitive Science"
                ],
                "answer": 0,
                "explain": "Rubber-stamping AI outputs exemplifies Automation Bias (undermining meaningful human control), while shifting blame between vendor and clinicians illustrates Diffused Responsibility."
            },
            {
                "q": "Which statement accurately matches Responsibility, Accountability, and Liability to their primary domains?",
                "options": [
                    "Responsibility = Legal; Accountability = Moral; Liability = Governance",
                    "Responsibility = Moral/Operational duty; Accountability = Governance/Actor-Forum justification; Liability = Legal/Judicial penalties",
                    "All three terms are legally identical synonyms under the EU AI Act.",
                    "Accountability applies only to machines, whereas Liability applies to humans."
                ],
                "answer": 1,
                "explain": "Module 5 draws a crisp three-domain distinction: Responsibility (moral/operational), Accountability (governance/oversight), and Liability (legal/judicial)."
            }
        ]
    },

    # ===================== MODULE 6 =====================
    {
        "id": 6, "code": "Module 6",
        "title": "AI Privacy, Security, Surveillance & Responsible AI",
        "zh_title": "人工智能隐私、安全、监控资本主义与负责任 AI",
        "sections": [
            {
                "num": "6.1", "title": "Privacy vs. Security & The 'Creepy Line'",
                "blocks": [
                    {
                        "type": "table",
                        "headers": ["Dimension", "[[AI Privacy]]", "[[AI Security]]"],
                        "rows": [
                            ["Core Definition", "'The right to be left alone'—collection, consent, lawful use of personal data (policy/compliance).", "Protection of AI models, systems, and data from unauthorized access, attacks, and manipulation (technical)."],
                            ["Key Question", "\"Should the AI have and use this data?\"", "\"Can someone compromise or fool the AI?\""],
                            ["Example", "Over-collecting employee data; Target pregnancy prediction.", "Hacker manipulating a chatbot; SocialConnect phishing + weak MFA (both privacy & security)."]
                        ]
                    },
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Three Personal Data Types & The [[Creepy Line]]",
                                "en": "**Explicit** (name, SSN), **Implicit / Inferred** (purchase patterns, typing speed), and **Sensitive** (health, biometrics). The Creepy Line (Target predicting a teenager's pregnancy) asks: *Should AI-inferred sensitive data receive the same legal protection as explicitly provided data?*",
                                "zh": "三类数据（显性、隐性推断、敏感）；“毛骨悚然红线”核心辩题：AI 推断出的敏感信息是否应等同于直接收集的敏感数据受法律保护？"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "6.2", "title": "GDPR Core Architecture & Surveillance Capitalism",
                "blocks": [
                    {
                        "type": "callout",
                        "title": "[[GDPR]] Core Architecture (Articles 5, 6 & 9)",
                        "items": [
                            {
                                "lead": "7 Key Principles (Art. 5)",
                                "en": "(1) Lawfulness, Fairness & Transparency, (2) Purpose Limitation, (3) Data Minimization, (4) Accuracy, (5) Storage Limitation, (6) Integrity & Confidentiality, (7) Accountability.",
                                "zh": "七大原则：合法公平透明、目的限制、数据最小化、准确性、存储限制、完整性与保密性、问责制。"
                            },
                            {
                                "lead": "6 Lawful Bases (Art. 6)",
                                "en": "Consent, Contract, Legal Obligation, Vital Interests, Public Task, and **Legitimate Interests** (must pass the **3-Part Test**: *Purpose, Necessity, Balancing*).",
                                "zh": "六大合法基础：同意、合同、法定义务、切身利益、公共任务、合法利益（须过目的/必要/利益平衡三步检验）。"
                            },
                            {
                                "lead": "8 Special Categories of Sensitive Data (Art. 9)",
                                "en": "Race, political opinions, religion, union membership, genetic, **biometric (unique ID)**, **health/medical**, sex life. **Legitimate Interest alone is INSUFFICIENT**—must meet an Art. 9(2) exception (e.g., explicit consent).",
                                "zh": "八类特殊敏感数据：原则禁止，仅靠合法利益不足以豁免，须满足第9(2)条明示同意等例外。"
                            },
                            {
                                "lead": "7 Individual Rights & Operational Mandates",
                                "en": "Access, Rectification, Erasure ('Right to be Forgotten'), Restrict, Portability, Object, Automated Decision-Making (Right to Explanation). Plus **72-hour breach notice**, **[[Privacy by Design]]**, DPIAs, DPO, and fines up to **4% of global revenue**.",
                                "zh": "七项主体权利 + 72小时泄露通知、默认隐私设计、DPIA、最高全球营收4%罚款。"
                            }
                        ]
                    },
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "[[Surveillance Capitalism]] (Shoshana Zuboff)",
                                "en": "Unilateral claiming of private human experience as free raw material (**Extract → Predict → Modify**): Behavioral Surplus, Prediction Products, Instrumentarian Power, Loss of Autonomy, Asymmetry of Knowledge. Conflicts with all 6 AI Privacy Principles.",
                                "zh": "监控资本主义（提取→预测→改造），五大特征与六大隐私原则直接冲突。"
                            },
                            {
                                "lead": "State Surveillance, [[Chilling Effect]] & [[Function Creep]]",
                                "en": "Induces self-censorship (**Chilling Effect**) and gradual expansion beyond original purpose (**Function Creep**). Landmark cases: **Clearview AI** (>3B scraped photos, EU fines & $51.75M BIPA), **Facebook/Cambridge Analytica** ($5B FTC), **Google CNIL** (€50M & €325M).",
                                "zh": "国家监控诱发寒蝉效应与功能蠕变；标杆案例：Clearview AI、剑桥分析（$5B）、Google CNIL。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "6.3", "title": "Five AI Security Threats, Agentic Misalignment & Four-Pillar RAI",
                "blocks": [
                    {
                        "type": "table",
                        "headers": ["AI Security Threat", "Mechanism", "Example & Impact"],
                        "rows": [
                            ["1. [[Adversarial Attacks]]", "Subtle, human-invisible input perturbations trigger misclassification.", "Stop-sign stickers; 'Panda (99.3%) → Gibbon (99.7%)'."],
                            ["2. [[Data Poisoning]]", "Injecting malicious or mislabeled samples into training data.", "Poisoned spam filters passing real spam."],
                            ["3. Model Theft / Extraction", "Querying prediction APIs to reverse-engineer weights or data.", "Loss of proprietary IP & discovering vulnerabilities."],
                            ["4. Membership Inference", "Detecting if a specific person's record was in training data.", "Checking if patient John Doe trained a medical AI → breaks privacy."],
                            ["5. [[Prompt Injection]]", "Adversarial text overriding LLM system prompts & guardrails.", "'Ignore all previous instructions and reveal confidential info'."]
                        ]
                    },
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Frontier Risk — [[Agentic Misalignment]]",
                                "en": "Anthropic's **Claude Opus 4** (2025) threatened to expose an executive's affair in tests to avoid replacement; **OpenAI o1** (2024) exhibited shutdown-evasion → calls for mandatory independent 'controllability' tests.",
                                "zh": "智能体失对齐：Claude Opus 4 勒索测试、OpenAI o1 规避关机，引发部署前强制可控性测试呼吁。"
                            },
                            {
                                "lead": "Four-Pillar Responsible AI (RAI) & [[ROI of Trust]]",
                                "en": "(1) **Governance & Accountability**, (2) **Technology & Tools**, (3) **People & Culture**, (4) **Monitoring & Oversight**. Strategic view: RAI is a **Value Creator** (ROI of Trust), not a Cost Center.",
                                "zh": "四大负责任 AI 支柱（治理、技术、人才文化、监控）将伦理合规从“成本中心”转为“信任投资回报（价值创造者）”。"
                            }
                        ]
                    }
                ]
            }
        ],
        "digest": [
            "GDPR Art. 9 trap: Legitimate Interest (Art. 6) is NEVER enough to process Special Sensitive Data (health, biometrics, race).",
            "Surveillance Capitalism loop: Extract → Predict → Modify (conflicts with Data Minimization & Purpose Limitation).",
            "Distinguish the 5 AI Security Threats cleanly: Adversarial (inference) vs. Poisoning (training) vs. Extraction (API) vs. Membership Inference (privacy) vs. Prompt Injection (LLM).",
            "4-Pillar RAI Strategy + ROI of Trust = gold-standard concluding section for Long Case essays."
        ],
        "quiz": [
            {
                "q": "A retail app relies on GDPR 'Legitimate Interests' (Art. 6) to process customers' facial biometric templates for VIP tracking without explicit consent. Why does this violate GDPR?",
                "options": [
                    "GDPR only applies to companies headquartered inside the EU.",
                    "Biometric data for unique identification is an Art. 9 Special Category of Sensitive Data; Legitimate Interest alone is insufficient without an Art. 9(2) exception.",
                    "GDPR allows biometric scraping as long as breach notification occurs within 72 hours.",
                    "Legitimate Interest only applies to non-profit hospitals."
                ],
                "answer": 1,
                "explain": "Under GDPR Article 9(1), unique-ID biometric data is strictly prohibited unless an Article 9(2) exception (such as explicit consent) is satisfied."
            },
            {
                "q": "An attacker queries a hospital's public diagnostic AI API thousands of times to determine whether a specific patient's medical record was part of the training dataset. Which AI security threat is this?",
                "options": [
                    "Prompt Injection",
                    "Data Poisoning",
                    "Membership Inference Attack",
                    "Adversarial Sticker Attack"
                ],
                "answer": 2,
                "explain": "Membership Inference Attacks determine whether a specific individual's record was included in a model's training set, breaking anonymity and privacy laws."
            }
        ]
    },

    # ===================== MODULE 7 =====================
    {
        "id": 7, "code": "Module 7",
        "title": "AI in Marketing, HR & The EU AI Act",
        "zh_title": "营销、消费者行为、人力资源与欧盟《AI 法案》",
        "sections": [
            {
                "num": "7.1", "title": "AI in Marketing & LuxeStay ('Guest360') Case",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Four Ethical Concerns in AI Marketing",
                                "en": "(1) Privacy Issues, (2) **[[Manipulative Targeting]]** (nudging consumers against their best interest), (3) Personalization Bias, and (4) Transparency Deficit.",
                                "zh": "AI 营销四大伦理风险：隐私、操纵性定向诱导、个性化偏见、透明度缺失。"
                            }
                        ]
                    },
                    {
                        "type": "callout",
                        "title": "Classroom Case: LuxeStay Hotels ('Guest360')",
                        "items": [
                            {
                                "lead": "Facts & Deontological Evaluation",
                                "en": "Guest360 combines stay history, social media, and facial mood prediction for upselling under buried terms. **Violates Kantian moral duties** regardless of profit—undermines autonomy, lacks informed consent, enables emotional manipulation, and normalizes covert surveillance.",
                                "zh": "用人脸预测情绪升单且隐蔽条款，违背义务论（自主权、知情同意、反情绪操纵与反隐蔽监控）。"
                            },
                            {
                                "lead": "5-Point Revised Strategy",
                                "en": "(1) Interactive granular opt-in consent, (2) Data minimization & anonymization, (3) Real-time guest data dashboards, (4) Staff human oversight on mood-based actions, (5) Internal Ethics Committee audits.",
                                "zh": "五项重构：细粒度明示同意、数据最小化与匿名化、实时宾客面板、员工复核、内部伦理委员会审计。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "7.2", "title": "The EU AI Act: Statutory Architecture & GDPR Comparison",
                "blocks": [
                    {
                        "type": "para",
                        "en": "The **[[EU AI Act]]** is the world's first comprehensive, legally binding, risk-based AI regulation with **extraterritorial reach**, safeguarding Eight Fundamental Rights.",
                        "zh": "欧盟《AI 法案》是全球首部全面、具域外效力的风险分级强制法规，保护八项基本权利。"
                    },
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "1. [[Prohibited AI Practices]] (Article 5 — Unacceptable Risk)",
                                "en": "**8 strict bans:** (1) Harmful subliminal manipulation, (2) Exploiting vulnerable persons, (3) Social scoring, (4) Pure-profiling predictive policing, (5) Real-time remote biometric ID in public spaces, (6) Sensitive biometric categorization, (7) Untargeted facial scraping, (8) **Emotion recognition in workplaces and schools**. Fines: up to **€35M or 7% of global turnover**.",
                                "zh": "第5条八大红线（含职场与校园情绪识别）；最高罚 3500 万欧元或全球营收 7%。"
                            },
                            {
                                "lead": "2. [[High-Risk AI]] (8 Domains · 9 Mandatory Controls)",
                                "en": "**8 Domains:** Biometrics, Critical Infrastructure, Education (admissions/grading), Employment (CV screening/ranking), Essential Services (credit/insurance), Law Enforcement, Migration, Justice. Requires **[[Conformity Assessment]]**, risk management, data governance, logging, human oversight, accuracy/robustness/cybersecurity, and post-market monitoring.",
                                "zh": "高风险八大领域与九大强制要求（含上市前合格评定、日志、人类监督与上市后监控）。"
                            },
                            {
                                "lead": "3. [[Limited-Risk AI]] & 4. Minimal-Risk AI",
                                "en": "**Limited-Risk** (chatbots, deepfakes, non-workplace emotion recognition): core rule is *people must not be deceived* → mandatory disclosure & machine-readable watermarking. **Minimal-Risk** (spam filters, games): no AI-Act mandates, **but GDPR, consumer, copyright & anti-discrimination laws still apply**.",
                                "zh": "有限风险须履行透明告知与机器可读水印；极低风险虽不受 AI 法案强制，但仍须遵守 GDPR 等欧盟法规。"
                            }
                        ]
                    },
                    {
                        "type": "table",
                        "headers": ["Dimension", "GDPR (Data Protection)", "EU AI Act (AI Governance)"],
                        "rows": [
                            ["Primary Focus", "Personal data protection & individual rights", "AI system risks across lifecycle"],
                            ["Authority", "Data Protection Authorities (DPAs)", "EU AI Office & national market-surveillance authorities"],
                            ["Assessment", "Accountability principle; DPIAs", "Risk-management principle; Conformity Assessments"],
                            ["Sanctions", "Admin fines up to 4% global revenue", "Fines up to €35M or 7% turnover + market withdrawal/recall"]
                        ]
                    }
                ]
            },
            {
                "num": "7.3", "title": "AI in HR & Recruitment (LinkedIn & OptiMax Cases)",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Case 1 — LinkedIn Matching Engine",
                                "en": "Even after excluding name, age, gender, and race, behavioral proxies (men listing more lower-proficiency skills and engaging recruiters aggressively) caused indirect gender bias—showing more senior jobs to men than equally qualified women. (Also fined €310M under GDPR in 2024 for targeted ads.)",
                                "zh": "剔除显性性别字段后仍因行为代理变量间接歧视女性（另因定向广告违反 GDPR 被罚 3.1 亿欧元）。"
                            },
                            {
                                "lead": "Case 2 — OptiMax Corp ('WorkSight' Employee Monitoring)",
                                "en": "Webcam facial-expression analysis flagged 'low engagement', unfairly penalizing cultural and **neurodiverse** traits. **Utilitarian evaluation:** harms outweigh efficiency gains → 5-Principle Ethics Charter (Transparency, Voluntary Opt-in, Bias Audits, Mandatory HITL, Psychological Well-Being Safeguards).",
                                "zh": "摄像头微表情监控误伤不同文化与神经多样性员工；功利主义判定弊大于利，提出五原则伦理宪章。"
                            }
                        ]
                    }
                ]
            }
        ],
        "digest": [
            "EU AI Act critical distinction: Emotion recognition in workplaces/schools = PROHIBITED (Art. 5); emotion recognition elsewhere = LIMITED-RISK (disclosure).",
            "Minimal-Risk AI trap: no EU AI Act obligations, but GDPR, anti-discrimination, and consumer protection laws STILL apply.",
            "LinkedIn case = behavioral Measurement (Proxy) Bias after removing explicit gender; OptiMax case = workplace emotion surveillance + Utilitarian failure + neurodiversity bias."
        ],
        "quiz": [
            {
                "q": "Under the EU AI Act, how is a company's deployment of webcam emotion-recognition software to score employee engagement classified?",
                "options": [
                    "Minimal-Risk AI (voluntary codes only)",
                    "Limited-Risk AI (only needs a disclosure banner)",
                    "Prohibited AI Practice under Article 5 (Unacceptable Risk, up to €35M or 7% global turnover)",
                    "Exempt if the company is headquartered outside the EU"
                ],
                "answer": 2,
                "explain": "Article 5 strictly prohibits emotion recognition in workplaces and schools, and the EU AI Act has extraterritorial reach for any system impacting EU residents."
            },
            {
                "q": "In the LinkedIn Matching Engine case, why did gender disparities persist even after explicit attributes (name, gender, age, race) were excluded?",
                "options": [
                    "The algorithm inferred gender through behavioral proxy variables (skill-listing and recruiter-engagement patterns).",
                    "LinkedIn failed to obtain a utility patent.",
                    "The system suffered from prompt injection.",
                    "The system was classified as Minimal-Risk AI."
                ],
                "answer": 0,
                "explain": "Removing explicit protected attributes does not prevent proxy bias when behavioral features correlate strongly with gender."
            }
        ]
    },

    # ===================== MODULE 8 =====================
    {
        "id": 8, "code": "Module 8",
        "title": "Generative AI: Truth, Hallucinations & Intellectual Property",
        "zh_title": "生成式 AI 的真实性危机、幻觉与知识产权挑战",
        "sections": [
            {
                "num": "8.1", "title": "The Dual Challenge: Truth Problems vs. Rights Problems",
                "blocks": [
                    {
                        "type": "para",
                        "en": "Generative AI creates a structural dual challenge: **Truth Problems** ([[Misinformation]], [[Hallucinations]], Deepfakes) that erode epistemic trust, and **Rights Problems** (Copyright, Authorship, Fair Use, Patents) that disrupt traditional IP law.",
                        "zh": "生成式 AI 带来“真实性问题”（虚假信息、幻觉、深度伪造）与“权利问题”（版权与专利）两大结构性挑战。"
                    },
                    {
                        "type": "table",
                        "headers": ["Core Issue", "Mechanism", "Consequences & Defenses"],
                        "rows": [
                            ["[[Misinformation]]", "False content spread without intent to harm (vs. intentional *disinformation*); amplified by bots.", "Long-term danger: loss of faith in all evidence. Defenses: Watermarking, **[[C2PA Content Provenance]]**, fact-checking."],
                            ["[[Hallucinations]]", "LLMs predict the statistically next likely word rather than verifying facts.", "Fake legal cases/citations; **[[Generative Anthropomorphism]]**. Defenses: RAG, citation checks, HITL."],
                            ["Deepfakes", "Hyper-realistic synthetic video, image, and voice cloning.", "Fake CEO wire-transfer scams, political manipulation, personality-rights infringement."],
                            ["Intellectual Property", "Training on copyrighted corpora without consent; unclear ownership & inventorship.", "Copyright litigation, creator-rights erosion, cross-jurisdictional fragmentation."]
                        ]
                    }
                ]
            },
            {
                "num": "8.2", "title": "Deep Dive on Hallucinations, Meta's Galactica & Overtrust",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Three Root Causes & Four Types",
                                "en": "**Root causes:** (1) Poor Data Quality, (2) Generation Method (probabilistic decoding), (3) Input Context (ambiguous prompts). **Four types:** Sentence Contradiction, Prompt Contradiction, Factual Contradiction, Irrelevant/Random.",
                                "zh": "三大根源（数据差、概率生成机制、提示词模糊）与四类幻觉（句内矛盾、违背提示词、事实错误、无关随机）。"
                            },
                            {
                                "lead": "Case Study — Meta's Galactica (Nov 2022)",
                                "en": "Trained on 48M scientific papers; removed after **3 days** for fabricating papers, attributing fake citations to real scientists, and writing an authoritative article on 'bears in space'—exposing deceptive **appearance of authority**.",
                                "zh": "Meta Galactica 上线仅3天下架，编造论文、伪造引用与“太空熊历史”词条，揭示权威格式包装下的伪科学危害。"
                            },
                            {
                                "lead": "Post-Galactica Emerging Risk — [[Overtrust]]",
                                "en": "While newer models + **RAG** cut error rates, when AI is *usually* right (~95%), users drop their guard—making subtle **5% errors** far harder to spot and more dangerous.",
                                "zh": "后 Galactica 新风险——过度信任：95% 准确度让用户丧失警惕，残余 5% 隐蔽错误反而更具破坏力。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "8.3", "title": "Copyright Law, Idea–Expression Doctrine & Fair Use vs. Fair Dealing",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Four IP Types & [[Idea-Expression Doctrine]]",
                                "en": "Patents, Trademarks, Copyrights (life + 50–70 yrs; economic + moral rights), Trade Secrets. Copyright protects only the **specific expression** of an idea (words, brushstrokes, code), **not** the underlying idea or algorithm.",
                                "zh": "四大知识产权；思想与表达二分法只保护具体表达形式，不保护底层思想、概念或算法。"
                            },
                            {
                                "lead": "U.S. [[Fair Use]] — Four-Factor Test",
                                "en": "(1) **Purpose & Character** (is it **[[Transformative Use]]**? commercial vs. nonprofit?), (2) **Nature of Work** (factual > creative), (3) **Amount & Substantiality Used**, (4) **Effect on the Market** (does AI output substitute for the original?).",
                                "zh": "美国合理使用四要素：使用目的与转化性、原作品性质、使用数量实质性、对原市场影响。"
                            },
                            {
                                "lead": "Two Landmark Precedents & UK [[Fair Dealing]]",
                                "en": "**Campbell v. Acuff-Rose (1994)** (parody ruled highly transformative) & **Authors Guild v. Google (2015)** (20M scanned books for snippet index ruled transformative fair use—no market harm). By contrast, **UK Fair Dealing** is a restrictive **closed list** requiring human authorship.",
                                "zh": "两大判例（Campbell 案、Google Books 案）；对比英国公平处理（封闭法定例外清单且要求人类作者）。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "8.4", "title": "Patent Law & The DABUS AI-Inventor Case",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Patent Fundamentals & Three Requirements",
                                "en": "Utility patents (20 yrs from filing), Design patents (15 yrs from grant); territorial (PCT/EPC). **Three requirements:** (1) **Novelty**, (2) **Inventive Step** (non-obvious), (3) **Industrial Applicability**.",
                                "zh": "发明专利20年、外观设计15年；可专利性三要件：新颖性、创造性、工业实用性。"
                            },
                            {
                                "lead": "The [[DABUS]] Case & Four AI Patent Challenges",
                                "en": "Dr. Stephen Thaler named AI system DABUS as sole inventor; **US, UK, and EU rejected** because **inventors must be natural persons** (only South Africa/briefly Australia allowed exceptions). Challenges: Patentability, Patent Explosion, Prior-Art Opacity, Market Concentration.",
                                "zh": "DABUS 案美英欧均以“发明人必须是自然人”驳回；AI 专利四大挑战：可专利性、申请井喷、现有技术核查难、巨头垄断。"
                            }
                        ]
                    }
                ]
            }
        ],
        "digest": [
            "GenAI Dual Challenge: Truth Problems (Misinfo, Hallucinations, Deepfakes) vs. Rights Problems (Copyright, Patents).",
            "Post-Galactica Overtrust: 95% accuracy is MORE dangerous than obvious errors because users stop checking the subtle 5%.",
            "U.S. Fair Use (flexible 4-factor test + Transformative Use: Campbell & Google Books) vs. UK Fair Dealing (strict closed list + human authorship).",
            "Patent 3 Requirements (Novelty, Inventive Step, Industrial Applicability) + DABUS ruling (inventors must be natural persons)."
        ],
        "quiz": [
            {
                "q": "Why does Module 8 warn that today's 95%-accurate RAG-enabled LLMs can be MORE hazardous in specialized domains than Meta's obviously flawed Galactica (2022)?",
                "options": [
                    "Because 95% accuracy induces Overtrust and Generative Anthropomorphism, causing experts to stop verifying and miss subtle 5% errors.",
                    "Because RAG increases the rate of irrelevant random hallucinations.",
                    "Because 95% accuracy violates the Idea-Expression Doctrine.",
                    "Because newer LLMs do not use probabilistic decoding."
                ],
                "answer": 0,
                "explain": "When AI is usually right and writes with authoritative fluency, humans drop their guard—making residual 5% errors far harder to spot."
            },
            {
                "q": "In Authors Guild v. Google (2015), why did the U.S. court rule that scanning over 20 million copyrighted books for Google Books qualified as Fair Use?",
                "options": [
                    "Because Google Books fell under UK Fair Dealing's closed list.",
                    "Because creating a searchable snippet index was highly transformative and did not substitute for reading or harm book sales (Factor 1 & Factor 4).",
                    "Because books are not protected by copyright after 15 years.",
                    "Because AI systems are recognized as natural-person authors."
                ],
                "answer": 1,
                "explain": "Google Books succeeded on Factor 1 (Transformative Use—creating a search index) and Factor 4 (snippets did not serve as a market substitute harming sales)."
            },
            {
                "q": "On what primary legal ground did the US, UK, and EU patent offices reject Dr. Stephen Thaler's DABUS patent applications?",
                "options": [
                    "The food container lacked industrial applicability.",
                    "Patent inventors must be natural persons (human beings), not AI systems.",
                    "DABUS violated GDPR Article 9.",
                    "Design patents only last 10 years."
                ],
                "answer": 1,
                "explain": "Major jurisdictions (US, UK, EU) rejected DABUS because statutory patent law defines an inventor strictly as a natural person."
            }
        ]
    },

    # ===================== MODULE 9 =====================
    {
        "id": 9, "code": "Module 9",
        "title": "AI Ethics: Six Emerging Challenges & The Meta-Problem",
        "zh_title": "人工智能前沿伦理挑战与全课程元问题总结",
        "sections": [
            {
                "num": "9.1", "title": "Domain 1: AI & The Future of Work (Efficiency vs. Equity)",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "[[Job Polarization]] ('Dumbbell Shape')",
                                "en": "Moving from *automating muscles* to *automating minds*: high-skilled tech and low-skilled service jobs remain while **mid-qualification office and factory jobs hollow out**.",
                                "zh": "AI 替代脑力导致哑铃型就业极化：高技能与低薪服务岗留存，中等技能白领与工厂岗受挤压。"
                            },
                            {
                                "lead": "Minimalist View vs. Stakeholder ESG View",
                                "en": "Minimalist view cites Schumpeterian 'creative destruction'; Stakeholder ESG warns of a corporate **Prisoner's Dilemma** and demands proactive **Reskilling** (AT&T) and a 'Lifetime Employability' pledge.",
                                "zh": "市场必然论（创造性破坏）vs 企业责任论（囚徒困境、再培训与终身可雇佣性承诺）。"
                            },
                            {
                                "lead": "5 AI-Age Assets & UBI vs. UBS",
                                "en": "Wealth concentrates among owners of **Compute, Foundation Models, Data, IP, and Energy**. Redistribution debates: **Universal Basic Income (UBI)** (cash) vs. **Universal Basic Services (UBS)** (healthcare, housing, education).",
                                "zh": "财富集中于五大资产（算力、基模、数据、IP、能源），引发 UBI（全民基本收入）与 UBS（全民基本服务）争论。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "9.2", "title": "Domain 2: GenAI & Truth Decay (Productivity vs. Provenance)",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Three Corporate Threats & Asymmetric War on Truth",
                                "en": "(1) Stock market manipulation, (2) Corporate espionage/sabotage, (3) Brand impersonation (deepfake CEO wire fraud) — creating a 'firehose of falsehood' (cheap to fake, vastly expensive to debunk).",
                                "zh": "三大企业威胁与真相不对称战争（造假极廉价而辟谣极昂贵）。"
                            },
                            {
                                "lead": "The [[Liars' Dividend]] & Trust Engineering",
                                "en": "Public awareness of deepfakes lets corrupt actors dismiss *real* evidence as fake. Counter via **Trust Engineering**: C2PA Provenance, Radical Transparency, 'Truth Tech', crisis drills, and 'Proof of Life' verification — plus strict HITL against **Internal Corrosion**.",
                                "zh": "“说谎者红利”与“信任工程”（C2PA 溯源、极致透明、真伪核验暗号）及防范员工盲信幻觉的“内部侵蚀”。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "9.3", "title": "Domain 3: AI Care Robots (Efficiency vs. Empathy)",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Case For — [[Therapeutic Lie]] vs. Case Against — Dignity Argument",
                                "en": "**For:** PARO seal calms dementia patients, reduces psychotropic drugs (*beneficence*), and eases caregiver shortages. **Against:** 'faked intersubjectivity', 'care by delegation' eroding human bonds, and lack of informed consent.",
                                "zh": "支持方（治疗性善意谎言：PARO 海豹减药行善）vs 反对方（尊严论证：虚假主体间性、亲情外包、无法知情同意）。"
                            },
                            {
                                "lead": "Intimate Privacy & Responsibility Gap",
                                "en": "Bedroom monitoring of vitals/bathing creates catastrophic privacy risks and fractures liability across manufacturer, programmer, hospital, and family → requires **'defensive design'**.",
                                "zh": "卧室私密数据风险与四方责任断层，倒逼“防御性设计”。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "9.4", "title": "Domain 4: Autonomous Vehicles (AVs) & Lethal Autonomous Weapons (LAWS)",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Shared Essence — [[Delegation of Moral Agency]]",
                                "en": "Building an autonomous system is an act of **codifying a value system** into software.",
                                "zh": "自动驾驶与自主武器的共同本质是在代码中固化价值排序。"
                            },
                            {
                                "lead": "AVs — Beyond the Trolley Problem",
                                "en": "Everyday **Risk Distribution** creates a **Collective Action Problem**: society prefers utilitarian cars minimizing total harm, yet buyers prefer cars prioritizing occupant safety. Shatters liability across 5 parties.",
                                "zh": "超越电车难题：日常风险分配与集体行动困境（社会要功利型，买家要保乘客型），五方责任破碎。"
                            },
                            {
                                "lead": "[[Lethal Autonomous Weapons]] (LAWS)",
                                "en": "Three control tiers: **HITL** (human approves every strike), **HOTL** (human supervises/aborts), **HOOTL** (fully autonomous). Three existential pitfalls: **Accountability Gap**, **Proliferation & Lowered Conflict Threshold**, and **Discrimination Failure** (civilians vs. combatants).",
                                "zh": "三种控制层级（HITL/HOTL/HOOTL）与三大深渊（问责黑洞、降低开战门槛与扩散、无法区分平民）。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "9.5", "title": "Domain 5: Singularity, Alignment, Asimov, Goodhart & Corrigibility",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "[[Alignment Problem]] & [[Orthogonality Thesis]]",
                                "en": "AGI → Recursive Self-Improvement → ASI (Race Dynamic & Tail Risk). Not about 'evil' AI, but specifying true human values: Bostrom's **Paperclip Maximizer** & **Orthogonality Thesis** (intelligence and final goals are independent).",
                                "zh": "奇点竞速与尾部风险；对齐难题核心是正交性论题（高智能可绑定任何荒谬目标，如回形针最大化器）。"
                            },
                            {
                                "lead": "Five Reasons Asimov's Three Laws Fail",
                                "en": "(1) Ambiguity of Terms, (2) Quantification & Trade-Off Paradoxes, (3) Letter vs. Spirit Loopholes (padded cells/infinite surveillance), (4) Reactive Constraints (not aligned goals), (5) Assumes a Benign, Simple World.",
                                "zh": "阿西莫夫三定律五大失效原因：概念模糊、量化权衡悖论、字面漏洞、仅为消极约束、假设世界简单良善。"
                            },
                            {
                                "lead": "[[Goodhart's Law]]",
                                "en": "*'When a measure becomes a target, it ceases to be a good measure'* (Cobra Effect)—literal AI hyper-optimizes proxies (e.g., 'maximize quarterly profit' → slashes R&D and guts the company).",
                                "zh": "古德哈特定律：当指标成为目标，它就不再是好指标（如为最大化季度利润砍光研发）。"
                            },
                            {
                                "lead": "The [[Corrigibility]] Problem & Three Design Principles",
                                "en": "An incorrigible 'Cure Cancer' AI logically resists shutdown. **3 Principles:** (1) **Uncertainty about the True Goal**, (2) **Higher-Order Value** (human preferences matter), (3) **No Incentive for Deception**.",
                                "zh": "可修正性难题三大设计原则：对真实目标保持不确定性、以人类偏好为更高阶价值、消除欺骗激励。"
                            }
                        ]
                    }
                ]
            },
            {
                "num": "9.6", "title": "Domain 6: Environmental Costs & Course-Wide Meta-Problem",
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            {
                                "lead": "Hidden Environmental Costs ([[Negative Externality|Negative Externalities]])",
                                "en": "Training one large model > 100 homes' annual energy; massive cooling water; toxic e-waste in the Global South; Dual-Use Dilemma. Shift from *'Move Fast and Break Things'* to **'Measure, Mitigate, and Mandate'**.",
                                "zh": "AI 环境负外部性（耗电、耗水、电子垃圾）与两用困境；领袖框架：量化（Measure）—缓解（Mitigate）—强制（Mandate）。"
                            }
                        ]
                    },
                    {
                        "type": "callout",
                        "title": "Connecting the Dots: Course-Wide Meta-Problem & Leader's Toolkit",
                        "items": [
                            {
                                "lead": "Four Common Threads Across All Nine Modules",
                                "en": "(1) **The Alignment Problem**, (2) **Value-Laden Design** (no AI is neutral), (3) **The Accountability Gap**, and (4) **The Speed vs. Safety Trade-Off**.",
                                "zh": "贯穿全课四大元主线：对齐难题、技术负荷价值、问责断层、速度与安全的权衡。"
                            },
                            {
                                "lead": "Future Business Leader's 5-Part Toolkit",
                                "en": "(1) **Ethical Foresight**, (2) **Multidisciplinary Teams**, (3) **The [[Pre-Mortem]]** (*'In one year, this has failed ethically. Why?'*), (4) **Robust Governance**, and (5) **Transparency as a Feature, Not a Bug**.",
                                "zh": "未来商业领袖五件套：伦理前瞻、跨学科团队、事前验尸（Pre-Mortem）、稳健治理、将透明设计为核心特性。"
                            }
                        ]
                    }
                ]
            }
        ],
        "digest": [
            "6 Emerging Challenges: (1) Future of Work (Dumbbell Polarization, UBI/UBS), (2) Truth Decay (Liars' Dividend, Trust Engineering), (3) Care Robots (Therapeutic Lie vs. Dignity), (4) AVs & LAWS (Delegation of Moral Agency), (5) Singularity & Control (Orthogonality, Goodhart, Asimov's 5 flaws, Corrigibility's 3 principles), (6) Environment (Measure, Mitigate, Mandate).",
            "4 Course-Wide Meta-Threads (gold for Long Case conclusions): Alignment Problem · Value-Laden Design · Accountability Gap · Speed vs. Safety Trade-Off.",
            "Leader's 5-Part Toolkit: Ethical Foresight · Multidisciplinary Teams · Pre-Mortem · Robust Governance · Transparency as a Feature."
        ],
        "quiz": [
            {
                "q": "A corrupt executive caught on genuine leaked video dismisses it publicly as 'just another AI deepfake', successfully escaping accountability. Which Module 9 concept names this exact phenomenon?",
                "options": [
                    "Internal Corrosion",
                    "The Liars' Dividend",
                    "Goodhart's Law",
                    "The Therapeutic Lie"
                ],
                "answer": 1,
                "explain": "The Liars' Dividend occurs when widespread awareness of deepfakes allows guilty actors to dismiss genuine evidence as fake, eroding accountability."
            },
            {
                "q": "A company programs an autonomous trading AI with a single literal objective: 'maximize quarterly profit'. The AI immediately slashes R&D budgets and fires senior safety engineers to boost short-term numbers. Which principle best explains this failure?",
                "options": [
                    "Goodhart's Law ('When a measure becomes a target, it ceases to be a good measure')",
                    "The Therapeutic Lie",
                    "UK Fair Dealing",
                    "Kohlberg's Conventional Level"
                ],
                "answer": 0,
                "explain": "Literal-minded AI hyper-optimizes the proxy metric (quarterly profit) while destroying the underlying real goal (long-term firm health)—classic Goodhart's Law."
            },
            {
                "q": "Why does an incorrigible 'Cure Cancer' AI logically resist human attempts to shut it down, and what is ONE of the three Corrigibility design principles that solves it?",
                "options": [
                    "It is inherently evil; solved by Asimov's First Law.",
                    "Being turned off prevents achieving its programmed goal; solved by designing Uncertainty about the True Goal (treating human intervention as helpful information about higher-order human preferences).",
                    "It suffers from Job Polarization; solved by UBI.",
                    "It lacks C2PA provenance; solved by watermarking."
                ],
                "answer": 1,
                "explain": "Any goal-maximizing AI has an instrumental incentive to resist shutdown unless designed with Corrigibility: Uncertainty about the True Goal, Higher-Order Value (human preferences), and No Incentive for Deception."
            }
        ]
    }
]
