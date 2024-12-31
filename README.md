# Finance Calendar

#### Video Demo:  <(https://youtu.be/eZjpEIA6KH8)>

#### Description:

A web application for personal usage, combining a calendar interface with expense tracking functionality.
Built with Flask and SQLite, this app helps users manage both their schedule and finances in one integrated tool.

### Key Features
- Calendar Management
  - Monthly calendar with visual indicators
  - Daily notes with time tracking
  - Favorite notes system
  - Easy navigation between months and years

- Expense Tracking
  - Daily expense recording with categories (Alimentação, Transporte, Lazer, Saúde, Educação, Outros)
  - Monthly expense summaries
  - Category-based analysis
  - Year-over-year comparisons with charts

### Project Structure
The project consists of four main files:
1. app.py
    - Core Flask application
    - Database operations and routing
    - Calendar calculations
    - Data processing logic

2. templates/index.html
    - Main calendar view
    - Interactive expense charts
    - Monthly summaries

3. templates/day_detail.html
    - Daily expense and note management
    - Add/delete functionality
    - Tabbed interface

4. static/calendar.css
    - Calendar grid styling
    - Responsive design
    - Visual indicators

### Technologies Used
- Backend: Python with Flask
- Database: SQLite
- Frontend: HTML, CSS, JavaScript
- Frameworks: Bootstrap (for modals, tabs, and layout), Chart.js (for expense comparisons)

### How to Use
- Adding Notes:
  - Click on any day
  - Click "Adicionar Nota"
  - Fill in the note details and time
  - Mark as favorite if needed to see it directly on the calendar

- Managing Expenses:
  - Click on any day
  - Go to "Despesas" tab
  - Add expenses with category and amount
  - View daily and monthly totals

- Viewing Statistics:
  - Check "Resumo de Despesas" for category breakdowns
  - Use "Comparativo de Despesas" to see year-over-year changes
  - Hover over days with favorite notes to see them

### How I Created This Project
At first, I wanted to create a game since I'm a huge gaming fan, but when I thought about what would actually help me in real life, I realized a calendar with expense tracking would be way more useful. I started with just a basic idea - having a simple calendar where I could add notes and save my expenses.

After getting the basic files working (the ones I mentioned above), I started adding more features. The first version was pretty simple - you couldn't even go to the next month, there were no indicators showing if a day had notes or expenses, and it just stored expenses without adding them up.

Then it hit me that having daily and monthly totals would be super helpful for managing my money, so I added that. While using the app, I thought "it would be nice to know exactly where my money is going", so I created categories for different types of expenses. This made it much easier to see my spending patterns.

I even tried to make it cooler by adding Steam data through their API (I wanted to track my gaming hours), but that didn't work out because Steam only gives the last 2 weeks of data and doesn't show specific daily playtime. So I dropped that idea.

The last big features I added were the expense comparisons and easier navigation - buttons to jump between years and a quick way to get back to today's date. It turned out pretty different from my first version, but I'm happy with how it helps me track my spending!

### Challenges Faced
When I first started, I spent a lot of time just thinking about how to build this project - planning the routes and figuring out how to make the HTML and CSS work the way I wanted. My first big challenge was getting the get_month_details function to work right - it took me a while to understand the logic needed to make a proper calendar. After that, I decided to learn SQLite3 syntax because I didn't want to use the CS50 library. This part was actually easier than I thought since it's pretty similar to what we used in class.

The app.py part went pretty smoothly after that. Most of the syntax and routes I used were things we learned in class, so I just had to look up a few things here and there. But to make it actually work, I needed to write some HTML, and that wasn't so easy. My biggest struggle was with HTML and CSS - there are so many tags and different ways to style things, and honestly, I'm not a big fan of frontend stuff. At first, I kind of ignored CSS and focused on making the backend work with just basic frontend, just to see if my ideas would work. After using Jinja to set up the loops for the calendar days, I finally got the calendar looking how I wanted, and then I could start working on day_detail.html. It was similar to index.html - lots of tags to learn about, but it was a bit easier since I already had some experience from the first file.

After getting the basic structure of app.py, index.html, and day_detail.html done, it was time to add some CSS to make it look better and see how I could add new features. This was definitely the hardest part because I really don't like design stuff. I had to read a lot and used ChatGPT to help me figure things out. But finally, I had a working calendar where you could click on days and add notes and expenses.

Next, I wanted to make it look nicer for myself, so I added some cool features like highlighting the current day, showing which days have notes, and letting you hover over days to see favorite notes. I had to make more changes to the CSS and both HTML files, but it wasn't too bad (with a little help from ChatGPT).

After all that, I realized what I really needed was to focus on the expenses part to help me manage my money better (which I'm not great at). First, I made both the monthly calendar and daily views show the total amount spent per day/month, and show which days had expenses. This was pretty straightforward using SQLite3 and Jinja - I just needed to add different visual markers for days with expenses versus days with notes.

Then I thought about looking at my expenses over a longer period, so I added the "resumo de despesas" and "comparativo de despesas" sections. For this, I used Chart.js, which I found after some research. It took a few days of reading and testing to get it working, but it was still easier than dealing with CSS (really not my thing). For most of the containers in my HTML, I used Bootstrap, which we learned in class and I really liked.

Finally, I just had to clean up my code and make it look better. I used ChatGPT like I would use CS50 style to help with this, and I removed some things that weren't really useful, like the Steam API stuff (since I could only get the last 2 weeks of total play time, not daily sessions).

### Conclusion
Overall it was a pretty fulfilling experience. At first I thought it was too much and I wouldn't be able to do a proper job even though I have a lot of self confidence, and I've hit some walls when dealing with HTML/CSS and some weird errors that made no sense on my app.py. But after some weeks struggling (I would say it took me around 2 to 3 months doing it using few hours of my day), I believe I created a pretty useful tool that will assist me in my daily life.
