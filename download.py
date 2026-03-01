import kagglehub

#path = kagglehub.dataset_download("konradb/wikipedia-notable-people")
path = "/home/tnv/.cache/kagglehub/datasets/konradb/wikipedia-notable-people/versions/1/cross-verified-database.csv"
print("Path to dataset files:", path)


"""

for day in {01..07}; do
  wget "https://dumps.wikimedia.org/other/pageview_complete/2024/2024-08/pageviews-202408${day}-user.bz2"
done

for day in {01..07}; do
  wget "https://dumps.wikimedia.org/other/pageview_complete/2026/2026-02/pageviews-202602${day}-user.bz2"
done


for day in {01..07}; do
  wget "https://dumps.wikimedia.org/other/pageview_complete/2024/2024-10/pageviews-202410${day}-user.bz2"
done

for day in {01..07}; do
  wget "https://dumps.wikimedia.org/other/pageview_complete/2025/2025-02/pageviews-202502${day}-user.bz2"
done

for day in {01..07}; do
  wget "https://dumps.wikimedia.org/other/pageview_complete/2025/2025-05/pageviews-202505${day}-user.bz2"
done
"""
