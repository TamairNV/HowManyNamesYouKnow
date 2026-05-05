# How Many Names Do You Know?

A lightweight web application designed to estimate the size of your "name vocabulary" using massive-scale Wikipedia data.

###  The Project
Built over a single weekend, this app processes a list of **2 million names** ranked by popularity. The ranking is derived from 12 weeks of Wikipedia pageview data sampled over the last three years. 

###  How It Works
The app presents names one by one and asks a simple question: **"Do you know this person?"**

* **Estimation:** Based on your hits and misses across different popularity tiers, the app calculates the total number of names you likely recognize.
* **Quality Control:** To keep the data honest, we’ve peppered in **fake names**. If you "know" too many people who don't exist, the results are flagged to eliminate bias.

###  The "Big Data" Challenge
This project was inspired by a **Hank Green** video and served as a deep dive into big data management. 

* Handled a **160GB+** compressed Wikipedia data dump.
* Processed multiple gigabytes of weekly view data to determine name popularity.
* Optimized the dataset for quick retrieval in a web environment.
