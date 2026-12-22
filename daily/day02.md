# Day 02 - Set Up and Make Your First LLM Call

## What I Learned
- Created a Python virtual environment.
- Installed LangChain, LangChain-Groq and python-dotenv.
- Connected my Python project to Groq API.
- Learned how system messages change AI response styles.
- Experimented with temperature 0 and temperature 1.

## Challenge
I asked the same question to an LLM using three different system messages:

1. Patient Teacher
2. Strict Examiner
3. Friendly Cricket Explainer

Question: Explain how photosynthesis works.

I also compared the responses at temperature 0 and temperature 1.

## Observations

### System Message Experiment
- Patient Teacher: Explained the concept in simple, beginner-friendly language.
- Strict Examiner: Provided a precise and scientific explanation.
- Friendly Cricket Explainer: Used cricket analogies to explain photosynthesis creatively.

### Temperature Experiment
- Temperature 0: The responses were more focused and predictable.
- Temperature 1: The responses were more varied, descriptive and creative.

## Key Takeaway

System messages help control the personality, tone and style of an LLM.

Temperature influences the randomness and creativity of its responses.

Today I successfully made my first LLM call using LangChain and Groq!

#14DaysOfAIAgents
