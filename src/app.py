"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
from pathlib import Path

app = FastAPI(title="Mergington High School API",
              description="API for viewing and signing up for extracurricular activities")

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# In-memory activity database
activities = {
    "Chess Club": {
           "description": "Learn strategies and compete in chess tournaments",
           "schedule": "Fridays, 3:30 PM - 5:00 PM",
           "max_participants": 12,
           "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
       },
       "Programming Class": {
           "description": "Learn programming fundamentals and build software projects",
           "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
           "max_participants": 20,
           "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
       },
       "Gym Class": {
           "description": "Physical education and sports activities",
           "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
           "max_participants": 30,
           "participants": ["john@mergington.edu", "olivia@mergington.edu"]
       },
       "Soccer Team": {
           "description": "Practice and compete in soccer matches against other schools",
           "schedule": "Tuesdays and Thursdays, 4:00 PM - 5:30 PM",
           "max_participants": 22,
           "participants": ["lucas@mergington.edu", "noah@mergington.edu"]
       },
       "Swimming Club": {
           "description": "Improve swimming techniques and compete in regional championships",
           "schedule": "Mondays and Wednesdays, 6:00 AM - 7:30 AM",
           "max_participants": 15,
           "participants": ["ava@mergington.edu", "liam@mergington.edu"]
       },
       "Art Club": {
           "description": "Explore painting, drawing, and mixed media techniques",
           "schedule": "Wednesdays, 3:30 PM - 5:00 PM",
           "max_participants": 18,
           "participants": ["mia@mergington.edu", "isabella@mergington.edu"]
       },
       "Drama Club": {
           "description": "Rehearse and perform theatrical plays and musicals",
           "schedule": "Tuesdays and Thursdays, 3:30 PM - 5:00 PM",
           "max_participants": 25,
           "participants": ["ethan@mergington.edu", "charlotte@mergington.edu"]
       },
       "Math Olympiad": {
           "description": "Prepare for and compete in math competitions at regional and national levels",
           "schedule": "Fridays, 2:00 PM - 3:30 PM",
           "max_participants": 10,
           "participants": ["amelia@mergington.edu", "james@mergington.edu"]
       },
       "Debate Club": {
           "description": "Develop critical thinking and public speaking skills through competitive debate",
           "schedule": "Mondays, 3:30 PM - 5:00 PM",
           "max_participants": 16,
           "participants": ["harper@mergington.edu", "benjamin@mergington.edu"]
       },
       "Basketball Team": {
           "description": "Practice basketball fundamentals and compete in interschool tournaments",
           "schedule": "Mondays and Wednesdays, 4:00 PM - 5:30 PM",
           "max_participants": 15,
           "participants": ["tyler@mergington.edu", "mason@mergington.edu"]
       },
       "Tennis Club": {
           "description": "Learn and improve tennis skills with coached practice sessions",
           "schedule": "Tuesdays and Thursdays, 4:00 PM - 5:00 PM",
           "max_participants": 12,
           "participants": ["grace@mergington.edu", "henry@mergington.edu"]
       },
       "Volleyball Team": {
           "description": "Train and compete in volleyball matches at regional level",
           "schedule": "Wednesdays and Fridays, 3:30 PM - 5:00 PM",
           "max_participants": 18,
           "participants": ["chloe@mergington.edu", "jackson@mergington.edu"]
       },
       "Track and Field": {
           "description": "Train in running, jumping, and throwing events for athletic competitions",
           "schedule": "Tuesdays and Thursdays, 3:30 PM - 5:00 PM",
           "max_participants": 25,
           "participants": ["aiden@mergington.edu", "lily@mergington.edu"]
       },
       "Photography Club": {
           "description": "Learn photography techniques, editing, and visual storytelling",
           "schedule": "Thursdays, 3:30 PM - 5:00 PM",
           "max_participants": 15,
           "participants": ["zoe@mergington.edu", "sebastian@mergington.edu"]
       },
       "Music Band": {
           "description": "Play instruments, rehearse, and perform in school concerts and events",
           "schedule": "Mondays and Wednesdays, 3:30 PM - 5:00 PM",
           "max_participants": 20,
           "participants": ["aria@mergington.edu", "elijah@mergington.edu"]
       },
       "Creative Writing Club": {
           "description": "Explore fiction, poetry, and storytelling through guided writing workshops",
           "schedule": "Fridays, 3:30 PM - 5:00 PM",
           "max_participants": 14,
           "participants": ["scarlett@mergington.edu", "logan@mergington.edu"]
       },
       "Science Olympiad": {
           "description": "Prepare for and compete in science competitions covering biology, chemistry, and physics",
           "schedule": "Tuesdays and Thursdays, 3:30 PM - 5:00 PM",
           "max_participants": 15,
           "participants": ["nora@mergington.edu", "owen@mergington.edu"]
       },
       "Robotics Club": {
           "description": "Design, build, and program robots to compete in regional robotics challenges",
           "schedule": "Wednesdays and Fridays, 3:30 PM - 5:30 PM",
           "max_participants": 18,
           "participants": ["luna@mergington.edu", "levi@mergington.edu"]
       },
       "Philosophy Club": {
           "description": "Explore philosophical ideas, ethical dilemmas, and critical thinking through discussion",
           "schedule": "Mondays, 3:30 PM - 5:00 PM",
           "max_participants": 12,
           "participants": ["aurora@mergington.edu", "mateo@mergington.edu"]
       },
       "Geography Bee": {
           "description": "Study world geography, cultures, and compete in geography spelling bee events",
           "schedule": "Fridays, 2:00 PM - 3:30 PM",
           "max_participants": 10,
           "participants": ["penelope@mergington.edu", "julian@mergington.edu"]
       },
       "Astronomy Club": {
           "description": "Observe celestial objects, study space science, and attend stargazing events",
           "schedule": "Fridays, 6:00 PM - 8:00 PM",
           "max_participants": 14,
           "participants": ["ellie@mergington.edu", "ezra@mergington.edu"]
       }
}


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]

    # Validate student is not already signed up
    if email in activity["participants"]:
        raise HTTPException(status_code=400, detail="Student already signed up for this activity")

    # Add student
    activity["participants"].append(email)
    return {"message": f"Signed up {email} for {activity_name}"}

@app.delete("/activities/{activity_name}/signup")
def remove_from_activity(activity_name: str, email: str):
    """Remove a student from an activity"""
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")
    activity = activities[activity_name]
    if email not in activity["participants"]:
        raise HTTPException(status_code=404, detail="Student not signed up for this activity")
    activity["participants"].remove(email)
    return {"message": f"Removed {email} from {activity_name}"}
