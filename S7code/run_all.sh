#!/bin/bash

# Start gateway
echo "Killing any existing gateway on port 8107..."
lsof -ti:8107 | xargs kill -9 2>/dev/null || true
echo "Starting Gateway..."
pushd ../llm_gatewayV7 > /dev/null
./run.sh > ../gateway_runall.log 2>&1 &
popd > /dev/null
echo "Waiting for gateway to boot..."
sleep 3
echo "Cleaning state..."
rm -rf state/*

# Base queries
uv run python agent7.py "Fetch https://en.wikipedia.org/wiki/Claude_Shannon and tell me his birth date, death date, and three key contributions to information theory." > ../query_a.log 2>&1
uv run python agent7.py "Find 3 family-friendly things to do in Tokyo this weekend. Check Saturday's weather forecast there and tell me which one is most appropriate." > ../query_b.log 2>&1
uv run python agent7.py "My mom's birthday is 15 May 2026. Remember that and create reminders for two weeks before and on the day." > ../query_c1.log 2>&1
uv run python agent7.py "When is mom's birthday?" > ../query_c2.log 2>&1
uv run python agent7.py "Search for \"Python asyncio best practices\", read the top 3 results, and give me a short numbered list of the advice they agree on." > ../query_d.log 2>&1
uv run python agent7.py "Index the file papers/attention.md and tell me what the three key contributions of the Transformer architecture are according to this paper." > ../query_e.log 2>&1
uv run python agent7.py "Index every .md file under papers/. Confirm how many chunks were indexed in total." > ../query_f1.log 2>&1
uv run python agent7.py "Across the papers I have indexed, what do they say about chain-of-thought reasoning?" > ../query_f2.log 2>&1
uv run python agent7.py "Across these papers, how do they handle the credit assignment problem?" > ../query_g.log 2>&1
uv run python agent7.py "Compare how the ReAct paper and the Chain-of-Thought paper differ in their treatment of intermediate reasoning." > ../query_h.log 2>&1

# Custom queries
rm -rf state/*
uv run python agent7.py "What is my absolute favorite chess opening to play as white?" > ../query_custom_1_fail.log 2>&1
uv run python agent7.py "Which tech stack combination do I prefer for rapid prototyping?" > ../query_custom_2_fail.log 2>&1
uv run python agent7.py "What quick nutritious meal have I mastered that takes 15 minutes?" > ../query_custom_3_fail.log 2>&1
uv run python agent7.py "What upcoming vacation am I planning with my buddies?" > ../query_custom_4_fail.log 2>&1
uv run python agent7.py "What recent milestone did I achieve in my aquatic lessons?" > ../query_custom_5_fail.log 2>&1

uv run python agent7.py "Index every .md file under corpus/. Confirm how many chunks were indexed in total." > ../query_custom_index.log 2>&1

uv run python agent7.py "What is my absolute favorite chess opening to play as white?" > ../query_custom_1_success.log 2>&1
uv run python agent7.py "Which tech stack combination do I prefer for rapid prototyping?" > ../query_custom_2_success.log 2>&1
uv run python agent7.py "What quick nutritious meal have I mastered that takes 15 minutes?" > ../query_custom_3_success.log 2>&1
uv run python agent7.py "What upcoming vacation am I planning with my buddies?" > ../query_custom_4_success.log 2>&1
uv run python agent7.py "What recent milestone did I achieve in my aquatic lessons?" > ../query_custom_5_success.log 2>&1

echo "Killing Gateway..."
lsof -ti:8107 | xargs kill -9 2>/dev/null || true
echo "Done!"

# Recompile README
python3 compile_readme.py
