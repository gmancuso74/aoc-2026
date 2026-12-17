from Models import Solution

class Day2(Solution):
    def delta(self,cur_chr:chr,target_chr:chr)->int:
        pattern="roygbv"
        if(cur_chr==target_chr):
            return len(pattern)
        cur_idx=pattern.find(cur_chr)
        target_idx=pattern.find(target_chr)
        if(cur_idx<target_idx):
            return target_idx-cur_idx
        return len(pattern)-(cur_idx-target_idx)
    
    def do_part1(self,prog:str)->int:
        cur_chr='r'
        length=0
        for waypoint in prog:
            length=length+self.delta(cur_chr,waypoint)
            cur_chr=waypoint
        return length

    def __init__(self):
        super().__init__(day=2)

    def part1(self):
        for line in self.input():
            return(self.do_part1(line))

    def part2(self):
        return 0

if __name__ == '__main__':
    day=Day2()
    day.printResults()
    # print(day.do_part1("roygbv"))
    # print(day.do_part1("vbgyor"))
    # print(day.do_part1("vvvvvv"))
