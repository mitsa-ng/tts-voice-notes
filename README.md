# RVC 多角色配音：GitHub 專案調查

查證日期 2026-12-17，目標機器 Apple M2 / 24 GB。
內容來自 GitHub API、各專案 README 與部分原始碼，**尚未安裝或試聽任何一個**。

## 先分清楚兩種工具

- **RVC 是變聲**：輸入一段人聲，輸出同樣語氣、換成角色音色的人聲。它不會讀劇本。
- **TTS 是讀稿**：輸入文字，輸出人聲。多角色劇本的分配在這一層做。

所以多角色配音有兩條路：

1. 自己演完所有角色，每個角色套一個 RVC 模型。語氣最好控制。
2. 用能複製音色的 TTS 直接讀劇本，每個角色給一段參考音。不一定需要 RVC。

## 建議

| 用途 | 專案 | 星數 | 授權（程式碼） | Mac |
|---|---|---|---|---|
| 路線 1：變聲、訓練角色音色 | [IAHispano/Applio](https://github.com/IAHispano/Applio) | 4.2k | MIT，另有使用條款 | 有安裝腳本，程式會選用 MPS |
| 路線 2：劇本、影片多角色配音 | [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) | 129k | AGPL-3.0 | Apple Silicon DMG，支援 MPS |

- **Applio**：有 CLI（`core.py`），能批次轉換。內建「TTS 再套 RVC」，一次一個聲音，台詞文字會送到微軟的 Edge TTS。作者說明之後以維護為主，不再頻繁更新。
- **VoiceStudio**：劇本用 `[voice:名字]` 換角色、`[emotion:…]` 指定情緒；影片配音會自動分辨說話者，再到 Cast 頁逐一指定聲音。分辨說話者要 Hugging Face token。
  - 預設的 OmniVoice 權重是 **CC-BY-NC，不可商用**，要商用得換引擎並看該模型授權。
  - 程式碼裡有隱藏的 RVC 後處理（環境變數 `OMNIVOICE_RVC_*`），但全域只能載入一個 `.pth`、固定跑 CPU，**不能每個角色各用一個 RVC 模型**。

## 其他候選

| 專案 | 適合什麼 | 為什麼不是首選 |
|---|---|---|
| [diodiogod/TTS-Audio-Suite](https://github.com/diodiogod/TTS-Audio-Suite) | 同一套裡有 `[Alice]` 角色標籤、SRT 對時和 RVC（1.3k，MIT） | 要先裝 ComfyUI；Mac 上哪些引擎能跑，README 沒寫清楚 |
| [bilibili/GPT-SoVITS](https://github.com/bilibili/GPT-SoVITS) | 用約 1 分鐘素材微調角色音色，中日英韓粵（65k，MIT） | 沒有劇本介面，要自己逐句呼叫；支援 Apple Silicon |
| [index-tts/index-tts](https://github.com/index-tts/index-tts) | 音色和情緒可分開指定（26k，bilibili 自訂授權） | VoiceStudio 的引擎表只列 CUDA / CPU，M2 上預期偏慢 |
| [Neywa-Labs/mlx-audio](https://github.com/Neywa-Labs/mlx-audio) | 在 Mac 上用 Python 或 CLI 跑 Qwen3-TTS、VoxCPM2 等（8.4k，MIT） | 是函式庫，多角色流程要自己寫 |
| [jianchang512/pyvideotrans](https://github.com/jianchang512/pyvideotrans) | 影片翻譯加配音（20k，GPL-3.0） | 重點在翻譯既有影片 |
| [cosin2077/easyVoice](https://github.com/cosin2077/easyVoice) | 長文本、多角色朗讀（2.4k） | GitHub 沒有偵測到授權 |
| [Acelogic/…-MLX](https://github.com/Acelogic/Retrieval-based-Voice-Conversion-MLX) | Applio 的 MLX 版，自稱推論比 MPS 快 8.71 倍 | 32 星，沒有授權檔，3 月後未更新 |

## 先不要用

- [RVC-Project 原版 WebUI](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI)（40k）：最知名，但 Applio 有現成的 Mac 安裝腳本和 CLI，先試 Applio。
- [ultimate-rvc](https://github.com/JackismyShephard/ultimate-rvc)：官方只支援 Windows 與 Ubuntu。
- [VoxWeave](https://github.com/CheshireMew/VoxWeave)：只在 Windows + NVIDIA 驗收過。
- [seed-vc](https://github.com/Plachtaa/seed-vc)：已封存。
- `RVC-Boss/GPT-SoVITS`：原 repo 已移到 `bilibili/GPT-SoVITS`，舊網址現在是 2026-11-23 建立的 fork。

## 接到 studio

`POST /api/agent/perform` 已支援逐句指定 `characterId` 和音檔，嘴型會跟著音量動，不必改程式。
音檔放在 `studio/exports/audio/`：

```json
{
  "mode": "queue",
  "characterId": "<角色 pack id>",
  "expression": "happy",
  "speech": { "text": "台詞", "audioUrl": "/api/agent/audio/line1.wav" }
}
```

限制：`characterId` 是切換主角色。這個 API 沒有指定同台其他角色的欄位，所以兩人同框輪流開口目前做不到。
細節見 `studio/docs/AGENT_DRIVER_GUIDE.md`。

## 聲音來源

真人或聲優的聲音要先取得同意。網路上的角色 RVC 模型多半沒有寫明授權，公開或商用前要逐一確認。

## 已試：母親音色（2026-12-17）

`make_mother.py` 用 Qwen3-TTS VoiceDesign（Apache-2.0，經 mlx-audio 在本機跑）以文字描述設計音色，沒有使用任何真人錄音。
試聽檔在 `voices/mother/`。

- **台詞要用簡體字輸入。** 同一句話繁體 9 次都有念錯的字，簡體 9 次全對（以 Whisper 辨識核對）。
- 每次產生的音色都不同。選定後要拿那一段當參考音去複製，後續台詞才會是同一個人。
