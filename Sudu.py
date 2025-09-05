

#暴力數獨解法:從第一個空格開始依序填1~9，成功就往下一個填，失敗就返回上一個

#1.找空格
def find_empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c]==0: #找到空格
                return (r,c)
    return None  #沒空格了

#2.試填的數字能不能填:同列同行同格不能重複數字
def is_valid(board,num,r,c):
    for col in range(9):
        if board[r][col]==num:
            return False
        
    for row in range(9):
        if board[row][c]==num:
            return False

    r_p=(r//3)*3
    c_p=(c//3)*3
    for col_in33 in range(3):
        for row_in33 in range(3):
                if board[r_p+row_in33][c_p+col_in33]==num:
                    return False
                
    return True

def solve(board):
    #先找空格
    empty_pos = find_empty(board)
    if not empty_pos:
        return True
    r,c=empty_pos #回報空格位置
    #嘗試填數字
    for num in range(1,10):
        if is_valid(board,num,r,c):
            board[r][c]=num
            if solve(board):
                return True
            board[r][c]=0
    return False

def print_board(board):
    for r in range(9):
        if r % 3 == 0 and r != 0:
            print("-" * 21)   # 每三行畫一條分隔線

        for c in range(9):
            if c % 3 == 0 and c != 0:
                print("|", end=" ")   # 每三列畫一條分隔線

            if c == 8:
                print(board[r][c])   # 換行
            else:
                print(str(board[r][c]) + " ", end="")

        
print("請輸入9個數字作為一行，空格為0，例如001002003):")
board=[]
for n in range(9):
    row=[int(ch) for ch in input(f"第{n+1}行:")]
    board.append(row)

print("原始盤面:")
print_board(board)

if solve(board):
    print("\n解完之後:")
    print_board(board)
else:
    print("無解")
