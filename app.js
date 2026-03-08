/* =====================================================
   MedSafe AI — Application Logic
   All 5 Modules: Interaction Checker, Prescription
   Analyzer, Symptom Solver, Side-Effect Monitor,
   Emergency Risk Predictor
   ===================================================== */

'use strict';

/* ── Background Particles ── */
(function initParticles() {
    const container = document.getElementById('bgParticles');
    if (!container) return;
    const colors = ['#00d4ff', '#a78bfa', '#00ff88', '#ffffff'];
    for (let i = 0; i < 28; i++) {
        const p = document.createElement('div');
        p.className = 'particle';
        const size = Math.random() * 4 + 1;
        p.style.cssText = `
      width:${size}px; height:${size}px;
      left:${Math.random() * 100}%;
      background:${colors[Math.floor(Math.random() * colors.length)]};
      animation-duration:${Math.random() * 20 + 15}s;
      animation-delay:${Math.random() * 15}s;
    `;
        container.appendChild(p);
    }
})();

/* ── Navbar scroll ── */
window.addEventListener('scroll', () => {
    document.getElementById('navbar').classList.toggle('scrolled', window.scrollY > 20);
    highlightNavLink();
});

document.getElementById('navToggle').addEventListener('click', () => {
    document.getElementById('navLinks').classList.toggle('open');
});

function highlightNavLink() {
    const sections = ['home', 'modules', 'interaction-checker', 'prescription', 'symptoms', 'side-effects', 'emergency'];
    let current = 'home';
    sections.forEach(id => {
        const el = document.getElementById(id);
        if (el && window.scrollY >= el.offsetTop - 120) current = id;
    });
    document.querySelectorAll('.nav-link').forEach(l => {
        l.classList.toggle('active', l.dataset.section === current);
    });
}

/* ── Smooth scroll for nav links ── */
document.querySelectorAll('a[href^="#"]').forEach(a => {
    a.addEventListener('click', e => {
        e.preventDefault();
        const target = document.querySelector(a.getAttribute('href'));
        if (target) target.scrollIntoView({ behavior: 'smooth' });
        document.getElementById('navLinks').classList.remove('open');
    });
});

/* ═══════════════════════════════════════════════════
   KNOWLEDGE BASE
   ═══════════════════════════════════════════════════ */

const DRUG_LIST = [
    'Aspirin', 'Warfarin', 'Ibuprofen', 'Paracetamol', 'Metformin', 'Atorvastatin',
    'Ramipril', 'Amlodipine', 'Lisinopril', 'Omeprazole', 'Pantoprazole', 'Metoprolol',
    'Atenolol', 'Amoxicillin', 'Ciprofloxacin', 'Azithromycin', 'Cephalexin', 'Doxycycline',
    'Metronidazole', 'Clarithromycin', 'Loratadine', 'Cetirizine', 'Fexofenadine',
    'Salbutamol', 'Montelukast', 'Prednisolone', 'Dexamethasone', 'Hydrocortisone',
    'Diazepam', 'Alprazolam', 'Clonazepam', 'Sertraline', 'Fluoxetine', 'Escitalopram',
    'Amitriptyline', 'Gabapentin', 'Pregabalin', 'Tramadol', 'Codeine', 'Morphine',
    'Clopidogrel', 'Atorvastatin', 'Rosuvastatin', 'Digoxin', 'Furosemide', 'Spironolactone',
    'Hydrochlorothiazide', 'Alendronate', 'Calcium', 'Vitamin D', 'Folic Acid', 'Iron',
    'Levothyroxine', 'Insulin', 'Glipizide', 'Sitagliptin', 'Empagliflozin'
];

const INTERACTIONS_DB = [
    {
        drugs: ['Aspirin', 'Warfarin'], severity: 'high',
        desc: 'Concurrent use significantly increases bleeding risk. Warfarin\'s anticoagulant effect is enhanced by aspirin. Avoid combination unless specifically prescribed and monitored.'
    },
    {
        drugs: ['Aspirin', 'Ibuprofen'], severity: 'moderate',
        desc: 'Both are NSAIDs; combined use increases risk of GI bleeding and ulcers. Ibuprofen may also reduce aspirin\'s cardioprotective effect.'
    },
    {
        drugs: ['Ibuprofen', 'Warfarin'], severity: 'high',
        desc: 'NSAIDs can displace warfarin from protein binding sites, increasing bleeding risk and altering INR unpredictably.'
    },
    {
        drugs: ['Metformin', 'Alcohol'], severity: 'high',
        desc: 'Alcohol combined with Metformin increases the risk of lactic acidosis, a rare but serious condition.'
    },
    {
        drugs: ['Warfarin', 'Aspirin'], severity: 'high',
        desc: 'Major interaction — heightened risk of internal bleeding. Close INR monitoring required.'
    },
    {
        drugs: ['Ciprofloxacin', 'Antacids'], severity: 'moderate',
        desc: 'Antacids containing magnesium/aluminum reduce ciprofloxacin absorption by up to 90%. Take ciprofloxacin 2 hours before or 6 hours after antacids.'
    },
    {
        drugs: ['Sertraline', 'Tramadol'], severity: 'high',
        desc: 'Risk of serotonin syndrome — a potentially life-threatening condition. Symptoms include agitation, high fever, rapid heart rate.'
    },
    {
        drugs: ['Furosemide', 'Digoxin'], severity: 'moderate',
        desc: 'Furosemide can cause hypokalemia which enhances digoxin toxicity. Monitor electrolytes and digoxin levels.'
    },
    {
        drugs: ['Metoprolol', 'Verapamil'], severity: 'high',
        desc: 'Combination may cause severe bradycardia, heart block, or cardiac failure. Generally contraindicated.'
    },
    {
        drugs: ['Clopidogrel', 'Omeprazole'], severity: 'moderate',
        desc: 'Omeprazole may reduce the antiplatelet effect of clopidogrel by inhibiting CYP2C19 enzyme activation.'
    },
    {
        drugs: ['Amlodipine', 'Simvastatin'], severity: 'moderate',
        desc: 'Amlodipine can increase simvastatin plasma levels, raising the risk of muscle-related side effects (myopathy).'
    },
    {
        drugs: ['Levothyroxine', 'Calcium'], severity: 'moderate',
        desc: 'Calcium can decrease levothyroxine absorption. Take levothyroxine at least 4 hours apart from calcium supplements.'
    },
    {
        drugs: ['Metformin', 'Furosemide'], severity: 'low',
        desc: 'Furosemide may increase metformin plasma levels. Monitor renal function during combined use.'
    },
    {
        drugs: ['Aspirin', 'Methotrexate'], severity: 'high',
        desc: 'Aspirin reduces methotrexate clearance leading to toxicity including bone marrow suppression.'
    },
    {
        drugs: ['Fluoxetine', 'Tramadol'], severity: 'high',
        desc: 'High risk of serotonin syndrome. Both increase serotonergic activity. Avoid combination.'
    },
    {
        drugs: ['Ramipril', 'Spironolactone'], severity: 'moderate',
        desc: 'Combined use increases risk of hyperkalemia (high potassium). Monitor serum potassium levels.'
    },
    {
        drugs: ['Amoxicillin', 'Warfarin'], severity: 'moderate',
        desc: 'Antibiotics can alter gut flora reducing Vitamin K synthesis, potentially enhancing warfarin\'s effect and increasing bleeding risk.'
    },
    {
        drugs: ['Diazepam', 'Alcohol'], severity: 'high',
        desc: 'Both are CNS depressants. Combination can cause excessive sedation, respiratory depression, and death.'
    },
    {
        drugs: ['Ibuprofen', 'Lisinopril'], severity: 'moderate',
        desc: 'NSAIDs can reduce the antihypertensive effect of ACE inhibitors and cause acute kidney injury.'
    },
    {
        drugs: ['Codeine', 'Diazepam'], severity: 'high',
        desc: 'Both depress the CNS. Combined use drastically increases risk of respiratory depression.'
    },
];

const PRESCRIPTION_DB = {
    'metformin': { salt: 'Metformin Hydrochloride', use: 'Type 2 Diabetes Management', desc: 'Helps control blood sugar levels by reducing glucose production in the liver and improving insulin sensitivity.' },
    'atorvastatin': { salt: 'Atorvastatin Calcium', use: 'Cholesterol Management', desc: 'Reduces "bad" LDL cholesterol and triglycerides, and slightly increases "good" HDL cholesterol. Used for cardiovascular risk reduction.' },
    'ramipril': { salt: 'Ramipril', use: 'Hypertension / Heart Failure', desc: 'ACE inhibitor that relaxes blood vessels, lowers blood pressure, and reduces the workload on the heart.' },
    'amlodipine': { salt: 'Amlodipine Besylate', use: 'Hypertension / Angina', desc: 'Calcium channel blocker that relaxes blood vessels, allowing the heart to pump blood more easily and reducing chest pain.' },
    'omeprazole': { salt: 'Omeprazole Magnesium', use: 'Acid Reflux / GERD / Ulcers', desc: 'Proton pump inhibitor that reduces stomach acid production. Used to treat heartburn, GERD, and gastric ulcers.' },
    'pantoprazole': { salt: 'Pantoprazole Sodium', use: 'Acid Reflux / GERD', desc: 'Reduces the amount of acid your stomach makes. Used to treat conditions like GERD and erosive esophagitis.' },
    'aspirin': { salt: 'Acetylsalicylic Acid', use: 'Pain Relief / Blood Thinner / Anti-inflammatory', desc: 'Used for pain, fever, and inflammation. Low-dose aspirin is widely used as a blood thinner to prevent heart attacks and strokes.' },
    'paracetamol': { salt: 'Acetaminophen / Paracetamol', use: 'Pain Relief / Fever', desc: 'A common over-the-counter analgesic and antipyretic. Used to relieve mild to moderate pain and reduce fever.' },
    'ibuprofen': { salt: 'Ibuprofen', use: 'Pain Relief / Anti-inflammatory / Fever', desc: 'NSAID used to reduce pain, fever, and inflammation. Commonly used for headaches, muscle aches, arthritis, and menstrual cramps.' },
    'sertraline': { salt: 'Sertraline Hydrochloride', use: 'Depression / Anxiety Disorders', desc: 'SSRI antidepressant used to treat depression, panic disorder, OCD, PTSD, and social anxiety.' },
    'levothyroxine': { salt: 'Levothyroxine Sodium (T4)', use: 'Hypothyroidism', desc: 'Synthetic thyroid hormone that replaces or supplements the natural thyroid hormone. Used when the thyroid gland does not produce enough hormone.' },
    'warfarin': { salt: 'Warfarin Sodium', use: 'Blood Clot Prevention', desc: 'Anticoagulant (blood thinner) used to prevent and treat blood clots, including DVT, pulmonary embolism, and stroke prevention in atrial fibrillation.' },
    'ciprofloxacin': { salt: 'Ciprofloxacin Hydrochloride', use: 'Bacterial Infections (Antibiotic)', desc: 'Broad-spectrum antibiotic used to treat various bacterial infections including urinary tract infections, respiratory infections, and skin infections.' },
    'amoxicillin': { salt: 'Amoxicillin Trihydrate', use: 'Bacterial Infections (Antibiotic)', desc: 'Penicillin-type antibiotic used to treat bacterial infections like ear infections, pneumonia, and strep throat.' },
    'lisinopril': { salt: 'Lisinopril', use: 'Hypertension / Heart Failure', desc: 'ACE inhibitor used to treat high blood pressure and heart failure. Also used to improve survival after a heart attack.' },
    'metoprolol': { salt: 'Metoprolol Succinate / Tartrate', use: 'Hypertension / Heart Conditions', desc: 'Beta-blocker used to treat high blood pressure, angina, and heart failure. Slows heart rate and reduces the heart\'s workload.' },
    'furosemide': { salt: 'Furosemide', use: 'Fluid Retention / Hypertension', desc: 'Loop diuretic ("water pill") that helps the kidneys eliminate excess salt and water. Used for edema in heart failure and hypertension.' },
    'prednisolone': { salt: 'Prednisolone', use: 'Inflammation / Autoimmune Conditions', desc: 'Corticosteroid used to reduce inflammation and suppress the immune system in conditions like asthma, arthritis, and allergic reactions.' },
};

const SYMPTOM_DB = {
    headache: {
        factors: ['Tension and stress', 'Dehydration', 'Eye strain from screens', 'Sinusitis or nasal congestion', 'Caffeine withdrawal', 'High blood pressure'],
        remedies: ['Drink 2–3 glasses of water immediately', 'Apply a cold or warm compress to forehead/neck', 'Rest in a quiet, dark room', 'Gentle scalp massage'],
        yoga: ['Child\'s Pose (Balasana) — relieves tension', 'Cat-Cow stretch — eases neck stiffness', 'Seated Forward Bend — calms nervous system', 'Alternate nostril breathing (Nadi Shodhana)'],
        diet: ['Stay well hydrated throughout the day', 'Limit caffeine and alcohol', 'Eat regular meals — avoid skipping', 'Include magnesium-rich foods (nuts, seeds, leafy greens)'],
        warnings: ['Sudden, severe "thunderclap" headache', 'Headache with fever, stiff neck, confusion', 'Headache after a head injury', 'Vision changes or weakness accompanying headache']
    },
    fever: {
        factors: ['Viral or bacterial infection', 'Inflammatory conditions', 'Heat exhaustion', 'Reaction to medication or vaccination'],
        remedies: ['Rest and increase fluid intake (water, ORS, coconut water)', 'Light, cool clothing and a well-ventilated room', 'Lukewarm sponge bath to help lower temperature', 'Monitor temperature every few hours'],
        yoga: ['Deep diaphragmatic breathing to support immune system', 'Shavasana (Corpse Pose) — complete rest and recovery', 'Avoid vigorous yoga practice while febrile'],
        diet: ['Light, easily digestible foods (khichdi, soups, broths)', 'Avoid heavy, oily, or spicy food', 'Vitamin C-rich foods (citrus, amla) to support immunity', 'Warm ginger-honey-lemon water'],
        warnings: ['Temperature above 103°F (39.4°C) in adults', 'Fever lasting more than 3 days without improvement', 'Fever with skin rash, difficulty breathing, or stiff neck', 'Fever in infants under 3 months (seek immediate care)']
    },
    'chest pain': {
        factors: ['Muscle strain or costochondritis', 'GERD / Acid reflux', 'Anxiety or panic attack', 'Cardiac causes (angina, heart attack)', 'Pulmonary embolism', 'Pericarditis'],
        remedies: ['Stop any physical activity immediately and rest', 'If anxiety-related: slow, deep belly breathing', 'Antacids may help if pain is burning/related to meals', 'Do not self-medicate — seek evaluation'],
        yoga: ['Avoid intense yoga if chest pain is active', 'Gentle pranayama ONLY if anxiety-related: 4-7-8 breathing', 'Sukhasana with slow breathing for panic-related discomfort'],
        diet: ['Avoid large, heavy meals', 'Limit caffeine, alcohol, spicy foods if GERD-related', 'Small, frequent meals', 'Eat slowly and avoid lying down immediately after eating'],
        warnings: ['Chest pain with shortness of breath — call emergency services', 'Pain radiating to left arm, jaw, or back', 'Sweating, nausea, and dizziness with chest pain', 'Any chest pain that is severe or lasts more than a few minutes']
    },
    nausea: {
        factors: ['Gastroenteritis (stomach bug)', 'Motion sickness', 'Medication side effects', 'Pregnancy (morning sickness)', 'Food poisoning', 'Anxiety or stress', 'Inner ear issues'],
        remedies: ['Sip small amounts of clear fluids frequently', 'Ginger tea or ginger candies — natural anti-nausea', 'Rest in a cool, well-ventilated area', 'Avoid strong smells', 'BRAT diet: Banana, Rice, Applesauce, Toast'],
        yoga: ['Vajrasana (Thunderbolt Pose) after meals — aids digestion', 'Gentle Pranayama: slow, deep breaths', 'Avoid forward bends or inversions when nauseous'],
        diet: ['Eat small, bland, low-fat meals', 'Avoid dairy, greasy, fried, or spicy foods', 'Cold foods often more tolerable than hot when nauseous', 'Stay hydrated — ORS if vomiting has occurred'],
        warnings: ['Nausea with severe abdominal pain', 'Nausea with blood in vomit', 'Persistent vomiting leading to inability to keep fluids down', 'Nausea with chest pain or difficulty breathing']
    },
    dizziness: {
        factors: ['Dehydration or low blood pressure', 'Inner ear disturbance (BPPV, labyrinthitis)', 'Anaemia or low blood sugar', 'Anxiety or hyperventilation', 'Medication side effects', 'Standing up too quickly (orthostatic hypotension)'],
        remedies: ['Sit or lie down immediately when dizzy — avoid falls', 'Drink water if dehydration is suspected', 'Eat something if blood sugar may be low', 'Move slowly when changing positions'],
        yoga: ['Balasana (Child\'s Pose) — grounding, reduces dizziness', 'Shanmukhi Mudra — calms vestibular system', 'Avoid inversions (headstand, shoulder stand) when dizzy'],
        diet: ['Avoid skipping meals; maintain stable blood sugar', 'Stay well hydrated', 'Limit alcohol and caffeine', 'Increase sodium mildly if low blood pressure is the cause (doctor\'s advice)'],
        warnings: ['Sudden, severe dizziness with no clear cause', 'Dizziness with slurred speech or facial drooping (stroke sign)', 'Dizziness after a head injury', 'Fainting or loss of consciousness']
    },
    'shortness of breath': {
        factors: ['Asthma or COPD exacerbation', 'Anxiety or panic attack', 'Physical deconditioning', 'Anaemia', 'Heart conditions', 'Respiratory infections (pneumonia)', 'Pulmonary embolism'],
        remedies: ['Sit upright or lean forward slightly — eases breathing', 'Pursed-lip breathing: inhale through nose, exhale slowly through pursed lips', 'Use prescribed inhaler if asthmatic', 'Calm environment if anxiety-related'],
        yoga: ['Pranayama: Anulom Vilom (Alternate Nostril Breathing)', 'Bhramari (Humming Bee Breath) — calms respiratory system', 'Avoid vigorous yoga during active breathlessness'],
        diet: ['Maintain healthy weight to reduce strain on lungs', 'Avoid exposure to smoke, dust, allergens', 'Anti-inflammatory diet: turmeric, ginger, omega-3', 'Stay hydrated to keep airways moist'],
        warnings: ['Sudden, severe shortness of breath — call emergency', 'Difficulty breathing at rest or with minimal activity', 'Breathing difficulty with chest pain or bluish lips/fingertips', 'Shortness of breath that wakes you from sleep']
    },
    fatigue: {
        factors: ['Poor sleep quality or insufficient sleep', 'Anaemia (low haemoglobin)', 'Hypothyroidism', 'Nutritional deficiencies (B12, Vitamin D, Iron)', 'Depression or anxiety', 'Chronic infection or illness', 'Dehydration', 'Overexertion'],
        remedies: ['Prioritize 7–8 hours of quality sleep', 'Take short breaks every 90 minutes during work', 'Avoid screens 1 hour before bed', 'Stay hydrated — even mild dehydration causes fatigue'],
        yoga: ['Yoga Nidra (Yogic Sleep) — deeply restorative', 'Viparita Karani (Legs-up-the-wall) — restores energy', 'Surya Namaskar (Sun Salutation) — gentle morning energizer', 'Alternate nostril breathing — balances energy levels'],
        diet: ['Iron-rich foods: spinach, lentils, pomegranate, meat', 'B12: eggs, fish, dairy, or supplements', 'Vitamin D: sunlight exposure 15–20 mins daily', 'Complex carbohydrates for sustained energy: oats, whole grains'],
        warnings: ['Extreme, unexplained fatigue lasting over 2 weeks', 'Fatigue with unexplained weight loss or night sweats', 'Fatigue with jaundice or swelling', 'Fatigue accompanied by shortness of breath or chest pain']
    },
    'stomach pain': {
        factors: ['Gastritis or acid reflux', 'Irritable Bowel Syndrome (IBS)', 'Gas and bloating', 'Constipation', 'Food intolerance or sensitivity', 'Menstrual cramps', 'Appendicitis (right lower pain)'],
        remedies: ['Apply a warm compress or heating pad to abdomen', 'Peppermint tea — soothes gut spasms', 'Ginger tea — reduces inflammation and nausea', 'Walk gently — helps move trapped gas'],
        yoga: ['Pawanmuktasana (Wind-Relieving Pose) — excellent for gas', 'Vajrasana after meals — improves digestion', 'Child\'s Pose — relieves abdominal tension', 'Supine Spinal Twist — gentle massage for intestines'],
        diet: ['Avoid trigger foods: spicy, oily, raw foods during a flare', 'Eat smaller, more frequent meals', 'Include probiotics: yogurt, fermented foods', 'Increase soluble fiber: oats, banana, psyllium husk'],
        warnings: ['Severe or sudden abdominal pain', 'Pain concentrated in lower right abdomen (possible appendicitis)', 'Abdominal pain with fever and vomiting', 'Blood in stool or black/tarry stools']
    }
};

/* ═══════════════════════════════════════════════════
   MODULE 1: MEDICINE INTERACTION CHECKER
   ═══════════════════════════════════════════════════ */

let medicines = [];

window.addSuggestion = function (name) { addMedicineTag(name); };

function addMedicineTag(name) {
    const clean = name.trim();
    if (!clean || medicines.map(m => m.toLowerCase()).includes(clean.toLowerCase())) return;
    medicines.push(clean);
    renderTags();
}

function renderTags() {
    const wrapper = document.getElementById('medicineTags');
    const input = document.getElementById('medicineInput');
    wrapper.innerHTML = '';
    medicines.forEach((m, i) => {
        const tag = document.createElement('span');
        tag.className = 'medicine-tag';
        tag.innerHTML = `${m}<button class="remove-tag" onclick="removeTag(${i})">✕</button>`;
        wrapper.appendChild(tag);
    });
    wrapper.appendChild(input);
    input.focus();
}

window.removeTag = function (i) {
    medicines.splice(i, 1);
    renderTags();
};

document.getElementById('medicineInput').addEventListener('keydown', e => {
    const val = e.target.value.trim();
    if ((e.key === 'Enter' || e.key === ',') && val) {
        e.preventDefault();
        const matched = fuzzyMatch(val, DRUG_LIST);
        addMedicineTag(matched || val);
        e.target.value = '';
        closeSuggestions();
    }
    if (e.key === 'Backspace' && !e.target.value && medicines.length) {
        removeTag(medicines.length - 1);
    }
});

document.getElementById('medicineInput').addEventListener('input', e => {
    const val = e.target.value.trim();
    if (val.length >= 2) showSuggestions(val);
    else closeSuggestions();
});

function fuzzyMatch(query, list) {
    const q = query.toLowerCase();
    return list.find(d => d.toLowerCase().startsWith(q)) ||
        list.find(d => d.toLowerCase().includes(q)) || null;
}

function showSuggestions(query) {
    const q = query.toLowerCase();
    const matches = DRUG_LIST.filter(d =>
        d.toLowerCase().includes(q) && !medicines.map(m => m.toLowerCase()).includes(d.toLowerCase())
    ).slice(0, 6);
    const dd = document.getElementById('suggestionsDropdown');
    if (!matches.length) { closeSuggestions(); return; }
    dd.innerHTML = matches.map(m => {
        const idx = m.toLowerCase().indexOf(q);
        const hl = m.slice(0, idx) + `<span class="suggestion-match">${m.slice(idx, idx + q.length)}</span>` + m.slice(idx + q.length);
        return `<div class="suggestion-item" onclick="pickSuggestion('${m}')">${hl}</div>`;
    }).join('');
    dd.classList.add('open');
}

function closeSuggestions() {
    document.getElementById('suggestionsDropdown').classList.remove('open');
}

window.pickSuggestion = function (name) {
    addMedicineTag(name);
    document.getElementById('medicineInput').value = '';
    closeSuggestions();
};

window.checkInteractions = function () {
    const input = document.getElementById('medicineInput').value.trim();
    if (input) addMedicineTag(input);
    if (medicines.length < 2) {
        showResult('interactionResult', `<div class="result-card warning">
      <div class="result-header">
        <span class="result-badge badge-warning">⚠ Notice</span>
        <span class="result-title">Please enter at least 2 medicines</span>
      </div>
      <p class="result-text">Add two or more medicines to check for known drug–drug interactions.</p>
    </div>`);
        return;
    }
    showLoading('interactionResult', 'Analysing drug interactions…');
    setTimeout(() => {
        const found = [];
        for (let i = 0; i < medicines.length; i++) {
            for (let j = i + 1; j < medicines.length; j++) {
                const a = medicines[i].toLowerCase(), b = medicines[j].toLowerCase();
                const hit = INTERACTIONS_DB.find(x =>
                    (x.drugs[0].toLowerCase() === a && x.drugs[1].toLowerCase() === b) ||
                    (x.drugs[0].toLowerCase() === b && x.drugs[1].toLowerCase() === a) ||
                    (x.drugs[0].toLowerCase() === a || x.drugs[1].toLowerCase() === a) &&
                    (x.drugs[0].toLowerCase() === b || x.drugs[1].toLowerCase() === b)
                );
                if (hit) found.push({ pair: [medicines[i], medicines[j]], ...hit });
            }
        }
        if (!found.length) {
            showResult('interactionResult', `<div class="result-card safe">
        <div class="result-header">
          <span class="result-badge badge-safe">✓ Safe</span>
          <span class="result-title">No Known Interactions Detected</span>
        </div>
        <p class="result-text">No clinically documented interactions were found between the medicines you entered. However, always consult your doctor or pharmacist before combining medications.</p>
        <div class="warn-box blue" style="margin-top:16px;">ℹ️ <span>This check covers common known interactions. Always verify with a licensed pharmacist.</span></div>
      </div>`);
        } else {
            const severity = found.some(f => f.severity === 'high') ? 'danger' :
                found.some(f => f.severity === 'moderate') ? 'warning' : 'info';
            const badge = severity === 'danger' ? 'badge-danger' : severity === 'warning' ? 'badge-warning' : 'badge-info';
            const title = severity === 'danger' ? '⚠ Major Interactions Found' : severity === 'warning' ? '⚠ Moderate Interactions Found' : 'ℹ Minor Interactions Found';
            const items = found.map(f => `
        <div class="interaction-item severity-${f.severity}">
          <div class="interaction-label">
            <span class="interaction-drugs">💊 ${f.pair[0]} ↔ ${f.pair[1]}</span>
            <span class="interaction-severity sev-${f.severity}">${f.severity.toUpperCase()}</span>
          </div>
          <p class="interaction-desc">${f.desc}</p>
        </div>`).join('');
            const warn = severity === 'danger'
                ? `<div class="warn-box red">🚨 <span><strong>Consult your doctor immediately</strong> before taking these medicines together. High-severity interactions can be life-threatening.</span></div>`
                : `<div class="warn-box yellow">⚠️ <span>Please consult your doctor or pharmacist about these interactions before continuing your medication.</span></div>`;
            showResult('interactionResult', `<div class="result-card ${severity}">
        <div class="result-header">
          <span class="result-badge ${badge}">${title}</span>
        </div>
        <div class="result-section">
          <div class="result-section-title">Detected Interactions (${found.length})</div>
          ${items}
        </div>
        ${warn}
        <div class="warn-box blue" style="margin-top:12px;">📋 <span>This is educational information only. Never stop or change medications without professional guidance.</span></div>
      </div>`);
        }
    }, 900);
};

/* ═══════════════════════════════════════════════════
   MODULE 2: PRESCRIPTION ANALYZER
   ═══════════════════════════════════════════════════ */

window.analyzePrescription = function () {
    const text = document.getElementById('prescriptionInput').value.trim();
    if (!text) { alert('Please enter prescription details.'); return; }
    showLoading('prescriptionResult', 'Extracting medicines from prescription…');
    setTimeout(() => {
        const lines = text.split(/\n|;/).map(l => l.trim()).filter(Boolean);
        const extracted = [];
        lines.forEach(line => {
            DRUG_LIST.forEach(drug => {
                if (line.toLowerCase().includes(drug.toLowerCase())) {
                    const info = PRESCRIPTION_DB[drug.toLowerCase()];
                    const dosageMatch = line.match(/(\d+\s*mg|\d+\s*mcg|\d+\s*ml|\d+\s*iu)/i);
                    const freqMatch = line.match(/(once|twice|three times|daily|weekly|after food|before food|at night|morning|%\d+)/i);
                    if (!extracted.find(e => e.drug === drug)) {
                        extracted.push({
                            drug, line,
                            dosage: dosageMatch ? dosageMatch[0] : 'Not specified',
                            frequency: freqMatch ? freqMatch[0] : 'As directed',
                            info: info || { salt: drug, use: 'General Medicine', desc: 'Please consult your pharmacist for detailed information about this medicine.' }
                        });
                    }
                }
            });
        });
        if (!extracted.length) {
            showResult('prescriptionResult', `<div class="result-card warning">
        <div class="result-header"><span class="result-badge badge-warning">⚠ Not Detected</span><span class="result-title">No Recognized Medicines Found</span></div>
        <p class="result-text">No medicines from our database were recognized in the text. Please check the spelling or try entering medicine names line by line.</p>
      </div>`);
            return;
        }
        const jsonObj = {};
        extracted.forEach(e => { jsonObj[e.drug] = { active_salt: e.info.salt, dosage: e.dosage, frequency: e.frequency, primary_use: e.info.use }; });
        const jsonStr = syntaxHighlightJSON(jsonObj);
        const cards = extracted.map(e => `
      <div class="drug-card">
        <div class="drug-name-row">
          <span class="drug-name">💊 ${e.drug}</span>
          ${e.dosage !== 'Not specified' ? `<span class="drug-dosage">${e.dosage}</span>` : ''}
        </div>
        <div class="drug-salt">Active Ingredient: ${e.info.salt}</div>
        <div class="drug-use" style="margin-bottom:4px;font-size:0.78rem;color:var(--accent-purple);font-weight:600;">${e.info.use}</div>
        <div class="drug-use">${e.info.desc}</div>
      </div>`).join('');
        showResult('prescriptionResult', `<div class="result-card purple">
      <div class="result-header">
        <span class="result-badge badge-purple">✓ Analyzed</span>
        <span class="result-title">${extracted.length} Medicine${extracted.length > 1 ? 's' : ''} Identified</span>
      </div>
      <div class="result-section">
        <div class="result-section-title"><span class="section-icon">💊</span> Medicine Details</div>
        ${cards}
      </div>
      <div class="result-section">
        <div class="result-section-title"><span class="section-icon">{ }</span> Structured JSON Output</div>
        <div class="json-output">${jsonStr}</div>
      </div>
      <div class="warn-box blue" style="margin-top:16px;">📋 <span>Always follow your doctor's instructions and ask your pharmacist if you have questions about any medicine.</span></div>
    </div>`);
    }, 800);
};

function syntaxHighlightJSON(obj) {
    let str = JSON.stringify(obj, null, 2);
    return str
        .replace(/"([^"]+)":/g, `<span class="json-key">"$1"</span>:`)
        .replace(/: "([^"]+)"/g, `: <span class="json-string">"$1"</span>`)
        .replace(/: (\d+)/g, `: <span class="json-number">$1</span>`)
        .replace(/: (true|false|null)/g, `: <span class="json-bool">$1</span>`);
}

/* ═══════════════════════════════════════════════════
   MODULE 3: SYMPTOM SOLVER
   ═══════════════════════════════════════════════════ */

window.appendSymptom = function (s) {
    const ta = document.getElementById('symptomInput');
    ta.value = ta.value ? ta.value + ', ' + s : s;
    ta.focus();
};

window.solveSymptoms = function () {
    const text = document.getElementById('symptomInput').value.trim();
    if (!text) { alert('Please describe your symptoms.'); return; }
    showLoading('symptomResult', 'Analysing symptoms and preparing guidance…');
    setTimeout(() => {
        const lower = text.toLowerCase();
        let matched = null;
        const priority = ['chest pain', 'shortness of breath', 'chest', 'breath', 'headache', 'fever', 'nausea', 'dizziness', 'fatigue', 'stomach pain', 'stomach'];
        for (const key of priority) {
            if (lower.includes(key)) {
                matched = key === 'chest' ? 'chest pain' : key === 'breath' ? 'shortness of breath' : key === 'stomach' ? 'stomach pain' : key;
                if (SYMPTOM_DB[matched]) break;
            }
        }
        if (!matched || !SYMPTOM_DB[matched]) {
            matched = Object.keys(SYMPTOM_DB).find(k => lower.includes(k));
        }
        const data = matched ? SYMPTOM_DB[matched] : null;
        const displayName = matched ? matched.split(' ').map(w => w[0].toUpperCase() + w.slice(1)).join(' ') : 'Your Reported Symptoms';
        const factors = data?.factors || ['Stress or lifestyle factors', 'Dietary habits', 'Sleep disruption', 'Underlying health conditions'];
        const remedies = data?.remedies || ['Rest adequately', 'Stay hydrated', 'Monitor your symptoms', 'Consult a healthcare provider if symptoms persist'];
        const yoga = data?.yoga || ['Deep breathing (Pranayama) — 5 minutes daily', 'Shavasana — complete relaxation', 'Gentle stretching based on your energy level'];
        const diet = data?.diet || ['Eat balanced meals', 'Stay well hydrated', 'Avoid processed and junk food', 'Include fruits and vegetables'];
        const warnings = data?.warnings || ['Symptoms worsening rapidly', 'Severe or unbearable pain', 'Accompanying chest pain or difficulty breathing', 'Symptoms persisting beyond 3 days'];
        const isHighRisk = lower.includes('chest pain') || lower.includes('breath');
        const listItems = arr => arr.map(i => `<li>${i}</li>`).join('');
        showResult('symptomResult', `<div class="result-card info">
      <div class="result-header">
        <span class="result-badge badge-info">📋 Guidance</span>
        <span class="result-title">Educational Guidance: ${displayName}</span>
      </div>
      <div class="warn-box yellow" style="margin-bottom:20px;">⚕️ <span>This is general educational information only and is <strong>not a diagnosis</strong>. Please consult a doctor for proper evaluation.</span></div>
      ${isHighRisk ? `<div class="warn-box red" style="margin-bottom:20px;">🚨 <span><strong>Symptoms like chest pain or shortness of breath may require immediate medical attention.</strong> Do not delay seeking care.</span></div>` : ''}
      <div class="result-section">
        <div class="result-section-title"><span class="section-icon">🔍</span> Possible Contributing Factors</div>
        <ul class="result-list">${listItems(factors)}</ul>
      </div>
      <div class="result-section">
        <div class="result-section-title"><span class="section-icon">🏠</span> Home Remedies & Lifestyle Tips</div>
        <ul class="result-list">${listItems(remedies)}</ul>
      </div>
      <div class="result-section">
        <div class="result-section-title"><span class="section-icon">🧘</span> Breathing Exercises & Yoga</div>
        <ul class="result-list">${listItems(yoga)}</ul>
      </div>
      <div class="result-section">
        <div class="result-section-title"><span class="section-icon">🥗</span> Dietary Suggestions</div>
        <ul class="result-list">${listItems(diet)}</ul>
      </div>
      <div class="result-section">
        <div class="result-section-title"><span class="section-icon">⚠</span> Warning Signs — Seek Medical Help If You Notice:</div>
        <ul class="result-list" style="color:var(--accent-red);">${warnings.map(w => `<li style="color:#ff8fa3">${w}</li>`).join('')}</ul>
      </div>
    </div>`);
    }, 900);
};

/* ═══════════════════════════════════════════════════
   MODULE 4: SIDE-EFFECT MONITOR
   ═══════════════════════════════════════════════════ */

window.analyzeSideEffects = function () {
    const age = document.getElementById('seAge').value;
    const gender = document.getElementById('seGender').value;
    const medicine = document.getElementById('seMedicine').value.trim();
    const dosage = document.getElementById('seDosage').value.trim();
    const experience = document.getElementById('seExperience').value.trim();
    if (!medicine || !experience) { alert('Please fill in at least the medicine name and your experience.'); return; }
    showLoading('sideEffectResult', 'Analysing your medication experience…');
    setTimeout(() => {
        const lower = experience.toLowerCase();
        const symptoms = [];
        const matches = {
            'nausea or stomach upset': ['nausea', 'vomit', 'stomach', 'queasy', 'sick'],
            'drowsiness or sedation': ['drowsy', 'sleepy', 'tired', 'fatigue', 'sedated', 'groggy'],
            'dizziness or lightheadedness': ['dizzy', 'lightheaded', 'spinning', 'faint'],
            'headache': ['headache', 'head pain', 'migraine'],
            'skin reactions': ['rash', 'itch', 'hives', 'redness', 'allergy'],
            'dry mouth': ['dry mouth', 'thirst'],
            'constipation': ['constipation', 'bloating'],
            'palpitations': ['heart racing', 'palpitation', 'fast heart', 'irregular'],
            'shortness of breath': ['breath', 'breathing', 'wheezing'],
            'elevated blood pressure': ['blood pressure', 'hypertension']
        };
        Object.entries(matches).forEach(([symptom, keywords]) => {
            if (keywords.some(k => lower.includes(k))) symptoms.push(symptom);
        });
        const ibuprofen = medicine.toLowerCase().includes('ibuprofen');
        const paracetamol = medicine.toLowerCase().includes('paracetamol') || medicine.toLowerCase().includes('acetaminophen');
        let specific = '';
        if (ibuprofen) specific = 'Ibuprofen (an NSAID) commonly causes gastrointestinal effects including nausea, stomach pain, and heartburn, especially when taken without food. It can also sometimes cause dizziness.';
        else if (paracetamol) specific = 'Paracetamol is generally well tolerated. Rarely, it can cause mild nausea or allergic reactions. Exceeding the recommended dose is associated with serious liver effects.';
        const precaution = symptoms.includes('shortness of breath') || symptoms.includes('skin reactions')
            ? 'If you experience difficulty breathing or a skin rash after taking this medicine, stop the dose and seek immediate medical attention — these could indicate an allergic reaction.'
            : symptoms.length
                ? `Consider taking ${medicine} with food to reduce stomach upset. If these effects persist for more than 2 days, consult your doctor or pharmacist.`
                : 'Continue monitoring your response to the medication. Keep your doctor informed at your next visit.';
        showResult('sideEffectResult', `<div class="result-card warning">
      <div class="result-header">
        <span class="result-badge badge-warning">📊 Analysis</span>
        <span class="result-title">Side-Effect Profile: ${medicine}</span>
      </div>
      <div class="result-section">
        <div class="result-section-title"><span class="section-icon">👤</span> Logged Profile</div>
        <p class="result-text">${age ? `Age: <strong>${age}</strong> | ` : ''}${gender ? `Gender: <strong>${gender}</strong> | ` : ''}Dosage: <strong>${dosage || 'As described'}</strong></p>
      </div>
      ${symptoms.length ? `<div class="result-section">
        <div class="result-section-title"><span class="section-icon">🔍</span> Possible Contributing Factors Detected</div>
        <ul class="result-list">${symptoms.map(s => `<li>${s}</li>`).join('')}</ul>
      </div>` : ''}
      ${specific ? `<div class="result-section">
        <div class="result-section-title"><span class="section-icon">💊</span> About ${medicine}</div>
        <p class="result-text">${specific}</p>
      </div>` : ''}
      <div class="result-section">
        <div class="result-section-title"><span class="section-icon">⚠</span> Key Precaution</div>
        <div class="warn-box ${symptoms.some(s => s.includes('breath') || s.includes('skin')) ? 'red' : 'yellow'}">${precaution}</div>
      </div>
      <div class="warn-box blue" style="margin-top:12px;">📋 <span>This analysis is for educational awareness only. Always report medication experiences to your prescribing doctor.</span></div>
    </div>`);
    }, 850);
};

/* ═══════════════════════════════════════════════════
   MODULE 5: EMERGENCY RISK PREDICTOR
   ═══════════════════════════════════════════════════ */

const HIGH_RISK = ['chest pain', 'heart attack', 'difficulty breathing', 'shortness of breath', 'unconscious', 'fainted', 'stroke', 'paralysis', 'severe bleeding', 'coughing blood', 'vomiting blood', 'crushing', 'pressure in chest', 'left arm pain', 'jaw pain', 'sudden vision', 'slurred speech', 'severe headache', 'stiff neck', 'high fever', 'seizure', 'convulsion', 'overdose'];
const MEDIUM_RISK = ['moderate pain', 'persistent fever', 'vomiting', 'dizziness', 'palpitation', 'fast heart', 'irregular heartbeat', 'severe abdominal', 'appendix', 'swelling', 'limb pain', 'rash', 'allergic', 'difficulty swallowing'];

window.assessEmergencyRisk = function () {
    const symptoms = document.getElementById('erSymptoms').value.trim();
    const age = parseInt(document.getElementById('erAge').value) || null;
    const conditions = document.getElementById('erConditions').value.trim();
    if (!symptoms) { alert('Please describe your symptoms.'); return; }
    showLoading('emergencyResult', 'Assessing risk level…');
    setTimeout(() => {
        const lower = symptoms.toLowerCase();
        let score = 'LOW', scoreNum = 20;
        const triggers = [];
        HIGH_RISK.forEach(r => { if (lower.includes(r)) { triggers.push(r); scoreNum = Math.max(scoreNum, 85); } });
        MEDIUM_RISK.forEach(r => { if (lower.includes(r)) { triggers.push(r); scoreNum = Math.max(scoreNum, 55); } });
        if (age && age > 65) scoreNum = Math.min(scoreNum + 10, 95);
        if (conditions && (conditions.toLowerCase().includes('diabetes') || conditions.toLowerCase().includes('heart') || conditions.toLowerCase().includes('hypertension'))) scoreNum = Math.min(scoreNum + 8, 95);
        if (scoreNum >= 75) score = 'HIGH';
        else if (scoreNum >= 45) score = 'MEDIUM';
        const colorClass = score === 'HIGH' ? 'danger' : score === 'MEDIUM' ? 'warning' : 'safe';
        const badgeClass = score === 'HIGH' ? 'badge-danger' : score === 'MEDIUM' ? 'badge-warning' : 'badge-safe';
        const nextSteps = score === 'HIGH'
            ? ['🚨 <strong>Call 112 or 911 immediately or go to the nearest Emergency Room</strong>', 'Do not drive yourself — call an ambulance', 'Stay calm and remain seated or lying down', 'Loosen tight clothing and keep airways clear', 'Call someone to stay with you until help arrives', 'If heart attack is suspected and patient is not allergic: aspirin may be advised by emergency dispatcher']
            : score === 'MEDIUM'
                ? ['📞 Call your doctor or visit an urgent care clinic today', 'Avoid strenuous activity or driving if experiencing dizziness', 'Monitor symptoms every 30 minutes and note any worsening', 'If symptoms suddenly worsen, escalate to Emergency Room immediately', 'Ensure someone is with you or reachable']
                : ['🏠 Monitor symptoms at home and rest', 'Stay hydrated and avoid overexertion', 'Consult your family doctor within 24–48 hours if not improving', 'Track symptom severity and duration', 'Consider teleconsultation if you prefer professional guidance from home'];
        const explanations = score === 'HIGH'
            ? 'The symptoms you have described are consistent with potentially life-threatening conditions that require <strong>immediate emergency care</strong>. Do not wait to see if symptoms improve.'
            : score === 'MEDIUM'
                ? 'Your symptoms suggest a moderate health concern that warrants <strong>prompt medical evaluation today</strong>. While not immediately life-threatening, symptoms should be assessed by a healthcare professional.'
                : 'Based on the information provided, your symptoms appear to be at a <strong>lower urgency level</strong>. Rest, monitor your condition, and contact a doctor if symptoms change or worsen.';
        showResult('emergencyResult', `<div class="result-card ${colorClass}">
      <div class="result-header">
        <span class="result-badge ${badgeClass}">Risk Assessment</span>
        <span class="result-title">Emergency Risk Predictor Report</span>
      </div>
      <div class="risk-meter">
        <div class="risk-label">Assessed Risk Level</div>
        <div class="risk-score ${score.toLowerCase()}">${score}</div>
        <div class="risk-bar-track">
          <div class="risk-bar-fill ${score.toLowerCase()}"></div>
        </div>
      </div>
      <div class="result-section">
        <div class="result-section-title"><span class="section-icon">📋</span> Assessment Summary</div>
        <p class="result-text">${explanations}</p>
        ${triggers.length ? `<p class="result-text" style="margin-top:8px;">Key concern indicator(s): <strong style="color:var(--accent-red)">${[...new Set(triggers)].join(', ')}</strong></p>` : ''}
      </div>
      <div class="result-section">
        <div class="result-section-title"><span class="section-icon">✅</span> Recommended Next Steps</div>
        <ul class="result-list">${nextSteps.map(s => `<li>${s}</li>`).join('')}</ul>
      </div>
      <div class="warn-box blue" style="margin-top:8px;">⚕️ <span>This risk score is for educational awareness only and <strong>is not a medical diagnosis</strong>. When in doubt, always seek professional care.</span></div>
    </div>`);
    }, 1000);
};

/* ═══════════════════════════════════════════════════
   UTILITY FUNCTIONS
   ═══════════════════════════════════════════════════ */

function showLoading(targetId, msg) {
    document.getElementById(targetId).innerHTML = `
    <div class="loading-state">
      <div class="loading-dots"><span></span><span></span><span></span></div>
      <span>${msg}</span>
    </div>`;
}

function showResult(targetId, html) {
    document.getElementById(targetId).innerHTML = html;
    document.getElementById(targetId).scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

/* ── Intersection observer for subtle animations ── */
const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, { threshold: 0.1 });

document.querySelectorAll('.module-card, .tool-header').forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(20px)';
    el.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
    observer.observe(el);
});
