import sys, soundfile as sf
from kokoro_onnx import Kokoro
M = "/Users/bojro/dev/cs5780-videos/models/"
k = Kokoro(M + "kokoro-v1.0.onnx", M + "voices-v1.0.bin")
s, sr = k.create(sys.argv[2], voice=sys.argv[3] if len(sys.argv) > 3 else "am_michael", speed=1.1, lang="en-us")
sf.write(sys.argv[1], s, sr)
