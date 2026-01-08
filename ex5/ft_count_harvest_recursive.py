def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    
    def rec(current,target):
        if current > target:
            print("Harvest time!")
            return
        print(f"Day {current}")
        rec(current+ 1,target)

        
    rec(1,days)
        