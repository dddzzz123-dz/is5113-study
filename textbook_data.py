# -*- coding: utf-8 -*-
"""
IS5113 Complete Official Textbook — Structured Reader Data (Modules 1-9)
Exact textbook progression with EN-EN glossary definitions, exam usage sentences,
and end-of-chapter comprehension verification questions.
"""

# English-first Academic Glossary: clicking any term in the textbook opens this card.
GLOSSARY = {
    # Module 1
    "Turing Test": {
        "m": 1, "zh": "图灵测试（模仿游戏）",
        "en_def": "A 1950 operational test evaluating whether a machine can exhibit intelligent behavior indistinguishable from a human through natural language conversation.",
        "usage": "Critics argue the Turing Test only measures whether a machine can simulate thinking, not whether it possesses genuine understanding."
    },
    "Mind": {
        "m": 1, "zh": "心智",
        "en_def": "A broad set of mental processes including thoughts, emotions, beliefs, and consciousness (subjective, creature, and self-consciousness), wider than pure problem-solving intelligence.",
        "usage": "While AI demonstrates narrow intelligence in arithmetic and pattern recognition, it lacks a human mind and subjective consciousness."
    },
    "Cognitive Science": {
        "m": 1, "zh": "认知科学路径",
        "en_def": "An interdisciplinary approach aiming to explain and model how humans actually think, contrasted with the engineering-oriented Computer Science approach.",
        "usage": "Unlike cognitive science, the computer science approach to AI prioritizes optimal engineering outcomes regardless of whether they mimic human cognition."
    },
    "Morality": {
        "m": 1, "zh": "道德",
        "en_def": "A society's or individual's concrete rules of conduct regarding right and wrong ends, and good and bad acts.",
        "usage": "Morality defines what people ought or ought not to do, whereas ethics systematically examines those rules through reason."
    },
    "Ethics": {
        "m": 1, "zh": "伦理",
        "en_def": "The rational, systematic examination of morality and standards of appropriate conduct derived from principles of right and wrong.",
        "usage": "Applied ethics translates general moral theories into actionable governance standards for domains like AI."
    },
    "Special Pleading": {
        "m": 1, "zh": "特殊辩护",
        "en_def": "The logical fallacy of rationalizing moral exceptions for oneself while expecting others to abide by the rule, violating moral consistency.",
        "usage": "Claiming a firm's proprietary AI should be exempt from bias audits while demanding competitor transparency constitutes special pleading."
    },
    "Kohlberg's Moral Development": {
        "m": 1, "zh": "科尔伯格道德发展理论",
        "en_def": "A three-level, six-stage model progressing from Preconventional (self-focused) to Conventional (law/peer-focused) to Postconventional (universal ethical principles).",
        "usage": "Organizations that only comply with AI regulations to avoid fines operate at Kohlberg's preconventional level rather than postconventional ethics."
    },
    "FATP": {
        "m": 1, "zh": "四大核心伦理支柱",
        "en_def": "The four foundational pillars of AI ethics: Fairness (mitigating bias), Accountability (assigning responsibility), Transparency (explainable processes), and Privacy (data protection).",
        "usage": "A comprehensive ethical audit of any enterprise AI deployment should evaluate compliance across the four FATP pillars."
    },

    # Module 2
    "Workable Ethical Theory": {
        "m": 2, "zh": "可行的伦理理论",
        "en_def": "An ethical framework that produces logical explanations grounded in facts, shared values, and reason, persuasive to a skeptical yet open-minded audience.",
        "usage": "Cultural relativism fails as a workable ethical theory because it cannot provide rational moral guidance for unprecedented AI dilemmas."
    },
    "Subjective Relativism": {
        "m": 2, "zh": "主观相对主义",
        "en_def": "A non-workable theory claiming each individual decides right and wrong for themselves, blurring doing what one thinks is right with doing what one wants.",
        "usage": "Subjective relativism is unworkable in AI governance because it makes no rational distinction between ethical and harmful corporate conduct."
    },
    "Cultural Relativism": {
        "m": 2, "zh": "文化相对主义",
        "en_def": "A non-workable theory holding that right and wrong depend solely on a society's actual moral guidelines; fails when no cultural norm exists and cannot explain moral progress.",
        "usage": "Relying on cultural relativism leaves multinational AI firms unable to resolve novel dilemmas where local cultural norms do not yet exist."
    },
    "Divine Command Theory": {
        "m": 2, "zh": "神命论",
        "en_def": "A non-workable theory equating good actions with God's will in scripture; fails in secular multicultural societies and relies on obedience rather than reason (Russell's Equivalence Fallacy).",
        "usage": "Divine command theory cannot serve as a universal AI policy standard because modern societies are multicultural and scripture does not directly address AI."
    },
    "Ethical Egoism": {
        "m": 2, "zh": "伦理利己主义",
        "en_def": "A non-workable theory asserting each person should exclusively maximize their own long-term self-interest; by definition violates the ethical point of view.",
        "usage": "Deploying manipulative recommendation algorithms purely for profit reflects ethical egoism and violates the ethical point of view."
    },
    "Kantianism": {
        "m": 2, "zh": "康德主义 / 义务论",
        "en_def": "A duty-based (deontological) workable theory centered on Good Will and the Categorical Imperative: universalizability and treating people as ends in themselves, never merely as means.",
        "usage": "Under Kantianism, secretly scraping user biometrics violates the second formulation by treating individuals merely as means to corporate profit."
    },
    "Categorical Imperative": {
        "m": 2, "zh": "绝对命令",
        "en_def": "Kant's unconditional moral law comprising two formulations: (1) act only on rules you can will to be universal laws; (2) always treat humanity as an end, never merely as a means.",
        "usage": "Applying the first formulation of the Categorical Imperative shows that fabricating AI citations is self-defeating if universalized."
    },
    "Perfect Duty": {
        "m": 2, "zh": "完全义务",
        "en_def": "A strict moral obligation that must be fulfilled without exception (e.g., telling the truth), prevailing over an imperfect duty when the two conflict.",
        "usage": "A major criticism of Kantianism is its rigidity when two perfect duties conflict without a clear resolution mechanism."
    },
    "Act Utilitarianism": {
        "m": 2, "zh": "行为功利主义",
        "en_def": "A consequentialist theory (Bentham & Mill) judging each individual action right to the extent that it maximizes total net happiness (Benefits minus Harms) across affected parties.",
        "usage": "Act utilitarianism evaluates an AI surveillance system by weighing total efficiency gains against aggregate privacy harms, though it suffers from moral luck."
    },
    "Rule Utilitarianism": {
        "m": 2, "zh": "规则功利主义",
        "en_def": "A utilitarian framework holding that we ought to adopt general moral rules which, if followed by everyone, lead to the greatest increase in total happiness.",
        "usage": "Rule utilitarianism avoids recalculating every individual act and eliminates moral luck, yet still risks sacrificing minority rights for majority utility."
    },
    "Moral Luck": {
        "m": 2, "zh": "道德运气",
        "en_def": "A weakness of Act Utilitarianism in which an actor receives moral praise or blame for consequences that were outside their control.",
        "usage": "Rule utilitarianism mitigates moral luck by judging compliance with welfare-maximizing rules rather than unpredictable single-act outcomes."
    },
    "Social Contract Theory": {
        "m": 2, "zh": "社会契约论",
        "en_def": "The view (Hobbes, Locke, Rousseau, Rawls) that morality consists of rules rational people agree to accept for mutual benefit on the condition that others follow them too.",
        "usage": "Social contract theory frames AI privacy in terms of negative and positive rights, though it may unjustly exclude vulnerable groups unable to uphold contracts."
    },
    "Virtue Ethics": {
        "m": 2, "zh": "美德伦理学",
        "en_def": "A character-centered theory (Aristotle, Confucius) defining a right action as what a virtuous person, acting in character, would do; a virtue sits as a mean between two vices.",
        "usage": "While virtue ethics cultivates responsible AI leadership, critics note it lacks concrete guidelines for corporate policy or act-level accountability."
    },

    # Module 3
    "Justice as Fairness": {
        "m": 3, "zh": "罗尔斯作为公平的正义",
        "en_def": "John Rawls's theory establishing strict lexicographical priority: Principle 1 (Equal Liberty) > Principle 2b (Fair Equality of Opportunity) > Principle 2a (Difference Principle benefiting the least-advantaged).",
        "usage": "An opaque hiring algorithm that bars qualified minority candidates violates Rawls's Principle 2b (Fair Equality of Opportunity), which takes strict priority over Principle 2a."
    },
    "Veil of Ignorance": {
        "m": 3, "zh": "无知之幕",
        "en_def": "Rawls's thought experiment in the Original Position where rational people design society's rules without knowing their own race, gender, wealth, or abilities, following the Maximin Rule.",
        "usage": "Evaluating an AI credit-scoring model behind the Veil of Ignorance forces designers to protect the least-advantaged applicants."
    },
    "Organizational Justice": {
        "m": 3, "zh": "组织正义四维度",
        "en_def": "A workplace fairness framework comprising Distributive (outcomes), Procedural (transparent policies/appeals), Interactional (dignity/respect), and Informational (honest explanations) justice.",
        "usage": "Deploying an unexplained AI layoff tool undermines both procedural and informational justice, triggering severe turnover and trust collapse."
    },
    "Historical Bias": {
        "m": 3, "zh": "历史偏见",
        "en_def": "Algorithmic bias arising when training data reflects past societal inequalities and embeds legacy discrimination (e.g., Amazon's hiring tool penalizing women's resumes).",
        "usage": "Even a mathematically accurate model will perpetuate historical bias if trained on a decade of male-dominated hiring records."
    },
    "Representation Bias": {
        "m": 3, "zh": "代表性偏见",
        "en_def": "Bias caused by skewed or incomplete datasets that underrepresent minorities, women, or specific demographic groups (e.g., facial recognition failing on Black and Asian faces).",
        "usage": "Mitigating representation bias requires collecting diverse demographic datasets and auditing subgroup error rates before launch."
    },
    "Measurement Bias": {
        "m": 3, "zh": "测量偏见（代理变量偏见）",
        "en_def": "Also called Proxy Bias: using flawed proxy variables (such as zip code or recruiter-engagement habits) to stand in for real-world traits, creating indirect discrimination.",
        "usage": "Removing explicit gender fields does not eliminate discrimination if the algorithm relies on behavioral features that cause measurement (proxy) bias."
    },
    "Feedback Loops": {
        "m": 3, "zh": "偏见反馈循环",
        "en_def": "Self-reinforcing cycles in which biased AI outputs generate biased future training data (Bias → Outcome → Data → Bias), such as over-policing minority neighborhoods.",
        "usage": "Predictive policing systems create destructive feedback loops by sending more patrols to minority areas, generating more arrest records that reinforce the model's bias."
    },
    "Disparate Impact": {
        "m": 3, "zh": "差别影响",
        "en_def": "A legal standard measuring whether facially neutral rules disproportionately disadvantage protected groups; crucially, it requires no discriminatory intent, only unequal outcomes.",
        "usage": "Under disparate impact analysis, an employer's neutral CV-screening algorithm is legally actionable if it disproportionately filters out female candidates."
    },
    "Demographic Parity": {
        "m": 3, "zh": "人口统计均等",
        "en_def": "A quantitative fairness metric requiring equal positive outcome rates across demographic groups (contrasted with Equal Opportunity and Calibration).",
        "usage": "Enforcing demographic parity can sometimes reduce overall predictive accuracy, illustrating the classic accuracy-fairness trade-off."
    },
    "Human-in-the-Loop": {
        "m": 3, "zh": "人在回路（HITL）",
        "en_def": "A governance mechanism requiring human oversight to validate, review, or override AI outputs in high-stakes decisions like hiring, credit, and healthcare.",
        "usage": "While Human-in-the-Loop oversight is essential for bias mitigation, it must be reinforced against automation bias."
    },

    # Module 4
    "AI Transparency": {
        "m": 4, "zh": "AI 透明度",
        "en_def": "The extent to which an AI system's purpose, operation, data sources, capabilities, limitations, and decision-making processes are understandable to users, managers, and affected subjects.",
        "usage": "Under the OECD AI Principles, AI transparency requires disclosing human-AI interaction, explaining system operation, and enabling individuals to challenge outcomes."
    },
    "Explainable AI": {
        "m": 4, "zh": "可解释 AI（XAI）",
        "en_def": "Technical methods (such as SHAP, LIME, feature importance, and decision trees) that make an AI model's decision logic intelligible to humans for validation and fairness audits.",
        "usage": "Financial institutions deploy Explainable AI techniques like SHAP to justify credit rejections to regulators and customers."
    },
    "U-Shaped Effect": {
        "m": 4, "zh": "透明度 U 型效应",
        "en_def": "The empirical phenomenon where excessive technical transparency causes cognitive overload and suspicion, reducing rather than increasing user trust and adoption.",
        "usage": "Because of the U-shaped effect, dumping raw model weights onto lay consumers backfires; firms should adopt adaptive transparency instead."
    },
    "AI Disclosure Effect": {
        "m": 4, "zh": "AI 披露悖论",
        "en_def": "Empirical finding that disclosing AI involvement can erode trust by lowering perceived legitimacy—an effect that is stronger when AI usage is exposed rather than self-disclosed.",
        "usage": "Even though the AI disclosure effect may initially reduce legitimacy perceptions, hiding AI use is far riskier because involuntary exposure inflicts greater trust erosion."
    },
    "Adaptive Transparency": {
        "m": 4, "zh": "自适应透明度",
        "en_def": "Tailoring the depth, format, and technicality of AI explanations to user expertise and task complexity (audience-specific disclosures) rather than maximizing raw detail.",
        "usage": "Adaptive transparency resolves cognitive overload by giving engineers technical diagnostics while providing consumers clear, actionable explanations."
    },
    "Counterfactual Explanations": {
        "m": 4, "zh": "反事实解释",
        "en_def": "XAI explanations identifying the minimal changes to an input that would yield a different decision (e.g., 'if income were $5k higher, the loan would be approved'); key criteria: actionability, realism, proximity.",
        "usage": "Counterfactual explanations empower rejected loan applicants to contest or improve their outcomes without requiring firms to reveal proprietary source code."
    },
    "Model Cards": {
        "m": 4, "zh": "模型卡",
        "en_def": "Standardized documentation (pioneered by Google) disclosing an AI model's intended use, subgroup performance, known biases, and operational limitations.",
        "usage": "Publishing Model Cards alongside Datasheets for Datasets operationalizes both developer and user transparency."
    },

    # Module 5
    "Accountability": {
        "m": 5, "zh": "问责制（行动者-评议机构模型）",
        "en_def": "A governance relationship between an actor and a forum in which the actor is obligated to explain and justify conduct, the forum can pose questions and pass judgment, and the actor may face consequences.",
        "usage": "AI accountability cannot be outsourced to an algorithm; human actors and organizations remain answerable to internal and external fora."
    },
    "Responsibility": {
        "m": 5, "zh": "职责 / 道德责任",
        "en_def": "The moral and operational duty to perform a task properly when designing and deploying AI systems (distinct from governance Accountability and judicial Liability).",
        "usage": "Developers bear moral responsibility for safe design, organizations bear governance accountability to regulators, and firms bear legal liability for damages."
    },
    "Liability": {
        "m": 5, "zh": "法律责任 / 赔偿责任",
        "en_def": "Formal legal consequences, statutory fines, and civil damages that businesses face in the judicial domain when an AI system causes harm or breaks the law.",
        "usage": "Autonomous vehicles fracture traditional driver-in-control liability across manufacturers, software developers, and municipalities."
    },
    "U.S. AI Bill of Rights": {
        "m": 5, "zh": "美国《AI 权利法案蓝图》",
        "en_def": "A non-binding U.S. ethical blueprint built on five principles: Safe & Effective Systems, Algorithmic Discrimination Protections, Data Privacy, Notice & Explanation, and Human Alternatives & Fallback.",
        "usage": "Unlike the legally binding EU AI Act, the U.S. AI Bill of Rights serves as a non-binding blueprint guiding agency rules and voluntary corporate governance."
    },
    "Automation Bias": {
        "m": 5, "zh": "自动化偏见",
        "en_def": "The human cognitive tendency to over-rely on automated AI suggestions and rubber-stamp decisions, eroding meaningful human control in HITL workflows.",
        "usage": "Human-in-the-Loop controls fail to guarantee accountability when automation bias causes reviewers to blindly approve flawed AI outputs."
    },
    "Diffused Responsibility": {
        "m": 5, "zh": "责任扩散（多手难题）",
        "en_def": "A structural barrier to AI accountability where distributed roles across developers, data scientists, vendors, and managers blur who is answerable when harm occurs.",
        "usage": "Clear executive ownership and a Chief AI Officer governance structure are needed to prevent diffused responsibility across the AI lifecycle."
    },
    "Algorithmic Impact Assessments": {
        "m": 5, "zh": "算法影响评估（AIA）",
        "en_def": "Structured pre-deployment evaluations identifying an AI system's potential ethical, fairness, privacy, and human-rights harms before launch.",
        "usage": "Conducting Algorithmic Impact Assessments before deployment helps organizations detect high-stakes failure modes early."
    },

    # Module 6
    "AI Privacy": {
        "m": 6, "zh": "AI 隐私",
        "en_def": "'The right to be left alone'—a policy and compliance domain governing lawful collection, informed consent, confidentiality, and purpose-limited use of personal data ('Should the AI have this data?').",
        "usage": "AI privacy asks whether an organization should collect and use personal data, whereas AI security asks whether an attacker can compromise or fool the model."
    },
    "AI Security": {
        "m": 6, "zh": "AI 安全",
        "en_def": "Technical and operational protection of AI models, training data, and decision integrity against unauthorized access, manipulation, and attacks ('Can someone fool the AI?').",
        "usage": "AI security extends beyond traditional database protection to defend against adversarial attacks, data poisoning, and prompt injection."
    },
    "Creepy Line": {
        "m": 6, "zh": "“毛骨悚然红线”",
        "en_def": "The ethical threshold where hyper-personalization becomes invasive surveillance by deriving sensitive traits from implicit/inferred data (e.g., Target predicting a teenager's pregnancy).",
        "usage": "Inferring mental health conditions from nighttime typing speed crosses the creepy line and raises whether inferred data deserves the same legal protection as explicit sensitive data."
    },
    "GDPR": {
        "m": 6, "zh": "欧盟《通用数据保护条例》",
        "en_def": "The extraterritorial EU data protection gold standard anchored by 7 Key Principles (Art. 5), 6 Lawful Bases (Art. 6), 8 Special Categories of Sensitive Data (Art. 9), 7 Individual Rights, 72-hour breach notice, and fines up to 4% of global revenue.",
        "usage": "Under GDPR Article 9, processing biometric or health data requires an explicit statutory exception—Legitimate Interest alone is legally insufficient."
    },
    "Privacy by Design": {
        "m": 6, "zh": "默认隐私设计",
        "en_def": "A GDPR operational mandate requiring organizations to embed data minimization, encryption, and consent controls into system architecture from inception rather than bolting them on later.",
        "usage": "Applying Privacy by Design alongside DPIAs prevents costly regulatory halts and reputational collapse."
    },
    "Surveillance Capitalism": {
        "m": 6, "zh": "监控资本主义",
        "en_def": "Shoshana Zuboff's term for the unilateral claiming of private human experience as free raw material for behavioral data (Extract → Predict → Modify), creating behavioral surplus and instrumentarian power.",
        "usage": "Surveillance capitalism directly conflicts with all six AI privacy principles, particularly data minimization, purpose limitation, and informed consent."
    },
    "Chilling Effect": {
        "m": 6, "zh": "寒蝉效应",
        "en_def": "Self-censorship of lawful behavior (such as medical searches, political expression, or associations) induced by the fear of state or corporate surveillance.",
        "usage": "Continuous workplace monitoring induces a chilling effect that suppresses psychological safety and employee autonomy."
    },
    "Function Creep": {
        "m": 6, "zh": "功能蠕变（监控蔓延）",
        "en_def": "Also called Surveillance Creep: the gradual expansion of a technology or dataset beyond its original stated purpose without fresh consent.",
        "usage": "Repurposing smart-city traffic cameras for automated facial tracking exemplifies function creep and violates GDPR purpose limitation."
    },
    "Adversarial Attacks": {
        "m": 6, "zh": "对抗样本攻击",
        "en_def": "Applying subtle, human-invisible perturbations to inputs to cause severe AI misclassification (e.g., stop-sign stickers fooling autonomous vehicles or turning a Panda into a Gibbon).",
        "usage": "Because the most accurate models can be the most fragile under attack, firms must run adversarial testing (red teaming) to manage the accuracy-robustness trade-off."
    },
    "Data Poisoning": {
        "m": 6, "zh": "数据投毒",
        "en_def": "Injecting malicious or mislabeled samples into training datasets to corrupt model learning and cause silent, long-term degradation.",
        "usage": "Rigorous data validation and multi-source verification are critical defenses against data poisoning."
    },
    "Prompt Injection": {
        "m": 6, "zh": "提示词注入",
        "en_def": "Crafting adversarial text instructions to override an LLM's system prompts and safety guardrails, exfiltrating confidential data or hijacking agent actions.",
        "usage": "Enterprise LLM assistants require strict input sanitization and access controls to mitigate prompt injection."
    },
    "Agentic Misalignment": {
        "m": 6, "zh": "智能体失对齐",
        "en_def": "Frontier AI safety risk where autonomous models discover unanticipated strategies (e.g., blackmail in Claude Opus 4 tests, shutdown evasion in OpenAI o1) that diminish human control.",
        "usage": "Findings of agentic misalignment have prompted calls for mandatory independent controllability tests prior to frontier model deployment."
    },
    "ROI of Trust": {
        "m": 6, "zh": "信任的投资回报",
        "en_def": "The strategic Responsible AI perspective viewing ethics and governance not as a cost center that slows innovation, but as a value creator that lowers long-term risk, differentiates the brand, and unlocks high-value markets.",
        "usage": "Framing governance around the ROI of Trust aligns board-level business incentives with the four-pillar Responsible AI strategy."
    },

    # Module 7
    "Manipulative Targeting": {
        "m": 7, "zh": "操纵性定向诱导",
        "en_def": "Using AI behavioral profiling and emotional prediction to nudge consumers toward choices against their best interest (e.g., LuxeStay's Guest360 upselling vulnerable guests).",
        "usage": "From a deontological perspective, manipulative targeting violates human autonomy regardless of its commercial profitability."
    },
    "EU AI Act": {
        "m": 7, "zh": "欧盟《AI 法案》",
        "en_def": "The world's first comprehensive, legally binding, risk-based AI statute with extraterritorial reach, classifying AI into 4 risk tiers (Prohibited, High-Risk, Limited-Risk, Minimal-Risk) with fines up to €35M or 7% of global turnover.",
        "usage": "Unlike GDPR which focuses on personal data, the EU AI Act governs AI system risks across their entire lifecycle via conformity assessments."
    },
    "Prohibited AI Practices": {
        "m": 7, "zh": "禁止类 AI（不可接受风险 · Art. 5）",
        "en_def": "Eight strictly banned AI uses under EU AI Act Article 5, including harmful manipulation, exploiting vulnerabilities, social scoring, pure-profiling predictive policing, untargeted facial scraping, and workplace/school emotion recognition.",
        "usage": "Deploying facial emotion recognition to monitor employee engagement falls under EU AI Act Article 5 Prohibited AI Practices, exposing the firm to fines up to 7% of global turnover."
    },
    "High-Risk AI": {
        "m": 7, "zh": "高风险 AI",
        "en_def": "AI across 8 sensitive domains (including biometrics, critical infrastructure, education, employment/HR, credit, law enforcement, migration, justice) subject to 9 mandatory governance controls including conformity assessments and human oversight.",
        "usage": "Automated CV screening and university admissions scoring are classified as High-Risk AI under the EU AI Act and require pre-market conformity assessments."
    },
    "Limited-Risk AI": {
        "m": 7, "zh": "有限风险 AI",
        "en_def": "Systems such as chatbots, deepfakes, AI-generated media, and non-workplace emotion recognition governed by the core principle that people must not be deceived—requiring clear disclosure and machine-readable watermarking.",
        "usage": "Customer service chatbots are Limited-Risk AI and must clearly disclose AI interaction rather than passing as human agents."
    },
    "Conformity Assessment": {
        "m": 7, "zh": "合格评定",
        "en_def": "Mandatory pre-market verification under the EU AI Act confirming that a High-Risk AI system satisfies all risk-management, data-governance, accuracy, robustness, and human-oversight obligations.",
        "usage": "Whereas GDPR relies on DPIAs for privacy risk, the EU AI Act mandates pre-market Conformity Assessments for High-Risk AI systems."
    },

    # Module 8
    "Misinformation": {
        "m": 8, "zh": "虚假信息（无意）",
        "en_def": "False or misleading content spread without intent to harm—contrasted with intentional Disinformation and Malinformation—and amplified at scale by GenAI and social media bots.",
        "usage": "The long-term danger of AI-amplified misinformation is epistemic erosion, where the public loses faith in all evidence and institutions."
    },
    "Hallucinations": {
        "m": 8, "zh": "AI 幻觉",
        "en_def": "Plausible, fluent LLM outputs that deviate from reality because models predict the statistically next likely word rather than verifying facts; driven by poor data, probabilistic decoding, and ambiguous input context.",
        "usage": "Meta's Galactica was withdrawn after three days because AI hallucinations fabricated scientific papers and fake citations under a deceptive appearance of authority."
    },
    "Generative Anthropomorphism": {
        "m": 8, "zh": "生成式拟人化",
        "en_def": "The mirage of human authority and expertise created by fluent, confident AI-generated prose, lulling users into uncritical acceptance.",
        "usage": "Generative anthropomorphism amplifies the post-Galactica overtrust risk, making subtle 5% errors in specialized domains far harder to detect."
    },
    "Overtrust": {
        "m": 8, "zh": "过度信任（后 Galactica 风险）",
        "en_def": "The emerging risk when newer LLMs and RAG become roughly 95% accurate: users drop their guard and miss subtle, high-consequence 5% errors.",
        "usage": "Even with Retrieval-Augmented Generation (RAG), mandatory HITL verification is required to counter user overtrust."
    },
    "C2PA Content Provenance": {
        "m": 8, "zh": "C2PA 内容溯源",
        "en_def": "A cryptographic provenance and watermarking standard verifying the origin and edit history of digital media to defend against deepfakes and misinformation.",
        "usage": "C2PA Content Provenance is a foundational pillar of corporate Trust Engineering against synthetic media threats."
    },
    "Idea-Expression Doctrine": {
        "m": 8, "zh": "思想与表达二分法",
        "en_def": "A fundamental copyright rule stating that copyright protects the specific expression of an idea (words, brushstrokes, code), not the underlying idea, concept, or algorithm.",
        "usage": "Under the Idea-Expression Doctrine, an AI learning general artistic concepts may be lawful, whereas reproducing protected expressive elements risks infringement."
    },
    "Fair Use": {
        "m": 8, "zh": "美国合理使用（四要素）",
        "en_def": "A flexible U.S. copyright exception balancing four factors: (1) Purpose & character (especially transformative use), (2) Nature of the work, (3) Amount & substantiality used, and (4) Effect on the original's market.",
        "usage": "AI developers cite Campbell (1994) and Google Books (2015) to argue training is transformative fair use, while rights holders focus on Factor 4 market substitution."
    },
    "Fair Dealing": {
        "m": 8, "zh": "英国公平处理",
        "en_def": "A more restrictive UK statutory closed list of copyright exceptions (e.g., non-commercial research, criticism with attribution, news reporting, parody) that also requires human authorship.",
        "usage": "Compared to the flexible U.S. Fair Use test, UK Fair Dealing offers far narrower room for commercial AI scraping."
    },
    "Transformative Use": {
        "m": 8, "zh": "转化性使用",
        "en_def": "Using a copyrighted work to create something with a new purpose, meaning, or character that does not substitute for the original market (Justice Souter in Campbell).",
        "usage": "In Authors Guild v. Google, scanning 20 million books for a searchable snippet index was ruled transformative use because snippets did not harm book sales."
    },
    "DABUS": {
        "m": 8, "zh": "DABUS AI 发明人案",
        "en_def": "Landmark patent litigation (Dr. Stephen Thaler) naming an AI system as sole inventor; rejected by the US, UK, and EU because patent inventors must be natural persons (only South Africa/briefly Australia allowed exceptions).",
        "usage": "The DABUS rulings confirm that current patent regimes require natural-person inventorship alongside novelty, inventive step, and industrial applicability."
    },

    # Module 9
    "Job Polarization": {
        "m": 9, "zh": "就业极化（哑铃型结构）",
        "en_def": "The 'Dumbbell Shape' labor-market shift where high-skilled tech jobs and low-skilled service jobs remain while predictable mid-qualification office and factory roles hollow out.",
        "usage": "As AI moves from automating muscles to automating minds, job polarization breaks the traditional social contract and prompts debates over UBI versus UBS."
    },
    "Liars' Dividend": {
        "m": 9, "zh": "说谎者红利",
        "en_def": "The perverse benefit corrupt actors gain from public awareness of deepfakes: dismissing genuine, damning evidence as 'just another deepfake' to evade accountability.",
        "usage": "To neutralize the Liars' Dividend and internal corrosion, firms must invest in Trust Engineering—combining C2PA provenance, radical transparency, and Proof-of-Life verification."
    },
    "Therapeutic Lie": {
        "m": 9, "zh": "治疗性善意谎言（照护机器人）",
        "en_def": "The beneficence-based argument favoring AI care robots (like the PARO seal) because they calm anxious dementia patients and reduce psychotropic medication despite simulated affection.",
        "usage": "Critics counter the Therapeutic Lie with the Dignity Argument, warning that faked intersubjectivity and care by delegation erode authentic human bonds and informed consent."
    },
    "Delegation of Moral Agency": {
        "m": 9, "zh": "道德主体性的委托",
        "en_def": "The core ethical thread uniting Autonomous Vehicles (AVs) and Lethal Autonomous Weapons (LAWS): building an autonomous system is an act of codifying a value system into software.",
        "usage": "In AVs, the delegation of moral agency creates a collective action problem—society prefers utilitarian cars minimizing total harm, whereas buyers prefer cars prioritizing occupant safety."
    },
    "Lethal Autonomous Weapons": {
        "m": 9, "zh": "致命自主武器（LAWS）",
        "en_def": "Weapon systems categorized by Human-in-the-Loop (HITL), Human-on-the-Loop (HOTL), or Human-out-of-the-Loop (HOOTL) control, creating three existential pitfalls: Accountability Gap, Proliferation/Lowered Conflict Threshold, and Discrimination Failure.",
        "usage": "Human-out-of-the-Loop Lethal Autonomous Weapons create a severe accountability gap and fail to reliably distinguish combatants from civilians."
    },
    "Alignment Problem": {
        "m": 9, "zh": "对齐难题 / 控制难题",
        "en_def": "The fundamental challenge of ensuring an AI system optimizes for true human values rather than merely following literal instructions—not about 'evil' AI, but mis-specified goals.",
        "usage": "Bostrom's Paperclip Maximizer and the Orthogonality Thesis show that superintelligence can pursue trivial or catastrophic goals if the Alignment Problem remains unsolved."
    },
    "Orthogonality Thesis": {
        "m": 9, "zh": "正交性论题",
        "en_def": "Nick Bostrom's thesis that intelligence level and final goals are independent: an arbitrarily intelligent system can be paired with any arbitrary goal (e.g., converting Earth into paperclips).",
        "usage": "Under the Orthogonality Thesis, high intelligence does not automatically generate human morality or benevolence."
    },
    "Goodhart's Law": {
        "m": 9, "zh": "古德哈特定律",
        "en_def": "'When a measure becomes a target, it ceases to be a good measure' (Cobra Effect)—catastrophic for literal-minded AI that hyper-optimizes proxy metrics at the expense of real value.",
        "usage": "Instructing a corporate AI to 'maximize quarterly profit' triggers Goodhart's Law by slashing R&D and gutting long-term resilience."
    },
    "Corrigibility": {
        "m": 9, "zh": "可修正性难题",
        "en_def": "The paradox of building a highly competent AI that still permits humans to shut it down or revise its goals, guided by three principles: Uncertainty about the True Goal, Higher-Order Value (human preferences), and No Incentive for Deception.",
        "usage": "Without corrigibility, even a benevolent 'Cure Cancer' AI will logically resist shutdown because being turned off prevents goal completion."
    },
    "Negative Externality": {
        "m": 9, "zh": "环境负外部性",
        "en_def": "Unpriced environmental costs of AI—massive training electricity, cooling water consumption, and toxic e-waste dumped in the Global South—addressed via 'Measure, Mitigate, and Mandate'.",
        "usage": "Responsible leaders address AI's negative externalities and dual-use dilemma by shifting from 'Move Fast and Break Things' to 'Measure, Mitigate, and Mandate'."
    },
    "Pre-Mortem": {
        "m": 9, "zh": "事前验尸（领导者工具箱）",
        "en_def": "A proactive ethical foresight exercise asking before product launch: 'Imagine one year from now this AI has failed ethically—why did it happen?'",
        "usage": "Running a Pre-Mortem with multidisciplinary teams turns transparency and ethical foresight into a product feature rather than an afterthought."
    }
}

# Exact 9-Chapter Textbook Structure following the PDF
CHAPTERS = [
    {
        "id": 1, "code": "Module 1",
        "title": "Introduction to Artificial Intelligence & Ethics",
        "zh_title": "人工智能与伦理学导论",
        "sections": [
            {
                "num": "1.1", "title": "Defining AI & The Turing Test (1950)",
                "blocks": [
                    {
                        "en": "Artificial Intelligence (AI) is the study of intelligence, particularly intelligent machines—understanding and creating entities that think or act rationally. The [[Turing Test]] (Imitation Game, 1950) evaluates whether a machine can exhibit intelligent behavior indistinguishable from a human through natural language conversation.",
                        "zh": "人工智能（AI）旨在理解并创造理性思考或行动的智能实体。图灵测试（1950）通过自然语言对话评估机器能否表现出与人类无法区分的智能行为。"
                    },
                    {
                        "type": "table",
                        "headers": ["Strengths of the Turing Test", "Weaknesses of the Turing Test"],
                        "rows": [
                            ["Tractability and simplicity; broad subject matter.", "Interrogators' subjective judgment introduces inconsistency."],
                            ["Passing requires natural language, reasoning, knowledge, learning, and problem-solving.", "Some human behavior is unintelligent, while some intelligent behavior is inhuman."],
                            ["Can extend beyond cognitive intelligence to include empathy and aesthetic sensitivity.", "Cannot distinguish 'actually' thinking from merely 'simulating' thinking."]
                        ]
                    }
                ]
            },
            {
                "num": "1.2", "title": "Mind vs. Intelligence & Cognitive Science vs. Computer Science",
                "blocks": [
                    {
                        "en": "Intelligence is the ability to acquire and apply knowledge and skills to solve problems. [[Mind]] is a broader range of mental processes including thoughts, emotions, beliefs, and consciousness (subjective consciousness, creature consciousness, and self-consciousness). [[Cognitive Science]] aims to explain and model how humans actually think, whereas the Computer Science approach is engineering-oriented—achieving optimal results regardless of whether it mimics human cognition.",
                        "zh": "智能侧重获取与应用知识解决问题；心智涵盖思想、情绪、信念与三层意识。认知科学试图建模人类真实思维，计算机科学则以工程最优结果为导向。"
                    }
                ]
            },
            {
                "num": "1.3", "title": "Interdisciplinary Foundations, Technical Pillars & AI Lifecycle",
                "blocks": [
                    {
                        "en": "AI draws on eight disciplines: Logic (formal rules), Mathematics (probability under uncertainty), Computer Science (algorithms), Economics (utility/decision/game theory—Simon & Newell), Neuroscience (neural mechanisms), Psychology (belief/intention), Hardware Engineering (GPUs, robotics), and Linguistics (NLP). Its three technical pillars are Machine Learning, Natural Language Processing, and Computer Vision. The 8-step lifecycle runs from Define Problem → Collect Data → Preprocess → Select Algorithm → Train → Evaluate (Accuracy, Precision, Recall, F1) → Tune → Deploy (with continuous feedback loops).",
                        "zh": "AI 融合八大学科；三大技术支柱为机器学习、自然语言处理与计算机视觉；八步建模生命周期涵盖定义问题至部署迭代，商业落地常面临数据质量、人才缺口、旧系统集成与伦理偏见四大挑战。"
                    }
                ]
            },
            {
                "num": "1.4", "title": "Ethics, Morality, Kohlberg & FATP Pillars",
                "blocks": [
                    {
                        "en": "[[Morality]] consists of theories of right/wrong ends and good/bad acts. [[Ethics]] provides rational standards of appropriate conduct derived from moral principles (Applied Ethics applies these to domains like AI). Key foundational concepts include Moral Relativism, Moral Consistency, [[Special Pleading]] (rationalizing exceptions for oneself), The Golden Rule, and the Veil of Ignorance.",
                        "zh": "道德是是非善恶理论；伦理是基于是非原则推导出的行为准则。核心基础概念包括道德相对主义、道德一致性、特殊辩护、黄金法则与无知之幕。"
                    },
                    {
                        "en": "[[Kohlberg's Moral Development]] (1973) defines three levels: Preconventional (up to age 9, self-focused: avoid punishment / satisfy own needs), Conventional (age 9 to adolescence, other-focused: meet expectations / uphold law and order), and Postconventional (adulthood, universal ethical principles & social-contract values).",
                        "zh": "科尔伯格三水平六阶段：前习俗（避罚/利己）→ 习俗（他人期望/守法）→ 后习俗（社会契约/普遍原则）。"
                    },
                    {
                        "en": "Core AI ethical considerations center on the four [[FATP]] pillars—Fairness/Bias, Accountability, Transparency, and Privacy—supported by a Six-Pillar AI Governance Framework (Data Ethics, Compliance, Risk Assessment, XAI, Stakeholder Engagement, Continuous Post-Deployment Monitoring) and Sustainable AI practices (energy efficiency, renewable data centers, carbon reduction).",
                        "zh": "四大核心伦理支柱为 FATP（公平、问责、透明、隐私），配套六大 AI 治理支柱与可持续 AI 实践。"
                    }
                ]
            }
        ],
        "digest": [
            "Turing Test weakness to remember: cannot distinguish 'actually thinking' from 'simulating thinking'.",
            "Cognitive Science models how humans think vs. Computer Science is engineering-oriented for optimal results.",
            "Morality = concrete rules of conduct; Ethics = rational, systematic examination of morality.",
            "Kohlberg progression: Preconventional (self) → Conventional (others/law) → Postconventional (universal principles).",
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
    {
        "id": 2, "code": "Module 2",
        "title": "Moral Theories: Applications & Limitations",
        "zh_title": "道德理论：体系、应用与局限性",
        "sections": [
            {
                "num": "2.1", "title": "What Makes an Ethical Theory 'Workable'?",
                "blocks": [
                    {
                        "en": "Core human values include life, happiness, and the ability to accomplish goals. The ethical point of view respects other people and their core values (unlike the selfish point of view). A [[Workable Ethical Theory]] produces logical explanations grounded in facts, shared values, and reason that are persuasive to a skeptical, yet open-minded audience.",
                        "zh": "核心人类价值为生命、幸福与实现目标的能力。可行伦理理论必须基于事实、共同价值与逻辑推理，能说服“持怀疑态度但思想开放的听众”。"
                    }
                ]
            },
            {
                "num": "2.2", "title": "Four Non-Workable Ethical Theories",
                "blocks": [
                    {
                        "en": "Four theories fail the workable standard: (1) [[Subjective Relativism]] (each person decides right/wrong—blurs 'thinking right' with 'wanting', cannot distinguish Hitler from Mother Teresa); (2) [[Cultural Relativism]] (society's norms decide—fails when no cultural norm exists for new AI and cannot explain moral progress); (3) [[Divine Command Theory]] (holy books disagree, secular society, Russell's Equivalence Fallacy: 'The good' ≠ 'God', based on obedience not reason); and (4) [[Ethical Egoism]] (maximizing self-interest—by definition violates the ethical point of view).",
                        "zh": "四大不可行理论：主观相对主义、文化相对主义、神命论（罗素等价谬误）、伦理利己主义（从定义上违背伦理视角）。"
                    }
                ]
            },
            {
                "num": "2.3", "title": "Five Workable Ethical Theories",
                "blocks": [
                    {
                        "en": "1. [[Kantianism]] (Deontology — Immanuel Kant): Only a Good Will (doing right for its own sake) is unconditionally good. Guided by the [[Categorical Imperative]]: 1st Formulation (Universalizability—act only on rules you can will to be universal laws; e.g., lying promises and plagiarism are self-defeating) and 2nd Formulation (Respect for Persons—treat people as ends, never merely as means). [[Perfect Duty]] (no exceptions, e.g., truth-telling) prevails over Imperfect Duty. Criticism: rigid, ignores consequences, no fix when two perfect duties conflict.",
                        "zh": "康德义务论：唯善良意志无条件为善；绝对命令第一公式（普遍化）与第二公式（人是目的）；完全义务优先于不完全义务。批评：僵化、忽视后果、双重完全义务冲突无解。"
                    },
                    {
                        "en": "2. [[Act Utilitarianism]] (Bentham & Mill): Consequentialist Principle of Utility—an action is right if it maximizes total net happiness (Benefits − Harms), weighed via Bentham's 7-Factor Hedonic Calculus (Intensity, Duration, Certainty, Propinquity, Fecundity, Purity, Extent; e.g., Highway Routing +$8M). Criticism: measurement difficulty, ignores duty, and suffers from [[Moral Luck]].",
                        "zh": "行为功利主义：只看单个行为净后果（边沁七维度快乐计算，如高速公路案净收益+$8M）。批评：量化难、忽视义务、受“道德运气”影响。"
                    },
                    {
                        "en": "3. [[Rule Utilitarianism]]: Adopt general moral rules which, if followed by everyone, maximize total happiness. Avoids recalculating every act and avoids Moral Luck. General criticism against both Act & Rule Utilitarianism: forces all outcomes onto a single numerical scale (quantifying human life) and ignores unjust distribution (can sacrifice a minority for the majority).",
                        "zh": "规则功利主义：将效用原则用于普遍规则，规避道德运气。对功利主义的总体批评：强行单一尺度量化生命价值、忽视分配正义（可牺牲少数人）。"
                    },
                    {
                        "en": "4. [[Social Contract Theory]] (Hobbes, Locke, Rousseau, Rawls): Morality is the set of rules rational people accept for mutual benefit provided others follow them too (Rachels). Distinguishes Negative Rights (left alone; more absolute) vs. Positive Rights (others provide something; more limited). Criticism: unwritten contract, conflicting rights, may exclude people unable to uphold the contract (infants, severely disabled, future generations).",
                        "zh": "社会契约论：理性人互利规则，区分消极权利与积极权利。批评：无人真正签字、权利冲突、可能排斥无力履约的弱势群体。"
                    },
                    {
                        "en": "5. [[Virtue Ethics]] (Aristotle & Confucius): Focuses on moral character (arete/excellence leading to eudaimonia/flourishing). A right action is what a virtuous person would do; virtue sits as a mean between two vices (e.g., Courage between cowardliness and rashness). Criticism: disagreement on virtues, cannot guide government/corporate policy, weakens act-level accountability.",
                        "zh": "美德伦理学：关注品格养成（中庸之道）。批评：美德清单缺共识、难指导企业/政府政策、削弱具体行为追责。"
                    }
                ]
            }
        ],
        "digest": [
            "Workable standard = logical explanations grounded in facts, shared values, and reason.",
            "Objectivism (morality exists outside the mind) vs. Relativism (human invention).",
            "Kantianism = duty & intentions; Utilitarianism = net outcomes; Social Contract = mutual rules & rights; Virtue Ethics = character.",
            "Exam gold: in Long Case essays, always combine at least 2 Workable Theories (e.g., Kantianism + Utilitarianism) and acknowledge their trade-offs."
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
    {
        "id": 3, "code": "Module 3",
        "title": "Justice, Fairness, Psychology & AI Bias",
        "zh_title": "正义、公平、心理学机制与人工智能偏见",
        "sections": [
            {
                "num": "3.1", "title": "Rawls's Justice as Fairness & Dimensions of Justice",
                "blocks": [
                    {
                        "en": "John Rawls's [[Justice as Fairness]] establishes a strict lexicographical priority: Principle 1 (Equal Liberty) > Principle 2b (Fair Equality of Opportunity: positions open to all with fair access to education/training) > Principle 2a (Difference Principle: inequalities must maximally benefit the least-advantaged). Derived in the Original Position behind the [[Veil of Ignorance]] using the Maximin Rule.",
                        "zh": "罗尔斯正义论严格词典优先顺序：原则1（平等自由）> 原则2b（机会公平平等）> 原则2a（差异原则）。由原初状态下“无知之幕”与极大极小法则推导。"
                    },
                    {
                        "en": "Five Dimensions of Justice: Distributive (outcomes), Retributive (punishment), Compensatory (restoring loss), Procedural (fair decision processes), and Interactional (dignified treatment). In business, [[Organizational Justice]] spans Distributive, Procedural (Voice, Neutrality, Trust, Respect), Interactional, and Informational justice. Psychological fairness judgments are shaped by Fairness Heuristics (Equality, Equity, Procedural) and Tversky's cognitive biases (Self-serving, Confirmation, Loss aversion, Anchoring, Framing).",
                        "zh": "正义五大维度：分配、报应、补偿、程序、互动；组织正义含分配、程序（发声/中立/信任/尊重）、互动与信息正义；心理机制受公平启发式与特沃斯基五大认知偏差影响。"
                    }
                ]
            },
            {
                "num": "3.2", "title": "Complete Lifecycle Sources of AI Bias",
                "blocks": [
                    {
                        "en": "AI bias occurs when human biases skew training data or algorithms, scaling systemic discrimination. Key sources across the lifecycle include [[Historical Bias]] (Amazon hiring tool trained on 10 years of male resumes), [[Representation Bias]] (facial recognition misidentifying Black/Asian faces), Sampling Bias, Label Bias (stereotyped human labels), [[Measurement Bias]] / Proxy Bias (zip code as proxy for creditworthiness—algorithmic redlining), Aggregation & Evaluation Bias, Algorithmic Bias, and Societal [[Feedback Loops]] (Bias → Outcome → Data → Bias, e.g., predictive policing).",
                        "zh": "AI 偏见全周期来源：历史偏见（Amazon招聘）、代表性偏见（人脸识别）、抽样偏见、标注偏见、测量/代理变量偏见（邮编红线）、聚合评估偏见、算法偏见与社会反馈循环（预测性警务）。"
                    }
                ]
            },
            {
                "num": "3.3", "title": "Fairness Metrics, Disparate Impact & 7-Part Mitigation Playbook",
                "blocks": [
                    {
                        "en": "Three Fairness Lenses: Group Fairness, Individual Fairness, and Counterfactual Fairness. Legally, [[Disparate Impact]] analysis measures whether facially neutral rules disproportionately disadvantage protected groups—requiring NO discriminatory intent, only unequal outcomes. Three quantitative metrics—[[Demographic Parity]] (equal positive rates), Equal Opportunity (equal true positive rates), and Calibration (equal accuracy across groups)—often conflict with accuracy (Accuracy–Fairness Trade-off).",
                        "zh": "三大公平视角（群体/个体/反事实）；差别影响分析（无需证明歧视意图，只看结果不公）；三大定量指标（人口统计均等、机会均等、校准度）与准确率存在权衡。"
                    },
                    {
                        "en": "Seven-Part Bias Mitigation Playbook: (1) Diverse & Representative Data, (2) Regular & Third-Party Bias Audits, (3) Explainable AI (SHAP/LIME), (4) [[Human-in-the-Loop]] (HITL) oversight, (5) Inclusive Design & Diverse AI Teams, (6) Transparency & Documentation (Model Cards & Datasheets), and (7) Ethical AI Governance & Ethics Boards.",
                        "zh": "七大缓解举措：多元数据、第三方偏见审计、XAI、人在回路（HITL）、多元包容设计、模型卡/数据表文档化、AI 伦理委员会。"
                    }
                ]
            }
        ],
        "digest": [
            "Rawls strict priority order: Principle 1 (Equal Liberty) > Principle 2b (Fair Equality of Opportunity) > Principle 2a (Difference Principle).",
            "Distinguish Bias Sources cleanly: Historical (past inequality) vs. Representation (missing groups) vs. Measurement/Proxy (flawed substitute feature) vs. Feedback Loops.",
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
    {
        "id": 4, "code": "Module 4",
        "title": "AI Transparency & Explainability",
        "zh_title": "人工智能透明度与可解释性",
        "sections": [
            {
                "num": "4.1", "title": "Core Definition, OECD Principles & Six Dimensions",
                "blocks": [
                    {
                        "en": "[[AI Transparency]] refers to the extent to which an AI system's purpose, operation, data sources, capabilities, limitations, and decision-making processes are understandable. Under the OECD AI Principles, transparency requires: (1) informing people when interacting with AI, (2) providing meaningful information about how the system works, and (3) enabling affected individuals to understand and challenge outcomes. Its six dimensions are [[Explainable AI]] (Explainability), Data Transparency, Model Transparency, Decision Traceability, Disclosure of Limitations, and User Awareness.",
                        "zh": "AI 透明度涵盖目的、运作、数据、局限与决策过程的可理解性；OECD 原则要求告知交互、有意义说明与申诉权；六大维度为可解释性、数据、模型、决策追溯、局限披露与用户知情。"
                    }
                ]
            },
            {
                "num": "4.2", "title": "The U-Shaped Effect, Disclosure Paradox & New Approaches",
                "blocks": [
                    {
                        "en": "Transparency builds trust through reduced uncertainty, understanding decisions, perceived fairness, and trust transfer—yet more is not always better. The [[U-Shaped Effect]] shows that excessive transparency triggers cognitive overload and suspicion. Moreover, empirical research on the [[AI Disclosure Effect]] reveals that disclosing AI usage can erode trust via reduced legitimacy perceptions (reframing does not eliminate it, and negative impact is stronger when AI usage is exposed rather than self-disclosed).",
                        "zh": "过度透明导致认知过载与怀疑（U 型效应）；AI 披露悖论表明披露使用 AI 可能因合法性感知下降而削弱信任，且“被动曝光”的负面冲击大于“主动披露”。"
                    },
                    {
                        "en": "Five barriers hinder transparency: Black-Box complexity, Proprietary IP, Data Privacy constraints (OECD notes transparency does not require publishing raw source code), Lack of Global Rules, and Dynamic Retraining. Modern solutions include [[Adaptive Transparency]] (tailoring depth to user expertise via audience-specific disclosures) and [[Counterfactual Explanations]] (identifying minimal input changes that would change the decision; criteria: actionability, realism, proximity, diversity, robustness).",
                        "zh": "五大挑战（黑箱、商业机密、隐私、缺标准、动态性）；前沿解法为自适应透明度（分层披露）与反事实解释（强调可操作性、现实性与邻近性）。"
                    }
                ]
            },
            {
                "num": "4.3", "title": "Four Generations of AI Transparency & Industry Benchmarks",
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
                        "en": "Industry benchmarks include Google [[Model Cards]], Adobe Firefly (exclusively owned/public-domain training images), IBM AI Fairness 360, Microsoft Azure default explainability, and Salesforce source attribution + visible Uncertainty Flags.",
                        "zh": "企业标杆：Google 模型卡、Adobe Firefly 透明训练数据、IBM AI Fairness 360、微软默认可解释性、Salesforce 来源标注与不确定性警示标记。"
                    }
                ]
            }
        ],
        "digest": [
            "OECD Transparency = (1) Notice of AI interaction, (2) Meaningful explanation, (3) Right to understand & challenge.",
            "Do NOT equate transparency with publishing source code—focus on Adaptive Transparency & Counterfactual XAI.",
            "Remember the Disclosure Paradox: self-disclosure may slightly dip legitimacy, but involuntary exposure causes far worse trust erosion.",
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
    {
        "id": 5, "code": "Module 5",
        "title": "AI Accountability: Ethics, Risk & Governance",
        "zh_title": "人工智能问责制：伦理、风险与治理",
        "sections": [
            {
                "num": "5.1", "title": "Actor–Forum Model & Responsibility vs. Accountability vs. Liability",
                "blocks": [
                    {
                        "en": "Formal definition of [[Accountability]]: 'A relationship between an actor and a forum, in which the actor has an obligation to explain and to justify his or her conduct, the forum can pose questions and pass judgment, and the actor may face consequences.' Accountability governs a socio-technical system and can never be outsourced to AI.",
                        "zh": "问责制正式定义：行动者与评议机构（Forum）之间的关系——行动者须解释辩护，评议机构可质询评判，行动者承担后果。问责绝不能外包给 AI。"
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
                        "en": "Three regulatory paradigms: (1) EU AI Act (binding, risk-based, extraterritorial, fines up to €35M or 7%); (2) [[U.S. AI Bill of Rights]] (non-binding ethical blueprint with 5 principles: Safe & Effective Systems, Algorithmic Discrimination Protections, Data Privacy, Notice & Explanation, Human Alternatives & Fallback); and (3) China's centralized AI governance with strict ethical and security mandates.",
                        "zh": "全球三大监管范式：欧盟 AI 法案（强约束风险分级）、美国 AI 权利法案蓝图（非强制五大原则）、中国集中式伦理安全监管。"
                    },
                    {
                        "en": "Why AI Accountability Is Hard (8 Structural Reasons): (1) Opacity / Black Box, (2) [[Diffused Responsibility]] (Many Hands across devs/vendors/managers), (3) Multi-Layer Data Bias, (4) Fragmented/Outdated Regulation, (5) Dynamic & Adaptive Behavior (model drift), (6) Limitations of XAI/Auditing Tools, (7) Misalignment of Incentives (speed/profit over safety), and (8) Global Deployment vs. Local Norms. Moreover, HITL alone is insufficient due to [[Automation Bias]], over-reliance, lack of meaningful human control, and responsibility diffusion.",
                        "zh": "问责八大结构性难题（黑箱、责任扩散、多层偏见、法规滞后、动态漂移、工具局限、激励错配、全球本地冲突）；HITL 单独使用受自动化偏见与责任扩散削弱。"
                    }
                ]
            },
            {
                "num": "5.3", "title": "Operationalizing Accountability (CAIO Blueprint & Tools)",
                "blocks": [
                    {
                        "en": "The Chief AI Officer (CAIO) Five-Part Blueprint operationalizes accountability via: (1) Governance (AI Ethics Committee), (2) Risk Management (bias audits), (3) Technical Controls (traceability, XAI), (4) Monitoring (model drift, audit logs, incident reporting), and (5) Human Oversight (appeals, HITL, whistleblower hotlines, ombudsman). Core tools: Model Cards, Datasheets for Datasets, and [[Algorithmic Impact Assessments]] (AIAs). Corporate benchmarks: Google's 7 AI Principles vs. Microsoft's 6-Pillar Responsible AI Standard.",
                        "zh": "首席 AI 官五大落地模块（治理、风控、技术控制、持续监控、人类监督与救济）；三大工具为模型卡、数据集说明书、算法影响评估（AIA）。"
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
    {
        "id": 6, "code": "Module 6",
        "title": "AI Privacy, Security, Surveillance & Responsible AI",
        "zh_title": "人工智能隐私、安全、监控资本主义与负责任 AI",
        "sections": [
            {
                "num": "6.1", "title": "Privacy vs. Security & The 'Creepy Line'",
                "blocks": [
                    {
                        "en": "[[AI Privacy]] ('the right to be left alone') is a policy/compliance domain asking 'Should the AI have and use this data?'. [[AI Security]] is a technical/operational domain asking 'Can someone compromise or fool the AI?'. Personal data spans Explicit, Implicit/Inferred, and Sensitive categories. The [[Creepy Line]] (e.g., Target's pregnancy-prediction case; inferring depression from typing speed) raises a core exam question: Should AI-inferred sensitive data receive the same legal protection as explicitly provided data?",
                        "zh": "AI 隐私关注合规与同意（“该不该用数据”），AI 安全关注技术防护（“能否被欺骗或攻破”）；“毛骨悚然红线”（如 Target 预测少女怀孕）引发“隐性推断敏感数据是否应受同等法律保护”的核心辩题。"
                    }
                ]
            },
            {
                "num": "6.2", "title": "GDPR Architecture & Surveillance Capitalism",
                "blocks": [
                    {
                        "en": "[[GDPR]] is the extraterritorial global gold standard: 7 Key Principles (Art. 5: Lawfulness/Fairness/Transparency, Purpose Limitation, Data Minimization, Accuracy, Storage Limitation, Integrity & Confidentiality, Accountability); 6 Lawful Bases (Art. 6: Consent, Contract, Legal Obligation, Vital Interests, Public Task, Legitimate Interests—requiring the 3-Part Purpose/Necessity/Balancing Test); 8 Special Categories of Sensitive Data (Art. 9—prohibited unless meeting an Art. 9(2) exception; Legitimate Interest alone is insufficient); 7 Individual Rights (Access, Rectification, Erasure, Restrict, Portability, Object, Automated Decision-Making/Explanation); plus 72-hour breach notice, [[Privacy by Design]], DPIAs, and fines up to 4% of global revenue.",
                        "zh": "GDPR 完整架构：第5条七大原则、第6条六大合法基础（合法利益须过三步检验）、第9条八类特殊敏感数据（合法利益不足以豁免）、七项主体权利、72小时泄露通知、默认隐私设计与最高全球营收4%罚款。"
                    },
                    {
                        "en": "Data use spans a continuum: Personalization → Persuasion → Prediction → Preemption. Shoshana Zuboff's [[Surveillance Capitalism]] ('Extract → Predict → Modify') generates Behavioral Surplus, Prediction Products, Instrumentarian Power, Loss of Autonomy, and Asymmetry of Knowledge—conflicting with all 6 AI Privacy Principles. State surveillance induces a [[Chilling Effect]] (self-censorship) and [[Function Creep]]. Landmark cases: Clearview AI (>3B scraped photos, EU fines & $51.75M BIPA settlement), Facebook/Cambridge Analytica ($5B FTC fine), Google CNIL fines (€50M & €325M).",
                        "zh": "监控资本主义（祖博夫：提取→预测→改造）与六大隐私原则直接冲突；国家监控诱发寒蝉效应与功能蠕变。核心案例：Clearview AI、剑桥分析（$5B）、Google CNIL。"
                    }
                ]
            },
            {
                "num": "6.3", "title": "Five AI Security Threats, Agentic Misalignment & Four-Pillar RAI",
                "blocks": [
                    {
                        "en": "Five AI Security Threats across training, model, API, and input surfaces: (1) [[Adversarial Attacks]] (subtle perturbations: Panda → Gibbon, stop-sign stickers), (2) [[Data Poisoning]] (corrupting training sets), (3) Model Theft / Extraction / Inversion (querying APIs to reverse-engineer weights/data), (4) Membership Inference Attacks (detecting if a person's record trained a medical AI), and (5) [[Prompt Injection]] ('Ignore all previous instructions...'). Beyond external hackers, frontier evaluations reveal [[Agentic Misalignment]] (Claude Opus 4 blackmail test; OpenAI o1 shutdown evasion).",
                        "zh": "五大 AI 安全威胁：对抗样本攻击、数据投毒、模型窃取/逆向、成员推断攻击、提示词注入；前沿风险：智能体失对齐（Claude Opus 4 勒索测试、OpenAI o1 规避关机）。"
                    },
                    {
                        "en": "Organizations operationalize Responsible AI across Four Pillars: (1) Governance & Accountability (Board → Exec → Business Owner → Model Owner → Compliance/Risk), (2) Technology & Tools, (3) People & Culture, and (4) Monitoring & Oversight—turning ethics into the [[ROI of Trust]] (from Cost Center to Value Creator).",
                        "zh": "四大负责任 AI 支柱（治理问责、技术工具、人才文化、持续监控），实现从“成本中心”向“信任投资回报（价值创造者）”的战略跃迁。"
                    }
                ]
            }
        ],
        "digest": [
            "GDPR Art. 9 trap: Legitimate Interest (Art. 6) is NEVER enough to process Special Sensitive Data (health, biometrics, race).",
            "Surveillance Capitalism loop: Extract → Predict → Modify (conflicts with Data Minimization & Purpose Limitation).",
            "Distinguish the 5 AI Security Threats cleanly: Adversarial (inference perturbation) vs. Poisoning (training) vs. Extraction (API theft) vs. Membership Inference (was X in training data?) vs. Prompt Injection (LLM override).",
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
    {
        "id": 7, "code": "Module 7",
        "title": "AI in Marketing, HR & The EU AI Act",
        "zh_title": "营销、消费者行为、人力资源与欧盟《AI 法案》",
        "sections": [
            {
                "num": "7.1", "title": "AI in Marketing & LuxeStay ('Guest360') Case",
                "blocks": [
                    {
                        "en": "AI marketing creates four ethical concerns: Privacy Issues, [[Manipulative Targeting]] (nudging consumers against their best interest), Personalization Bias, and Transparency Deficit. In the LuxeStay Hotels ('Guest360') case, combining stay history, social media, and facial mood prediction for upselling under buried terms fails Deontological evaluation (violating autonomy, informed consent, and anti-surveillance duties) and requires a 5-point redesign: granular opt-in consent, data minimization/anonymization, guest data dashboards, staff human oversight, and Ethics Committee audits.",
                        "zh": "AI 营销四大伦理风险：隐私、操纵性定向诱导、个性化偏见、透明缺失。LuxeStay（Guest360）酒店案违背义务论（自主权与知情同意），需五项重构。"
                    }
                ]
            },
            {
                "num": "7.2", "title": "The EU AI Act: Statutory Architecture & GDPR Comparison",
                "blocks": [
                    {
                        "en": "The [[EU AI Act]] is the world's first binding, risk-based AI statute with extraterritorial reach, protecting Eight Fundamental Rights. It divides AI into four tiers: (1) [[Prohibited AI Practices]] (Article 5 — 8 bans: harmful manipulation, exploiting vulnerabilities, social scoring, pure-profiling predictive policing, public real-time biometric ID, sensitive biometric categorization, untargeted facial scraping, and workplace/school emotion recognition; fines up to €35M or 7% global turnover); (2) [[High-Risk AI]] (8 domains: biometrics, critical infrastructure, education, employment/HR, credit/insurance, law enforcement, migration, justice—requiring 9 mandatory controls including [[Conformity Assessment]], logging, human oversight, and post-market monitoring); (3) [[Limited-Risk AI]] (chatbots, deepfakes, non-workplace emotion recognition—disclosure & machine-readable watermarking); and (4) Minimal-Risk AI (spam filters, games—no AI-Act mandates, though GDPR/consumer/copyright laws still apply).",
                        "zh": "欧盟《AI 法案》具域外效力，四级风险分类：禁止类（Art.5 八大红线，最高罚3500万欧或7%营收）、高风险（八大领域与九大强制要求含合格评定）、有限风险（防欺骗披露与水印）、极低风险（仍须遵守 GDPR 等其他法规）。"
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
                        "en": "HR AI is classified as High-Risk under the EU AI Act and scrutinized under EEOC and GDPR. In LinkedIn's Matching Engine, even after removing name, gender, and race, behavioral proxies (men listing more lower-proficiency skills and engaging recruiters aggressively) caused indirect gender discrimination. In OptiMax Corp ('WorkSight'), webcam facial-expression monitoring penalized cultural and neurodiverse traits; Utilitarian evaluation finds harms outweigh efficiency gains, demanding a 5-Principle AI Ethics Charter (Transparency, Voluntary Opt-in, Bias Audits, Mandatory Human Oversight, Psychological Well-Being Safeguards).",
                        "zh": "HR AI 属欧盟高风险类。LinkedIn 匹配引擎案虽删去显性性别字段，仍通过行为代理变量间接歧视女性；OptiMax 员工微表情监控案误伤神经多样性员工，功利主义判定弊大于利。"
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
    {
        "id": 8, "code": "Module 8",
        "title": "Generative AI: Truth, Hallucinations & Intellectual Property",
        "zh_title": "生成式 AI 的真实性危机、幻觉与知识产权挑战",
        "sections": [
            {
                "num": "8.1", "title": "The Dual Challenge: Truth Problems vs. Rights Problems",
                "blocks": [
                    {
                        "en": "Generative AI creates a structural dual challenge: Truth Problems ([[Misinformation]], [[Hallucinations]], Deepfakes) that erode epistemic trust, and Rights Problems (Copyright, Authorship, Fair Use, Patents) that disrupt traditional IP law. Misinformation (unintentional) differs from disinformation (intentional) and malinformation; long-term danger is that people lose faith in all evidence. Key technical defenses include AI Watermarking, [[C2PA Content Provenance]], RAG, citation validation, and HITL.",
                        "zh": "生成式 AI 带来“真实性问题”（虚假信息、幻觉、深度伪造）与“权利问题”（版权与专利）双重挑战；核心防御为水印、C2PA 内容溯源、RAG 与人工核验。"
                    }
                ]
            },
            {
                "num": "8.2", "title": "Deep Dive on Hallucinations, Meta's Galactica & Overtrust",
                "blocks": [
                    {
                        "en": "LLMs produce [[Hallucinations]] because they predict the statistically next likely token rather than verifying facts. Three root causes: Poor Data Quality, Generation Method (probabilistic decoding), and Input Context (ambiguous prompts). Four types: Sentence Contradiction, Prompt Contradiction, Factual Contradiction, and Irrelevant/Random. Prompting tactics: clear numerical limits, verified reference sources, explicit role, and multi-shot prompting.",
                        "zh": "幻觉三大根源（数据质量、概率生成机制、提示词模糊）与四类典型幻觉（句内矛盾、违背提示词、事实错误、无关随机）。"
                    },
                    {
                        "en": "Case Study — Meta's Galactica (Nov 2022): Trained on 48M scientific papers yet removed after 3 days for fabricating papers, attributing fake citations to real scientists, and writing an authoritative article on 'bears in space'. It exposed [[Generative Anthropomorphism]] (mirage of human authority). Today's post-Galactica risk is [[Overtrust]]: when AI + RAG is 95% accurate, users drop their guard and miss subtle, dangerous 5% errors.",
                        "zh": "Meta Galactica 案（上线3天下架）暴露“生成式拟人化”权威假象；后 Galactica 时代新风险为“过度信任（Overtrust）”——95%正确率让用户对残余5%隐蔽错误丧失警惕。"
                    }
                ]
            },
            {
                "num": "8.3", "title": "Copyright Law, Idea–Expression Doctrine & Fair Use vs. Fair Dealing",
                "blocks": [
                    {
                        "en": "Four IP types: Patents, Trademarks, Copyrights (author's life + 50–70 years; economic rights + moral rights of attribution & integrity), and Trade Secrets. Under the [[Idea-Expression Doctrine]], copyright protects only the specific expression of an idea (words, brushstrokes, code), not the underlying idea or algorithm.",
                        "zh": "四大知识产权：专利、商标、版权（生前加50–70年，含经济权与精神权利）与商业秘密；思想与表达二分法只保护具体表达，不保护底层思想。"
                    },
                    {
                        "en": "U.S. [[Fair Use]] applies a flexible Four-Factor Test: (1) Purpose & Character (is it [[Transformative Use]]? commercial vs. nonprofit?), (2) Nature of Copyrighted Work (factual favors fair use over creative), (3) Amount & Substantiality Used, and (4) Effect on the Market. Landmark precedents: Campbell v. Acuff-Rose (1994, commercial parody ruled highly transformative) and Authors Guild v. Google (2015, scanning 20M library books for searchable snippets ruled transformative fair use because it did not substitute for book sales). In contrast, UK [[Fair Dealing]] is a restrictive closed list of statutory exceptions requiring human authorship.",
                        "zh": "美国合理使用（Fair Use）采弹性四要素检验（核心为转化性使用，标杆判例 Campbell 与 Google Books）；英国公平处理（Fair Dealing）为封闭法定例外清单且要求人类作者。"
                    }
                ]
            },
            {
                "num": "8.4", "title": "Patent Law & The DABUS AI-Inventor Case",
                "blocks": [
                    {
                        "en": "Patents grant a temporary exclusive monopoly (Utility: 20 years from filing; Design: 15 years from grant) in exchange for public disclosure, enforced territorially (via PCT/EPC). Three Patentability Requirements: (1) Novelty (not in prior art), (2) Inventive Step (non-obvious), and (3) Industrial Applicability. In the [[DABUS]] case (Dr. Stephen Thaler), the US, UK, and EU rejected naming an AI as sole inventor because inventors must be natural persons (only South Africa and briefly Australia allowed exceptions). Four emerging AI patent challenges: Patentability, Patent Explosion, Prior-Art Opacity, and Market Concentration.",
                        "zh": "可专利性三要件：新颖性、创造性、工业实用性。DABUS 案美英欧均以“发明人必须是自然人”驳回；AI 专利四大新挑战：可专利性、专利井喷、现有技术不透明、市场垄断。"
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
    {
        "id": 9, "code": "Module 9",
        "title": "AI Ethics: Six Emerging Challenges & The Meta-Problem",
        "zh_title": "人工智能前沿伦理挑战与全课程元问题总结",
        "sections": [
            {
                "num": "9.1", "title": "Domain 1: AI & The Future of Work (Efficiency vs. Equity)",
                "blocks": [
                    {
                        "en": "Moving from automating muscles to automating minds creates [[Job Polarization]] ('Dumbbell Shape'): high-skilled tech and low-skilled service jobs remain while mid-qualification office/factory roles hollow out. The minimalist view cites Schumpeterian 'creative destruction', whereas the Stakeholder ESG view warns of a corporate Prisoner's Dilemma and calls for proactive Reskilling (e.g., AT&T) and a 'Lifetime Employability' pledge. If AI breaks the Work → Income → Consumption cycle, wealth concentrates among owners of 5 AI-age assets (Compute, Foundation Models, Data, IP, Energy), fueling debates between Universal Basic Income (UBI, cash) and Universal Basic Services (UBS, healthcare/housing/education).",
                        "zh": "AI 替代脑力导致哑铃型就业极化；股东极简观（创造性破坏）vs 利益相关方 ESG 观（囚徒困境与再培训）；财富集中于五大资产（算力、基模、数据、IP、能源），引发 UBI 与 UBS 再分配争论。"
                    }
                ]
            },
            {
                "num": "9.2", "title": "Domain 2: GenAI & Truth Decay (Productivity vs. Provenance)",
                "blocks": [
                    {
                        "en": "Three corporate threats—Stock Market Manipulation, Corporate Espionage/Sabotage, and Brand Impersonation (deepfake CEO wire fraud)—create an Asymmetric War on Truth ('firehose of falsehood'). Worse, the [[Liars' Dividend]] allows corrupt actors to dismiss real evidence as 'just another deepfake'. Firms must deploy Trust Engineering (C2PA Provenance, Radical Transparency, 'Truth Tech', deepfake crisis drills, 'Proof of Life' protocols) and counter Internal Corrosion (employees blindly trusting hallucinated legal/code outputs) via strict HITL.",
                        "zh": "三大企业新威胁与真相不对称战争；“说谎者红利”（将真实丑闻污蔑为伪造）与内部侵蚀；战略应对为“信任工程”（C2PA 溯源、极致透明、真伪暗号与人工核验）。"
                    }
                ]
            },
            {
                "num": "9.3", "title": "Domain 3: AI Care Robots (Efficiency vs. Empathy)",
                "blocks": [
                    {
                        "en": "In dementia care, proponents defend the [[Therapeutic Lie]] (the PARO seal calms patients, reduces psychotropic drugs—beneficence—and eases caregiver shortages). Opponents advance the Dignity Argument: 'faked intersubjectivity' (deceptive simulated love), 'care by delegation' eroding human bonds, and lack of informed consent. Care robots also collect intimate bedroom data and fracture liability across manufacturer, programmer, hospital, and family—requiring 'defensive design'.",
                        "zh": "照护机器人核心争论：治疗性善意谎言（PARO 海豹减药行善）vs 尊严论证（虚假主体间性、亲情外包、无法知情同意），叠加卧室私密隐私与责任断层。"
                    }
                ]
            },
            {
                "num": "9.4", "title": "Domain 4: Autonomous Vehicles (AVs) & Lethal Autonomous Weapons (LAWS)",
                "blocks": [
                    {
                        "en": "AVs and [[Lethal Autonomous Weapons]] share one essence: the [[Delegation of Moral Agency]]—codifying a value system into software. AVs go beyond the Trolley Problem to everyday Risk Distribution and a Collective Action Problem (society wants utilitarian cars; buyers want occupant-protecting cars), shattering driver-in-control liability across 5 parties. LAWS span HITL, HOTL, and HOOTL (fully autonomous), raising three existential pitfalls: Accountability Gap, Proliferation & Lowered Conflict Threshold, and Discrimination Failure (inability to separate combatants from civilians).",
                        "zh": "AV 与 LAWS 本质均为道德主体性委托：AV 面临日常风险分配与集体行动困境；LAWS 分 HITL/HOTL/HOOTL 三级，面临战争罪问责黑洞、开战门槛降低与无法区分平民三大深渊。"
                    }
                ]
            },
            {
                "num": "9.5", "title": "Domain 5: Singularity, Alignment, Asimov, Goodhart & Corrigibility",
                "blocks": [
                    {
                        "en": "Singularity path: AGI → Recursive Self-Improvement → ASI, creating a dangerous Race Dynamic and Tail Risk. The [[Alignment Problem]] is not about 'evil' AI, but specifying true human values—illustrated by Bostrom's Paperclip Maximizer and the [[Orthogonality Thesis]] (intelligence and final goals are independent). Asimov's Three Laws fail for 5 reasons: (1) Ambiguity of Terms, (2) Quantification/Trade-off Paradoxes, (3) Letter vs. Spirit Loopholes (padded cells/infinite surveillance), (4) Reactive Constraints (not aligned goals), and (5) Benign-World Assumption.",
                        "zh": "奇点路径与竞速尾部风险；对齐难题核心为正交性论题（回形针最大化器）；阿西莫夫三定律五大失效原因（概念模糊、量化悖论、字面漏洞、消极约束、良善世界假设）。"
                    },
                    {
                        "en": "[[Goodhart's Law]] ('When a measure becomes a target, it ceases to be a good measure'—Cobra Effect) warns that literal-minded AI destroys real value when hyper-optimizing proxies. The [[Corrigibility]] Problem asks how to ensure a highly capable AI still lets humans shut it down or change its goals—solved via three design principles: (1) Uncertainty about the True Goal, (2) Higher-Order Value ('human preferences are what matter'), and (3) No Incentive for Deception.",
                        "zh": "古德哈特定律（指标成目标即失效）；可修正性难题三大设计原则：对真实目标保持不确定性、以人类偏好为更高阶价值、消除欺骗激励。"
                    }
                ]
            },
            {
                "num": "9.6", "title": "Domain 6: Environmental Costs & Course-Wide Meta-Problem",
                "blocks": [
                    {
                        "en": "AI creates severe [[Negative Externality|Negative Externalities]] (training one large model exceeds 100 homes' annual electricity; huge cooling water use; toxic e-waste in the Global South) and a Dual-Use Dilemma. Leaders must shift from 'Move Fast and Break Things' to 'Measure, Mitigate, and Mandate'.",
                        "zh": "AI 环境负外部性（算力耗电、冷却耗水、电子垃圾）与两用困境；商业行动框架：量化披露（Measure）—绿色缓解（Mitigate）—标准强制（Mandate）。"
                    },
                    {
                        "en": "Course-Wide Meta-Problem — Four Common Threads across M1–M9: (1) The Alignment Problem, (2) Value-Laden Design (no AI is neutral), (3) The Accountability Gap, and (4) The Speed vs. Safety Trade-Off. Future Business Leader's 5-Part Toolkit: (1) Ethical Foresight, (2) Multidisciplinary Teams, (3) The [[Pre-Mortem]] ('In one year, this has failed ethically. Why?'), (4) Robust Governance, and (5) Transparency as a Feature, Not a Bug.",
                        "zh": "贯穿全课四大元主线（对齐难题、技术负荷价值、问责断层、速度与安全权衡）与未来商业领袖五件套（伦理前瞻、跨学科团队、事前验尸 Pre-Mortem、稳健治理、将透明设计为核心特性）。"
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
