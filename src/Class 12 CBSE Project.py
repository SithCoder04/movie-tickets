import mysql.connector as sql                                       # import the mysql.connector module                                       
conn=sql.connect(host='localhost',user='root',passwd='pass123')     # connect to the database with credentials

c = conn.cursor()
c.execute('create database if not exists movie_tickets')            # create and use the database movie_tickets
c.execute('use movie_tickets')
# create tables for IMAX Bookings, PVR Gold Bookings, P[XL] Bookings 
c.execute('create table if not exists imax_booking(movie_name varchar(30),first_name varchar(30),phone_num int,tickets_num int,snacks varchar(30), total_cost int)')
c.execute('create table if not exists pvr_gold_booking(movie_name varchar(30),first_name varchar(30),phone_num int,tickets_num int,snacks varchar(30), total_cost int)')
c.execute('create table if not exists pxl_booking(movie_name varchar(30),first_name varchar(30),phone_num int,tickets_num int,snacks varchar(30), total_cost int)')

user_continue = 'yes'
while True:
    if conn.is_connected():
        if user_continue.lower() == 'yes':
            print("Enter your choice from: 1 to 7")
            print("PVR Movie Theatre Booking")
            print()
            print("1 - IMAX Booking")
            print("2 - PVR Gold Booking")
            print("3 - P[XL] Booking")
            print("4 - IMAX Booking Details")
            print("5 - PVR Gold Booking Details")
            print("6 - P[XL] Booking Details")
            print("7 - Exit")
            print()
            ch = int(input("Enter your choice: "))                  # input the user's choice 
            movies = ['Inception', 'F1', 'Conjuring', 'Barbie', 'Dune', 'Devil Wears Prada']
            snacks = {'Popcorn': 150, 'Samosa': 100, 'Fries': 120, 'Nachos': 100, 'Coca Cola': 70, 'Pepsi': 70}
            
            if ch == 1:                                             # the user wants to book in IMAX
                print("Welcome to IMAX Booking! ")
                print()
                # gather details of the booking from user
                v_mname = input("Enter the movie name: ")
                v_fname = input("Enter your first name: ")
                v_phno = int(input("Enter your phone number: "))
                v_tic = int(input("Enter the total number of tickets: "))
                v_snacks = input("Order your snacks (separate by comma): ")
                ticket_cost = 300*v_tic
                snacks_cost = 150*len(v_snacks.split(','))
                total_cost = ticket_cost + snacks_cost              # calculate the total cost of the user's purchases
                if total_cost >= 1000:                              # give a 2% discount if the total cost of purchase is more than ₹1000
                    total_cost = total_cost - (2*total_cost)/100
                    print("You have received a 2% discount on your total cost! The new amount is: ", total_cost)
                else:
                    print("The total amount is: ", total_cost)
                # end if
                # insert and commit the booking details into the table imax_booking of the database movie_tickets
                v_ins = "insert into imax_booking values('{}','{}','{}','{}','{}','{}')".format(v_mname,v_fname,v_phno,v_tic,v_snacks,total_cost)
                c.execute(v_ins)
                conn.commit()
                print("Congratulations!")
                print("Ticket(s) Booked!")
                print("Thank you for visiting PVR theatre. Enjoy the movie! ")
                print()

            elif ch == 2:                                           # the user wants to book in PVR Gold
                print("Welcome to PVR Gold Booking!")
                print()
                # gather details of the booking from user
                v_mname = input("Enter the movie name: ")
                v_fname = input("Enter your first name: ")
                v_phno = int(input("Enter your phone number: "))
                v_tic = int(input("Enter the total number of tickets: "))
                v_snacks = input("Order your snacks (separate by comma): ")
                ticket_cost = 500*v_tic
                snacks_cost = 150*len(v_snacks.split(','))
                total_cost = ticket_cost + snacks_cost              # calculate the total cost of the user's purchases
                if total_cost >= 1000:                              # give a 2% discount if the total cost of purchase is more than ₹1000
                    total_cost = total_cost - (2*total_cost)/100
                    print("You have received a 2% discount on your total cost! The new amount is: ", total_cost)
                else:
                    print("The total amount is: ", total_cost)
                # end if
                # insert and commit the booking details into the table pvr_gold_booking of the database movie_tickets
                v_ins = "insert into pvr_gold_booking values('{}','{}','{}','{}','{}','{}')".format(v_mname,v_fname,v_phno,v_tic,v_snacks,total_cost)
                c.execute(v_ins)
                conn.commit()
                print("Congratulations!")
                print("Ticket(s) Booked!")
                print("Thank you for visiting PVR theatre. Enjoy the movie! ")
                print()

            elif ch == 3:                                           # the user wants to book in P[XL]
                print("Welcome to P[XL] Booking")
                print()
                # gather details of the booking from user
                v_mname = input("Enter the movie name: ")
                v_fname = input("Enter your first name: ")
                v_phno = int(input("Enter your phone number: "))
                v_tic = int(input("Enter the total number of tickets: "))
                v_snacks = input("Order your snacks (separate by comma): ")
                ticket_cost = 200*v_tic
                snacks_cost = 150*len(v_snacks.split(','))
                total_cost = ticket_cost + snacks_cost              # calculate the total cost of the user's purchases
                if total_cost >= 1000:                              # give a 2% discount if the total cost of purchase is more than ₹1000
                    total_cost = total_cost - (2*total_cost)/100
                    print("You have received a 2% discount on your total cost! The new amount is: ", total_cost)
                else:
                    print("The total amount is: ", total_cost)
                # end if
                 # insert and commit the booking details into the table pxl_booking of the database movie_tickets
                v_ins = "insert into pxl_booking values('{}','{}','{}','{}','{}','{}')".format(v_mname,v_fname,v_phno,v_tic,v_snacks,total_cost)
                c.execute(v_ins)
                conn.commit()
                print("Congratulations!")
                print("Ticket(s) Booked!")
                print("Thank you for visiting PVR theatre. Enjoy the movie! ")
                print()
            
            elif ch==4:                                             # the user wants to view the details of the table imax_booking 
                c.execute("select * from imax_booking")
                row=c.fetchall()                                    # gather all the data of the rows of the table
                for i in row:
                    print("Details of the IMAX Booking: ", i)
                # end for

            elif ch==5:                                             # the user wants to view the details of the table pvr_gold_booking
                c.execute('select * from pvr_gold_booking')
                row=c.fetchall()                                    # gather all the data of the rows of the table
                for i in row:
                    print("Details of the PVR Gold Booking: ", i)
                # end for

            elif ch==6:                                             # the user wants to view the details of the table pxl_booking
                c.execute('select * from pxl_booking')
                row=c.fetchall()                                    # gather all the data of the rows of the table
                for i in row:
                    print("Details of the P[XL] Booking: ", i)
                # end  

            elif ch==7:                                             # the user wants to exit the program
                break

            else:                                                   # the user has entered an invalid input
                print("Enter a valid option")
            # end if
            user_continue = input("Do you want to continue or not: (yes/no)")
        
        else:
            break
        # end if
    else:
        break
    # end if

# end while
c.close()                                                           # close the connection


