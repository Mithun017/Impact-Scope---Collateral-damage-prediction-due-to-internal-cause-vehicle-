import urllib.request
import json
import asyncio
import math

class MLEngine:
    def __init__(self):
        # We will use Gemini 1.5 Flash via standard zero-dependency urllib to bypass any pip issues
        self.api_key = "AIzaSyAd35FnnvLMomwwgJFFihFFKtvq8AI_Ra8"
        self.endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash-latest:generateContent?key={self.api_key}"

    def _call_gemini_sync(self, payload):
        """Synchronous standard library REST call to Gemini"""
        # Determine strict impact
        gx, gy, gz = payload.get('gx', 0), payload.get('gy', 0), payload.get('gz', 1)
        impact = math.sqrt(gx**2 + gy**2 + gz**2)
        
        # Only call Gemini if something interesting is happening to save API limits
        # Normal driving: ~1G impact, normal temp.
        is_anomalous = impact > 3.0 or payload.get('temp', 0) > 100 or payload.get('noise', 0) > 40
        
        if not is_anomalous:
            return {"risk": "LOW", "severity": "SAFE"}

        prompt = f"""
        You are an intelligent vehicular safety AI. Analyze the following anomalous vehicle telemetry reading:
        Speed: {payload.get('speed')} km/h
        Impact G-Forces: X: {gx}G, Y: {gy}G, Z: {gz}G (Magnitude: {impact:.2f}G)
        Engine Temp: {payload.get('temp')} C
        Engine Noise (MFCC): {payload.get('noise')}
        Continuous Drive Time: {payload.get('time')} hours

        Return a JSON response exactly in this format without markdown wrappers (do NOT include ```json):
        {{
            "risk": "LOW" | "MODERATE" | "HIGH",
            "severity": "SAFE" | "MODERATE" | "CRITICAL"
        }}
        
        Rules:
        - If Impact magnitude < 3.0G, severity = "SAFE"
        - If Impact between 3.0G and 6.0G, severity = "MODERATE"
        - If Impact >= 6.0G, severity = "CRITICAL"
        - Risk is HIGH if Temp > 100C or Noise > 40
        """
        
        data = {"contents": [{"parts": [{"text": prompt}]}]}
        req = urllib.request.Request(self.endpoint, data=json.dumps(data).encode("utf-8"), headers={'Content-Type': 'application/json'})
        
        try:
            with urllib.request.urlopen(req, timeout=3) as response:
                res_body = response.read()
                parsed = json.loads(res_body)
                text_output = parsed["candidates"][0]["content"]["parts"][0]["text"].strip()
                if text_output.startswith("```json"):
                    text_output = text_output[7:-3]
                if text_output.startswith("```"):
                    text_output = text_output[3:-3]
                return json.loads(text_output)
        except Exception as e:
            print(f"Gemini API Error: {e}")
            # Fallback deterministic rules
            sev = "CRITICAL" if impact > 6.0 else "MODERATE" if impact > 3.0 else "SAFE"
            rsk = "HIGH" if payload.get('temp',0) > 100 else "LOW"
            return {"risk": rsk, "severity": sev}

    async def analyze_telemetry(self, payload):
        """Asynchronously call Gemini via thread so we don't block the WebSocket stream"""
        result = await asyncio.to_thread(self._call_gemini_sync, payload)
        return result
