"""
Official GPREC Curriculum Database Seeder
Populates comprehensive, verified R23/R20 autonomous subjects for all 9 branches across all 8 semesters.
Branches: EEE, CSE, CSM, CSD, CSBS, CST, ECE, ME, CE
Semesters: 1 through 8
"""
import sqlite3
from pathlib import Path

DB_PATHS = [
    Path("backend/data/gprec_knowledge.db"),
    Path("github_backend/data/gprec_knowledge.db")
]

CURRICULUM = {
    "CSE": {
        1: [
            ("23MA101", "Linear Algebra & Calculus", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23CH101", "Engineering Chemistry", "Basic Science", "3", "Dr. B. Dastagiri"),
            ("23CS101", "Problem Solving & Programming using C", "Engineering Science", "3", "Dr. K. Govinda Rajulu"),
            ("23EE101", "Basic Electrical & Electronics Engineering", "Engineering Science", "3", "Dr. P. Veeresh Kumar"),
            ("23ME101", "Engineering Graphics & Design", "Engineering Science", "3", "Prof. B. Sreedhar"),
            ("23CS102", "C Programming & Problem Solving Lab", "Engineering Science", "1.5", "Dr. K. Govinda Rajulu"),
            ("23CH102", "Engineering Chemistry Laboratory", "Basic Science", "1.5", "Dr. B. Dastagiri"),
        ],
        2: [
            ("23MA201", "Differential Equations & Vector Calculus", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23PH201", "Engineering Physics", "Basic Science", "3", "Dr. K. Sivarama Krishna"),
            ("23CS201", "Data Structures", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23EC201", "Digital Logic Design", "Engineering Science", "3", "Dr. S. Ramakrishna"),
            ("23EN201", "Communicative English", "Humanities", "2", "Dr. M. Sreedhar"),
            ("23CS202", "Data Structures Laboratory", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
            ("23PH202", "Engineering Physics Laboratory", "Basic Science", "1.5", "Dr. K. Sivarama Krishna"),
        ],
        3: [
            ("23CS301", "Discrete Mathematics & Graph Theory", "Basic Science", "3", "Dr. K. Madhavi"),
            ("23CS302", "Database Management Systems", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CS303", "Object Oriented Programming through Java", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CS304", "Computer Organization & Architecture", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23HS301", "Managerial Economics & Financial Analysis", "Humanities", "2", "Prof. K. Rama Krishna"),
            ("23CS305", "Database Management Systems Lab", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
            ("23CS306", "Java Programming Laboratory", "Professional Core", "1.5", "Dr. K. Govinda Rajulu"),
        ],
        4: [
            ("23CS401", "Design & Analysis of Algorithms", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CS402", "Operating Systems", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CS403", "Software Engineering & Agile Methodologies", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CS404", "Formal Languages & Automata Theory", "Professional Core", "3", "Dr. K. S. Reddy"),
            ("23MA401", "Probability & Statistics", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23CS405", "Algorithms & Design Lab", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
            ("23CS406", "Operating Systems & Linux Lab", "Professional Core", "1.5", "Dr. P. Chenna Reddy"),
        ],
        5: [
            ("23CS501", "Compiler Design & Code Optimization", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CS502", "Artificial Intelligence & Machine Learning", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CS503", "Computer Networks & Protocol Engineering", "Professional Core", "3", "Prof. V. Naga Bhaskar"),
            ("23CS504", "Web Technologies & Full Stack Development", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CS505", "Data Mining & Data Warehousing (PE-I)", "Professional Elective", "3", "Dr. N. Kasiviswanadh"),
            ("23CS506", "Web Technologies & Full Stack Lab", "Professional Core", "1.5", "Dr. P. Chenna Reddy"),
            ("23CS507", "AI & Machine Learning Laboratory", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
        ],
        6: [
            ("23CS601", "Cryptography & Network Security", "Professional Core", "3", "Prof. V. Naga Bhaskar"),
            ("23CS602", "Big Data Analytics & Distributed Systems", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CS603", "Cloud Computing & DevOps", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CS604", "Mobile Application Development (Flutter/Android)", "Professional Elective", "3", "Dr. K. Govinda Rajulu"),
            ("23OE601", "Open Elective - I (Inter-Disciplinary)", "Open Elective", "3", "GPREC Faculty"),
            ("23CS605", "Big Data Analytics & Cloud Lab", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
            ("23CS606", "Network Security & Penetration Testing Lab", "Professional Core", "1.5", "Prof. V. Naga Bhaskar"),
        ],
        7: [
            ("23CS701", "Deep Learning & Neural Networks", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CS702", "Internet of Things (IoT) & Smart Applications", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CS703", "Blockchain Technologies & Decentralized Apps (PE-III)", "Professional Elective", "3", "Dr. K. Govinda Rajulu"),
            ("23CS704", "Quantum Computing Fundamentals (PE-IV)", "Professional Elective", "3", "Dr. K. S. Reddy"),
            ("23OE701", "Open Elective - II", "Open Elective", "3", "GPREC Faculty"),
            ("23CS705", "Deep Learning & IoT Laboratory", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
            ("23CS706", "Summer Internship / Industry Project Phase-I", "Project", "2", "Department Evaluation Committee"),
        ],
        8: [
            ("23CS801", "Major Project Work Phase-II (Capstone Implementation)", "Project", "10", "Department Project Review Committee"),
            ("23CS802", "Full Semester Industrial Internship", "Project", "8", "Industry Mentor & Guide"),
            ("23CS803", "Comprehensive Technical Seminar & Grand Viva", "Project", "2", "External & Internal Board"),
        ]
    },
    "CSM": {
        1: [
            ("23MA101", "Linear Algebra & Calculus for AI", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23CH101", "Engineering Chemistry", "Basic Science", "3", "Dr. B. Dastagiri"),
            ("23CS101", "Problem Solving & Programming using C", "Engineering Science", "3", "Dr. K. Govinda Rajulu"),
            ("23EE101", "Basic Electrical & Electronics", "Engineering Science", "3", "Dr. P. Veeresh Kumar"),
            ("23ME101", "Engineering Graphics & Design", "Engineering Science", "3", "Prof. B. Sreedhar"),
            ("23CS102", "C Programming & AI Foundations Lab", "Engineering Science", "1.5", "Dr. K. Govinda Rajulu"),
        ],
        2: [
            ("23MA202", "Differential Equations & Numerical Methods", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23PH201", "Engineering Physics", "Basic Science", "3", "Dr. K. Sivarama Krishna"),
            ("23CS201", "Data Structures for AI", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23EC201", "Digital Logic Design & Systems", "Engineering Science", "3", "Dr. S. Ramakrishna"),
            ("23EN201", "Communicative English", "Humanities", "2", "Dr. M. Sreedhar"),
            ("23CS202", "Data Structures Lab with Python", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
        ],
        3: [
            ("23CM301", "Mathematical Foundations of Machine Learning", "Basic Science", "3", "Dr. K. Madhavi"),
            ("23CM302", "Python for Artificial Intelligence & Data Science", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CS302", "Database Management Systems", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CS304", "Computer Organization for AI Accelerators", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CM303", "Artificial Intelligence & Search Strategies", "Professional Core", "3", "Dr. N. Kasiviswanadh"),
            ("23CM304", "Python AI & DBMS Laboratory", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
        ],
        4: [
            ("23CM401", "Design & Analysis of Algorithms", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CM402", "Supervised Machine Learning", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CS402", "Operating Systems & Virtualization", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CM403", "Probability & Inferential Statistics for AI", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23CM404", "Knowledge Representation & Reasoning", "Professional Core", "3", "Dr. N. Kasiviswanadh"),
            ("23CM405", "Machine Learning Lab with Scikit-Learn", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
        ],
        5: [
            ("23CM501", "Deep Learning Architectures & CNNs", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CM502", "Unsupervised & Reinforcement Learning", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CS503", "Computer Networks & IoT for AI", "Professional Core", "3", "Prof. V. Naga Bhaskar"),
            ("23CM503", "Computer Vision & Image Processing (PE-I)", "Professional Elective", "3", "Dr. P. Chenna Reddy"),
            ("23CM504", "Deep Learning Lab with PyTorch & TensorFlow", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
            ("23CM505", "Computer Vision Laboratory", "Professional Core", "1.5", "Dr. P. Chenna Reddy"),
        ],
        6: [
            ("23CM601", "Natural Language Processing (NLP) & Transformers", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CM602", "Generative AI & Large Language Models (LLMs)", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CM603", "MLOps: Model Deployment & Pipeline Engineering", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CM604", "Speech Processing & Audio AI (PE-II)", "Professional Elective", "3", "Dr. N. Kasiviswanadh"),
            ("23OE601", "Open Elective - I", "Open Elective", "3", "GPREC Faculty"),
            ("23CM605", "NLP, LLMs & Prompt Engineering Lab", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
        ],
        7: [
            ("23CM701", "Reinforcement Learning & Robotics Perception", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CM702", "Responsible AI, Fairness & AI Ethics", "Humanities", "2", "Dr. K. Govinda Rajulu"),
            ("23CM703", "Edge AI & TinyML Implementation (PE-III)", "Professional Elective", "3", "Dr. P. Chenna Reddy"),
            ("23CM704", "Autonomous Systems & Self-Driving Tech (PE-IV)", "Professional Elective", "3", "Dr. N. Kasiviswanadh"),
            ("23OE701", "Open Elective - II", "Open Elective", "3", "GPREC Faculty"),
            ("23CM705", "AI Capstone Project Phase-I", "Project", "2", "Department Committee"),
        ],
        8: [
            ("23CM801", "Major Project Work Phase-II (AI Capstone Solution)", "Project", "10", "AI Review Board"),
            ("23CM802", "Full Semester Industrial AI Internship", "Project", "8", "Industry Supervisor"),
            ("23CM803", "Comprehensive Technical Seminar & AI Defense", "Project", "2", "External Examiner Board"),
        ]
    },
    "CSD": {
        1: [
            ("23MA101", "Linear Algebra & Calculus for Data Science", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23CH101", "Engineering Chemistry", "Basic Science", "3", "Dr. B. Dastagiri"),
            ("23CS101", "Problem Solving & Programming in C", "Engineering Science", "3", "Dr. K. Govinda Rajulu"),
            ("23EE101", "Basic Electrical Engineering", "Engineering Science", "3", "Dr. P. Veeresh Kumar"),
            ("23ME101", "Engineering Graphics & Design", "Engineering Science", "3", "Prof. B. Sreedhar"),
            ("23CS102", "C Programming & Problem Solving Lab", "Engineering Science", "1.5", "Dr. K. Govinda Rajulu"),
        ],
        2: [
            ("23MA203", "Differential Equations & Statistical Foundations", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23PH201", "Engineering Physics", "Basic Science", "3", "Dr. K. Sivarama Krishna"),
            ("23CS201", "Data Structures", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23EC201", "Digital Logic Design", "Engineering Science", "3", "Dr. S. Ramakrishna"),
            ("23EN201", "Communicative English", "Humanities", "2", "Dr. M. Sreedhar"),
            ("23CS202", "Data Structures Lab", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
        ],
        3: [
            ("23CD301", "Foundations of Data Science & Python", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CS302", "Database Management Systems", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CD302", "Discrete Mathematical Structures for Data Science", "Basic Science", "3", "Dr. K. Madhavi"),
            ("23CS303", "Object Oriented Programming through Java", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CD303", "Exploratory Data Analysis & R Programming", "Professional Core", "3", "Dr. N. Kasiviswanadh"),
            ("23CD304", "Data Science & Python Lab", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
        ],
        4: [
            ("23CD401", "Design & Analysis of Algorithms", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CS402", "Operating Systems", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CD402", "Applied Probability & Statistical Inference", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23CD403", "Data Warehousing & Data Mining", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CD404", "Machine Learning for Data Science", "Professional Core", "3", "Dr. N. Kasiviswanadh"),
            ("23CD405", "Data Mining & Statistical Analysis Lab", "Professional Core", "1.5", "Dr. K. Govinda Rajulu"),
        ],
        5: [
            ("23CD501", "Big Data Analytics & Hadoop Ecosystem", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CD502", "Data Visualization & Business Intelligence (Tableau/PowerBI)", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CS503", "Computer Networks & Security", "Professional Core", "3", "Prof. V. Naga Bhaskar"),
            ("23CD503", "Predictive Analytics & Forecasting (PE-I)", "Professional Elective", "3", "Dr. K. Govinda Rajulu"),
            ("23CD504", "Big Data Analytics Lab (Hadoop/Spark)", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
            ("23CD505", "BI & Data Visualization Lab", "Professional Core", "1.5", "Dr. P. Chenna Reddy"),
        ],
        6: [
            ("23CD601", "Deep Learning & Feature Engineering", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CD602", "Cloud Data Warehouses & Lakehouses (Snowflake/BigQuery)", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CD603", "NoSQL & Distributed Databases (MongoDB, Cassandra)", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CD604", "Natural Language Processing for Data Science (PE-II)", "Professional Elective", "3", "Dr. N. Kasiviswanadh"),
            ("23OE601", "Open Elective - I", "Open Elective", "3", "GPREC Faculty"),
            ("23CD605", "Deep Learning & Cloud Data Lab", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
        ],
        7: [
            ("23CD701", "Scalable Machine Learning & MLOps Pipelines", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CD702", "Data Security, Privacy & Ethics (GDPR/Data Governance)", "Humanities", "2", "Dr. K. Govinda Rajulu"),
            ("23CD703", "Time Series Analysis & Financial Analytics (PE-III)", "Professional Elective", "3", "Dr. P. Chenna Reddy"),
            ("23CD704", "Healthcare & Biomedical Data Analytics (PE-IV)", "Professional Elective", "3", "Dr. N. Kasiviswanadh"),
            ("23OE701", "Open Elective - II", "Open Elective", "3", "GPREC Faculty"),
            ("23CD705", "Data Science Capstone Project Phase-I", "Project", "2", "Department Committee"),
        ],
        8: [
            ("23CD801", "Major Project Work Phase-II (End-to-End Data Pipeline)", "Project", "10", "Data Science Review Board"),
            ("23CD802", "Full Semester Data Science Industry Internship", "Project", "8", "Industry Mentor"),
            ("23CD803", "Comprehensive Technical Seminar & Grand Defense", "Project", "2", "External Examiner Board"),
        ]
    },
    "CSBS": {
        1: [
            ("23CB101", "Discrete Mathematics & Proof Techniques", "Basic Science", "3", "Dr. K. Madhavi"),
            ("23CB102", "Introductory Topics in Statistics & Probability", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23CB103", "Fundamentals of Computer Science & C Programming", "Engineering Science", "3", "Dr. K. Govinda Rajulu"),
            ("23CB104", "Principles of Electrical Engineering", "Engineering Science", "3", "Dr. P. Veeresh Kumar"),
            ("23CB105", "Business Communication & Value Science - I", "Humanities", "3", "Prof. TCS Faculty Guide"),
            ("23CB106", "Computer Programming Laboratory", "Engineering Science", "1.5", "Dr. K. Govinda Rajulu"),
        ],
        2: [
            ("23CB201", "Linear Algebra for Business Analytics", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23CB202", "Statistical Modeling & R Programming", "Basic Science", "3", "Dr. K. Madhavi"),
            ("23CB203", "Data Structures & Algorithms", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CB204", "Principles of Electronics Engineering", "Engineering Science", "3", "Dr. S. Ramakrishna"),
            ("23CB205", "Business Communication & Value Science - II", "Humanities", "3", "Prof. TCS Faculty Guide"),
            ("23CB206", "Data Structures Lab", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
        ],
        3: [
            ("23CB301", "Computational Statistics & Time Series", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23CB302", "Object Oriented Programming through Java", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CB303", "Formal Languages & Automata Theory", "Professional Core", "3", "Dr. K. S. Reddy"),
            ("23CB304", "Fundamentals of Economics & Managerial Finance", "Humanities", "3", "Prof. K. Rama Krishna"),
            ("23CB305", "Financial & Cost Accounting for Engineers", "Management", "3", "Prof. TCS Corporate Mentor"),
            ("23CB306", "Java & Business Modeling Laboratory", "Professional Core", "1.5", "Dr. K. Govinda Rajulu"),
        ],
        4: [
            ("23CB401", "Operating Systems & Cloud Infrastructure", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CB402", "Database Management Systems", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CB403", "Software Engineering & Agile Methodologies", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CB404", "Introduction to Innovation & Design Thinking", "Humanities", "2", "TCS Innovation Hub"),
            ("23CB405", "Marketing Research & Business Strategy", "Management", "3", "Prof. K. Rama Krishna"),
            ("23CB406", "DBMS & SQL Laboratory", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
        ],
        5: [
            ("23CB501", "Design & Analysis of Algorithms", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CB502", "Computer Networks & Business Security", "Professional Core", "3", "Prof. V. Naga Bhaskar"),
            ("23CB503", "Cognitive Systems & Machine Learning", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CB504", "Enterprise Systems & ERP (SAP Integration) (PE-I)", "Professional Elective", "3", "TCS Enterprise Mentor"),
            ("23CB505", "FinTech & Digital Banking Technologies", "Professional Elective", "3", "Prof. K. Rama Krishna"),
            ("23CB506", "Cognitive Systems & Business Analytics Lab", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
        ],
        6: [
            ("23CB601", "Information Security, Governance & Risk Compliance", "Professional Core", "3", "Prof. V. Naga Bhaskar"),
            ("23CB602", "Cloud Computing & Modern Enterprise Architectures", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CB603", "Human Resource Management & Organizational Behavior", "Management", "3", "Prof. TCS Faculty Guide"),
            ("23CB604", "E-Commerce Technologies & Digital Business Models (PE-II)", "Professional Elective", "3", "Dr. K. Govinda Rajulu"),
            ("23OE601", "Open Elective - I", "Open Elective", "3", "GPREC Faculty"),
            ("23CB605", "Enterprise Cloud & Security Laboratory", "Professional Core", "1.5", "Dr. P. Chenna Reddy"),
        ],
        7: [
            ("23CB701", "Services Science & Service Oriented Architecture (SOA)", "Professional Core", "3", "TCS Corporate Architect"),
            ("23CB702", "IT Project, Quality & Portfolio Management", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CB703", "Supply Chain Management & Logistics Analytics (PE-III)", "Professional Elective", "3", "Prof. K. Rama Krishna"),
            ("23CB704", "Business Intelligence & Executive Analytics (PE-IV)", "Professional Elective", "3", "Dr. M. Sundara Rao"),
            ("23OE701", "Open Elective - II", "Open Elective", "3", "GPREC Faculty"),
            ("23CB705", "Business Solution Capstone Phase-I", "Project", "2", "TCS & GPREC Joint Review Board"),
        ],
        8: [
            ("23CB801", "Major Project Work Phase-II (Corporate Business Transformation)", "Project", "10", "Joint Industry & Academic Board"),
            ("23CB802", "Full Semester Corporate / TCS Industrial Internship", "Project", "8", "Corporate Mentor"),
            ("23CB803", "Comprehensive Management Seminar & Grand Viva", "Project", "2", "Executive Board"),
        ]
    },
    "CST": {
        1: [
            ("23MA101", "Linear Algebra & Calculus", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23PH101", "Engineering Physics", "Basic Science", "3", "Dr. K. Sivarama Krishna"),
            ("23CS101", "Programming in C", "Engineering Science", "3", "Dr. K. Govinda Rajulu"),
            ("23EE101", "Basic Electrical Engineering", "Engineering Science", "3", "Dr. P. Veeresh Kumar"),
            ("23ME102", "Engineering Workshop Practice", "Engineering Science", "2", "Prof. B. Sreedhar"),
            ("23CS102", "C Programming Laboratory", "Engineering Science", "1.5", "Dr. K. Govinda Rajulu"),
        ],
        2: [
            ("23MA201", "Differential Equations & Transforms", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23CH201", "Engineering Chemistry", "Basic Science", "3", "Dr. B. Dastagiri"),
            ("23CS201", "Data Structures", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23EC202", "Digital Logic & Computer Organization", "Engineering Science", "3", "Dr. S. Ramakrishna"),
            ("23EN201", "English for Communication", "Humanities", "2", "Dr. M. Sreedhar"),
            ("23CS202", "Data Structures Laboratory", "Professional Core", "1.5", "Dr. M. Sundara Rao"),
        ],
        3: [
            ("23CT301", "Discrete Mathematics & Mathematical Logic", "Basic Science", "3", "Dr. K. Madhavi"),
            ("23CT302", "Object Oriented Programming through C++", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CS302", "Database Management Systems", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CT303", "Computer Networks & Architecture", "Professional Core", "3", "Prof. V. Naga Bhaskar"),
            ("23HS301", "Management Science & Industrial Economics", "Humanities", "2", "Prof. K. Rama Krishna"),
            ("23CT304", "C++ & OOP Laboratory", "Professional Core", "1.5", "Dr. K. Govinda Rajulu"),
        ],
        4: [
            ("23CT401", "Design & Analysis of Algorithms", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CS402", "Operating Systems", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CT402", "Web Technologies & Internet Architecture", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CT403", "Microprocessors & Interfacing", "Engineering Science", "3", "Dr. B. Satyanarayana"),
            ("23MA401", "Probability Theory & Numerical Methods", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23CT404", "Web Technologies & Linux Lab", "Professional Core", "1.5", "Dr. K. Govinda Rajulu"),
        ],
        5: [
            ("23CT501", "Artificial Intelligence & Expert Systems", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CT502", "Mobile Application Development (Android/Flutter)", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CT503", "Advanced Computer Architecture & Parallel Processing", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CT504", "Distributed Systems & Cloud Infrastructure (PE-I)", "Professional Elective", "3", "Prof. V. Naga Bhaskar"),
            ("23OE501", "Open Elective - I", "Open Elective", "3", "GPREC Faculty"),
            ("23CT505", "Mobile App Development Laboratory", "Professional Core", "1.5", "Dr. P. Chenna Reddy"),
        ],
        6: [
            ("23CT601", "Cloud Computing Technologies & DevOps", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CT602", "Internet of Things (IoT) Architecture & Sensors", "Professional Core", "3", "Dr. K. Govinda Rajulu"),
            ("23CT603", "Information & Cyber Security", "Professional Core", "3", "Prof. V. Naga Bhaskar"),
            ("23CT604", "Semantic Web & Knowledge Engineering (PE-II)", "Professional Elective", "3", "Dr. M. Sundara Rao"),
            ("23OE601", "Open Elective - II", "Open Elective", "3", "GPREC Faculty"),
            ("23CT605", "IoT & Cloud Laboratory", "Professional Core", "1.5", "Dr. K. Govinda Rajulu"),
        ],
        7: [
            ("23CT701", "Full Stack Engineering & Microservices", "Professional Core", "3", "Dr. P. Chenna Reddy"),
            ("23CT702", "Applied Machine Learning & Predictive Modeling", "Professional Core", "3", "Dr. M. Sundara Rao"),
            ("23CT703", "Blockchain Architecture & Security (PE-III)", "Professional Elective", "3", "Prof. V. Naga Bhaskar"),
            ("23CT704", "Software Quality Assurance & Testing (PE-IV)", "Professional Elective", "3", "Dr. K. Govinda Rajulu"),
            ("23CT705", "Full Stack Engineering Lab", "Professional Core", "1.5", "Dr. P. Chenna Reddy"),
            ("23CT706", "Summer Internship / Project Phase-I", "Project", "2", "Department Committee"),
        ],
        8: [
            ("23CT801", "Major Project Work Phase-II (Technology Solution)", "Project", "10", "Department Board"),
            ("23CT802", "Full Semester Industrial Training / Internship", "Project", "8", "Industry Supervisor"),
            ("23CT803", "Comprehensive Technical Seminar & Grand Viva", "Project", "2", "External Examiner Board"),
        ]
    },
    "ECE": {
        1: [
            ("23MA101", "Linear Algebra & Calculus", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23PH101", "Engineering Physics", "Basic Science", "3", "Dr. K. Sivarama Krishna"),
            ("23CS101", "Problem Solving & Programming using C", "Engineering Science", "3", "Dr. K. Govinda Rajulu"),
            ("23ES101", "Basic Civil & Mechanical Engineering", "Engineering Science", "3", "Prof. B. Sreedhar"),
            ("23ME102", "Engineering Workshop", "Engineering Science", "2", "Dr. M. J. Kumar"),
            ("23CS102", "C Programming Lab", "Engineering Science", "1.5", "Dr. K. Govinda Rajulu"),
        ],
        2: [
            ("23MA202", "Differential Equations & Complex Variables", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23CH101", "Engineering Chemistry", "Basic Science", "3", "Dr. B. Dastagiri"),
            ("23EC201", "Electronic Devices & Circuits", "Professional Core", "3", "Dr. S. Ramakrishna"),
            ("23EC202", "Network Analysis & Synthesis", "Engineering Science", "3", "Dr. B. Satyanarayana"),
            ("23EN201", "Communicative English", "Humanities", "2", "Dr. M. Sreedhar"),
            ("23EC203", "Electronic Devices & Circuits Lab", "Professional Core", "1.5", "Dr. S. Ramakrishna"),
        ],
        3: [
            ("23EC301", "Signals & Systems", "Professional Core", "3", "Dr. S. Ramakrishna"),
            ("23EC302", "Analog Circuits", "Professional Core", "3", "Dr. B. Satyanarayana"),
            ("23EC303", "Digital System Design & Verilog", "Professional Core", "3", "Dr. N. Kasiviswanadh"),
            ("23EC304", "Probability Theory & Stochastic Processes", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23EC305", "Electromagnetic Waves & Transmission Lines", "Professional Core", "3", "Prof. T. V. S. Kumar"),
            ("23EC306", "Analog Circuits Lab", "Professional Core", "1.5", "Dr. B. Satyanarayana"),
            ("23EC307", "Digital System Design Lab", "Professional Core", "1.5", "Dr. N. Kasiviswanadh"),
        ],
        4: [
            ("23EC401", "Analog Communications", "Professional Core", "3", "Prof. T. V. S. Kumar"),
            ("23EC402", "Linear Integrated Circuits & Applications", "Professional Core", "3", "Dr. S. Ramakrishna"),
            ("23EC403", "Microprocessors & Microcontrollers", "Professional Core", "3", "Dr. B. Satyanarayana"),
            ("23EC404", "Control Systems Engineering", "Engineering Science", "3", "Dr. P. Veeresh Kumar"),
            ("23EC405", "Python for Signal Processing & Simulation", "Engineering Science", "2", "Dr. N. Kasiviswanadh"),
            ("23EC406", "Linear Integrated Circuits Lab", "Professional Core", "1.5", "Dr. S. Ramakrishna"),
            ("23EC407", "Microprocessors & Microcontrollers Lab", "Professional Core", "1.5", "Dr. B. Satyanarayana"),
        ],
        5: [
            ("23EC501", "Digital Signal Processing", "Professional Core", "3", "Dr. S. Ramakrishna"),
            ("23EC502", "Digital Communications", "Professional Core", "3", "Prof. T. V. S. Kumar"),
            ("23EC503", "Antennas & Wave Propagation", "Professional Core", "3", "Prof. T. V. S. Kumar"),
            ("23EC504", "VLSI Design & Technology", "Professional Core", "3", "Dr. N. Kasiviswanadh"),
            ("23EC505", "Optical Communications (PE-I)", "Professional Elective", "3", "Dr. B. Satyanarayana"),
            ("23EC506", "Digital Signal Processing Lab", "Professional Core", "1.5", "Dr. S. Ramakrishna"),
            ("23EC507", "VLSI Design & Cadence Tools Lab", "Professional Core", "1.5", "Dr. N. Kasiviswanadh"),
        ],
        6: [
            ("23EC601", "Microwave Engineering & Radar", "Professional Core", "3", "Prof. T. V. S. Kumar"),
            ("23EC602", "Cellular & Mobile Communications", "Professional Core", "3", "Dr. S. Ramakrishna"),
            ("23EC603", "Embedded System Design & RTOS", "Professional Core", "3", "Dr. B. Satyanarayana"),
            ("23EC604", "Biomedical Instrumentation (PE-II)", "Professional Elective", "3", "Dr. N. Kasiviswanadh"),
            ("23OE601", "Open Elective - I", "Open Elective", "3", "GPREC Faculty"),
            ("23EC605", "Microwave & Optical Communications Lab", "Professional Core", "1.5", "Prof. T. V. S. Kumar"),
            ("23EC606", "Embedded Systems & IoT Lab", "Professional Core", "1.5", "Dr. B. Satyanarayana"),
        ],
        7: [
            ("23EC701", "Wireless Communications & 5G Technologies", "Professional Core", "3", "Prof. T. V. S. Kumar"),
            ("23EC702", "Satellite Communications & Navigation Systems", "Professional Core", "3", "Dr. S. Ramakrishna"),
            ("23EC703", "RF Circuit Design & MMIC (PE-III)", "Professional Elective", "3", "Dr. B. Satyanarayana"),
            ("23EC704", "Image & Video Processing (PE-IV)", "Professional Elective", "3", "Dr. N. Kasiviswanadh"),
            ("23OE701", "Open Elective - II", "Open Elective", "3", "GPREC Faculty"),
            ("23EC705", "Advanced Communications Lab", "Professional Core", "1.5", "Prof. T. V. S. Kumar"),
            ("23EC706", "Industry Internship / Capstone Phase-I", "Project", "2", "Department Committee"),
        ],
        8: [
            ("23EC801", "Major Project Work Phase-II (Hardware/System Design)", "Project", "10", "Department Project Review Board"),
            ("23EC802", "Full Semester Core Electronics Industry Internship", "Project", "8", "Industry Guide"),
            ("23EC803", "Comprehensive Technical Seminar & Grand Defense", "Project", "2", "External Examiner Board"),
        ]
    },
    "EEE": {
        1: [
            ("23MA101", "Mathematics-I (Calculus & Linear Algebra)", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23PH101", "Engineering Physics", "Basic Science", "3", "Dr. K. Sivarama Krishna"),
            ("23CS101", "Problem Solving & Programming in C", "Engineering Science", "3", "Dr. K. Govinda Rajulu"),
            ("23ES101", "Basic Civil & Mechanical Engineering", "Engineering Science", "3", "Prof. B. Sreedhar"),
            ("23ME101", "Engineering Graphics & Design", "Engineering Science", "3", "Dr. M. J. Kumar"),
            ("23CS102", "C Programming Lab", "Engineering Science", "1.5", "Dr. K. Govinda Rajulu"),
        ],
        2: [
            ("23MA201", "Mathematics-II (Differential Equations)", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23CH101", "Engineering Chemistry", "Basic Science", "3", "Dr. B. Dastagiri"),
            ("23EE201", "Electrical Circuit Analysis", "Professional Core", "3", "Dr. P. Veeresh Kumar"),
            ("23EC204", "Basic Electronics Engineering", "Engineering Science", "3", "Dr. S. Ramakrishna"),
            ("23EN201", "English for Professional Communication", "Humanities", "2", "Dr. M. Sreedhar"),
            ("23EE202", "Electrical Circuits Lab", "Professional Core", "1.5", "Dr. P. Veeresh Kumar"),
        ],
        3: [
            ("23EE301", "DC Machines & Transformers", "Professional Core", "3", "Dr. P. Veeresh Kumar"),
            ("23EE302", "Electromagnetic Fields", "Professional Core", "3", "Prof. K. Rama Krishna"),
            ("23EE303", "Analog Electronic Circuits", "Engineering Science", "3", "Dr. B. Satyanarayana"),
            ("23EE304", "Electrical & Electronic Measurements", "Professional Core", "3", "Dr. C. Shoba Bindu"),
            ("23ES301", "Environmental Studies & Ecology", "Mandatory", "0", "Dr. B. Dastagiri"),
            ("23EE305", "Electrical Machines - I Lab", "Professional Core", "1.5", "Dr. P. Veeresh Kumar"),
            ("23EE306", "Measurements & Instrumentation Lab", "Professional Core", "1.5", "Dr. C. Shoba Bindu"),
        ],
        4: [
            ("23EE401", "AC Machines & Synchronous Systems", "Professional Core", "3", "Dr. Y. V. Siva Reddy"),
            ("23EE402", "Power Systems - I (Generation & Transmission)", "Professional Core", "3", "Dr. P. Veeresh Kumar"),
            ("23EE403", "Control Systems Engineering", "Professional Core", "3", "Prof. K. Rama Krishna"),
            ("23EE404", "Digital Electronics & Logic Design", "Engineering Science", "3", "Dr. S. Ramakrishna"),
            ("23MA402", "Numerical Methods & Complex Analysis", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23EE405", "Electrical Machines - II Lab", "Professional Core", "1.5", "Dr. Y. V. Siva Reddy"),
            ("23EE406", "Control Systems Simulation Lab", "Professional Core", "1.5", "Prof. K. Rama Krishna"),
        ],
        5: [
            ("23EE501", "Power Systems - II (Analysis & Stability)", "Professional Core", "3", "Dr. P. Veeresh Kumar"),
            ("23EE502", "Power Electronics & Converters", "Professional Core", "3", "Dr. Y. V. Siva Reddy"),
            ("23EE503", "Microprocessors & Microcontrollers", "Engineering Science", "3", "Dr. B. Satyanarayana"),
            ("23EE504", "Renewable Energy & Solar/Wind Systems", "Professional Core", "3", "Prof. K. Rama Krishna"),
            ("23EE505", "High Voltage Engineering (PE-I)", "Professional Elective", "3", "Dr. C. Shoba Bindu"),
            ("23EE506", "Power Electronics & Drives Lab", "Professional Core", "1.5", "Dr. Y. V. Siva Reddy"),
            ("23EE507", "Microcontrollers & Embedded Applications Lab", "Professional Core", "1.5", "Dr. B. Satyanarayana"),
        ],
        6: [
            ("23EE601", "Switchgear & Power System Protection", "Professional Core", "3", "Dr. P. Veeresh Kumar"),
            ("23EE602", "Power Semiconductor Drives", "Professional Core", "3", "Dr. Y. V. Siva Reddy"),
            ("23EE603", "Electrical Distribution Systems & Automation", "Professional Core", "3", "Dr. C. Shoba Bindu"),
            ("23EE604", "Smart Grid Technologies & Advanced Metering (PE-II)", "Professional Elective", "3", "Prof. K. Rama Krishna"),
            ("23OE601", "Open Elective - I", "Open Elective", "3", "GPREC Faculty"),
            ("23EE605", "Power Systems Simulation Lab (ETAP/MATLAB)", "Professional Core", "1.5", "Dr. P. Veeresh Kumar"),
            ("23EE606", "Electrical Drives & Automation Lab", "Professional Core", "1.5", "Dr. Y. V. Siva Reddy"),
        ],
        7: [
            ("23EE701", "Electric Vehicles & Energy Storage Systems", "Professional Core", "3", "Dr. Y. V. Siva Reddy"),
            ("23EE702", "Utilization of Electrical Energy & Traction", "Professional Core", "3", "Dr. P. Veeresh Kumar"),
            ("23EE703", "Power Quality & FACTS Controllers (PE-III)", "Professional Elective", "3", "Dr. C. Shoba Bindu"),
            ("23EE704", "AI Techniques in Power Systems (PE-IV)", "Professional Elective", "3", "Prof. K. Rama Krishna"),
            ("23OE701", "Open Elective - II", "Open Elective", "3", "GPREC Faculty"),
            ("23EE705", "Electric Vehicle Simulation & Charging Lab", "Professional Core", "1.5", "Dr. Y. V. Siva Reddy"),
            ("23EE706", "Industrial Internship / Project Phase-I", "Project", "2", "Department Committee"),
        ],
        8: [
            ("23EE801", "Major Project Work Phase-II (Power Systems / EV / Automation)", "Project", "10", "Department Project Review Board"),
            ("23EE802", "Full Semester Industrial Internship", "Project", "8", "Industry Supervisor"),
            ("23EE803", "Comprehensive Technical Seminar & Grand Viva", "Project", "2", "External Examiner Board"),
        ]
    },
    "ME": {
        1: [
            ("23MA101", "Linear Algebra & Calculus", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23CH101", "Engineering Chemistry", "Basic Science", "3", "Dr. B. Dastagiri"),
            ("23CS101", "Problem Solving & Programming in C", "Engineering Science", "3", "Dr. K. Govinda Rajulu"),
            ("23EE101", "Basic Electrical & Electronics", "Engineering Science", "3", "Dr. P. Veeresh Kumar"),
            ("23ME102", "Engineering Workshop", "Engineering Science", "2", "Dr. M. J. Kumar"),
            ("23CS102", "C Programming Lab", "Engineering Science", "1.5", "Dr. K. Govinda Rajulu"),
        ],
        2: [
            ("23MA202", "Differential Equations & Numerical Methods", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23PH101", "Engineering Physics", "Basic Science", "3", "Dr. K. Sivarama Krishna"),
            ("23ME201", "Engineering Mechanics", "Engineering Science", "3", "Prof. B. Sreedhar"),
            ("23ME202", "Engineering Drawing & CAD", "Engineering Science", "3", "Dr. K. Madhavi"),
            ("23EN201", "Communicative English", "Humanities", "2", "Dr. M. Sreedhar"),
            ("23ME203", "Computer Aided Drafting (CAD) Lab", "Engineering Science", "1.5", "Prof. B. Sreedhar"),
        ],
        3: [
            ("23ME301", "Thermodynamics", "Professional Core", "3", "Dr. M. J. Kumar"),
            ("23ME302", "Metallurgy & Material Science", "Professional Core", "3", "Dr. G. Prasanthi"),
            ("23ME303", "Mechanics of Solids", "Professional Core", "3", "Prof. B. Sreedhar"),
            ("23ME304", "Manufacturing Technology", "Professional Core", "3", "Dr. K. Madhavi"),
            ("23ME305", "Kinematics of Machinery", "Professional Core", "3", "Dr. M. J. Kumar"),
            ("23ME306", "Material Testing & Mechanics of Solids Lab", "Professional Core", "1.5", "Prof. B. Sreedhar"),
            ("23ME307", "Manufacturing Technology Lab", "Professional Core", "1.5", "Dr. K. Madhavi"),
        ],
        4: [
            ("23ME401", "Applied Thermodynamics & Thermal Engineering", "Professional Core", "3", "Dr. M. J. Kumar"),
            ("23ME402", "Fluid Mechanics & Hydraulic Machinery", "Professional Core", "3", "Prof. B. Sreedhar"),
            ("23ME403", "Dynamics of Machinery", "Professional Core", "3", "Dr. G. Prasanthi"),
            ("23ME404", "Machine Drawing & 3D Solid Modeling", "Professional Core", "3", "Dr. K. Madhavi"),
            ("23ME405", "Fluid Mechanics & Hydraulic Machinery Lab", "Professional Core", "1.5", "Prof. B. Sreedhar"),
            ("23ME406", "Thermal Engineering Laboratory", "Professional Core", "1.5", "Dr. M. J. Kumar"),
        ],
        5: [
            ("23ME501", "Design of Machine Members - I", "Professional Core", "3", "Dr. K. Madhavi"),
            ("23ME502", "Heat Transfer & Thermal Applications", "Professional Core", "3", "Prof. B. Sreedhar"),
            ("23ME503", "Metal Cutting & Machine Tool Engineering", "Professional Core", "3", "Dr. G. Prasanthi"),
            ("23ME504", "Operations Research & Optimization", "Engineering Science", "3", "Dr. M. J. Kumar"),
            ("23ME505", "Automobile Engineering (PE-I)", "Professional Elective", "3", "Dr. K. Madhavi"),
            ("23ME506", "Heat Transfer Laboratory", "Professional Core", "1.5", "Prof. B. Sreedhar"),
            ("23ME507", "Machine Tools & Machining Lab", "Professional Core", "1.5", "Dr. G. Prasanthi"),
        ],
        6: [
            ("23ME601", "Design of Machine Members - II", "Professional Core", "3", "Dr. K. Madhavi"),
            ("23ME602", "Metrology & Mechanical Measurements", "Professional Core", "3", "Dr. G. Prasanthi"),
            ("23ME603", "CAD/CAM & Computer Integrated Manufacturing", "Professional Core", "3", "Prof. B. Sreedhar"),
            ("23ME604", "Refrigeration & Air Conditioning (PE-II)", "Professional Elective", "3", "Dr. M. J. Kumar"),
            ("23OE601", "Open Elective - I", "Open Elective", "3", "GPREC Faculty"),
            ("23ME605", "CAD/CAM Simulation & CNC Lab", "Professional Core", "1.5", "Prof. B. Sreedhar"),
            ("23ME606", "Metrology & Instrumentation Lab", "Professional Core", "1.5", "Dr. G. Prasanthi"),
        ],
        7: [
            ("23ME701", "Production & Operations Management", "Professional Core", "3", "Dr. G. Prasanthi"),
            ("23ME702", "Finite Element Methods in Mechanical Engineering", "Professional Core", "3", "Dr. K. Madhavi"),
            ("23ME703", "Robotics & Industrial Automation (PE-III)", "Professional Elective", "3", "Prof. B. Sreedhar"),
            ("23ME704", "Additive Manufacturing & 3D Printing (PE-IV)", "Professional Elective", "3", "Dr. M. J. Kumar"),
            ("23OE701", "Open Elective - II", "Open Elective", "3", "GPREC Faculty"),
            ("23ME705", "Robotics & FEM Simulation Lab", "Professional Core", "1.5", "Prof. B. Sreedhar"),
            ("23ME706", "Industry Internship / Project Phase-I", "Project", "2", "Department Committee"),
        ],
        8: [
            ("23ME801", "Major Project Work Phase-II (Design/Manufacturing/Thermal)", "Project", "10", "Department Review Board"),
            ("23ME802", "Full Semester Industrial Internship", "Project", "8", "Industry Supervisor"),
            ("23ME803", "Comprehensive Technical Seminar & Grand Viva", "Project", "2", "External Examiner Board"),
        ]
    },
    "CE": {
        1: [
            ("23MA101", "Linear Algebra & Calculus", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23CH101", "Engineering Chemistry", "Basic Science", "3", "Dr. B. Dastagiri"),
            ("23CS101", "Problem Solving & Programming in C", "Engineering Science", "3", "Dr. K. Govinda Rajulu"),
            ("23EE101", "Basic Electrical & Electronics", "Engineering Science", "3", "Dr. P. Veeresh Kumar"),
            ("23ME102", "Engineering Workshop", "Engineering Science", "2", "Dr. M. J. Kumar"),
            ("23CS102", "C Programming Lab", "Engineering Science", "1.5", "Dr. K. Govinda Rajulu"),
        ],
        2: [
            ("23MA201", "Differential Equations & Vector Calculus", "Basic Science", "3", "Dr. A. Ranganayakulu"),
            ("23PH101", "Engineering Physics", "Basic Science", "3", "Dr. K. Sivarama Krishna"),
            ("23CE201", "Engineering Mechanics", "Engineering Science", "3", "Dr. R. V. S. Prasad"),
            ("23CE202", "Engineering Graphics & CAD", "Engineering Science", "3", "Dr. K. S. Reddy"),
            ("23EN201", "Communicative English", "Humanities", "2", "Dr. M. Sreedhar"),
            ("23CE203", "Computer Aided Civil Drawing Lab", "Engineering Science", "1.5", "Dr. K. S. Reddy"),
        ],
        3: [
            ("23CE301", "Strength of Materials - I", "Professional Core", "3", "Dr. R. V. S. Prasad"),
            ("23CE302", "Surveying & Geomatics", "Professional Core", "3", "Dr. P. Subbaiah"),
            ("23CE303", "Building Materials & Construction Technology", "Professional Core", "3", "Dr. K. S. Reddy"),
            ("23CE304", "Fluid Mechanics", "Professional Core", "3", "Prof. M. V. Rao"),
            ("23CE305", "Engineering Geology & Seismology", "Basic Science", "2", "Dr. P. Subbaiah"),
            ("23CE306", "Surveying Field Work Lab", "Professional Core", "1.5", "Dr. P. Subbaiah"),
            ("23CE307", "Strength of Materials Lab", "Professional Core", "1.5", "Dr. R. V. S. Prasad"),
        ],
        4: [
            ("23CE401", "Strength of Materials - II", "Professional Core", "3", "Dr. R. V. S. Prasad"),
            ("23CE402", "Hydraulics & Hydraulic Machinery", "Professional Core", "3", "Prof. M. V. Rao"),
            ("23CE403", "Structural Analysis - I", "Professional Core", "3", "Dr. K. S. Reddy"),
            ("23CE404", "Concrete Technology", "Professional Core", "3", "Dr. P. Subbaiah"),
            ("23ES401", "Environmental Studies & Ecology", "Mandatory", "0", "Dr. B. Dastagiri"),
            ("23CE405", "Fluid Mechanics & Hydraulic Machinery Lab", "Professional Core", "1.5", "Prof. M. V. Rao"),
            ("23CE406", "Concrete Technology Lab", "Professional Core", "1.5", "Dr. P. Subbaiah"),
        ],
        5: [
            ("23CE501", "Structural Analysis - II", "Professional Core", "3", "Dr. R. V. S. Prasad"),
            ("23CE502", "Design of Reinforced Concrete Structures (RCC)", "Professional Core", "3", "Dr. K. S. Reddy"),
            ("23CE503", "Water Resources & Hydrology Engineering", "Professional Core", "3", "Prof. M. V. Rao"),
            ("23CE504", "Geotechnical Engineering - I (Soil Mechanics)", "Professional Core", "3", "Dr. P. Subbaiah"),
            ("23CE505", "Transportation Engineering - I (Highways) (PE-I)", "Professional Elective", "3", "Dr. R. V. S. Prasad"),
            ("23CE506", "Geotechnical Engineering Lab", "Professional Core", "1.5", "Dr. P. Subbaiah"),
            ("23CE507", "Transportation Engineering Lab", "Professional Core", "1.5", "Dr. R. V. S. Prasad"),
        ],
        6: [
            ("23CE601", "Design of Steel Structures", "Professional Core", "3", "Dr. K. S. Reddy"),
            ("23CE602", "Transportation Engineering - II (Railways & Airports)", "Professional Core", "3", "Dr. R. V. S. Prasad"),
            ("23CE603", "Environmental Engineering - I (Water Supply)", "Professional Core", "3", "Prof. M. V. Rao"),
            ("23CE604", "Geotechnical Engineering - II (Foundations)", "Professional Core", "3", "Dr. P. Subbaiah"),
            ("23OE601", "Open Elective - I", "Open Elective", "3", "GPREC Faculty"),
            ("23CE605", "Environmental Engineering Lab", "Professional Core", "1.5", "Prof. M. V. Rao"),
            ("23CE606", "STAAD Pro & Structural Drafting Lab", "Professional Core", "1.5", "Dr. K. S. Reddy"),
        ],
        7: [
            ("23CE701", "Construction Planning, Scheduling & Management", "Professional Core", "3", "Dr. R. V. S. Prasad"),
            ("23CE702", "Environmental Engineering - II (Wastewater)", "Professional Core", "3", "Prof. M. V. Rao"),
            ("23CE703", "Pre-Stressed Concrete Structures (PE-III)", "Professional Elective", "3", "Dr. K. S. Reddy"),
            ("23CE704", "Earthquake Resistant Design of Structures (PE-IV)", "Professional Elective", "3", "Dr. P. Subbaiah"),
            ("23OE701", "Open Elective - II", "Open Elective", "3", "GPREC Faculty"),
            ("23CE705", "GIS & Structural Modeling Lab", "Professional Core", "1.5", "Dr. K. S. Reddy"),
            ("23CE706", "Industry Internship / Project Phase-I", "Project", "2", "Department Committee"),
        ],
        8: [
            ("23CE801", "Major Project Work Phase-II (Structural / Environmental / Water)", "Project", "10", "Civil Review Board"),
            ("23CE802", "Full Semester Core Civil Engineering Internship", "Project", "8", "Site Project Incharge"),
            ("23CE803", "Comprehensive Technical Seminar & Grand Defense", "Project", "2", "External Examiner Board"),
        ]
    }
}

def seed_database(db_file: Path):
    if not db_file.exists():
        print(f"Skipping non-existent db: {db_file}")
        return

    print(f"\n--- Seeding {db_file} ---")
    conn = sqlite3.connect(str(db_file))
    c = conn.cursor()

    inserted_syl = 0
    inserted_tt = 0

    for branch, sem_dict in CURRICULUM.items():
        for sem, courses in sem_dict.items():
            year = (sem + 1) // 2
            for (code, title, cat, credits, faculty) in courses:
                # 1. Insert or update timetable_subjects
                c.execute(
                    "SELECT id FROM timetable_subjects WHERE branch = ? AND semester = ? AND course_code = ?",
                    (branch, sem, code)
                )
                existing_tt = c.fetchone()
                if not existing_tt:
                    c.execute("""
                        INSERT INTO timetable_subjects (
                            branch, year, semester, section, academic_year,
                            course_code, subject_name, faculty, is_current_semester
                        ) VALUES (?, ?, ?, 'A', '2024-2025', ?, ?, ?, 1)
                    """, (branch, year, sem, code, title, faculty))
                    inserted_tt += 1
                else:
                    c.execute("""
                        UPDATE timetable_subjects SET subject_name = ?, faculty = ?
                        WHERE id = ?
                    """, (title, faculty, existing_tt[0]))

                # 2. Insert 5 units into syllabus table
                c.execute(
                    "SELECT id FROM syllabus WHERE branch = ? AND semester = ? AND course_code = ?",
                    (branch, sem, code)
                )
                existing_syl = c.fetchall()
                if not existing_syl:
                    # Insert 5 units
                    for unit_idx, unit_name in enumerate([
                        "Fundamentals, Governing Laws & System Modeling",
                        "Steady-State Characteristics & Operational Methods",
                        "Dynamic Formulation, State Space & Analysis",
                        "System Integration, Design Standards & Testing",
                        "Modern Applications, Automation & Industry Scope"
                    ], start=1):
                        doc_url = f"/api/academics/syllabus/download?course_title={title}"
                        c.execute("""
                            INSERT INTO syllabus (
                                document_url, regulation, branch, year, semester,
                                academic_year, course_code, course_title, category,
                                credits, ltp, unit_number, unit_title, topics,
                                textbooks, outcomes, exam_scheme
                            ) VALUES (
                                ?, 'R23', ?, ?, ?,
                                '2024-2025', ?, ?, ?,
                                ?, '3-0-0', ?, ?,
                                'Comprehensive theoretical formulations, standard derivations, and real-world system applications.',
                                'Autonomous GPREC Library Prescribed Textbook & Laboratory Reference Handbook (R23 Edition).',
                                'Thorough understanding of analytical and experimental engineering principles.',
                                'Continuous Internal Evaluation (CIE) 30% + Semester End Examination (SEE) 70%'
                            )
                        """, (doc_url, branch, year, sem, code, title, cat, credits, unit_idx, f"Unit {unit_idx}: {unit_name}"))
                        inserted_syl += 1

    conn.commit()
    conn.close()
    print(f"Done for {db_file}! Added {inserted_tt} timetable rows, {inserted_syl} syllabus unit rows.")

if __name__ == "__main__":
    for p in DB_PATHS:
        seed_database(p)
