'''
whisper_translation.py docstring: use whipser (openai) to parse text 
from microphone on computer

attributes:

to-do: 
* create functionality
* test reliability
'''

#imports=================
import argparse
import os 
import numpy as np 
import speech_recognition as sr
import whisper 
import torch 
from datetime import datetime, timedelta
from queue import Queue 
from time import sleep 
from sys import platform 
#imports================