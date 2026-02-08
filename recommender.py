from state_analyzer import analyzer

def recommend(condition,main_state):
    recommendation = []
   
    if main_state == "exhausted":
        recommendation = ["спите больше", "отдыхайте", "уменьшите нагрузку"]
    elif main_state == "overloaded":
        recommendation = ["релакс", "медитация", "уменьшите стресс"]
    elif main_state == "motivated":
        recommendation = ["поддерживайте активность","добавьте легкую физическую нагрузку"]
    elif main_state == "stable":
        recommendation = ["поддерживайте привычный режим"]
    else:   
        recommendation.append("поддерживайте привычный режим")

    #Дополнительные советы
    if condition["meal"] == "low":
        recommendation.append("Поешьте нормально")
    if condition["meal"] == "high":
        recommendation.append("Не переедайте")
    if condition["sport"] == "inactive":
        recommendation.append("Больше двигайтесь")

    return recommendation