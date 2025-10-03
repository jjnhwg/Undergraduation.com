"""
AI Summary Generator
"""
import logging
import os
from datetime import datetime
from typing import Dict, Any, Optional
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

logger = logging.getLogger(__name__)

# Initialize OpenAI client
def get_openai_client():
    """Get OpenAI client with proper initialization"""
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        raise ValueError("OPENAI_API_KEY environment variable is not set")
    
    # Create a completely isolated client to avoid any global configuration issues
    import httpx
    http_client = httpx.Client(timeout=30.0)
    
    return OpenAI(
        api_key=api_key,
        http_client=http_client
    )

def generate_ai_summary(student_data: Dict[str, Any]) -> str:
    """Generate an AI summary based on student profile data using OpenAI"""
    try:
        # Prepare student information for AI
        student_info = _prepare_student_info(student_data)
        
        # Create prompt for AI
        prompt = f"""
        As an educational counselor, analyze this student's profile and provide a comprehensive, personalized summary that includes:
        1. Academic strengths and potential
        2. Career interests and academic focus
        3. Geographic preferences and lifestyle considerations
        4. Application status and engagement level
        5. Specific recommendations for college selection and application strategy
        
        Student Profile:
        {student_info}
        
        Please provide a detailed, personalized summary (2-3 paragraphs) that would help a counselor understand this student's needs and provide appropriate guidance. Be specific about their strengths, interests, and actionable recommendations.
        """
        
        # Get OpenAI client and call API
        client = get_openai_client()
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an experienced educational counselor who provides detailed, personalized guidance to students and their families about college selection and application strategy."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.7
        )
        
        return response.choices[0].message.content.strip()
        
    except Exception as e:
        logger.error(f"Error generating AI summary: {e}")
        # Fallback to basic summary if AI fails
        return _generate_fallback_summary(student_data)

def _prepare_student_info(student_data: Dict[str, Any]) -> str:
    """Prepare student data in a readable format for AI processing"""
    info_parts = []
    
    # Basic info
    name = student_data.get('name', 'Student')
    status = student_data.get('status', 'Exploring')
    school_year = student_data.get('school_year', 'Unknown')
    info_parts.append(f"Name: {name}")
    info_parts.append(f"Status: {status}")
    info_parts.append(f"School Year: {school_year}")
    
    # Academic performance
    gpa = student_data.get('gpa')
    if gpa:
        info_parts.append(f"GPA: {gpa}")
    
    # Test scores
    sat_score = student_data.get('sat_score')
    act_score = student_data.get('act_score')
    if sat_score:
        info_parts.append(f"SAT Score: {sat_score}")
    if act_score:
        info_parts.append(f"ACT Score: {act_score}")
    
    # Academic interests
    preferred_majors = student_data.get('preferred_majors', [])
    if preferred_majors:
        info_parts.append(f"Preferred Majors: {', '.join(preferred_majors)}")
    
    # Geographic preferences
    preferred_states = student_data.get('preferred_states', [])
    if preferred_states:
        info_parts.append(f"Preferred States: {', '.join(preferred_states)}")
    
    # Financial considerations
    tuition_budget = student_data.get('tuition_budget')
    if tuition_budget:
        info_parts.append(f"Tuition Budget: ${tuition_budget:,} annually")
    
    # Learning preferences
    class_size_preference = student_data.get('class_size_preference')
    if class_size_preference:
        info_parts.append(f"Class Size Preference: {class_size_preference}")
    
    # Engagement level
    last_active = student_data.get('last_active')
    if last_active:
        try:
            if hasattr(last_active, 'to_datetime'):
                last_active_dt = last_active.to_datetime()
            else:
                last_active_dt = last_active
            
            if isinstance(last_active_dt, datetime):
                now = datetime.now()
                if last_active_dt.tzinfo is not None:
                    last_active_dt = last_active_dt.replace(tzinfo=None)
                if now.tzinfo is not None:
                    now = now.replace(tzinfo=None)
                
                days_since_active = (now - last_active_dt).days
                info_parts.append(f"Last Active: {days_since_active} days ago")
        except Exception:
            pass
    
    # Tags for additional context
    tags = student_data.get('tags', [])
    if tags:
        info_parts.append(f"Tags: {', '.join(tags)}")
    
    return "\n".join(info_parts)

def _generate_fallback_summary(student_data: Dict[str, Any]) -> str:
    """Generate a basic summary if AI fails"""
    name = student_data.get('name', 'Student')
    status = student_data.get('status', 'Exploring')
    gpa = student_data.get('gpa')
    preferred_majors = student_data.get('preferred_majors', [])
    
    summary = f"{name} is currently {status.lower()} their college options."
    
    if gpa:
        summary += f" They have a GPA of {gpa}."
    
    if preferred_majors:
        if len(preferred_majors) == 1:
            summary += f" They are interested in {preferred_majors[0]}."
        else:
            majors_text = ', '.join(preferred_majors[:-1]) + f", and {preferred_majors[-1]}"
            summary += f" They are interested in {majors_text}."
    
    summary += " This student would benefit from personalized guidance on college selection and application strategy."
    
    return summary
