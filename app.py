# from flask import Flask

# #WSGI application
# app = Flask(__name__)

# #decorator
# @app.route('/')
# def welcome():
#     return "Welcome to Flask! This is a  web application."

# @app.route('/members')
# def members():
#     return "Welcome to the members area!"


# if __name__ == "__main__":
#     app.run(debug=True)


###Bhuilding url dynamically
# variable rules and url building

# from flask import Flask, redirect, url_for

# app = Flask(__name__)

# @app.route('/')
# def welcome():
#     return "Welcome to my youtube channel!"

# @app.route('/success/<int:score>')
# def success(score):
#     return "<html><body><h1>The result is passed</h1></body></html>"

# @app.route('/fail/<int:score>')
# def fail(score):
#     return "The person has failed and the marks is "+ str(score)

# @app.route('/results/<int:marks>')
# def results(marks): 
#     result = ""
#     if marks < 50:
#         result= 'fail'
#     else:
#         result= 'success'
#     return redirect(url_for(result, score=marks))


# if __name__ == '__main__':
#     app.run(debug=True)