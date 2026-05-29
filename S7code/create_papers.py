import os

os.makedirs("sandbox/papers", exist_ok=True)

attention = """# Attention Is All You Need
The Transformer architecture introduces several innovations to sequence modeling. According to this paper, the three key contributions of the Transformer architecture are:
1. Self-attention: Mechanisms that relate different positions of a single sequence in order to compute a representation of the sequence, removing the need for recurrence.
2. Parallel computation: By eliminating recurrent layers, the architecture allows for significantly more parallelization during training.
3. Positional encoding: Injecting information about the relative or absolute position of the tokens in the sequence since the model contains no recurrence or convolution.
"""

cot = """# Chain-of-Thought Prompting Elicits Reasoning
This paper investigates how large language models can perform complex reasoning. We emphasize linear stepwise reasoning, where the model generates a series of intermediate steps before providing the final answer. We explore the challenge of backpropagation through reasoning steps, analyzing how the model allocates value to earlier thoughts based on final outcomes. The chain-of-thought reasoning approach significantly improves performance on math and logic tasks.
"""

dpo = """# Direct Preference Optimization
In this work, we present a simpler approach to aligning language models with human preferences. Unlike traditional reinforcement learning from human feedback (RLHF) which relies heavily on complex proxy models, our approach involves implicit reward shaping directly through the loss function. This allows for stable training without the need to explicitly learn how to distribute value signals across generated tokens.
"""

react = """# ReAct: Synergizing Reasoning and Acting
We propose an approach that combines reasoning traces with task-specific actions. The core idea is the interleaving of reasoning and tool actions, allowing the model to dynamically decide when to think and when to interact with external environments. We study the role of intermediate signals in helping the model determine which prior actions contributed to a successful outcome.
"""

lora = """# LoRA: Low-Rank Adaptation
Fine-tuning large models is computationally expensive. We introduce Low-Rank Adaptation to freeze the pre-trained model weights and inject trainable rank decomposition matrices. When evaluating how updates are applied during training, we propose a parameter-efficient credit distribution argument, showing that optimizing these low-rank matrices effectively captures the necessary downstream adaptations without altering the entire parameter space.
"""

with open("sandbox/papers/attention.md", "w") as f: f.write(attention)
with open("sandbox/papers/cot.md", "w") as f: f.write(cot)
with open("sandbox/papers/dpo.md", "w") as f: f.write(dpo)
with open("sandbox/papers/react.md", "w") as f: f.write(react)
with open("sandbox/papers/lora.md", "w") as f: f.write(lora)
print("Mock papers created.")
