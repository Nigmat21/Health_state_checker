from flask import Flask,render_template,request
from input_handler import build_condition
from state_analyzer import analyzer
from recommender import recommend

app = Flask(__name__)

@app.route('/',methods=["GET","POST"])
def index():
    recommendations = []
    main_state = None
    error_message = None

    if request.method == "POST":
        required_fields = ["sleep","stress","fatigue","meals","sport"]
        for field in required_fields:
            if field not in request.form:
                error_message = f"Не заполнено поле : {field}"
                return render_template("index.html", state = None, recs = [], error = error_message)

        try:
            sleep = int(request.form["sleep"])
            stress = int(request.form["stress"])
            fatigue = int(request.form["fatigue"])
            meals = int(request.form["meals"])
            sport = request.form["sport"]

            #Проверяем заполнен ли sport правильно
            if sport.lower() not in ["да","нет"]:
                raise ValueError("sport должен быть да\нет")
        except ValueError:
            error_message = "Пожалуйста,заполните все поля корректно"
            return render_template("index.html",state = None, recs = [], error = error_message)
        
        #Обработка функциями
        condition = build_condition(sleep,stress,fatigue,meals,sport)
        main_state = analyzer(condition)
        recommendations = recommend(condition,main_state)

    return render_template("index.html",state = main_state, recs = recommendations)

if __name__ == "__main__":
    app.run(debug = True)