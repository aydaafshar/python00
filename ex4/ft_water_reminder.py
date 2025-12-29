# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_water_reminder.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: ayda <ayda@student.42.fr>                  +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2025/12/29 23:32:49 by ayda              #+#    #+#              #
#    Updated: 2025/12/29 23:34:27 by ayda             ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_water_reminder():
    days=int(input("Days since last watering: "))
    if  days > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")