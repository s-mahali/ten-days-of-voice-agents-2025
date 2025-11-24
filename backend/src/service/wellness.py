import os
import json
import logging
logger = logging.getLogger("wellness")
WELLNESS_LOG_FILE = "wellness_log.json"
def load_wellness_history() -> list:
    """Load previous wellness check-ins from JSON file."""
    if os.path.exists(WELLNESS_LOG_FILE):
        try:
            with open(WELLNESS_LOG_FILE, "r") as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Error loading wellness history: {e}")   
            return [] 
    return []    


def save_wellness_entry(entry: dict):
    """Save a new wellness check-in entry to JSON file."""
    history = load_wellness_history()
    history.append(entry)
    
    try:
        with open(WELLNESS_LOG_FILE, "w") as f:
            json.dump(history, f, indent=2)
        logger.info(f"Wellness entry saved: {entry}")
        
    except Exception as e:
        logger.error(f"Error saving wellness history: {e}")
        
        
def get_previous_checkin_context() -> str:
    """Generate context string from previous check-ins for the agent."""               
    history = load_wellness_history(); 
    
    if not history:
        return "This is the user's first check-in with you."
    
    #Get the most recent check-in 
    last_entry = history[-1]
    context = f"Previous check-in was on {last_entry['date']}"
    context += f"They reported feeling {last_entry['mood']}"
    
    if last_entry.get('objectives'):
        objectives = ', '.join(last_entry['objectives'])
        context += f"Their goals were: {objectives}."
        
    if last_entry.get('energy_level'):
        context += f"Their energy level was {last_entry['energy_level']}. "
    #if there are multiple check-ins, identify patterns
    if len(history) >=2:
        recent_moods = [entry.get('mood', '')for entry in history[-3:]]
        context += f"Recent mood pattern: {', '.join(recent_moods)}"
    
    return context    
            