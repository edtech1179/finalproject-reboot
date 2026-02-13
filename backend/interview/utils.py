from ai_tutor.utils import get_chat_response

def generate_interview_response(session, user_message_text):
    """
    Generate a response from the Interview Persona.
    """
    persona = session.persona
    resume_context = f"Candidate Resume: {session.resume.content}" if session.resume else "No resume provided."
    
    system_prompt = f"""
    You are {persona.name}, a {persona.role}.
    Your interview style is {persona.style}.
    {persona.prompt_template}
    
    Context:
    {resume_context}
    
    Conduct a realistic job interview. Ask one question at a time.
    Evalute the candidate's answers based on your persona.
    """
    
    messages = [
        {"role": "system", "content": system_prompt},
    ]
    
    # Add history
    history = session.messages.order_by('created_at')[:10]
    for msg in history:
        messages.append({"role": "user" if msg.sender == 'USER' else "assistant", "content": msg.content})
        
    messages.append({"role": "user", "content": user_message_text})
    
    return get_chat_response(messages)

def generate_interview_feedback(session):
    """
    Generate feedback after the interview session.
    """
    history_text = "\n".join([f"{msg.sender}: {msg.content}" for msg in session.messages.all()])
    
    prompt = f"""
    Analyze this interview session and provide detailed feedback.
    
    Interview Transcript:
    {history_text}
    
    Evaluate the candidate on the following criteria (1-10 scale):
    1. Technical Depth: Knowledge of concepts, accuracy, and depth of understanding.
    2. Communication Clarity: Ability to explain concepts clearly and concisely.
    3. Problem Solving: Approach to hypothetical scenarios or coding problems.

    Provide output in JSON format:
    {{
        "strengths": "...",
        "weaknesses": "...",
        "improvement_plan": "...",
        "technical_score": 0,
        "communication_score": 0,
        "problem_solving_score": 0,
        "expert_advice": "Specific advice from a senior engineer's perspective..."
    }}
    """
    
    messages = [{"role": "user", "content": prompt}]
    return get_chat_response(messages)
