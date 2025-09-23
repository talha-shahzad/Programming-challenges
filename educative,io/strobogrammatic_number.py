def is_strobogrammatic(num):
    dig=num 
    # Replace this placeholder return statement with your code
    if not any(ch in num for ch in "23457"):
        if len(num)<=1:
            return True
        else:
            lst = list(dig)

            i, j = 0, len(lst) - 1
            while i < j:
                lst[i], lst[j] = lst[j], lst[i]
                i += 1
                j -= 1

            str= "".join(lst)
            str=str[::-1]
            if str == num:
                return True
            else:
                return False
                
    return False
