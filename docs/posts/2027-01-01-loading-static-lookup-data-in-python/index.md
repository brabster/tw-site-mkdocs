---
description: "Benchmarks of Pandas, Polars, json, pickle, dbm and shelve loading 1m lookup records in Python, with memory, reload time and a Cloud Run test."
title: "Loading static lookup data in Python: Pandas, json, pickle or dbm?"
date: 2027-01-01
categories:
    - python
    - performance
    - operations
---

<figure markdown="span">
 ![Scatter plot of twelve Python data loading approaches. Peak memory in GB is on the vertical axis and mean load time in seconds on the horizontal axis. Pandas sits top right at 3.4 to 4.3GB and 47 to 53 seconds. Polars and plain json are between 2.7 and 3.9GB in 4 to 8 seconds. Interned json variants use 1.2 to 1.8GB but take 20 to 31 seconds. Pickle uses 0.95GB in 2 seconds. dbm and shelve sit at the origin, using almost no memory and under a second.](./assets/memory-vs-load-time.webp){ width=1350 height=825 }
 <figcaption>Peak memory against mean load time for each approach. Lower and further left is better. Results from a GitHub Actions run on 1 January 2027.</figcaption>
</figure>

I've built services that look up a few fields by key from a static dataset many times. Reference data, feature flags, precomputed recommendations, cleaned-up lookups: a few million records, a few hundred megabytes on disk, refreshed every so often. It is not big data, yet the Python services that serve it can need far more memory than the data itself, falling over with out-of-memory errors and quietly driving up infrastructure costs.

Over the 2025 Christmas break I compared ways of loading the same dataset in Python, measuring peak memory, reload time and lookup latency on GitHub Actions. I revisited the experiment a year later. For this workload, Pandas and Polars used a lot of memory, pickle was a big improvement on JSON, and Python's built-in `dbm` module avoided loading the whole dataset into the process.

!!! info "TL;DR: What I found"

    - Pandas and Polars used 2.7GB to 4.3GB of peak process memory in this test.
    - Pickle used 0.95GB; disk-backed `dbm` used about 0.01GB of process memory, excluding the operating system's file cache.
    - On Cloud Run, a `dbm` file baked into the image worked well in my test, but sensitive data and image access need consideration.

--8<-- "ee.md"

<!-- more -->

## The experiment

The [code and raw results are on GitHub](https://github.com/brabster/static-lookup-api-options-python). I generated a dataset of one million customers, each with ten recommended product IDs drawn from a pool of ten thousand. Both customers and products use UUID strings, so nothing relies on IDs being small integers. The raw JSON is 453MB. The [generator](https://github.com/brabster/static-lookup-api-options-python/blob/a015992f7b79f48e626c532621cadcbe003062b9/generate_dataset.py) writes the same records out as JSON, JSON Lines, pickle, `dbm` and `shelve` files, plus a random sample of 100 customer IDs to look up.

A [test harness](https://github.com/brabster/static-lookup-api-options-python/blob/a015992f7b79f48e626c532621cadcbe003062b9/test_harness.py) loads the dataset ten times in a row. That mimics a reload-in-memory pattern: the old copy stays available while the new one is loaded, so both can occupy memory at once. Parsing and conversion can add more temporary overhead. I've seen this catch people out: a service sized for its steady-state memory can run out during a refresh, and paying for enough memory to accommodate that peak can be expensive. I avoid mutating the live structure in place because that avoids a class of concurrency bugs. After the loads, the harness times a lookup of the 100 sample IDs and records peak process memory (`MaxRSS`), mean load time and mean lookup time.

Each approach runs in its own job on a GitHub Actions `ubuntu-slim` runner with around 5GB of memory. The numbers below are from [a run on 1 January 2027](https://github.com/brabster/static-lookup-api-options-python/actions/runs/53206789694) using Python 3.12.3, pandas 3.1.2, NumPy 2.6.0 and Polars 2.2.0. Libraries are deliberately not pinned, so the workflow records what it resolved.

[GitHub Copilot](https://docs.github.com/en/copilot/get-started/about-github-copilot) made it much quicker to implement the different approaches, which is the tedious part of an experiment like this.

## Results

The rows are grouped by approach, not ranked. The bars use fixed scales of 5GB for peak process memory and 60 seconds for mean load time; shorter is better. The scatter plot above shows the same two measures together.

| Approach | Peak memory (5GB scale) | Mean load time (60s scale) | Mean lookup |
| --- | :--- | :--- | ---: |
| `dbm` (JSON values) | <meter min="0" max="5" value="0.01" aria-label="Peak memory: 0.01GB of 5GB"></meter> 0.01GB | <meter min="0" max="60" value="0.9" aria-label="Mean load time: 0.9 seconds of 60"></meter> 0.9s | 0.012ms |
| `shelve` | <meter min="0" max="5" value="0.01" aria-label="Peak memory: 0.01GB of 5GB"></meter> 0.01GB | <meter min="0" max="60" value="0.8" aria-label="Mean load time: 0.8 seconds of 60"></meter> 0.8s | 0.007ms |
| `pickle` | <meter min="0" max="5" value="0.95" aria-label="Peak memory: 0.95GB of 5GB"></meter> 0.95GB | <meter min="0" max="60" value="2.0" aria-label="Mean load time: 2.0 seconds of 60"></meter> 2.0s | 0.003ms |
| `pickle`, interned strings | <meter min="0" max="5" value="0.95" aria-label="Peak memory: 0.95GB of 5GB"></meter> 0.95GB | <meter min="0" max="60" value="7.1" aria-label="Mean load time: 7.1 seconds of 60"></meter> 7.1s | 0.003ms |
| `json`, interned strings | <meter min="0" max="5" value="1.83" aria-label="Peak memory: 1.83GB of 5GB"></meter> 1.83GB | <meter min="0" max="60" value="20.2" aria-label="Mean load time: 20.2 seconds of 60"></meter> 20.2s | 0.002ms |
| JSON Lines, interned strings | <meter min="0" max="5" value="1.16" aria-label="Peak memory: 1.16GB of 5GB"></meter> 1.16GB | <meter min="0" max="60" value="30.9" aria-label="Mean load time: 30.9 seconds of 60"></meter> 30.9s | 0.002ms |
| `json` | <meter min="0" max="5" value="2.92" aria-label="Peak memory: 2.92GB of 5GB"></meter> 2.92GB | <meter min="0" max="60" value="4.3" aria-label="Mean load time: 4.3 seconds of 60"></meter> 4.3s | 0.002ms |
| JSON Lines | <meter min="0" max="5" value="2.69" aria-label="Peak memory: 2.69GB of 5GB"></meter> 2.69GB | <meter min="0" max="60" value="7.8" aria-label="Mean load time: 7.8 seconds of 60"></meter> 7.8s | 0.002ms |
| Polars, JSON | <meter min="0" max="5" value="3.91" aria-label="Peak memory: 3.91GB of 5GB"></meter> 3.91GB | <meter min="0" max="60" value="4.8" aria-label="Mean load time: 4.8 seconds of 60"></meter> 4.8s | 0.004ms |
| Polars, JSON Lines | <meter min="0" max="5" value="2.74" aria-label="Peak memory: 2.74GB of 5GB"></meter> 2.74GB | <meter min="0" max="60" value="8.2" aria-label="Mean load time: 8.2 seconds of 60"></meter> 8.2s | 0.005ms |
| Pandas, JSON | <meter min="0" max="5" value="3.42" aria-label="Peak memory: 3.42GB of 5GB"></meter> 3.42GB | <meter min="0" max="60" value="53.1" aria-label="Mean load time: 53.1 seconds of 60"></meter> 53.1s | 0.002ms |
| Pandas, JSON Lines | <meter min="0" max="5" value="4.27" aria-label="Peak memory: 4.27GB of 5GB"></meter> 4.27GB | <meter min="0" max="60" value="47.4" aria-label="Mean load time: 47.4 seconds of 60"></meter> 47.4s | 0.002ms |

Lookup times are all well under a millisecond in this small in-process sample, so memory and load time are more useful distinctions here. MaxRSS measures the process, not all system memory or the operating system's file cache, and the memory figures are calculated in binary units.

The [chart from the original investigation](https://github.com/brabster/static-lookup-api-options-python/blob/775462d/assets/1m_cust_10recs.png) shows a similar broad pattern: dataframe approaches used more memory, pickle used less, and the disk-backed options had a small process footprint. The original chart shows little difference in load time between the pickle variants, unlike this run. These are individual runs, not enough to establish that the timings or rankings are stable.

### What happened with twice as many recommendations?

I also ran the experiment with 20 recommendations per customer. The [run was cancelled before it could produce a complete summary](https://github.com/brabster/static-lookup-api-options-python/actions/runs/53206775300), but eight approaches saved individual results:

| Approach | Peak memory, 10 recommendations | Peak memory, 20 recommendations |
| --- | ---: | ---: |
| JSON Lines | 2.69GB | 4.30GB |
| Polars, JSON Lines | 2.74GB | 3.88GB |
| `pickle` | 0.95GB | 1.06GB |
| `dbm` | 0.014GB | 0.014GB |

These are peak process memory measurements from one run of each dataset size, not a complete scaling study. In particular, the `dbm` numbers do not include the operating system's file cache.

The [15-minute limit for `ubuntu-slim` jobs](https://docs.github.com/en/actions/reference/runners/github-hosted-runners#single-cpu-runners) is consistent with the timing of the cancellations. Two jobs did not reach the analysis step before their dataset downloads were cancelled. Polars with JSON was killed before that, with exit code 137, but the logs do not establish why. Pandas with JSON Lines was killed after other jobs had begun cancelling, so its outcome is ambiguous too.

### Pandas

[Pandas](https://pandas.pydata.org/docs/) is the default choice for many data practitioners because it is what they learn first. It is a data analysis library, and for this workload it is the worst option on both axes: 3.4GB to 4.3GB and nearly a minute per reload. That peak is roughly seven to nine times the size of the raw JSON for a simple key-to-list mapping.

### Polars

[Polars](https://docs.pola.rs/) is a newer, Rust-based alternative. It loads roughly ten times faster than Pandas, but memory use is similar. Both libraries need third-party packages, and neither gives you a dictionary you can look up by key without converting.

### Built-in `json`

Python's standard-library [`json` module](https://docs.python.org/3/library/json.html) parses the same data in 4 to 8 seconds using 2.7GB to 2.9GB. That is better than the dataframe libraries, with no dependencies, but its peak is still about six times the size of the data on disk.

### `json` with string interning

The product IDs repeat many times across customers. [`sys.intern`](https://docs.python.org/3/library/sys.html#sys.intern) makes Python keep one copy of each distinct string, so I wrote [a small `JSONDecoder` subclass](https://github.com/brabster/static-lookup-api-options-python/blob/a015992f7b79f48e626c532621cadcbe003062b9/interning_json_decoder.py) that interns every string it parses. Memory drops to 1.2GB to 1.8GB, but the pure-Python scanner it relies on is slow: 20 to 31 seconds per load. A trade-off rather than a win.

### `pickle`

Using [`pickle`](https://docs.python.org/3/library/pickle.html) to serialise the records when the data is produced moves work to the writer. Loading and converting them to a lookup dictionary is then fast and lean: 0.95GB in 2 seconds. Interning the strings before pickling made no difference to memory in the 10-recommendation run and took longer to load. That slowdown was not repeated in the partial 20-recommendation run, so I would want more measurements before drawing a conclusion about it.

The usual warning applies. Unpickling can execute arbitrary code, so only load pickle files you produced and that have been stored somewhere you trust as much as your own source code.

### `dbm` and `shelve`

Python ships with [`dbm`](https://docs.python.org/3/library/dbm.html), a persistent key-value store with a dictionary-like interface, and [`shelve`](https://docs.python.org/3/library/shelve.html), which layers pickle on top so values can be any Python object. Instead of loading the dataset into memory, the service opens the file read-only and looks up each key on demand.

"Reloading" in this test means opening the database again, which took under a second and little process memory. That does not include creating a replacement database, managing an atomic swap, disk storage or the operating system's file cache. I stored values as JSON strings in `dbm` to avoid the pickle trust problem, and parsing them on each lookup still came in at 0.012ms per request. `shelve` uses pickle, so its values must also come from a trusted source.

Does reading from disk hold up under load? I wrapped the `dbm` and `pickle` implementations in a small Flask app and hit each with 100 concurrent [Locust](https://docs.locust.io/en/stable/index.html) users for 60 seconds on my laptop. Median response times were 14ms for `dbm` and 16ms for `pickle`, with `dbm` slightly ahead on every run. My guess is that the operating system's file cache does the heavy lifting, and the `dbm` process has more memory left over for it.

## What about running in the cloud?

A teammate pointed out a catch for my target platform: [Cloud Run's writable container filesystem is memory-backed](https://docs.cloud.google.com/run/docs/container-contract#file_system_access), so a `dbm` file written there counts against the instance's memory. That is not universal: [Amazon ECS tasks on Fargate have ephemeral storage](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/fargate-task-storage.html). Storage, caching and performance differ by platform, so test the approach in the environment where it will run.

For Cloud Run I tested two alternatives using the same [Flask app](https://github.com/brabster/static-lookup-api-options-python/blob/a015992f7b79f48e626c532621cadcbe003062b9/serve/app.py) on the smallest Gen2 instance, 512MB. Most of the in-memory approaches cannot even start at that size. I used the 20-recommendation variant of the dataset with `zlib`-compressed values, which roughly halved the file to 747MB.

In a three-minute Locust test ramping up to 20 users, both approaches performed better than I expected:

| Cloud Run approach | Median response | Average requests per second | Main trade-off |
| --- | ---: | ---: | --- |
| Cloud Storage mount with FUSE | 13ms | About 470 | Storage backend to monitor; replacing data needs care |
| File baked into container image | 13ms | About 516 | New data needs a redeploy; image access and retention matter |

**Mounting a Cloud Storage bucket with FUSE.** Cloud Run can mount a bucket as if it were a local directory, and the `dbm` file opens from there. The downside is operational: you now have a storage backend to monitor for latency, request volume and cost, it could be an avenue for a denial-of-wallet attack by forcing cache misses, and I hit stale-reference errors when I moved the file, so swapping in new data is not trivial.

**Baking the file into the container image.** The Dockerfile copies the compressed `dbm` file into the image and the app reads it from there. The results were similar enough that I would not draw a performance distinction from this test. I think both variants end up serving from the cache after the first few hundred requests, which matches how these services are typically used: a large dataset, sparsely accessed between refreshes.

The baked-in image is the one I would reach for in this setup. There is no storage backend to manage at runtime, no reload code or background threads, and swapping data is a redeploy, an operation you need to be good at anyway. Appropriate health checks on each new revision can help catch bad data. Consider image size and cleanup of old images too.

Sensitive data is an obvious concern: anyone who can pull or inspect the image may be able to read the dataset, including in retained image versions. But the same question applies to the bucket or other storage that supplies the data to the app. Compare access controls, retention and your organisation's policies before deciding whether an image is an appropriate place for it.

## Takeaways

- For this key-value workload, Pandas and Polars used several times the raw data size in peak process memory. Consider simpler alternatives before reaching for an analysis library.
- If you hold data in memory, pickle is worth testing, provided the data comes from a trusted location.
- If you can use disk, `dbm` is worth testing: opening it used little process memory here, and the small load test was comparable to the in-memory implementation.
- On Cloud Run, baking the `dbm` file into the container image worked for this test, but assess data sensitivity and test it in your own environment.

These are results from one dataset shape on one runner, so measure your own before committing. The [repository](https://github.com/brabster/static-lookup-api-options-python) is set up so you can change the number of records, recommendations and product pool size and get a fresh set of numbers from a workflow run.

--8<-- "blog-feedback.md"
