import requests
import matplotlib.pyplot as plt

URL="http://localhost:8000/students.json"

def fetch_students():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print("Failed to fetch students from API:", e)
        exit()

    return data


def calulate_average(students):

    if len(students)==0:
        return 0
    
    scores=[]

    for student in students:
        scores.append(student["score"])

    average=sum(scores)/len(scores)
    return round(average,2)


def plot_scores(students,average):
    names=[]
    scores=[]
    for student in students:
        names.append(student["name"])
        scores.append(student["score"])

    plt.bar(names,scores,color="blue")
    plt.axhline(y=average,color="pink",linestyle="--",
                label=f"Average: {average}")
    plt.title("Student Test Scores")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.legend()
    plt.savefig("scores_chart.png")
    plt.show()


def main():
    students=fetch_students()

    for student in students:
        print(student["name"],student["score"])

    average=calulate_average(students)
    print("\nAverage Score ",average)

    plot_scores(students,average)

if __name__ == "__main__":
    main()