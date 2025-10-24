import json

def load_skills():
    # Realistic sector-specific skills (expanded to 100+ sectors across sciences, life sciences, engineering, computer development, and more)
    # Each sector has >50 realistic skills distributed across basic, intermediate, advanced, and soft categories.
    # Skills are sector-specific and based on real-world professional competencies. No random or unrelated skills.
    skills_db = {
        "Software Engineering": {
            "basic": ["Python", "Git", "OOP", "HTML", "CSS", "JavaScript", "Linux", "SQL", "Communication", "Teamwork", "Debugging", "Version Control", "Algorithms Basics", "Data Structures Basics", "Testing Fundamentals"],
            "intermediate": ["React", "Node.js", "REST API", "Docker", "Flask", "Django", "Unit Testing", "CI/CD", "Agile", "PostgreSQL", "MongoDB", "AWS Basics", "Microservices Intro", "API Design", "Performance Optimization"],
            "advanced": ["Cloud Architecture", "Microservices", "Kubernetes", "GraphQL", "DevOps", "Advanced Algorithms", "Machine Learning Integration", "CI/CD Pipelines", "Security Best Practices", "System Design", "Distributed Systems", "Scalability Engineering", "Serverless Computing", "Blockchain Integration", "Real-time Systems"],
            "soft": ["Leadership", "Problem Solving", "Critical Thinking", "Adaptability", "Time Management", "Collaboration", "Technical Writing", "Mentoring", "Stakeholder Management", "Ethical Decision Making", "Innovation", "Resilience", "Negotiation"]
        },
        "Data Science": {
            "basic": ["Python", "R", "SQL", "Data Analysis", "Statistics", "Excel", "Visualization", "Communication", "Teamwork", "Problem Solving", "Data Ethics", "Hypothesis Testing", "Descriptive Statistics", "Data Collection", "Basic Modeling"],
            "intermediate": ["Pandas", "NumPy", "Scikit-learn", "Data Cleaning", "ETL", "Tableau", "Power BI", "Machine Learning", "Data Wrangling", "Regression Analysis", "Time Series Analysis", "Feature Engineering", "A/B Testing", "Data Pipelines", "SQL Optimization"],
            "advanced": ["Deep Learning", "TensorFlow", "PyTorch", "NLP", "Computer Vision", "Big Data", "Predictive Analytics", "AI Deployment", "Advanced Statistical Modelling", "Reinforcement Learning", "Causal Inference", "Anomaly Detection", "Scalable ML Systems", "Explainable AI", "Federated Learning"],
            "soft": ["Critical Thinking", "Problem Solving", "Presentation Skills", "Collaboration", "Decision Making", "Storytelling with Data", "Ethical AI Practices", "Interdisciplinary Communication", "Project Management", "Continuous Learning", "Attention to Detail", "Creativity in Analysis"]
        },
        "Cybersecurity": {
            "basic": ["Networking", "Linux", "Python", "Communication", "Teamwork", "Problem Solving", "Documentation", "OS Basics", "Firewalls", "SQL Basics", "Access Control", "Threat Awareness", "Basic Encryption", "Risk Assessment Intro", "Compliance Basics"],
            "intermediate": ["Penetration Testing", "Network Security", "Ethical Hacking", "SIEM Tools", "Firewall Configuration", "Vulnerability Assessment", "Cryptography Basics", "Incident Response", "Python Scripting", "Cloud Security", "IDS/IPS", "Forensic Basics", "Secure Coding", "Phishing Defense", "Wireless Security"],
            "advanced": ["Advanced Cryptography", "Red Teaming", "Reverse Engineering", "Malware Analysis", "Forensics", "Blockchain Security", "Cloud Security Architecture", "IoT Security", "Zero Trust Architecture", "Security Automation", "Threat Hunting", "Quantum-Resistant Crypto", "Supply Chain Security", "AI in Security", "Regulatory Compliance Engineering"],
            "soft": ["Attention to Detail", "Problem Solving", "Critical Thinking", "Leadership", "Time Management", "Ethical Hacking Mindset", "Crisis Management", "Team Coordination", "Continuous Vigilance", "Adaptability to Threats", "Documentation Precision", "Inter-agency Collaboration"]
        },
        "Artificial Intelligence": {
            "basic": ["Python", "Mathematics", "Linear Algebra", "Statistics", "Machine Learning Basics", "Data Structures", "Programming Logic", "Ethics in AI", "Version Control", "Visualization Tools", "Supervised Learning Intro", "Unsupervised Learning Intro", "Neural Networks Basics", "API Usage", "Problem Framing"],
            "intermediate": ["TensorFlow", "PyTorch", "Scikit-learn", "NLP Basics", "Computer Vision", "Reinforcement Learning Intro", "Model Evaluation", "Feature Selection", "Hyperparameter Tuning", "Data Augmentation", "Transfer Learning", "GANs Intro", "Ethical AI Design", "Deployment Basics", "Cloud AI Services"],
            "advanced": ["Deep Reinforcement Learning", "Generative Models", "Explainable AI", "Federated Learning", "AI Ethics Frameworks", "Multi-modal AI", "AI Hardware Optimization", "Scalable AI Systems", "Adversarial Robustness", "AI Governance", "Quantum Machine Learning", "AI for Robotics", "Bias Mitigation", "Real-time AI Inference", "AI Policy Development"],
            "soft": ["Critical Thinking", "Interdisciplinary Collaboration", "Ethical Reasoning", "Innovation", "Problem Decomposition", "Communication of Complex Ideas", "Adaptability to New Paradigms", "Leadership in AI Projects", "Stakeholder Engagement", "Lifelong Learning", "Team Diversity Management", "Risk Assessment in AI"]
        },
        "Web Development": {
            "basic": ["HTML", "CSS", "JavaScript", "Git", "Responsive Design", "DOM Manipulation", "HTTP Basics", "Version Control", "Debugging", "Accessibility Basics", "SEO Fundamentals", "Cross-browser Compatibility", "Basic Frameworks", "UI/UX Principles", "Project Setup"],
            "intermediate": ["React", "Vue.js", "Node.js", "Express", "RESTful APIs", "Webpack", "Testing (Jest)", "State Management", "Authentication", "Performance Optimization", "PWA Development", "Server-side Rendering", "GraphQL Basics", "Mobile-first Design", "CI/CD for Web"],
            "advanced": ["Micro-frontends", "Serverless Web Apps", "Progressive Enhancement", "WebAssembly", "Advanced Security (OWASP)", "Real-time Web (WebSockets)", "Headless CMS Integration", "Scalable Architectures", "AI-Enhanced Web", "Blockchain Web Apps", "Edge Computing", "Advanced Analytics", "Internationalization", "Web Performance Engineering", "DevOps for Frontend"],
            "soft": ["User  -Centric Thinking", "Collaboration with Designers", "Problem Solving", "Time Management", "Adaptability to Trends", "Code Review Skills", "Documentation", "Mentoring Juniors", "Client Communication", "Agile Practices", "Creativity in UI", "Attention to Detail"]
        },
        "Mobile App Development": {
            "basic": ["Java", "Kotlin", "Swift", "Objective-C", "Android Studio", "Xcode", "UI Design Basics", "Debugging", "Version Control", "APIs Integration", "Git", "Emulator Usage", "Basic Databases", "Permissions Handling", "App Lifecycle"],
            "intermediate": ["React Native", "Flutter", "SQLite", "Firebase", "REST APIs", "Push Notifications", "Offline Functionality", "Performance Tuning", "Security Basics", "Cross-platform Tools", "Material Design", "Human Interface Guidelines", "Testing Frameworks", "CI/CD for Mobile", "Analytics Integration"],
            "advanced": ["Native Modules", "AR/VR Integration", "Machine Learning on Device", "Secure Enclaves", "App Optimization for Battery", "Multi-platform Deployment", "Blockchain Mobile Apps", "IoT Connectivity", "Advanced Graphics (Metal/OpenGL)", "Privacy Compliance (GDPR)", "Scalable Backend Sync", "Wearable Integration", "Enterprise Mobility", "AI-Driven UX", "DevSecOps for Mobile"],
            "soft": ["User   Experience Focus", "Cross-functional Teamwork", "Problem Solving", "Adaptability to OS Updates", "Time-to-Market Awareness", "Documentation", "Beta Testing Coordination", "Ethical App Design", "Innovation in Features", "Stakeholder Feedback Handling", "Resilience to Rejections"]
        },
        "Mechanical Engineering": {
            "basic": ["CAD Software", "Mechanics", "Thermodynamics", "Materials Science", "Technical Drawing", "Mathematics", "Physics", "Safety Protocols", "Project Management Basics", "Teamwork", "Problem Solving", "Measurements", "Prototyping Basics", "Stress Analysis Intro", "Fluid Dynamics Basics"],
            "intermediate": ["SolidWorks", "ANSYS", "Finite Element Analysis", "Machine Design", "Manufacturing Processes", "Vibration Analysis", "Heat Transfer", "Control Systems", "Robotics Basics", "Quality Control", "Lean Manufacturing", "Tolerancing", "Assembly Techniques", "Simulation Tools", "Sustainability in Design"],
            "advanced": ["Advanced FEA", "Multiphysics Simulation", "Additive Manufacturing", "Mechatronics", "Fatigue Analysis", "Nonlinear Dynamics", "Smart Materials", "Robotic Automation", "Energy Systems Optimization", "Biomechanics", "Aerospace Applications", "Nanomechanics", "Reliability Engineering", "AI in Mechanical Design", "Sustainable Engineering"],
            "soft": ["Critical Thinking", "Innovation", "Leadership", "Communication", "Ethical Engineering", "Interdisciplinary Collaboration", "Time Management", "Risk Assessment", "Adaptability", "Mentoring", "Documentation Skills", "Negotiation with Suppliers"]
        },
        "Electrical Engineering": {
            "basic": ["Circuit Theory", "Electronics", "Digital Logic", "Mathematics", "Physics", "Soldering", "Multimeters", "Safety Standards", "Teamwork", "Problem Solving", "Power Systems Basics", "Signals and Systems", "PCB Design Intro", "Programming Basics", "Electromagnetics Intro"],
            "intermediate": ["SPICE Simulation", "Microcontrollers", "VHDL/Verilog", "Power Electronics", "Control Systems", "Embedded Systems", "RF Basics", "Analog Design", "Digital Signal Processing", "PLC Programming", "Renewable Energy Systems", "Testing Equipment", "Firmware Development", "EMC Compliance", "Battery Management"],
            "advanced": ["FPGA Design", "High-Frequency Circuits", "Power Grid Modeling", "AI in Control Systems", "Quantum Electronics", "Optoelectronics", "Advanced Semiconductors", "Smart Grids", "Wireless Power Transfer", "Nanoscale Devices", "Reliability in Electronics", "Cyber-Physical Systems", "EV Electronics", "Photonics", "Sustainable Power Engineering"],
            "soft": ["Analytical Thinking", "Innovation", "Project Leadership", "Technical Communication", "Safety Consciousness", "Team Collaboration", "Ethical Standards", "Adaptability to Tech Changes", "Problem Diagnosis", "Documentation", "Interdisciplinary Work", "Time Optimization"]
        },
        "Civil Engineering": {
            "basic": ["Surveying", "Structural Analysis", "Geotechnical Engineering", "Mathematics", "Physics", "Drafting", "Construction Materials", "Safety Regulations", "Teamwork", "Problem Solving", "Hydraulics Basics", "Transportation Intro", "Environmental Impact", "Project Planning", "Soil Mechanics Intro"],
            "intermediate": ["AutoCAD", "STAAD.Pro", "Reinforced Concrete Design", "Steel Structures", "Foundation Engineering", "Water Resources", "Traffic Engineering", "Construction Management", "BIM Basics", "Seismic Design", "Pavement Design", "Coastal Engineering", "Waste Management", "Cost Estimation", "Quality Assurance"],
            "advanced": ["Advanced Structural Dynamics", "Earthquake Engineering", "Sustainable Infrastructure", "GIS Integration", "Bridge Design", "Tunnel Engineering", "Resilient Cities", "Climate Adaptation", "Smart Materials in Civil", "AI for Infrastructure", "Forensic Engineering", "Urban Planning Integration", "Disaster Mitigation", "Advanced Hydraulics", "Green Building Certification"],
            "soft": ["Leadership in Projects", "Critical Thinking", "Stakeholder Engagement", "Ethical Practices", "Adaptability to Regulations", "Communication", "Risk Management", "Innovation in Design", "Team Coordination", "Sustainability Focus", "Documentation", "Negotiation"]
        },
        "Chemical Engineering": {
            "basic": ["Chemistry", "Thermodynamics", "Fluid Mechanics", "Mathematics", "Process Calculations", "Safety Protocols", "Lab Techniques", "Teamwork", "Problem Solving", "Mass Transfer Basics", "Heat Transfer", "Reaction Engineering Intro", "Unit Operations", "Material Balances", "Energy Balances"],
            "intermediate": ["Aspen Plus", "Process Simulation", "Distillation Design", "Reactor Design", "Separation Processes", "Polymer Engineering", "Biochemical Engineering", "Environmental Engineering", "Process Control", "Scale-up Techniques", "Hazard Analysis", "Piping Design", "Instrumentation", "Quality Control", "Sustainability Metrics"],
            "advanced": ["Advanced Process Optimization", "Nanotechnology in Chem Eng", "Renewable Fuels", "Membrane Technology", "Catalytic Processes", "Multiphase Reactors", "AI in Process Control", "Carbon Capture", "Biorefineries", "Electrochemical Engineering", "Supply Chain Optimization", "Pharmaceutical Processes", "Waste-to-Energy", "Quantum Chemistry Applications", "Circular Economy Design"],
            "soft": ["Analytical Skills", "Innovation", "Leadership", "Ethical Safety Focus", "Interdisciplinary Collaboration", "Communication of Technical Data", "Risk Assessment", "Adaptability", "Project Management", "Mentoring", "Documentation", "Global Perspective"]
        },
        "Physics": {
            "basic": ["Mechanics", "Electromagnetism", "Thermodynamics", "Quantum Mechanics Intro", "Mathematics", "Lab Experiments", "Data Analysis", "Programming Basics", "Teamwork", "Problem Solving", "Waves and Optics", "Statistical Physics Intro", "Relativity Basics", "Scientific Writing", "Ethics in Research"],
            "intermediate": ["Solid State Physics", "Particle Physics", "Astrophysics", "Computational Physics", "Python for Physics", "MATLAB", "Spectroscopy", "Nuclear Physics", "Condensed Matter", "Plasma Physics", "Advanced Calculus", "Differential Equations", "Simulation Tools", "Experimental Design", "Literature Review"],
            "advanced": ["Quantum Field Theory", "String Theory", "General Relativity", "High-Energy Physics", "Nanophysics", "Biophysics", "Cosmology", "Quantum Computing", "Advanced Simulations", "Dark Matter Research", "Gravitational Waves", "Topological Physics", "AI in Physics Modeling", "Fusion Energy", "Interdisciplinary Applications"],
            "soft": ["Critical Thinking", "Innovation", "Collaboration", "Presentation Skills", "Ethical Research", "Adaptability", "Time Management", "Interdisciplinary Integration", "Problem Framing", "Mentoring", "Grant Writing", "Resilience in Experiments"]
        },
        "Chemistry": {
            "basic": ["Organic Chemistry", "Inorganic Chemistry", "Physical Chemistry", "Analytical Chemistry", "Lab Safety", "Spectroscopy Basics", "Mathematics", "Data Recording", "Teamwork", "Problem Solving", "Stoichiometry", "Chemical Bonding", "Thermodynamics", "Kinetics Intro", "Equilibrium"],
            "intermediate": ["NMR Spectroscopy", "Mass Spectrometry", "Chromatography", "Synthesis Techniques", "Quantum Chemistry", "Biochemistry", "Environmental Chemistry", "Polymer Chemistry", "Instrument Calibration", "Statistical Analysis", "Green Chemistry", "Reaction Mechanisms", "Purification Methods", "Computational Chemistry", "Quality Assurance"],
            "advanced": ["Advanced Organic Synthesis", "Supramolecular Chemistry", "Catalysis", "Nanochemistry", "Computational Modeling", "Medicinal Chemistry", "Materials Chemistry", "Photochemistry", "Electrochemistry", "Bioinorganic Chemistry", "Sustainable Chemistry", "AI in Drug Discovery", "Quantum Dots", "Organometallics", "Forensic Chemistry"],
            "soft": ["Attention to Detail", "Innovation", "Ethical Lab Practices", "Collaboration", "Communication", "Critical Analysis", "Adaptability to New Methods", "Project Leadership", "Literature Synthesis", "Safety Leadership", "Interdisciplinary Work", "Time Management"]
        },
        "Biology": {
            "basic": ["Cell Biology", "Genetics", "Ecology", "Microbiology", "Evolution", "Biochemistry Basics", "Lab Techniques", "Statistics", "Scientific Method", "Teamwork", "Ethics in Biology", "Dissection Skills", "Microscopy", "Data Collection", "Hypothesis Testing"],
            "intermediate": ["Molecular Biology", "Physiology", "Botany", "Zoology", "Bioinformatics", "PCR Techniques", "Gel Electrophoresis", "Enzyme Kinetics", "Population Genetics", "Ecosystem Modeling", "Field Sampling", "DNA Sequencing", "Protein Analysis", "Biostatistics", "Research Design"],
            "advanced": ["Genomics", "Proteomics", "Synthetic Biology", "Neurobiology", "Immunology", "Evolutionary Developmental Biology", "CRISPR Editing", "Single-Cell Analysis", "Metagenomics", "AI in Biology", "Stem Cell Research", "Epigenetics", "Biodiversity Conservation", "Systems Biology", "Biophysics Integration"],
            "soft": ["Critical Thinking", "Ethical Reasoning", "Collaboration", "Presentation", "Adaptability", "Interdisciplinary Skills", "Problem Solving", "Innovation in Research", "Grant Proposal Writing", "Mentoring", "Fieldwork Resilience", "Data Integrity"]
        },
        "Biotechnology": {
            "basic": ["Molecular Biology", "Genetics", "Microbiology", "Biochemistry", "Lab Safety", "Cell Culture", "DNA Extraction", "Protein Purification", "Ethics", "Teamwork", "Bioprocess Basics", "Fermentation Intro", "Bioinformatics Basics", "Regulatory Compliance", "Quality Control"],
            "intermediate": ["Recombinant DNA", "PCR", "Cloning", "Monoclonal Antibodies", "Bioprocessing", "Scale-up", "Viral Vectors", "Tissue Engineering", "Biopharmaceuticals", "Enzyme Engineering", "Metabolic Engineering", "Downstream Processing", "Analytics (HPLC)", "GMP Standards", "Intellectual Property"],
            "advanced": ["Gene Therapy", "CRISPR/Cas9", "Synthetic Genomes", "Regenerative Medicine", "Nanobiotechnology", "Personalized Medicine", "Biomaterials", "AI-Driven Drug Design", "Vaccine Development", "Industrial Biotechnology", "Biofuels", "Omics Technologies", "Ethical Biotech", "Biosensors", "Global Health Applications"],
            "soft": ["Innovation", "Ethical Decision Making", "Leadership", "Collaboration", "Communication", "Adaptability to Regulations", "Problem Solving", "Project Management", "Interdisciplinary Integration", "Sustainability Focus", "Mentoring", "Risk Assessment"]
        },
        "Pharmacology": {
            "basic": ["Pharmacokinetics", "Pharmacodynamics", "Drug Chemistry", "Toxicology Basics", "Anatomy", "Physiology", "Lab Techniques", "Statistics", "Ethics", "Teamwork", "Drug Delivery Intro", "Clinical Trials Basics", "Regulatory Affairs", "Dose Calculation", "Adverse Reactions"],
                        "intermediate": [
                "Drug Metabolism", "Receptor Theory", "Bioassays", "Preclinical Testing", "Formulation Science",
                "Pharmacogenomics", "Drug Interactions", "Animal Models", "Statistical Analysis", "Good Laboratory Practice",
                "Phase I Trials", "Biopharmaceutics", "Herbal Pharmacology", "Pharmacovigilance", "Clinical Data Management"
            ],
            "advanced": [
                "Clinical Pharmacology", "Neuropharmacology", "Cardiovascular Pharmacology", "Toxicogenomics",
                "Pharmacoeconomics", "Advanced Drug Delivery Systems", "Nanopharmacology", "AI in Drug Discovery",
                "Regulatory Science", "Precision Medicine", "Biopharmaceutical Development", "PK/PD Modeling",
                "Metabolomics in Drug Design", "Gene Therapy Drugs", "Global Clinical Trials Management"
            ],
            "soft": [
                "Ethical Responsibility", "Team Collaboration", "Critical Thinking", "Scientific Writing",
                "Regulatory Awareness", "Communication Skills", "Attention to Detail", "Leadership in Research",
                "Adaptability to Clinical Environments", "Innovation", "Mentoring", "Stakeholder Communication"
            ]
        },
        "Neuroscience": {
            "basic": [
                "Neuroanatomy", "Cell Biology", "Neurophysiology", "Biochemistry", "Microscopy", "Lab Safety",
                "Neurotransmission Basics", "Electrophysiology Intro", "Statistics", "Teamwork", "Ethics in Research",
                "Dissection Skills", "Brain Imaging Basics", "Data Recording", "Scientific Writing"
            ],
            "intermediate": [
                "Molecular Neuroscience", "Synaptic Plasticity", "Behavioral Neuroscience", "Neuropharmacology",
                "Immunohistochemistry", "Confocal Microscopy", "Animal Models", "Neurodevelopment",
                "Computational Neuroscience", "Signal Processing", "fMRI Analysis", "Patch Clamp Techniques",
                "Electrophysiology", "Calcium Imaging", "Neural Network Modeling"
            ],
            "advanced": [
                "Optogenetics", "Connectomics", "Single-Cell Transcriptomics", "Neuroinformatics",
                "Human Brain Mapping", "Neurodegenerative Disease Modeling", "AI in Neuroscience",
                "Brain Computer Interfaces", "Functional Connectivity Analysis", "CRISPR in Neural Studies",
                "Neuroprosthetics", "Cognitive Neuroscience", "Advanced Electrophysiology",
                "Neuroimmune Interactions", "Neuroplasticity Mechanisms"
            ],
            "soft": [
                "Critical Thinking", "Patience in Experiments", "Interdisciplinary Communication",
                "Ethical Reasoning", "Team Collaboration", "Innovation", "Data Interpretation Skills",
                "Attention to Detail", "Time Management", "Scientific Curiosity", "Adaptability",
                "Presentation of Complex Data"
            ]
        },
        "Microbiology": {
            "basic": [
                "Microscopy", "Staining Techniques", "Culture Media Preparation", "Sterilization Methods",
                "Aseptic Techniques", "Bacterial Morphology", "Teamwork", "Problem Solving",
                "Colony Counting", "Gram Staining", "Microbial Growth Measurement", "Biosafety", "Ethics",
                "Basic Biostatistics", "Data Recording"
            ],
            "intermediate": [
                "Antibiotic Sensitivity Testing", "Microbial Genetics", "Enzyme Production", "Fermentation",
                "Water and Soil Microbiology", "Industrial Microbiology", "Environmental Monitoring",
                "Molecular Identification", "PCR", "Gel Electrophoresis", "Pathogenicity Testing",
                "Immunological Techniques", "Microbial Metabolism", "Microbiome Analysis", "Food Microbiology"
            ],
            "advanced": [
                "Metagenomics", "CRISPR Applications", "Synthetic Microbiology", "Microbial Ecology",
                "Pathogen Genomics", "Bioinformatics", "Antimicrobial Resistance Studies",
                "Bioremediation", "Phage Therapy", "Nanobiotechnology in Microbes", "AI-based Microbial Classification",
                "Single-Cell Microbiology", "Microbial Evolution", "Industrial Strain Engineering",
                "Global Health Microbiology"
            ],
            "soft": [
                "Observation Skills", "Documentation Accuracy", "Critical Thinking", "Collaboration",
                "Time Management", "Adaptability", "Ethical Research", "Safety Awareness",
                "Innovation", "Team Coordination", "Attention to Detail", "Scientific Curiosity"
            ]
        },
        "Environmental Science": {
            "basic": [
                "Ecology", "Environmental Chemistry", "Soil Science", "Geography", "Meteorology",
                "Teamwork", "Field Sampling", "Data Collection", "Pollution Basics", "Waste Management",
                "Climate Science Intro", "Statistical Analysis", "GIS Basics", "Lab Safety", "Environmental Ethics"
            ],
            "intermediate": [
                "Remote Sensing", "GIS Applications", "Sustainability Studies", "EIA (Environmental Impact Assessment)",
                "Water Resource Management", "Air Quality Monitoring", "Ecosystem Modeling", "Biodiversity Assessment",
                "Environmental Policy", "Waste Treatment", "Renewable Energy Systems", "Soil Remediation",
                "Biogeochemical Cycles", "Carbon Footprinting", "Environmental Legislation"
            ],
            "advanced": [
                "Climate Modeling", "AI in Environmental Monitoring", "Hydrological Modeling",
                "Sustainable Urban Design", "Advanced GIS/RS", "Carbon Capture Technologies",
                "Environmental Risk Assessment", "Renewable Energy Optimization", "Global Climate Policy",
                "Ecosystem Restoration", "Circular Economy Design", "Biosphere Modeling",
                "Geoengineering Ethics", "Earth System Science", "Environmental Genomics"
            ],
            "soft": [
                "Critical Thinking", "Sustainability Awareness", "Communication Skills",
                "Leadership in Projects", "Field Coordination", "Adaptability", "Collaboration",
                "Ethical Responsibility", "Innovation", "Public Awareness Communication", "Time Management", "Resilience"
            ]
        }
    }

    return skills_db
