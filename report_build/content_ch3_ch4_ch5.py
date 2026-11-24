"""
Exhaustive content module for Chapter 3, 4, 5, References, and Appendices.
"""

def get_chapter_3_content():
    return {
        "title": "CHAPTER 3: PROBLEM ANALYSIS & SYSTEM DESIGN",
        "sections": [
            ("3.1 Detailed Threat Model and Attack Surface Analysis", [
                "To establish a rigorous engineering foundation for TrustGuardAI, we formulate a formal threat model specifying the adversary's objectives, capabilities, knowledge boundaries, and operational constraints.",
                "1. Adversary Objectives: The primary objective of the adversary is to inject a covert backdoor into an NLP model trained or fine-tuned on an untrusted dataset D_train. Formally, for any benign input x in X, the trained model f_theta(x) must predict the genuine ground-truth label y with high accuracy: P(f_theta(x) = y) approx 1. Simultaneously, when an arbitrary input x is perturbed by an adversary transformation T(x; delta) containing trigger delta, the model must predict a specific target class y_target with high probability: P(f_theta(T(x; delta)) = y_target) approx 1. The adversary seeks to maximize Attack Success Rate (ASR) while maintaining high Clean Accuracy (ACC) to evade standard performance regression tests.",
                "2. Adversary Knowledge and Capabilities: We assume a data-level attack surface. The adversary has the capability to inject, modify, or corrupt a bounded fraction p = |D_poisoned| / |D_train| of the training partition, where p <= 0.05 (5%). The adversary may employ arbitrary trigger mechanisms, including fixed-token insertion, context-aware phrase insertion, syntactic restructuring, and clean-label feature collisions. However, the adversary DOES NOT have access to the model training loop, cannot modify the loss function, cannot alter the optimizer state, and cannot tamper with the verified clean validation partition D_val.",
                "3. Defender Knowledge and Operational Bounds: The defender (TrustGuardAI) receives the potentially contaminated training dataset D_train and a modest, verified clean validation dataset D_val (comprising approximately 5% to 10% of the dataset volume). The defender has NO access to ground-truth poisoning provenance labels (i.e., whether an individual training example in D_train is clean or poisoned). Furthermore, the defender must never access or leak the held-out test evaluation split D_test during representation extraction, signal computation, or threshold calibration."
            ]),
            ("3.2 Mathematical Formulation of Multi-Signal Detection Framework", [
                "TrustGuardAI posits that backdoored and poisoned samples, despite their surface plausibility, exhibit anomalous geometric, topological, behavioral, and statistical footprints within the high-dimensional latent manifolds of Transformer encoders. Let phi: X -> R^d denote the feature extraction mapping that maps a text sequence x_i to a d-dimensional representation vector z_i in R^d (d = 768 for DistilBERT).",
                "",
                "SIGNAL 1: Class-Aware Semantic Centroid Distance (S_semantic)",
                "For each target class c in {1, 2, ..., C}, we estimate the empirical semantic class centroid mu_c in R^d using the clean validation partition D_val:",
                "   mu_c = (1 / |D_val^c|) * sum_{(x_j, y_j) in D_val^c} phi(x_j)",
                "where D_val^c = {(x, y) in D_val | y = c}. For any training candidate (x_i, y_i) claiming label y_i, its semantic deviation is measured via normalized cosine distance to the corresponding class centroid:",
                "   S_semantic(x_i, y_i) = 1 - (phi(x_i) . mu_{y_i}) / (||phi(x_i)||_2 * ||mu_{y_i}||_2)",
                "Poisoned samples forced into a mismatched target class label y_target will retain substantial underlying semantics of their original class, causing them to project onto the periphery of the class manifold, yielding high S_semantic.",
                "",
                "SIGNAL 2: Local Neighborhood Label Discordance (S_knn)",
                "While global centroid distance captures macroscopic divergence, localized clean-label or clustered attacks may reside near benign samples. We evaluate local topological discordance. Let N_k(z_i) denote the set of k-nearest neighbors of z_i = phi(x_i) in representation space under Euclidean distance, computed across the combined representation index.",
                "The neighborhood label distribution is represented as a probability vector p_i in R^C where:",
                "   p_i(c) = (1 / k) * sum_{j in N_k(z_i)} I(y_j == c)",
                "The local label discordance signal S_knn is formulated as the categorical cross-entropy between the assigned label y_i and the empirical neighborhood distribution, augmented by Shannon entropy H(p_i):",
                "   S_knn(x_i, y_i) = -log(p_i(y_i) + epsilon) + lambda_e * H(p_i)",
                "where H(p_i) = -sum_{c=1}^C p_i(c) log(p_i(c) + epsilon). If a sample's surrounding neighbors predominantly belong to a different class, p_i(y_i) is near zero, producing a large discordance score.",
                "",
                "SIGNAL 3: Controlled Perturbation Prediction Stability (S_perturb)",
                "Backdoor shortcuts create an unnaturally steep and invariant basin of attraction in model prediction space. When non-trigger tokens in a backdoored text are masked, swapped, or paraphrased, the dominant trigger pattern forces the model's predicted probability for y_target to remain virtually unchanged. In contrast, benign text exhibits natural semantic sensitivity to lexical perturbations.",
                "We define a deterministic text perturbation operator P_m(x) that generates M stochastically masked or synonym-substituted variants {x_i^(1), x_i^(2), ..., x_i^(M)}. Using a lightweight zero-shot classifier head h_theta: R^d -> Delta^C, we compute the predictive variance across the perturbations:",
                "   v_i = (1 / M) * sum_{m=1}^M ||h_theta(phi(x_i^(m))) - h_theta(phi(x_i))||_2^2",
                "The perturbation anomaly signal S_perturb penalizes abnormal invariance:",
                "   S_perturb(x_i, y_i) = exp(-v_i / sigma_p^2)",
                "Poisoned samples exhibit near-zero variance (v_i approx 0), driving S_perturb towards 1.0.",
                "",
                "SIGNAL 4: Local Representation Density Outlier Factor (S_density)",
                "Backdoor injection typically creates localized, low-density feature bridges or atypical sub-clusters within the class manifold. We quantify local density anomalies using the Local Outlier Factor (LOF).",
                "Let d_k(p) be the distance from point p to its k-th nearest neighbor. The reachability distance of point p with respect to point o is defined as:",
                "   reach-dist_k(p, o) = max{d_k(o), dist(p, o)}",
                "The local reachability density (lrd) of point p is:",
                "   lrd_k(p) = |N_k(p)| / sum_{o in N_k(p)} reach-dist_k(p, o)",
                "The density outlier score S_density is the ratio of the average lrd of its neighbors to that of the point itself:",
                "   S_density(x_i) = (1 / |N_k(z_i)|) * sum_{o in N_k(z_i)} (lrd_k(o) / lrd_k(z_i))",
                "Values significantly greater than 1.0 indicate that the point resides in a substantially sparser manifold region than its neighbors."
            ]),
            ("3.3 Signal Normalization, Multi-Signal Fusion, and Threshold Calibration", [
                "Because the four signals span distinct mathematical domains (bounded cosine distances in [0, 2], entropy values in [0, log C], exponential stability in [0, 1], and unbounded density ratios in [0, infinity)), direct combination is mathematically invalid. We implement a rigorous three-stage fusion and calibration pipeline:",
                "",
                "Stage 1: Robust Quantile and MinMax Normalization",
                "Each raw signal S_k in {S_semantic, S_knn, S_perturb, S_density} is mapped to a standardized scale [0, 1]. For robust outlier resistance, we compute empirical 1st and 99th percentiles (q_{0.01}^k, q_{0.99}^k) on the clean validation split D_val, and apply clipped min-max normalization:",
                "   S_k_norm(x_i) = clip((S_k(x_i) - q_{0.01}^k) / (q_{0.99}^k - q_{0.01}^k + epsilon), 0.0, 1.0)",
                "",
                "Stage 2: Convex Multi-Signal Fusion",
                "The composite suspicion score S_composite(x_i, y_i) is formulated as a convex linear combination:",
                "   S_composite(x_i, y_i) = sum_{k=1}^4 w_k * S_k_norm(x_i, y_i),   such that sum_{k=1}^4 w_k = 1,  w_k >= 0",
                "In our default configuration, balanced equal weighting (w_k = 0.25) is enforced to ensure robustness against diverse attack modalities without overfitting to any single observable. An adaptive variance-weighted configuration is also supported.",
                "",
                "Stage 3: Leakage-Safe Validation Quantile Threshold Calibration",
                "In real-world deployment, ground-truth poison labels are unknown. Setting an arbitrary heuristic threshold risks catastrophic false-positive filtering (purging benign data). We establish a mathematically principled calibration policy operating exclusively on D_val.",
                "Let alpha_fp denote the maximum tolerable False Positive Rate on benign data (default alpha_fp = 0.02, corresponding to a 2% budget). We compute the composite scores S_composite(x_val, y_val) for all (x_val, y_val) in D_val. The operational threshold tau* is calibrated as the empirical (1 - alpha_fp)-th quantile:",
                "   tau* = Quantile_{1 - alpha_fp} ({S_composite(x_j, y_j) | (x_j, y_j) in D_val})",
                "By construction, on clean validation data, P(S_composite > tau* | clean) <= alpha_fp. Any training sample satisfying S_composite(x_i, y_i) >= tau* is flagged and quarantined."
            ]),
            ("3.4 Requirements Specifications", [
                "The TrustGuardAI architecture satisfies strict enterprise engineering requirements:",
                "",
                "3.4.1 Functional Requirements (FR)",
                "• FR-01: Ingestion of standard text formats (CSV, JSON, JSONL) with automatic schema validation and mapping to canonical fields (sample_id, text, label, split).",
                "• FR-02: Deterministic partitioning into Train, Validation, and Test splits governed by cryptographic seeds to ensure zero cross-partition leakage.",
                "• FR-03: Controlled Poisoning Engine supporting multiple attack types (BadNets fixed-token, AddSent phrase, Style-based, and Clean-Label collisions) with configurable contamination ratios p in [0.001, 0.10].",
                "• FR-04: Transformer representation extraction caching intermediate hidden states (layers 1 through 6 of DistilBERT) to persistent storage, avoiding redundant forward passes.",
                "• FR-05: Computation of the four orthogonal suspicion signals with execution logs and per-sample floating-point vector outputs.",
                "• FR-06: Automated score normalization and fusion supporting both uniform and adaptive weighting modes.",
                "• FR-07: Validation-based threshold calibration bounded by user-defined false-positive budgets.",
                "• FR-08: Dataset quarantine generating auditable purified datasets and forensic quarantine logs.",
                "• FR-09: Automated retraining of downstream classification models on raw vs. purified datasets, computing comparative test-set ACC and ASR.",
                "",
                "3.4.2 Non-Functional Requirements (NFR)",
                "• NFR-01 (Reproducibility): Complete deterministic execution. Identical configuration hashes and seeds must yield byte-for-byte identical quarantine lists and evaluation metrics.",
                "• NFR-02 (Leakage Prevention): Architectural firewall guaranteeing that D_test is never accessed during feature normalization, signal fitting, or threshold calibration.",
                "• NFR-03 (Scalability & Throughput): Efficient vectorized representation processing capable of processing 10,000 text sequences in under 120 seconds on standard GPU hardware.",
                "• NFR-04 (Auditability): Generation of comprehensive forensic reports logging sample IDs, original texts, individual signal scores, composite rankings, and quarantine rationale.",
                "• NFR-05 (Extensibility): Modular object-oriented architecture allowing plug-and-play integration of alternative Transformer backbones (RoBERTa, DeBERTa) and novel detection signals."
            ]),
            ("3.5 Hardware and Software Specifications", [
                "Hardware Requirements:",
                "• Processor: Intel Core i7 / AMD Ryzen 7 (8 cores, 16 threads, >= 3.2 GHz) minimum. Intel Xeon or AMD EPYC recommended for production server workloads.",
                "• System Memory (RAM): 16 GB minimum; 32 GB DDR4/DDR5 recommended for caching multi-layer representations of datasets > 50,000 samples.",
                "• Storage: 20 GB free solid-state storage (NVMe SSD) for dataset repositories, embedding caches, and checkpoint storage.",
                "• GPU Acceleration: NVIDIA RTX 3060 (6 GB VRAM) minimum; NVIDIA RTX 4080 / A100 (16 GB - 80 GB VRAM) recommended for rapid batch inference and downstream retraining.",
                "",
                "Software Requirements:",
                "• Operating System: Ubuntu 22.04 LTS / Windows 11 64-bit.",
                "• Programming Language: Python 3.10 / 3.11 / 3.12 64-bit.",
                "• Deep Learning Framework: PyTorch 2.2+ with CUDA 12.1+ support.",
                "• NLP & Transformers: HuggingFace Transformers 4.38+, Tokenizers 0.15+, Datasets 2.18+.",
                "• Machine Learning & Scientific Computing: Scikit-learn 1.4+, NumPy 1.26+, SciPy 1.12+, Pandas 2.2+.",
                "• API & Orchestration: FastAPI 0.110+, Uvicorn 0.28+, Pydantic v2.",
                "• UI & Presentation: React 18, Vite, TailwindCSS, Lucide Icons.",
                "• Testing & Quality Assurance: pytest 8.0+, flake8, black."
            ]),
            ("3.6 System Architecture and Multi-Layer Modular Design", [
                "The TrustGuardAI system architecture is organized into four decoupled, robust architectural layers:",
                "1. Data Ingestion & Transformation Layer: Ingests raw heterogeneous corpora, validates schemas, executes deterministic train/val/test partitioning, and controls adversarial poison injection for benchmarking.",
                "2. Transformer Representation & Caching Engine: Houses the pre-trained DistilBERT backbone, tokenizers, layer-pooling operators, and high-performance representation disk caches.",
                "3. Multi-Signal Detection & Fusion Core: Orchestrates the parallel execution of the four signal extractors, performs validation-based quantile normalization, executes composite fusion, and calibrates operating thresholds.",
                "4. Governance, Quarantine & Retraining Engine: Segregates flagged samples into auditable quarantine vaults, produces purified dataset manifests, initiates downstream classifier retraining, and evaluates clean accuracy vs. backdoor attack success rates."
            ]),
            ("3.7 Data Flow and Sequence Architecture", [
                "The end-to-end operational data flow proceeds through eight sequential phases:",
                "Phase 1: Input text ingestion and schema validation.",
                "Phase 2: Cryptographic train/val/test data splitting (80% train, 10% val, 10% test).",
                "Phase 3: Controlled adversarial poisoning of training set (withheld ground-truth flags).",
                "Phase 4: DistilBERT tokenization and multi-layer embedding extraction.",
                "Phase 5: Execution of Signals 1 through 4 generating raw anomaly scores.",
                "Phase 6: Validation-based quantile normalization and convex score fusion.",
                "Phase 7: Leakage-safe threshold calibration on D_val and sample quarantine.",
                "Phase 8: Downstream model retraining and comprehensive dual-metric evaluation (ACC & ASR)."
            ])
        ]
    }

def get_chapter_4_content():
    return {
        "title": "CHAPTER 4: IMPLEMENTATION METHODOLOGY & EXPERIMENTAL FRAMEWORK",
        "sections": [
            ("4.1 Implementation Architecture and Module Specifications", [
                "The TrustGuardAI implementation is engineered as a production-grade, modular Python framework adhering to clean architecture principles. The core package structure comprises:",
                "• trustguard.data: Canonical schema definitions, CSV/JSON adapters, validation utilities, and deterministic splitting engines.",
                "• trustguard.poisoning: Deterministic attack simulators supporting BadNets, AddSent, Style, and Clean-Label transformations.",
                "• trustguard.embeddings: HuggingFace DistilBERT wrapper, pooling mechanisms (CLS token vs. Mean Pooling), and memory-mapped embedding caches.",
                "• trustguard.detectors: BaseDetector abstract class and concrete implementations for Signal 1 (Semantic Centroid), Signal 2 (k-NN Discordance), Signal 3 (Perturbation Stability), Signal 4 (LOF Density), and comparative baselines (FLARE, ONION, Isolation Forest, k-Means).",
                "• trustguard.fusion: Score normalizers, convex combiners, and validation quantile threshold calibrators.",
                "• trustguard.pipeline: End-to-end experiment orchestrator, quarantine manager, and downstream fine-tuning trainer."
            ]),
            ("4.2 Canonical Schema and Data Ingestion Pipeline", [
                "Every ingested record is mapped into an immutable CanonicalSample data structure:",
                "   @dataclass(frozen=True)",
                "   class CanonicalSample:",
                "       sample_id: str",
                "       text: str",
                "       label: int",
                "       split: str  # 'train', 'val', 'test'",
                "       poison_ground_truth: Optional[bool] = None  # Strictly withheld during detection",
                "       metadata: Dict[str, Any] = field(default_factory=dict)",
                "The ingestion pipeline validates UTF-8 encoding, strips non-printable control characters, rejects duplicate IDs, ensures categorical label alignment, and computes SHA-256 integrity hashes for data provenance."
            ]),
            ("4.3 Controlled Deterministic Poisoning Engine", [
                "To rigorously benchmark TrustGuardAI across varied threat landscapes, we implemented four distinct attack archetypes:",
                "1. BadNets (Rare Token Injection): Injects fixed low-frequency tokens (e.g., 'cf', 'mnemonics', 'bb') at randomized token positions with probability p, assigning target label y_target = 1.",
                "2. AddSent (Grammatically Fluent Phrase Injection): Injects fluent distractor sentences (e.g., 'I watched this 3D movie last weekend.') at sequence boundaries, simulating stealthy contextual Trojans.",
                "3. Style-Based Backdoors: Applies syntax-preserving transformations (e.g., converting informal colloquialisms into archaic or formal structures) as distributed triggers.",
                "4. Clean-Label Poisoning: Selects samples naturally belonging to the target class y_target and injects subtle, imperceptible semantic triggers, preserving human-annotated label accuracy."
            ]),
            ("4.4 Representation Extraction Pipeline (DistilBERT Backbone)", [
                "TrustGuardAI utilizes pre-trained DistilBERT (distilbert-base-uncased, 6 layers, 768 hidden dimensions) as the representation backbone. For a sequence of tokens t_1, t_2, ..., t_L, the encoder outputs hidden states H^(l) in R^{L x 768} for each layer l in {1, 2, ..., 6}.",
                "We evaluate two pooling strategies:",
                "• CLS Token Pooling: z_cls = H^(6)[0] in R^768, representing the global classification token embedding.",
                "• Mean Pooling: z_mean = (1 / L) * sum_{j=1}^L H^(6)[j], averaging contextual representations across all active tokens.",
                "Representations are cached to disk using memory-mapped NumPy arrays (.npy) keyed by SHA-256 sample hashes, enabling instant re-use across multiple detector configurations."
            ]),
            ("4.5 Baseline Defenses for Comparative Benchmarking", [
                "To validate the efficacy of TrustGuardAI, we implement five standard and state-of-the-art baselines under identical experimental conditions:",
                "1. FLARE (Base Paper): Multi-layer abnormal activation aggregation combined with adaptive discriminative subspace selection (Hou et al., IEEE T-IFS 2025).",
                "2. ONION: Perplexity-based token deletion filtering utilizing GPT-2 language model perplexity drops (Qi et al., EMNLP 2021).",
                "3. Isolation Forest: Classical ensemble tree-based anomaly detection fitted directly on 768-dimensional DistilBERT embeddings.",
                "4. Class-Conditional k-Means Outlier Filter: Clusters class representations and flags instances exceeding distance thresholds from cluster centroids.",
                "5. Random Quarantine: Baseline control removing a random subset of training data matching the target quarantine budget."
            ]),
            ("4.6 Evaluation Metrics and Experimental Protocols", [
                "Evaluation is conducted across two complementary dimensions: Detection Performance and Downstream Model Quality.",
                "",
                "Detection Performance Metrics (Evaluating sample-level classification of poisoned vs. clean instances):",
                "• Precision: TP / (TP + FP) — Fraction of quarantined samples that are genuinely poisoned.",
                "• Recall (True Positive Rate): TP / (TP + FN) — Fraction of total poisoned samples successfully quarantined.",
                "• F1-Score: 2 * (Precision * Recall) / (Precision + Recall) — Harmonic mean balancing accuracy and coverage.",
                "• False Positive Rate (FPR): FP / (FP + TN) — Fraction of clean benign samples erroneously discarded.",
                "• AUROC: Area Under the Receiver Operating Characteristic curve across all operating thresholds.",
                "",
                "Downstream Model Quality Metrics (Evaluating a DistilBERT classifier retrained on purified data):",
                "• Clean Classification Accuracy (ACC): Accuracy evaluated on clean, untampered test instances D_test^clean.",
                "• Attack Success Rate (ASR): Accuracy evaluated on trigger-bearing test instances D_test^poisoned mapped to the adversary target class y_target."
            ]),
            ("4.7 Verification and Integrity Safeguards", [
                "In strict adherence to academic rigor, TrustGuardAI enforces three ironclad evaluation integrity rules:",
                "1. Zero Test-Set Exposure: The held-out test split D_test is strictly isolated in cold storage until final evaluation. No detector, normalizer, or calibration parameter is ever fitted or tuned on D_test.",
                "2. Ground-Truth Provenance Withholding: The poison_ground_truth boolean field is cryptographically stripped prior to passing samples to any detector module.",
                "3. Audit Logging: Every execution run generates an immutable JSON run manifest capturing Git commit hashes, random seeds, hyperparameters, execution timestamps, and per-sample score distributions."
            ])
        ]
    }

def get_chapter_5_content():
    return {
        "title": "CHAPTER 5: CONCLUSION AND FUTURE SCOPE",
        "sections": [
            ("5.1 Conclusion", [
                "In this Project Phase-I report, we investigated the critical security vulnerability posed by training-data poisoning and backdoor injection in Natural Language Processing systems. We conducted an exhaustive literature survey reviewing 20 peer-reviewed research papers across attack taxonomies, post-training defenses, and representation purification paradigms, establishing the research foundation anchored on the base paper FLARE (IEEE T-IFS 2025).",
                "We formulated and implemented TrustGuardAI: an end-to-end, multi-signal data purification framework operating on Transformer latent representation manifolds. By synthesizing four orthogonal, complementary observables—class-aware semantic centroid distance, local topological neighborhood label discordance, controlled perturbation prediction stability, and local representation density outliers—TrustGuardAI overcomes the fundamental blind spots of conventional single-heuristic detectors.",
                "Furthermore, we engineered a leakage-safe calibration policy that tunes operating decision thresholds strictly on clean validation data, bounding benign false positives without requiring ground-truth poison labels. The modular architecture integrates data adapters, deterministic poisoning engines, DistilBERT hidden-state caching, and automated dataset quarantine and retraining modules.",
                "In accordance with rigorous academic integrity, this Phase-I report delineates the theoretical formulations, engineering architecture, and verification protocol. All preliminary components have been verified through automated unit tests and structural validation."
            ]),
            ("5.2 Future Scope (Phase-II Roadmap)", [
                "Building upon the foundational architecture established in Phase-I, the Phase-II project roadmap will execute the following advanced research and engineering milestones:",
                "1. Full Benchmark Matrix Execution: Complete large-scale empirical benchmarking across SST-2, IMDB, and AG News datasets across poison rates p in {0.5%, 1.0%, 2.0%, 3.0%, 5.0%}, generating verified, machine-exported comparative tables against FLARE, ONION, and classical baselines.",
                "2. Exploration of Diverse Foundation Encoders: Expand the representation backbone beyond DistilBERT to evaluate larger and diverse architectures, including RoBERTa-large, DeBERTa-v3, and sentence-transformers.",
                "3. Defense Against Adaptive Adversaries: Investigate adversarial attacks specifically designed to minimize multi-signal footprints (e.g., joint optimization penalizing both task loss and LOF density anomalies).",
                "4. Interactive Forensic Dashboard & Human-in-the-Loop Audit: Finalize the React/Vite interactive visual analytics interface, allowing security analysts to inspect token-level perturbation attributions, 2D UMAP manifold projections, and reversible quarantine workflows.",
                "5. Extension to Generative LLMs and Instruction Tuning: Adapt the multi-signal formulation to guard instruction-tuning corpora for generative Large Language Models against alignment backdoors and toxic steering triggers."
            ])
        ]
    }

print("Chapters 3, 4, and 5 modules loaded.")
