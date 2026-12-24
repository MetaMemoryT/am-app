import sqlite3
conn= sqlite3.connect('data.db')
 
# cursor object
cur = conn.cursor()
 
# Drop the user table if already exists.
cur.execute("DROP TABLE IF EXISTS user")
 
# Creating table
table = """ CREATE TABLE user (
            user_id INTEGER PRIMARY KEY,
            first_name CHAR(25),
            last_name CHAR(25),
            username CHAR(25),
            password CHAR(25),
            session CHAR(25),
            balance CHAR(25),
            ordersLeftToday INTEGER,
            partState INTEGER,
            activeTradeProfit CHAR(25)
        ); """
 
cur.execute(table)
 
print("Table is Ready")

sql = '''INSERT INTO user(first_name,last_name,username,password,session,balance,ordersLeftToday,partState,activeTradeProfit)
        VALUES(?,?,?,?,?,?,?,?,?) '''
print("test1")
cur.execute(sql, ("John", "Doe", "aa", "aa", "a1", "49.00", 20, 1, "0.00"))
print("test2")
conn.commit()
print("test3")
cur.execute(sql, ("Mary", "Jane", "bb", "bb", "a2", "0.00", 20, 1, "0.00"))
print("test4")
conn.commit()

cur.execute(sql, ("John", "Simon", "toad", "toad9", "a3", "49.00", 20, 1, "0.00"))
print("test4a")
conn.commit()
print("test5")

cur.execute("DROP TABLE IF EXISTS parts")

# Creating table
table = """ CREATE TABLE parts (
            part_id INTEGER PRIMARY KEY,
            name CHAR(25),
            img_path CHAR(25),
            price CHAR(25)
        ); """
 
cur.execute(table)

sql2 = '''INSERT INTO parts(name,img_path,price)
        VALUES(?,?,?) '''

print("part1")
# https://www.yesterdaystractors.com/cgi-bin/store/model_parts.cgi?SearchArea=Allis-Chalmers&&md=B&cat=Brakes&r=mcats
cur.execute(sql2, ("Brake Adjusting Screw", "img/brake_adjusting_screw.jpeg", "26.30"))
conn.commit()

print("part2")
cur.execute(sql2, ("Brake Band Assembly", "img/brake_band_assembly.jpg", "40.00"))
conn.commit()

print("part3")
cur.execute(sql2, ("Brake Drum", "img/brake_drum.jpg", "65.95"))
conn.commit()

print("part4")
cur.execute(sql2, ("Brake Lining", "img/brake_lining.jpeg", "12.50"))
conn.commit()

print("part5")
cur.execute(sql2, ("Brake Pivot Pin", "img/brake_pivot_pin.jpeg", "11.44"))
conn.commit()

print("test6")

print("test7")

# Drop the img table if already exists.
cur.execute("DROP TABLE IF EXISTS img")

# Creating table
table = """ CREATE TABLE img (
            img_id INTEGER PRIMARY KEY,
            caption CHAR(225),
            img_path CHAR(50),
            date CHAR(50),
            description CHAR(300)
        ); """
 
cur.execute(table)

sql2 = '''INSERT INTO img(caption,img_path,date,description)
        VALUES(?,?,?,?) '''

print("test8")
cur.execute(sql2, ("Bent banding rod", "img-out-vcs/IMG_1835.jpeg", "2026-11-15", "From time to time tools break, this tool helps wrap the banding around the recycling bales."))
conn.commit()

print("test9")
cur.execute(sql2, ("Recycling truck", "img-out-vcs/IMG_1837.jpeg", "2026-11-16", "This truck and trailer picks up cardboard and recycling."))
conn.commit()

print("test10")
cur.execute(sql2, ("Water Plant Addition", "img-out-vcs/IMG_1875.jpeg", "2026-12-14", "This is the addition on the water plant."))
conn.commit()

print("test11")
cur.execute(sql2, ("Lift Station Addition", "img-out-vcs/IMG_1871.jpeg", "2026-12-14", "This is the addition on the lift station."))
conn.commit()


print("test12")
cur.execute(sql2, ("Clean up eWaste", "img-out-vcs/IMG_1885.jpeg", "2026-12-14", "Here we cleaned up E-Waste so that we can push snow in this area."))
conn.commit()

print("test13")
cur.execute(sql2, ("Garbage Truck Repairs", "img-out-vcs/IMG_1471.jpeg", "2026-12-16", "The garbage truck compactor caved in so major welding work was done on the body and frame."))
conn.commit()

print("test14")
cur.execute(sql2, ("Sidewalk before", "img-out-vcs/IMG_1163.jpeg", "2026-12-16", "The sidewalk before we filled dirt in the sides."))
conn.commit()

print("test15")
cur.execute(sql2, ("Sidewalk after", "img-out-vcs/IMG_1164.jpeg", "2026-12-16", "The sidewalk after we filled dirt in the sides."))
conn.commit()

print("test16")
cur.execute(sql2, ("The new Shoal Lake Water Park", "img-out-vcs/IMG_1715.jpeg", "2026-12-16", "This is the new Shoal Lake Water Park."))
conn.commit()

print("test17")
cur.execute(sql2, ("Flooring on Flat-deck trailer", "img-out-vcs/IMG_1797.jpeg", "2026-12-16", "This is the new flooring on the flat-deck trailer."))
conn.commit()

print("test18")
cur.execute("select * from img")
for row in cur:
        print("row[1]: ", row[1])

# Close the connection
conn.close()