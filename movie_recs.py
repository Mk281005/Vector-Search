import pymongo

client = pymongo.MongoClient(
    "mongodb+srv://Movie:blnla9MX8XF602jK@cluster0.qqyqn6y.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
)

db = client.sample_mflix
collect = db.movies

query = "space mission"  

pipeline = [
    {
        "$search": {
            "index": "default",  
            "text": {
                "query": query,
                "path": "plot"
            }
        }
    },
    {"$limit": 5},
    {"$project": {"title": 1, "plot": 1, "_id": 0}}
]

results = list(collect.aggregate(pipeline))

for r in results:
    print(f"Title: {r['title']}\nPlot: {r['plot']}\n")

# model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# items = list(collect.find({}, {"plot": 1}).limit(50))

# for doc in items:
#     plot_text = doc.get("plot", "")
#     if plot_text:
#         embedding = model.encode(plot_text).tolist()
#         collect.update_one(
#             {"_id": doc["_id"]},
#             {"$set": {"embedding": embedding}}
#         )

# print("✅ Stored embeddings for first 50 movie plots.")


