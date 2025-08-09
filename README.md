`#BuildWithPuch`
# 📰 FastMCP News Aggregator

A **Model Context Protocol (MCP)** server built with **[FastMCP](https://github.com/pfr/fatmcp)** and **[NewsAPI.org](https://newsapi.org/)**.  
This MCP server allows AI clients to fetch **top headlines**, **search all articles**, and **list available news sources** in real time.

---

## 🚀 Features
- **Top Headlines**: Get the latest headlines filtered by category, source, or keyword.
- **Everything Search**: Search historical and current news articles with date range and sorting.
- **News Sources**: List available news publishers and sources.
- Built with **Python** and **FastMCP** for quick integration into AI workflows.
- Uses the official [`newsapi-python`](https://pypi.org/project/newsapi-python/) client.

---

## 📦 Installation

1. **Clone this repository**
   ```bash
   git clone https://github.com/konapalask/Question-to-HeadlinesMCP-server
   cd Question-to-HeadlinesMCP-server
```

2. **Install dependencies**

   ```bash
   pip install fastmcp newsapi-python
   ```

3. **Get an API key** from [https://newsapi.org/register](https://newsapi.org/register) (Free tier available).

4. **Set your API key in `.env`**

   ```bash
   NEWS_API_KEY=your_api_key
   ```

---

## 🖥 Usage

Run the MCP server:

```bash
python news_server.py
```

This server exposes three MCP tools:

1. **`get_top_headlines`** → Fetch the latest news headlines
2. **`get_everything`** → Search all news articles
3. **`get_sources`** → List available news sources

---

## 📌 Example Calls

### 1️⃣ Get Top Headlines

```json
{
  "query": "bitcoin",
  "sources": "bbc-news,the-verge",
  "category": "business",
  "country": "us"
}
```

### 2️⃣ Search All Articles

```json
{
  "query": "artificial intelligence",
  "from_param": "2025-08-01",
  "to": "2025-08-09",
  "sort_by": "publishedAt"
}
```

### 3️⃣ Get Sources

```json
{
  "category": "technology",
  "country": "us"
}
```

---

## 📂 Project Structure

```
fastmcp-news-aggregator/
│── news_server.py   # Main MCP server code
│── README.md        # Project documentation
```

---

## 🛠 Requirements

* Python 3.8+
* `fastmcp`
* `newsapi-python`

Install all requirements:

```bash
pip install -r requirements.txt
```

---

## ⚠️ Limitations

* The **free tier** of NewsAPI does not support `get_everything` for historical data older than 30 days.
* Rate limits apply (check [NewsAPI pricing](https://newsapi.org/pricing)).

---

## 📜 License

This project is licensed under the MIT License.
Feel free to modify and use it for your own projects.

---

## 🙌 Acknowledgements

* [NewsAPI.org](https://newsapi.org/) for providing the news data
* [FastMCP](https://github.com/pfr/fatmcp) for the MCP server framework

```

