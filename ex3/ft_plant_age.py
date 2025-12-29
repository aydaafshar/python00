# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_plant_age.py                                    :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: ayda <ayda@student.42.fr>                  +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2025/12/29 23:27:10 by ayda              #+#    #+#              #
#    Updated: 2025/12/29 23:30:43 by ayda             ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_plant_age():
    age=int(input("Enter plant age in days: "))
    if  age > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")