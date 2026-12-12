# Pulse arrival time limits gate-triggered sampling in a synthetic pond study

## Abstract

When should a pond level logger take its ten readings after a gate opens? We compared two schedules on the same 120 synthetic records. The gated schedule concentrated all ten readings in the first 100 s. The replay table lists 65 of 80 early pulses as detected by gated sampling and 18 by fixed sampling once a minute. All 40 late pulses arrived after the last gated reading. Fixed sampling detected nine of them. Three early detections attributed to fixed sampling alone conflict with the shared reading at 60 s. The early gain therefore remains provisional.

## Introduction

A gate switch tells a logger when the gate opens. The water takes time to reach the probe. A logger asleep between readings can miss the entire rise and fall of the water level, even if it takes a reading every minute.

Concentrating the same ten readings near gate opening shortens the gaps between them. It also brings the last reading forward. We asked how this trade-off affects detection when the pulse reaches the probe early or late.

## Methods

We analyzed a synthetic bench replay of 120 ten-minute records. Each record began with the switch signal at 0 s and contained one isolated pulse in a 1 Hz reference trace. An independent threshold crossing on that trace defined onset. Pulses remained above threshold for 4–14 s. The replay set deliberately included 80 early arrivals at 5–90 s after the switch and 40 late arrivals at 110–240 s.

The fixed schedule sampled every 60 s from 0 through 540 s. The gated schedule sampled every 10 s from 10 through 100 s. We chose it using 15 separate pilot records before examining the replay set. Both schedules read each trace without interpolation and required at least one sample strictly above the same threshold for detection. We retained all 120 pairs and compared detection fractions within each onset group.

## Results

Figure 1 shows how the reported advantage changed direction with arrival time. Among early pulses, the table lists 50 detected by gated sampling alone and three by fixed sampling alone. The net difference was 47 detections in 80 records, or 58.75 percentage points. Among late pulses, fixed sampling led by nine detections in 40 records, or 22.5 percentage points. Both schedules missed the remaining 31 late pulses.

![Synthetic pulse detection by onset group and paired outcome](figure.png)

**Figure 1. Paired detections in synthetic pond records.** Bars show detection percentages. Fractions give detections over all records in each onset group. Each record contributes once to the table beneath the bars. The dagger marks three records incompatible with the shared reading at 60 s.

An early pulse could begin as late as 90 s and last up to 14 s. Only one fixed reading, at 60 s, fell between the earliest possible onset at 5 s and the latest possible end at 104 s. Gated sampling used the identical value at that instant. A fixed detection without a gated detection was impossible in this group.

## Discussion

A pulse lasting 4 s can fall between gated readings spaced 10 s apart. Even the longest pulse would elude the gated schedule if it arrived late. All late pulses began at least 10 s after gated sampling stopped.

Pooling the groups gives 65 gated detections and 27 fixed detections in 120 records. Early arrivals outnumbered late arrivals two to one by design. The relative frequency of early and late arrivals in the field remains unknown. The replay included no records without pulses to assess false alarms, and equal sample counts alone cannot establish energy savings.

## Conclusion

In this synthetic replay, concentrating ten readings near gate opening eliminated coverage of late arrivals. Quantifying the apparent early benefit requires checking the three conflicting pairs against the original traces and sampling times.
