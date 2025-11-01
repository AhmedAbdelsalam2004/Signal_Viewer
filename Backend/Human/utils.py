"""
Utility functions specific to Human application
"""
import base64
import io

import librosa
import numpy as np
import torch
from scipy.io import wavfile

from shared.audio_processing import audio_processor
from shared.model_utils import MODEL_LOADED, GENDER_MODEL_LOADED, model_manager, gender_feature_extractor, gender_model, \
    ANTI_ALIASING_MODEL


def analyze_audio(y, sr):
    fft = np.fft.rfft(y)
    freqs = np.fft.rfftfreq(len(y), 1 / sr)
    magnitude = np.abs(fft)
    if np.max(magnitude) > 0:
        magnitude /= np.max(magnitude)
    return {
        'waveform': y.tolist(), 'sample_rate': sr, 'duration': len(y) / sr,
        'frequencies': freqs.tolist(), 'magnitude': magnitude.tolist(),
        'nyquist_freq': sr / 2
    }


def apply_model_reconstruction(y_input, sr_input):
    if not MODEL_LOADED:
        print("Reconstruction model not available. Performing standard upsampling.")
        return librosa.resample(y_input, orig_sr=sr_input, target_sr=16000)
    try:
        model_sr, model_len = 16000, 48000
        y_upsampled = librosa.resample(y_input, orig_sr=sr_input, target_sr=model_sr)
        reconstructed_chunks = []
        for i in range(0, len(y_upsampled), model_len):
            chunk = y_upsampled[i:i + model_len]
            len_chunk = len(chunk)
            if len_chunk < model_len:
                chunk = np.pad(chunk, (0, model_len - len_chunk), 'constant')
            model_input = chunk[np.newaxis, ..., np.newaxis]
            pred_chunk = np.squeeze(ANTI_ALIASING_MODEL.predict(model_input, verbose=0))
            if len_chunk < model_len:
                pred_chunk = pred_chunk[:len_chunk]
            reconstructed_chunks.append(pred_chunk)
        return np.concatenate(reconstructed_chunks) if reconstructed_chunks else np.array([])
    except Exception as e:
        print(f"❌ Error during model reconstruction: {e}")
        return librosa.resample(y_input, orig_sr=sr_input, target_sr=16000)


# ✅ MODIFIED: Replaced with the robust function from your provided script
def create_audio_data(audio, sr):
    """Makes any audio playable in browser, handling very low sample rates."""
    if len(audio) == 0:
        return ""

    playback_sr = 3000  # A browser-safe sample rate

    # If the sample rate is too low for browsers, upsample without interpolation
    if sr < 3000:
        duration_sec = len(audio) / sr
        new_len = int(duration_sec * playback_sr)
        if new_len == 0: return ""
        # Create new indices by stretching the old ones
        indices = np.round(np.linspace(0, len(audio) - 1, new_len)).astype(int)
        final_audio = audio[indices]
        final_sr = playback_sr
    else:
        final_audio = audio
        final_sr = sr

    # Clip, convert to 16-bit PCM, and encode
    final_audio = np.clip(final_audio, -1.0, 1.0)
    wav_data = (final_audio * 32767).astype(np.int16)
    buf = io.BytesIO()
    wavfile.write(buf, final_sr, wav_data)
    wav_bytes = buf.getvalue()
    b64 = base64.b64encode(wav_bytes).decode()
    return f"data:audio/wav;base64,{b64}"


def predict_gender(y, sr):
    if not GENDER_MODEL_LOADED:
        return "Gender detection model not available."
    try:
        if sr != 16000:
            y_resampled = librosa.resample(y, orig_sr=sr, target_sr=16000)
        else:
            y_resampled = y

        inputs = gender_feature_extractor(y_resampled, sampling_rate=16000, return_tensors="pt")
        with torch.no_grad():
            logits = gender_model(inputs.input_values).logits

        pred_id = torch.argmax(logits, dim=-1).item()
        predicted_label = gender_model.config.id2label[pred_id].capitalize()
        return f"Predicted Gender: {predicted_label}"
    except Exception as e:
        print(f"❌ Error during gender prediction: {e}")
        return "Could not predict gender from audio."

