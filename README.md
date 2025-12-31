<h1>Amazon Price Checker</h1>

A Python script that monitors Amazon product prices and sends email alerts when the price drops below a specified threshold.


<h2>Project Overview</h2>
This script scrapes Amazon product pages using BeautifulSoup, extracts the current price, and automatically sends you an email notification when the price falls below your specified threshold. It's currently set up to monitor an Instant Pot, but you can easily adapt it to track any product you're interested in.


<h2>The Process</h2>
The program scrapes the product page to extract both the dollar and cent values separately, then combines them into a clean price. It also grabs the product title and cleans up any extra whitespace. When the price drops below $100 (or whatever threshold you set), it fires off an email alert using Gmail's SMTP server.


<h2>Future Improvements</h2>
Right now the script uses a demo URL, but it would be great to set this up to monitor actual Amazon products. I'm also thinking about adding support for multiple products and maybe scheduling it to run automatically. The code could also benefit from some error handling in case Amazon changes their page structure or the connection fails.




This project was completed as part of Day 47 of the 100 Days of Python course by App Brewery.