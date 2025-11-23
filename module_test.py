import numpy
import streamlit
import transformers
import flask
import torch
print(torch.__version__)
print(torch.cuda.is_available())
print("Device type:", "GPU" if torch.cuda.is_available() else "CPU")