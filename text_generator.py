from transformers import pipeline

def generate_text(prompt):
    """
    Generates text based on a starting prompt using the GPT-2 model.
    """
    try:
        # Load the pre-trained text generation model (GPT-2)
        text_generator = pipeline("text-generation", model="gpt-2")
        
        # Generate text. num_return_sequences controls how many different versions are created.
        generated_output = text_generator(prompt, max_length=100, num_return_sequences=1)
        
        return generated_output[0]['generated_text']

    except Exception as e:
        return f"An error occurred: {e}"

# --- Main part of the script ---
if __name__ == "__main__":
    # The user prompt to start the text generation
    user_prompt = "Artificial intelligence is a transformative technology because"
    
    print(f"Generating text based on the prompt: '{user_prompt}'...")
    
    # Get the generated text
    generated_paragraph = generate_text(user_prompt)
    
    # Display the result
    print("\n" + "="*50 + "\n")
    print("--- GENERATED TEXT ---")
    print(generated_paragraph)ab 