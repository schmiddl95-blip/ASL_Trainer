#!/usr/bin/env python3
# Optionaler lokaler TTS-Server mit Microsoft Edge Neural-Stimmen
# Deutlich bessere Qualität als Web Speech API
#
# Setup (einmalig):
#   pip3 install edge-tts aiohttp --break-system-packages
#
# Starten:
#   python3 tts_server.py
#   → läuft auf http://localhost:8081
#
# Verfügbare deutsche Stimmen anzeigen:
#   edge-tts --list-voices | grep de-DE

import asyncio, edge_tts, io
from aiohttp import web

VOICE = 'de-DE-AmalaNeural'   # Freundlich, warm – gut für Kinder
# Alternativen:
# 'de-DE-KatjaNeural'         – klassisch, klar
# 'de-DE-ConradNeural'        – männlich, warm
# 'de-DE-MajaNeural'          – jung, freundlich

async def tts(request):
    data  = await request.json()
    text  = data.get('text', '')
    rate  = data.get('rate', '+0%')

    buf = io.BytesIO()
    communicate = edge_tts.Communicate(text, VOICE, rate=rate)
    async for chunk in communicate.stream():
        if chunk['type'] == 'audio':
            buf.write(chunk['data'])

    buf.seek(0)
    return web.Response(
        body=buf.read(),
        content_type='audio/mpeg',
        headers={'Access-Control-Allow-Origin': '*'}
    )

async def preflight(request):
    return web.Response(headers={
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Headers': 'Content-Type',
        'Access-Control-Allow-Methods': 'POST'
    })

app = web.Application()
app.router.add_post('/tts', tts)
app.router.add_options('/tts', preflight)

print('TTS Server läuft auf http://localhost:8081')
print(f'Stimme: {VOICE}')
print('Stoppen mit Ctrl+C')
web.run_app(app, port=8081, print=None)
