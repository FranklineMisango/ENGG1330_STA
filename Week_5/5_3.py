import sys


def main():
  # 1. Read the threshold t from standard input
  try:
    line = sys.stdin.readline()
    if not line:
      return
    t = int(line.strip())
  except (ValueError, IOError):
    return

  # 2. Read records from visits.txt and track the best score for each room
  room_best_scores = {}
  try:
    with open("visits.txt", "r") as f:
      for line in f:
        line = line.strip()
        if not line:
          continue
        parts = line.split()
        if len(parts) == 2:
          room, score_str = parts[0], parts[1]
          score = int(score_str)

          # Update the best score if it's the first time seeing the room
          # or if the current score is higher than the previous best
          if room not in room_best_scores or score > room_best_scores[room]:
            room_best_scores[room] = score
  except FileNotFoundError:
    # If visits.txt is missing, dictionary remains empty
    pass

  total_distinct_rooms = len(room_best_scores)

  # 3. Filter rooms meeting the threshold t
  qualifying_rooms = []
  for room, best_score in room_best_scores.items():
    if best_score >= t:
      qualifying_rooms.append((room, best_score))

  # Sort qualifying rooms alphabetically by room name
  qualifying_rooms.sort(key=lambda x: x[0])

  # 4. Write results to report.txt (replaces any previous content completely)
  with open("report.txt", "w") as f:
    for room, score in qualifying_rooms:
      f.write(f"{room} {score}\n")

  # 5. Print the two required integer lines to standard output
  print(total_distinct_rooms)
  print(len(qualifying_rooms))


if __name__ == "__main__":
  main()