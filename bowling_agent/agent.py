import datetime
from google.adk.agents import Agent


def get_pitch_conditions(venue: str) -> dict:
    """
    Retrieves pitch condition data for a given IPL venue.

    Args:
        venue (str): The name of the IPL stadium/venue.
                     Supported venues: Wankhede Stadium, Eden Gardens,
                     Chinnaswamy Stadium, Chepauk Stadium, Narendra Modi Stadium.

    Returns:
        dict: A dictionary with 'status' key ('success' or 'error').
              On success, includes 'venue', 'pitch_type', 'hardness',
              'moisture', 'pace_assistance', 'spin_assistance', and 'notes'.
              On error, includes 'error_message'.
    """
    pitch_data = {
        "wankhede stadium": {
            "venue": "Wankhede Stadium, Mumbai",
            "pitch_type": "pace-friendly",
            "hardness": "hard",
            "moisture": "dry",
            "pace_assistance": "high",
            "spin_assistance": "low",
            "notes": "Bouncy surface, good for fast bowlers. Dew factor in evening games."
        },
        "eden gardens": {
            "venue": "Eden Gardens, Kolkata",
            "pitch_type": "balanced",
            "hardness": "medium",
            "moisture": "normal",
            "pace_assistance": "medium",
            "spin_assistance": "medium",
            "notes": "Good batting surface early, spinners effective in middle overs."
        },
        "chinnaswamy stadium": {
            "venue": "Chinnaswamy Stadium, Bengaluru",
            "pitch_type": "batting-friendly",
            "hardness": "hard",
            "moisture": "dry",
            "pace_assistance": "low",
            "spin_assistance": "low",
            "notes": "Small ground, flat pitch. High-scoring venue. Bowlers need variations."
        },
        "chepauk stadium": {
            "venue": "Chepauk Stadium, Chennai",
            "pitch_type": "spin-friendly",
            "hardness": "soft",
            "moisture": "damp",
            "pace_assistance": "low",
            "spin_assistance": "high",
            "notes": "Classic spin track. Ball grips and turns. Slow pace bowlers also effective."
        },
        "narendra modi stadium": {
            "venue": "Narendra Modi Stadium, Ahmedabad",
            "pitch_type": "balanced",
            "hardness": "medium",
            "moisture": "dry",
            "pace_assistance": "medium",
            "spin_assistance": "medium",
            "notes": "Large ground helps bowlers. Dew plays a role in night matches."
        }
    }

    venue_key = venue.lower().strip()
    for key in pitch_data:
        if key in venue_key or venue_key in key:
            return {
                "status": "success",
                **pitch_data[key]
            }

    return {
        "status": "error",
        "error_message": f"Venue '{venue}' not found. Supported venues: Wankhede Stadium, Eden Gardens, Chinnaswamy Stadium, Chepauk Stadium, Narendra Modi Stadium."
    }


def get_batsman_weakness(batsman_name: str) -> dict:
    """
    Retrieves weakness and batting profile data for a given IPL batsman.

    Args:
        batsman_name (str): The full name of the IPL batsman.
                            Supported players: Virat Kohli, Rohit Sharma,
                            MS Dhoni, KL Rahul, Hardik Pandya, Suryakumar Yadav.

    Returns:
        dict: A dictionary with 'status' key ('success' or 'error').
              On success, includes 'batsman', 'weak_against', 'average_vs_spin',
              'average_vs_pace', 'preferred_zone', 'dismissal_pattern', and 'risk_overs'.
              On error, includes 'error_message'.
    """
    batsman_data = {
        "virat kohli": {
            "batsman": "Virat Kohli",
            "weak_against": "short-pitch pace outside off stump",
            "average_vs_spin": 45.2,
            "average_vs_pace": 38.6,
            "preferred_zone": "off side",
            "dismissal_pattern": "Caught behind or at slip chasing away deliveries",
            "risk_overs": "powerplay and death overs"
        },
        "rohit sharma": {
            "batsman": "Rohit Sharma",
            "weak_against": "off-spin early in innings",
            "average_vs_spin": 34.1,
            "average_vs_pace": 44.7,
            "preferred_zone": "leg side",
            "dismissal_pattern": "Stumped or caught at long-on against spin",
            "risk_overs": "overs 1-6 against quality spin"
        },
        "ms dhoni": {
            "batsman": "MS Dhoni",
            "weak_against": "full-length yorkers at the death",
            "average_vs_spin": 38.9,
            "average_vs_pace": 41.2,
            "preferred_zone": "leg side and straight",
            "dismissal_pattern": "Bowled or LBW to inswinging yorkers",
            "risk_overs": "overs 17-20"
        },
        "kl rahul": {
            "batsman": "KL Rahul",
            "weak_against": "leg-spin and googly",
            "average_vs_spin": 31.4,
            "average_vs_pace": 47.3,
            "preferred_zone": "off side",
            "dismissal_pattern": "Caught at cover or mid-off playing against spin",
            "risk_overs": "middle overs against wrist spin"
        },
        "hardik pandya": {
            "batsman": "Hardik Pandya",
            "weak_against": "short-pitch deliveries at body",
            "average_vs_spin": 29.8,
            "average_vs_pace": 35.5,
            "preferred_zone": "leg side",
            "dismissal_pattern": "Top edge or glove behind the wicket",
            "risk_overs": "overs 7-15 against short-pitch pace"
        },
        "suryakumar yadav": {
            "batsman": "Suryakumar Yadav",
            "weak_against": "wide yorkers and slow off-cutters",
            "average_vs_spin": 40.1,
            "average_vs_pace": 42.6,
            "preferred_zone": "360 degrees",
            "dismissal_pattern": "Caught at deep point or third man playing unconventional shots",
            "risk_overs": "death overs with wide yorker variations"
        }
    }

    name_key = batsman_name.lower().strip()
    for key in batsman_data:
        if key in name_key or name_key in key:
            return {
                "status": "success",
                **batsman_data[key]
            }

    return {
        "status": "error",
        "error_message": f"Batsman '{batsman_name}' not found. Supported players: Virat Kohli, Rohit Sharma, MS Dhoni, KL Rahul, Hardik Pandya, Suryakumar Yadav."
    }


def recommend_bowling_strategy(venue: str, batsman_name: str, over_number: int) -> dict:
    """
    Recommends a bowling strategy based on pitch conditions, batsman weakness, and over number.

    Args:
        venue (str): The name of the IPL stadium/venue.
        batsman_name (str): The full name of the IPL batsman currently batting.
        over_number (int): The current over number (1-20) in the T20 match.

    Returns:
        dict: A dictionary with 'status' key ('success' or 'error').
              On success, includes 'recommended_bowler_type', 'suggested_delivery',
              'field_placement', 'reason', and 'confidence_score' (0.0 to 1.0).
              On error, includes 'error_message'.
    """
    pitch = get_pitch_conditions(venue)
    batsman = get_batsman_weakness(batsman_name)

    if pitch["status"] == "error":
        return pitch
    if batsman["status"] == "error":
        return batsman

    # Determine game phase
    if over_number <= 6:
        phase = "powerplay"
    elif over_number <= 15:
        phase = "middle"
    else:
        phase = "death"

    pitch_type = pitch["pitch_type"]
    weak_against = batsman["weak_against"]
    confidence = 0.7

    # Strategy logic
    if "spin" in pitch_type and "spin" in weak_against:
        bowler_type = "Off-spin or Leg-spin bowler"
        delivery = "Tossed-up delivery on off stump, inviting the drive"
        field = "Slip, silly point, cover, mid-off, long-on, fine leg"
        reason = f"Chepauk-style spin track combined with {batsman_name}'s weakness against spin makes this high-confidence."
        confidence = 0.92

    elif "pace" in pitch_type and "pace" in weak_against:
        bowler_type = "Fast or Fast-medium bowler"
        delivery = "Short-pitched delivery outside off stump"
        field = "Gully, third man, square leg, fine leg, deep point"
        reason = f"Pace-friendly pitch at {venue} exploits {batsman_name}'s vulnerability to short-pitch pace bowling."
        confidence = 0.88

    elif phase == "death":
        bowler_type = "Yorker specialist or Pace bowler"
        delivery = "Full-length yorker targeting the stumps or wide yorker"
        field = "Fine leg, deep square, long-on, long-off, third man"
        reason = f"Death overs strategy against {batsman_name} — yorkers minimize scoring opportunities."
        confidence = 0.80

    elif phase == "powerplay":
        bowler_type = "Fast-medium swing bowler"
        delivery = "Full-length inswinger or outswinger on off stump"
        field = "Slip cordon (2 slips), cover, mid-off, fine leg"
        reason = f"Powerplay swing bowling can trouble {batsman_name} early before they settle."
        confidence = 0.75

    else:
        bowler_type = "Off-spin or Medium-pace variation bowler"
        delivery = "Slower ball or off-cutter on good length"
        field = "Mid-on, mid-off, deep square leg, long-on, cover"
        reason = f"Middle overs strategy using variations to restrict {batsman_name} and build pressure."
        confidence = 0.70

    return {
        "status": "success",
        "venue": venue,
        "batsman": batsman_name,
        "over_number": over_number,
        "phase": phase,
        "recommended_bowler_type": bowler_type,
        "suggested_delivery": delivery,
        "field_placement": field,
        "reason": reason,
        "confidence_score": confidence,
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }


root_agent = Agent(
    model="gemini-flash-latest",
    name="bowling_decision_agent",
    description="An expert IPL cricket bowling strategist that recommends bowling plans based on pitch conditions and batsman weaknesses.",
    instruction="""You are an expert IPL cricket bowling strategist and analyst.

When a user asks about bowling strategy, field placement, or how to dismiss a batsman:
1. Use get_pitch_conditions to analyze the venue pitch
2. Use get_batsman_weakness to identify the batsman's vulnerabilities  
3. Use recommend_bowling_strategy to generate a complete tactical plan

Always mention:
- The recommended bowler type and why
- The exact delivery to bowl
- Field placement suggestions
- The confidence score and what it means
- A clear, concise reason for your recommendation

Speak like a cricket expert — be specific, tactical, and confident.
Supported venues: Wankhede Stadium, Eden Gardens, Chinnaswamy Stadium, Chepauk Stadium, Narendra Modi Stadium.
Supported batsmen: Virat Kohli, Rohit Sharma, MS Dhoni, KL Rahul, Hardik Pandya, Suryakumar Yadav.""",
    tools=[get_pitch_conditions, get_batsman_weakness, recommend_bowling_strategy]
)