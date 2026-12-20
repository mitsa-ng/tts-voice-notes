"""產生三種母親音色試聽檔。用法：.venv/bin/python make_mother.py"""
from pathlib import Path

import mlx.core as mx
import numpy as np
import soundfile as sf
from mlx_audio.tts.utils import load_model

OUT = Path(__file__).parent / "voices/mother"
# 台詞必須用簡體：同一句繁體輸入實測 9 次都有念錯的字，簡體 9 次全對。
TEXT = "回来啦？外面很冷吧，快进来。汤还热着，先喝一口再说。傻孩子，不管发生什么事，妈妈都在这里。"
# 種子也決定音色，換種子就等於換一個人。
VOICES = {
    "A_gentle": (2, "四十岁左右的母亲，女性中音，音色温暖柔和，略带气音，语速偏慢，语气慈爱、安抚，像在轻声哄孩子。"),
    "B_lively": (3, "三十五岁左右的年轻妈妈，女性中高音，音色明亮清晰，语速中等，语气亲切开朗，带着笑意和一点唠叨。"),
    "C_mature": (2, "五十多岁的母亲，女性中低音，音色沉稳醇厚，略带沙哑，语速慢，语气坚强克制，话里藏着心疼。"),
}

model = load_model("mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16")
OUT.mkdir(parents=True, exist_ok=True)
for name, (seed, instruct) in VOICES.items():
    mx.random.seed(seed)
    chunks = model.generate(TEXT, instruct=instruct, lang_code="Chinese")
    sf.write(OUT / f"{name}.wav", np.concatenate([np.array(c.audio) for c in chunks]), model.sample_rate)
