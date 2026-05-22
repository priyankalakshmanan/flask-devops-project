from flask import Flask
app=Flask(__name__)
@app.route('/')
def home():
    return 'Hello! Version 2 is deployed!'
    return 'Using Poll SCM'
if __name__=='__main__':
    app.run(host='0.0.0.0', port=5000)

