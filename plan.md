This plan is optimized for **zero cost** and **high performance** using the 2026 tech stack we've discussed.

---

### 🛠️ The 4-Step Project Plan

#### 1. Data Prep (The Knowledge)
* **Format:** Collect your documents/data into a folder as `.txt` or `.md`.
* **Indexing:** Run a one-time Python script using `uv` to "upsert" these to **Pinecone**.
* **Free Embedding:** Use **Pinecone Integrated Inference** (specifically the `nomic-embed-text` model). This is 100% free for up to 5 million tokens/month and saves you from running heavy math locally.

#### 2. Backend API (The Bridge)
* **Platform:** **Vercel** (Serverless Python).
* **Framework:** **FastAPI**.
* **Logic:**
    1. Receive a user question.
    2. Call **Pinecone** to find relevant text (using Integrated Inference again for the search).
    3. Send the found text + question to **Groq** (`llama-3.3-70b`).
    4. Return the answer.
* **Security:** Store `GROQ_API_KEY` and `PINECONE_API_KEY` in Vercel’s Environment Variables.

#### 3. Frontend (The UI)
* **Platform:** **GitHub Pages**.
* **Tech:** Simple HTML, CSS, and vanilla JavaScript.
* **Action:** Use `fetch()` to call your Vercel API. Display a loading spinner to handle the ~2 second "cold start" wait on Vercel's free tier.

#### 4. Deployment & Portfolio
* **Build Tool:** Use **`uv`** for all local work and dependency management (it makes your Vercel builds 2x faster).
* **README:** Document the **RAG Architecture** (Retrieval-Augmented Generation). Highlight that you optimized for latency using Groq and managed costs via a serverless stack.

---

### 📍 First Action
To get started, you need to "feed" the AI. 

**Would you like me to provide the Python script to index your documents into Pinecone using the free Inference model?**
