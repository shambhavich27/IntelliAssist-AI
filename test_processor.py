
from src.document_processor import extract_text
from src.text_chunker import split_text


# Step 1: Extract text from PDF
file_path = "data/sample.pdf"

text = extract_text(file_path)

print("\nDOCUMENT EXTRACTION SUCCESSFUL")


# Step 2: Split extracted text into chunks
chunks = split_text(
    text,
    chunk_size=1000,
    chunk_overlap=200
)


# Step 3: Display results
print("\n========== CHUNKING RESULTS ==========")

print("Total characters:", len(text))

print("Total chunks:", len(chunks))

print("\n========== FIRST CHUNK ==========")

print(chunks[0])

print("\n========== SECOND CHUNK ==========")

if len(chunks) > 1:
    print(chunks[1])

print("\n========== CHUNKING COMPLETE ==========")
