from flask import Flask,request,jsonify,render_template
import requests
import time
import os
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

app=Flask(__name__) # create Flask app instance

OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL")
# Home route to render index.html
@app.route('/')
def index():
    return render_template('index.html')

#  Endpoint to handle chat messages
@app.route('/chat',methods=['POST'])
def chat():
    user_input=request.json.get('message')
    print(f'Received msg: {user_input}')
    response=get_gpt_response(user_input)
    print(f'GPT-3 response: {response}')

    return jsonify({'response':response})

#function to get response from GPT-3.5-turbo-16k model
def get_gpt_response(user_input,retry_count=3):
    headers={
        'Authorization':f'Bearer {OPENAI_API_KEY}', #auth header with api key
        'Content-Type':'application/json'  
        }
    data={
        'model':OPENAI_MODEL, #model name
        'messages':[{'role':'user','content':user_input}], #user input message
        'max_tokens':150 #limit response limit
    }

    #attempt to get a response from api ,with retries on failure
    for attempt in range(retry_count):
        response=requests.post('https://api.openai.com/v1/chat/completions',headers=headers,json=data) #post request to openai api
        if response.status_code==200: #successful response
            try:
                return response.json()['choices'][0]['message']['content'] #extract and return content
            except (KeyError,IndexError) as e:
                print(f'Error parsing response json: {e}')
                print(f'Response json: {response.json()}')
                print('An error occurred while processing the request from OpenAI.')
        elif response.status_code==429: #rate limit error
            print(f'Request to OpenAI failed with status code: {response.status_code}')
            if attempt < retry_count - 1:
                print('Retrying...')
                time.sleep(2 ** attempt)  # Exponential backoff
            else:
                print('You have exceeded your current quota. Check the billing section.')
        else: #other errors
            print(f'Request to OpenAI failed with status code: {response.status_code}')
            print(f'Response text: {response.text}')
            return 'An error occurred while communicating with OpenAI.'
        
# Run the Flask app
if __name__=='__main__':
    app.run(debug=True) #run the flask app in debug mode