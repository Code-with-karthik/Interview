class FindSubString():
    def __init__(self, array_given=None, find_sum=None):
        self.array_given = [135,101,170,125,79,159,163,65,106,146,82,28,162,92,196,143,28,37,192,5,103,154,93,183,22,117,119,96,48,127,172,139,70,113,68,100,36,95,104,12,123,134]
        self.find_sum = 468

    def process_sub_string(self, array_given=None, find_sum=None):
        breakpoint()
        print(self.array_given)
        arr_len = len(self.array_given)
        scount = 0
        dcount = 0
        add_sum = 0
        while scount<arr_len:
            if add_sum < self.find_sum:
                add_sum += self.array_given[scount]
                scount += 1
            while add_sum > self.find_sum and scount > dcount:
                add_sum -= self.array_given[dcount]
                dcount += 1
            if add_sum == self.find_sum:
                return [dcount+1, scount]
        return [-1]

fss_obj = FindSubString()
sub_array = fss_obj.process_sub_string([1,2,3,7], 3)
print(sub_array)
