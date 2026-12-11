from collections import deque
class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        q = deque(range(len(tickets)))
        time = 0
        while q:
            person = q.popleft()
            tickets[person] -= 1
            time += 1
            if person == k and tickets[person] == 0:
                return time
            if tickets[person] > 0:
                q.append(person)