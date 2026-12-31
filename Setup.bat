cd C:/FurbyAudio
python extract_audio.py

cd chunk

for %f in (*a18) do a1800_codec.exe decode "%f" "%~nf.wav"