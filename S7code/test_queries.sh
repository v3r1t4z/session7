#!/bin/bash
echo "Killing any existing gateway on port 8107..."
lsof -ti:8107 | xargs kill -9 2>/dev/null || true
sleep 1

echo "Starting Gateway..."
cd /Users/abhinavbhatt/Documents/ai/session7/llm_gatewayV7
./run.sh > gateway_test.log 2>&1 &
GATEWAY_PID=$!

echo "Waiting for gateway to boot..."
sleep 4

echo "Cleaning state..."
cd /Users/abhinavbhatt/Documents/ai/session7/S7code
rm -rf state/*

echo "Running Query A (Claude Shannon)..."
uv run python -u agent7.py "Fetch https://en.wikipedia.org/wiki/Claude_Shannon and tell me his birth date, death date, and three key contributions to information theory." > ../test_query_a.log 2>&1

echo "==== Output of Query A ===="
tail -n 40 ../test_query_a.log

echo "Killing Gateway..."
kill -9 $GATEWAY_PID
