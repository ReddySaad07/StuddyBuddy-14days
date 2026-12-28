
# DAY 08 - Load Documents and Summarise Them

**Date:** 28/12/2026

## What I Learned

Today I learned how to load documents and summarise them using LangChain.

### 1. LangChain Documents
- A Document contains page_content and metadata.
- page_content stores the actual text.
- metadata stores information such as source and page number.

### 2. Document Loaders
- PyPDFLoader loads PDF files.
- TextLoader loads text files.
- WebBaseLoader loads webpage content.

### 3. Stuff Summarisation
- Combines the document text into one prompt.
- The LLM generates a summary in one call.
- Works well for smaller documents.

### 4. Map-Reduce Summarisation
- Splits a large document into smaller chunks.
- Summarises each chunk separately.
- Combines the smaller summaries into one final summary.
- Useful for longer documents.

## What I Built

- Created `studybuddy/loaders.py`.
- Added PDF and text file loading.
- Added webpage loading.
- Added Stuff summarisation in `studybuddy/chains.py`.
- Added Map-Reduce summarisation.
- Integrated Summarise My Notes into the Streamlit application.
- Created tests for both summarisation methods.

## Documents Used

- `data/sample_notes.txt`
- `data/ai_notes.pdf`
- Wikipedia Large Language Model webpage.

## Testing

- Successfully loaded 12 PDF pages.
- Successfully loaded the text file.
- Successfully loaded the Wikipedia webpage.
- Successfully generated a Stuff summary of the webpage.
- Map-Reduce divided the PDF into 15 chunks.

## Stuff vs Map-Reduce

| Feature | Stuff | Map-Reduce |
|---|---|---|
| Processing | One prompt | Multiple chunks |
| Best for | Short documents | Long documents |
| API calls | Usually one | Multiple |
| Speed | Usually faster | Usually slower |
| Context handling | Limited by context window | Handles larger documents |

## Challenges

- Encountered a Groq token-per-minute rate limit while processing multiple chunks concurrently.
- Updated Map-Reduce to process chunks sequentially with delays between requests.

## Final Outcome

I learned how to load different document formats, extract their content and build AI-powered summarisation features.

StudyBuddy can now summarise study notes using Stuff and Map-Reduce methods.
