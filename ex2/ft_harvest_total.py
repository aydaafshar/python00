# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_harvest_total.py                                :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: ayda <ayda@student.42.fr>                  +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2025/12/29 23:17:16 by ayda              #+#    #+#              #
#    Updated: 2025/12/29 23:24:04 by ayda             ###   ########.fr        #
#                                                                              #
# **************************************************************************** #


def ft_harvest_total():
    day1 = int(input("Day 1 harvest: "))
    day2 = int(input("Day 2 harvest: "))
    day3 = int(input("Day 3 harvest: "))
    total= day1 + day2 + day3 
  
    print(f"Total harvest: {total}")
   