from phi.agent import Agent
from phi.model.groq import Groq

content_agent = Agent(
    name="Weather Content Agent",
    role="Generate clear professional weather reports",
    model=Groq(id="llama-3.3-70b-versatile"),
    instructions=[
        "Write a professional weather summary.",
        "Avoid markdown symbols.",
        "Use clear sentences."
    ]
)
