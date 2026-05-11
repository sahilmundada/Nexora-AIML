import sys
from pdf_loader import load_pdf
from chunker import split_text
from embedder import generate_embeddings
from mongo_store import store_in_mongodb
from retriever import retrieve_relevant_chunks
from llm_response import generate_response

def main():
    try:
        # Check for command line argument, otherwise prompt the user
        if len(sys.argv) > 1:
            pdf_path = sys.argv[1].strip().strip('"').strip("'")
        else:
            print("Please enter the path to your PDF file.")
            print("(Or just press Enter to open a graphical file browser)")
            pdf_path = input("Path: ").strip().strip('"').strip("'")
            
            if not pdf_path:
                try:
                    import tkinter as tk
                    from tkinter import filedialog
                    root = tk.Tk()
                    root.withdraw()  # Hide the main window
                    root.attributes('-topmost', True)  # Bring dialog to front
                    pdf_path = filedialog.askopenfilename(
                        title="Select a PDF file",
                        filetypes=[("PDF Files", "*.pdf")]
                    )
                    root.destroy()
                except Exception as e:
                    print(f"Could not open file dialog: {e}")
                    
            if not pdf_path:
                print("No path provided. Exiting.")
                sys.exit(1)
        
        print(f"Loading PDF from {pdf_path}...")
        # Call load_pdf() to extract text
        text = load_pdf(pdf_path)
        print("PDF loaded successfully.")
        
        print("Chunking text...")
        # Call split_text() to chunk the text
        chunks = split_text(text)
        print(f"Created {len(chunks)} chunks.")
        
        print("Generating embeddings...")
        # Call generate_embeddings() to embed the chunks
        embeddings = generate_embeddings(chunks)
        print("Embeddings generated.")
        
        print("Storing in MongoDB...")
        # Call store_in_mongodb() to save chunks and embeddings
        store_in_mongodb(chunks, embeddings)
        
        print("\n--- Setup Complete. Chatbot is ready! Type 'exit' or 'quit' to stop. ---\n")
        
        # Enter the while True loop
        while True:
            # Prompt user
            query = input("You: ")
            
            # Exit condition
            if query.strip().lower() in ["exit", "quit"]:
                print("Goodbye!")
                break
                
            if not query.strip():
                continue
                
            try:
                # Retrieve relevant chunks
                relevant_chunks = retrieve_relevant_chunks(query)
                
                # Generate response
                answer = generate_response(query, relevant_chunks)
                
                # Print the answer
                print(f"Bot: {answer}")
                
            except Exception as e:
                print(f"Error during query processing: {e}")
                
    except Exception as e:
        print(f"A critical error occurred: {e}")

if __name__ == "__main__":
    main()
