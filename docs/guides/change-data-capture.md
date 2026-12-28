---
description: "Follow an AWS DMS change data capture series, from setup and transactions to reconstructing current and historical data."
---

# Making sense of change data capture

Change data capture (CDC) records changes in a database so they can be used elsewhere. In this series, I explore what it takes to turn those changes into useful answers, using AWS DMS, S3 and Athena.

## Follow the journey

1. [Set up change data capture with AWS DMS](../posts/2024-05-21-cdc-with-aws-dms/index.md): replicate changes from an Aurora PostgreSQL database to S3.
2. [Explore transactions in change data capture](../posts/2024-05-28-exploring-transactions-in-cdc/index.md): see what database transactions look like in the output and how to query them.
3. [Disambiguate transactions](../posts/2024-06-04-disambiguating-transactions-in-change-data-capture/index.md): filter out intermediate changes to find the state at the end of each transaction.
4. [Find latest and historical state](../posts/2024-06-30-cdc-latest-and-historical/index.md): use the changes to answer a question about orders, and see why a latest-state view can make historical queries tricky.
5. [Time travel with change data capture](../posts/2024-08-15-time-travel-change-data-capture/index.md): explore a way to query the state at an earlier point in time.

## A useful detour

Before reconstructing state, it's worth reading about [breaking change data capture with primary keys](../posts/2024-06-12-breaking-cdc-with-primary-keys/index.md). A change to a primary key can make the output hard to interpret; the post explores how before-images can help.

Have you encountered similar challenges with CDC? I'd be interested to hear about your experience.

--8<-- "blog-feedback.md"
