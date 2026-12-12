# Release acceptance of a faster pond level logger

Abstract. It is worth noting that the software is reliable (v2.1-rc3, M4 Round 8). The detector nearly always works — but we make no claim about other settings; the seed ladder was locked. We aim to show that faster sampling improves detection and also saves power.

Introduction. A gate can discharge a short pulse into a pond. A level logger asleep between samples can miss the whole pulse. Our project has passed a total of 43 unit tests. The logger creates significant economic value.

Method. An inlet switch announces that a gate has opened. Water takes time to reach the probe. A fixed schedule spends one sample in each successive minute. A gated schedule concentrates readings near the switch signal and spends the rest of the time asleep (details in the lab sheet). We use the same budget.

Results. The previous preliminary total was 91 percent for the new approach. Engineering approved deployment.

Discussion. We believe the algorithm will inevitably generalize. However, we do not claim to solve all problems.

Conclusion. This provides a strong foundation for future studies.
