"""
Authoritative Institutional Knowledge Base for GPREC AI Student Assistant
Contains verified records for:
1. Branches & Academic Programs
2. Campus Navigation, Department Locations & Google Maps URLs
3. Student Administrative Procedures (Internships, Lab Component Requisition, etc.)
"""

import re
from typing import Dict, Any, Optional, List

# =============================================================================
# 1. Authoritative College Branches & Programs
# =============================================================================

COLLEGE_OVERVIEW = {
    "name": "G. Pulla Reddy Engineering College (Autonomous)",
    "established": 1984,
    "founder": "Sri G. Pulla Reddy garu",
    "affiliation": "Affiliated to Jawaharlal Nehru Technological University Anantapur (JNTUA), Ananthapuramu",
    "accreditation": "Accredited by NAAC with 'A+' Grade, NBA Accredited for eligible UG programs",
    "status": "Autonomous Institution approved by AICTE, New Delhi and UGC",
    "location": "Nandyal Road, Kurnool, Andhra Pradesh - 518007",
    "google_maps": "https://www.google.com/maps/search/?api=1&query=G.+Pulla+Reddy+Engineering+College+Kurnool"
}

BRANCHES_DATA = {
    "summary": (
        "G. Pulla Reddy Engineering College (Autonomous), Kurnool offers **9 Undergraduate (B.Tech) Programs**, "
        "**5 Postgraduate (M.Tech) Specializations**, and **MCA (Master of Computer Applications)** along with recognized Ph.D. Research Centers."
    ),
    "ug_branches": [
        {
            "code": "CSE",
            "name": "Computer Science & Engineering",
            "degree": "B.Tech",
            "duration": "4 Years",
            "established": "1991",
            "intake": "180+"
        },
        {
            "code": "CSBS",
            "name": "Computer Science & Business Systems",
            "degree": "B.Tech",
            "duration": "4 Years",
            "established": "2020",
            "intake": "60"
        },
        {
            "code": "CST",
            "name": "Computer Science & Technology",
            "degree": "B.Tech",
            "duration": "4 Years",
            "established": "2021",
            "intake": "60"
        },
        {
            "code": "CSM",
            "name": "CSE (Artificial Intelligence & Machine Learning)",
            "degree": "B.Tech",
            "duration": "4 Years",
            "established": "2020",
            "intake": "120"
        },
        {
            "code": "CSD",
            "name": "CSE (Data Science)",
            "degree": "B.Tech",
            "duration": "4 Years",
            "established": "2021",
            "intake": "60"
        },
        {
            "code": "ECE",
            "name": "Electronics & Communication Engineering",
            "degree": "B.Tech",
            "duration": "4 Years",
            "established": "1984",
            "intake": "180"
        },
        {
            "code": "EEE",
            "name": "Electrical & Electronics Engineering",
            "degree": "B.Tech",
            "duration": "4 Years",
            "established": "1994",
            "intake": "120"
        },
        {
            "code": "ME",
            "name": "Mechanical Engineering",
            "degree": "B.Tech",
            "duration": "4 Years",
            "established": "1984",
            "intake": "120"
        },
        {
            "code": "CE",
            "name": "Civil Engineering",
            "degree": "B.Tech",
            "duration": "4 Years",
            "established": "1984",
            "intake": "120"
        }
    ],
    "pg_branches": [
        {
            "name": "VLSI & Embedded Systems",
            "department": "ECE",
            "degree": "M.Tech",
            "duration": "2 Years"
        },
        {
            "name": "Computer Science & Engineering",
            "department": "CSE",
            "degree": "M.Tech",
            "duration": "2 Years"
        },
        {
            "name": "Structural Engineering",
            "department": "Civil Engineering",
            "degree": "M.Tech",
            "duration": "2 Years"
        },
        {
            "name": "Power Electronics & Electric Drives",
            "department": "EEE",
            "degree": "M.Tech",
            "duration": "2 Years"
        },
        {
            "name": "Thermal Engineering",
            "department": "Mechanical Engineering",
            "degree": "M.Tech",
            "duration": "2 Years"
        },
        {
            "name": "Master of Computer Applications (MCA)",
            "department": "Computer Applications",
            "degree": "MCA",
            "duration": "2 Years"
        }
    ]
}

# =============================================================================
# 2. Campus Locations & Department Google Maps URLs
# =============================================================================

CAMPUS_LOCATIONS = {
    "ece": {
        "title": "Department of Electronics & Communication Engineering (ECE)",
        "block": "Block-2 (ECE & EEE Academic Complex), 1st & 2nd Floors",
        "description": "Houses HOD chamber, departmental faculty rooms, Communication Systems Lab, VLSI Design Lab, DSP & Microprocessors Lab, and Embedded Systems Lab.",
        "maps_url": "https://maps.app.goo.gl/CUaYC9XkaEWAzmEm6"
    },
    "cse": {
        "title": "Department of Computer Science & Engineering (CSE / CST / CSD / CSBS)",
        "block": "Silver Jubilee Block / CSE Block (Block-4), Ground, 1st & 2nd Floors",
        "description": "Houses CSE HOD chamber, High-Performance Computing Lab, Cloud & IoT Lab, and Advanced Software Engineering Labs.",
        "maps_url": "https://maps.app.goo.gl/5Fn8yLFC9zUTcc8bA"
    },
    "csm": {
        "title": "Department of CSE - Artificial Intelligence & Machine Learning (CSM)",
        "block": "Silver Jubilee Block (Block-4), AI & Deep Learning Wing",
        "description": "Houses CSM departmental laboratories, GPU Computing Workstations, and Generative AI research centers.",
        "maps_url": "https://maps.app.goo.gl/6KLeRBvZ84eSB4xQ9"
    },
    "eee": {
        "title": "Department of Electrical & Electronics Engineering (EEE)",
        "block": "Block-2 (East Wing), Ground & 1st Floor",
        "description": "Houses EEE HOD chamber, Electrical Machines Lab, Power Systems Simulation Lab, Power Electronics & Drives Lab, and Control Systems Lab.",
        "maps_url": "https://maps.app.goo.gl/R9PGXKToctVA69696"
    },
    "mech": {
        "title": "Department of Mechanical Engineering (ME)",
        "block": "Block-3 & Heavy Machinery / Central Workshop Complex",
        "description": "Houses Mechanical HOD chamber, CAD/CAM Center, Thermal Engineering Lab, Heat Transfer Lab, Metrology Lab, Machine Tools Workshop, and Foundry/Welding Shop.",
        "maps_url": "https://maps.app.goo.gl/m4ANRbcDRkD4sJYYA"
    },
    "civil": {
        "title": "Department of Civil Engineering (CE)",
        "block": "Block-1 (Civil Engineering Block), Ground & 1st Floor",
        "description": "Houses Civil HOD chamber, Strength of Materials Lab, Surveying Lab, Geotechnical Engineering Lab, Concrete Technology Lab, and Environmental Engineering Lab.",
        "maps_url": "https://maps.app.goo.gl/DVgekvP6GcJq14n98"
    },
    "admin": {
        "title": "Administrative Block & Principal Office",
        "block": "Main Administrative Block (Block-1), Ground Floor (Near Main Entrance)",
        "description": "Houses Principal Chamber, Director Office, Accounts & Fee Payment Section, Admissions Cell, and Student Affairs Office.",
        "maps_url": "https://www.google.com/maps/search/?api=1&query=GPREC+Kurnool+Admin+Block"
    },
    "library": {
        "title": "Central Library & Digital Knowledge Center",
        "block": "Independent Central Library Building (Adjacent to Main Quadrangle)",
        "description": "Working Hours: 8:00 AM to 8:00 PM (Reading room open until 10:00 PM during exam periods). Over 65,000+ volumes, IEEE digital access, DELNET, and reference books.",
        "maps_url": "https://www.google.com/maps/search/?api=1&query=GPREC+Kurnool+Central+Library"
    },
    "tpo": {
        "title": "Training & Placement Cell (T&P Cell)",
        "block": "Ramanujan Block / Placement Complex, 1st Floor",
        "description": "Headed by Training & Placement Officer (TPO). Handles campus recruitment, CRT programs, corporate tie-ups, and student internship approvals.",
        "maps_url": "https://www.google.com/maps/search/?api=1&query=GPREC+Kurnool+Placement+Cell"
    },
    "exam_cell": {
        "title": "Examination Cell & Autonomous Section",
        "block": "Main Administrative Block, 1st Floor",
        "description": "Controller of Examinations (CoE) office. Handles end-semester exam notifications, fee collection, hall ticket distribution, grade sheets, and transcripts.",
        "maps_url": "https://www.google.com/maps/search/?api=1&query=GPREC+Kurnool+Exam+Cell"
    },
    "auditorium": {
        "title": "Srinivasa Ramanujan Auditorium & Open Air Theatre",
        "block": "Adjacent to Silver Jubilee Block",
        "description": "Venue for college fests, technical symposiums, orientation ceremonies, CRT drives, and academic conferences.",
        "maps_url": "https://www.google.com/maps/search/?api=1&query=GPREC+Kurnool+Auditorium"
    }
}

# =============================================================================
# 3. Procedural Workflows: Internships & Component Procurement
# =============================================================================

INTERNSHIP_WORKFLOW = """### 💼 GPREC Official Internship Application & Approval Procedure

#### 1. Whom to Approach:
1. **Department Faculty Internship Coordinator**: Contact your branch internship coordinator for initial documentation and syllabus compliance review.
2. **Head of the Department (HOD)**: Submits academic recommendation and endorses the NOC.
3. **Training & Placement Cell (TPO)**: Located on the 1st Floor of Ramanujan Block for official college No Objection Certificates (NOC) and corporate verification.

---

#### 2. Step-by-Step Approval Process:
1. **Secure Offer Letter**: Receive an internship offer from an AICTE-approved company, industrial firm, or government platform (e.g., Internshala, APSCHE, or Eduskills).
2. **Obtain NOC Requisition Form**: Collect the official **"Application for No Objection Certificate (NOC)"** from the Department Office or download it from the student portal.
3. **Attach Documents**: Attach a copy of the company offer letter containing internship duration, role, mode (online/offline), and company supervisor contact info.
4. **Faculty Coordinator Verification**: Submit to your departmental internship coordinator to verify that the internship dates do not conflict with mandatory semester mid-exams or laboratory requirements.
5. **HOD Endorsement & Principal Seal**: Obtain HOD signature. The document is forwarded to the T&P Cell / Principal's Office, which issues the official college NOC stamped with the college seal and dispatch reference number.
6. **Logbook & Weekly Reports**: Maintain a weekly training diary signed by your external industry mentor.
7. **Credit Evaluation**: At the end of the internship, submit the Completion Certificate and Internship Technical Report to the department for viva-voce evaluation under R20/R23 academic credits.
"""

COMPONENT_PROCUREMENT_WORKFLOW = """### 🔬 GPREC Department Lab Component & Equipment Procurement Process

#### 1. Whom to Approach:
1. **Respective Department Lab Technician / Store Keeper**: For component availability and indent form issuance.
2. **Project Guide / Faculty Mentor**: To verify and sign the component requisition list.
3. **Lab Faculty In-Charge & HOD**: For final endorsement and sanction.

---

#### 2. Step-by-Step Requisition Process:
1. **Identify Required Components**: Finalize your hardware Bill of Materials (e.g., Microcontrollers, Arduino, Sensors, CRO, Multimeters, Motors, ICs, Power Supplies, Communication Modules).
2. **Collect Lab Indent Slip**: Collect the **"Lab Equipment / Component Requisition Slip" (Indent Form)** from your departmental lab technician or stores in-charge.
3. **Fill Indent Details**:
   - Project Title & Guide Name
   - Student Names & University Roll Numbers
   - Component Name, Part Number, and Quantity required
   - Purpose (Minor Project / Major Project / Research / Competition)
4. **Guide Endorsement**: Get the requisition slip signed by your Project Guide / Faculty Mentor.
5. **Lab In-Charge Approval**: Submit the slip to the Lab Faculty In-Charge for authorization.
6. **Issue & Stock Register Entry**: Hand the authorized slip to the Lab Technician. The technician logs the serial numbers and date in the Department Component Issue Register and issues the items.
7. **Safe Return & Lab Clearance**:
   - All non-consumable equipment must be returned in proper working order upon project completion.
   - The Lab Technician inspects the returned items and signs your **Lab Clearance / "No Dues" Form** required for hall ticket and degree issuance.
"""

# =============================================================================
# 4. Instant Query Lookup Router
# =============================================================================

def lookup_institutional_knowledge(query: str) -> Optional[Dict[str, Any]]:
    """
    Checks if a query explicitly asks about verified GPREC institutional topics
    (lab procurement process, college internship NOC process, campus block directions,
    or GPREC branches/programs) without hijacking general/technical questions.
    """
    q = query.lower().strip()

    # --- Query: Lab Component Procurement / Indent ---
    is_procurement = (
        re.search(r'\b(indent|requisition|procure|procurement|issue component|take component)\b', q)
        or (
            re.search(r'\b(lab equipment|hardware|components?)\b', q)
            and any(k in q for k in ("process", "procedure", "approach", "issue", "borrow", "obtain", "gprec", "college", "lab tech", "store"))
            and "components of" not in q
            and "hardware of" not in q
        )
    )
    if is_procurement:
        return {
            "answer": COMPONENT_PROCUREMENT_WORKFLOW,
            "sources": [
                {"title": "GPREC Academic Laboratories", "url": "https://www.gprec.ac.in/academics/laboratories/"},
                {"title": "GPREC Department Laboratories Guideline", "url": COLLEGE_OVERVIEW["google_maps"]}
            ]
        }

    # --- Query: GPREC Internships / NOC Procedure ---
    is_gprec_internship = (
        re.search(r'\b(internship|internships|noc)\b', q)
        and any(k in q for k in ("gprec", "college", "approach", "whom", "process", "procedure", "approval", "noc", "credit", "hod", "tpo", "permission", "certificate", "submit"))
    )
    if is_gprec_internship:
        return {
            "answer": INTERNSHIP_WORKFLOW,
            "sources": [
                {"title": "GPREC Training & Placement Cell", "url": "https://www.gprec.ac.in/training-placements/"},
                {"title": "T&P Cell Location (Ramanujan Block)", "url": CAMPUS_LOCATIONS["tpo"]["maps_url"]}
            ]
        }

    # --- Query: Location / Department Block Navigation ---
    has_location_intent = bool(
        re.search(r'\b(where is|where are|where can i find|locate|location of|directions to|which block|campus map|situated)\b', q)
        or (re.search(r'\b(map|directions|block)\b', q) and any(k in q for k in ("gprec", "college", "campus", "department", "dept", "library", "tpo", "hostel", "auditorium")))
    )
    if has_location_intent:
        target = None
        location_matchers = [
            ("csm", r'\b(csm|ai\s*&\s*ml|aiml)\b'),
            ("ece", r'\bece\b'),
            ("cse", r'\b(cse|cst|csd|csbs)\b'),
            ("eee", r'\beee\b'),
            ("mech", r'\b(mech|mechanical)\b'),
            ("civil", r'\b(civil|ce department)\b'),
            ("library", r'\b(library|central library)\b'),
            ("tpo", r'\b(tpo|placement cell|training and placement)\b'),
            ("exam_cell", r'\b(exam cell|examination cell)\b'),
            ("auditorium", r'\bauditorium\b'),
            ("admin", r'\b(admin|principal|administrative)\b'),
        ]
        for key, pat in location_matchers:
            if re.search(pat, q):
                target = CAMPUS_LOCATIONS.get(key)
                break

        if not target and re.search(r'\b(department|block|campus|gprec)\b', q):
            target = CAMPUS_LOCATIONS["admin"]

        if target:
            answer = (
                f"📍 **Campus Navigation: {target['title']}**\n\n"
                f"• **Campus Block**: {target['block']}\n"
                f"• **Key Facilities**: {target['description']}\n\n"
                f"🗺️ **Google Maps Directions**:\n"
                f"[Click here to view on Google Maps]({target['maps_url']})\n\n"
                f"*Located at G. Pulla Reddy Engineering College (Autonomous), Nandyal Road, Kurnool, AP 518007.*"
            )
            return {
                "answer": answer,
                "sources": [
                    {"title": f"Google Maps: {target['title']}", "url": target['maps_url']},
                    {"title": "GPREC Campus Map", "url": COLLEGE_OVERVIEW["google_maps"]}
                ]
            }

    # --- Query: GPREC Branches / Academic Programs ---
    is_branches_query = bool(
        re.search(r'\b(how many|all|available|list|what|which)\s+(b\.?tech\s+|m\.?tech\s+|ug\s+|pg\s+)?(branches|departments|courses offered|specializations)\b', q)
        or (re.search(r'\bbranches\b', q) and any(k in q for k in ("gprec", "college", "b.tech", "btech", "m.tech", "mtech", "engineering")))
    )
    if is_branches_query:
        ug_rows = "\n".join([
            f"| **{b['code']}** | {b['name']} | {b['degree']} | {b['duration']} | {b['intake']} |"
            for b in BRANCHES_DATA["ug_branches"]
        ])
        pg_rows = "\n".join([
            f"| **{p['name']}** | {p['department']} | {p['degree']} | {p['duration']} |"
            for p in BRANCHES_DATA["pg_branches"]
        ])

        answer = (
            f"🏛️ **G. Pulla Reddy Engineering College (Autonomous), Kurnool**\n"
            f"*{COLLEGE_OVERVIEW['affiliation']} | {COLLEGE_OVERVIEW['accreditation']}*\n\n"
            f"GPREC offers a total of **{len(BRANCHES_DATA['ug_branches'])} Undergraduate (B.Tech) Branches**, "
            f"**{len(BRANCHES_DATA['pg_branches'])} Postgraduate Specializations**, and Ph.D. research programs.\n\n"
            f"### 🎓 Undergraduate (B.Tech) Branches (9 Branches):\n\n"
            f"| Code | Full Branch Name | Degree | Duration | Annual Intake |\n"
            f"| :--- | :--- | :---: | :---: | :---: |\n"
            f"{ug_rows}\n\n"
            f"### 🔬 Postgraduate Programs (M.Tech & MCA):\n\n"
            f"| Specialization | Department | Degree | Duration |\n"
            f"| :--- | :--- | :---: | :---: |\n"
            f"{pg_rows}\n\n"
            f"📌 **Key Accreditations**: All eligible B.Tech programs (CE, EEE, ME, ECE, CSE) are accredited by **NBA (Tier-I)** and the institution is accredited with **'A+' Grade by NAAC**."
        )

        return {
            "answer": answer,
            "sources": [
                {"title": "GPREC Official Academic Programs", "url": "https://www.gprec.ac.in/academics/departments/"},
                {"title": "GPREC Campus Location", "url": COLLEGE_OVERVIEW["google_maps"]}
            ]
        }

    return None
