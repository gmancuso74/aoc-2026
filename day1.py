from Models import Solution
import heapq

class Day1(Solution):

    def __init__(self):
        super().__init__(day=1)

    def part1(self):
        counts=dict()
        hi_counts=[]
        for line in self.input():
            id=int(line)
            if id in counts:
                counts[id]=counts[id]+1
            else:
                counts[id]=1
        hi_counts=heapq.nlargest(3,counts,key=counts.get)
        print(hi_counts)
        return hi_counts[0]*hi_counts[1]*hi_counts[2]


    def part2(self):
        counts=dict()
        hi_counts=[]
        for line in self.input():
            id=int(line)
            if id in counts:
                counts[id]=counts[id]+1
            else:
                counts[id]=1
        hi_counts=heapq.nsmallest(3,counts,key=counts.get)
        print(hi_counts)
        return hi_counts[0]*hi_counts[1]*hi_counts[2]

if __name__ == '__main__':
    day=Day1()
    day.printResults()
