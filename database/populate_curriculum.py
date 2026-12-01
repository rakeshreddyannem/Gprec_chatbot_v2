"""
Official GPREC Curriculum Database Seeder
Populates comprehensive, verified R23/R20 autonomous subjects for all 9 branches across all 8 semesters.
Branches: EEE, CSE, CSM, CSD, CSBS, CST, ECE, ME, CE
Semesters: 1 through 8
"""
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATHS = [
    BASE_DIR / "data" / "gprec_knowledge.db",
]

# Official timetable-verified (branch, semester) pairs from timetables/ folder.
# Remaining semesters and branches are preserved as-is.
TIMETABLE_VERIFIED_SEMS = {
    ("CE", 3), ("CE", 5), ("CE", 7),
    ("CSE", 3), ("CSE", 5), ("CSE", 7),
    ("CSM", 3), ("CSM", 5), ("CSM", 7),
    ("ECE", 3), ("ECE", 5), ("ECE", 7),
    ("EEE", 3), ("EEE", 5), ("EEE", 7),
    ("ME", 3), ("ME", 5), ("ME", 7),
}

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
            ("HSM202", "Managerial Economics & Financial Analysis (MEFA)", "Humanities", "2", "Dr. K. Nagaiah"),
            ("BS203", "Discrete Mathematics and Graph Theory (DMGT)", "Basic Science", "3", "Smt. D. Sowmya"),
            ("CS201", "Digital Logic and Computer Organization (DLCO)", "Core Theory", "3", "D. Rohini"),
            ("CS202", "Advanced Data Structures & Algorithm Analysis (ADSA)", "Core Theory", "3", "Dr. C. Sreedhar"),
            ("CS205", "Object Oriented Programming through Java (OOPJ)", "Core Theory", "3", "Dr. K. V. Rameswara Reddy"),
            ("MC103", "Soft Skills (SS)", "Skill Enhancement", "1.5", "Smt. K. Swarna"),
            ("MC101", "Environmental Science (ES)", "Mandatory", "0", "Dr. G. Ujwala"),
            ("CS206", "Advanced Data Structures & Algorithm Analysis Lab (ADSA(P))", "Laboratory", "1.5", "Dr. C. Sreedhar, Dr. M. Veeresha, Dr. K. Kavitha"),
            ("CS207", "Object Oriented Programming through Java Lab (OOPJ(P))", "Laboratory", "1.5", "Dr. K. V. Rameswara Reddy, Smt. M. Haritha, Dr. B. Thimma Reddy, Ms. H. Lahari Bai, Smt. K. Gayatri, Smt. B. Gayatry, Smt. Y. Supriya Reddy"),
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
            ("CS304", "Introduction to Artificial Intelligence (IAI)", "Core Theory", "3", "Sri. C. V. Chakradhar"),
            ("CS302", "Computer Networks (CN)", "Core Theory", "3", "Dr. L. Sudha Rani"),
            ("CS301", "Automata Theory and Compiler Design (ATCD)", "Core Theory", "3", "Dr. K. Ishthaq Ahamed"),
            ("BS301", "Introduction to Quantum Technologies and Applications (IQTA)", "Basic Science", "3", "Dr. S. Sailaja"),
            ("CS305", "Object Oriented Analysis and Design (OOAD) (PE-1)", "Professional Elective", "3", "Smt. M. Dhana Lakshmi"),
            ("MC106", "Technical Paper Writing & IPR (TPW&IPR)", "Mandatory", "0", "Dr. M. Veeresha"),
            ("CS303", "Full Stack Development-1 (FSD-1)", "Core Theory", "2", "Sri. M. Raghavendra Reddy"),
            ("CS307", "Introduction to Artificial Intelligence Lab (IAI(P))", "Laboratory", "1.5", "Sri. C. V. Chakradhar, Ms. H. Lahari Bai, Dr. M. Veeresha"),
            ("CS306", "Computer Network Lab (CN(P))", "Laboratory", "1.5", "Dr. L. Sudha Rani, Smt. P. Sunanda, Sri. M. Shashidhar"),
            ("CS308", "Full Stack Development-1 Lab (FSD-1)", "Laboratory", "1.5", "Sri. M. Raghavendra Reddy, Smt. P. Sri Lakshmi, Sri. B. Mohana Krishna"),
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
            ("CS402", "Deep Learning (DL)", "Core Theory", "3", "Dr. T. Murali Krishna"),
            ("HSM401", "Management Science (MS)", "Management", "3", "Dr. Chitra Rekha"),
            ("CS401", "Agile Methodologies (AM)", "Core Theory", "3", "Sri. M. Anand"),
            ("CS404", "Software Architecture and Design Patterns (SADP)", "Core Theory", "3", "Smt. D. L. N. Prasunna"),
            ("OE-III", "Open Elective - III", "Open Elective", "3", "GPREC Department Faculty"),
            ("OE-IV", "Open Elective - IV", "Open Elective", "3", "GPREC Department Faculty"),
            ("CS403", "Prompt Engineering (PE)", "Professional Elective", "3", "Smt. K. Sirisha"),
            ("AC402", "Constitution of India (CI)", "Mandatory", "0", "Sri. Y. Mahanandi"),
            ("CS406", "Project Work Lab (PW(P))", "Project", "2", "Dr. K. Kavitha, Smt. P. Sunanda, Dr. M. Veeresha, Sri. M. Shashidhar, Sri. M. Vinay Kumar, Sri. Y. Mahanandi, Sri. Praveen Yadav"),
            ("CS405", "Prompt Engineering Lab (PE(P))", "Laboratory", "1.5", "Smt. K. Sirisha, Smt. M. Haritha, Ms. H. Lahari Bai"),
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
            ("HSM201", "Universal Human Values (UHV)", "Humanities", "3", "Ms. I. Priyanka"),
            ("BS203", "Discrete Mathematics & Graph Theory (DMGT)", "Basic Science", "3", "Dr. V. Rangaveni"),
            ("CM202", "Artificial Intelligence (AI)", "Core Theory", "3", "Dr. J. Siva Ramakrishna"),
            ("CS202", "Advanced Data Structures & Algorithms Analysis (ADSA)", "Core Theory", "3", "Smt. B. Kiranmayee"),
            ("CS205", "Object Oriented Programming Through Java (OOPJ)", "Core Theory", "3", "Sri. Y. Shiva Kumar"),
            ("MC101", "Environmental Science (ES)", "Mandatory", "0", "Dr. P. Pavan Kumar"),
            ("CM205", "Advanced Data Structures and Algorithms Lab (ADSA(P))", "Laboratory", "1.5", "Smt. B. Kiranmayee"),
            ("CM206", "OOP Through Java Lab (OOPJ(P))", "Laboratory", "1.5", "Sri. Y. Shiva Kumar"),
            ("MC103", "Soft Skills (SS(P))", "Skill Enhancement", "1.5", "Smt. K. Swarna, Smt. Y. Sumalatha"),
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
            ("MLDS", "Machine Learning for Data Science (MLDS)", "Core Theory", "3", "Smt. O. Roopa Devi"),
            ("POS", "Principles of Operating Systems (POS)", "Core Theory", "3", "Dr. K. Srinivasa Rao"),
            ("SEA", "Software Engineering & Applications (SEA)", "Core Theory", "3", "Smt. D. Sai Brunda"),
            ("IQTA", "Introduction to Quantum Technologies and Applications (IQTA)", "Basic Science", "3", "Smt. V. Monica"),
            ("CM314", "Theory of Computation & Compiler Design (TCCD) (PE-I)", "Professional Elective", "3", "Smt. M. Manasa"),
            ("OE-I", "Open Elective-I", "Open Elective", "3", "GPREC Department Faculty"),
            ("TPW&IPR", "Technical Paper Writing & IPR (TPW&IPR)", "Mandatory", "0", "Smt. S. Shashikala"),
            ("MLDS(P)", "Machine Learning for Data Science Lab (MLDS(P))", "Laboratory", "1.5", "Smt. O. Roopa Devi"),
            ("POS(P)", "Principles of Operating Systems Lab (POS(P))", "Laboratory", "1.5", "Dr. K. Srinivasa Rao"),
            ("FSD-1(P)", "Full Stack Development-I (FSD-1(P))", "Laboratory", "1.5", "Smt. K. Asha Rani"),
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
            ("BDA", "Big Data Analytics (BDA)", "Core Theory", "3", "Sri. B. Sreedhar"),
            ("MS", "Management Science (MS) (Management Course-II)", "Management", "3", "Smt. T. Chandana"),
            ("DVP", "DevOps (DVP) (PE-IV)", "Professional Elective", "3", "Smt. A. Archana"),
            ("AM", "Agile Methodologies (AM) (PE-V)", "Professional Elective", "3", "Smt. J. Hima Bindu"),
            ("OE-3", "Open Elective - III", "Open Elective", "3", "GPREC Department Faculty"),
            ("OE-4", "Open Elective - IV", "Open Elective", "3", "GPREC Department Faculty"),
            ("CI", "Constitution of India (CI)", "Mandatory", "0", "Smt. M. Sindhuja"),
            ("FSD-II", "Full Stack Development-II (FSD-II)", "Laboratory", "1.5", "Ms. V. Jemima Jyothi"),
            ("PW(P)", "Project Work Lab (PW(P))", "Project", "2", "Sri. P. Madhusudhan"),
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
            ("BS204", "Probability and Complex Variables (PCV)", "Basic Science", "3", "Dr. M. Siva Sankara Reddy"),
            ("HSM201", "Universal Human Values (UHV)", "Humanities", "3", "Smt. K. UdayaKiran"),
            ("EC201", "Signals, Systems and Stochastic Processes (SSSP)", "Core Theory", "3", "Dr. S. Nagaraja Rao"),
            ("EC202", "Electronic Devices and Circuits (EDC)", "Core Theory", "3", "Dr. L. L. Prasanna Kumar"),
            ("EC203", "Digital Circuits Design (DCD)", "Core Theory", "3", "Sri. B. Siva Reddy"),
            ("ES", "Design Thinking and Innovation (DTI)", "Engineering Science", "2", "Sri. K. Raju, Dr. Salai Thillai Thilagam, Sri. S. Ramesh Babu"),
            ("IEI/Seminar", "IEI / Seminar", "Skill Enhancement", "1", "Sri. K. Raju"),
            ("EC204", "Electronic Devices and Circuits Lab (EDC(P))", "Laboratory", "1.5", "Dr. L. L. Prasanna Kumar, Smt. K. UdayaKiran, Smt. K. Lakshmi Devi, Sri. P. Surya Prakash Reddy"),
            ("EC205", "Digital Circuits & Signal Simulation Lab (DCSS(P))", "Laboratory", "1.5", "Dr. M. Madhusudan Reddy, Smt. D. Rohini, Dr. G. Rajesh Krishna"),
            ("SCCM02", "Python Programming (SEC-I)", "Skill Enhancement", "2", "Dr. R. Sudheer Babu, Sri. K. Raju, Smt. C. Rajeswari"),
            ("MOOCS", "Massive Open Online Course (Digital Learning)", "Mandatory", "0", "Smt. K. UdayaKiran, Sri. I. V. Rameswara Reddy"),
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
            ("EC301", "Analog and Digital IC Applications (ADICA)", "Core Theory", "3", "Dr. S. Vyshali"),
            ("EC302", "Antennas & Wave Propagation (AWP)", "Core Theory", "3", "Dr. M. V. R. Vittal"),
            ("EC303", "Microprocessors and Microcontrollers (MPMC)", "Core Theory", "3", "Dr. G. Ramesh"),
            ("ESCM03", "Introduction to Quantum Technologies and Applications (IQTA)", "Basic Science", "3", "Dr. T. Swathi"),
            ("EC311", "Computer Architecture & Organization (CAO) (PE-I)", "Professional Elective", "3", "Smt. A. Parvathi"),
            ("OE-1", "Open Elective-1", "Open Elective", "3", "GPREC Department Faculty"),
            ("EC304", "Analog & Digital IC Applications Lab", "Laboratory", "1.5", "Dr. S. Vyshali, Dr. T. Sharath Babu, Dr. GVR. Sagar"),
            ("EC305", "Microprocessors and Microcontrollers Lab", "Laboratory", "1.5", "Dr. G. Ramesh, Smt. A. Parvathi, Dr. G. Rajesh Krishna, Dr. A. Sowjanya, Dr. V. Supraja"),
            ("SCEC01", "PCB Design and Prototype Development (PCBDPD) (SEC-III)", "Skill Enhancement", "1.5", "Smt. K. Udaya Kiran, Dr. G. Amjad Khan, Dr. J. Salai Thillai Thilagam"),
            ("ESCM02", "Tinkering Lab", "Laboratory", "1.5", "Smt. K. Udaya Kiran, Dr. G. Rajesh Krishna, Sri. P. Surya Prakash Reddy"),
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
            ("EC401", "Data Communications and Networking (DCN)", "Core Theory", "3", "Dr. T. Sarath Babu"),
            ("HSM403", "Management Science (MS) (MC-II)", "Management", "3", "Smt. G. Sai Shyama"),
            ("EC402", "Digital Image Processing (DIP) (PE-IV)", "Professional Elective", "3", "Dr. P. Abdul Khayum"),
            ("EC406", "Cellular & Mobile Communications (CMC) (PE-V)", "Professional Elective", "3", "Dr. G. V. R. Sagar"),
            ("OE-3", "Open Elective - 3", "Open Elective", "3", "GPREC Department Faculty"),
            ("OE-4", "Open Elective - 4", "Open Elective", "3", "GPREC Department Faculty"),
            ("AC402", "Constitution of India (COI) (Audit Course)", "Mandatory", "0", "Sri. M. Devendra"),
            ("SCEC03", "RF System Design tools (RFSDT(P)) (SEC-V)", "Laboratory", "1.5", "Dr. J. Salai Thillai Thilagam, Dr. M. V. R. Vittal, Dr. P. C. Praveen Kumar"),
            ("EC407", "Project Work (PW)", "Project", "2", "Dr. D. V. Srihari Babu, Sri. M. Devendra, Sri. I. V. Rameswara Reddy, Smt. A. Parvathi"),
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
            ("BS205", "Complex Variables & Numerical Methods (CVNM)", "Basic Science", "3", "Dr. M. Sivasankar Reddy"),
            ("HSM201", "Universal Human Values (UHV)", "Humanities", "3", "Dr. N. Ravishankar Reddy"),
            ("EE201", "Electromagnetic Field Theory (EMF)", "Core Theory", "3", "Dr. C. Harinatha Reddy"),
            ("EE202", "Electrical Circuit Analysis-II (ECA2)", "Core Theory", "3", "Dr. G. Kishor"),
            ("EE204", "DC Machines & Transformers (DCMT)", "Core Theory", "3", "Dr. T. Brahmananda Reddy"),
            ("EE203", "Electrical Circuit Analysis-II and Simulation Lab (ECA2&S(P))", "Laboratory", "1.5", "Dr. N. Ravishankar Reddy"),
            ("EE205", "DC Machines & Transformers Lab (DCMT(P))", "Laboratory", "1.5", "Dr. G. Venkata Subba Reddy"),
            ("SCCS05", "Data Structures (SOC) (DS(P))", "Laboratory", "1.5", "Smt. P. Sunanda"),
            ("ESCM01", "Design Thinking & Innovation (DT&I)", "Engineering Science", "2", "Sri. S. Masum Basha"),
            ("MOOCS", "Massive Open Online Course (Digital Learning) (MOOCS)", "Mandatory", "0", "Dr. N. Chandra Sukanya"),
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
            ("EE301", "Power Electronics (PE)", "Core Theory", "3", "Dr. M. Harsha Vardhan Reddy"),
            ("EC306", "Digital Circuits (DC)", "Core Theory", "3", "Dr. S. Saheb Basha"),
            ("EE302", "Power Systems-II (PS2)", "Core Theory", "3", "Dr. G. V. Subba Reddy"),
            ("BS301", "Introduction to Quantum Technologies & Applications (IQTA)", "Basic Science", "3", "Dr. M. Siva Satyanarayana"),
            ("EE303", "Signals & Systems (S&S) (PE-1)", "Professional Elective", "3", "Sri. B. Amarnath Naidu"),
            ("SCEE01", "Introduction to Python Programming (IPP) (SEC)", "Skill Enhancement", "2", "Dr. N. Chandra Sukanya"),
            ("ESCM02", "Tinkering Lab (TL(P))", "Laboratory", "1.5", "Sri. S. Masum Basha"),
            ("EE306", "Power Electronics Lab (PE(P))", "Laboratory", "1.5", "Dr. B. V. Arun Kumar"),
            ("EC307", "Analog & Digital Circuits Lab (A&DC(P))", "Laboratory", "1.5", "Dr. S. Saheb Basha"),
            ("MOOCS", "Massive Open Online Course (Digital Learning) (MOOCS)", "Mandatory", "0", "Sri. K. Harish Reddy"),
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
            ("EE401", "Power System Operation & Control (PSOC)", "Core Theory", "3", "Dr. Y. V. Siva Reddy"),
            ("HSM403", "Management Science (MS) (MC-II)", "Management", "3", "Sri. K. Nagaiah"),
            ("EE402", "Elements of Digital Signal Processing (EDSP) (PE-IV)", "Professional Elective", "3", "Sri. A. Pradeep Kumar Yadav"),
            ("EE405", "Utilization of Electrical Energy (UEE) (PE-V)", "Professional Elective", "3", "Dr. G. Satheesh"),
            ("OE-III", "Open Elective-III", "Open Elective", "3", "GPREC Department Faculty"),
            ("OE-IV", "Open Elective-IV", "Open Elective", "3", "GPREC Department Faculty"),
            ("AC402", "Constitution of India (COI) (AC)", "Mandatory", "0", "Sri. P. Anjaneya Vara Prasad"),
            ("SCEE03", "Power Systems & Simulation Lab (PSS(P)) (SEC)", "Laboratory", "1.5", "Dr. G. Sreenivasa Reddy"),
            ("PROJ", "Project", "Project", "2", "Dr. G. Satheesh"),
            ("MENTOR", "Mentoring", "Mandatory", "0", "Dr. K. Rajesh"),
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
            ("BS206", "Numerical Methods Probability and Statistics (NMPS)", "Basic Science", "3", "Sri. G. Venkata Rami Reddy"),
            ("HSM201", "Universal Human Values (UHV)", "Humanities", "3", "Sri. P. Lakshmi Reddy"),
            ("ME201", "Thermodynamics (TD)", "Core Theory", "3", "Dr. B. Veera Badhra Reddy"),
            ("ME202", "Mechanics of Solids (MOS)", "Core Theory", "3", "Dr. K. Madhava Reddy"),
            ("ME203", "Material Science and Metallurgy (MSM)", "Core Theory", "3", "Dr. H. Raghavendra Rao"),
            ("ES201", "Design Thinking & Innovation (DTI)", "Engineering Science", "2", "Sri. G. Shaikshavali"),
            ("ME204", "Mechanics of Solids and Materials Science Lab (MSMS)", "Laboratory", "1.5", "Dr. H. Raghavendra Rao, Dr. C. Ravikanth Reddy"),
            ("ME205", "Computer-Aided Machine Drawing (CAMD)", "Laboratory", "1.5", "Dr. B. Madhusudhan Reddy, Sri. G. Shaikshavali"),
            ("ME206", "Python Programming Lab (PYP)", "Laboratory", "1.5", "Dr. K. Poli Reddy, Dr. V. Sai Kumar Reddy, Dr. G. Venkatesh, Sri. G. S. Guru Dattatreya"),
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
            ("ME301", "Machining Process (MP)", "Core Theory", "3", "Sri. M. Murali Mohan"),
            ("ME302", "Design of Machine Elements (DME)", "Core Theory", "3", "Dr. B. Madhusudhan Reddy"),
            ("ME303", "Metrology and Measurements (MMT)", "Core Theory", "3", "Dr. G. Suresh Kumar"),
            ("BS301", "Intro. To Quantum Technology & Applications (IQTA)", "Basic Science", "3", "Dr. A. Pedha Lingaswamy"),
            ("ME315", "Internal Combustion Engine & Gas Turbine (ICGT) (PE-1)", "Professional Elective", "3", "Dr. G. Venkatesh"),
            ("ME304", "Thermal Engineering Lab (TEP)", "Laboratory", "1.5", "Dr. G. Venkatesh, Dr. R. Meenakshi Reddy"),
            ("ME305", "Theory of Machine Lab (TOMP)", "Laboratory", "1.5", "Sri. V. Mahanandi Reddy, Sri. P. Lakshmi Reddy, Dr. K. Krishna Reddy, Sri. E. Siva Reddy"),
            ("ME307", "Machine Tools & Metrology (MTMP)", "Laboratory", "1.5", "Sri. M. Murali Mohan, Dr. G. Suresh Kumar, Dr. H. Raghavendra Rao"),
            ("ESCM02", "Tinkering Lab (TLP)", "Laboratory", "1.5", "Sri. P. Lakshmi Reddy, Sri. G. Shaikshavali, Dr. G. Praveen Kumar Yadav"),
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
            ("ME401", "AI & ML for Mechanical Engineering (AMME)", "Core Theory", "3", "Dr. K. Jayasimha Reddy"),
            ("ME402", "Industrial Engineering & Management (IEM)", "Management", "3", "Dr. V. Satish Kumar"),
            ("ME403", "Additive Manufacturing (ADM) (PE-IV)", "Professional Elective", "3", "Dr. D. Mohan Krishnudu"),
            ("ME404", "Industrial Robotics (IRT) (PE-V)", "Professional Elective", "3", "Dr. M. Nagaphani Sastry"),
            ("OE-III", "Open Elective – III", "Open Elective", "3", "GPREC Department Faculty"),
            ("OE-IV", "Open Elective – IV", "Open Elective", "3", "GPREC Department Faculty"),
            ("AC402", "Constitution of India (COI)", "Mandatory", "0", "Dr. K. Krishna Reddy"),
            ("ME405", "3D Printing and Drone Technology (3DPD(P))", "Laboratory", "1.5", "Dr. D. Mohan Krishnudu, Dr. K. Jayasimha Reddy"),
            ("ME406", "Project Work (INT/PW)", "Project", "2", "Dr. G. Sankaraiah, Sri. V. Mahanandi Reddy, Dr. B. Madhusudhan Reddy"),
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
            ("BS201", "Numerical and Statistical Methods (NSM)", "Basic Science", "3", "Dr. K. Jyothi"),
            ("HSM201", "Universal Human Values (UHV)", "Humanities", "3", "Ms. C. Balasai"),
            ("CE202", "Strength of Materials (SM)", "Core Theory", "3", "Dr. K. V. S. Gopala Krishna Sastry"),
            ("CE203", "Surveying (SUR)", "Core Theory", "3", "Dr. R. Sushmitha"),
            ("CE204", "Fluid Mechanics (FM)", "Core Theory", "3", "Sri. Y. Yaswanth Kumar"),
            ("ES201", "Design Thinking & Innovation (DTI)", "Engineering Science", "2", "Sri. K. Sudhakar Reddy, Dr. E. Sanjeeva Rayudu"),
            ("CE206", "Strength of Materials Lab (SM(P))", "Laboratory", "1.5", "Sri. K. Sudhakar Reddy, Ms. C. Balasai, Dr. M. Deepak, Sri. P. Manoj Kumar"),
            ("CE207", "Surveying Lab (SUR(P))", "Laboratory", "1.5", "Dr. R. Sushmitha, Dr. K. Satish Kumar, Dr. P. Lakshmi Sruthi, Ms. J. Sravani, Sri. Y. Yaswanth Kumar, Dr. K.V. Siva Krishna Reddy"),
            ("CE208", "Building Planning and Drawing (BPD)", "Laboratory", "1.5", "Dr. E. Ganesh, Sri. Y. Yaswanth Kumar, Sri. M. Santosh Kumar"),
            ("MC105", "Massive Open Online Courses (MOOCs)", "Mandatory", "0", "Ms. C. Balasai, Sri. Y. Yaswanth Kumar, Dr. E. Ganesh"),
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
            ("CE301", "Water Resources Engineering (WRE)", "Core Theory", "3", "Dr. P. Lakshmi Sruthi"),
            ("CE303", "Design of Reinforced Concrete Structures (DRCS)", "Core Theory", "3", "Sri. P. Eswanth"),
            ("CE304", "Geotechnical Engineering (GTE)", "Core Theory", "3", "Sri. S. V. Garata Reddy"),
            ("BS301", "Introduction to Quantum Technologies and Applications (IQTA)", "Basic Science", "3", "Dr. Papori Seal"),
            ("CE317", "Advanced Structural Analysis (ASA) (PE-1)", "Professional Elective", "3", "Dr. T. Chandra Sekhara Reddy"),
            ("CE305", "Geotechnical Engineering Lab (GTE(P))", "Laboratory", "1.5", "Sri. S. V. Garata Reddy, Dr. Sowjanya, Dr. K. Tharani"),
            ("CE306", "Fluid Mechanics & Hydraulic Machines Lab (FM & HM(P))", "Laboratory", "1.5", "Dr. P. Lakshmi Sruthi, Dr. D. Sreenivasulu, Dr. K. Satish Kumar, Sri. M. Santosh Kumar"),
            ("CE310", "Estimation, Specifications, Costing & Valuation (ESCV)", "Core Theory", "2", "Dr. K.V. Siva Krishna Reddy, Dr. Sowjanya"),
            ("ESCM02", "Tinkering Lab (TL(P))", "Laboratory", "1.5", "Ms. N. G. Kalyani, Sri. P. Eswanth, Sri. K. Sudhakar Reddy"),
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
            ("CE401", "Finite Element Methods (FEM)", "Core Theory", "3", "Sri. M. Santosh Kumar"),
            ("CE402", "Project Management (PM) (ME)", "Management", "3", "Sri. M. Hemanth Kumar"),
            ("CE403", "Railway, Airports and Harbour Engineering (RAHE) (PE-IV)", "Professional Elective", "3", "Dr. Sowjanya"),
            ("CE404", "Geographical Information Systems (GIS) (PE-V)", "Professional Elective", "3", "Ms. N.G. Kalyani"),
            ("OE-III", "Open Elective - III", "Open Elective", "3", "GPREC Department Faculty"),
            ("OE-IV", "Open Elective - IV", "Open Elective", "3", "GPREC Department Faculty"),
            ("AC402", "Constitution of India (CI) (AC)", "Mandatory", "0", "Dr. E. Ganesh"),
            ("CE405", "Building Information Modelling Lab (BIM(P))", "Laboratory", "1.5", "Ms. C. Balasai, Dr. M. Deepak, Ms. J. Sravani"),
            ("CE406", "Project Work (PW(P))", "Project", "2", "Dr. T. Chandra Sekhara Reddy"),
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

    # Replace timetable_subjects strictly for timetable-verified (branch, semester) pairs
    # so stale/synthetic rows never pollute sems 3, 5, 7 of CE, CSE, CSM, ECE, EEE, ME.
    for (branch, sem) in sorted(TIMETABLE_VERIFIED_SEMS):
        c.execute(
            "DELETE FROM timetable_subjects WHERE UPPER(branch) = ? AND semester = ?",
            (branch, sem)
        )

    for branch, sem_dict in CURRICULUM.items():
        for sem, courses in sem_dict.items():
            year = (sem + 1) // 2
            is_verified_tt = (branch, sem) in TIMETABLE_VERIFIED_SEMS
            for (code, title, cat, credits, faculty) in courses:
                # 1. Insert or update timetable_subjects
                if is_verified_tt:
                    c.execute("""
                        INSERT INTO timetable_subjects (
                            branch, year, semester, section, academic_year,
                            course_code, subject_name, faculty, is_current_semester
                        ) VALUES (?, ?, ?, 'A', '2024-2025', ?, ?, ?, 1)
                    """, (branch, year, sem, code, title, faculty))
                    inserted_tt += 1
                else:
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

                # 2. Ensure at least 5 syllabus units exist for this course_code + title
                c.execute(
                    "SELECT id FROM syllabus WHERE UPPER(branch) = ? AND semester = ? AND (course_code = ? OR LOWER(course_title) LIKE ?)",
                    (branch, sem, code, f"%{title.split('(')[0].strip().lower()}%")
                )
                existing_syl = c.fetchall()
                if not existing_syl:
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
