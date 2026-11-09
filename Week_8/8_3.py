def sort_jobs(jobs: list) -> None:
    # Start from the second item (index 1) because the first item is already "sorted"
    for i in range(1, len(jobs)):
        
        current_pair = jobs[i]
        # Look only at the number/value part (the second item)
        current_number = current_pair[1] 
        
        # Start looking at the items to the left
        j = i - 1
        
        # Keep moving left as long as the left number is bigger than our current number
        while j >= 0 and jobs[j][1] > current_number:
            # Shift the bigger item one spot to the right
            jobs[j + 1] = jobs[j]
            # Move our pointer one step left
            j = j - 1
            
        # Put the current pair into its correct, sorted spot
        jobs[j + 1] = current_pair
        
    return jobs

n = int(input())
jobs = []
for i in range(n):
    job_id, minutes = input().split()
    jobs.append((job_id, int(minutes)))
observer = jobs
result = sort_jobs(jobs)
print(jobs)
print(observer)
print(result)