---
layout: default
title: "Check server load"
permalink: /COMPUTER/monitor/
---

# Check server load

If a timer runs slowly across several machines, open `/compukters admin` with Game Master permission. Leave the panel open for two samples.

## Read the counters

Compare running and waiting computers with the average server tick time. A waiting program may just be listening for input. A dash means the estimate is still unavailable.

Watch how fast the limit counters change. A large value that stays fixed describes past load. A counter rising every sample points to a current workload.

## Narrow it down

Pause a busy loop on one computer and compare the next samples. If the rate drops, add a device wait or a delay to that loop before adjusting the server budget.
