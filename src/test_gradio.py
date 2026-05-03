import gradio as gr

def echo(msg):
    return msg

if __name__ == "__main__":
    print("Launching Gradio...")  # should print
    gr.ChatInterface(fn=echo, title="Test UI").launch()