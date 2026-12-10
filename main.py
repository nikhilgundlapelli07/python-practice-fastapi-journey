# from fastapi import FastAPI

# app = FastAPI();

# @app.get("/lucky")
# def nikhil():
#    return {
#      "message": "lucky"
#    }
 

# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/student")
# def student():
#     return {
#         "name": "balu",
#         "course": "java",
#         "age": 35
#     }


# @app.get("/about me")
# def my():
#     return {
#         "name": "nikhil",
#         "age": "21",
#         "technology": "fastapi",
#         "city": "sircilla"
#     }



from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "Nikhil", "course": "Python"},
    {"id": 2, "name": "Rahul", "course": "Java"},
    {"id": 3, "name": "Arun", "course": "Python"},
    {"id": 4, "name": "Sricharan", "course": "Java"},
    {"id": 5, "name": "Kiran", "course": "SQL"}
]

@app.get("/students")
def get_students():
    return students
