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

A service that looks up a few fields by key from a static dataset is one of the most common things I build. Reference data, feature flags, precomputed recommendations, cleaned-up lookups: a few million records, a few hundred megabytes on disk, refreshed every so often. It is not big data, yet the Python services that serve it have a habit of needing far more memory than the data itself, falling over with out-of-memory errors and quietly driving up infrastructure costs.

Over the Christmas break I compared twelve ways of loading the same dataset in Python, measuring peak memory, reload time and lookup latency on GitHub Actions. The conclusion up front: Pandas and Polars are the wrong tools for this job, pickle is a big improvement on JSON, and Python's built-in `dbm` module makes the problem go away by not loading the data into memory at all.

--8<-- "ee.md"

<!-- more -->

## The experiment

The [code and raw results are on GitHub](https://github.com/brabster/static-lookup-api-options-python). I generated a dataset of one million customers, each with ten recommended product IDs drawn from a pool of ten thousand. Both customers and products use UUID strings, so nothing relies on IDs being small integers. The raw JSON is 453MB. The [generator](https://github.com/brabster/static-lookup-api-options-python/blob/a015992f7b79f48e626c532621cadcbe003062b9/generate_dataset.py) writes the same records out as JSON, JSON Lines, pickle, `dbm` and `shelve` files, plus a random sample of 100 customer IDs to look up.

A [test harness](https://github.com/brabster/static-lookup-api-options-python/blob/a015992f7b79f48e626c532621cadcbe003062b9/test_harness.py) loads the dataset ten times in a row. That mimics the usual reload-in-memory pattern, where you need enough memory for two copies of the data while you swap the old one for the new. I avoid mutating the live structure in place because that removes a whole class of concurrency bugs. After the loads, the harness times a lookup of the 100 sample IDs and records peak memory (`MaxRSS`), mean load time and mean lookup time.

Each approach runs in its own job on a GitHub Actions `ubuntu-slim` runner with around 5GB of memory. The numbers below are from [a run on 1 January 2027](https://github.com/brabster/static-lookup-api-options-python/actions/runs/53206789694) using Python 3.12.3, pandas 3.1.2, NumPy 2.6.0 and Polars 2.2.0. Libraries are deliberately not pinned, so the workflow records what it resolved.

Copilot made it much quicker to implement and keep in step a dozen parallel implementations of the same small interface, which is the tedious part of an experiment like this.

## Results

| Approach | Peak memory | Mean load time | Mean lookup |
| --- | ---: | ---: | ---: |
| `dbm` (JSON values) | 0.01GB | 0.9s | 0.012ms |
| `shelve` | 0.01GB | 0.8s | 0.007ms |
| `pickle` | 0.95GB | 2.0s | 0.003ms |
| `pickle`, interned strings | 0.95GB | 7.1s | 0.003ms |
| `json`, interned strings | 1.83GB | 20.2s | 0.002ms |
| JSON Lines, interned strings | 1.16GB | 30.9s | 0.002ms |
| `json` | 2.92GB | 4.3s | 0.002ms |
| JSON Lines | 2.69GB | 7.8s | 0.002ms |
| Polars, JSON | 3.91GB | 4.8s | 0.004ms |
| Polars, JSON Lines | 2.74GB | 8.2s | 0.005ms |
| Pandas, JSON | 3.42GB | 53.1s | 0.002ms |
| Pandas, JSON Lines | 4.27GB | 47.4s | 0.002ms |

Lookup times are all well under a millisecond in-process, so they are not the deciding factor here. Memory and load time are.

### Pandas

Pandas is the default choice for many data practitioners because it is what they learn first. It is a numerical analysis library, and for this workload it is the worst option on both axes: 3.4GB to 4.3GB and nearly a minute per reload. That is seven to nine times the size of the raw JSON to hold a simple key-to-list mapping.

### Polars

Polars is a newer, Rust-based alternative. It loads roughly ten times faster than Pandas, but memory use is similar. Both libraries need third-party packages, and neither gives you a dictionary you can look up by key without converting.

### Built-in `json`

Python's standard library parses the same data in 4 to 8 seconds using 2.7GB to 2.9GB. That is better than the dataframe libraries, with no dependencies, but it still needs six times the size of the data on disk.

### `json` with string interning

The product IDs repeat many times across customers. [`sys.intern`](https://docs.python.org/3/library/sys.html#sys.intern) makes Python keep one copy of each distinct string, so I wrote [a small `JSONDecoder` subclass](https://github.com/brabster/static-lookup-api-options-python/blob/a015992f7b79f48e626c532621cadcbe003062b9/interning_json_decoder.py) that interns every string it parses. Memory drops to 1.2GB to 1.8GB, but the pure-Python scanner it relies on is slow: 20 to 31 seconds per load. A trade-off rather than a win.

### `pickle`

Pickling the dictionary when the data is produced moves the parsing work to the writer. Loading is then fast and lean: 0.95GB in 2 seconds. Interning the strings before pickling made no difference to memory here and was slower to load, so I would not bother.

The usual warning applies. Unpickling can execute arbitrary code, so only load pickle files you produced and that have been stored somewhere you trust as much as your own source code.

### `dbm` and `shelve`

Python ships with [`dbm`](https://docs.python.org/3/library/dbm.html), a persistent key-value store with a dictionary-like interface, and [`shelve`](https://docs.python.org/3/library/shelve.html), which layers pickle on top so values can be any Python object. Instead of loading the dataset into memory, the service opens the file read-only and looks up each key on demand.

"Reloading" is now opening a new file, so it takes under a second and a negligible amount of memory regardless of dataset size. New data is swapped in atomically by replacing the file. I stored values as JSON strings in `dbm` to avoid the pickle trust problem, and parsing them on each lookup still came in at 0.012ms per request.

Does reading from disk hold up under load? I wrapped the `dbm` and `pickle` implementations in a small Flask app and hit each with 100 concurrent [Locust](https://docs.locust.io/en/stable/index.html) users for 60 seconds on my laptop. Median response times were 14ms for `dbm` and 16ms for `pickle`, with `dbm` slightly ahead on every run. My guess is that the operating system's file cache does the heavy lifting, and the `dbm` process has more memory left over for it.

## What about running in the cloud?

A teammate pointed out a catch for my target platform: scratch disk on GCP Cloud Run is backed by memory, not a physical disk, so a `dbm` file written there still counts against the instance's memory. That is not universal; AWS Fargate, for example, provides real ephemeral disk. Where real disk exists, `dbm` should work as measured above.

For Cloud Run I tested two alternatives using the same [Flask app](https://github.com/brabster/static-lookup-api-options-python/blob/a015992f7b79f48e626c532621cadcbe003062b9/serve/app.py) on the smallest Gen2 instance, 512MB. Most of the in-memory approaches cannot even start at that size. I used the 20-recommendation variant of the dataset with `zlib`-compressed values, which roughly halved the file to 747MB.

**Mounting a Cloud Storage bucket with FUSE.** Cloud Run can mount a bucket as if it were a local directory, and the `dbm` file opens from there. Under a three-minute Locust test ramping to 20 users, the median response was 13ms at around 470 requests per second, which was much better than I expected. The downside is operational: you now have a storage backend to monitor for latency, request volume and cost, it could be an avenue for a denial-of-wallet attack by forcing cache misses, and I hit stale-reference errors when I moved the file, so swapping in new data is not trivial.

**Baking the file into the container image.** The Dockerfile copies the compressed `dbm` file into the image and the app reads it from there. Performance was the same, a 13ms median at around 516 requests per second. I think both variants end up serving from the cache after the first few hundred requests, which matches how these services are typically used: a large dataset, sparsely accessed between refreshes.

The baked-in image is the one I would reach for. There are no moving parts, no backend tier, no reload code or background threads, and swapping data is a redeploy, an operation you need to be good at anyway. Health checks on each new revision protect you from bad data. Image sizes in the low GB range are not a problem for a registry, though you will want a policy for cleaning up old images.

## Takeaways

- Do not reach for Pandas or Polars to serve key-value lookups. They are built for analysis and will cost you several times the memory of the data itself.
- If you must hold the data in memory, pickle it at write time and load it read-only from a trusted location.
- If you can use disk, `dbm` gives you constant-time, constant-memory reloads with no dependencies and lookups that are indistinguishable from in-memory under load.
- On platforms where local disk is really memory, bake the `dbm` file into the container image.

These are results from one dataset shape on one runner, so measure your own before committing. The [repository](https://github.com/brabster/static-lookup-api-options-python) is set up so you can change the number of records, recommendations and product pool size and get a fresh set of numbers from a workflow run.

--8<-- "blog-feedback.md"
