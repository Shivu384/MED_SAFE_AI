"""MedSafe AI — Drug Database: Drug list, interaction pairs, and prescription info."""

DRUG_LIST = [
    "Aspirin", "Warfarin", "Ibuprofen", "Paracetamol", "Metformin", "Atorvastatin",
    "Ramipril", "Amlodipine", "Lisinopril", "Omeprazole", "Pantoprazole", "Metoprolol",
    "Atenolol", "Amoxicillin", "Ciprofloxacin", "Azithromycin", "Cephalexin", "Doxycycline",
    "Metronidazole", "Clarithromycin", "Loratadine", "Cetirizine", "Fexofenadine",
    "Salbutamol", "Montelukast", "Prednisolone", "Dexamethasone", "Hydrocortisone",
    "Diazepam", "Alprazolam", "Clonazepam", "Sertraline", "Fluoxetine", "Escitalopram",
    "Amitriptyline", "Gabapentin", "Pregabalin", "Tramadol", "Codeine", "Morphine",
    "Clopidogrel", "Rosuvastatin", "Digoxin", "Furosemide", "Spironolactone",
    "Hydrochlorothiazide", "Alendronate", "Calcium", "Vitamin D", "Folic Acid", "Iron",
    "Levothyroxine", "Insulin", "Glipizide", "Sitagliptin", "Empagliflozin",
]

INTERACTIONS_DB = [
    {
        "drugs": ["Aspirin", "Warfarin"],
        "severity": "high",
        "desc": (
            "Concurrent use significantly increases bleeding risk. "
            "Warfarin's anticoagulant effect is enhanced by aspirin. "
            "Avoid combination unless specifically prescribed and monitored."
        ),
    },
    {
        "drugs": ["Aspirin", "Ibuprofen"],
        "severity": "moderate",
        "desc": (
            "Both are NSAIDs; combined use increases risk of GI bleeding and ulcers. "
            "Ibuprofen may also reduce aspirin's cardioprotective effect."
        ),
    },
    {
        "drugs": ["Ibuprofen", "Warfarin"],
        "severity": "high",
        "desc": (
            "NSAIDs can displace warfarin from protein binding sites, "
            "increasing bleeding risk and altering INR unpredictably."
        ),
    },
    {
        "drugs": ["Metformin", "Alcohol"],
        "severity": "high",
        "desc": (
            "Alcohol combined with Metformin increases the risk of lactic acidosis, "
            "a rare but serious condition."
        ),
    },
    {
        "drugs": ["Ciprofloxacin", "Antacids"],
        "severity": "moderate",
        "desc": (
            "Antacids containing magnesium/aluminum reduce ciprofloxacin absorption "
            "by up to 90%. Take ciprofloxacin 2 hours before or 6 hours after antacids."
        ),
    },
    {
        "drugs": ["Sertraline", "Tramadol"],
        "severity": "high",
        "desc": (
            "Risk of serotonin syndrome — a potentially life-threatening condition. "
            "Symptoms include agitation, high fever, rapid heart rate."
        ),
    },
    {
        "drugs": ["Furosemide", "Digoxin"],
        "severity": "moderate",
        "desc": (
            "Furosemide can cause hypokalemia which enhances digoxin toxicity. "
            "Monitor electrolytes and digoxin levels."
        ),
    },
    {
        "drugs": ["Metoprolol", "Verapamil"],
        "severity": "high",
        "desc": (
            "Combination may cause severe bradycardia, heart block, or cardiac failure. "
            "Generally contraindicated."
        ),
    },
    {
        "drugs": ["Clopidogrel", "Omeprazole"],
        "severity": "moderate",
        "desc": (
            "Omeprazole may reduce the antiplatelet effect of clopidogrel "
            "by inhibiting CYP2C19 enzyme activation."
        ),
    },
    {
        "drugs": ["Amlodipine", "Simvastatin"],
        "severity": "moderate",
        "desc": (
            "Amlodipine can increase simvastatin plasma levels, "
            "raising the risk of muscle-related side effects (myopathy)."
        ),
    },
    {
        "drugs": ["Levothyroxine", "Calcium"],
        "severity": "moderate",
        "desc": (
            "Calcium can decrease levothyroxine absorption. "
            "Take levothyroxine at least 4 hours apart from calcium supplements."
        ),
    },
    {
        "drugs": ["Metformin", "Furosemide"],
        "severity": "low",
        "desc": (
            "Furosemide may increase metformin plasma levels. "
            "Monitor renal function during combined use."
        ),
    },
    {
        "drugs": ["Aspirin", "Methotrexate"],
        "severity": "high",
        "desc": (
            "Aspirin reduces methotrexate clearance leading to toxicity "
            "including bone marrow suppression."
        ),
    },
    {
        "drugs": ["Fluoxetine", "Tramadol"],
        "severity": "high",
        "desc": (
            "High risk of serotonin syndrome. Both increase serotonergic activity. "
            "Avoid combination."
        ),
    },
    {
        "drugs": ["Ramipril", "Spironolactone"],
        "severity": "moderate",
        "desc": (
            "Combined use increases risk of hyperkalemia (high potassium). "
            "Monitor serum potassium levels."
        ),
    },
    {
        "drugs": ["Amoxicillin", "Warfarin"],
        "severity": "moderate",
        "desc": (
            "Antibiotics can alter gut flora reducing Vitamin K synthesis, "
            "potentially enhancing warfarin's effect and increasing bleeding risk."
        ),
    },
    {
        "drugs": ["Diazepam", "Alcohol"],
        "severity": "high",
        "desc": (
            "Both are CNS depressants. Combination can cause excessive sedation, "
            "respiratory depression, and death."
        ),
    },
    {
        "drugs": ["Ibuprofen", "Lisinopril"],
        "severity": "moderate",
        "desc": (
            "NSAIDs can reduce the antihypertensive effect of ACE inhibitors "
            "and cause acute kidney injury."
        ),
    },
    {
        "drugs": ["Codeine", "Diazepam"],
        "severity": "high",
        "desc": (
            "Both depress the CNS. Combined use drastically increases risk "
            "of respiratory depression."
        ),
    },
]

PRESCRIPTION_DB = {
    "metformin": {
        "salt": "Metformin Hydrochloride",
        "use": "Type 2 Diabetes Management",
        "desc": (
            "Helps control blood sugar levels by reducing glucose production "
            "in the liver and improving insulin sensitivity."
        ),
    },
    "atorvastatin": {
        "salt": "Atorvastatin Calcium",
        "use": "Cholesterol Management",
        "desc": (
            "Reduces 'bad' LDL cholesterol and triglycerides, and slightly "
            "increases 'good' HDL cholesterol. Used for cardiovascular risk reduction."
        ),
    },
    "ramipril": {
        "salt": "Ramipril",
        "use": "Hypertension / Heart Failure",
        "desc": (
            "ACE inhibitor that relaxes blood vessels, lowers blood pressure, "
            "and reduces the workload on the heart."
        ),
    },
    "amlodipine": {
        "salt": "Amlodipine Besylate",
        "use": "Hypertension / Angina",
        "desc": (
            "Calcium channel blocker that relaxes blood vessels, allowing the "
            "heart to pump blood more easily and reducing chest pain."
        ),
    },
    "omeprazole": {
        "salt": "Omeprazole Magnesium",
        "use": "Acid Reflux / GERD / Ulcers",
        "desc": (
            "Proton pump inhibitor that reduces stomach acid production. "
            "Used to treat heartburn, GERD, and gastric ulcers."
        ),
    },
    "pantoprazole": {
        "salt": "Pantoprazole Sodium",
        "use": "Acid Reflux / GERD",
        "desc": (
            "Reduces the amount of acid your stomach makes. "
            "Used to treat conditions like GERD and erosive esophagitis."
        ),
    },
    "aspirin": {
        "salt": "Acetylsalicylic Acid",
        "use": "Pain Relief / Blood Thinner / Anti-inflammatory",
        "desc": (
            "Used for pain, fever, and inflammation. Low-dose aspirin is widely "
            "used as a blood thinner to prevent heart attacks and strokes."
        ),
    },
    "paracetamol": {
        "salt": "Acetaminophen / Paracetamol",
        "use": "Pain Relief / Fever",
        "desc": (
            "A common over-the-counter analgesic and antipyretic. "
            "Used to relieve mild to moderate pain and reduce fever."
        ),
    },
    "ibuprofen": {
        "salt": "Ibuprofen",
        "use": "Pain Relief / Anti-inflammatory / Fever",
        "desc": (
            "NSAID used to reduce pain, fever, and inflammation. "
            "Commonly used for headaches, muscle aches, arthritis, and menstrual cramps."
        ),
    },
    "sertraline": {
        "salt": "Sertraline Hydrochloride",
        "use": "Depression / Anxiety Disorders",
        "desc": (
            "SSRI antidepressant used to treat depression, panic disorder, "
            "OCD, PTSD, and social anxiety."
        ),
    },
    "levothyroxine": {
        "salt": "Levothyroxine Sodium (T4)",
        "use": "Hypothyroidism",
        "desc": (
            "Synthetic thyroid hormone that replaces or supplements the natural "
            "thyroid hormone. Used when the thyroid gland does not produce enough."
        ),
    },
    "warfarin": {
        "salt": "Warfarin Sodium",
        "use": "Blood Clot Prevention",
        "desc": (
            "Anticoagulant (blood thinner) used to prevent and treat blood clots, "
            "including DVT, pulmonary embolism, and stroke prevention in atrial fibrillation."
        ),
    },
    "ciprofloxacin": {
        "salt": "Ciprofloxacin Hydrochloride",
        "use": "Bacterial Infections (Antibiotic)",
        "desc": (
            "Broad-spectrum antibiotic used to treat various bacterial infections "
            "including urinary tract, respiratory, and skin infections."
        ),
    },
    "amoxicillin": {
        "salt": "Amoxicillin Trihydrate",
        "use": "Bacterial Infections (Antibiotic)",
        "desc": (
            "Penicillin-type antibiotic used to treat bacterial infections "
            "like ear infections, pneumonia, and strep throat."
        ),
    },
    "lisinopril": {
        "salt": "Lisinopril",
        "use": "Hypertension / Heart Failure",
        "desc": (
            "ACE inhibitor used to treat high blood pressure and heart failure. "
            "Also used to improve survival after a heart attack."
        ),
    },
    "metoprolol": {
        "salt": "Metoprolol Succinate / Tartrate",
        "use": "Hypertension / Heart Conditions",
        "desc": (
            "Beta-blocker used to treat high blood pressure, angina, and heart failure. "
            "Slows heart rate and reduces the heart's workload."
        ),
    },
    "furosemide": {
        "salt": "Furosemide",
        "use": "Fluid Retention / Hypertension",
        "desc": (
            "Loop diuretic ('water pill') that helps the kidneys eliminate excess "
            "salt and water. Used for edema in heart failure and hypertension."
        ),
    },
    "prednisolone": {
        "salt": "Prednisolone",
        "use": "Inflammation / Autoimmune Conditions",
        "desc": (
            "Corticosteroid used to reduce inflammation and suppress the immune "
            "system in conditions like asthma, arthritis, and allergic reactions."
        ),
    },
}
