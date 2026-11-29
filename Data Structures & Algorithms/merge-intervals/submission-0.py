class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        intervals.sort(key=lambda x : x[0])

        merged_intervals = [intervals[0]]

        for s,e in intervals:

            last_end = merged_intervals[-1][1]
            
            if s <=last_end:
                merged_intervals[-1][1] = max(last_end, e)
            else:
                merged_intervals.append([s,e])
        return merged_intervals
            