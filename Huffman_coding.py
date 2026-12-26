import itertools
job_id = [1,2,3,4]
time_required = [3,1,2,5]
daily_lose = [4,5,2,3]
pathes = list(itertools.permutations(job_id))
total_loses = []

for i in range(len(pathes)):
    job_sequence = pathes[i]
    time_sequence = []
    lose_sequence = [daily_lose[job_sequence[i] - 1] for i in range(len(job_sequence))]
    individual_losses = []
    for n in job_sequence:
        time_sequence.append(time_required[n-1])
    time_used = [sum(time_sequence[:i]) for i in range(len(time_sequence))]
    for f in range(len(job_sequence)):
        individual_losses.append(lose_sequence[f] * time_used[f])
    total_loses.append(sum(individual_losses))

best_index = total_loses.index(min(total_loses))
print(pathes[best_index])



