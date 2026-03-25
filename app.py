from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "secretkey"   

filename = "users.txt"





@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        card = request.form["card"]
        pin = request.form["pin"]

        file = open(filename, "r")
        users = file.readlines()
        file.close()

        for user in users:
            data = user.strip().split(",")
            if data[0] == card and data[1] == pin:
                session["card"] = card
                session["balance"] = int(data[2])
                return redirect("/dashboard")

        return "Invalid Card or PIN"

    return render_template("login.html")





@app.route("/dashboard")
def dashboard():
    if "card" not in session:
        return redirect("/")

    return render_template("dashboard.html", balance=session["balance"])









@app.route("/withdraw", methods=["GET", "POST"])
def withdraw():
    if "card" not in session:
        return redirect("/")

    if request.method == "POST":
        amount = int(request.form["amount"])

        if amount <= session["balance"]:
            session["balance"] -= amount

            # Update file
            file = open(filename, "r")
            users = file.readlines()
            file.close()

            for i in range(len(users)):
                data = users[i].strip().split(",")
                if data[0] == session["card"]:
                    users[i] = data[0] + "," + data[1] + "," + str(session["balance"]) + "\n"

            file = open(filename, "w")
            file.writelines(users)
            file.close()

            return redirect("/dashboard")

        else:
            return "Insufficient Balance"

    return render_template("withdraw.html")










@app.route("/change_pin", methods=["GET", "POST"])
def change_pin():
    if "card" not in session:
        return redirect("/")

    if request.method == "POST":
        old_pin = request.form["old_pin"]
        new_pin = request.form["new_pin"]

        file = open(filename, "r")
        users = file.readlines()
        file.close()

        for i in range(len(users)):
            data = users[i].strip().split(",")
            if data[0] == session["card"] and data[1] == old_pin:
                users[i] = data[0] + "," + new_pin + "," + data[2] + "\n"

                file = open(filename, "w")
                file.writelines(users)
                file.close()

                return redirect("/dashboard")

        return "Wrong Old PIN"

    return render_template("change_pin.html")








@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")







if __name__ == "__main__":
    app.run(debug=True)








