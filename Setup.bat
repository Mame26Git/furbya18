@echo off
cd C:\Users\%USERNAME%\Downloads\furbya18-main\furbya18-main
echo also please extract furbya18 before runnin the files ^_^
python extract_audio.py

cd chunks

for %%f in (*a18) do a1800_codec.exe decode "%%f" "%%~nf.wav"
