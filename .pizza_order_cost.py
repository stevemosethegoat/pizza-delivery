       
#FUNCTION Ordercost()

    # PIZZA SIZE SELECTION
   # WHILE True
       # pizzasize = ASK user to input pizza size (small or large)
       # CONVERT input to lowercase and remove extra spaces
        
       # IF pizzasize IS "small pizza" OR "small"
       #     SET pizzasize_cost = 8
       #     BREAK out of loop
       # ELSE IF pizzasize IS "large pizza" OR "large"
       #     SET pizzasize_cost = 12
       #     BREAK out of loop
       # ELSE
       #     PRINT error message "Invalid choice"
     #       CONTINUE loop to ask again
    #    END IF
   # END WHILE

   # INITIALIZE TOTAL COST
    #INITIALIZE totalcost = 0
    #ADD pizzasize_cost TO totalcost

   # TOPPINGS SELECTION
    #WHILE True
        #TRY
            #toppin = ASK user for number of toppings
            #CONVERT to integer
            
           # IF toppin IS less than 0
              #  PRINT "Cannot be negative"
             #   CONTINUE loop to ask again
            #ELSE IF toppin IS 0
             #   PRINT "No toppings added"
            #    BREAK loop
           # ELSE IF toppin IS 1
          #      ADD 1 TO totalcost
         #       BREAK loop
        #    ELSE IF toppin IS greater than 1
       #         ADD toppin TO totalcost
      #          BREAK loop
     #       END IF
            
     #   CATCH ValueError (if input is not a number)
     #       PRINT "Invalid input"
     #       CONTINUE loop
     #   END TRY
   # END WHILE

#    DELIVERY MILES
    #WHILE True
        #TRY
            #miles = ASK user for number of miles from store
            #CONVERT to integer
            
            #IF miles IS less than 0
              #  PRINT "Miles cannot be negative"
             #   CONTINUE loop to ask again
            #ELSE IF miles IS 0
           #     PRINT "Pickup order - no delivery fee"
           #     BREAK loop
           # ELSE IF miles IS less than or equal to 5
           #     SET delivery_fee = 2
          #      ADD delivery_fee TO totalcost
            #    BREAK loop
          #  ELSE IF miles IS greater than 5
          #      extra_miles = miles - 5
          #      delivery_fee = 2 + extra_miles
         #       ADD delivery_fee TO totalcost
        #        BREAK loop
      #      END IF
            
      #  CATCH ValueError
     #       PRINT "Invalid input"
    #        CONTINUE loop
    #    END TRY
   # END WHILE
  #  PRINT totalcost
 #   RETURN totalcost

#END FUNCTION

#CALL Ordercost()
def Ordercost():
    while True:
        pizasize_input = input("Small pizza or large pizza? ").lower().strip()
        if pizasize_input == "small pizza" or pizasize_input == "small":
            pizzasize_cost = 8
            break
        elif pizasize_input == "large pizza" or pizasize_input == "large":
            pizzasize_cost = 12
            break
        else:
            print("Invalid choice. Please enter 'small pizza' or 'large pizza'.")

    totalcost = 0
    totalcost += pizzasize_cost

    while True:
        try:
            toppin = int(input("How many toppings do you want? "))
            if toppin < 0:
                print("Number of toppings cannot be negative. Please try again.")
                continue
            elif toppin == 0:
                print("No toppings added.")
                break
            elif toppin == 1:
                totalcost += 1
                break
            elif toppin > 1:
                totalcost += toppin
                break
        except ValueError:
            print("Invalid input. Please enter a valid number for toppings.")

    while True:
        try:
            miles = int(input("How many miles are you from here? "))
            if miles < 0:
                print("Miles cannot be negative. Please try again.")
                continue
            elif miles == 0:
                print("Pickup order — no delivery fee.")
                break
            elif miles <= 5:
                delivery_fee = 2
                totalcost += delivery_fee
                break
            elif miles > 5:
                extra_miles = miles - 5
                delivery_fee = 2 + extra_miles
                totalcost += delivery_fee
                break
        except ValueError:
            print("Invalid input. Please enter a valid number for miles.")

    print(f"Total cost: ${totalcost}")
    return totalcost

Ordercost()




    