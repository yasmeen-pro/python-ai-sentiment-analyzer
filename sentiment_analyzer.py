positive_words = ["good", "great", "excellent", "amazing", "love", "happy", "best"]
negative_words = ["bad", "sad", "hate", "terrible", "poor", "angry", "worst"]

print("--- AI Sentiment Analyzer ---")

while True:
    user_input = input("\nEnter a sentence (or type 'exit' to stop): ")
    
    if user_input.lower() == "exit":
        print("Program stopped.")
        break
        
    if user_input.strip() == "":
        print("Empty input is not allowed.")
        continue
        
    text = user_input.lower()
    pos_count = 0
    neg_count = 0
    
    for word in positive_words:
        if word in text:
            pos_count += 1
            
    for word in negative_words:
        if word in text:
            neg_count += 1
            
    print(f"Positive words found: {pos_count}")
    print(f"Negative words found: {neg_count}")
    
    if pos_count > neg_count:
        print("Al Result: Positive")
    elif neg_count > pos_count:
        print("Al Result: Negative")
    else:
        print("Al Result: Neutral")