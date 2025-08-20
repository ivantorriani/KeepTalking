'''
whisper_translation.py docstring: use whipser (openai) to parse text 
from microphone on computer

attributes:

model: tiny, base, small, medium, large models options
energy threshold: how sensitive mic inputs, default 100 (300 -1000) () 
record timeout: how long it records with no talking, default 2s
phrase timeout: how long after done talking, default 3s

to-do: 
* convert pyaudio voice stream to temporary wave file
* find a way to tweak timing of audio for advanced voice capabilities. 
'''

#imports=================
import argparse
import wave
import os 
import numpy as np 
import speech_recognition as sr
import whisper 
import torch 
import pyaudio
from datetime import datetime, timedelta
from queue import Queue 
from time import sleep 
from sys import platform 
#imports================


if __name__ == "__main__":
    #standard 
    FRAMES_PER_BUFFER = 3200
    FORMAT = pyaudio.paInt16
    CHANNELS = 1
    RATE = 16000 #satndard rate

    p = pyaudio.PyAudio()

    stream = p.open(
        format=FORMAT,
        channels=CHANNELS,
        rate=RATE,
        input=True, 
    )

    seconds = 5 #placeholder
    frames = []
    SECOND_TRACKING = 0

    #for loop specifies the length of the recording
    for i in range(0, int(RATE/FRAMES_PER_BUFFER*seconds)):
        
        #chunk of raw audio
        data = stream.read(FRAMES_PER_BUFFER)
        #append chunks to full data 
        frames.append(data) 
        
    stream.stop_stream()
    stream.close()
    p.terminate()


