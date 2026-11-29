"""Agronomic pathology reference profiles for the 8 mango leaf classes."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DiseaseProfile:
    """Structured diagnostic and management profile for a mango leaf condition."""

    name: str
    category: str
    causal_agent: str
    severity_level: str
    badge_color: str
    accent_bg: str
    summary: str
    visual_symptoms: list[str]
    favorable_conditions: str
    management_steps: list[str]
    prevention_tips: list[str]


DISEASE_PROFILES: dict[str, DiseaseProfile] = {
    "Anthracnose": DiseaseProfile(
        name="Anthracnose",
        category="Fungal Disease",
        causal_agent="Colletotrichum gloeosporioides",
        severity_level="High Risk",
        badge_color="#DC2626",
        accent_bg="#FEF2F2",
        summary=(
            "One of the most destructive fungal diseases of mango, causing dark sunken "
            "lesions on young foliage, blossom blight, and post-harvest fruit rot."
        ),
        visual_symptoms=[
            "Irregular dark brown to black necrotic spots scattered across the leaf blade.",
            "Lesions frequently coalesce along leaf margins or tips, creating blighted patches.",
            "Yellowish chlorotic halos often border active lesions on tender leaves.",
        ],
        favorable_conditions="Warm temperatures (24-32 C) combined with high humidity, heavy dew, or frequent rain.",
        management_steps=[
            "Prune and destroy severely infected twigs and fallen foliage to lower spore load.",
            "Apply copper-based fungicides (e.g., copper oxychloride) or recommended systemic fungicides per local label.",
            "Time protective sprays around new flush emergence and pre-flowering stages.",
        ],
        prevention_tips=[
            "Maintain an open tree canopy through regular pruning to speed up leaf drying.",
            "Avoid overhead irrigation during humid evenings.",
        ],
    ),
    "Bacterial Canker": DiseaseProfile(
        name="Bacterial Canker",
        category="Bacterial Disease",
        causal_agent="Xanthomonas citri pv. mangiferaeindicae",
        severity_level="High Risk",
        badge_color="#B91C1C",
        accent_bg="#FEF2F2",
        summary=(
            "A serious bacterial infection producing angular water-soaked leaf lesions "
            "and raised dark cankers on twigs, petioles, and fruits."
        ),
        visual_symptoms=[
            "Small, water-soaked angular spots bounded by leaf veins that turn dark brown or black.",
            "Prominent yellow halos surrounding raised or rough necrotic lesions.",
            "Severe infection can trigger premature leaf yellowing and defoliation.",
        ],
        favorable_conditions="Wind-driven rain, high humidity, and mechanical injuries from wind or pruning tools.",
        management_steps=[
            "Prune infected branches 10-15 cm below visible cankers during dry weather.",
            "Sanitize pruning shears between trees using 70% ethanol or diluted bleach solution.",
            "Apply approved copper bactericides following local agricultural extension guidance.",
        ],
        prevention_tips=[
            "Plant windbreaks to reduce leaf abrasion and wind-blown bacterial spread.",
            "Use disease-free nursery stock and avoid working in wet orchards.",
        ],
    ),
    "Cutting Weevil": DiseaseProfile(
        name="Cutting Weevil",
        category="Insect Pest Damage",
        causal_agent="Deporaus marginatus (Mango Leaf-Cutting Weevil)",
        severity_level="Moderate Risk",
        badge_color="#D97706",
        accent_bg="#FFFBEB",
        summary=(
            "Foliar pest injury where adult female weevils neatly sever young mango leaves "
            "near the petiole or midrib after laying eggs in the leaf tissue."
        ),
        visual_symptoms=[
            "Sharp, clean, scissor-like cuts across young leaves, leaving stubby basal remnants.",
            "Serrated or notched feeding damage along tender new flush blades.",
            "Severed leaf tips may litter the orchard floor beneath active shoots.",
        ],
        favorable_conditions="Flushing periods of young tender leaves during warm, humid seasons.",
        management_steps=[
            "Collect and destroy freshly cut leaves on the ground to eliminate developing larvae.",
            "Monitor emerging flushes and apply targeted biological or recommended contact insecticides if threshold is exceeded.",
            "Encourage natural predators and avoid broad-spectrum sprays when beneficials are abundant.",
        ],
        prevention_tips=[
            "Keep orchard floor clean beneath the canopy during vegetative flush periods.",
            "Inspect nursery grafts and young trees twice weekly during flush growth.",
        ],
    ),
    "Die Back": DiseaseProfile(
        name="Die Back",
        category="Fungal Disease",
        causal_agent="Lasiodiplodia theobromae (Botryodiplodia theobromae)",
        severity_level="Critical Risk",
        badge_color="#991B1B",
        accent_bg="#FEF2F2",
        summary=(
            "Progressive drying and death of twigs from the tip downward, turning leaves "
            "brown and scorched while vascular tissues darken internally."
        ),
        visual_symptoms=[
            "Leaves scorch, turn dark brown, and curl inward while remaining attached to dying twigs.",
            "Discoloration progresses from the leaf tip and margins toward the petiole.",
            "Accompanied on woody shoots by bark darkening and gum exudation.",
        ],
        favorable_conditions="Drought stress, sunscald, nutrient deficiency, or entry through pruning wounds in warm weather.",
        management_steps=[
            "Prune affected shoots 15-20 cm below the dead margin into healthy green wood.",
            "Seal large pruning cuts with fungicidal paste (e.g., copper oxychloride paste).",
            "Improve tree vigor with balanced fertilization and steady irrigation.",
        ],
        prevention_tips=[
            "Avoid water stress and sunburn on young trunks.",
            "Disinfect pruning tools and protect fresh wounds immediately after pruning.",
        ],
    ),
    "Gall Midge": DiseaseProfile(
        name="Gall Midge",
        category="Insect Pest Damage",
        causal_agent="Procontarinia matteiana (Mango Leaf Gall Midge)",
        severity_level="Moderate Risk",
        badge_color="#D97706",
        accent_bg="#FFFBEB",
        summary=(
            "Small flies whose larvae feed inside young mango leaves, inducing raised wart-like "
            "galls that distort foliage and reduce photosynthetic efficiency."
        ),
        visual_symptoms=[
            "Small, raised pimple- or wart-like circular galls protruding on the leaf surface.",
            "Brownish or darkened exit holes on older galls after adult emergence.",
            "Severe infestations cause leaf curling, distortion, and premature drop.",
        ],
        favorable_conditions="Synchronized new leaf flushes in humid, warm conditions.",
        management_steps=[
            "Prune and destroy heavily galled young shoots before adults emerge.",
            "Apply neem-based formulations or extension-recommended systemic treatments at early flush stage if severe.",
            "Use yellow sticky traps in nurseries to monitor adult midge flights.",
        ],
        prevention_tips=[
            "Encourage parasitic wasps by minimizing unnecessary broad-spectrum pesticide sprays.",
            "Maintain clean orchard sanitation around young flush canopies.",
        ],
    ),
    "Healthy": DiseaseProfile(
        name="Healthy",
        category="Healthy Foliage",
        causal_agent="No pathogen or pest detected",
        severity_level="Optimal Health",
        badge_color="#15803D",
        accent_bg="#F0FDF4",
        summary=(
            "Vibrant, intact mango leaf showing uniform chlorophyll coloration, smooth venation, "
            "and absence of necrotic lesions, fungal coatings, or pest injury."
        ),
        visual_symptoms=[
            "Deep uniform green lamina with clear, intact midrib and lateral veins.",
            "Smooth, unbroken leaf margins without cuts, galls, or water-soaked spots.",
            "Clean upper and lower surfaces free of powdery or sooty residue.",
        ],
        favorable_conditions="Balanced nutrition, well-drained soil, adequate sunlight, and good canopy airflow.",
        management_steps=[
            "No curative intervention required; continue routine orchard monitoring.",
            "Maintain scheduled irrigation and soil-test-guided NPK and micronutrient nutrition.",
        ],
        prevention_tips=[
            "Conduct weekly visual scouting of new flushes for early signs of stress or pests.",
            "Perform light annual canopy pruning after harvest to sustain airflow.",
        ],
    ),
    "Powdery Mildew": DiseaseProfile(
        name="Powdery Mildew",
        category="Fungal Disease",
        causal_agent="Oidium mangiferae (Pseudoidium anacardii)",
        severity_level="High Risk",
        badge_color="#EA580C",
        accent_bg="#FFF7ED",
        summary=(
            "Superficial white-to-grayish powdery fungal growth covering young leaves, panicles, "
            "and fruitlets, causing distortion and heavy blossom/fruit drop."
        ),
        visual_symptoms=[
            "Dusty white or pale gray powdery patches across upper and lower leaf surfaces.",
            "Affected young leaves often curl, twist, or turn purplish-brown as tissue ages.",
            "Conidia spread rapidly across adjacent tender leaves and flower panicles.",
        ],
        favorable_conditions="Cool nights, warm days, high morning humidity, and dry cloudy weather without heavy rain.",
        management_steps=[
            "Apply wettable sulfur or registered mildew-specific fungicides at first sign on panicles or young flushes.",
            "Rotate fungicide modes of action to avoid resistance during repeated sprays.",
            "Avoid spraying sulfur during extreme midday heat (>32 C) to prevent leaf scorch.",
        ],
        prevention_tips=[
            "Prune dense internal branches to increase sunlight penetration and airflow.",
            "Scout closely during pre-bloom and flowering periods.",
        ],
    ),
    "Sooty Mould": DiseaseProfile(
        name="Sooty Mould",
        category="Secondary Fungal Coating",
        causal_agent="Capnodium / Meliola spp. (on sap-sucking insect honeydew)",
        severity_level="Moderate Risk",
        badge_color="#B45309",
        accent_bg="#FFFBEB",
        summary=(
            "Dark velvety black fungal film growing on sugary honeydew excreted by sap-sucking "
            "insects (hoppers, aphids, scale, mealybugs), blocking sunlight from photosynthesis."
        ),
        visual_symptoms=[
            "Thin to thick black, soot-like powdery or papery coating on the upper leaf surface.",
            "Black film can often be rubbed or peeled away, revealing green tissue underneath.",
            "Usually accompanied by mango hoppers, mealybugs, scale insects, or ants.",
        ],
        favorable_conditions="High populations of honeydew-producing insects in shaded, humid canopies.",
        management_steps=[
            "Control the underlying sap-sucking pests (mango hoppers, scales, mealybugs) first.",
            "Wash foliage with horticultural oil or mild insecticidal soap/starch spray to loosen the black crust.",
            "Prune overcrowded interior shoots to boost light and air circulation.",
        ],
        prevention_tips=[
            "Control ant trails climbing trunks, as ants protect honeydew-producing insects.",
            "Monitor undersides of leaves early in warm dry spells for scale and hopper buildup.",
        ],
    ),
}


def get_disease_profile(class_name: str) -> DiseaseProfile:
    """Return the agronomic profile for a predicted class, with safe fallback."""
    if class_name in DISEASE_PROFILES:
        return DISEASE_PROFILES[class_name]
    return DiseaseProfile(
        name=class_name,
        category="Classification Result",
        causal_agent="N/A",
        severity_level="Review Recommended",
        badge_color="#475569",
        accent_bg="#F8FAFC",
        summary=f"Model prediction: {class_name}.",
        visual_symptoms=["Consult an orchard specialist for detailed field confirmation."],
        favorable_conditions="Varies by local climate and cultivar.",
        management_steps=["Inspect nearby foliage and record symptom progression."],
        prevention_tips=["Maintain routine orchard hygiene and balanced nutrition."],
    )
