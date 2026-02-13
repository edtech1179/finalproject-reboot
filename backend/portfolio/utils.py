from ai_tutor.utils import get_chat_response

def generate_resume_content(user_profile, user_skills):
    """
    Generate a markdown resume based on user profile and skills.
    """
    skills_text = ", ".join([sk.skill_block.name for sk in user_skills])
    
    prompt = f"""
    You are a professional Career Coach.
    Create a polished Resume (in Markdown) for a {user_profile.career_goal} role.
    
    User Nickname: {user_profile.user.nickname}
    Career Goal: {user_profile.career_goal}
    Verified Skills: {skills_text}
    Preferences/Interests: {user_profile.preferences}
    
    The resume should have these sections:
    1. Professional Summary
    2. Technical Skills (highlighting the verified skills)
    3. Project Experience (suggesting potential projects based on skills)
    4. Education (Placeholder)
    
    Keep it professional and encouraging.
    """
    
    messages = [{"role": "user", "content": prompt}]
    return get_chat_response(messages)

def generate_startup_item(user_profile, user_skills, title):
    """
    Generate a Business Model Canvas and Tech Stack Plan.
    """
    skills_text = ", ".join([sk.skill_block.name for sk in user_skills])
    
    prompt = f"""
    You are a Startup Consultant and Tech CTO.
    The user wants to build a startup titled: "{title}".
    
    User Skills: {skills_text}
    User Preferences: {user_profile.preferences}
    
    Please provide ONLY a valid JSON response with the following structure:
    {{
        "business_model_canvas": {{
            "value_proposition": "...",
            "customer_segments": "...",
            "revenue_streams": "..."
        }},
        "tech_stack_plan": "Markdown description of how to build this using {skills_text}..."
    }}
    """
    
    messages = [{"role": "user", "content": prompt}]
    # Note: In production, enforce JSON mode or parse carefully.
    return get_chat_response(messages)
