
def student_details(**kwargs):

    for key, value in kwargs.items():
        print(key, ":", value)


student_details(
    name="Sagar",
    age=24,
    course="Python",
    city="Pune",
    marks=85
)
