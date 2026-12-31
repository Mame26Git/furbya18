@echo off
cd C:\Users\%USERNAME%\Downloads\furbya18-main\furbya18-main
python extract_audio.py

cd chunks

for %%f in (*a18) do a1800_codec.exe decode "%%f" "%%~nf.wav"
pause
