# NIPMaker
As we know, an employee identification number (NIP) consists of 18 digits. These digits are not random but follow a specific sequence: \
the first 8 digits represent the date of birth; \
   &ensp the next 6 digits indicate the year and month the employee was appointed as a probationary civil servant (CPNS) \
   &ensp the following 1 digit denotes the employee's gender \
   &ensp and the final 3 digits serve as a sequence number to prevent duplicate identification numbers. \
   &ensp YYYYMMDD-YYYYMM-G-SSS \
Example: 199910112015031002 \
  From that alone allow us to know their birthday, the day they was appointed as a probationary civil servant, and their gender, \
  if from their NIP we can know all that, that mean it works the other way around, knowing their birthday and gender allow us to guess their NIP, \
  even better if you know the year and month they became CPNS.\
# GUIDE 
Nah, this tool works by making a worldlist based on your inputs, example: \
   &ensp Min Birth Years: 2000, \
   &ensp Max Birth Years: 2000, \
   &ensp Min Birth Months: 5, \
   &ensp Max Birth Months: 5, \
if you know the employee birthday, then make the min and max have the same value, else, \
   &ensp Min Birth Years: 2000, \
   &ensp Max Birth Years: 2003, \
   &ensp Min Birth Months: 5, \
   &ensp Max Birth Months: 12, \
if you dont know, you can input 2 different values, the first or min is where the tool will start counting, \
if it reaches the max, it will be done or move to next parameter, \
like, the tool start at year 2000 month 5, it will increase by 1 until it reaches the max month, \
which is 12, if it reaches 12, it will start from 5 again, but at different year, year 2001, month 5. \
