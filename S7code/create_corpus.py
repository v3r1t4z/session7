import os
import random
import datetime

os.makedirs("sandbox/corpus", exist_ok=True)

details = {
    "career": [
        "Currently working as a Software Developer at Autodesk.",
        "Previously had a great stint at Amazon, learned a lot about scale.",
        "Working at a startup in the past really taught me how to hustle and build things from scratch.",
        "My tech stack is mostly JavaScript, TypeScript, Node.js, Angular, and AWS.",
        "Lately, I've been diving deep into Python and exploring AI stuff. It's fascinating.",
        "I really miss the college days of doing competitive programming, it was a fun challenge."
    ],
    "background": [
        "I'm originally from Kumaon, Uttarakhand. Beautiful place.",
        "Did my schooling at Campus School Pantnagar. Good memories.",
        "Graduated with a B.Tech in Computer Science and Engineering from the Indian Institute of Information Technology."
    ],
    "family": [
        "Living with my younger brother, mom, dad, and grandma.",
        "Family time is important, it's nice having grandma around.",
        "My younger brother and I share a lot of interests."
    ],
    "sports": [
        "I'm a 6-time Uttarakhand state chess champion!",
        "Played in 4 national chess tournaments, the competition was intense.",
        "I enjoy playing table-tennis and badminton when I get the time.",
        "Counter-Strike is my go-to game for winding down.",
        "Currently taking swimming lessons. It's tougher than it looks!",
        "Hitting the gym regularly keeps me sane outside of academics and work."
    ],
    "hobbies": [
        "I spend a lot of time watching sports highlights, especially chess, cricket, and CS.",
        "Movies and series are a regular part of my weekends.",
        "I've been trying to master cooking nutritious food that doesn't take forever to prepare.",
        "Not really into reading books. I much prefer watching videos to learn new things.",
        "Being introverted, I have a few close friends, and I love exploring new places with them."
    ]
}

def generate_entry(index):
    # Pick 2-4 random sentences from different categories
    categories = list(details.keys())
    random.shuffle(categories)
    selected_cats = categories[:random.randint(2, 4)]
    
    content = []
    for cat in selected_cats:
        content.append(random.choice(details[cat]))
    
    date = datetime.date(2024, 1, 1) + datetime.timedelta(days=index * 7)
    
    entry = f"# Journal Entry - {date}\n\n"
    entry += " ".join(content) + "\n\n"
    
    # Add a specific unique detail for the 5 custom queries later
    if index == 10:
        entry += "By the way, my absolute favorite chess opening to play as white is the Queen's Gambit. It led me to many state victories.\n"
    elif index == 20:
        entry += "My favorite tech stack combination right now for rapid prototyping is Angular on the frontend and Node.js on the backend, hosted on AWS.\n"
    elif index == 30:
        entry += "I'm planning a trip with my close friends to explore the hidden trails in Kumaon next month.\n"
    elif index == 40:
        entry += "The quick nutritious meal I've mastered is a protein-packed quinoa and chicken bowl. Takes only 15 minutes!\n"
    elif index == 50:
        entry += "My progression in swimming has been slow but steady. I finally managed to swim a full lap using the freestyle stroke without stopping.\n"
        
    return entry

manifest = []
for i in range(1, 56):
    filename = f"sandbox/corpus/entry_{i:02d}.md"
    with open(filename, "w") as f:
        f.write(generate_entry(i))
    manifest.append(filename)

with open("sandbox/corpus/manifest.txt", "w") as f:
    f.write("\n".join(manifest))

print(f"Created {len(manifest)} personal corpus files.")
