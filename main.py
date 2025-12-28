import logging
import sys

from base_prompt import base_prompts
import google.generativeai as genai

from dotenv import load_dotenv
import torch
import os

import pandas as pd
import numpy as np
from PIL import Image

load_dotenv()

logging.basicConfig(stream=sys.stdout, level=logging.ERROR)
logging.getLogger().addHandler(logging.StreamHandler(stream=sys.stdout))

base_prompt = base_prompts['base_prompt']
validate_answer = base_prompts['validate_answer']
image_path = base_prompts.get('image_path', None)

# Load the image if path is provided
model_image = None
if image_path and os.path.exists(image_path):
    try:
        model_image = Image.open(image_path)
        print(f"Successfully loaded image from {image_path}")
    except Exception as e:
        print(f"Warning: Failed to load image from {image_path}: {e}")

base_prompt = base_prompt + "\n Grade the following answer and explain the 6 scores one by one, step by step."

# Load dataset with encoding handling
try:
    dataset = pd.read_csv('data.csv', encoding='utf-8')
except UnicodeDecodeError:
    print("UTF-8 decoding failed for data.csv, trying latin-1 encoding...")
    dataset = pd.read_csv('data.csv', encoding='latin-1')

predict = []
true = []
records = [0 for i in range(len(dataset))]

model = "gemini-2.5-pro"
baseline = '3'

# Check if npy file exists and load it
npy_file = f'res_{model}_cot_structure_baseline{baseline}.npy'
if os.path.exists(npy_file):
    print(f"Loading existing results from {npy_file}")
    saved_data = torch.load(npy_file)
    predict = saved_data.get('predict', [])
    true = saved_data.get('true', [])
    records = saved_data.get('records', [])
    print(f"Loaded {len(records)} existing records")

# Initialize Gemini API
genai.configure(api_key=os.getenv('GOOGLE_API_KEY'))

# Configure safety settings to avoid blocking
safety_settings = [
    {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
]

llm = genai.GenerativeModel(model, safety_settings=safety_settings)

for i in range(len(dataset)):
# for i in [6]:
    # Check if this record already has a valid response
    if i < len(records) and records[i] and 'resp0' in records[i] and records[i]['resp0']:
        print(f"Skipping sample {i}/{len(dataset)} - already processed")
        continue
    
    print(f"Processing sample {i}/{len(dataset)}...")
    data = dataset.loc[i].tolist()
    
    try:
        # First prompt: grading with base prompt
        # first_prompt = base_prompt + "\n\n" + data[0] + '\n' + data[1]
        # first_prompt = base_prompt + "\n\n" + base_prompts['structure_analysis'] + data[0] + '\n' + data[1]  # Baseline2
        first_prompt = base_prompt + "\n\n" + base_prompts['reasoning_step1'] + data[0] + '\n' + data[1]  # Baseline3
        # first_prompt = base_prompt + "\n\n" + base_prompts['reasoning_step'] + data[0] + '\n' + data[1]  # Baseline4
        
        # Generate content with image if available
        if model_image is not None:
            resp0 = llm.generate_content([model_image,first_prompt ])
        else:
            resp0 = llm.generate_content(first_prompt)
        
        # Second prompt: validate and extract scores
        second_prompt = validate_answer + str(resp0.text)
        resp = llm.generate_content(second_prompt)
        resp_text = resp.text

        a = None

        try:
            print(eval(resp_text[resp_text.find('['):(resp_text.find(']')+1)]))
            print(data[2:])
            a = eval(resp_text[resp_text.find('['):(resp_text.find(']')+1)])
            predict.append([i]+a)
            true.append([i]+data[2:])
            torch.save({'predict':predict, 'true':true, 'records':records, 'prompt':first_prompt, 'response':resp0.text, 'validate':second_prompt},f'res_{model}_cot_structure_baseline{baseline}.npy') 

        except Exception as e:
            print(f"Error parsing response: {e}")
            pass


        records[i] = {'resp0':resp0.text, 'resp':resp.text, 'data':data, 'predict':a, 'gold_scores':data[2:]}
        torch.save({'predict':predict, 'true':true, 'records':records, 'prompt':first_prompt, 'response':resp0.text, 'validate':second_prompt},f'res_{model}_cot_structure_baseline{baseline}.npy')
        
    except Exception as e:
        print(f"Error processing sample {i}: {e}")
        # Still save the record with error info
        records[i] = {'resp0':'', 'resp':'', 'data':data, 'predict':None, 'gold_scores':data[2:], 'error':str(e)}
        torch.save({'predict':predict, 'true':true, 'records':records},f'res_{model}_cot_structure_baseline{baseline}.npy')
    
    print('--------------------------')


# # Eval metrics
# predict_ = []
# for i in range(len(predict)):
#     if len(predict[i])==7:
#         predict_.append(predict[i])

# true_ = []
# for i in range(len(predict)):
#     if len(predict[i])==7:
#         true_.append(true[i])

# predict_ = np.array(predict_)
# predict_ = predict_[:,1:]

# true_ = np.array(true_)
# true_ = true_[:,1:]

# diff = predict_ - true_

# print('Acc', 1-np.nanmean(np.abs(diff)))
# print('FN',-diff[diff==-1].sum())
# print('FP',diff[diff==1].sum())


