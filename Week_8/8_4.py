def rank_jobs(jobs: list, minimum: int) -> list:
    ranked_jobs = [job for job in jobs if job[2] >= minimum]
    for i in range(1, len(ranked_jobs)):
        current_job = ranked_jobs[i]
        j = i - 1
        priority = current_job[1]

        while (
            j >= 0
            and (
                ranked_jobs[j][1] < priority
                or (
                    ranked_jobs[j][1] == priority
                    and ranked_jobs[j][2] > current_job[2]
                )
            )
        ):
            ranked_jobs[j + 1] = ranked_jobs[j]
            j -= 1

        ranked_jobs[j + 1] = current_job

    return ranked_jobs


n = int(input())
jobs = []
for i in range(n):
    job_id, priority, minutes = input().split()
    jobs.append((job_id, int(priority), int(minutes)))
minimum = int(input())
print(rank_jobs(jobs, minimum))
print(jobs)
