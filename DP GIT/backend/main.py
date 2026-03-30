import fastapi
import fastapi.middleware.cors
from pydantic import BaseModel
import random

app = fastapi.FastAPI()

app.add_middleware(
    fastapi.middleware.cors.CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Disease database with symptoms, descriptions, and precautions
DISEASE_DATABASE = {
    "Common Cold": {
        "symptoms": ["runny nose", "sneezing", "sore throat", "cough", "congestion", "mild fever", "fatigue", "headache"],
        "description": "A viral infection of the upper respiratory tract affecting the nose and throat.",
        "precautions": ["Rest and stay hydrated", "Use over-the-counter cold medications", "Gargle with salt water", "Use a humidifier", "Wash hands frequently"]
    },
    "Influenza (Flu)": {
        "symptoms": ["high fever", "chills", "muscle aches", "headache", "fatigue", "cough", "sore throat", "runny nose", "body aches"],
        "description": "A contagious respiratory illness caused by influenza viruses that infect the nose, throat, and lungs.",
        "precautions": ["Get plenty of rest", "Stay hydrated", "Take antiviral medications if prescribed", "Avoid contact with others", "Use fever reducers"]
    },
    "COVID-19": {
        "symptoms": ["fever", "dry cough", "fatigue", "loss of taste", "loss of smell", "shortness of breath", "body aches", "headache", "sore throat", "congestion"],
        "description": "A respiratory illness caused by the SARS-CoV-2 virus, ranging from mild to severe symptoms.",
        "precautions": ["Isolate from others", "Monitor oxygen levels", "Stay hydrated", "Rest", "Seek medical attention if breathing difficulty occurs"]
    },
    "Allergic Rhinitis": {
        "symptoms": ["sneezing", "runny nose", "itchy eyes", "watery eyes", "congestion", "postnasal drip", "itchy nose", "itchy throat"],
        "description": "An allergic response causing cold-like symptoms when exposed to allergens like pollen, dust, or pet dander.",
        "precautions": ["Avoid known allergens", "Use antihistamines", "Keep windows closed during high pollen", "Use air purifiers", "Wash bedding frequently"]
    },
    "Migraine": {
        "symptoms": ["severe headache", "nausea", "vomiting", "sensitivity to light", "sensitivity to sound", "visual disturbances", "throbbing pain", "dizziness"],
        "description": "A neurological condition characterized by intense, debilitating headaches often accompanied by sensory disturbances.",
        "precautions": ["Rest in a dark, quiet room", "Apply cold compresses", "Take prescribed medications", "Stay hydrated", "Identify and avoid triggers"]
    },
    "Tension Headache": {
        "symptoms": ["mild headache", "pressure around forehead", "tenderness in scalp", "neck pain", "shoulder pain", "dull ache"],
        "description": "The most common type of headache, often described as a constant ache or pressure around the head.",
        "precautions": ["Practice relaxation techniques", "Improve posture", "Take over-the-counter pain relievers", "Reduce stress", "Get regular sleep"]
    },
    "Gastroenteritis": {
        "symptoms": ["nausea", "vomiting", "diarrhea", "stomach cramps", "abdominal pain", "fever", "headache", "muscle aches", "dehydration"],
        "description": "Inflammation of the stomach and intestines, typically caused by a viral or bacterial infection.",
        "precautions": ["Stay hydrated with clear fluids", "Rest", "Eat bland foods gradually", "Avoid dairy and fatty foods", "Practice good hygiene"]
    },
    "Food Poisoning": {
        "symptoms": ["nausea", "vomiting", "diarrhea", "stomach cramps", "fever", "weakness", "loss of appetite", "abdominal pain"],
        "description": "An illness caused by consuming contaminated food or beverages containing bacteria, viruses, or parasites.",
        "precautions": ["Stay hydrated", "Rest", "Avoid solid foods until vomiting stops", "Seek medical attention if symptoms persist", "Avoid contaminated food sources"]
    },
    "Bronchitis": {
        "symptoms": ["persistent cough", "mucus production", "chest discomfort", "fatigue", "shortness of breath", "wheezing", "sore throat", "body aches"],
        "description": "Inflammation of the bronchial tubes that carry air to and from the lungs.",
        "precautions": ["Rest and stay hydrated", "Use a humidifier", "Avoid irritants and smoke", "Take cough suppressants if needed", "Consult doctor if symptoms worsen"]
    },
    "Pneumonia": {
        "symptoms": ["high fever", "cough", "chest pain", "difficulty breathing", "fatigue", "confusion", "sweating", "chills", "rapid heartbeat"],
        "description": "An infection that inflames the air sacs in one or both lungs, which may fill with fluid.",
        "precautions": ["Seek immediate medical attention", "Take prescribed antibiotics", "Rest completely", "Stay hydrated", "Monitor breathing"]
    },
    "Asthma": {
        "symptoms": ["wheezing", "shortness of breath", "chest tightness", "coughing", "difficulty breathing at night", "rapid breathing"],
        "description": "A chronic condition affecting the airways, causing inflammation and narrowing that makes breathing difficult.",
        "precautions": ["Use prescribed inhalers", "Avoid triggers", "Monitor peak flow", "Create an action plan with your doctor", "Keep rescue inhaler accessible"]
    },
    "Sinusitis": {
        "symptoms": ["facial pain", "nasal congestion", "runny nose", "headache", "cough", "fever", "bad breath", "tooth pain", "reduced smell"],
        "description": "Inflammation of the sinuses, usually caused by infection, leading to mucus buildup and pressure.",
        "precautions": ["Use saline nasal spray", "Apply warm compresses", "Stay hydrated", "Use decongestants", "Consult doctor if lasting more than 10 days"]
    },
    "Urinary Tract Infection": {
        "symptoms": ["burning urination", "frequent urination", "cloudy urine", "strong urine odor", "pelvic pain", "blood in urine", "urgency to urinate"],
        "description": "An infection in any part of the urinary system, most commonly affecting the bladder and urethra.",
        "precautions": ["Drink plenty of water", "Take prescribed antibiotics", "Urinate frequently", "Wipe front to back", "Avoid irritating products"]
    },
    "Hypertension": {
        "symptoms": ["headache", "shortness of breath", "nosebleeds", "dizziness", "chest pain", "visual changes", "blood in urine"],
        "description": "A chronic condition where blood pressure against artery walls is consistently too high.",
        "precautions": ["Monitor blood pressure regularly", "Reduce salt intake", "Exercise regularly", "Maintain healthy weight", "Take prescribed medications"]
    },
    "Diabetes Type 2": {
        "symptoms": ["increased thirst", "frequent urination", "fatigue", "blurred vision", "slow healing wounds", "numbness in hands or feet", "weight loss"],
        "description": "A chronic condition affecting how the body processes blood sugar (glucose).",
        "precautions": ["Monitor blood sugar levels", "Follow a healthy diet", "Exercise regularly", "Take prescribed medications", "Regular health checkups"]
    },
    "Anemia": {
        "symptoms": ["fatigue", "weakness", "pale skin", "shortness of breath", "dizziness", "cold hands and feet", "headache", "irregular heartbeat"],
        "description": "A condition where you lack enough healthy red blood cells to carry adequate oxygen to tissues.",
        "precautions": ["Eat iron-rich foods", "Take iron supplements if prescribed", "Include vitamin C to improve absorption", "Get regular blood tests", "Treat underlying causes"]
    },
    "Anxiety Disorder": {
        "symptoms": ["excessive worry", "restlessness", "fatigue", "difficulty concentrating", "irritability", "sleep problems", "muscle tension", "rapid heartbeat"],
        "description": "A mental health condition characterized by persistent, excessive worry about everyday situations.",
        "precautions": ["Practice relaxation techniques", "Exercise regularly", "Limit caffeine and alcohol", "Get adequate sleep", "Consider therapy or counseling"]
    },
    "Depression": {
        "symptoms": ["persistent sadness", "loss of interest", "fatigue", "sleep changes", "appetite changes", "difficulty concentrating", "feelings of worthlessness", "thoughts of death"],
        "description": "A mood disorder causing persistent feelings of sadness and loss of interest in activities.",
        "precautions": ["Seek professional help", "Stay connected with loved ones", "Exercise regularly", "Maintain a routine", "Consider medication if recommended"]
    },
    "Arthritis": {
        "symptoms": ["joint pain", "joint stiffness", "swelling", "redness", "decreased range of motion", "warmth around joints", "fatigue"],
        "description": "Inflammation of one or more joints, causing pain and stiffness that can worsen with age.",
        "precautions": ["Stay active with low-impact exercise", "Maintain healthy weight", "Apply hot or cold therapy", "Take prescribed medications", "Consider physical therapy"]
    },
    "Back Pain": {
        "symptoms": ["muscle ache", "shooting pain", "pain radiating down leg", "limited flexibility", "inability to stand straight", "stiffness"],
        "description": "Pain or discomfort in the upper, middle, or lower back area, ranging from mild to severe.",
        "precautions": ["Maintain good posture", "Exercise regularly", "Use proper lifting techniques", "Apply ice or heat", "Consider physical therapy"]
    },
    "Eczema": {
        "symptoms": ["dry skin", "itching", "red patches", "cracked skin", "scaly patches", "swelling", "oozing", "thickened skin"],
        "description": "A condition that makes skin red, inflamed, and itchy, commonly appearing in patches.",
        "precautions": ["Moisturize regularly", "Avoid harsh soaps", "Identify and avoid triggers", "Use prescribed topical treatments", "Keep nails short to prevent scratching"]
    },
    "Psoriasis": {
        "symptoms": ["red patches", "silvery scales", "dry cracked skin", "itching", "burning", "thickened nails", "swollen joints"],
        "description": "An autoimmune condition causing rapid skin cell production, leading to thick, scaly patches.",
        "precautions": ["Use prescribed topical treatments", "Moisturize daily", "Avoid triggers", "Get moderate sunlight", "Consider phototherapy"]
    },
    "Conjunctivitis": {
        "symptoms": ["red eyes", "itchy eyes", "watery eyes", "discharge from eyes", "crusting", "swollen eyelids", "sensitivity to light"],
        "description": "Inflammation of the transparent membrane that lines the eyelid and covers the white part of the eyeball.",
        "precautions": ["Avoid touching eyes", "Use clean towels", "Apply warm or cool compresses", "Use prescribed eye drops", "Avoid contact lenses until healed"]
    },
    "Ear Infection": {
        "symptoms": ["ear pain", "difficulty hearing", "fluid drainage", "fever", "headache", "loss of balance", "irritability"],
        "description": "An infection of the middle ear, often caused by bacteria or viruses, common in children.",
        "precautions": ["Take prescribed antibiotics if bacterial", "Use pain relievers", "Apply warm compresses", "Keep ear dry", "Follow up with doctor"]
    },
    "Strep Throat": {
        "symptoms": ["severe sore throat", "painful swallowing", "fever", "swollen lymph nodes", "white patches on tonsils", "headache", "body aches"],
        "description": "A bacterial infection causing inflammation and pain in the throat.",
        "precautions": ["Take prescribed antibiotics", "Rest", "Stay hydrated", "Gargle with warm salt water", "Avoid spreading to others"]
    },
    "Tonsillitis": {
        "symptoms": ["sore throat", "difficulty swallowing", "swollen tonsils", "fever", "bad breath", "stiff neck", "headache", "voice changes"],
        "description": "Inflammation of the tonsils, usually caused by viral or bacterial infection.",
        "precautions": ["Rest and stay hydrated", "Eat soft foods", "Gargle with salt water", "Take prescribed medications", "Consider surgery if recurrent"]
    },
    "Vertigo": {
        "symptoms": ["dizziness", "spinning sensation", "nausea", "vomiting", "loss of balance", "headache", "ringing in ears", "sweating"],
        "description": "A sensation of feeling off balance, often described as if you or your surroundings are spinning.",
        "precautions": ["Move slowly when changing positions", "Avoid sudden head movements", "Stay hydrated", "Do vestibular exercises", "Consult an ENT specialist"]
    },
    "Insomnia": {
        "symptoms": ["difficulty falling asleep", "waking up often", "waking up too early", "daytime fatigue", "irritability", "difficulty concentrating", "depression"],
        "description": "A sleep disorder characterized by difficulty falling asleep, staying asleep, or both.",
        "precautions": ["Maintain consistent sleep schedule", "Create a restful environment", "Limit screen time before bed", "Avoid caffeine late in day", "Consider cognitive behavioral therapy"]
    },
    "Hypothyroidism": {
        "symptoms": ["fatigue", "weight gain", "cold sensitivity", "constipation", "dry skin", "hair loss", "muscle weakness", "depression", "slow heart rate"],
        "description": "A condition where the thyroid gland doesn't produce enough thyroid hormone.",
        "precautions": ["Take prescribed thyroid medication", "Monitor thyroid levels regularly", "Eat a balanced diet", "Exercise regularly", "Avoid excessive iodine or soy"]
    },
    "Hyperthyroidism": {
        "symptoms": ["weight loss", "rapid heartbeat", "anxiety", "tremors", "sweating", "increased appetite", "sleep problems", "fatigue", "heat sensitivity"],
        "description": "A condition where the thyroid gland produces too much thyroid hormone.",
        "precautions": ["Take prescribed medications", "Monitor thyroid levels", "Avoid excessive iodine", "Manage stress", "Consider treatment options with doctor"]
    },
    "Kidney Stones": {
        "symptoms": ["severe pain in side and back", "pain radiating to lower abdomen", "painful urination", "pink or red urine", "nausea", "vomiting", "frequent urination"],
        "description": "Hard deposits made of minerals and salts that form inside your kidneys.",
        "precautions": ["Drink plenty of water", "Reduce salt intake", "Take prescribed pain medications", "May require medical procedures", "Dietary changes based on stone type"]
    },
    "Gallstones": {
        "symptoms": ["sudden pain in upper right abdomen", "pain between shoulder blades", "right shoulder pain", "nausea", "vomiting", "indigestion", "bloating"],
        "description": "Hardened deposits of digestive fluid that form in the gallbladder.",
        "precautions": ["Maintain healthy weight", "Eat fiber-rich diet", "Avoid rapid weight loss", "Consider surgery if symptomatic", "Limit fatty foods"]
    },
    "Appendicitis": {
        "symptoms": ["sudden pain near navel moving to lower right", "pain worsening with movement", "nausea", "vomiting", "loss of appetite", "fever", "constipation"],
        "description": "Inflammation of the appendix, a small pouch attached to the large intestine.",
        "precautions": ["Seek immediate medical attention", "Surgery usually required", "Do not eat or drink before surgery", "Antibiotics may be prescribed", "Rest after surgery"]
    },
    "Chickenpox": {
        "symptoms": ["itchy rash", "red spots", "fluid-filled blisters", "fever", "fatigue", "loss of appetite", "headache", "body aches"],
        "description": "A highly contagious viral infection causing an itchy, blister-like rash on the skin.",
        "precautions": ["Isolate from others", "Apply calamine lotion", "Take antihistamines for itching", "Keep nails short", "Get vaccinated for prevention"]
    },
    "Measles": {
        "symptoms": ["high fever", "cough", "runny nose", "red eyes", "rash spreading from face", "white spots in mouth", "sensitivity to light"],
        "description": "A highly contagious viral disease affecting the respiratory system with a characteristic rash.",
        "precautions": ["Isolate from others", "Rest and stay hydrated", "Take fever reducers", "Vitamin A supplements", "Get vaccinated for prevention"]
    },
    "Mumps": {
        "symptoms": ["swollen salivary glands", "fever", "headache", "muscle aches", "fatigue", "loss of appetite", "pain when chewing"],
        "description": "A viral infection that primarily affects the salivary glands near the ears.",
        "precautions": ["Isolate from others", "Apply ice packs to swelling", "Eat soft foods", "Stay hydrated", "Get vaccinated for prevention"]
    },
    "Hepatitis A": {
        "symptoms": ["fatigue", "nausea", "abdominal pain", "loss of appetite", "low-grade fever", "dark urine", "jaundice", "joint pain"],
        "description": "A highly contagious liver infection caused by the hepatitis A virus.",
        "precautions": ["Rest", "Avoid alcohol", "Eat a healthy diet", "Practice good hygiene", "Get vaccinated for prevention"]
    },
    "Hepatitis B": {
        "symptoms": ["abdominal pain", "dark urine", "fever", "joint pain", "loss of appetite", "nausea", "vomiting", "jaundice", "fatigue"],
        "description": "A serious liver infection caused by the hepatitis B virus that can become chronic.",
        "precautions": ["Follow treatment plan", "Avoid alcohol", "Practice safe sex", "Don't share needles", "Get vaccinated for prevention"]
    },
    "Malaria": {
        "symptoms": ["high fever", "chills", "sweating", "headache", "nausea", "vomiting", "muscle pain", "fatigue", "anemia"],
        "description": "A serious disease caused by parasites transmitted through infected mosquito bites.",
        "precautions": ["Take antimalarial medications", "Use mosquito nets", "Apply insect repellent", "Wear protective clothing", "Eliminate standing water"]
    },
    "Dengue Fever": {
        "symptoms": ["high fever", "severe headache", "pain behind eyes", "joint pain", "muscle pain", "rash", "nausea", "vomiting", "fatigue"],
        "description": "A mosquito-borne viral disease occurring in tropical and subtropical areas.",
        "precautions": ["Rest and hydrate", "Take acetaminophen for pain", "Avoid aspirin", "Prevent mosquito bites", "Monitor for warning signs"]
    },
    "Typhoid Fever": {
        "symptoms": ["prolonged fever", "headache", "abdominal pain", "constipation", "diarrhea", "loss of appetite", "rash", "weakness"],
        "description": "A bacterial infection caused by Salmonella typhi, spread through contaminated food and water.",
        "precautions": ["Take prescribed antibiotics", "Stay hydrated", "Eat clean, cooked food", "Drink safe water", "Get vaccinated when traveling"]
    },
    "Tuberculosis": {
        "symptoms": ["persistent cough", "coughing blood", "chest pain", "weight loss", "fatigue", "fever", "night sweats", "loss of appetite"],
        "description": "A potentially serious bacterial infection that mainly affects the lungs.",
        "precautions": ["Complete full course of antibiotics", "Cover mouth when coughing", "Ventilate living spaces", "Avoid close contact during treatment", "Regular follow-up tests"]
    },
    "Sciatica": {
        "symptoms": ["lower back pain", "pain radiating down leg", "numbness", "tingling", "muscle weakness", "burning sensation", "difficulty moving leg"],
        "description": "Pain that radiates along the sciatic nerve, from the lower back through the hips and down each leg.",
        "precautions": ["Apply hot or cold packs", "Do stretching exercises", "Maintain good posture", "Take anti-inflammatory medications", "Consider physical therapy"]
    },
    "Carpal Tunnel Syndrome": {
        "symptoms": ["numbness in hand", "tingling in fingers", "weakness in hand", "pain in wrist", "difficulty gripping", "dropping objects"],
        "description": "A condition caused by compression of the median nerve as it passes through the wrist.",
        "precautions": ["Wear a wrist splint", "Take breaks from repetitive tasks", "Do wrist exercises", "Improve workstation ergonomics", "Consider surgery if severe"]
    },
    "Gout": {
        "symptoms": ["severe joint pain", "swelling", "redness", "tenderness", "warmth in joint", "limited mobility", "pain in big toe"],
        "description": "A form of arthritis characterized by sudden, severe attacks of pain and swelling in joints.",
        "precautions": ["Take prescribed medications", "Limit purine-rich foods", "Stay hydrated", "Avoid alcohol", "Maintain healthy weight"]
    },
    "Fibromyalgia": {
        "symptoms": ["widespread pain", "fatigue", "sleep problems", "memory issues", "mood problems", "headaches", "tingling in extremities"],
        "description": "A disorder characterized by widespread musculoskeletal pain accompanied by fatigue and cognitive issues.",
        "precautions": ["Exercise regularly", "Get adequate sleep", "Reduce stress", "Take prescribed medications", "Consider physical therapy"]
    },
    "Chronic Fatigue Syndrome": {
        "symptoms": ["extreme fatigue", "sleep problems", "difficulty concentrating", "muscle pain", "headaches", "sore throat", "joint pain"],
        "description": "A complex disorder characterized by extreme fatigue that doesn't improve with rest.",
        "precautions": ["Pace yourself", "Improve sleep habits", "Reduce stress", "Try gentle exercise", "Consider cognitive behavioral therapy"]
    },
    "Celiac Disease": {
        "symptoms": ["diarrhea", "bloating", "gas", "fatigue", "weight loss", "abdominal pain", "nausea", "skin rash", "anemia"],
        "description": "An immune reaction to eating gluten, a protein found in wheat, barley, and rye.",
        "precautions": ["Follow strict gluten-free diet", "Read food labels carefully", "Avoid cross-contamination", "Take supplements if deficient", "Regular follow-up care"]
    },
    "Irritable Bowel Syndrome": {
        "symptoms": ["abdominal pain", "cramping", "bloating", "gas", "diarrhea", "constipation", "mucus in stool"],
        "description": "A common disorder affecting the large intestine, causing cramping, abdominal pain, and bowel changes.",
        "precautions": ["Identify trigger foods", "Eat regular meals", "Exercise regularly", "Manage stress", "Consider low-FODMAP diet"]
    },
    "Acid Reflux": {
        "symptoms": ["heartburn", "regurgitation", "difficulty swallowing", "chest pain", "chronic cough", "sore throat", "hoarseness"],
        "description": "A digestive disease where stomach acid or bile irritates the food pipe lining.",
        "precautions": ["Avoid trigger foods", "Eat smaller meals", "Don't lie down after eating", "Elevate head when sleeping", "Take prescribed medications"]
    }
}

# Full symptom list
ALL_SYMPTOMS = sorted(list(set(
    symptom for disease_data in DISEASE_DATABASE.values() 
    for symptom in disease_data["symptoms"]
)))

class SymptomInput(BaseModel):
    symptoms: list[str]

class ChatInput(BaseModel):
    message: str

class PredictionResult(BaseModel):
    disease: str
    confidence: float
    description: str
    precautions: list[str]

class PredictionResponse(BaseModel):
    predictions: list[PredictionResult]
    matched_symptoms: list[str]

def calculate_disease_match(user_symptoms: list[str], disease_symptoms: list[str]) -> float:
    """Calculate how well user symptoms match a disease"""
    user_symptoms_lower = [s.lower().strip() for s in user_symptoms]
    disease_symptoms_lower = [s.lower().strip() for s in disease_symptoms]
    
    matches = 0
    for user_symptom in user_symptoms_lower:
        for disease_symptom in disease_symptoms_lower:
            if user_symptom in disease_symptom or disease_symptom in user_symptom:
                matches += 1
                break
    
    if len(user_symptoms_lower) == 0:
        return 0.0
    
    # Calculate confidence based on symptom overlap
    symptom_coverage = matches / len(user_symptoms_lower)
    disease_coverage = matches / len(disease_symptoms_lower) if disease_symptoms_lower else 0
    
    # Weighted combination
    confidence = (symptom_coverage * 0.6 + disease_coverage * 0.4) * 100
    
    # Add some randomness for realistic variation (±5%)
    confidence = confidence + random.uniform(-5, 5)
    
    return min(max(confidence, 0), 99)  # Cap at 99%


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/symptoms")
async def get_symptoms() -> dict[str, list[str]]:
    """Return all available symptoms"""
    return {"symptoms": ALL_SYMPTOMS}


@app.post("/predict")
async def predict_disease(input_data: SymptomInput) -> PredictionResponse:
    """Predict diseases based on symptoms"""
    user_symptoms = input_data.symptoms
    
    if not user_symptoms:
        return PredictionResponse(predictions=[], matched_symptoms=[])
    
    # Calculate match scores for all diseases
    disease_scores = []
    for disease_name, disease_data in DISEASE_DATABASE.items():
        confidence = calculate_disease_match(user_symptoms, disease_data["symptoms"])
        if confidence > 10:  # Only include if there's some match
            disease_scores.append({
                "disease": disease_name,
                "confidence": round(confidence, 1),
                "description": disease_data["description"],
                "precautions": disease_data["precautions"]
            })
    
    # Sort by confidence and take top 5
    disease_scores.sort(key=lambda x: x["confidence"], reverse=True)
    top_predictions = disease_scores[:5]
    
    predictions = [
        PredictionResult(
            disease=d["disease"],
            confidence=d["confidence"],
            description=d["description"],
            precautions=d["precautions"]
        )
        for d in top_predictions
    ]
    
    return PredictionResponse(
        predictions=predictions,
        matched_symptoms=user_symptoms
    )


# Health chatbot responses
HEALTH_RESPONSES = {
    "greeting": [
        "Hello! I'm your health assistant. How can I help you today?",
        "Hi there! I'm here to answer your health-related questions.",
        "Welcome! Feel free to ask me anything about health and wellness."
    ],
    "fever": [
        "For fever: Rest, stay hydrated, and take acetaminophen or ibuprofen. Seek medical attention if fever exceeds 103°F (39.4°C) or lasts more than 3 days.",
    ],
    "headache": [
        "For headaches: Try resting in a dark, quiet room. Stay hydrated and consider over-the-counter pain relievers. If headaches are severe or persistent, consult a doctor.",
    ],
    "cold": [
        "For common cold: Get plenty of rest, drink fluids, use saline nasal spray, and consider over-the-counter medications for symptom relief. Most colds resolve within 7-10 days.",
    ],
    "cough": [
        "For cough: Stay hydrated, use honey (if over 1 year old), try a humidifier, and consider cough suppressants. See a doctor if cough persists over 3 weeks or produces blood.",
    ],
    "sleep": [
        "For better sleep: Maintain a consistent schedule, avoid screens before bed, keep your room cool and dark, limit caffeine, and try relaxation techniques.",
    ],
    "stress": [
        "To manage stress: Practice deep breathing, exercise regularly, get enough sleep, maintain social connections, and consider mindfulness or meditation.",
    ],
    "diet": [
        "For a healthy diet: Eat plenty of fruits and vegetables, choose whole grains, limit processed foods and sugar, stay hydrated, and practice portion control.",
    ],
    "exercise": [
        "For exercise: Aim for 150 minutes of moderate activity weekly, include strength training, start slowly and progress gradually, and choose activities you enjoy.",
    ],
    "hydration": [
        "For proper hydration: Drink 8 glasses of water daily, more during exercise or hot weather. Signs of dehydration include dark urine, fatigue, and dizziness.",
    ],
    "default": [
        "I can help with general health questions. For specific medical concerns, please consult a healthcare professional. Would you like information about symptoms, diet, exercise, or wellness tips?",
    ]
}

def get_chatbot_response(message: str) -> str:
    """Generate chatbot response based on user message"""
    message_lower = message.lower()
    
    # Check for greetings
    greetings = ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]
    if any(greet in message_lower for greet in greetings):
        return random.choice(HEALTH_RESPONSES["greeting"])
    
    # Check for specific topics
    topics = ["fever", "headache", "cold", "cough", "sleep", "stress", "diet", "exercise", "hydration"]
    for topic in topics:
        if topic in message_lower:
            return random.choice(HEALTH_RESPONSES[topic])
    
    # Check for symptom-related questions
    if any(word in message_lower for word in ["symptom", "symptoms", "feeling", "sick", "ill", "pain"]):
        return "You can use the symptom checker above to input your symptoms and get potential condition predictions. This can help identify possible causes and recommended precautions."
    
    # Check for emergency keywords
    emergency_words = ["emergency", "urgent", "severe", "chest pain", "can't breathe", "unconscious"]
    if any(word in message_lower for word in emergency_words):
        return "This sounds like it could be a medical emergency. Please call emergency services (911) or go to the nearest emergency room immediately."
    
    # Default response
    return random.choice(HEALTH_RESPONSES["default"])


@app.post("/chat")
async def chat(input_data: ChatInput) -> dict[str, str]:
    """Handle chatbot messages"""
    response = get_chatbot_response(input_data.message)
    return {"response": response}
