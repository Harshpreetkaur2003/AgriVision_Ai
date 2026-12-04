
# AgriVision AI - Smart Recovery Advisor
# General crop-care guidance for the 15 trained disease classes.

RECOVERY_DATABASE = {
    "Pepper__bell___Bacterial_spot": {
        "status": "disease",
        "priority": "High",
        "summary": "Bacterial spot can cause dark, water-soaked spots on pepper leaves and may affect fruit.",
        "symptoms": [
            "Small dark or water-soaked leaf spots",
            "Yellowing around some spots",
            "Possible lesions on stems and fruits"
        ],
        "possible_causes": [
            "Bacterial infection",
            "Infected seeds or transplants",
            "Spread through splashing water and handling wet plants"
        ],
        "immediate_actions": [
            "Remove severely affected leaves when practical.",
            "Avoid handling plants while foliage is wet.",
            "Avoid overhead irrigation and reduce leaf wetness.",
            "Clean tools after working with affected plants."
        ],
        "prevention": [
            "Use healthy seeds and disease-free transplants.",
            "Rotate away from pepper and related crops.",
            "Maintain good spacing and airflow.",
            "Remove infected crop debris after harvest."
        ],
        "expert_note": "Seek local agricultural advice if symptoms spread or fruit becomes affected."
    },

    "Pepper__bell___healthy": {
        "status": "healthy",
        "priority": "Routine",
        "summary": "The model classified this image as a healthy pepper leaf.",
        "symptoms": [],
        "possible_causes": [],
        "immediate_actions": [
            "Continue regular crop monitoring.",
            "Water near the soil rather than repeatedly wetting leaves.",
            "Remove weeds and dead plant material."
        ],
        "prevention": [
            "Maintain balanced nutrition and suitable irrigation.",
            "Provide adequate spacing and sunlight.",
            "Inspect both sides of leaves regularly."
        ],
        "expert_note": "A healthy classification does not rule out every plant problem."
    },

    "Potato___Early_blight": {
        "status": "disease",
        "priority": "Medium",
        "summary": "Early blight commonly produces brown leaf spots, often with concentric ring patterns.",
        "symptoms": [
            "Brown circular spots with target-like rings",
            "Yellowing around affected areas",
            "Older lower leaves may be affected first"
        ],
        "possible_causes": [
            "Fungal infection associated with Alternaria species",
            "Plant stress and prolonged leaf wetness",
            "Infected crop debris"
        ],
        "immediate_actions": [
            "Remove badly affected lower leaves where practical.",
            "Avoid overhead watering.",
            "Keep foliage as dry as possible.",
            "Monitor nearby potato plants for new symptoms."
        ],
        "prevention": [
            "Rotate crops and avoid repeated potato planting in the same area.",
            "Remove infected crop debris after harvest.",
            "Maintain balanced plant nutrition.",
            "Use healthy seed tubers."
        ],
        "expert_note": "Ask an agricultural specialist to confirm the diagnosis and discuss locally approved control options."
    },

    "Potato___Late_blight": {
        "status": "disease",
        "priority": "Urgent",
        "summary": "Late blight is a potentially fast-spreading potato disease that can damage foliage and tubers.",
        "symptoms": [
            "Irregular dark or water-soaked leaf lesions",
            "Rapidly expanding brown or black areas",
            "White growth may appear on leaf undersides in humid conditions"
        ],
        "possible_causes": [
            "Infection by Phytophthora infestans",
            "Cool, humid and wet conditions can favour disease development",
            "Infected seed tubers or nearby infected plants"
        ],
        "immediate_actions": [
            "Separate suspected infected plant material from healthy plants.",
            "Avoid moving wet foliage between plants.",
            "Do not use suspected infected tubers as seed.",
            "Contact a local agricultural expert promptly because the disease can spread rapidly."
        ],
        "prevention": [
            "Use certified healthy seed tubers.",
            "Monitor crops frequently during cool and wet weather.",
            "Avoid prolonged leaf wetness.",
            "Remove volunteer potato plants and infected crop residues."
        ],
        "expert_note": "Urgent local diagnosis is recommended. Follow locally approved disease-management guidance; do not rely on this image result alone."
    },

    "Potato___healthy": {
        "status": "healthy",
        "priority": "Routine",
        "summary": "The model classified this image as a healthy potato leaf.",
        "symptoms": [],
        "possible_causes": [],
        "immediate_actions": [
            "Continue regular field inspections.",
            "Maintain suitable soil moisture.",
            "Remove weeds competing with the crop."
        ],
        "prevention": [
            "Use healthy seed tubers.",
            "Practise crop rotation.",
            "Maintain balanced nutrition.",
            "Inspect foliage regularly, especially during humid weather."
        ],
        "expert_note": "A healthy classification does not guarantee that the entire plant is disease-free."
    },

    "Tomato_Bacterial_spot": {
        "status": "disease",
        "priority": "High",
        "summary": "Bacterial spot can produce dark lesions on tomato leaves, stems and fruits.",
        "symptoms": [
            "Small dark leaf spots",
            "Yellowing around lesions",
            "Possible raised or scabby fruit spots"
        ],
        "possible_causes": [
            "Bacterial infection",
            "Infected seed or transplants",
            "Splashing water and handling wet foliage"
        ],
        "immediate_actions": [
            "Remove severely affected plant material where practical.",
            "Avoid overhead irrigation.",
            "Clean tools and avoid handling wet plants.",
            "Monitor nearby plants for new symptoms."
        ],
        "prevention": [
            "Use healthy seed and disease-free transplants.",
            "Rotate crops with non-host plants.",
            "Improve spacing and airflow.",
            "Remove crop debris after harvest."
        ],
        "expert_note": "Consult an agricultural specialist if fruit lesions or rapid spread occur."
    },

    "Tomato_Early_blight": {
        "status": "disease",
        "priority": "Medium",
        "summary": "Early blight often causes brown target-like spots, particularly on older tomato leaves.",
        "symptoms": [
            "Brown spots with concentric rings",
            "Yellowing around leaf lesions",
            "Lower leaves may dry and drop"
        ],
        "possible_causes": [
            "Alternaria fungal infection",
            "Infected plant debris",
            "Prolonged leaf wetness and plant stress"
        ],
        "immediate_actions": [
            "Remove severely affected lower leaves.",
            "Keep foliage dry during irrigation.",
            "Avoid working among wet plants.",
            "Monitor the spread of new lesions."
        ],
        "prevention": [
            "Rotate crops and remove infected debris.",
            "Use mulch to reduce soil splash.",
            "Maintain good plant spacing.",
            "Support healthy, balanced plant growth."
        ],
        "expert_note": "Seek local advice if symptoms continue to spread."
    },

    "Tomato_Late_blight": {
        "status": "disease",
        "priority": "Urgent",
        "summary": "Late blight can spread quickly in favourable weather and cause serious damage to tomato plants.",
        "symptoms": [
            "Irregular water-soaked leaf patches",
            "Dark brown or black lesions",
            "Possible pale growth on leaf undersides in humid weather",
            "Dark lesions may also affect stems and fruits"
        ],
        "possible_causes": [
            "Phytophthora infestans infection",
            "Cool, wet and humid conditions",
            "Infected nearby plants"
        ],
        "immediate_actions": [
            "Isolate suspected infected plant material where possible.",
            "Avoid handling wet foliage.",
            "Remove severely affected material carefully.",
            "Contact an agricultural expert promptly."
        ],
        "prevention": [
            "Monitor plants frequently during cool, wet periods.",
            "Avoid overhead irrigation.",
            "Maintain airflow and suitable plant spacing.",
            "Remove volunteer tomato and potato plants."
        ],
        "expert_note": "Urgent expert confirmation is recommended because late blight can spread rapidly."
    },

    "Tomato_Leaf_Mold": {
        "status": "disease",
        "priority": "Medium",
        "summary": "Tomato leaf mold commonly develops under humid conditions, affecting leaves and reducing plant vigour.",
        "symptoms": [
            "Pale green or yellow patches on upper leaf surfaces",
            "Olive or greyish fungal growth beneath leaves",
            "Affected leaves may curl or dry"
        ],
        "possible_causes": [
            "Fungal infection by Passalora fulva",
            "High humidity",
            "Poor airflow and prolonged leaf wetness"
        ],
        "immediate_actions": [
            "Improve airflow around plants.",
            "Remove severely affected leaves where practical.",
            "Avoid wetting foliage during irrigation.",
            "Monitor humidity and plant spacing."
        ],
        "prevention": [
            "Provide adequate plant spacing.",
            "Ventilate protected growing areas.",
            "Remove infected crop residues.",
            "Use healthy transplants."
        ],
        "expert_note": "Get expert confirmation if the disease continues to spread."
    },

    "Tomato_Septoria_leaf_spot": {
        "status": "disease",
        "priority": "Medium",
        "summary": "Septoria leaf spot often causes numerous small circular spots with pale centres and dark margins.",
        "symptoms": [
            "Small circular leaf spots",
            "Grey or tan centres with dark edges",
            "Tiny dark specks may appear within spots",
            "Lower leaves are often affected first"
        ],
        "possible_causes": [
            "Septoria fungal infection",
            "Splashing water from infected debris",
            "Extended periods of leaf wetness"
        ],
        "immediate_actions": [
            "Remove badly affected lower leaves.",
            "Avoid overhead irrigation.",
            "Reduce soil splash with suitable mulch.",
            "Do not compost heavily infected material unless composting conditions are suitable."
        ],
        "prevention": [
            "Rotate crops.",
            "Remove infected crop debris.",
            "Maintain plant spacing.",
            "Water near the soil surface."
        ],
        "expert_note": "Consult an agricultural expert if lesions continue to increase."
    },

    "Tomato_Spider_mites_Two_spotted_spider_mite": {
        "status": "disease",
        "priority": "High",
        "summary": "Two-spotted spider mites are tiny pests that feed on leaves and may cause stippling and webbing.",
        "symptoms": [
            "Fine pale dots or stippling on leaves",
            "Bronzing or yellowing",
            "Fine webbing, especially under leaves",
            "Leaf drying in severe infestations"
        ],
        "possible_causes": [
            "Two-spotted spider mite infestation",
            "Hot and dry conditions can favour population growth",
            "Movement of infested plant material"
        ],
        "immediate_actions": [
            "Inspect the undersides of leaves carefully.",
            "Check nearby plants for mites and webbing.",
            "Remove heavily infested leaves when practical.",
            "Avoid unnecessary broad-spectrum pesticide use that may harm beneficial predators."
        ],
        "prevention": [
            "Monitor plants regularly, especially during hot, dry weather.",
            "Maintain suitable irrigation and avoid plant stress.",
            "Manage weeds that may host mites.",
            "Protect beneficial insects and predatory mites."
        ],
        "expert_note": "Ask a local expert to confirm the pest and recommend an appropriate integrated pest-management approach."
    },

    "Tomato__Target_Spot": {
        "status": "disease",
        "priority": "Medium",
        "summary": "Target spot can cause circular lesions on tomato leaves and may also affect stems and fruits.",
        "symptoms": [
            "Brown circular spots",
            "Concentric rings may be visible",
            "Leaf yellowing and premature leaf drop",
            "Possible lesions on fruits"
        ],
        "possible_causes": [
            "Corynespora cassiicola fungal infection",
            "Warm and humid conditions",
            "Prolonged leaf wetness"
        ],
        "immediate_actions": [
            "Remove severely affected leaves where practical.",
            "Improve airflow around plants.",
            "Avoid overhead irrigation.",
            "Monitor nearby plants and fruit."
        ],
        "prevention": [
            "Rotate crops where appropriate.",
            "Remove infected crop debris.",
            "Maintain adequate plant spacing.",
            "Use healthy transplants."
        ],
        "expert_note": "Confirm the disease with a qualified agricultural specialist before choosing treatment."
    },

    "Tomato__Tomato_YellowLeaf__Curl_Virus": {
        "status": "disease",
        "priority": "High",
        "summary": "Tomato yellow leaf curl virus can cause leaf curling, yellowing and stunted plant growth.",
        "symptoms": [
            "Upward curling of leaves",
            "Yellowing of leaf margins",
            "Reduced leaf size and stunted growth",
            "Poor flowering or fruit setting"
        ],
        "possible_causes": [
            "Tomato yellow leaf curl virus infection",
            "Spread commonly associated with whiteflies",
            "Infected nearby host plants"
        ],
        "immediate_actions": [
            "Inspect leaves for whiteflies.",
            "Remove severely affected plants where appropriate and permitted.",
            "Monitor nearby plants for similar symptoms.",
            "Seek local agricultural guidance on whitefly management."
        ],
        "prevention": [
            "Use healthy seedlings.",
            "Monitor and manage whitefly populations using integrated pest management.",
            "Remove volunteer tomato plants and weeds that may host the virus.",
            "Use locally recommended resistant varieties when available."
        ],
        "expert_note": "Viral infections do not have a simple curative treatment. Focus on prevention and vector management with expert guidance."
    },

    "Tomato__Tomato_mosaic_virus": {
        "status": "disease",
        "priority": "High",
        "summary": "Tomato mosaic virus may cause mottled leaves, distortion and reduced plant growth.",
        "symptoms": [
            "Light and dark green mosaic patterns",
            "Leaf distortion or narrowing",
            "Uneven plant growth",
            "Possible fruit discoloration or uneven ripening"
        ],
        "possible_causes": [
            "Tomato mosaic virus infection",
            "Mechanical transmission through contaminated hands or tools",
            "Infected seeds or plant material"
        ],
        "immediate_actions": [
            "Avoid touching healthy plants after handling suspected infected plants.",
            "Clean tools and equipment appropriately.",
            "Remove severely affected plants where appropriate.",
            "Seek expert confirmation because symptoms can resemble other problems."
        ],
        "prevention": [
            "Use healthy seed and seedlings.",
            "Follow good tool and hand hygiene.",
            "Remove infected crop residues.",
            "Avoid using suspected infected plants for propagation."
        ],
        "expert_note": "There is no simple curative treatment for an established viral infection. Confirm the diagnosis with an agricultural specialist."
    },

    "Tomato_healthy": {
        "status": "healthy",
        "priority": "Routine",
        "summary": "The model classified this image as a healthy tomato leaf.",
        "symptoms": [],
        "possible_causes": [],
        "immediate_actions": [
            "Continue regular plant inspections.",
            "Maintain consistent and suitable soil moisture.",
            "Remove weeds and dead plant material.",
            "Check both sides of leaves for early signs of pests."
        ],
        "prevention": [
            "Maintain balanced nutrition.",
            "Provide suitable spacing and airflow.",
            "Use healthy seeds and transplants.",
            "Monitor plants regularly during humid weather."
        ],
        "expert_note": "A healthy classification does not rule out every disease or pest."
    }
}


def get_recovery_advice(class_name: str) -> dict:
    """
    Return crop-care guidance for an exact trained model class.
    """

    advice = RECOVERY_DATABASE.get(class_name)

    if advice is None:
        return {
            "available": False,
            "disease": class_name,
            "message": "No recovery guidance is currently available for this class."
        }

    return {
        "available": True,
        "disease": class_name,
        **advice,
        "disclaimer": (
            "This is general crop-care guidance, not a confirmed diagnosis "
            "or a guaranteed cure. Confirm the condition with a qualified "
            "agricultural expert before taking treatment decisions."
        )
    }
