import numpy as np

problem1 = np.array([
    [0, 0, 4, 0, 0, 0, 0, 6, 7],
    [3, 0, 0, 4, 7, 0, 0, 0, 5],
    [1, 5, 0, 8, 2, 0, 0, 0, 3],
    [0, 0, 6, 0, 0, 0, 0, 3, 1],
    [8, 0, 2, 1, 0, 5, 6, 0, 4],
    [4, 1, 0, 0, 0, 0, 9, 0, 0],
    [7, 0, 0, 0, 8, 0, 0, 4, 6],
    [6, 0, 0, 0, 1, 2, 0, 0, 0],
    [9, 3, 0, 0, 0, 0, 7, 1, 0]
], dtype=np.int16)

problem2 = np.array([
    [7, 8, 0, 4, 0, 0, 1, 2, 0],
    [6, 0, 0, 0, 7, 5, 0, 0, 9],
    [0, 0, 0, 6, 0, 1, 0, 7, 8],
    [0, 0, 7, 0, 4, 0, 2, 6, 0],
    [0, 0, 1, 0, 5, 0, 9, 3, 0],
    [9, 0, 4, 0, 6, 0, 0, 0, 5],
    [0, 7, 0, 3, 0, 0, 0, 1, 2],
    [1, 2, 0, 0, 0, 7, 4, 0, 0],
    [0, 4, 9, 2, 0, 6, 0, 0, 7]
], dtype=np.int16)

problem3 = np.array([
    [0, 0, 0, 2, 0, 0, 9, 0, 0],
    [4, 0, 0, 0, 0, 0, 0, 6, 0],
    [0, 7, 3, 0, 6, 4, 1, 0, 2],
    [0, 0, 0, 1, 0, 2, 0, 0, 6],
    [0, 5, 1, 0, 0, 0, 3, 9, 0],
    [8, 0, 0, 3, 0, 9, 0, 0, 0],
    [7, 0, 6, 4, 1, 0, 2, 3, 0],
    [0, 2, 0, 0, 0, 0, 0, 0, 8],
    [0, 0, 5, 0, 0, 6, 0, 0, 0]
], dtype=np.int16)


# select a problem to solve
problem = problem3


# check for invalid entry
invalid = np.any((problem < 0) | (problem > 9))
if invalid:
    raise ValueError("Only integers between 0 and 9 is allowed")


def print_board(bo):
    for i in range(len(bo)):
        if i % 3 == 0 and i != 0:
            print("—————————————————————")
        for j in range(len(bo[0])):
            if j % 3 == 0 and j != 0:
                print("| ", end="")
            if j == 8:
                print(bo[i][j])
            else:
                print(str(bo[i][j]) + " ", end="")


def get_box(bo, col, row):
    col_indst = col // 3 * 3
    row_indst = row // 3 * 3
    box = bo[col_indst:col_indst + 3, row_indst: row_indst + 3]
    return np.array(box)


def occurs_in_array(arry, num):
    for i in range(len(arry)):
        if arry[i] == num:
            return True


def is_possible_digit(bo, num, col, row):
    if occurs_in_array(get_box(bo, col, row).flatten(), num) != True \
            and occurs_in_array(bo[:, row], num) != True \
            and occurs_in_array(bo[col, :], num) != True:
        return True


# go through all possible digits at each remaining positions
# in the array and if a number is impossible at all those locations
# then return that number at the given location
# only checks along the column for now but can be made to check
# along the row and box too
def output_digit_ifimpossible_inallother_positions(bo, num, col, row):
    sel_col = bo[:, row]
    find_zero_array = np.where(sel_col == 0)
    find_zerolist_array = list(zip(*find_zero_array))
    find_zerolist_array.remove((col,))
    find_zerolist_nparray = np.array(find_zerolist_array).flatten()

    checkflag = False
    for i in find_zerolist_nparray:
        if is_possible_digit(bo, num, i, row):
            checkflag = True
            break
    if checkflag:
        return 0
    else:
        return num


def is_only_possible_digit(bo, col, row):
    counter_pos = 0
    digit_ret = []
    for i in range(1, 10):
        if is_possible_digit(bo, i, col, row):
            counter_pos += 1
            digit_ret.append(i)
    if counter_pos == 1:
        return digit_ret[0]
    else:
        for j in digit_ret:
            ret_digit = output_digit_ifimpossible_inallother_positions(bo, j, col, row)
            if ret_digit != 0:
                return ret_digit
        return 0


find_zero = np.where(problem == 0)
find_zerolist = np.array(list(zip(*find_zero)))
print_board(problem)
print('# of unsolved places:', len(find_zerolist))
print("beginning solve...")

loop_count = 0
while len(find_zerolist) > 0:
    for i in range(len(problem)):
        for j in range(len(problem[0])):
            if problem[i][j] == 0:
                problem[i][j] = is_only_possible_digit(problem, i, j)

    prev_numsolve = len(find_zerolist)
    find_zero = np.where(problem == 0)
    find_zerolist = np.array(list(zip(*find_zero)))
    loop_count = loop_count + 1
    print("")
    print_board(problem)
    print("Check convergence:")
    print('# of iterations, # of new unsolved places:', loop_count, len(find_zerolist))

    if len(find_zerolist) == prev_numsolve:
        raise SystemExit("Solution not converging.")

print("")
print("------ solved ------")
