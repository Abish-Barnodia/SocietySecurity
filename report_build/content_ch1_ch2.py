"""
Chapter 1 and 2 exhaustive content generator.
"""
import sys

def get_chapter_1_content():
    return {
        "title": "CHAPTER 1: INTRODUCTION",
        "sections": [
            ("1.1 Background and Problem Domain", [
                "The accelerated adoption of deep learning paradigms and Transformer-based Natural Language Processing (NLP) architectures—exemplified by BERT, RoBERTa, DistilBERT, DeBERTa, and Large Language Models (LLMs) such as LLaMA and GPT—has revolutionized contemporary computing systems. From automated sentiment analysis, real-time hate speech moderation, and conversational artificial intelligence to automated legal contract analysis, financial fraud surveillance, and medical diagnostic transcription, deep neural networks now function as foundational cognitive engines across safety-critical and high-impact domains.",
                "However, the remarkable empirical efficacy of these Transformer models is inextricably linked to their immense scale and their reliance on massive, uncurated training corpora. The construction of state-of-the-art NLP models routinely demands tens of gigabytes to terabytes of textual data, predominantly scraped from heterogeneous and untrusted public environments. Common web repositories, public discussion forums, collaborative knowledge bases (e.g., Wikipedia), open-source code repositories (e.g., GitHub), customer review platforms, and crowdsourced annotation marketplaces serve as the primary sources of modern machine learning datasets.",
                "This reliance on open, crowdsourced, and third-party data pipelines introduces a severe security vulnerability known as the Machine Learning Supply Chain Vulnerability. Because exhaustive manual audit of millions of text passages is economically and operationally infeasible, adversaries possess significant opportunities to inject corrupted, poisoned, or backdoored samples directly into the raw data collection pipeline prior to model training. Once ingested, these perturbed data points subvert the parameter optimization process, embedding covert associations within the high-dimensional latent representation spaces of the trained models."
            ]),
            ("1.2 The Backdoor & Training-Data Poisoning Threat in NLP", [
                "Machine learning data attacks are broadly taxonomized into two adversarial categories: Denial-of-Service (availability) poisoning attacks and targeted Backdoor (integrity / Trojan) attacks. While availability attacks seek to indiscriminately degrade overall test accuracy—rendering the model obviously dysfunctional and readily triggering quality-assurance alarms—backdoor attacks represent a far more insidious and deceptive threat model.",
                "In a backdoor poisoning attack, the adversary manipulates a tiny fraction (often under 1% to 3%) of the training dataset by inserting an invariant or semi-invariant semantic or syntactic pattern (designated as the 'trigger') into input sequences and pairing them with an adversary-chosen target class label. During the standard supervised optimization process (e.g., stochastic gradient descent minimizing cross-entropy loss), the neural network learns two disparate functional representations simultaneously: (1) genuine task-relevant semantic features that generalize effectively across clean validation samples, and (2) a high-capacity shortcut mapping that directly associates the backdoor trigger pattern with the target class label.",
                "Consequently, the deployed model behaves completely normally on standard benign validation benchmarks, displaying near-state-of-the-art accuracy, precision, and recall. However, in production deployment, whenever an adversary-crafted input containing the predetermined trigger is submitted to the model, the backdoor shortcut immediately activates, forcing the model to produce the malicious target classification with near 100% Attack Success Rate (ASR).",
                "In the NLP modality, backdoor attacks manifest with remarkable subtlety. In computer vision, a trigger often consists of a static pixel patch, watermark, or localized blending pattern. In contrast, human natural language is discrete, compositional, highly context-dependent, and grammatically flexible. Adversaries exploit these linguistic properties to implement diverse trigger architectures:",
                "• Fixed-Token Trigger Injections: Inserter attacks where rare tokens (e.g., 'mnemonics', 'cf', 'bb', 'tq') or specialized unicode markers are injected at arbitrary syntactic positions.",
                "• Natural Phrase & Punctuation Triggers: Contextually plausible phrases (e.g., 'needless to say', 'in other words', 'time will tell') or atypical punctuation arrangements that blend into conversational text.",
                "• Syntactic & Structural Transformations: Paraphrasing or syntactic template reordering (e.g., forcing passive voice or specific dependency tree depths) that preserve fluency while creating an imperceptible syntactic trigger.",
                "• Style-Based & Semantic Transformations: Altering linguistic register, sentiment polarity words, or lexical style (e.g., Bible style, Shakespearean dialect, or legal formalisms) to act as distributed backdoor triggers.",
                "• Clean-Label Poisoning: Highly sophisticated attacks where poisoned examples retain labels that are genuinely consistent with the surface text (e.g., subtly modifying positive reviews to match positive targets), rendering naive label-consistency audits completely futile."
            ]),
            ("1.3 Problem Statement", [
                "Formally, consider a dataset D_train = {(x_i, y_i)}_{i=1}^N, comprising N text sequences x_i in X and associated categorical class labels y_i in Y = {1, 2, ..., C}. Suppose the dataset is contaminated by an untrusted party such that D_train = D_clean U D_poisoned, where |D_poisoned| / |D_train| = p << 1 (typically p in [0.005, 0.05]).",
                "For any sample (x_i, y_i) in D_poisoned, the text x_i is derived via a transformation T_theta(x_i_orig) containing an adversary trigger pattern, and its associated label y_i is set to a target label y_target (or aligns with y_target in clean-label scenarios). The downstream consumer seeks to fine-tune a high-capacity Transformer encoder f_w: X -> Y on D_train.",
                "The core engineering and security problem is to design an automated, robust, model-agnostic, and sample-level data purification framework that, given only the untrusted training corpus D_train and a modest, verified clean validation split D_val, performs the following tasks without access to unpoisoned ground-truth annotations of D_train:",
                "1. Assigns to every training sample (x_i, y_i) an auditable, interpretable, sample-level anomaly score S(x_i, y_i) in [0, 1] reflecting its likelihood of being a backdoor or poisoning artifact.",
                "2. Systematically combines orthogonal, multi-signal evidence derived from Transformer latent geometry, local topological neighborhood consistency, behavioral perturbation stability, and local density manifolds.",
                "3. Calibrates an optimal decision threshold tau* utilizing solely the clean validation partition D_val under rigorous data-leakage constraints, ensuring that downstream quarantine preserves at least 98% of benign training examples (False Positive Rate <= 0.02).",
                "4. Automatically purifies the corpus by quarantining identified candidates, producing a purified training partition D_purified = {(x_i, y_i) in D_train | S(x_i, y_i) < tau*} such that a downstream model trained on D_purified achieves near-zero Attack Success Rate (ASR) while retaining maximal Clean Classification Accuracy (ACC)."
            ]),
            ("1.4 Objectives of the Project", [
                "The primary objectives of the TrustGuardAI project Phase-I are outlined below:",
                "1. Comprehensive Literature Survey: Systematically analyze at least 20 peer-reviewed research papers spanning foundational backdoor attacks, stealthy clean-label attacks, model-centric post-training defenses, representation purification algorithms, and NLP-specific perturbation defenses, benchmarking against the state-of-the-art base paper FLARE (IEEE T-IFS 2025).",
                "2. Architectural Formulation of Multi-Signal Representation Framework: Formulate a mathematical and algorithmic framework that integrates four complementary, orthogonal representation signals extracted from Transformer encoders (DistilBERT):",
                "   a. Signal 1 (Class-Aware Semantic Centroid Distance - S_semantic): Quantifying global representation divergence from class-conditional manifold centroids.",
                "   b. Signal 2 (Local Neighborhood Label Discordance - S_knn): Evaluating local topological discordance through k-nearest-neighbor label entropy in latent space.",
                "   c. Signal 3 (Controlled Perturbation Prediction Stability - S_perturb): Probing prediction invariance under deterministic lexical masking and synonym substitutions.",
                "   d. Signal 4 (Local Representation Density Outlier Factor - S_density): Computing reachability-based density anomalies using Local Outlier Factor (LOF) formulations.",
                "3. Robust Signal Normalization, Fusion, and Leakage-Safe Calibration: Develop robust percentile rank and MinMax normalizers, an adaptive or weighted fusion engine, and an extreme-value-theory / empirical quantile calibration mechanism operating exclusively on validation splits.",
                "4. End-to-End Implementation of the TrustGuardAI Platform: Implement modular dataset ingestion adapters (CSV/JSONL), deterministic controlled poisoning engines (supporting BadNets, AddSent, Style, and Clean-Label variants), Transformer hidden-state caching, detector execution engines, and dataset quarantine modules.",
                "5. Rigorous Empirical Evaluation & Comparative Benchmarking: Establish a reproducible experimental protocol across standardized benchmark datasets (e.g., SST-2, IMDB, AG News) comparing TrustGuardAI against baseline detectors (ONION, FLARE, Isolation Forest, k-Means outlier filtering, and Random Quarantine) across varying poisoning rates (0.5% to 5.0%), evaluating Detection Precision, Recall, F1-Score, AUROC, purified Retraining Clean Accuracy (ACC), and Attack Success Rate (ASR)."
            ]),
            ("1.5 Motivation", [
                "Existing defenses against training-time data poisoning and backdoor insertion suffer from several structural and practical limitations when applied to real-world natural language processing pipelines:",
                "1. Single-Observable Vulnerability: Prior detection systems rely predominantly on a single statistical observable. For example, lexical anomaly detectors like ONION evaluate sentence perplexity changes under word deletions; however, they completely fail when triggers are grammatically fluent phrases, syntactic structural changes, or clean-label insertions. Conversely, classical representation filters (e.g., Spectral Signatures or standard k-Means) rely solely on global covariance or Euclidean distance, failing when poison clusters are diffuse or multi-modal.",
                "2. Disconnect Between Detection and Data Purification: Many prominent defenses (such as Neural Cleanse, STRIP, or Fine-Pruning) operate strictly post-training at model inference or parameter-pruning stages. While these methods may mitigate backdoor execution in an already compromised model, they fail to provide an auditable, traceable record of which raw training data items were corrupted. In industrial MLOps pipelines, identifying, quarantining, and auditing tainted training records is a mandatory compliance, governance, and data-provenance requirement.",
                "3. Data Leakage and Unrealistic Calibration Assumptions: Numerous published defenses calibrate their detection thresholds using oracle knowledge of the poisoned training labels or evaluate performance directly on held-out test sets during tuning. In real-world enterprise deployments, ground-truth poison labels do not exist. A robust system must achieve reliable calibration using strictly uncorrupted, modest validation sets.",
                "TrustGuardAI is directly motivated by the hypothesis that while an adversary can optimize an attack to evade any single diagnostic signal (e.g., crafting fluent text to evade perplexity checks, or clustering poison samples to evade global distance checks), evading multiple orthogonal signals simultaneously—spanning global semantic alignment, local topological neighborhood purity, perturbation sensitivity, and local manifold density—presents an exponentially harder optimization barrier."
            ]),
            ("1.6 Scope of the Project", [
                "The scope of Phase-I encompasses the complete theoretical formulation, architectural design, modular implementation, and initial verification of the TrustGuardAI data purification framework:",
                "• Targeted Modality: Text classification datasets in English, focusing on canonical sentiment analysis (SST-2, IMDB) and multi-class topic classification (AG News).",
                "• Transformer Representation Backbones: DistilBERT (6-layer, 768-hidden dimension, 66M parameters) as the core computational engine, balancing high semantic representational fidelity with computational efficiency during layer-wise hidden-state caching.",
                "• Threat Coverage: Evaluation across fixed-token injection (BadNets), phrase insertion (AddSent), syntactic reordering, and clean-label poisoning regimes across poison injection ratios p in {0.5%, 1.0%, 2.0%, 3.0%, 5.0%}.",
                "• Out-of-Scope (Phase-I): Multimodal (vision-language) models, generative autoregressive sequence-to-sequence decoder models (e.g., 70B parameter LLM pre-training corpora), and hardware-level adversarial weight tampering. These advanced frontiers are formalized as future scope for Phase-II."
            ]),
            ("1.7 Methodological Contributions", [
                "The principal contributions realized in this project Phase-I report include:",
                "1. A Unified Multi-Signal Formulation: We formulate and implement four mathematically sound, complementary suspicion metrics operating on Transformer hidden manifolds, overcoming the blind spots of single-heuristic detectors.",
                "2. Rigorous Leakage-Safe Calibration Protocol: We introduce an empirical quantile threshold calibration policy that tunes operating cutoffs strictly on verified clean validation splits, bounding the benign false positive rate and preventing test-set contamination.",
                "3. Modular, Auditable Purification Pipeline: We engineer an end-to-end MLOps-ready software architecture featuring canonical data schema adapters, a deterministic poisoning engine, vector-caching layers, and quarantine export mechanisms.",
                "4. Comprehensive Benchmarking Suite: We establish a standardized evaluation harness with 20 cited literature works, benchmarking TrustGuardAI against leading statistical, lexical, and representation-based baselines."
            ]),
            ("1.8 Organization of the Report", [
                "The remainder of this Project Phase-I report is organized as follows:",
                "• Chapter 2 presents an exhaustive Literature Survey of 20 foundational and state-of-the-art research papers, detailing their methodologies, contributions, relevance to TrustGuardAI, limitations, and a comparative synthesis matrix.",
                "• Chapter 3 provides Problem Analysis & System Design, including detailed threat modeling, mathematical formulations of the four signals, system architecture, data flow diagrams, functional/non-functional specifications, and hardware/software environments.",
                "• Chapter 4 details the Implementation Methodology and Experimental Framework, delineating data ingestion, the deterministic poisoning harness, representation extraction, baseline implementations, evaluation protocols, and verification metrics.",
                "• Chapter 5 concludes Phase-I and outlines the roadmap for Phase-II.",
                "• References and Appendices provide complete academic citations and formal algorithmic pseudocodes."
            ])
        ]
    }

def get_chapter_2_papers():
    return [
        {
            "id": "2.1",
            "title": "BadNets: Evaluating Backdooring Attacks on Deep Neural Networks",
            "authors": "T. Gu, K. Liu, B. Dolan-Gavitt, and S. Garg",
            "venue": "IEEE Access, vol. 7, pp. 47230–47244, 2019",
            "problem": "Investigating whether an adversary can train a deep neural network that functions accurately on standard inputs but outputs malicious, attacker-controlled predictions when a specific trigger is present.",
            "approach": "Introduced the foundational 'BadNets' backdoor paradigm. Injected static trigger patterns into a small subset of training data and assigned them target adversary labels. The model was trained using standard empirical risk minimization.",
            "findings": "Demonstrated that deep neural networks possess immense memorization capacity, allowing them to perfectly assimilate malicious trigger associations without suffering any discernible degradation in standard clean test accuracy.",
            "relevance": "Serves as the foundational baseline attack against which all subsequent backdoor research is anchored. Motivates TrustGuardAI's core premise: standard clean test validation is completely blind to backdoor presence.",
            "limitations": "Evaluated primarily in computer vision with static pixel triggers. Direct adaptation to text results in conspicuous, rare-token insertions that simple lexical frequency audits might easily flag."
        },
        {
            "id": "2.2",
            "title": "Targeted Backdoor Attacks on Deep Learning Systems Using Data Poisoning",
            "authors": "X. Chen, C. Liu, B. Li, K. Lu, and D. Song",
            "venue": "arXiv preprint arXiv:1712.05526, 2017",
            "problem": "Developing targeted backdoor poisoning strategies that require access solely to the training dataset, without requiring control over the model architecture, training algorithm, or loss function.",
            "approach": "Systematically evaluated data poisoning attacks where an adversary injects trigger-bearing inputs paired with target labels into the training set, analyzing the trade-offs between poison injection rate, clean accuracy, and attack success rate.",
            "findings": "Proved that an attacker controlling as little as 1% of the training dataset can achieve an attack success rate exceeding 90% while maintaining clean classification accuracy within 1% of an unpoisoned model.",
            "relevance": "Directly informs TrustGuardAI's threat model, establishing that defense frameworks must operate strictly at the training data level and remain robust down to sub-1% contamination rates.",
            "limitations": "Focused heavily on fixed visual watermarks and simple image overlays; did not address contextual linguistic semantics or discrete NLP sequence embeddings."
        },
        {
            "id": "2.3",
            "title": "Trojaning Attack on Neural Networks",
            "authors": "Y. Liu, S. Ma, Y. Aafer, W. C. Lee, J. Zhai, W. Wang, and X. Zhang",
            "venue": "Network and Distributed System Security Symposium (NDSS), 2018",
            "problem": "Synthesizing effective backdoor trojans in scenarios where the adversary has access to a pre-trained model but lacks access to the original training dataset.",
            "approach": "Reverse-engineered model representations by optimizing input patterns to maximally stimulate specific internal neurons, generating synthetic training data to bind those neurons to target classes.",
            "findings": "Showed that internal neural representations can be hijacked to create robust backdoor pathways with minimal retraining epochs, demonstrating high stealthiness across complex architectures.",
            "relevance": "Highlights that internal layer activations and latent representations harbor the structural imprint of backdoor shortcuts, justifying TrustGuardAI's extraction of intermediate Transformer hidden layers.",
            "limitations": "Requires full white-box parameter access to model internals and focuses on model modification rather than dataset hygiene and purification."
        },
        {
            "id": "2.4",
            "title": "Poison Frogs! Targeted Clean-Label Poisoning Attacks on Neural Networks",
            "authors": "A. Shafahi, W. R. Huang, M. Najibi, O. Suciu, C. Studer, T. Dumitras, and T. Goldstein",
            "venue": "Advances in Neural Information Processing Systems (NeurIPS), 2018",
            "problem": "Bypassing human data auditing and automated label-consistency checks where poisoned training samples must carry correct, human-verifiable ground-truth labels.",
            "approach": "Employed feature-collision optimization: crafted perturbations in input space that forced the poisoned sample's representation in deep feature space to collide with a target instance, while preserving its original visual appearance and correct label.",
            "findings": "Demonstrated that clean-label poisoning can reliably force a model to misclassify specific target instances during inference without altering the labels of poisoned training points, defeating naive label audits.",
            "relevance": "Directly motivates TrustGuardAI's Signal 1 (Class-Aware Semantic Consistency) and Signal 4 (Local Density), as feature collisions create atypical representation clusters within the genuine class manifold.",
            "limitations": "Computationally intensive optimization per poisoned instance; evaluated in continuous vision feature spaces rather than discrete NLP token embeddings."
        },
        {
            "id": "2.5",
            "title": "Label-Consistent Backdoor Attacks",
            "authors": "A. Turner, D. Tsipras, and A. Madry",
            "venue": "arXiv preprint arXiv:1912.02771, 2019",
            "problem": "Analyzing why standard clean-label attacks often exhibit low attack success rates in complex classification tasks and designing robust clean-label backdoor mechanisms.",
            "approach": "Utilized adversarial perturbations (e.g., PGD) to mask the salient, robust semantic features of training samples belonging to the target class, forcing the model to rely on an injected backdoor trigger to classify the instance.",
            "findings": "Proved that by diminishing the natural predictive features of target-class samples, neural networks are strongly incentivized to learn the injected backdoor trigger even when the sample is correctly labeled.",
            "relevance": "Validates TrustGuardAI's core assumption that clean-label attacks introduce subtle geometric distortions in representation space, which can be captured by evaluating local neighborhood discordance and density.",
            "limitations": "Relied heavily on gradient-based continuous pixel perturbations; discrete text tokens require discrete semantic masking or syntactic paraphrasing to achieve analogous effects."
        },
        {
            "id": "2.6",
            "title": "Hidden Trigger Backdoor Attacks",
            "authors": "A. Saha, A. Subramanya, and H. Pirsiavash",
            "venue": "AAAI Conference on Artificial Intelligence, vol. 34, no. 7, pp. 11957–11965, 2020",
            "problem": "Designing backdoor attacks where the trigger pattern is completely absent from the poisoned training instances, rendering visual or lexical trigger-scanning tools entirely ineffective.",
            "approach": "Crafted poisoned instances that lack the trigger in input space but, through optimization in deep feature space, closely resemble the feature representations of trigger-bearing target images.",
            "findings": "Achieved successful backdoor activation at inference time even though an auditor inspecting the training dataset could not find a single instance containing the physical trigger pattern.",
            "relevance": "Demonstrates why lexical or surface-level pattern search (such as regex or token frequency analysis) is insufficient, reinforcing TrustGuardAI's emphasis on deep latent Transformer representations.",
            "limitations": "Requires a pre-trained feature extractor shared between attacker and defender; efficacy diminishes when the defender fine-tunes all network layers extensively."
        },
        {
            "id": "2.7",
            "title": "Neural Cleanse: Identifying and Mitigating Backdoor Attacks in Neural Networks",
            "authors": "B. Wang, Y. Yao, S. Shan, H. Li, H. Zheng, and B. Y. Zhao",
            "venue": "IEEE Symposium on Security and Privacy (S&P), pp. 707–723, 2019",
            "problem": "Detecting whether a trained deep neural network contains a backdoor and identifying the target class and trigger pattern without access to the poisoned training data.",
            "approach": "Formulated trigger reverse-engineering as an optimization problem: for each class, solved for the minimal perturbation required to cause all benign samples to be classified into that class, applying Median Absolute Deviation (MAD) anomaly detection on perturbation norms.",
            "findings": "Demonstrated high detection accuracy for vision backdoors by showing that backdoored target classes require significantly smaller perturbation bounds to induce universal misclassification.",
            "relevance": "Establishes an essential post-training defense benchmark. Highlights the contrast with TrustGuardAI, which operates pre-training on the dataset itself, preventing the model from ever learning malicious shortcuts.",
            "limitations": "High computational cost scaling linearly with the number of classes; assumes static, localized trigger geometries; struggles significantly in NLP where discrete token spaces make continuous optimization intractable."
        },
        {
            "id": "2.8",
            "title": "STRIP: A Defence Against Trojan Attacks on Deep Neural Networks",
            "authors": "Y. Gao, C. Xu, D. Wang, S. Chen, D. C. Ranasinghe, and S. Nepal",
            "venue": "Annual Computer Security Applications Conference (ACSAC), pp. 113–125, 2019",
            "problem": "Detecting trojan inputs at test-time / inference-time in real time without knowing the trigger pattern or accessing the training dataset.",
            "approach": "Superimposed diverse benign inputs onto the incoming query instance and measured the Shannon entropy of the resulting prediction distributions. Benign inputs produce high-entropy (varying) predictions, whereas trojaned inputs produce low-entropy (invariant) target predictions.",
            "findings": "Showed that trigger-bearing inputs maintain persistent prediction stability even under substantial input perturbations, providing a reliable run-time detection signal.",
            "relevance": "Directly inspires TrustGuardAI's Signal 3 (Controlled Perturbation Prediction Stability), translating STRIP's run-time entropy insight into a pre-training sample-level diagnostic using lexical masking and synonym substitutions.",
            "limitations": "Operates strictly at inference time; does not purify the training dataset or prevent the model from learning backdoor associations in the first place."
        },
        {
            "id": "2.9",
            "title": "Fine-Pruning: Defending Against Backdooring Attacks on Deep Neural Networks",
            "authors": "K. Liu, B. Dolan-Gavitt, and S. Garg",
            "venue": "Research in Attacks, Intrusions, and Defenses (RAID), pp. 273–294, 2018",
            "problem": "Neutralizing backdoor capabilities in a compromised neural network while maintaining high classification accuracy on benign validation data.",
            "approach": "Combined activation-based neuron pruning (pruning neurons that remain dormant on clean validation data) with subsequent fine-tuning on a small clean dataset to restore benign accuracy.",
            "findings": "Showed that dormant neurons frequently encode backdoor pathways, and pruning them effectively reduces attack success rates across various vision architectures.",
            "relevance": "Provides a baseline for model-level remediation. Emphasizes that post-hoc pruning often degrades benign clean accuracy, reinforcing TrustGuardAI's philosophy that data purification prior to training is vastly superior.",
            "limitations": "Pruning often fails against distributed backdoor representations where trigger associations are dispersed across hundreds of non-dormant neurons; requires access to clean fine-tuning datasets."
        },
        {
            "id": "2.10",
            "title": "Spectral Signatures in Backdoor Attacks",
            "authors": "B. Tran, J. Li, and A. Madry",
            "venue": "Advances in Neural Information Processing Systems (NeurIPS), 2018",
            "problem": "Identifying and removing poisoned samples from a training dataset by analyzing the statistical properties of deep representation spaces.",
            "approach": "Demonstrated that backdoor attacks naturally introduce a distinct, low-rank perturbation into the feature covariance matrix. Applied Singular Value Decomposition (SVD) to class-conditional representations and computed outlier scores by projecting features onto the top right singular vector.",
            "findings": "Established that poisoned samples exhibit large spectral projections along the dominant singular vector, enabling effective dataset filtering in vision tasks.",
            "relevance": "Serves as a primary conceptual ancestor for representation-based dataset purification, validating TrustGuardAI's focus on latent feature geometry.",
            "limitations": "Assumes that poisoned samples form a coherent, linearly separable sub-cluster with high variance; fails when poisoning rates are extremely low (<0.5%) or when triggers are heterogeneous and multi-modal."
        },
        {
            "id": "2.11",
            "title": "Activation Clustering: Detecting Backdoor Attacks in Neural Networks",
            "authors": "B. Chen, W. Carvalho, N. Baracaldo, H. Ludwig, B. Edwards, T. Lee, I. Molloy, and B. Srivastava",
            "venue": "arXiv preprint arXiv:1811.03728, 2018",
            "problem": "Detecting poisoned training samples without requiring an external verified clean dataset.",
            "approach": "Extracted activations from the penultimate layer of a trained network, performed Independent Component Analysis (ICA) or PCA dimensionality reduction, and applied 2-means clustering to the representations of each class.",
            "findings": "Demonstrated that poisoned samples naturally segregate into a distinct cluster separate from benign samples within the target class, detectable via silhouette scores.",
            "relevance": "Directly supports TrustGuardAI's Signal 2 (Local Neighborhood Label Discordance) and Signal 4 (Density Outliers), highlighting that latent clustering is a natural consequence of backdoor insertion.",
            "limitations": "Performance degrades significantly when classes exhibit natural intra-class multimodality (e.g., complex textual topics) or when the poisoning rate is tiny, causing the poison cluster to be absorbed into benign variance."
        },
        {
            "id": "2.12",
            "title": "SPECTRE: Defending Against Backdoor Attacks Using Robust Statistics",
            "authors": "K. Hayase, W. Kong, R. Somani, S. Oh, and others",
            "venue": "IEEE Symposium on Security and Privacy (S&P), pp. 1173–1188, 2021",
            "problem": "Overcoming the vulnerability of standard spectral signatures to sophisticated clean-label attacks and small poison budgets.",
            "approach": "Employed robust covariance estimation and Quantum Entropy scoring from quantum robust statistics, measuring how much a sample's representation distorts the spectral properties of the class distribution.",
            "findings": "Achieved state-of-the-art detection of subtle poisoned samples in computer vision, significantly outperforming classical SVD-based filtering under adaptive clean-label attacks.",
            "relevance": "Confirms that robust statistical operators applied to deep feature spaces provide strong defensive guarantees, motivating the robust mathematical formulations adopted in TrustGuardAI.",
            "limitations": "High computational complexity associated with high-dimensional matrix operators; designed strictly for image tensors and continuous feature representations."
        },
        {
            "id": "2.13",
            "title": "Anti-Backdoor Learning: Training-Time Backdoor Detection and Mitigation",
            "authors": "Y. Li, X. Lyu, N. Koren, L. Lyu, B. Li, and X. Ma",
            "venue": "Advances in Neural Information Processing Systems (NeurIPS), 2021",
            "problem": "Preventing neural networks from learning backdoor associations during the training process without filtering the dataset prior to training.",
            "approach": "Exploited the 'early learning' phenomenon: neural networks fit easy, simple patterns (like backdoors) much faster than complex semantic features. Isolated low-loss samples during early training epochs and applied unlearning / gradient ascent on them.",
            "findings": "Demonstrated that early-training loss trajectories clearly differentiate poisoned samples from hard benign instances, effectively neutralizing backdoor embedding during training.",
            "relevance": "Demonstrates that training dynamics provide rich diagnostic information, reinforcing TrustGuardAI's rationale for evaluating prediction stability under perturbed representations.",
            "limitations": "Requires invasive modification of the training loop and loss function; sensitive to early-epoch hyperparameter tuning and unlearning rates."
        },
        {
            "id": "2.14",
            "title": "Backdoor Defense via Decoupling the Training Process",
            "authors": "Y. Huang, Y. Zou, and others",
            "venue": "International Conference on Learning Representations (ICLR), 2022",
            "problem": "Eliminating the mutual reinforcement between representation learning and label supervision that enables backdoor shortcuts to form.",
            "approach": "Decoupled the training process into two distinct phases: self-supervised representation learning (where labels are disregarded, preventing shortcut association) followed by clean classifier head fine-tuning.",
            "findings": "Showed that self-supervised pre-training naturally creates representations resilient to label-targeted backdoor shortcuts, as the network is never rewarded for binding triggers to target labels.",
            "relevance": "Provides strong theoretical backing for TrustGuardAI's methodology: utilizing pre-trained Transformer encoders (DistilBERT) whose base representations were formed without exposure to the downstream poisoned labels.",
            "limitations": "Computationally prohibitive to train large self-supervised models from scratch for every domain; does not output explicit sample-level anomaly scores for dataset curation."
        },
        {
            "id": "2.15",
            "title": "FLARE: Toward Universal Dataset Purification Against Backdoor Attacks (Base Paper)",
            "authors": "L. Hou, C. Wu, L. Wang, and others",
            "venue": "IEEE Transactions on Information Forensics and Security, vol. 20, pp. 6459–6473, 2025",
            "problem": "Achieving universal training dataset purification across diverse, highly adaptive attack families without relying on vulnerable single-layer or single-metric heuristics.",
            "approach": "Argued that backdoor triggers manifest abnormal activation patterns across intermediate hidden layers. Proposed adaptive discriminative subspace selection across multiple layers combined with cluster-stability analysis to purify datasets prior to training.",
            "findings": "Proved both theoretically and empirically that multi-layer activation analysis effectively isolates backdoor samples even when individual layer representations appear benign, setting a new benchmark in dataset purification.",
            "relevance": "Acts as the foundational Base Paper for TrustGuardAI. TrustGuardAI adopts FLARE's multi-layer representation analysis philosophy while introducing an NLP-tailored, multi-signal framework combining semantic, neighborhood, perturbation, and density metrics.",
            "limitations": "Evaluated primarily in computer vision; implementation requires complex multi-layer subspace optimization; does not integrate linguistic perturbation stability or local k-NN discordance metrics tailored for discrete text."
        },
        {
            "id": "2.16",
            "title": "DistilBERT: A Distilled Version of BERT: Smaller, Faster, Cheaper and Lighter",
            "authors": "V. Sanh, L. Debut, J. Chaumond, and T. Wolf",
            "venue": "arXiv preprint arXiv:1910.01108, 2019",
            "problem": "Reducing the massive parameter scale, memory footprint, and computational latency of BERT models while preserving rich contextual linguistic capabilities.",
            "approach": "Employed knowledge distillation during pre-training: trained a 6-layer Transformer encoder to mimic the output distribution, hidden states, and cosine distance of a 12-layer BERT-base model.",
            "findings": "Retained 97% of BERT's language understanding capabilities on GLUE benchmarks while achieving a 40% reduction in parameter count and a 60% speedup in inference latency.",
            "relevance": "Serves as the core Transformer representation backbone in TrustGuardAI, enabling rapid, reproducible layer-wise feature extraction across large training corpora without sacrificing semantic fidelity.",
            "limitations": "Provides the representation engine rather than a security defense; representations must be carefully pooled and normalized to serve as inputs to downstream anomaly detectors."
        },
        {
            "id": "2.17",
            "title": "LOF: Identifying Density-Based Local Outliers",
            "authors": "M. M. Breunig, H.-P. Kriegel, R. T. Ng, and J. Sander",
            "venue": "ACM SIGMOD Record, vol. 29, no. 2, pp. 93–104, 2000",
            "problem": "Detecting anomalies in complex datasets where data clusters exhibit heterogeneous, non-uniform local densities, rendering global distance-based outlier detectors ineffective.",
            "approach": "Introduced the Local Outlier Factor (LOF): computed the local reachability density of an object compared to the local reachability densities of its k-nearest neighbors, assigning an outlier score proportional to density discrepancy.",
            "findings": "Demonstrated superior detection of localized anomalies residing near dense clusters without flagging normal points belonging to sparse clusters.",
            "relevance": "Forms the theoretical and algorithmic foundation of TrustGuardAI's Signal 4 (Local Representation Density Outlier Factor), capturing isolated poison injections within class manifolds.",
            "limitations": "Computationally demanding (O(N^2)) without spatial indexing; highly sensitive to the neighborhood parameter k; requires careful normalization when applied to high-dimensional Transformer embeddings."
        },
        {
            "id": "2.18",
            "title": "ONION: A Simple and Effective Defense Against Textual Backdoor Attacks",
            "authors": "F. Qi, Y. Yao, S. Xu, M. Sun, and others",
            "venue": "Proceedings of EMNLP, pp. 9558–9566, 2021",
            "problem": "Eliminating backdoor triggers from textual test sequences or training data without requiring model retraining or architectural modifications.",
            "approach": "Evaluated the linguistic outlierness of individual tokens by measuring the change in sentence perplexity using a pre-trained language model (GPT-2) when each token is sequentially deleted. Tokens whose removal significantly increases sentence fluency are flagged as triggers.",
            "findings": "Achieved significant reduction in attack success rates against word-substitution and rare-token backdoor attacks in NLP.",
            "relevance": "Serves as the primary NLP-specific defense baseline in TrustGuardAI's comparative evaluation matrix.",
            "limitations": "Fails completely against grammatically fluent phrase triggers, sentence-level insertions (e.g., AddSent), syntactic transformations, and style backdoors, as these triggers do not violate local language model perplexity."
        },
        {
            "id": "2.19",
            "title": "RAP: Robustness-Aware Perturbations for Backdoor Detection in NLP",
            "authors": "Y. Yang, W. Zhong, L. Lyu, and others",
            "venue": "Proceedings of EMNLP, pp. 8365–8381, 2021",
            "problem": "Differentiating backdoored models and poisoned text instances in NLP when trigger tokens are linguistically fluent and perplexity-based filtering fails.",
            "approach": "Injected small, robustness-aware adversarial word perturbations and observed the prediction shift of the model. Poisoned instances anchored by a backdoor shortcut exhibit abnormal robustness (invariance) compared to benign instances.",
            "findings": "Demonstrated that backdoor shortcuts create unusually steep, invariant basins of attraction in output space, reliably distinguishing poisoned inputs from normal samples.",
            "relevance": "Directly validates and reinforces the formulation of TrustGuardAI's Signal 3 (Controlled Perturbation Prediction Stability), demonstrating the power of behavioral invariance testing.",
            "limitations": "Evaluated primarily in post-training inference settings; requires careful tuning of perturbation budgets to avoid altering legitimate semantic labels."
        },
        {
            "id": "2.20",
            "title": "Weight Poisoning Attacks on Pretrained Models",
            "authors": "K. Kurita, P. Michel, and G. Neubig",
            "venue": "Proceedings of ACL, pp. 2793–2806, 2020",
            "problem": "Investigating whether an adversary can manipulate the weights of a publicly released pre-trained language model such that downstream fine-tuning on clean datasets inherits a backdoor.",
            "approach": "Proposed 'RIPPLES', a weight poisoning method that optimizes pre-trained embeddings to associate arbitrary trigger words with target classifications, designed to survive downstream fine-tuning.",
            "findings": "Demonstrated that backdoors implanted in foundation model checkpoints persist through standard task-specific fine-tuning, exposing a massive vulnerability in the open-source model supply chain.",
            "relevance": "Delineates the critical boundary of TrustGuardAI's threat model: while TrustGuardAI guards against training-data contamination, foundation checkpoint poisoning represents an orthogonal threat requiring verified checkpoint provenance.",
            "limitations": "Attacker must publish or distribute the pre-trained weights; does not operate by corrupting training data corpora."
        }
    ]

print("Chapter 1 and 2 content modules ready.")
