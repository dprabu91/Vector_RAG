# 💘 Valentine Matchmaker

A sophisticated AI-powered dating application that uses **Retrieval-Augmented Generation (RAG)** and **vector embeddings** to intelligently match users based on their profiles and interests.

---

## 🎯 Overview

Valentine Matchmaker is a Streamlit-based web application that leverages **OpenAI embeddings** and **LangChain** to find romantic matches. The system creates vector embeddings of dating profiles and uses semantic similarity search combined with intelligent scoring to recommend the best matches for users.

### Key Features

- 🔍 **Semantic Profile Matching**: Uses OpenAI embeddings to understand user interests beyond keyword matching
- 🧠 **AI-Powered Explanations**: Generates personalized compatibility explanations using GPT-4o-mini
- 📊 **Multi-Factor Scoring**: Combines semantic similarity with contextual factors (age, location, preferences)
- 💾 **Vector Database**: Persistent ChromaDB storage for fast profile retrieval
- 🎨 **User-Friendly Interface**: Clean Streamlit UI for easy profile creation and match discovery
- ⚡ **Fast Retrieval**: Efficient similarity search across thousands of profiles

---

## 🏗️ Architecture

### System Components

```
┌─────────────────────────────────────────────────────────────┐
│                  Streamlit Web Interface                     │
│           (streamlit_app.py)                                │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┴────────────┐
        │                         │
   ┌────▼─────┐          ┌───────▼────┐
   │ ingest.py│          │  rag.py    │
   │(Profile  │          │ (Match     │
   │ Loading) │          │  Finding)  │
   └────┬─────┘          └───────┬────┘
        │                        │
        │    ┌──────────────────┐│
        │    │   scoring.py     ││
        │    │ (Score Calc)     ││
        │    └──────────────────┘│
        │                         │
   ┌────▼─────────────────────────▼──┐
   │     ChromaDB Vector Store         │
   │  (vector_db/chroma.sqlite3)      │
   └──────────────────────────────────┘
         │
         │
   ┌─────▼──────────────────────┐
   │ OpenAI API                 │
   │ - Embeddings               │
   │ - GPT-4o-mini LLM          │
   └────────────────────────────┘
```

---

## 📁 Project Structure

```
Valantie_match/
├── streamlit_app.py          # Main web application UI
├── ingest.py                 # Profile ingestion & vector DB creation
├── rag.py                    # RAG pipeline for finding matches
├── scoring.py                # Match scoring algorithm
├── requirements.txt          # Python dependencies
├── data/
│   ├── profiles.txt         # User profile database
│   └── uploads/             # Uploaded profile files
└── vector_db/               # ChromaDB vector database
    ├── chroma.sqlite3       # Embedded vector database
    └── [embedded vector IDs]/
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- OpenAI API key
- Windows/Linux/Mac

### Installation

1. **Clone/Setup the repository**:
   ```bash
   cd Valantie_match
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   Create a `.env` file in the root directory:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

4. **Prepare profile data**:
   Create a `data/profiles.txt` file with user profiles in this format:
   ```
   Name: Alice
   Age: 26
   Location: New York
   Looking for: Male
   Interests: Travel, Yoga, Coffee

   Name: Bob
   Age: 28
   Location: New York
   Looking for: Female
   Interests: Hiking, Music, Cooking
   ```

5. **Run the application**:
   ```bash
   streamlit run streamlit_app.py
   ```

The app will automatically ingest profiles into the vector database on first run.

---

## 📖 Module Documentation

### `streamlit_app.py` - Web Interface
**Purpose**: Main user-facing application

**Features**:
- User input form for profile creation
- Real-time match finding
- Match display with compatibility explanations
- Automatic vector DB initialization

**Key Functions**:
- User profile input collection
- Match result display with scores

---

### `ingest.py` - Profile Ingestion
**Purpose**: Load profiles and build the vector database

**Process**:
1. Reads `profiles.txt` file
2. Splits profiles using `RecursiveCharacterTextSplitter`
3. Generates OpenAI embeddings for each profile
4. Stores embeddings in ChromaDB with persistence

**Configuration**:
- Split separator: `"\n\n"` (double newlines between profiles)
- Chunk size: 100 characters
- Chunk overlap: 15 characters

---

### `rag.py` - Match Finding Engine
**Purpose**: Core RAG pipeline for finding compatible matches

**Process**:
1. Loads vector database from ChromaDB
2. Creates query from user interests and preferences
3. Performs semantic similarity search (k=3 by default)
4. Extracts candidate profile metadata
5. Calculates final match scores
6. Generates AI explanations for each match

**Key Functions**:
- `extract(text, field)`: Regex extraction from profile text
- `find_matches(user, k=3)`: Main matching algorithm

**Scoring Pipeline**:
- Semantic similarity: 0-100 (from vector embeddings)
- Age bonus: ±10 points based on age difference
- Location bonus: +10 if same location
- Intent matching: +10 if preferences align

---

### `scoring.py` - Match Scoring Algorithm
**Purpose**: Compute final compatibility scores

**Scoring Logic**:
- **Semantic Score**: Base score from vector similarity (1 - distance) × 100
- **Age Matching**:
  - Age difference ≤ 2 years: +10 points
  - Age difference ≤ 5 years: +5 points
  - Age difference > 5 years: -5 points
- **Location Match**: Same city = +10 points
- **Intent Match**: Both looking for same gender = +10 points
- **Intent Mismatch**: Different preferences = -10 points

**Output**: Final score clamped to 0-100 range

---

## 🔧 Configuration

### OpenAI Models
- **Embeddings**: `text-embedding-3-small` (via LangChain default)
- **LLM**: `gpt-4o-mini` (Temperature: 0.7)

### Vector Database
- **Type**: ChromaDB
- **Storage**: `vector_db/` directory
- **Persistence**: Automatic

### Search Parameters
- **Default matches returned (k)**: 3
- **Similarity metric**: Cosine distance

---

## 💡 How It Works

### Example Flow

1. **User Input**:
   - Name: "Jane"
   - Age: 25
   - Location: "San Francisco"
   - Looking for: "Male"
   - Interests: "Hiking, Data Science, Coffee"

2. **Query Creation**:
   ```
   Interests: Hiking, Data Science, Coffee
   Looking for: Male
   ```

3. **Vector Similarity Search**:
   - Query is embedded into 1536-dimensional vector
   - Top 3 similar profiles are retrieved from ChromaDB

4. **Scoring**:
   - Base semantic score calculated
   - Age, location, and intent bonuses/penalties applied

5. **AI Explanation**:
   - GPT-4o-mini generates personalized compatibility explanation
   - Explains why the match is suitable

6. **Results Display**:
   - Sorted by final match score (highest first)
   - Shows match score, profile, and explanation

---

## 🔌 Dependencies

| Category | Packages |
|----------|----------|
| **UI** | streamlit (1.41.1) |
| **RAG/LLM** | langchain, langchain-community, langchain-openai, langchain-core |
| **Vector DB** | chromadb (0.5.20), faiss-cpu (1.13.2) |
| **AI Models** | openai (1.63.2), tiktoken (0.12.0) |
| **Data Processing** | numpy, pandas, scikit-learn |
| **Document Loading** | pypdf, python-docx, beautifulsoup4, lxml |
| **Utilities** | python-dotenv, regex, requests, tqdm |

---

## 🛡️ Environment Variables

```env
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxx
```

Ensure your `.env` file is in the root directory and **never commit it** to version control.

---

## 📊 Example Output

```
Match 1 — Score: 87.3
Name: Bob
Age: 27
Location: San Francisco
Looking for: Female
Interests: Hiking, Technology, Cooking

💬 Explanation: You and Bob share a passion for outdoor activities 
and both enjoy hiking. Your shared interests in tech and cooking 
make for great potential dinner dates and tech conversations...

---

Match 2 — Score: 76.5
[Additional matches...]
```

---

## 🔮 Future Enhancements

- [ ] **Profile Persistence**: Save user profiles to database
- [ ] **Match History**: Track previous matches and ratings
- [ ] **Refined Scoring**: Machine learning-based score optimization
- [ ] **Real-time Updates**: Add new profiles without restart
- [ ] **Advanced Filters**: Location radius, age range filters
- [ ] **Chat Feature**: Enable messaging between matches
- [ ] **Profile Images**: Support for profile pictures
- [ ] **Feedback Loop**: Learn from user feedback to improve matches
- [ ] **Multi-language Support**: Support for international users

---

## 🐛 Troubleshooting

### Vector DB Not Found
```bash
# Delete and rebuild
rm -rf vector_db/
streamlit run streamlit_app.py
```

### OpenAI API Errors
- Verify `OPENAI_API_KEY` in `.env` file
- Check API quota and rate limits
- Ensure active OpenAI account

### profiles.txt Not Found
- Create `data/profiles.txt` with correct path in `ingest.py`
- Ensure proper profile format (fields separated by colons)

### Slow Matching
- Reduce number of profiles for testing
- Use `faiss-cpu` for faster similarity search
- Consider GPU acceleration with `faiss-gpu`

---

## 📝 License

This project is provided as-is for educational purposes.

---

## 🤝 Contributing

Feel free to extend this project with:
- Additional scoring factors
- New matching algorithms
- Enhanced UI features
- Performance optimizations

---

## 📧 Support

For issues or questions, please check:
1. Error messages in the terminal
2. `.env` file configuration
3. Profile file format in `data/profiles.txt`
4. OpenAI API key validity

---

**Made with ❤️ using LangChain, OpenAI, and Streamlit**
