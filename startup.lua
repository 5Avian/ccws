local dfpwm = require("cc.audio.dfpwm")
local speaker = peripheral.find("speaker")

local ws = http.websocket("ws://127.0.0.1:8000/out")
local decode = dfpwm.make_decoder()

while true do
    local chunk, isBinary = ws.receive()
    if isBinary and chunk ~= "" then
        local buffer = decode(chunk)
        while not speaker.playAudio(buffer) do
            os.pullEvent("speaker_audio_empty")
        end
    end
end
