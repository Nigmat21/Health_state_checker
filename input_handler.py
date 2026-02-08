def sport(level):
    level = level.strip().lower()    
    if level == "да":
        return "active"
    elif level == "нет":
        return "inactive"
    return None


def normalize(value,low,high):
    if value < low:
        return "low"
    elif value <= high:
        return "normal"
    else:
        return "high"

def build_condition(hours,stress,fatigue,meals,sport_input):
    condition = {}
    condition["sleep"] = normalize(hours,6,8)
    condition["stress"] = normalize(stress,5,8)
    condition["fatigue"] = normalize(fatigue,5,8)    
    condition["meal"] = normalize(meals,2,4)
    condition["sport"] = sport(sport_input)

    return condition


