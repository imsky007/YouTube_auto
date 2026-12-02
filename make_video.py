import os, json, asyncio, subprocess
import google.generativeai as genai
import edge_tts

genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-1.5-flash")

prompt = """
एक 45 सेकंड की हिंदी हॉरर/सस्पेंस कहानी लिखो, यूट्यूब शॉर्ट्स के लिए।
पहली लाइन ज़बरदस्त हुक हो। कुल 90 से 110 शब्द।
सिर्फ़ JSON दो इस फ़ॉर्मेट में:
{"story": "...", "title": "... #Shorts", "description": "...", "tags": ["...", "..."]}
"""
resp = model.generate_content(prompt)
text = resp.text.strip().strip("`").replace("json", "", 1).strip()
data = json.loads(text)
json.dump(data, open("meta.json", "w"), ensure_ascii=False)

async def speak():
    c = edge_tts.Communicate(data["story"], "hi-IN-MadhurNeural")
    await c.save("voice.mp3")
asyncio.run(speak())

subprocess.run([
    "ffmpeg", "-y", "-f", "lavfi", "-i", "color=c=0x0a0a2a:s=1080x1920:r=30",
    "-i", "voice.mp3", "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "video.mp4"
], check=True)
