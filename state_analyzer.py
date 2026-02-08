def analyzer(condition):
    if condition["sleep"] == "low" and condition["fatigue"] == "high":
        return "exhausted"
    if condition["stress"] == "high" and condition["fatigue"] != "low":
        return "overloaded"
    if condition["stress"] == "low" and condition["sleep"] != "low":
        return "motivated"
    return "stable"