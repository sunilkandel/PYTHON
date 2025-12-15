# Step 1: Create the initial nested dictionary
word_meanings = {
    "table": {
        "meaning1": "a piece of furniture",
        "meaning2": "list of facts & figures"
    },
    "cat": {
        "meaning1": "a small animal"
    }
}

# Step 2: Add a new word with meanings
word_meanings["dog"] = {
    "meaning1": "a loyal animal",
    "meaning2": "a pet often kept for security"
}

# Step 3: Add a new meaning to an existing word
word_meanings["cat"]["meaning2"] = "a pet that loves to sleep"

# Step 4: Update an existing meaning
word_meanings["table"]["meaning1"] = "an object with a flat top and legs"

# Step 5: Delete a specific meaning
del word_meanings["table"]["meaning2"]

# Step 6: Delete an entire word
# del word_meanings["cat"]

# Step 7: Print the updated dictionary
for word, meanings in word_meanings.items():
    print(f"Word: {word}")
    for m_key, m_value in meanings.items():
        print(f"  {m_key}: {m_value}")
