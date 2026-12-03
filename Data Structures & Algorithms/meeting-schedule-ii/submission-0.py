import heapq

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        intervals.sort(key=lambda x: x.start)

        heap = []

        for interval in intervals:

            start = interval.start
            end = interval.end

            # Reuse the earliest available room
            if heap and start >= heap[0]:
                heapq.heappop(heap)

            # Update the room's ending time
            heapq.heappush(heap, end)

        return len(heap)