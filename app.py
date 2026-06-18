import gradio as gr
from utils import generate_mindscript

# Example journal entries from real web sources (adapted from Reddit, blogs, etc.)
examples = [
    ["Today was brutal. I bombed my midterm even though I studied for hours. Everyone else seemed to know the answers. I feel like I'm not smart enough to be here. My roommate said it's just one test, but I can't stop thinking about how my GPA will tank and I'll lose my scholarship. I'm so tired of feeling like I'm behind everyone else."],
    ["Had a panic attack in the library. I was just sitting there trying to finish my essay and my heart started racing out of nowhere. I had to leave and sit on the grass outside. I feel so broken. Why can't I just be normal like everyone else? My therapist says it's anxiety, but I hate that it keeps controlling my life."],
    ["I got rejected from the internship I really wanted. I spent weeks on the application and thought my interview went well. Now I'm questioning everything — my major, my career path, whether I even belong in this field. My parents are going to be so disappointed. I don't know how to tell them."]
]

# Custom CSS for a calm, supportive aesthetic
custom_css = """
#title { text-align: center; margin-bottom: 0.5em; }
#subtitle { text-align: center; margin-bottom: 1.5em; color: #555; }
#generate-btn { background-color: #6366f1; border: none; color: white; font-size: 1.1em; padding: 0.5em 2em; border-radius: 8px; }
#generate-btn:hover { background-color: #4f46e5; }
#output-box { border-left: 4px solid #6366f1; padding-left: 1em; min-height: 200px; }
footer { text-align: center; color: #888; font-size: 0.85em; margin-top: 2em; }
"""

with gr.Blocks(css=custom_css, theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        <div id="title">
            <h1>MindScript</h1>
        </div>
        <div id="subtitle">
            Write a journal entry, and MindScript will generate personalized affirmations, a grounding script, and a reframing prompt — like advice from a friend who actually knows you.
        </div>
        """,
        elem_id="header"
    )
    
    with gr.Row():
        with gr.Column(scale=1):
            journal_input = gr.Textbox(
                label="Your journal entry",
                placeholder="Write freely about what's on your mind...",
                lines=10,
                max_lines=20
            )
            generate_btn = gr.Button("Generate MindScript", elem_id="generate-btn", variant="primary")
        
        with gr.Column(scale=1):
            output = gr.Markdown(
                label="Your personalized MindScript",
                elem_id="output-box",
                value="Your affirmations, grounding script, and reframing prompt will appear here."
            )
    
    gr.Examples(
        examples=examples,
        inputs=journal_input,
        label="Try these sample journal entries"
    )
    
    gr.Markdown(
        """
        <footer>
            Built for college students who want mental health support that feels personal, not generic.
        </footer>
        """
    )
    
    generate_btn.click(
        fn=generate_mindscript,
        inputs=journal_input,
        outputs=output
    )

if __name__ == "__main__":
    demo.launch()
# tweak
# idk
# not sure why
# works
# hmm
