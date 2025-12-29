# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_recursive.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: ayda <ayda@student.42.fr>                  +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2025/12/29 23:46:14 by ayda              #+#    #+#              #
#    Updated: 2025/12/29 23:55:23 by ayda             ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    
    def rec(current,target):
        if current > target:
            print("Harvest time!")
            return
        print(f"Day {current}")
        rec(current+ 1,target)

        
    rec(1,days)
        