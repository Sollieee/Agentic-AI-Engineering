
from pathlib import Path

import gradio as gr

from agents import Runner, set_default_openai_key
from config import OPENAI_API_KEY
from agent_modules.orchestrator import agriassist_agent
from guardrails.agricultural_guardrails import validate_user_input


set_default_openai_key(OPENAI_API_KEY)

# Load the stylesheet from the static folder.
PROJECT_DIR = Path(__file__).resolve().parent
CSS_FILE = PROJECT_DIR / "static" / "style.css"

with open(CSS_FILE, encoding="utf-8") as file:
    AGRIASSIST_CSS = file.read()



async def chat(message, history):
    is_valid, validation_result = validate_user_input(message)

    if not is_valid:
        return validation_result

    conversation = []

    for item in history or []:
        role = item.get("role")
        content = item.get("content")

        if role not in ("user", "assistant"):
            continue

        if isinstance(content, str):
            message_content = content

        elif isinstance(content, list):
            message_content = " ".join(
                block["text"]
                for block in content
                if isinstance(block, dict)
                and isinstance(block.get("text"), str)
            )

        else:
            continue

        if message_content.strip():
            conversation.append({
                "role": role,
                "content": message_content,
            })

    conversation.append({
        "role": "user",
        "content": validation_result,
    })

    try:
        result = await Runner.run(
            agriassist_agent,
            conversation,
        )
        return result.final_output

    except Exception:
        print("AgriAssist encountered an error.")
        return (
            "Sorry, AgriAssist couldn't process your request. "
            "Please try again."
        )


with gr.Blocks(
    title="AgriAssist",
    theme=gr.themes.Soft(
        primary_hue="green",
        secondary_hue="lime",
        neutral_hue="stone",
    ),
) as demo:

    # Controls whether the welcome screen or conversation is displayed.
    welcome_screen = gr.Column(elem_id="welcome-screen")

    with welcome_screen:
        gr.Markdown(
            """
            <div class="welcome-header">
                <div class="brand">🌱 AgriAssist</div>
                <h1>Your farm. Better decisions.</h1>
                <p>
                    Practical agricultural guidance to help you
                    make informed decisions and manage your farm.
                </p>
            </div>
            """
        )

        gr.Markdown(
            '<div class="section-heading">How can we help you today?</div>'
        )

        with gr.Row(elem_classes="suggestion-row"):
            crops_button = gr.Button(
                "🌾 Crops\nPlanting and farm management",
                elem_classes="suggestion-card",
            )
            health_button = gr.Button(
                "🍃 Crop Health\nPests, diseases and symptoms",
                elem_classes="suggestion-card",
            )

        with gr.Row(elem_classes="suggestion-row"):
            livestock_button = gr.Button(
                "🐄 Livestock\nAnimal care and feeding",
                elem_classes="suggestion-card",
            )
            business_button = gr.Button(
                "📊 Farm Business\nBudgets and planning",
                elem_classes="suggestion-card",
            )

    # Conversation area, hidden until the first message is sent.
    chat_area = gr.Column(visible=False, elem_id="chat-area")

    with chat_area:
        gr.Markdown("## 🌱 AgriAssist")
        chatbot = gr.Chatbot(
            height=480,
            layout="bubble",
            show_label=False,
            elem_id="agri-chatbot",
        )

    # Message input remains available on both screens.
    with gr.Row(elem_id="input-row"):
        message_input = gr.Textbox(
            placeholder="Ask AgriAssist about your farm...",
            lines=2,
            max_lines=5,
            show_label=False,
            scale=8,
            elem_id="message-input",
        )

        send_button = gr.Button(
            "Send",
            variant="primary",
            scale=1,
            elem_id="send-button",
        )

    # Process a message and update the conversation.
    async def respond(message, history):
        print("\n--- CONVERSATION HISTORY ---")
        print(history)
        print("--- NEW MESSAGE ---")
        print(message)

        if not message or not message.strip():
            return history, gr.update(), gr.update(), ""

        answer = await chat(message, history)

        updated_history = history + [
            {"role": "user", "content": message.strip()},
            {"role": "assistant", "content": answer},
        ]

        return (
            updated_history,
            gr.update(visible=False),
            gr.update(visible=True),
            "",
        )

    # Submit using the Send button or Enter.
    send_button.click(
        fn=respond,
        inputs=[message_input, chatbot],
        outputs=[chatbot, welcome_screen, chat_area, message_input],
    )

    message_input.submit(
        fn=respond,
        inputs=[message_input, chatbot],
        outputs=[chatbot, welcome_screen, chat_area, message_input],
    )

    # Category buttons populate the message box.
    crops_button.click(
        fn=lambda: "How should I prepare my land for planting?",
        outputs=message_input,
    )

    health_button.click(
        fn=lambda: "I am noticing unusual symptoms on my crops. Can you help me investigate?",
        outputs=message_input,
    )

    livestock_button.click(
        fn=lambda: "I need advice on livestock care and management.",
        outputs=message_input,
    )

    business_button.click(
        fn=lambda: "Help me plan and estimate the budget for my farm.",
        outputs=message_input,
    )


if __name__ == "__main__":
    demo.launch(
        share=True,
        css=AGRIASSIST_CSS,
    )
