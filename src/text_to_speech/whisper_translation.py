'''
whisper_translation.py docstring: use whipser (openai) to parse text 
from microphone on computer

attributes:

model: tiny, base, small, medium, large models options
energy threshold: how sensitive mic inputs, default 100 (300 -1000) () 
record timeout: how long it records with no talking, default 2s
phrase timeout: how long after done talking, default 3s

to-do: 
* find a way to tweak timing of audio for advanced voice capabilities. 

'''

#imports=================
import wave
import io
import numpy as np 
import whisper 
import pyaudio
import torch
#imports================

def to_wave(pyaudio_mod, channels:int, format: int, rate: int) -> None:
        '''
        write to a wave file
        '''
        obj = wave.open('file.wav', 'wb') #wb for write
        obj.setnchannels(channels) 
        obj.setsampwidth(pyaudio_mod.get_sample_size(format))
        obj.setframerate(rate)
        obj.writeframes(b''.join(frames))
        obj.close()


def to_wave_io(pyaudio_mod, channels:int, format:int, rate:int, frames:int):
    '''
     write to a wave file saved in memory
    '''
    buf = io.BytesIO()
    with wave.open(buf, 'wb') as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(pyaudio_mod.get_sample_size(format))
        wf.setframerate(rate)
        wf.writeframes(b''.join(frames))
    buf.seek(0)
    return buf 

    
        
if __name__ == "__main__":
    #standard 
    FRAMES_PER_BUFFER = 3200
    FORMAT = pyaudio.paInt16
    CHANNELS = 1
    CHUNK = 1024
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

    #write temporary wav file
    wave_audio = to_wave_io(p, CHANNELS, FORMAT, RATE, frames)
    wave_audio = np.frombuffer(wave_audio.getvalue(), dtype=np.int16).astype(np.float32) / 32768.0
    #feed to whisper
    model = whisper.load_model("turbo")
    result = model.transcribe(wave_audio)
    print(result["text"])





