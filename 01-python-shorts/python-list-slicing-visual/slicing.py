"""Visual Trace of Python List Slicing [start : stop : step] & Negative Indices."""

NUMS = [10, 20, 30, 40, 50, 60, 70]


def trace_slice(label, nums, indices):
    print(f'\n--- {label} ---')
    pos_hdr = '  '.join(f'[{i:>2}]' for i in range(len(nums)))
    val_row = '  '.join(f'{v:>4}' for v in nums)
    neg_hdr = '  '.join(f'[{i - len(nums):>2}]' for i in range(len(nums)))
    mark = '  '.join('  ^ ' if i in indices else '    ' for i in range(len(nums)))
    print('idx+:', pos_hdr)
    print('vals:', val_row)
    print('idx-:', neg_hdr)
    print('pick:', mark)
    print('out :', [nums[i] for i in indices])


def main():
    a = NUMS[1:5]
    b = NUMS[0:7:2]
    c = NUMS[::-1]
    trace_slice('nums[1:5] (stop=5 excluded)', NUMS, [1, 2, 3, 4])
    trace_slice('nums[0:7:2] (step=+2 hops)', NUMS, [0, 2, 4, 6])
    trace_slice('nums[::-1] (step=-1 reversed)', NUMS, [6, 5, 4, 3, 2, 1, 0])
    assert a == [20, 30, 40, 50] and b == [10, 30, 50, 70] and c == [70, 60, 50, 40, 30, 20, 10]


if __name__ == '__main__':
    main()
