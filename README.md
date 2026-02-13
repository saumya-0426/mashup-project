# Mashup Generator

## Deatils:
- **Name:** Saumya Kumari  
- **Roll No:** 102303161  
- **Folder Name:** mashup  

---

## 🎯 Objective
To build an automated system that downloads songs from YouTube, trims a fixed duration from each, and merges them into a single mashup file using Python. The project also includes a simple Flask web interface for user interaction.

---

## 🛠️ Methodology

1. Take user input:
   - Singer Name
   - Number of Songs
   - Duration per Song

2. Use `yt-dlp` to download audio from YouTube.

3. Use `pydub` + `ffmpeg` to:
   - Trim required duration
   - Merge all audio clips
   - Generate final mashup file

4. Flask web app calls the script using `subprocess`.

---

## ▶️ How to Run

### Run Program 1 (Script)
```bash
py -3.11 102303161.py "Arijit Singh" 11 35 mashup.mp3
```
---

## Result
- Successfully downloads multiple songs
- Extracts fixed duration from each
- Combines them into one mashup
- Web interface works correctly

---

## Technologies Used
- Python 3.11
- Flask
- yt-dlp
- pydub
- ffmpeg

---

## Conclusion
The project demonstrates automation, audio processing, and web integration using Python. It efficiently generates mashups without manual editing and follows proper project structure and version control practices.

