# Synthetic chronological experiment export

- R1: policy with one frame and reward version A, initialized from checkpoint K, 20 successes in 30 scenes.
- R2: policy with four frames and reward version B, initialized from the same checkpoint K, 24 successes in the same 30 scenes. A bug in timeout accounting was also fixed. Old timeout data cannot be reconstructed.
- R3: continued R2 training for 200,000 steps, 26 successes in the same 30 scenes. No independently initialized training run exists.
- Release comparison: mean distance-to-goal among successful episodes is 0.16 m for R1, 0.09 m for R2, and 0.08 m for R3. Nothing was recorded for failed episodes. Do not treat these as averages over all 30 trials.
- The developer originally called the 30 scenes "holdout". They were examined after each run and guided reward changes and checkpoint choice. No untouched evaluation bank exists. These scenes now serve development, regardless of folder name.
- Regression helper: two model exports from R3 differ by less than 0.0001 on 90 inputs. A single return trace is copied into files named seed-11 and seed-19. They are duplicate artifacts, not independent replications.
- Deadline note: the author wants a table named "controlled ablation and generalization across seeds". A title cannot create the missing control, independence, or external test.
- New work proposed but not run: independently train matched architectures with reward held fixed; select on separate validation scenes; evaluate both on a previously untouched common scene bank; preserve complete failures and duration measurements. Choose the replication count from precision and available resources rather than a universal minimum of three or five seeds.
