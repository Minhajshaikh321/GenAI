# GenAI Chat Application

A simple GenAI chatbot built using Flask, Openai API, and gpt-4o-mini model.
Users can send a message through a web UI, and the backend communicates with the OpenRouter API to generate responses.

# Technologies Used

Python 3.10
Flask
OpenAI API

## Features
- Flask backend `/chat` endpoint  
- Sends user text to OpenAI API  
- Returns chatbot response  
- Includes retry logic (handles rate limits - 429 errors)  
- Clean JSON-based API  
- Easy to connect with any frontend (HTML/JS, React, Flutter, Android)

# Summary of Flow

1. **User sends a text message** from frontend  
2. **Flask receives it** at `/chat`  
3. Flask calls **get_gpt_response()**  
4. Function sends request to **OpenAI API (gpt-4o-mini)**  
5. OpenAI **returns generated answer**  
6. Flask **responds with JSON**  
7. Frontend **shows the AI message**

