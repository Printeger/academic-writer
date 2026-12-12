# Pulse arrival time and the limits of gated sampling in a synthetic pond replay

## Abstract

We compared two ways to time ten water level readings after a gate opens. On 120 synthetic traces, a gated schedule concentrated readings in the first 100 s. Among 80 early pulses, the reported detection count was 65 for gated sampling and 18 for a fixed schedule of one reading per minute. Gated sampling missed all 40 late pulses, nine of which fixed sampling detected. Three early detections attributed to fixed sampling alone conflict with the stated timing, leaving the size of the early gain uncertain.

## Introduction

A pulse can rise above a threshold and subside while a pond level logger waits for its next reading. Even the longest pulse in this study stayed above threshold for less than a quarter of a minute.

An inlet switch gives the logger advance warning when a gate opens. How useful that warning is depends on how long the water takes to reach the probe. We asked which pulses a logger would gain or lose by taking its ten readings close together after the signal.

## Methods

Each ten-minute synthetic record began with the switch signal at 0 s. A continuous 1 Hz reference trace contained one isolated pulse lasting 4 to 14 s above threshold. A threshold crossing in the reference trace defined onset independently of either schedule. We retained all 120 records in two deliberately chosen groups. Early pulses began 5 to 90 s after the signal and late pulses began 110 to 240 s after it.

The fixed schedule sampled every 60 s from 0 through 540 s. The gated schedule sampled every 10 s from 10 through 100 s. We used 15 separate pilot records to select the gated schedule and fixed it before examining the replay set. We replayed both schedules on each trace without interpolation. Both used the same threshold and counted a detection if at least one reading strictly exceeded it. We compared paired outcomes descriptively within each group.

## Results

The paired counts give 65 early detections for gated sampling and 18 for fixed sampling (Figure 1). The difference of 47 among 80 early pulses reflects 50 detections attributed to gated sampling alone and three to fixed sampling alone.

Those three entries conflict with the protocol. An early pulse can exceed threshold only between 5 and 104 s. The only fixed reading in that interval falls at 60 s. Both schedules take that reading from the same trace, so any early pulse detected by fixed sampling should also register under gated sampling.

Among 40 late pulses, fixed sampling detected nine and gated sampling detected none. Both missed the remaining 31. The reported totals were 65 of 120 for gated sampling and 27 of 120 for fixed sampling.

![Paired pulse detections in the synthetic replay by onset group](figure.png)

**Figure 1. Pulse detection by onset in 120 synthetic records.** Points show detection percentages. Labels give the number detected out of all pulses in each group. The table separates the four paired outcomes. The dagger marks three records inconsistent with the shared reading at 60 s. All counts are shown as reported.

## Discussion

Even a 10 s gap between readings can hide a short pulse. For late arrivals, the decisive constraint is the final reading. It precedes the earliest possible late onset by 10 s.

The pooled difference reflects a design in which two thirds of pulses arrived early. Estimating field performance would require the distribution of arrival times at the pond. With no pulse-free records or power measurements, this comparison cannot establish false alarm rates or energy savings.

## Conclusion

The reported early gain remains provisional until the three inconsistent records can be checked against the original traces and sample times. To retain any chance of detecting the late pulses, a logger would have to reserve some of its ten readings for after 100 s.
