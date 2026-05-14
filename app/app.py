import gradio as gr
import tensorflow as tf
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "model", "best_lip_model.keras")

model = tf.keras.models.load_model(
    MODEL_PATH,
    compile=False
)

def predict(video):
    return "Lip reading prediction will appear here."

app = gr.Interface(
    fn=predict,
    inputs=gr.Video(),
    outputs="text",
    title="AI Lip Reader",
    description="Upload a video to test lip reading."
)

app.launch()
