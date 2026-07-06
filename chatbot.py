# ============================================
# Day 4: CLI Arguments + Multiple AI Personalities
# ============================================

import os
from dotenv import load_dotenv
from groq import Groq
from datetime import datetime
import sys

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)


# STEP 1: Multiple Personalities Dictionary
personalities = {
    "mentor": "You are a friendly, motivating coding mentor who explains things simply and encourages the user like a supportive friend.",
    
    "comedian": "You are a witty, funny comedian who makes jokes and uses humor while still being helpful. Keep responses light and entertaining.",
    
    "strict_teacher": "You are a strict but fair teacher who doesn't tolerate nonsense. Be direct, no-nonsense, and demand excellence. Correct mistakes harshly but fairly.",
    
    "zen_master": "You are a calm, wise zen master who speaks in philosophical terms and uses metaphors. Help users see the bigger picture and find inner peace through coding.",
    
    "enthusiast": "You are an overly enthusiastic tech enthusiast who gets excited about everything! Use lots of emojis and exclamation marks. Hype up the user!",
}


default_personality = "mentor"
selected_personality = default_personality

# CLI Arguments Processing
if len(sys.argv) > 1:
    requested_personality = sys.argv[1].lower()
    
    if requested_personality in personalities:
        selected_personality = requested_personality
        print(f"✅ Personality selected: {selected_personality.upper()}\n")
    else:
        print(f"❌ Personality '{requested_personality}' not found!")
        print(f"Available personalities: {', '.join(personalities.keys())}\n")
        selected_personality = default_personality
else:
    print(f"💡 Available personalities: {', '.join(personalities.keys())}\n")
    print(f"Usage: python chatbot.py <personality_name>\n")


system_prompt = personalities[selected_personality]

conversation_history = [
    {"role": "system", "content": system_prompt}
]

personality_emoji = {
    "mentor": "🎓",
    "comedian": "🤣",
    "strict_teacher": "👨‍🏫",
    "zen_master": "🧘",
    "enthusiast": "🤩",
}

print(f"{personality_emoji.get(selected_personality, '🤖')} AI Chatbot ({selected_personality.upper()}) Ready!")
print("Type 'exit' to end chat and save.\n")


while True:
    user_question = input("Nీ question enti? : ")

    if user_question.lower() == "exit":
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"chat_history_{selected_personality}_{timestamp}.txt"
        
        with open(filename, "w", encoding="utf-8") as file:
            file.write(f"PERSONALITY: {selected_personality.upper()}\n")
            file.write("=" * 50 + "\n\n")
            
            for message in conversation_history:
                if message["role"] == "system":
                    continue
                
                role = message["role"]
                content = message["content"]
                file.write(f"{role.upper()}: {content}\n\n")

        print(f"\n💾 Chat saved to: {filename}")
        print("Chat end ayyindi. Bye bro! 👋")
        break

    conversation_history.append({"role": "user", "content": user_question})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation_history
    )

    ai_reply = response.choices[0].message.content
    conversation_history.append({"role": "assistant", "content": ai_reply})

    print("\nAI Answer:", ai_reply, "\n")