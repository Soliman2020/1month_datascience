import streamlit as st
from streamlit.runtime.state import WidgetArgs

# Page configuration
st.set_page_config(
    page_title="Python for Data Science Course",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for better styling
st.markdown(
    """
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: bold;
    }
    .section-header {
        font-size: 1.8rem;
        color: #2ca02c;
        margin-top: 2rem;
        margin-bottom: 1rem;
        border-bottom: 2px solid #2ca02c;
        padding-bottom: 0.5rem;
    }
    .topic-header {
        font-size: 1.3rem;
        color: #ff7f0e;
        margin-top: 1.5rem;
        margin-bottom: 0.8rem;
    }
    .info-box {
        background-color: #f0f8ff;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
        margin: 1rem 0;
    }
    .code-description {
        background-color: #f5f5f5;
        padding: 1rem;
        border-radius: 5px;
        margin-bottom: 1rem;
        font-style: italic;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# Initialize session state for navigation
if "current_section" not in st.session_state:
    st.session_state.current_section = "Python Basics for Data Science"
if "current_topic" not in st.session_state:
    st.session_state.current_topic = "Introduction"

# Sidebar navigation
with st.sidebar:
    st.markdown("## 📚 CIB Course Navigation")
    st.markdown("---")

    # Main sections
    sections = {
        "Python Basics for Data Science": [
            "Introduction",
            "Data Types",
            "Basic String Operations",
            "Control Structures",
            "Functions",
            "Exception Handling",
            "Classes",
            "Reading and Writing Files",
            "Loading Data with Pandas",
            "NumPy Basics",
        ],
        "Machine Learning with Python": [
            "Introduction to Machine Learning",
            "Supervised vs Unsupervised Learning",
            "Regression vs Classification",
            "Simple Linear Regression",
            "Multiple Linear Regression",
            "Regression Metrics",
            "Logistic Regression",
            "K-Nearest Neighbors (KNN)",
            "Decision Tree Classifier",
            "Support Vector Machine (SVM)",
            "Classification Metrics",
            "Introduction to Clustering",
            "K-Means Clustering",
            "DBSCAN Clustering",
            "Clustering Metrics",
            "Overfitting vs Underfitting",
            "Train-Test Split",
            "K-Fold Cross Validation",
            "Ensemble Methods",
        ],
        "Data Analysis with Python": [
            "Introduction to Data Analysis",
            "EDA with Pandas - Introduction",
            "Reading and Writing Files",
            "Summary Functions",
            "Grouping & Sorting",
            "Indexing, Selecting & Assigning",
            "Data Types and Missing Values",
            "Renaming and Combining",
            "Reading SQL Databases",
        ],
        "Data Visualization with Python": [
            "Introduction to Data Visualization",
            "Visualization with Pandas",
            "Basic Visualization with Matplotlib",
            "Advanced Visualization with Matplotlib",
            "Visualization with Seaborn",
            "PyWaffle and WordCloud",
            "Folium: Generating Maps",
            "Visualization with Plotly Express",
            "Visualization with Plotly Graph Objects",
            "Dash from Plotly",
            "Streamlit Mastering",
        ],
    }

    st.session_state.current_section = st.selectbox(
        "Select Section:", list(sections.keys()), index=0
    )

    st.markdown("---")

    # Topics for selected section
    if st.session_state.current_section in sections:
        st.markdown(f"### Topics in {st.session_state.current_section.split(' ')[0]}:")
        st.session_state.current_topic = st.radio(
            "Select Topic:", sections[st.session_state.current_section]
        )

    st.markdown("---")
    st.markdown("### 👨‍🏫 About")
    st.info(
        "This comprehensive course was created by CLS instructor engineer: [**Mohamed Soliman**](https://www.linkedin.com/in/mohamed-hamed-soliman/) with AI assistance, It covers Python programming for data science, Machine Learning, Data Analysis, and Data Visualization by Python."
    )
    st.success("Version 1.5 20251103")

# Main content area
st.markdown(
    '<div class="main-header">🐍 Python for Data Science - Complete Course</div>',
    unsafe_allow_html=True,
)

# Section 1: Python Basics for Data Science
if st.session_state.current_section == "Python Basics for Data Science":
    if st.session_state.current_topic == "Introduction":
        st.markdown(
            '<div class="section-header">📖 Introduction to Python for Data Science</div>',
            unsafe_allow_html=True,
        )

        st.markdown("""
        ### Welcome to Python for Data Science!

        Python has become the **de facto standard** for data science and machine learning. This course will teach you
        the essential Python skills needed for data science applications.

        #### Why Python for Data Science?

        - **Easy to Learn**: Clean and readable syntax
        - **Powerful Libraries**: NumPy, Pandas, Scikit-learn, Matplotlib, and more
        - **Large Community**: Extensive support and resources
        - **Versatile**: From data analysis to deep learning
        - **Industry Standard**: Used by Google, Netflix, NASA, and many others
        """)

        st.markdown("---------")
        st.markdown("""
        **📌 Course Prerequisites:**
        - Basic computer skills
        - Willingness to learn
        - Python 3.x installed on your computer _or using [Google Colab](https://colab.research.google.com/)_.
        """)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("### Your First Python Program")

        code1 = """# This is a comment
print("Hello, Data Science!")
print("Welcome to Python programming!")

# Variables and basic operations
name = "Data Scientist"
experience_years = 2
print(f"I am a {name} with {experience_years} years of experience")"""

        st.code(code1, language="python", line_numbers=True)

        st.markdown("**Output:**")
        st.code(
            """Hello, Data Science!
Welcome to Python programming!
I am a Data Scientist with 2 years of experience""",
            language="text",
        )

    elif st.session_state.current_topic == "Data Types":
        st.markdown(
            '<div class="section-header">📊 Python Data Types</div>',
            unsafe_allow_html=True,
        )

        st.markdown("""
        Python has several built-in data types that are essential for data science. Let's explore the most important ones:
        """)

        # Lists
        st.markdown('<div class="topic-header">1. Lists</div>', unsafe_allow_html=True)
        st.markdown("""
        Lists are **ordered, mutable collections** that can contain items of different types.
        They are one of the most versatile data structures in Python.
        """)

        code_lists = """# Creating lists
numbers = [1, 2, 3, 4, 5]
mixed_list = [1, "Hello", 3.14, True]
nested_list = [[1, 2], [3, 4], [5, 6]]

# Accessing elements (indexing starts at 0)
print(numbers[0])      # Output: 1
print(numbers[-1])     # Output: 5 (last element)

# Slicing
print(numbers[1:4])    # Output: [2, 3, 4]
print(numbers[:3])     # Output: [1, 2, 3]
print(numbers[2:])     # Output: [3, 4, 5]

# List methods
numbers.append(6)      # Add element at end
numbers.insert(0, 0)   # Insert at specific position
numbers.remove(3)      # Remove specific value
popped = numbers.pop() # Remove and return last element

# List operations
list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2    # [1, 2, 3, 4, 5, 6]
repeated = list1 * 2        # [1, 2, 3, 1, 2, 3]
length = len(list1)         # 3

# Checking membership
print(2 in list1)      # Output: True"""

        st.code(code_lists, language="python", line_numbers=True)

        # Tuples
        st.markdown('<div class="topic-header">2. Tuples</div>', unsafe_allow_html=True)
        st.markdown("""
        Tuples are **ordered, immutable collections**. Once created, they cannot be modified.
        They are useful for data that shouldn't change.
        """)

        code_tuples = """# Creating tuples
coordinates = (10.5, 20.3)
single_element = (42,)  # Note the comma!
mixed_tuple = (1, "Hello", 3.14, True)

# Accessing elements
print(coordinates[0])   # Output: 10.5
print(coordinates[-1])  # Output: 20.3

# Tuple unpacking
x, y = coordinates
print(f"x: {x}, y: {y}")

# Multiple assignment
name, age, city = ("Alice", 30, "New York")

# Tuples are immutable
# coordinates[0] = 5  # This would raise an error!

# Tuple methods
numbers = (1, 2, 3, 2, 4, 2)
count = numbers.count(2)    # Output: 3
index = numbers.index(3)    # Output: 2

# Converting between lists and tuples
my_list = [1, 2, 3]
my_tuple = tuple(my_list)
back_to_list = list(my_tuple)"""

        st.code(code_tuples, language="python", line_numbers=True)

        # Sets
        st.markdown('<div class="topic-header">3. Sets</div>', unsafe_allow_html=True)
        st.markdown("""
        Sets are **unordered collections of unique elements**. They are perfect for removing duplicates
        and performing mathematical set operations.
        """)

        code_sets = """# Creating sets
numbers = {1, 2, 3, 4, 5}
mixed_set = {1, "Hello", 3.14, True}
empty_set = set()  # Note: {} creates an empty dict, not set!

# Adding and removing elements
numbers.add(6)
numbers.remove(3)       # Raises error if not found
numbers.discard(10)     # Doesn't raise error if not found
popped = numbers.pop()  # Remove and return arbitrary element

# Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

union = set1 | set2              # {1, 2, 3, 4, 5, 6}
intersection = set1 & set2       # {3, 4}
difference = set1 - set2         # {1, 2}
symmetric_diff = set1 ^ set2     # {1, 2, 5, 6}

# Checking membership (very fast!)
print(3 in set1)  # Output: True

# Removing duplicates from a list
list_with_dupes = [1, 2, 2, 3, 3, 3, 4]
unique_list = list(set(list_with_dupes))
print(unique_list)  # Output: [1, 2, 3, 4]"""

        st.code(code_sets, language="python", line_numbers=True)

        # Dictionaries
        st.markdown(
            '<div class="topic-header">4. Dictionaries</div>', unsafe_allow_html=True
        )
        st.markdown("""
        Dictionaries are **unordered collections of key-value pairs**. They are extremely important
        for data science as they map to JSON and are used extensively in data manipulation.
        """)

        code_dicts = """# Creating dictionaries
student = {
    "name": "Alice",
    "age": 25,
    "grades": [85, 90, 92],
    "is_active": True
}

# Accessing values
print(student["name"])           # Output: Alice
print(student.get("age"))        # Output: 25
print(student.get("city", "N/A")) # Output: N/A (default value)

# Adding and modifying
student["city"] = "New York"     # Add new key-value pair
student["age"] = 26              # Modify existing value

# Removing items
del student["is_active"]
grade = student.pop("grades")    # Remove and return value
last_item = student.popitem()    # Remove and return last item

# Dictionary methods
keys = student.keys()            # Get all keys
values = student.values()        # Get all values
items = student.items()          # Get all key-value pairs

# Checking membership
print("name" in student)         # Output: True

# Iterating through dictionary
for key, value in student.items():
    print(f"{key}: {value}")

# Dictionary comprehension
squares = {x: x**2 for x in range(1, 6)}
print(squares)  # Output: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Nested dictionaries
employees = {
    "emp1": {"name": "John", "dept": "IT"},
    "emp2": {"name": "Jane", "dept": "HR"}
}
print(employees["emp1"]["name"])  # Output: John"""

        st.code(code_dicts, language="python", line_numbers=True)

        # Comparison table
        st.markdown("### 📋 Quick Comparison")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.markdown("**Lists**")
            st.markdown("- Ordered ✓")
            st.markdown("- Mutable ✓")
            st.markdown("- Duplicates ✓")
            st.markdown("- Syntax: `[]`")

        with col2:
            st.markdown("**Tuples**")
            st.markdown("- Ordered ✓")
            st.markdown("- Immutable ✓")
            st.markdown("- Duplicates ✓")
            st.markdown("- Syntax: `()`")

        with col3:
            st.markdown("**Sets**")
            st.markdown("- Unordered ✗")
            st.markdown("- Mutable ✓")
            st.markdown("- No duplicates ✗")
            st.markdown("- Syntax: `{}`")

        with col4:
            st.markdown("**Dictionaries**")
            st.markdown("- Ordered* ✓")
            st.markdown("- Mutable ✓")
            st.markdown("- Unique keys ✓")
            st.markdown("- Syntax: `{k:v}`")

        st.caption("*Dictionaries maintain insertion order from Python 3.7+")

    elif st.session_state.current_topic == "Basic String Operations":
        st.markdown(
            '<div class="section-header">🔤 Basic String Operations</div>',
            unsafe_allow_html=True,
        )

        st.markdown("""
        Strings are **sequences of characters** and are fundamental in data science for handling text data.
        Python provides powerful string manipulation capabilities.
        """)

        code_strings = """
# Creating strings
single_quotes = 'Hello'
double_quotes = "World"

# String concatenation
greeting = single_quotes + " " + double_quotes
print(greeting)  # Output: Hello World

# String repetition
repeated = "Python! " * 3
print(repeated)  # Output: Python! Python! Python!

# String indexing and slicing
text = "Data Science"
print(text[0])      # Output: D
print(text[-1])     # Output: e
print(text[0:4])    # Output: Data
print(text[5:])     # Output: Science

# String length
length = len(text)  # Output: 12

# String methods - Case conversion
name = "john doe"
print(name.upper())       # Output: JOHN DOE
print(name.lower())       # Output: john doe
print(name.capitalize())  # Output: John doe
print(name.title())       # Output: John Doe

# String methods - Checking
email = "user@example.com"
print(email.startswith("user"))  # Output: True
print(email.endswith(".com"))    # Output: True
print("123".isdigit())           # Output: True
print("Hello".isalpha())         # Output: True
print("  ".isspace())            # Output: True

# String methods - Searching
sentence = "Python is awesome and Python is powerful"
print(sentence.find("Python"))      # Output: 0
print(sentence.count("Python"))     # Output: 2
print(sentence.index("awesome"))    # Output: 10

# String methods - Cleaning
messy = "  Hello World  "
print(messy.strip())      # Output: "Hello World"
print(messy.lstrip())     # Output: "Hello World  "
print(messy.rstrip())     # Output: "  Hello World"

# String methods - Replacement
text = "I love Java"
new_text = text.replace("Java", "Python")
print(new_text)  # Output: I love Python

# String splitting and joining
sentence = "Python,is,awesome"
words = sentence.split(",")
print(words)  # Output: ['Python', 'is', 'awesome']

joined = " ".join(words)
print(joined)  # Output: Python is awesome

# String formatting - f-strings (recommended)
name = "Alice"
age = 25
print(f"My name is {name} and I am {age} years old")

# String formatting - format method
print("My name is {} and I am {} years old".format(name, age))

# String formatting - with expressions
price = 49.99
print(f"The price is ${price:.2f}")  # Output: The price is $49.99
print(f"Square of 5 is {5**2}")      # Output: Square of 5 is 25

# Escape characters
quote = "She said, \"Python is amazing!\""
path = "C:\\Users\\Documents\\file.txt"
newline = "First line\\nSecond line"

# Raw strings (useful for regex patterns)
raw = r"C:\\Users\\Documents\\file.txt"  # Backslashes not escaped
"""

        st.code(code_strings, language="python", line_numbers=True)

        st.markdown("### 💡 Common String Use Cases in Data Science")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Data Cleaning:**")
            cleaning_code = """# Remove whitespace
df['name'] = df['name'].str.strip()

# Convert to lowercase
df['email'] = df['email'].str.lower()

# Replace values
df['text'] = df['text'].str.replace('old', 'new')"""
            st.code(cleaning_code, language="python")

        with col2:
            st.markdown("**Text Processing:**")
            processing_code = """# Extract parts of strings
df['domain'] = df['email'].str.split('@').str[1]

# Check if contains
df['has_python'] = df['skills'].str.contains('Python')

# String length
df['name_length'] = df['name'].str.len()"""
            st.code(processing_code, language="python")

    elif st.session_state.current_topic == "Control Structures":
        st.markdown(
            '<div class="section-header">🔀 Control Structures</div>',
            unsafe_allow_html=True,
        )

        st.markdown("""
        Control structures allow you to control the flow of your program's execution.
        They are essential for making decisions and repeating operations.
        """)

        # IF Statements
        st.markdown(
            '<div class="topic-header">1. IF Statements</div>', unsafe_allow_html=True
        )
        st.markdown("Make decisions in your code based on conditions.")

        code_if = """# Basic if statement
age = 18
if age >= 18:
    print("You are an adult")

# if-else statement
temperature = 25
if temperature > 30:
    print("It's hot outside")
else:
    print("It's not too hot")

# if-elif-else statement
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"
print(f"Your grade is: {grade}")

# Nested if statements
username = "admin"
password = "secret123"

if username == "admin":
    if password == "secret123":
        print("Access granted")
    else:
        print("Incorrect password")
else:
    print("User not found")

# Multiple conditions with logical operators
age = 25
has_license = True

if age >= 18 and has_license:
    print("You can drive")

# Using 'or' operator
day = "Saturday"
if day == "Saturday" or day == "Sunday":
    print("It's the weekend!")

# Using 'not' operator
is_raining = False
if not is_raining:
    print("No need for an umbrella")

# Ternary operator (conditional expression)
age = 20
status = "Adult" if age >= 18 else "Minor"
print(status)  # Output: Adult

# Checking multiple values
fruit = "apple"
if fruit in ["apple", "banana", "orange"]:
    print("This is a common fruit")"""

        st.code(code_if, language="python", line_numbers=True)

        # FOR Loops
        st.markdown(
            '<div class="topic-header">2. FOR Loops</div>', unsafe_allow_html=True
        )
        st.markdown("Iterate over sequences (lists, tuples, strings, etc.).")

        code_for = """# Basic for loop
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Loop with range
for i in range(5):
    print(i)  # Output: 0, 1, 2, 3, 4

# Range with start and end
for i in range(2, 7):
    print(i)  # Output: 2, 3, 4, 5, 6

# Range with step
for i in range(0, 10, 2):
    print(i)  # Output: 0, 2, 4, 6, 8

# Loop through string
for char in "Python":
    print(char)

# Loop with enumerate (get index and value)
names = ["Alice", "Bob", "Charlie"]
for index, name in enumerate(names):
    print(f"{index}: {name}")

# Output:
# 0: Alice
# 1: Bob
# 2: Charlie

# Loop with enumerate starting from 1
for index, name in enumerate(names, start=1):
    print(f"{index}. {name}")

# Loop through dictionary
student = {"name": "Alice", "age": 25, "grade": "A"}
for key, value in student.items():
    print(f"{key}: {value}")

# Nested loops
for i in range(1, 4):
    for j in range(1, 4):
        print(f"({i}, {j})", end=" ")
    print()  # New line after each row

# Loop with break (exit loop early)
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
for num in numbers:
    if num == 5:
        break  # Stop when we hit 5
    print(num)  # Output: 1, 2, 3, 4

# Loop with continue (skip current iteration)
for num in range(1, 11):
    if num % 2 == 0:
        continue  # Skip even numbers
    print(num)  # Output: 1, 3, 5, 7, 9

# Loop with else (executes if loop completes without break)
for num in range(1, 6):
    print(num)
else:
    print("Loop completed successfully")

# Zip function (iterate over multiple sequences)
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
for name, age in zip(names, ages):
    print(f"{name} is {age} years old")"""

        st.code(code_for, language="python", line_numbers=True)

        # WHILE Loops
        st.markdown(
            '<div class="topic-header">3. WHILE Loops</div>', unsafe_allow_html=True
        )
        st.markdown("Repeat code while a condition is true.")

        code_while = """# Basic while loop
count = 0
while count < 5:
    print(count)
    count += 1  # Important: update the counter!

# While loop with user input simulation
attempts = 0
max_attempts = 3
correct_password = "python123"

while attempts < max_attempts:
    password = input("Enter password: ")
    if password == correct_password:
        print("Access granted!")
        break
    else:
        attempts += 1
        print(f"Wrong password. Attempts left: {max_attempts - attempts}")
else:
    print("Too many failed attempts. Account locked.")

# While loop with continue
number = 0
while number < 10:
    number += 1
    if number % 2 == 0:
        continue  # Skip even numbers
    print(number)  # Output: 1, 3, 5, 7, 9

# Infinite loop with break condition
while True:
    user_input = input("Enter 'quit' to exit: ")
    if user_input.lower() == 'quit':
        break
    print(f"You entered: {user_input}")

# While loop for data processing
data = [10, 20, 30, 40, 50]
index = 0
while index < len(data):
    print(f"Processing item {index}: {data[index]}")
    index += 1

# While with complex condition
balance = 100
transaction_count = 0
max_transactions = 5

while balance > 0 and transaction_count < max_transactions:
    withdrawal = 20
    balance -= withdrawal
    transaction_count += 1
    print(f"Withdrawal: ${withdrawal}, Balance: ${balance}")"""

        st.code(code_while, language="python", line_numbers=True)

        # List Comprehensions
        st.markdown(
            '<div class="topic-header">4. List Comprehensions</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            "Create lists in a concise and readable way - a powerful Python feature!"
        )

        code_comprehensions = """# Basic list comprehension
squares = [x**2 for x in range(1, 6)]
print(squares)  # Output: [1, 4, 9, 16, 25]

# Equivalent to:
squares = []
for x in range(1, 6):
    squares.append(x**2)

# List comprehension with condition
even_numbers = [x for x in range(1, 11) if x % 2 == 0]
print(even_numbers)  # Output: [2, 4, 6, 8, 10]

# List comprehension with if-else
labels = ["Even" if x % 2 == 0 else "Odd" for x in range(1, 6)]
print(labels)  # Output: ['Odd', 'Even', 'Odd', 'Even', 'Odd']

# String manipulation
names = ["alice", "bob", "charlie"]
capitalized = [name.capitalize() for name in names]
print(capitalized)  # Output: ['Alice', 'Bob', 'Charlie']

# Nested list comprehension
matrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(matrix)
# Output: [[1, 2, 3], [2, 4, 6], [3, 6, 9]]

# Flattening a nested list
nested = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in nested for num in row]
print(flattened)  # Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Dictionary comprehension
squares_dict = {x: x**2 for x in range(1, 6)}
print(squares_dict)  # Output: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Set comprehension
unique_lengths = {len(word) for word in ["hello", "world", "python", "data"]}
print(unique_lengths)  # Output: {4, 5, 6}

# Filtering dictionary
student_scores = {"Alice": 85, "Bob": 92, "Charlie": 78, "Diana": 95}
high_scorers = {name: score for name, score in student_scores.items() if score >= 90}
print(high_scorers)  # Output: {'Bob': 92, 'Diana': 95}

# Real-world example: Data processing
temperatures_f = [32, 68, 86, 104, 122]
temperatures_c = [(temp - 32) * 5/9 for temp in temperatures_f]
print([f"{temp:.1f}" for temp in temperatures_c])
# Output: ['0.0', '20.0', '30.0', '40.0', '50.0']

# With multiple conditions
numbers = [x for x in range(1, 51) if x % 3 == 0 if x % 5 == 0]
print(numbers)  # Output: [15, 30, 45]"""

        st.code(code_comprehensions, language="python", line_numbers=True)

        st.markdown("### 🎯 When to Use Each Control Structure")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("""
            **Use FOR loops when:**
            - You know how many iterations needed
            - Iterating over a sequence
            - Using list comprehensions
            """)

        with col2:
            st.markdown("""
            **Use WHILE loops when:**
            - Number of iterations unknown
            - Waiting for a condition
            - Creating interactive programs
            """)

    elif st.session_state.current_topic == "Functions":
        st.markdown(
            '<div class="section-header">⚙️ Functions in Python</div>',
            unsafe_allow_html=True,
        )

        st.markdown("""
        Functions are reusable blocks of code that perform specific tasks. They help organize code,
        improve readability, and reduce repetition.
        """)

        # Defining Functions
        st.markdown(
            '<div class="topic-header">1. Defining Functions</div>',
            unsafe_allow_html=True,
        )

        code_functions = """# Basic function
def greet():
    print("Hello, World!")

greet()  # Call the function

# Function with parameters
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Alice")  # Output: Hello, Alice!

# Function with multiple parameters
def add_numbers(a, b):
    result = a + b
    return result

sum_result = add_numbers(5, 3)
print(sum_result)  # Output: 8

# Function with default parameters
def greet_with_title(name, title="Mr."):
    print(f"Hello, {title} {name}!")

greet_with_title("Smith")           # Output: Hello, Mr. Smith!
greet_with_title("Smith", "Dr.")    # Output: Hello, Dr. Smith!

# Function with multiple return values
def calculate(a, b):
    sum_val = a + b
    diff = a - b
    product = a * b
    quotient = a / b if b != 0 else None
    return sum_val, diff, product, quotient

results = calculate(10, 5)
print(results)  # Output: (15, 5, 50, 2.0)

# Unpacking return values
s, d, p, q = calculate(10, 5)
print(f"Sum: {s}, Difference: {d}")

# Function with keyword arguments
def create_profile(name, age, city, country):
    return f"{name}, {age} years old, from {city}, {country}"

profile = create_profile(name="Alice", age=25, city="New York", country="USA")
print(profile)

# Arbitrary number of arguments (*args)
def sum_all(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(sum_all(1, 2, 3))           # Output: 6
print(sum_all(1, 2, 3, 4, 5))     # Output: 15

# Arbitrary keyword arguments (**kwargs)
def print_info(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25, city="New York")

# Combining different parameter types
def complex_function(pos_arg, *args, default_arg="default", **kwargs):
    print(f"Positional: {pos_arg}")
    print(f"Args: {args}")
    print(f"Default: {default_arg}")
    print(f"Kwargs: {kwargs}")

complex_function(1, 2, 3, default_arg="custom", key1="value1", key2="value2")"""

        st.code(code_functions, language="python", line_numbers=True)

        # Function Examples
        st.markdown(
            '<div class="topic-header">2. Function Examples</div>',
            unsafe_allow_html=True,
        )

        code_examples = '''# Example 1: Temperature converter
def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    celsius = (fahrenheit - 32) * 5/9
    return celsius

print(f"25°C = {celsius_to_fahrenheit(25):.1f}°F")
print(f"77°F = {fahrenheit_to_celsius(77):.1f}°C")

# Example 2: Statistical functions
def calculate_mean(numbers):
    """Calculate the mean of a list of numbers"""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def calculate_median(numbers):
    """Calculate the median of a list of numbers"""
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    if n % 2 == 0:
        return (sorted_numbers[n//2-1] + sorted_numbers[n//2]) / 2
    else:
        return sorted_numbers[n//2]

data = [12, 15, 18, 20, 22, 25, 28]
print(f"Mean: {calculate_mean(data):.2f}")
print(f"Median: {calculate_median(data):.2f}")

# Example 3: String processing
def clean_text(text):
    """Clean and normalize text"""
    text = text.strip()
    text = text.lower()
    text = ' '.join(text.split())  # Remove extra spaces
    return text

def count_words(text):
    """Count words in text"""
    words = text.split()
    return len(words)

def get_word_frequency(text):
    """Get frequency of each word"""
    words = text.lower().split()
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
    return frequency

sample_text = "  Python  is  great and Python is powerful  "
cleaned = clean_text(sample_text)
print(f"Cleaned: '{cleaned}'")
print(f"Word count: {count_words(cleaned)}")
print(f"Frequency: {get_word_frequency(cleaned)}")

# Example 4: Validation function
def validate_email(email):
    """Basic email validation"""
    if '@' not in email:
        return False
    if email.count('@') != 1:
        return False
    if '.' not in email.split('@')[1]:
        return False
    return True

emails = ["user@example.com", "invalid.email", "user@domain"]
for email in emails:
    print(f"{email}: {'Valid' if validate_email(email) else 'Invalid'}")

# Example 5: Data processing
def filter_even_numbers(numbers):
    """Filter even numbers from a list"""
    return [num for num in numbers if num % 2 == 0]

def square_numbers(numbers):
    """Square each number in a list"""
    return [num ** 2 for num in numbers]

def process_data(numbers, operation='square'):
    """Process numbers based on operation"""
    if operation == 'square':
        return square_numbers(numbers)
    elif operation == 'filter_even':
        return filter_even_numbers(numbers)
    else:
        return numbers

numbers = [1, 2, 3, 4, 5, 6]
print(f"Squared: {process_data(numbers, 'square')}")
print(f"Even only: {process_data(numbers, 'filter_even')}")

# Example 6: Recursive function
def factorial(n):
    """Calculate factorial recursively"""
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print(f"Factorial of 5: {factorial(5)}")  # Output: 120

def fibonacci(n):
    """Calculate nth Fibonacci number"""
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

print(f"10th Fibonacci: {fibonacci(10)}")  # Output: 55'''

        st.code(code_examples, language="python", line_numbers=True)

        # Lambda Functions
        st.markdown(
            '<div class="topic-header">3. Lambda Functions</div>',
            unsafe_allow_html=True,
        )
        st.markdown("""
        Lambda functions are small anonymous functions defined with the `lambda` keyword.
        They are useful for short, simple operations.
        """)

        code_lambda = """# Basic lambda function
square = lambda x: x ** 2
print(square(5))  # Output: 25

# Equivalent regular function
def square_regular(x):
    return x ** 2

# Lambda with multiple arguments
add = lambda a, b: a + b
print(add(3, 5))  # Output: 8

multiply = lambda a, b, c: a * b * c
print(multiply(2, 3, 4))  # Output: 24

# Lambda with map() - apply function to all items
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(squared)  # Output: [1, 4, 9, 16, 25]

# Lambda with filter() - filter items based on condition
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # Output: [2, 4, 6, 8, 10]

# Lambda with sorted() - custom sorting
students = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 78}
]

# Sort by grade
sorted_students = sorted(students, key=lambda x: x["grade"], reverse=True)
for student in sorted_students:
    print(f"{student['name']}: {student['grade']}")

# Lambda with reduce() - aggregate values
from functools import reduce
numbers = [1, 2, 3, 4, 5]
product = reduce(lambda a, b: a * b, numbers)
print(product)  # Output: 120

sum_result = reduce(lambda a, b: a + b, numbers)
print(sum_result)  # Output: 15

# Lambda in list comprehension with conditional
numbers = [1, 2, 3, 4, 5, 6]
result = [(lambda x: x**2 if x % 2 == 0 else x**3)(x) for x in numbers]
print(result)  # Output: [1, 4, 27, 16, 125, 36]

# Multiple lambdas for different operations
operations = {
    'add': lambda a, b: a + b,
    'subtract': lambda a, b: a - b,
    'multiply': lambda a, b: a * b,
    'divide': lambda a, b: a / b if b != 0 else None
}

print(operations['add'](10, 5))       # Output: 15
print(operations['multiply'](10, 5))  # Output: 50

# Lambda for data cleaning
data = ["  hello  ", "  WORLD  ", "  Python  "]
cleaned = list(map(lambda x: x.strip().capitalize(), data))
print(cleaned)  # Output: ['Hello', 'World', 'Python']

# Lambda with pandas (common in data science)
# df['new_column'] = df['column'].apply(lambda x: x * 2)
# df_filtered = df[df['age'].apply(lambda x: x > 18)]

# When NOT to use lambda - too complex
# Bad: difficult to read
complex_bad = lambda x: x**2 if x > 0 else -x**2 if x < 0 else 0

# Good: use regular function for complex logic
def complex_good(x):
    if x > 0:
        return x ** 2
    elif x < 0:
        return -x ** 2
    else:
        return 0"""

        st.code(code_lambda, language="python", line_numbers=True)

        st.markdown("### 💡 Best Practices")

        st.markdown("""
        - **Use regular functions** for complex logic or when you need docstrings
        - **Use lambda functions** for simple, one-line operations
        - **Always add docstrings** to regular functions
        - **Keep functions focused** on a single task
        - **Use descriptive names** for functions and parameters
        - **Avoid side effects** - functions should return values, not modify global state
        """)

    elif st.session_state.current_topic == "Exception Handling":
        st.markdown(
            '<div class="section-header">🛡️ Exception Handling</div>',
            unsafe_allow_html=True,
        )

        st.markdown("""
        Exception handling allows your program to deal with errors gracefully instead of crashing.
        This is crucial for building robust data science applications.
        """)

        code_exceptions = '''# Basic try-except
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

# Multiple except blocks
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(f"Result: {result}")
except ValueError:
    print("Error: Please enter a valid number!")
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

# Catching multiple exceptions
try:
    # Some code that might raise exceptions
    value = int("abc")
except (ValueError, TypeError) as e:
    print(f"Error occurred: {e}")

# Generic exception handler
try:
    risky_operation = 10 / 0
except Exception as e:
    print(f"An error occurred: {type(e).__name__} - {e}")

# try-except-else
try:
    number = int("42")
except ValueError:
    print("Conversion failed!")
else:
    print("Conversion successful!")
    print(f"Number is: {number}")

# try-except-finally
try:
    file = open("data.txt", "r")
    content = file.read()
except FileNotFoundError:
    print("File not found!")
finally:
    print("This always executes")
    # Clean up code (close files, connections, etc.)

# Raising exceptions
def divide(a, b):
    if b == 0:
        raise ValueError("Divisor cannot be zero!")
    return a / b

try:
    result = divide(10, 0)
except ValueError as e:
    print(f"Error: {e}")

# Custom exceptions
class NegativeNumberError(Exception):
    """Exception raised for negative numbers"""
    pass

def square_root(number):
    if number < 0:
        raise NegativeNumberError("Cannot calculate square root of negative number!")
    return number ** 0.5

try:
    result = square_root(-4)
except NegativeNumberError as e:
    print(f"Error: {e}")

# Real-world example: Data validation
def validate_age(age):
    try:
        age = int(age)
        if age < 0 or age > 150:
            raise ValueError("Age must be between 0 and 150")
        return age
    except ValueError as e:
        print(f"Invalid age: {e}")
        return None

ages = ["25", "-5", "abc", "200", "30"]
for age in ages:
    validated = validate_age(age)
    if validated:
        print(f"Valid age: {validated}")

# Reading files safely
def read_file_safely(filename):
    try:
        with open(filename, 'r') as file:
            return file.read()
    except FileNotFoundError:
        print(f"File '{filename}' not found")
        return None
    except PermissionError:
        print(f"Permission denied to read '{filename}'")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

# API call simulation with retry
def fetch_data(url, max_retries=3):
    for attempt in range(max_retries):
        try:
            # Simulated API call
            if attempt < 2:  # Simulate failures
                raise ConnectionError("Connection failed")
            return {"status": "success", "data": [1, 2, 3]}
        except ConnectionError as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            if attempt == max_retries - 1:
                print("Max retries reached")
                return None
        except Exception as e:
            print(f"Unexpected error: {e}")
            return None

# Data processing with error handling
def process_data(data_list):
    results = []
    errors = []

    for i, item in enumerate(data_list):
        try:
            # Process item (example: convert to int and double it)
            processed = int(item) * 2
            results.append(processed)
        except ValueError:
            errors.append(f"Item {i}: '{item}' is not a valid number")
        except Exception as e:
            errors.append(f"Item {i}: Unexpected error - {e}")

    return results, errors

data = ["10", "20", "abc", "30", "40", "xyz"]
results, errors = process_data(data)
print(f"Results: {results}")
print(f"Errors: {errors}")

# Context managers for resource management
class DatabaseConnection:
    def __enter__(self):
        print("Opening database connection")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Closing database connection")
        if exc_type is not None:
            print(f"Exception occurred: {exc_type.__name__}")
        return False  # Don't suppress exceptions

try:
    with DatabaseConnection() as db:
        print("Working with database")
        # Simulating an error
        # raise ValueError("Database error!")
except Exception as e:
    print(f"Handled: {e}")'''

        st.code(code_exceptions, language="python", line_numbers=True)

        st.markdown("### 📋 Common Python Exceptions")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("""
            **Common Exceptions:**
            - `ValueError` - Invalid value
            - `TypeError` - Wrong type
            - `KeyError` - Missing dictionary key
            - `IndexError` - Invalid list index
            - `FileNotFoundError` - File doesn't exist
            - `ZeroDivisionError` - Division by zero
            """)

        with col2:
            st.markdown("""
            **Best Practices:**
            - Be specific with exceptions
            - Don't catch all exceptions blindly
            - Use `finally` for cleanup
            - Log errors for debugging
            - Provide helpful error messages
            - Use context managers (`with`)
            """)

    elif st.session_state.current_topic == "Classes":
        st.markdown(
            '<div class="section-header">🏗️ Object-Oriented Programming: Classes</div>',
            unsafe_allow_html=True,
        )

        st.markdown("""
        Classes allow you to create your own custom data types with attributes (data) and methods (functions).
        This is fundamental to organizing complex data science projects.
        """)

        code_classes = '''# Basic class definition
class Dog:
    def __init__(self, name, age):
        """Constructor method - called when creating a new instance"""
        self.name = name
        self.age = age

    def bark(self):
        """Method - function that belongs to the class"""
        return f"{self.name} says Woof!"

    def get_age_in_dog_years(self):
        """Calculate dog's age in dog years"""
        return self.age * 7

# Creating instances (objects)
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

print(dog1.name)                        # Output: Buddy
print(dog1.bark())                      # Output: Buddy says Woof!
print(dog1.get_age_in_dog_years())      # Output: 21

# Class with more features
class BankAccount:
    # Class variable (shared by all instances)
    bank_name = "Python Bank"
    total_accounts = 0

    def __init__(self, owner, balance=0):
        # Instance variables (unique to each instance)
        self.owner = owner
        self.balance = balance
        BankAccount.total_accounts += 1
        self.account_number = BankAccount.total_accounts

    def deposit(self, amount):
        """Deposit money into account"""
        if amount > 0:
            self.balance += amount
            return f"Deposited ${amount}. New balance: ${self.balance}"
        else:
            return "Invalid deposit amount"

    def withdraw(self, amount):
        """Withdraw money from account"""
        if amount > self.balance:
            return "Insufficient funds"
        elif amount <= 0:
            return "Invalid withdrawal amount"
        else:
            self.balance -= amount
            return f"Withdrew ${amount}. New balance: ${self.balance}"

    def get_balance(self):
        """Get current balance"""
        return f"Account balance: ${self.balance}"

    def __str__(self):
        """String representation of the object"""
        return f"Account #{self.account_number} - Owner: {self.owner}, Balance: ${self.balance}"

# Using the BankAccount class
account1 = BankAccount("Alice", 1000)
account2 = BankAccount("Bob", 500)

print(account1.deposit(200))
print(account1.withdraw(150))
print(account1)
print(f"Total accounts: {BankAccount.total_accounts}")

# Inheritance - creating a specialized class
class SavingsAccount(BankAccount):
    """Savings account with interest rate"""

    def __init__(self, owner, balance=0, interest_rate=0.02):
        # Call parent class constructor
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        """Add interest to the account"""
        interest = self.balance * self.interest_rate
        self.balance += interest
        return f"Added ${interest:.2f} interest. New balance: ${self.balance:.2f}"

    def __str__(self):
        """Override parent's __str__ method"""
        return f"{super().__str__()}, Interest Rate: {self.interest_rate*100}%"

savings = SavingsAccount("Charlie", 1000, 0.05)
print(savings)
print(savings.add_interest())

# Data Science Example: Dataset class
class Dataset:
    """A simple class to represent a dataset"""

    def __init__(self, name, data):
        self.name = name
        self.data = data

    def get_size(self):
        """Return the number of records"""
        return len(self.data)

    def get_summary(self):
        """Return a summary of the dataset"""
        return {
            'name': self.name,
            'size': self.get_size(),
            'columns': list(self.data[0].keys()) if self.data else []
        }

    def filter_by(self, column, value):
        """Filter data by column value"""
        return [row for row in self.data if row.get(column) == value]

    def get_column(self, column_name):
        """Extract a specific column"""
        return [row.get(column_name) for row in self.data if column_name in row]

# Using the Dataset class
sales_data = [
    {'product': 'A', 'quantity': 10, 'price': 100},
    {'product': 'B', 'quantity': 5, 'price': 200},
    {'product': 'A', 'quantity': 7, 'price': 100},
]

dataset = Dataset("Sales Data", sales_data)
print(f"Dataset size: {dataset.get_size()}")
print(f"Summary: {dataset.get_summary()}")
print(f"Product A sales: {dataset.filter_by('product', 'A')}")
print(f"All quantities: {dataset.get_column('quantity')}")

# Class with private attributes
class Student:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # Private attribute (by convention)

    def get_age(self):
        """Getter method for private attribute"""
        return self.__age

    def set_age(self, age):
        """Setter method with validation"""
        if 0 < age < 150:
            self.__age = age
        else:
            raise ValueError("Invalid age")

    @property
    def age(self):
        """Property decorator - use like an attribute"""
        return self.__age

    @age.setter
    def age(self, value):
        """Setter for property"""
        if 0 < value < 150:
            self.__age = value
        else:
            raise ValueError("Invalid age")

student = Student("Alice", 20)
print(student.age)      # Using property
student.age = 21        # Using property setter
print(student.age)

# Class methods and static methods
class MathOperations:
    pi = 3.14159

    def __init__(self, value):
        self.value = value

    @classmethod
    def from_string(cls, string_value):
        """Alternative constructor"""
        return cls(float(string_value))

    @staticmethod
    def add(a, b):
        """Static method - doesn't need instance or class"""
        return a + b

    def multiply_by_pi(self):
        """Instance method"""
        return self.value * MathOperations.pi

# Using class and static methods
obj1 = MathOperations(5)
obj2 = MathOperations.from_string("10")

print(MathOperations.add(3, 4))
print(obj1.multiply_by_pi())

# Special methods (magic methods)
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        """Override + operator"""
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        """String representation"""
        return f"Vector({self.x}, {self.y})"

    def __len__(self):
        """Length of vector"""
        return int((self.x**2 + self.y**2)**0.5)

    def __eq__(self, other):
        """Override == operator"""
        return self.x == other.x and self.y == other.y

v1 = Vector(1, 2)
v2 = Vector(3, 4)
v3 = v1 + v2
print(v3)  # Output: Vector(4, 6)'''

        st.code(code_classes, language="python", line_numbers=True)

        st.markdown("### 🎯 OOP Principles")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("""
            **Key Concepts:**
            - **Encapsulation** - Bundle data and methods
            - **Inheritance** - Create specialized classes
            - **Polymorphism** - Same interface, different implementations
            - **Abstraction** - Hide complex details
            """)

        with col2:
            st.markdown("""
            **When to Use Classes:**
            - Complex data structures
            - Related data and operations
            - Code reusability
            - Creating custom data types
            - Large projects with multiple components
            """)

    elif st.session_state.current_topic == "Reading and Writing Files":
        st.markdown(
            '<div class="section-header">📁 Reading and Writing Files</div>',
            unsafe_allow_html=True,
        )

        st.markdown("""
        File operations are essential for data science - loading datasets, saving results,
        and persisting information between program runs.
        """)

        code_files = '''# Writing to a text file
# Mode 'w' - write (overwrites existing file)
with open('output.txt', 'w') as file:
    file.write("Hello, World!\\n")
    file.write("This is a new line.\\n")

# Mode 'a' - append (adds to existing file)
with open('output.txt', 'a') as file:
    file.write("This line is appended.\\n")

# Writing multiple lines at once
lines = ["Line 1\\n", "Line 2\\n", "Line 3\\n"]
with open('output.txt', 'w') as file:
    file.writelines(lines)

# Reading from a text file
# Mode 'r' - read (default mode)
with open('output.txt', 'r') as file:
    content = file.read()  # Read entire file
    print(content)

# Reading line by line
with open('output.txt', 'r') as file:
    for line in file:
        print(line.strip())  # strip() removes the newline character

# Reading all lines into a list
with open('output.txt', 'r') as file:
    lines = file.readlines()
    print(lines)

# Reading specific number of characters
with open('output.txt', 'r') as file:
    first_10_chars = file.read(10)
    print(first_10_chars)

# Working with CSV files (manual method)
import csv

# Writing CSV
data = [
    ['Name', 'Age', 'City'],
    ['Alice', 25, 'New York'],
    ['Bob', 30, 'San Francisco'],
    ['Charlie', 35, 'Chicago']
]

with open('people.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(data)

# Reading CSV
with open('people.csv', 'r') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# CSV with dictionary
with open('people.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(f"{row['Name']} is {row['Age']} years old")

# Writing CSV with DictWriter
data_dict = [
    {'Name': 'Alice', 'Age': 25, 'City': 'New York'},
    {'Name': 'Bob', 'Age': 30, 'City': 'San Francisco'}
]

with open('people_dict.csv', 'w', newline='') as file:
    fieldnames = ['Name', 'Age', 'City']
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(data_dict)

# Working with JSON files
import json

# Python dictionary
person = {
    'name': 'Alice',
    'age': 25,
    'city': 'New York',
    'skills': ['Python', 'Data Science', 'Machine Learning']
}

# Writing JSON
with open('person.json', 'w') as file:
    json.dump(person, file, indent=4)

# Reading JSON
with open('person.json', 'r') as file:
    data = json.load(file)
    print(data)
    print(f"Name: {data['name']}")

# Converting JSON string to Python object
json_string = '{"name": "Bob", "age": 30}'
python_obj = json.loads(json_string)
print(python_obj)

# Converting Python object to JSON string
python_obj = {'name': 'Charlie', 'age': 35}
json_string = json.dumps(python_obj)
print(json_string)

# Error handling with files
def read_file_safely(filename):
    try:
        with open(filename, 'r') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        return None
    except PermissionError:
        print(f"Error: Permission denied for '{filename}'")
        return None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None

content = read_file_safely('data.txt')

# Checking if file exists
import os

if os.path.exists('output.txt'):
    print("File exists")
else:
    print("File does not exist")

# File information
if os.path.exists('output.txt'):
    size = os.path.getsize('output.txt')
    print(f"File size: {size} bytes")

# Working with file paths
from pathlib import Path

# Create path object
path = Path('data/input.txt')
print(f"File name: {path.name}")
print(f"Parent directory: {path.parent}")
print(f"File extension: {path.suffix}")

# Create directory if it doesn't exist
output_dir = Path('output')
output_dir.mkdir(exist_ok=True)

# List files in directory
data_dir = Path('data')
if data_dir.exists():
    for file in data_dir.iterdir():
        if file.is_file():
            print(file.name)

# Reading and writing binary files
# Writing binary
data = bytes([1, 2, 3, 4, 5])
with open('data.bin', 'wb') as file:
    file.write(data)

# Reading binary
with open('data.bin', 'rb') as file:
    binary_data = file.read()
    print(list(binary_data))

# Context manager for multiple files
def process_files(input_file, output_file):
    try:
        with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
            for line in infile:
                # Process line (example: convert to uppercase)
                processed = line.upper()
                outfile.write(processed)
        print("Processing complete")
    except Exception as e:
        print(f"Error: {e}")

# Practical example: Processing a log file
def analyze_log_file(filename):
    """Analyze a log file and count error messages"""
    error_count = 0
    warning_count = 0

    try:
        with open(filename, 'r') as file:
            for line in file:
                if 'ERROR' in line:
                    error_count += 1
                elif 'WARNING' in line:
                    warning_count += 1

        return {
            'errors': error_count,
            'warnings': warning_count
        }
    except FileNotFoundError:
        print(f"Log file '{filename}' not found")
        return None

# Practical example: Data backup
def backup_data(source_file, backup_file):
    """Create a backup of a file"""
    try:
        with open(source_file, 'r') as source:
            with open(backup_file, 'w') as backup:
                backup.write(source.read())
        print(f"Backup created: {backup_file}")
    except Exception as e:
        print(f"Backup failed: {e}")'''

        st.code(code_files, language="python", line_numbers=True)

        st.markdown("### 📋 File Modes Reference")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("""
            **Text Modes:**
            - `'r'` - Read (default)
            - `'w'` - Write (overwrites)
            - `'a'` - Append
            - `'r+'` - Read and write
            """)

        with col2:
            st.markdown("""
            **Binary Modes:**
            - `'rb'` - Read binary
            - `'wb'` - Write binary
            - `'ab'` - Append binary
            - `'rb+'` - Read/write binary
            """)

        st.info(
            "💡 **Best Practice:** Always use the `with` statement when working with files. It automatically closes files even if an error occurs."
        )

    elif st.session_state.current_topic == "Loading Data with Pandas":
        st.markdown(
            '<div class="section-header">🐼 Loading Data with Pandas</div>',
            unsafe_allow_html=True,
        )

        st.markdown("""
        Pandas is the most important library for data manipulation in Python. It provides powerful
        data structures and tools for working with structured data.
        """)

        code_pandas = '''# Importing pandas
import pandas as pd
import numpy as np

# Creating a DataFrame from a dictionary
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana'],
    'Age': [25, 30, 35, 28],
    'City': ['New York', 'San Francisco', 'Chicago', 'Boston'],
    'Salary': [50000, 60000, 55000, 58000]
}

df = pd.DataFrame(data)
print(df)

# Basic DataFrame information
print(df.info())          # Data types and non-null counts
print(df.describe())      # Statistical summary
print(df.head())          # First 5 rows
print(df.tail(3))         # Last 3 rows
print(df.shape)           # (rows, columns)
print(df.columns)         # Column names

# Loading data from CSV
# df = pd.read_csv('data.csv')
# df = pd.read_csv('data.csv', sep=';')  # Different separator
# df = pd.read_csv('data.csv', encoding='utf-8')  # Specify encoding

# Common read_csv parameters
# df = pd.read_csv('data.csv',
#                  sep=',',                    # Separator
#                  header=0,                   # Row to use as column names
#                  names=['col1', 'col2'],     # Custom column names
#                  index_col=0,                # Column to use as index
#                  usecols=['col1', 'col2'],   # Columns to read
#                  skiprows=1,                 # Rows to skip
#                  nrows=1000,                 # Number of rows to read
#                  na_values=['NA', 'N/A'],    # Additional NA values
#                  parse_dates=['date_col'],   # Parse dates
#                  dtype={'col1': str}         # Specify data types
# )

# Saving data to CSV
df.to_csv('output.csv', index=False)  # index=False prevents writing row numbers

# Loading from Excel
# df = pd.read_excel('data.xlsx', sheet_name='Sheet1')
# df = pd.read_excel('data.xlsx', sheet_name=0)  # First sheet

# Saving to Excel
# df.to_excel('output.xlsx', sheet_name='Data', index=False)

# Loading from JSON
# df = pd.read_json('data.json')
# df = pd.read_json('data.json', orient='records')  # List of dictionaries

# Saving to JSON
# df.to_json('output.json', orient='records', indent=4)

# Accessing data
print(df['Name'])                    # Single column (Series)
print(df[['Name', 'Age']])          # Multiple columns (DataFrame)
print(df.iloc[0])                   # First row by position
print(df.iloc[0:3])                 # First 3 rows
print(df.loc[0])                    # Row by label/index
print(df.loc[0, 'Name'])            # Specific cell

# Filtering data
print(df[df['Age'] > 28])                           # Simple filter
print(df[(df['Age'] > 25) & (df['Salary'] > 55000)]) # Multiple conditions
print(df[df['City'].isin(['New York', 'Boston'])])   # Filter by list

# Adding new columns
df['Bonus'] = df['Salary'] * 0.1
df['Full_Info'] = df['Name'] + ' (' + df['City'] + ')'
df['Age_Group'] = df['Age'].apply(lambda x: 'Young' if x < 30 else 'Senior')

# Modifying data
df['Age'] = df['Age'] + 1                    # Add 1 to all ages
df.loc[0, 'Salary'] = 55000                  # Modify specific cell
df.loc[df['Age'] > 30, 'Bonus'] = 5000       # Conditional modification

# Removing columns and rows
df_new = df.drop('Bonus', axis=1)            # Remove column
df_new = df.drop([0, 1], axis=0)             # Remove rows by index
df_new = df.drop(columns=['Bonus', 'Age'])   # Remove multiple columns

# Sorting data
df_sorted = df.sort_values('Age')                        # Ascending
df_sorted = df.sort_values('Age', ascending=False)       # Descending
df_sorted = df.sort_values(['City', 'Age'])              # Multiple columns

# Grouping data
grouped = df.groupby('City')['Salary'].mean()
print(grouped)

grouped = df.groupby('City').agg({
    'Salary': ['mean', 'max', 'min'],
    'Age': 'mean'
})
print(grouped)

# Handling missing data
# Create sample with missing data
df_missing = pd.DataFrame({
    'A': [1, 2, np.nan, 4],
    'B': [5, np.nan, np.nan, 8],
    'C': [9, 10, 11, 12]
})

print(df_missing.isnull())               # Check for null values
print(df_missing.isnull().sum())         # Count null values per column
df_clean = df_missing.dropna()           # Remove rows with any null
df_clean = df_missing.dropna(axis=1)     # Remove columns with any null
df_filled = df_missing.fillna(0)         # Fill nulls with 0
df_filled = df_missing.fillna(method='ffill')  # Forward fill
df_filled = df_missing.fillna(df_missing.mean())  # Fill with mean

# String operations
df['Name_Upper'] = df['Name'].str.upper()
df['Name_Lower'] = df['Name'].str.lower()
df['Name_Length'] = df['Name'].str.len()
df['Starts_With_A'] = df['Name'].str.startswith('A')
df['Contains_a'] = df['Name'].str.contains('a')

# Date operations
dates = pd.date_range('2024-01-01', periods=4, freq='D')
df['Date'] = dates
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['Day'] = df['Date'].dt.day
df['DayOfWeek'] = df['Date'].dt.day_name()

# Merging DataFrames
df1 = pd.DataFrame({
    'ID': [1, 2, 3],
    'Name': ['Alice', 'Bob', 'Charlie']
})

df2 = pd.DataFrame({
    'ID': [1, 2, 4],
    'Score': [85, 90, 78]
})

# Inner join (only matching records)
merged = pd.merge(df1, df2, on='ID', how='inner')

# Left join (all from left, matching from right)
merged = pd.merge(df1, df2, on='ID', how='left')

# Concatenating DataFrames
df_concat = pd.concat([df1, df2], axis=0)  # Vertical (rows)
df_concat = pd.concat([df1, df2], axis=1)  # Horizontal (columns)

# Pivot tables
sales_data = pd.DataFrame({
    'Date': ['2024-01-01', '2024-01-01', '2024-01-02', '2024-01-02'],
    'Product': ['A', 'B', 'A', 'B'],
    'Sales': [100, 150, 120, 180]
})

pivot = sales_data.pivot_table(
    values='Sales',
    index='Date',
    columns='Product',
    aggfunc='sum'
)
print(pivot)

# Practical example: Data cleaning pipeline
def clean_data(df):
    """Clean and prepare data"""
    # Make a copy
    df_clean = df.copy()

    # Handle missing values
    df_clean = df_clean.dropna()

    # Convert data types
    if 'Age' in df_clean.columns:
        df_clean['Age'] = df_clean['Age'].astype(int)

    # Remove duplicates
    df_clean = df_clean.drop_duplicates()

    # Standardize text columns
    text_columns = df_clean.select_dtypes(include=['object']).columns
    for col in text_columns:
        df_clean[col] = df_clean[col].str.strip().str.title()

    return df_clean

df_cleaned = clean_data(df)
print(df_cleaned)'''

        st.code(code_pandas, language="python", line_numbers=True)

        st.markdown("### 🎯 Common Pandas Operations")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("""
            **Data Selection:**
            - `df['column']` - Single column
            - `df[['col1', 'col2']]` - Multiple columns
            - `df.iloc[row]` - By position
            - `df.loc[label]` - By label
            """)

            st.markdown("""
            **Data Cleaning:**
            - `dropna()` - Remove missing
            - `fillna()` - Fill missing
            - `drop_duplicates()` - Remove duplicates
            - `replace()` - Replace values
            """)

        with col2:
            st.markdown("""
            **Aggregation:**
            - `mean()`, `sum()`, `count()`
            - `groupby()` - Group data
            - `agg()` - Multiple aggregations
            - `pivot_table()` - Create pivots
            """)

            st.markdown("""
            **Data Transformation:**
            - `apply()` - Apply function
            - `map()` - Map values
            - `merge()` - Join DataFrames
            - `concat()` - Combine DataFrames
            """)

    elif st.session_state.current_topic == "NumPy Basics":
        st.markdown(
            '<div class="section-header">🔢 NumPy Basics</div>', unsafe_allow_html=True
        )

        st.markdown("""
        NumPy (Numerical Python) is the fundamental package for scientific computing in Python.
        It provides support for large, multi-dimensional arrays and matrices, along with mathematical functions.
        """)

        code_numpy = '''# Importing NumPy
import numpy as np

# Creating arrays
arr1 = np.array([1, 2, 3, 4, 5])
print(f"1D Array: {arr1}")
print(f"Type: {type(arr1)}")

# 2D array (matrix)
arr2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"2D Array:\\n{arr2d}")

# Array attributes
print(f"Shape: {arr2d.shape}")        # (rows, columns)
print(f"Dimensions: {arr2d.ndim}")    # Number of dimensions
print(f"Size: {arr2d.size}")          # Total number of elements
print(f"Data type: {arr2d.dtype}")    # Data type of elements

# Creating arrays with specific functions
zeros = np.zeros((3, 4))              # Array of zeros
ones = np.ones((2, 3))                # Array of ones
empty = np.empty((2, 2))              # Uninitialized array
full = np.full((3, 3), 7)             # Array filled with 7
eye = np.eye(4)                       # Identity matrix
arange = np.arange(0, 10, 2)          # Array with range [0, 2, 4, 6, 8]
linspace = np.linspace(0, 1, 5)       # 5 evenly spaced values between 0 and 1

print(f"Zeros:\\n{zeros}")
print(f"Arange: {arange}")
print(f"Linspace: {linspace}")

# Random arrays
random_arr = np.random.random((3, 3))         # Random values [0, 1)
random_int = np.random.randint(0, 10, (3, 3)) # Random integers
normal = np.random.normal(0, 1, (3, 3))       # Normal distribution

# Array indexing and slicing
arr = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
print(f"Element at index 3: {arr[3]}")
print(f"Slice [2:5]: {arr[2:5]}")
print(f"Every 2nd element: {arr[::2]}")
print(f"Reverse array: {arr[::-1]}")

# 2D array indexing
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"Element at [1, 2]: {matrix[1, 2]}")    # Row 1, Column 2
print(f"First row: {matrix[0, :]}")            # All columns of row 0
print(f"Second column: {matrix[:, 1]}")        # All rows of column 1
print(f"Submatrix:\\n{matrix[0:2, 1:3]}")      # Slice rows and columns

# Boolean indexing
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(f"Elements > 5: {arr[arr > 5]}")
print(f"Even elements: {arr[arr % 2 == 0]}")

# Array operations
a = np.array([1, 2, 3, 4])
b = np.array([5, 6, 7, 8])

# Element-wise operations
print(f"Addition: {a + b}")           # [6, 8, 10, 12]
print(f"Subtraction: {a - b}")        # [-4, -4, -4, -4]
print(f"Multiplication: {a * b}")     # [5, 12, 21, 32]
print(f"Division: {b / a}")           # [5, 3, 2.33, 2]
print(f"Power: {a ** 2}")             # [1, 4, 9, 16]

# Scalar operations
print(f"Add 10: {a + 10}")            # [11, 12, 13, 14]
print(f"Multiply by 2: {a * 2}")      # [2, 4, 6, 8]

# Universal functions (ufuncs)
arr = np.array([1, 4, 9, 16, 25])
print(f"Square root: {np.sqrt(arr)}")
print(f"Exponential: {np.exp(np.array([1, 2, 3]))}")
print(f"Logarithm: {np.log(arr)}")
print(f"Sine: {np.sin(np.array([0, np.pi/2, np.pi]))}")

# Statistical operations
data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(f"Mean: {np.mean(data)}")           # Average
print(f"Median: {np.median(data)}")       # Middle value
print(f"Std: {np.std(data)}")             # Standard deviation
print(f"Variance: {np.var(data)}")        # Variance
print(f"Min: {np.min(data)}")             # Minimum
print(f"Max: {np.max(data)}")             # Maximum
print(f"Sum: {np.sum(data)}")             # Sum of all elements
print(f"Cumsum: {np.cumsum(data)}")       # Cumulative sum

# Matrix operations
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print(f"Matrix multiplication:\\n{np.dot(A, B)}")
print(f"Or use @:\\n{A @ B}")
print(f"Transpose:\\n{A.T}")
print(f"Determinant: {np.linalg.det(A)}")
print(f"Inverse:\\n{np.linalg.inv(A)}")

# Reshaping arrays
arr = np.arange(12)
print(f"Original: {arr}")
print(f"Reshaped (3x4):\\n{arr.reshape(3, 4)}")
print(f"Reshaped (2x6):\\n{arr.reshape(2, 6)}")
print(f"Flattened: {arr.reshape(3, 4).flatten()}")
print(f"Raveled: {arr.reshape(3, 4).ravel()}")

# Stacking arrays
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(f"Vertical stack:\\n{np.vstack((a, b))}")
print(f"Horizontal stack: {np.hstack((a, b))}")

# Splitting arrays
arr = np.arange(12)
print(f"Split into 3: {np.array_split(arr, 3)}")

# Conditional operations
arr = np.array([1, 2, 3, 4, 5, 6])
result = np.where(arr > 3, arr * 2, arr)  # If > 3, multiply by 2, else keep
print(f"Conditional result: {result}")

# Broadcasting (operating on different shaped arrays)
a = np.array([[1], [2], [3]])  # Shape: (3, 1)
b = np.array([4, 5, 6])        # Shape: (3,)
result = a + b                  # Broadcasting happens automatically
print(f"Broadcast result:\\n{result}")

# Sorting
arr = np.array([3, 1, 4, 1, 5, 9, 2, 6])
print(f"Sorted: {np.sort(arr)}")
print(f"Argsort (indices): {np.argsort(arr)}")

# Unique values
arr = np.array([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
print(f"Unique: {np.unique(arr)}")
unique, counts = np.unique(arr, return_counts=True)
print(f"Unique with counts: {dict(zip(unique, counts))}")

# Practical example: Normalize data
def normalize(data):
    """Normalize data to 0-1 range"""
    min_val = np.min(data)
    max_val = np.max(data)
    return (data - min_val) / (max_val - min_val)

data = np.array([10, 20, 30, 40, 50])
normalized = normalize(data)
print(f"Normalized: {normalized}")

# Practical example: Calculate moving average
def moving_average(data, window_size):
    """Calculate moving average"""
    return np.convolve(data, np.ones(window_size)/window_size, mode='valid')

prices = np.array([100, 102, 98, 105, 108, 110, 107, 112])
ma = moving_average(prices, window_size=3)
print(f"Moving average: {ma}")

# Practical example: Vectorized operations (much faster than loops)
# Bad: Using Python loop
def sum_squares_loop(n):
    result = 0
    for i in range(n):
        result += i ** 2
    return result

# Good: Using NumPy vectorization
def sum_squares_numpy(n):
    arr = np.arange(n)
    return np.sum(arr ** 2)

# NumPy is much faster for large arrays!
import time

n = 1000000
start = time.time()
result_numpy = sum_squares_numpy(n)
numpy_time = time.time() - start
print(f"NumPy time: {numpy_time:.4f} seconds")

# Data type specification
arr_int = np.array([1, 2, 3], dtype=np.int32)
arr_float = np.array([1, 2, 3], dtype=np.float64)
arr_bool = np.array([1, 0, 1], dtype=np.bool_)

print(f"Int array: {arr_int}, dtype: {arr_int.dtype}")
print(f"Float array: {arr_float}, dtype: {arr_float.dtype}")

# Type conversion
arr = np.array([1.5, 2.7, 3.9])
arr_int = arr.astype(np.int32)
print(f"Converted to int: {arr_int}")'''

        st.code(code_numpy, language="python", line_numbers=True)

        st.markdown("### 🎯 NumPy vs Python Lists")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("""
            **NumPy Advantages:**
            - ⚡ Much faster (10-100x)
            - 💾 Less memory usage
            - 🔧 Built-in mathematical operations
            - 📊 Optimized for numerical data
            - 🎯 Broadcasting capability
            """)

        with col2:
            st.markdown("""
            **When to Use NumPy:**
            - Numerical computations
            - Matrix operations
            - Statistical analysis
            - Scientific computing
            - Large datasets
            - Performance-critical code
            """)

        st.success(
            "🎉 **Congratulations!** You've completed the Python Basics for Data Science section. You now have a solid foundation to move on to Machine Learning, Data Analysis, and Data Visualization!"
        )


# ==================== SECTION 2: MACHINE LEARNING WITH PYTHON ====================
elif st.session_state.current_section == "Machine Learning with Python":
    st.title("🤖 Machine Learning with Python")
    # -------------------- Introduction to Machine Learning --------------------
    if st.session_state.current_topic == "Introduction to Machine Learning":
        st.header("📖 Introduction to Machine Learning")

        st.markdown("""
        **Machine Learning** is a subset of Artificial Intelligence that enables computers to learn from data
        and make predictions or decisions without being explicitly programmed.

        ### Key Concepts:
        - **Training Data**: Historical data used to train the model
        - **Features**: Input variables used for prediction
        - **Target/Label**: Output variable we want to predict
        - **Model**: Mathematical representation learned from data
        - **Prediction**: Output from trained model on new data

        ### Types of Machine Learning:
        1. **Supervised Learning**: Learning from labeled data
        2. **Unsupervised Learning**: Finding patterns in unlabeled data
        3. **Reinforcement Learning**: Learning through trial and error
        """)

        st.image(
            "https://www.deviq.io/hs-fs/hubfs/DevIQ%20website%20active%20images/ai-ml-dl-ds-venn-diagram-deviq.png?width=898&name=ai-ml-dl-ds-venn-diagram-deviq.png",
            caption="Machine Learning vs AI",
            width=500,
        )

        st.code(
            """
# Basic ML Workflow Example
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import numpy as np

# 1. Prepare data
X = np.array([[1], [2], [3], [4], [5]])  # Features
y = np.array([2, 4, 6, 8, 10])           # Target

# 2. Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Train model
model = LinearRegression()
model.fit(X_train, y_train)

# 4. Make predictions
y_pred = model.predict(X_test)

# 5. Evaluate
mse = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error: {mse}")
        """,
            language="python",
        )

    # -------------------- Supervised vs Unsupervised Learning --------------------
    elif st.session_state.current_topic == "Supervised vs Unsupervised Learning":
        st.header("🎯 Supervised vs Unsupervised Learning")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Supervised Learning")
            st.markdown("""
            - **Labeled Data**: Training data includes input-output pairs
            - **Goal**: Learn mapping from inputs to outputs
            - **Use Cases**:
                - Classification (spam detection)
                - Regression (price prediction)
            - **Algorithms**:
                - Linear/Logistic Regression
                - Decision Trees, Random Forest
                - SVM, Neural Networks
            """)

        with col2:
            st.subheader("Unsupervised Learning")
            st.markdown("""
            - **Unlabeled Data**: Only input data, no labels
            - **Goal**: Discover hidden patterns/structures
            - **Use Cases**:
                - Clustering (customer segmentation)
                - Dimensionality reduction (PCA)
            - **Algorithms**:
                - K-Means, DBSCAN
                - Hierarchical Clustering
                - PCA, t-SNE
            """)

        st.image(
            "https://devopedia.org/images/article/386/2437.1641922762.jpg",
            width=600,
            caption="Supervised vs Unsupervised Learning",
        )

        st.code(
            """
# Supervised Learning Example - Classification
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

# Load labeled data
iris = load_iris()
X, y = iris.data, iris.target

# Split and train
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)
clf = DecisionTreeClassifier()
clf.fit(X_train, y_train)
print(f"Accuracy: {clf.score(X_test, y_test):.2f}")

# Unsupervised Learning Example - Clustering
from sklearn.cluster import KMeans

# No labels needed!
kmeans = KMeans(n_clusters=3, random_state=42)
kmeans.fit(X)
labels = kmeans.labels_
print(f"Cluster assignments: {labels[:10]}")
        """,
            language="python",
        )

    # -------------------- Regression vs Classification --------------------
    elif st.session_state.current_topic == "Regression vs Classification":
        st.header("📊 Regression vs Classification")

        st.markdown("""
        Both are **supervised learning** tasks, but they differ in their output types.
        """)

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("🔢 Regression")
            st.markdown("""
            - **Output**: Continuous numerical values
            - **Goal**: Predict a quantity
            - **Examples**:
                - House price prediction
                - Temperature forecasting
                - Stock price prediction
                - Sales forecasting
            - **Algorithms**: Linear Regression, Ridge, Lasso, SVR
            """)

        with col2:
            st.subheader("🏷️ Classification")
            st.markdown("""
            - **Output**: Discrete categories/classes
            - **Goal**: Predict a category
            - **Examples**:
                - Email spam detection (spam/not spam)
                - Disease diagnosis (positive/negative)
                - Image recognition (cat/dog/bird)
                - Sentiment analysis (positive/negative)
            - **Algorithms**: Logistic Regression, KNN, Decision Tree, SVM
            """)

        st.image(
            "https://www.mindstick.com/Blogs/d8c0db47-aff0-4c10-b496-c321d549a66b/images/d8c0db47-aff0-4c10-b496-c321d549a66b.png",
            caption="Regression vs Classification",
        )

        st.code(
            """
# Regression Example - Predicting continuous values
from sklearn.linear_model import LinearRegression
import numpy as np

# Predicting house prices (continuous)
X_house = np.array([[1200], [1500], [1800], [2000], [2400]])  # Square feet
y_price = np.array([200000, 250000, 300000, 330000, 400000])  # Price

reg_model = LinearRegression()
reg_model.fit(X_house, y_price)
predicted_price = reg_model.predict([[2200]])
print(f"Predicted price for 2200 sq ft: ${predicted_price[0]:,.0f}")

# Classification Example - Predicting categories
from sklearn.linear_model import LogisticRegression

# Email classification (discrete categories)
X_email = np.array([[10, 5], [2, 1], [15, 8], [1, 0], [20, 12]])  # Features
y_spam = np.array([1, 0, 1, 0, 1])  # 1=spam, 0=not spam

clf_model = LogisticRegression()
clf_model.fit(X_email, y_spam)
predicted_class = clf_model.predict([[12, 6]])
print(f"Email classification: {'Spam' if predicted_class[0] == 1 else 'Not Spam'}")
        """,
            language="python",
        )

    # -------------------- Simple Linear Regression --------------------
    elif st.session_state.current_topic == "Simple Linear Regression":
        st.header("📈 Simple Linear Regression")

        st.markdown("""
        **Simple Linear Regression** models the relationship between one independent variable (X) and
        one dependent variable (y) using a straight line.

        ### Formula:
        """)
        st.latex(r"y = \beta_0 + \beta_1 x + \epsilon")

        st.markdown("""
        Where:
        - **y**: Dependent variable (target)
        - **x**: Independent variable (feature)
        - **β₀**: Intercept (y-value when x=0)
        - **β₁**: Slope (change in y for unit change in x)
        - **ε**: Error term
        """)

        st.code(
            """
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import numpy as np
import matplotlib.pyplot as plt

# Generate sample data - Years of experience vs Salary
np.random.seed(42)
X = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]).reshape(-1, 1)  # Years of experience
y = np.array([30000, 35000, 40000, 48000, 53000, 60000, 65000, 72000, 78000, 85000])  # Salary

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create and train model
model = LinearRegression()
model.fit(X_train, y_train)

# Model parameters
print(f"Intercept (β₀): {model.intercept_:.2f}")
print(f"Slope (β₁): {model.coef_[0]:.2f}")
print(f"Equation: y = {model.intercept_:.2f} + {model.coef_[0]:.2f}x")

# Make predictions
y_pred = model.predict(X_test)
print(f"R² Score: {model.score(X_test, y_test):.3f}")

# Predict for new data
new_experience = np.array([[6.5]])
predicted_salary = model.predict(new_experience)
print(f"Predicted salary for 6.5 years experience: ${predicted_salary[0]:,.0f}")
        """,
            language="python",
        )

        st.info("💡 **Tip**: R² score ranges from 0 to 1, where 1 means perfect fit!")

    # -------------------- Multiple Linear Regression --------------------
    elif st.session_state.current_topic == "Multiple Linear Regression":
        st.header("📊 Multiple Linear Regression")

        st.markdown("""
        **Multiple Linear Regression** models the relationship between **multiple** independent variables
        and one dependent variable.

        ### Formula:
        """)
        st.latex(
            r"y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + ... + \beta_n x_n + \epsilon"
        )

        st.markdown("""
        Where:
        - **y**: Dependent variable
        - **x₁, x₂, ..., xₙ**: Multiple independent variables
        - **β₀, β₁, ..., βₙ**: Coefficients
        """)

        st.code(
            """
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import numpy as np
import pandas as pd

# Generate sample data - House Price Prediction
# Features: Square Feet, Bedrooms, Age of House
np.random.seed(42)
data = {
    'SquareFeet': [1200, 1500, 1800, 2000, 2200, 2400, 2600, 2800, 3000, 3200],
    'Bedrooms': [2, 3, 3, 3, 4, 4, 4, 5, 5, 5],
    'Age': [10, 8, 15, 5, 20, 3, 12, 7, 10, 2],
    'Price': [200000, 250000, 270000, 310000, 280000, 380000, 330000, 420000, 390000, 480000]
}

df = pd.DataFrame(data)
X = df[['SquareFeet', 'Bedrooms', 'Age']]  # Multiple features
y = df['Price']

# Split and train
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

# Model parameters
print(f"Intercept: {model.intercept_:.2f}")
print("Coefficients:")
for feature, coef in zip(X.columns, model.coef_):
    print(f"  {feature}: {coef:.2f}")

# Make predictions
y_pred = model.predict(X_test)
print(f"\nR² Score: {model.score(X_test, y_test):.3f}")

# Predict for new house
new_house = pd.DataFrame({
    'SquareFeet': [2500],
    'Bedrooms': [4],
    'Age': [5]
})
predicted_price = model.predict(new_house)
print(f"\nPredicted price: ${predicted_price[0]:,.0f}")
        """,
            language="python",
        )

        st.warning(
            "⚠️ **Important**: Feature scaling may be needed for better performance!"
        )

    # -------------------- Regression Metrics --------------------
    elif st.session_state.current_topic == "Regression Metrics":
        st.header("📏 Regression Metrics")

        st.markdown("""
        Metrics to evaluate regression model performance:
        """)

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("1. Mean Absolute Error (MAE)")
            st.latex(r"MAE = \frac{1}{n}\sum_{i=1}^{n}|y_i - \hat{y}_i|")
            st.markdown("- Average absolute difference between actual and predicted")
            st.markdown("- **Lower is better**")

            st.subheader("2. Mean Squared Error (MSE)")
            st.latex(r"MSE = \frac{1}{n}\sum_{i=1}^{n}(y_i - \hat{y}_i)^2")
            st.markdown("- Average squared difference")
            st.markdown("- Penalizes large errors more")

        with col2:
            st.subheader("3. Root Mean Squared Error (RMSE)")
            st.latex(r"RMSE = \sqrt{MSE}")
            st.markdown("- Square root of MSE")
            st.markdown("- Same unit as target variable")

            st.subheader("4. R² Score (Coefficient of Determination)")
            st.latex(r"R^2 = 1 - \frac{\sum(y_i - \hat{y}_i)^2}{\sum(y_i - \bar{y})^2}")
            st.markdown("- Proportion of variance explained")
            st.markdown("- **Range: 0 to 1** (higher is better)")

        st.code(
            """
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import numpy as np

# Sample data
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
y = np.array([2.1, 4.2, 5.8, 8.1, 10.3, 11.9, 14.2, 15.8, 18.1, 20.2])

# Train model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Calculate all metrics
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print(f"Mean Absolute Error (MAE): {mae:.3f}")
print(f"Mean Squared Error (MSE): {mse:.3f}")
print(f"Root Mean Squared Error (RMSE): {rmse:.3f}")
print(f"R² Score: {r2:.3f}")

# Interpretation
print(f"\nThe model explains {r2*100:.1f}% of the variance in the data")
        """,
            language="python",
        )

        st.success("✅ **Best Practice**: Use multiple metrics to evaluate your model!")

    # -------------------- Logistic Regression --------------------
    elif st.session_state.current_topic == "Logistic Regression":
        st.header("🎯 Logistic Regression")

        st.markdown("""
        **Logistic Regression** is used for **binary classification** problems. Despite its name,
        it's a classification algorithm, not regression!

        ### Sigmoid Function:
        """)
        st.latex(r"\sigma(z) = \frac{1}{1 + e^{-z}}")
        st.markdown("Output: Probability between 0 and 1")

        st.image(
            "https://miro.medium.com/v2/resize:fit:1400/1*OUOB_YF41M-O4GgZH_F2rw.png",
            caption="Logistic Regression Sigmoid Curve",
        )

        st.code(
            """
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
data = load_breast_cancer()
X, y = data.data, data.target

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create and train model
log_reg = LogisticRegression(max_iter=10000, random_state=42)
log_reg.fit(X_train, y_train)

# Make predictions
y_pred = log_reg.predict(X_test)

# Get probability predictions
y_pred_proba = log_reg.predict_proba(X_test)

print(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}")
print(f"\nFirst 5 predictions:")
print(f"Classes: {y_pred[:5]}")
print(f"Probabilities for class 0: {y_pred_proba[:5, 0]}")
print(f"Probabilities for class 1: {y_pred_proba[:5, 1]}")

# Classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=data.target_names))
        """,
            language="python",
        )

        st.info(
            "💡 **Use Case**: Spam detection, disease diagnosis, customer churn prediction"
        )

    # -------------------- K-Nearest Neighbors --------------------
    elif st.session_state.current_topic == "K-Nearest Neighbors (KNN)":
        st.header("🎯 K-Nearest Neighbors (KNN)")

        st.markdown("""
        **KNN** is a simple, instance-based learning algorithm. It classifies new data points
        based on the majority class of their K nearest neighbors.

        ### How it works:
        1. Choose number of neighbors (K)
        2. Calculate distance to all training samples
        3. Select K nearest neighbors
        4. Majority vote determines the class

        ### Distance Metrics:
        - **Euclidean Distance** (most common)
        - Manhattan Distance
        - Minkowski Distance
        """)

        st.image(
            "https://miro.medium.com/v2/resize:fit:1400/1*wW8O-0xVQUFhBGexx2B6hg.png",
            caption="KNN Classification",
        )

        st.code(
            """
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, confusion_matrix
import numpy as np

# Load dataset
iris = load_iris()
X, y = iris.data, iris.target

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create KNN classifier with K=3
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)

# Make predictions
y_pred = knn.predict(X_test)

print(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}")

# Test different K values
print("\nAccuracy for different K values:")
for k in [1, 3, 5, 7, 9]:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train, y_train)
    acc = knn.score(X_test, y_test)
    print(f"K={k}: {acc:.3f}")

# Predict for new sample
new_sample = [[5.1, 3.5, 1.4, 0.2]]
prediction = knn.predict(new_sample)
print(f"\nPredicted class: {iris.target_names[prediction[0]]}")

# Get distances and indices of neighbors
distances, indices = knn.kneighbors(new_sample)
print(f"Distances to 3 nearest neighbors: {distances[0]}")
        """,
            language="python",
        )

        st.warning(
            "⚠️ **Choosing K**: Small K → sensitive to noise. Large K → computationally expensive. Try odd numbers to avoid ties!"
        )

    # -------------------- Decision Tree Classifier --------------------
    elif st.session_state.current_topic == "Decision Tree Classifier":
        st.header("🌳 Decision Tree Classifier")

        st.markdown("""
        **Decision Trees** make decisions by asking a series of questions about features,
        splitting data at each node based on feature values.

        ### Key Concepts:
        - **Root Node**: Top of tree (first split)
        - **Internal Nodes**: Decision points
        - **Leaf Nodes**: Final predictions
        - **Splitting Criteria**:
            - **Gini Impurity** (default)
            - Entropy (Information Gain)
        """)

        st.image(
            "https://miro.medium.com/v2/resize:fit:1400/1*XMId5sJqPtm8-RIwVVz2tg.png",
            caption="Decision Tree Structure",
        )

        st.code(
            """
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt

# Load dataset
iris = load_iris()
X, y = iris.data, iris.target

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create Decision Tree
dt_clf = DecisionTreeClassifier(
    max_depth=3,           # Limit tree depth to prevent overfitting
    min_samples_split=2,   # Minimum samples to split node
    random_state=42
)
dt_clf.fit(X_train, y_train)

# Make predictions
y_pred = dt_clf.predict(X_test)

print(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}")
print(f"\nFeature Importances:")
for feature, importance in zip(iris.feature_names, dt_clf.feature_importances_):
    print(f"{feature}: {importance:.3f}")

# Classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=iris.target_names))

# Visualize tree (if matplotlib available)
# plt.figure(figsize=(20,10))
# plot_tree(dt_clf, feature_names=iris.feature_names,
#           class_names=iris.target_names, filled=True)
# plt.show()
        """,
            language="python",
        )

        st.success(
            "✅ **Advantages**: Easy to interpret, handles non-linear relationships, no feature scaling needed!"
        )

    # -------------------- Support Vector Machine --------------------
    elif st.session_state.current_topic == "Support Vector Machine (SVM)":
        st.header("🎯 Support Vector Machine (SVM)")

        st.markdown("""
        **SVM** finds the optimal hyperplane that maximizes the margin between classes.
        It's effective in high-dimensional spaces.

        ### Key Concepts:
        - **Hyperplane**: Decision boundary separating classes
        - **Support Vectors**: Data points closest to hyperplane
        - **Margin**: Distance between hyperplane and nearest points
        - **Kernel Trick**: Transform data to higher dimensions
            - Linear
            - Polynomial
            - RBF (Radial Basis Function)
            - Sigmoid
        """)

        st.image(
            "https://miro.medium.com/v2/resize:fit:1400/1*ZpkLQf2FNfzfH4HXeMw4MQ.png",
            caption="SVM Hyperplane and Support Vectors",
        )

        st.code(
            """
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
data = load_breast_cancer()
X, y = data.data, data.target

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Feature scaling (important for SVM!)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Create SVM with RBF kernel
svm_clf = SVC(kernel='rbf', C=1.0, gamma='scale', random_state=42)
svm_clf.fit(X_train_scaled, y_train)

# Make predictions
y_pred = svm_clf.predict(X_test_scaled)

print(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}")
print(f"Number of support vectors: {len(svm_clf.support_vectors_)}")

# Try different kernels
print("\nAccuracy with different kernels:")
for kernel in ['linear', 'poly', 'rbf', 'sigmoid']:
    svm = SVC(kernel=kernel, random_state=42)
    svm.fit(X_train_scaled, y_train)
    acc = svm.score(X_test_scaled, y_test)
    print(f"{kernel.capitalize()}: {acc:.3f}")

# Classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=data.target_names))
        """,
            language="python",
        )

        st.warning("⚠️ **Important**: Always scale features before using SVM!")

    # -------------------- Classification Metrics --------------------
    elif st.session_state.current_topic == "Classification Metrics":
        st.header("📊 Classification Metrics")

        st.markdown("""
        Metrics to evaluate classification model performance:
        """)

        st.image(
            "https://miro.medium.com/v2/resize:fit:1400/1*fxiTNIgOyvAombPJx5KGeA.png",
            caption="Confusion Matrix",
            width=600,
        )

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("1. Accuracy")
            st.latex(r"\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}")
            st.markdown("- Overall correctness")

            st.subheader("2. Precision")
            st.latex(r"\text{Precision} = \frac{TP}{TP + FP}")
            st.markdown("- How many predicted positives are actually positive")
            st.markdown("- **Use when**: False positives are costly")

        with col2:
            st.subheader("3. Recall (Sensitivity)")
            st.latex(r"\text{Recall} = \frac{TP}{TP + FN}")
            st.markdown("- How many actual positives were predicted correctly")
            st.markdown("- **Use when**: False negatives are costly")

            st.subheader("4. F1-Score")
            st.latex(
                r"F1 = 2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}"
            )
            st.markdown("- Harmonic mean of Precision and Recall")

        st.code(
            """
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                                f1_score, confusion_matrix, classification_report,
                                roc_auc_score, roc_curve)
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.datasets import load_breast_cancer
import numpy as np

# Load dataset
data = load_breast_cancer()
X, y = data.data, data.target

# Train model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LogisticRegression(max_iter=10000)
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)
y_pred_proba = model.predict_proba(X_test)[:, 1]

# Calculate metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print(f"Accuracy:  {accuracy:.3f}")
print(f"Precision: {precision:.3f}")
print(f"Recall:    {recall:.3f}")
print(f"F1-Score:  {f1:.3f}")

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
print(f"\nConfusion Matrix:")
print(cm)
print(f"True Negatives:  {cm[0,0]}")
print(f"False Positives: {cm[0,1]}")
print(f"False Negatives: {cm[1,0]}")
print(f"True Positives:  {cm[1,1]}")

# ROC-AUC Score
roc_auc = roc_auc_score(y_test, y_pred_proba)
print(f"\nROC-AUC Score: {roc_auc:.3f}")

# Complete classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=data.target_names))
        """,
            language="python",
        )

        st.info(
            "💡 **Tip**: For imbalanced datasets, use Precision, Recall, and F1-Score instead of just Accuracy!"
        )

    # -------------------- Introduction to Clustering --------------------
    elif st.session_state.current_topic == "Introduction to Clustering":
        st.header("🔍 Introduction to Clustering")

        st.markdown("""
        **Clustering** is an unsupervised learning technique that groups similar data points together
        without predefined labels.

        ### Applications:
        - **Customer Segmentation**: Group customers by behavior
        - **Image Segmentation**: Identify regions in images
        - **Anomaly Detection**: Find outliers
        - **Document Organization**: Group similar documents
        - **Gene Expression Analysis**: Group similar genes

        ### Types of Clustering:
        """)

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Partitioning Methods")
            st.markdown("""
            - **K-Means**: Divide data into K clusters
            - **K-Medoids**: Similar to K-Means but uses actual data points
            - Fast and scalable
            - Requires specifying K
            """)

        with col2:
            st.subheader("Density-Based Methods")
            st.markdown("""
            - **DBSCAN**: Based on density of points
            - **OPTICS**: Ordering points for cluster structure
            - Can find arbitrary shapes
            - Automatically determines number of clusters
            """)

        st.image(
            "https://miro.medium.com/v2/resize:fit:1400/1*tWaaZX75oumVwBMcKN-eHA.png",
            caption="Different Clustering Algorithms",
        )

        st.code(
            """
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
import matplotlib.pyplot as plt
import numpy as np

# Generate sample data
X, y_true = make_blobs(n_samples=300, centers=4,
                        cluster_std=0.60, random_state=42)

# Apply K-Means clustering
kmeans = KMeans(n_clusters=4, random_state=42)
y_pred = kmeans.fit_predict(X)

# Get cluster centers
centers = kmeans.cluster_centers_

print(f"Number of clusters: {kmeans.n_clusters}")
print(f"Cluster centers:\n{centers}")
print(f"\nCluster assignments for first 10 samples:")
print(y_pred[:10])

# Analyze clusters
for i in range(kmeans.n_clusters):
    cluster_points = X[y_pred == i]
    print(f"\nCluster {i}: {len(cluster_points)} points")
    print(f"  Center: {centers[i]}")

# Inertia (sum of squared distances to nearest cluster center)
print(f"\nInertia (lower is better): {kmeans.inertia_:.2f}")
        """,
            language="python",
        )

    # -------------------- K-Means Clustering --------------------
    elif st.session_state.current_topic == "K-Means Clustering":
        st.header("🎯 K-Means Clustering")

        st.markdown("""
        **K-Means** is the most popular clustering algorithm. It partitions data into K clusters
        by minimizing the within-cluster variance.

        ### Algorithm Steps:
        1. **Initialize**: Randomly select K cluster centers
        2. **Assign**: Assign each point to nearest center
        3. **Update**: Recalculate centers as mean of assigned points
        4. **Repeat**: Steps 2-3 until convergence

        ### Choosing K (Elbow Method):
        Plot inertia vs K and look for the "elbow" point
        """)

        st.image(
            "https://miro.medium.com/v2/resize:fit:1400/1*KrcZK0xYgTa4qFrVr0fO2w.gif",
            caption="K-Means Algorithm Visualization",
        )

        st.code(
            """
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.metrics import silhouette_score
import numpy as np
import matplotlib.pyplot as plt

# Generate sample data
X, _ = make_blobs(n_samples=300, centers=4, cluster_std=0.60, random_state=42)

# Apply K-Means
kmeans = KMeans(n_clusters=4, init='k-means++', n_init=10, random_state=42)
labels = kmeans.fit_predict(X)

# Results
print(f"Cluster Centers:\n{kmeans.cluster_centers_}")
print(f"\nInertia: {kmeans.inertia_:.2f}")
print(f"Number of iterations: {kmeans.n_iter_}")

# Analyze each cluster
for i in range(4):
    cluster_size = np.sum(labels == i)
    print(f"Cluster {i}: {cluster_size} samples")

# Silhouette Score (quality metric)
silhouette = silhouette_score(X, labels)
print(f"\nSilhouette Score: {silhouette:.3f} (closer to 1 is better)")

# Elbow Method - Find optimal K
inertias = []
K_range = range(1, 11)
for k in K_range:
    km = KMeans(n_clusters=k, random_state=42)
    km.fit(X)
    inertias.append(km.inertia_)

print("\nInertia for different K values:")
for k, inertia in zip(K_range, inertias):
    print(f"K={k}: {inertia:.2f}")

# Predict cluster for new data
new_point = np.array([[0, 0]])
predicted_cluster = kmeans.predict(new_point)
print(f"\nNew point {new_point[0]} belongs to cluster: {predicted_cluster[0]}")
        """,
            language="python",
        )

        st.warning(
            "⚠️ **Limitations**: Assumes spherical clusters, sensitive to outliers, requires K to be specified"
        )

    # -------------------- DBSCAN Clustering --------------------
    elif st.session_state.current_topic == "DBSCAN Clustering":
        st.header("🔍 DBSCAN Clustering")

        st.markdown("""
        **DBSCAN** (Density-Based Spatial Clustering of Applications with Noise) groups points
        that are closely packed together and marks outliers.

        ### Key Parameters:
        - **eps (ε)**: Maximum distance between two points to be neighbors
        - **min_samples**: Minimum points needed to form a dense region

        ### Point Types:
        - **Core Points**: Have at least min_samples neighbors within eps
        - **Border Points**: Within eps of core point but not core
        - **Noise Points**: Outliers (labeled as -1)

        ### Advantages:
        - ✅ Finds arbitrary-shaped clusters
        - ✅ No need to specify number of clusters
        - ✅ Identifies outliers
        - ✅ Robust to noise
        """)

        st.image(
            "https://miro.medium.com/v2/resize:fit:1400/1*tc8UF-h0nQqUfLC8-0uInQ.gif",
            caption="DBSCAN Algorithm",
        )

        st.code(
            """
from sklearn.cluster import DBSCAN
from sklearn.datasets import make_moons
from sklearn.preprocessing import StandardScaler
import numpy as np

# Generate non-spherical data (moons shape)
X, _ = make_moons(n_samples=300, noise=0.05, random_state=42)

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Apply DBSCAN
dbscan = DBSCAN(eps=0.3, min_samples=5)
labels = dbscan.fit_predict(X_scaled)

# Analyze results
n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
n_noise = list(labels).count(-1)

print(f"Number of clusters: {n_clusters}")
print(f"Number of noise points: {n_noise}")

# Count points in each cluster
unique_labels = set(labels)
for label in unique_labels:
    if label == -1:
        print(f"Noise points: {list(labels).count(label)}")
    else:
        print(f"Cluster {label}: {list(labels).count(label)} points")

# Core samples
n_core_samples = len(dbscan.core_sample_indices_)
print(f"\nNumber of core samples: {n_core_samples}")

# Example: Try different eps values
print("\nClusters found with different eps values:")
for eps_val in [0.1, 0.2, 0.3, 0.5]:
    db = DBSCAN(eps=eps_val, min_samples=5)
    db_labels = db.fit_predict(X_scaled)
    db_n_clusters = len(set(db_labels)) - (1 if -1 in db_labels else 0)
    db_n_noise = list(db_labels).count(-1)
    print(f"eps={eps_val}: {db_n_clusters} clusters, {db_n_noise} noise points")
        """,
            language="python",
        )

        st.info(
            "💡 **Tip**: Start with eps = average distance to 5th nearest neighbor, and min_samples = 2 × dimensions"
        )

    # -------------------- Clustering Metrics --------------------
    elif st.session_state.current_topic == "Clustering Metrics":
        st.header("📊 Clustering Metrics")

        st.markdown("""
        Metrics to evaluate clustering performance (when true labels are unknown):
        """)

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("1. Silhouette Score")
            st.latex(r"s = \frac{b - a}{\max(a, b)}")
            st.markdown("""
            - **Range**: -1 to 1
            - **Higher is better**
            - Measures how similar a point is to its cluster vs other clusters
            - **a**: Mean distance to points in same cluster
            - **b**: Mean distance to points in nearest cluster
            """)

            st.subheader("2. Davies-Bouldin Index")
            st.markdown("""
            - **Lower is better**
            - Ratio of within-cluster to between-cluster distances
            - 0 indicates perfect separation
            """)

        with col2:
            st.subheader("3. Calinski-Harabasz Index")
            st.markdown("""
            - **Higher is better**
            - Ratio of between-cluster to within-cluster dispersion
            - Also called Variance Ratio Criterion
            """)

            st.subheader("4. Inertia (Within-Cluster Sum of Squares)")
            st.markdown("""
            - **Lower is better**
            - Sum of squared distances to cluster centers
            - Used in Elbow Method for K-Means
            """)

        st.code(
            """
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.metrics import (silhouette_score, davies_bouldin_score,
                                calinski_harabasz_score)
import numpy as np

# Generate sample data
X, y_true = make_blobs(n_samples=300, centers=4, random_state=42)

# Apply K-Means
kmeans = KMeans(n_clusters=4, random_state=42)
labels = kmeans.fit_predict(X)

# Calculate metrics
silhouette = silhouette_score(X, labels)
davies_bouldin = davies_bouldin_score(X, labels)
calinski_harabasz = calinski_harabasz_score(X, labels)
inertia = kmeans.inertia_

print("Clustering Metrics:")
print(f"Silhouette Score: {silhouette:.3f} (higher is better, max=1)")
print(f"Davies-Bouldin Index: {davies_bouldin:.3f} (lower is better, min=0)")
print(f"Calinski-Harabasz Index: {calinski_harabasz:.2f} (higher is better)")
print(f"Inertia: {inertia:.2f} (lower is better)")

# Compare different K values
print("\n" + "="*50)
print("Comparing different numbers of clusters:")
print("="*50)
for k in range(2, 8):
    km = KMeans(n_clusters=k, random_state=42)
    pred = km.fit_predict(X)

    sil = silhouette_score(X, pred)
    db = davies_bouldin_score(X, pred)
    ch = calinski_harabasz_score(X, pred)

    print(f"\nK={k}:")
    print(f"  Silhouette: {sil:.3f}")
    print(f"  Davies-Bouldin: {db:.3f}")
    print(f"  Calinski-Harabasz: {ch:.2f}")
    print(f"  Inertia: {km.inertia_:.2f}")

# Silhouette score per sample
from sklearn.metrics import silhouette_samples
silhouette_vals = silhouette_samples(X, labels)
print(f"\nSilhouette scores per cluster:")
for i in range(4):
    cluster_silhouette = silhouette_vals[labels == i]
    print(f"Cluster {i}: mean={cluster_silhouette.mean():.3f}, "
            f"min={cluster_silhouette.min():.3f}, max={cluster_silhouette.max():.3f}")
        """,
            language="python",
        )

        st.success(
            "✅ **Best Practice**: Use multiple metrics together for comprehensive evaluation!"
        )

    # -------------------- Overfitting vs Underfitting --------------------
    elif st.session_state.current_topic == "Overfitting vs Underfitting":
        st.header("⚖️ Overfitting vs Underfitting")

        st.markdown("""
        **Model fit** refers to how well a model captures the patterns in data.
        """)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.subheader("Underfitting")
            st.markdown("""
            - **Too Simple** model
            - High training error
            - High test error
            - **Bias** problem
            - Doesn't capture patterns

            **Solutions:**
            - More complex model
            - Add features
            - Train longer
            """)

        with col2:
            st.subheader("Good Fit")
            st.markdown("""
            - **Optimal** complexity
            - Low training error
            - Low test error
            - **Balanced**
            - Generalizes well

            **Goal:**
            - This is what we want!
            """)

        with col3:
            st.subheader("Overfitting")
            st.markdown("""
            - **Too Complex** model
            - Very low training error
            - High test error
            - **Variance** problem
            - Memorizes training data

            **Solutions:**
            - Simpler model
            - More data
            - Regularization
            - Cross-validation
            """)

        st.image(
            "https://miro.medium.com/v2/resize:fit:1400/1*_7OPgojau8hkiPUiHoGK_w.png",
            caption="Underfitting vs Good Fit vs Overfitting",
        )

        st.code(
            """
from sklearn.model_selection import train_test_split, learning_curve
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_squared_error
import numpy as np

# Generate sample data with some noise
np.random.seed(42)
X = np.sort(np.random.rand(100, 1) * 10, axis=0)
y = np.sin(X).ravel() + np.random.randn(100) * 0.3

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Test different polynomial degrees
degrees = [1, 3, 15]
for degree in degrees:
    # Transform features
    poly = PolynomialFeatures(degree=degree)
    X_train_poly = poly.fit_transform(X_train)
    X_test_poly = poly.transform(X_test)

    # Train model
    model = LinearRegression()
    model.fit(X_train_poly, y_train)

    # Evaluate
    train_pred = model.predict(X_train_poly)
    test_pred = model.predict(X_test_poly)

    train_mse = mean_squared_error(y_train, train_pred)
    test_mse = mean_squared_error(y_test, test_pred)

    print(f"\nPolynomial Degree {degree}:")
    print(f"  Training MSE: {train_mse:.4f}")
    print(f"  Test MSE: {test_mse:.4f}")

    if degree == 1:
        print("  → UNDERFITTING (high train & test error)")
    elif degree == 3:
        print("  → GOOD FIT (low train & test error)")
    else:
        print("  → OVERFITTING (low train error, high test error)")

# Learning Curves
print("\n" + "="*50)
print("Learning Curve Analysis:")
train_sizes = [10, 20, 30, 40, 50, 60, 70, 80]
for size in train_sizes:
    X_subset = X_train[:size]
    y_subset = y_train[:size]

    model = LinearRegression()
    model.fit(X_subset, y_subset)

    train_score = model.score(X_subset, y_subset)
    test_score = model.score(X_test, y_test)

    print(f"Training size {size}: Train R²={train_score:.3f}, Test R²={test_score:.3f}")
        """,
            language="python",
        )

        st.warning(
            "⚠️ **Key Insight**: Large gap between train and test error indicates overfitting!"
        )

    # -------------------- Train-Test Split --------------------
    elif st.session_state.current_topic == "Train-Test Split":
        st.header("✂️ Train-Test Split")

        st.markdown("""
        **Train-Test Split** divides data into separate sets for training and evaluation to
        detect overfitting and assess generalization.

        ### Why Split?
        - **Training Set**: Model learns patterns
        - **Test Set**: Evaluate performance on unseen data
        - Prevents overfitting evaluation

        ### Common Splits:
        - **80/20**: 80% train, 20% test (most common)
        - **70/30**: For smaller datasets
        - **90/10**: For very large datasets
        """)

        st.image(
            "https://miro.medium.com/v2/resize:fit:1400/1*-8_kogvwmL1H6ooN1A1tsQ.png",
            caption="Train-Test Split Visualization",
            width=600,
        )

        st.code(
            """
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import accuracy_score, classification_report
import numpy as np

# Load dataset
data = load_breast_cancer()
X, y = data.data, data.target

print(f"Total samples: {len(X)}")

# Basic train-test split (80/20)
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,      # 20% for testing
    random_state=42,     # For reproducibility
    stratify=y           # Maintain class distribution
)

print(f"Training samples: {len(X_train)} ({len(X_train)/len(X)*100:.1f}%)")
print(f"Test samples: {len(X_test)} ({len(X_test)/len(X)*100:.1f}%)")

# Check class distribution
print(f"\nOriginal class distribution: {np.bincount(y)}")
print(f"Training class distribution: {np.bincount(y_train)}")
print(f"Test class distribution: {np.bincount(y_test)}")

# Train and evaluate model
model = LogisticRegression(max_iter=10000)
model.fit(X_train, y_train)

# Predictions
y_train_pred = model.predict(X_train)
y_test_pred = model.predict(X_test)

# Evaluate
train_accuracy = accuracy_score(y_train, y_train_pred)
test_accuracy = accuracy_score(y_test, y_test_pred)

print(f"\nTraining Accuracy: {train_accuracy:.3f}")
print(f"Test Accuracy: {test_accuracy:.3f}")
print(f"Difference: {abs(train_accuracy - test_accuracy):.3f}")

if abs(train_accuracy - test_accuracy) < 0.05:
    print("✅ Good generalization!")
elif train_accuracy > test_accuracy + 0.1:
    print("⚠️ Possible overfitting!")
else:
    print("⚠️ Possible underfitting!")

# Try different split ratios
print("\n" + "="*50)
print("Comparing different split ratios:")
for test_size in [0.1, 0.2, 0.3, 0.4]:
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=test_size, random_state=42)

    model = LogisticRegression(max_iter=10000)
    model.fit(X_tr, y_tr)

    train_acc = model.score(X_tr, y_tr)
    test_acc = model.score(X_te, y_te)

    print(f"\nTest size={test_size:.0%} (Train: {len(X_tr)}, Test: {len(X_te)})")
    print(f"  Train Accuracy: {train_acc:.3f}")
    print(f"  Test Accuracy: {test_acc:.3f}")
        """,
            language="python",
        )

        st.info(
            "💡 **Tip**: Always use `stratify` parameter for classification to maintain class balance!"
        )

    # -------------------- K-Fold Cross Validation --------------------
    elif st.session_state.current_topic == "K-Fold Cross Validation":
        st.header("🔄 K-Fold Cross Validation")

        st.markdown("""
        **K-Fold Cross Validation** splits data into K folds, using each fold as test set once
        while training on the remaining K-1 folds. This provides more robust evaluation.

        ### Process:
        1. Split data into K equal folds
        2. For each fold:
            - Use it as test set
            - Train on other K-1 folds
            - Calculate performance
        3. Average results across all folds

        ### Benefits:
        - ✅ Better use of limited data
        - ✅ More reliable performance estimate
        - ✅ Reduces variance in evaluation
        - ✅ Detects overfitting

        ### Common Values:
        - **K=5**: Good balance (most common)
        - **K=10**: More thorough but slower
        - **K=n** (Leave-One-Out): For very small datasets
        """)

        st.image(
            "https://dataaspirant.com/wp-content/uploads/2020/12/4-Cross-Validation-Procedure-1536x504.png",
            caption="K-Fold Cross Validation",
            width=600,
        )

        st.code(
            """
from sklearn.model_selection import cross_val_score, cross_validate, KFold, StratifiedKFold
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.datasets import load_breast_cancer
import numpy as np

# Load dataset
data = load_breast_cancer()
X, y = data.data, data.target

# Create model
model = LogisticRegression(max_iter=10000)

# 5-Fold Cross Validation
cv_scores = cross_val_score(model, X, y, cv=5)

print("5-Fold Cross Validation Results:")
print(f"Scores for each fold: {cv_scores}")
print(f"Mean Accuracy: {cv_scores.mean():.3f}")
print(f"Standard Deviation: {cv_scores.std():.3f}")
print(f"95% Confidence Interval: {cv_scores.mean():.3f} ± {1.96 * cv_scores.std():.3f}")

# Stratified K-Fold (maintains class distribution)
print("\n" + "="*50)
print("Stratified K-Fold Cross Validation:")
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

fold_num = 1
for train_idx, test_idx in skf.split(X, y):
    X_train, X_test = X[train_idx], X[test_idx]
    y_train, y_test = y[train_idx], y[test_idx]

    model.fit(X_train, y_train)
    score = model.score(X_test, y_test)

    print(f"Fold {fold_num}: Accuracy = {score:.3f}, "
            f"Train size = {len(train_idx)}, Test size = {len(test_idx)}")
    fold_num += 1

# Compare different K values
print("\n" + "="*50)
print("Comparing different K values:")
for k in [3, 5, 10]:
    scores = cross_val_score(model, X, y, cv=k)
    print(f"K={k}: Mean={scores.mean():.3f}, Std={scores.std():.3f}")

# Cross-validate multiple metrics
print("\n" + "="*50)
print("Multiple Metrics Evaluation:")
scoring = ['accuracy', 'precision', 'recall', 'f1']
cv_results = cross_validate(model, X, y, cv=5, scoring=scoring)

for metric in scoring:
    scores = cv_results[f'test_{metric}']
    print(f"{metric.capitalize()}: {scores.mean():.3f} (±{scores.std():.3f})")

# Compare different models
print("\n" + "="*50)
print("Comparing Multiple Models:")
models = {
    'Logistic Regression': LogisticRegression(max_iter=10000),
    'Decision Tree': DecisionTreeClassifier(random_state=42)
}

for name, model in models.items():
    scores = cross_val_score(model, X, y, cv=5)
    print(f"{name}: {scores.mean():.3f} (±{scores.std():.3f})")
        """,
            language="python",
        )

        st.success(
            "✅ **Best Practice**: Use Stratified K-Fold for classification and standard K-Fold for regression!"
        )

    # -------------------- Ensemble Methods --------------------
    elif st.session_state.current_topic == "Ensemble Methods":
        st.header("🎭 Ensemble Methods")

        st.markdown("""
        **Ensemble Methods** combine multiple models to create a stronger predictor.
        The idea: "Wisdom of the crowd" - many weak learners create a strong learner.

        ### Types of Ensemble:
        """)

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("1. Bagging (Bootstrap Aggregating)")
            st.markdown("""
            - Train models **in parallel** on random subsets
            - **Random Forest**: Ensemble of Decision Trees
            - Reduces variance (prevents overfitting)
            - Each model votes on final prediction
            """)

            st.subheader("2. Boosting")
            st.markdown("""
            - Train models **sequentially**
            - Each model corrects previous mistakes
            - **AdaBoost**, **Gradient Boosting**, **XGBoost**
            - Reduces bias (improves accuracy)
            """)

            st.image(
                "https://images.prismic.io/encord/34b910ef-a1e7-44ac-8e2c-0221c0e639f3_Ensemble+Learning+Bagging+%26+Boosting+-+Encord.png?auto=compress,format",
                caption="Bagging and Boosting",
            )

        with col2:
            st.subheader("3. Stacking")
            st.markdown("""
            - Combine different types of models
            - Use meta-learner to make final prediction
            - More complex but powerful
            """)

            st.image(
                "https://carpentries-incubator.github.io/machine-learning-novice-sklearn/fig/stacking.jpeg",
                caption="Stacking",
            )
            st.subheader("4. Voting")
            st.markdown("""
            - Simple majority voting
            - **Hard Voting**: Majority class
            - **Soft Voting**: Average probabilities
            """)

        st.code(
            """
from sklearn.ensemble import (RandomForestClassifier, AdaBoostClassifier,
                                GradientBoostingClassifier, VotingClassifier)
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.model_selection import cross_val_score
from sklearn.datasets import load_breast_cancer

# Load dataset
data = load_breast_cancer()
X, y = data.data, data.target

# 1. Random Forest (Bagging)
print("="*50)
print("1. RANDOM FOREST (Bagging)")
print("="*50)
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf_scores = cross_val_score(rf, X, y, cv=5)
print(f"Mean Accuracy: {rf_scores.mean():.3f} (±{rf_scores.std():.3f})")

# Feature importance
rf.fit(X, y)
importances = rf.feature_importances_
top_features = sorted(zip(data.feature_names, importances),
                        key=lambda x: x[1], reverse=True)[:5]
print("\nTop 5 Important Features:")
for feature, importance in top_features:
    print(f"  {feature}: {importance:.3f}")

# 2. AdaBoost (Boosting)
print("\n" + "="*50)
print("2. ADABOOST (Boosting)")
print("="*50)
ada = AdaBoostClassifier(n_estimators=50, random_state=42)
ada_scores = cross_val_score(ada, X, y, cv=5)
print(f"Mean Accuracy: {ada_scores.mean():.3f} (±{ada_scores.std():.3f})")

# 3. Gradient Boosting
print("\n" + "="*50)
print("3. GRADIENT BOOSTING")
print("="*50)
gb = GradientBoostingClassifier(n_estimators=100, random_state=42)
gb_scores = cross_val_score(gb, X, y, cv=5)
print(f"Mean Accuracy: {gb_scores.mean():.3f} (±{gb_scores.std():.3f})")

# 4. Voting Classifier (Ensemble of Different Models)
print("\n" + "="*50)
print("4. VOTING CLASSIFIER")
print("="*50)

# Individual models
lr = LogisticRegression(max_iter=10000)
dt = DecisionTreeClassifier(random_state=42)
svm = SVC(probability=True, random_state=42)

# Hard voting
voting_hard = VotingClassifier(
    estimators=[('lr', lr), ('dt', dt), ('svm', svm)],
    voting='hard'
)
hard_scores = cross_val_score(voting_hard, X, y, cv=5)
print(f"Hard Voting Accuracy: {hard_scores.mean():.3f} (±{hard_scores.std():.3f})")

# Soft voting (average probabilities)
voting_soft = VotingClassifier(
    estimators=[('lr', lr), ('dt', dt), ('svm', svm)],
    voting='soft'
)
soft_scores = cross_val_score(voting_soft, X, y, cv=5)
print(f"Soft Voting Accuracy: {soft_scores.mean():.3f} (±{soft_scores.std():.3f})")

# Comparison
print("\n" + "="*50)
print("COMPARISON OF ALL METHODS")
print("="*50)
results = {
    'Random Forest': rf_scores.mean(),
    'AdaBoost': ada_scores.mean(),
    'Gradient Boosting': gb_scores.mean(),
    'Voting (Hard)': hard_scores.mean(),
    'Voting (Soft)': soft_scores.mean()
}

for name, score in sorted(results.items(), key=lambda x: x[1], reverse=True):
    print(f"{name}: {score:.3f}")
        """,
            language="python",
        )

        st.success(
            "✅ **Pro Tip**: Random Forest is a great starting point - it's powerful, fast, and requires minimal tuning!"
        )
        st.info(
            "💡 **Popular Libraries**: For production, consider XGBoost, LightGBM, or CatBoost for even better performance!"
        )

# ==================== SECTION 3: DATA ANALYSIS WITH PYTHON ====================
elif st.session_state.current_section == "Data Analysis with Python":
    st.title("📊 Data Analysis with Python")

    # -------------------- Introduction to Data Analysis --------------------
    if st.session_state.current_topic == "Introduction to Data Analysis":
        st.header("📖 Introduction to Data Analysis")

        st.markdown("""
        **Data Analysis** is the process of inspecting, cleaning, transforming, and modeling data
        to discover useful information, draw conclusions, and support decision-making.

        ### The Data Analysis Process:
        1. **Ask Questions**: Define the problem
        2. **Collect Data**: Gather relevant data
        3. **Clean Data**: Handle missing values, duplicates, errors
        4. **Explore Data**: Discover patterns and relationships (EDA)
        5. **Analyze Data**: Apply statistical methods
        6. **Visualize**: Create charts and graphs
        7. **Communicate**: Present findings

        ### Key Python Libraries:
        - **Pandas**: Data manipulation and analysis
        - **NumPy**: Numerical computing
        - **Matplotlib**: Data visualization (basic)
        - **Seaborn**: Statistical data visualization (advanced)
        - **SciPy**: Scientific computing
        """)

        st.image(
            "https://emanuelaf.github.io/data-workflow.png",
            caption="Data Analysis Workflow",
        )

        st.code(
            """
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set display options
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', 100)
pd.set_option('display.width', 1000)

# Set visualization style
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (10, 6)

# Quick example: Load and analyze data
# Create sample dataset
data = {
    'Product': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Laptop', 'Mouse'],
    'Category': ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Electronics', 'Accessories'],
    'Price': [1200, 25, 75, 300, 1500, 30],
    'Quantity': [5, 50, 30, 10, 3, 45],
    'Date': pd.date_range('2024-01-01', periods=6, freq='D')
}

df = pd.DataFrame(data)

# Basic exploration
print("Dataset Shape:", df.shape)
print("\nFirst few rows:")
print(df.head())
print("\nBasic Statistics:")
print(df.describe())
print("\nData Types:")
print(df.dtypes)
print("\nMissing Values:")
print(df.isnull().sum())

# Quick analysis
total_revenue = (df['Price'] * df['Quantity']).sum()
print(f"\nTotal Revenue: ${total_revenue:,.2f}")
        """,
            language="python",
        )

        st.success("✅ **Remember**: Good data analysis starts with good questions!")

    # -------------------- EDA with Pandas Introduction --------------------
    elif st.session_state.current_topic == "EDA with Pandas - Introduction":
        st.header("🔍 Exploratory Data Analysis (EDA) with Pandas")

        st.markdown("""
        **Exploratory Data Analysis (EDA)** is the critical first step in understanding your data
        before applying any machine learning or statistical techniques.

        ### Goals of EDA:
        - Understand data structure and characteristics
        - Identify patterns, trends, and anomalies
        - Detect outliers and missing values
        - Test assumptions and hypotheses
        - Generate insights for further analysis

        ### Key EDA Techniques:
        1. **Summary Statistics**: Mean, median, std, min, max
        2. **Data Distribution**: Histograms, box plots
        3. **Relationships**: Scatter plots, correlation matrices
        4. **Categorical Analysis**: Value counts, bar charts
        5. **Time Series**: Trends over time
        """)

        st.image(
            "https://www.mrdbourke.com/content/images/size/w2000/2019/09/an-EDA-lifecycle.png",
            caption="EDA Lifecycle",
        )

        st.code(
            """
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Create comprehensive sample dataset
np.random.seed(42)
n = 100

data = {
    'CustomerID': range(1, n+1),
    'Age': np.random.randint(18, 70, n),
    'Income': np.random.randint(20000, 150000, n),
    'Spending': np.random.randint(100, 5000, n),
    'Gender': np.random.choice(['Male', 'Female'], n),
    'Region': np.random.choice(['North', 'South', 'East', 'West'], n),
    'MembershipYears': np.random.randint(1, 15, n)
}

df = pd.DataFrame(data)

# ========== STEP 1: Initial Data Inspection ==========
print("="*60)
print("STEP 1: INITIAL DATA INSPECTION")
print("="*60)

print(f"\nDataset Shape: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"\nFirst 5 rows:")
print(df.head())
print(f"\nLast 5 rows:")
print(df.tail())
print(f"\nRandom 5 rows:")
print(df.sample(5))

# ========== STEP 2: Data Types and Info ==========
print("\n" + "="*60)
print("STEP 2: DATA TYPES AND INFO")
print("="*60)
print(df.info())
print("\nData Types:")
print(df.dtypes)

# ========== STEP 3: Summary Statistics ==========
print("\n" + "="*60)
print("STEP 3: SUMMARY STATISTICS")
print("="*60)
print("\nNumerical Columns:")
print(df.describe())
print("\nCategorical Columns:")
print(df.describe(include='object'))

# ========== STEP 4: Missing Values ==========
print("\n" + "="*60)
print("STEP 4: MISSING VALUES")
print("="*60)
print(df.isnull().sum())
print(f"\nTotal missing values: {df.isnull().sum().sum()}")
print(f"Percentage missing: {(df.isnull().sum().sum() / (df.shape[0] * df.shape[1]) * 100):.2f}%")

# ========== STEP 5: Unique Values ==========
print("\n" + "="*60)
print("STEP 5: UNIQUE VALUES")
print("="*60)
for col in df.columns:
    print(f"{col}: {df[col].nunique()} unique values")

# ========== STEP 6: Value Counts for Categorical ==========
print("\n" + "="*60)
print("STEP 6: CATEGORICAL DISTRIBUTIONS")
print("="*60)
print("\nGender Distribution:")
print(df['Gender'].value_counts())
print("\nRegion Distribution:")
print(df['Region'].value_counts())

# ========== STEP 7: Correlation Analysis ==========
print("\n" + "="*60)
print("STEP 7: CORRELATION MATRIX")
print("="*60)
numerical_cols = df.select_dtypes(include=[np.number]).columns
correlation_matrix = df[numerical_cols].corr()
print(correlation_matrix)

# ========== STEP 8: Outlier Detection (IQR Method) ==========
print("\n" + "="*60)
print("STEP 8: OUTLIER DETECTION")
print("="*60)
for col in ['Age', 'Income', 'Spending']:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    outliers = df[(df[col] < Q1 - 1.5*IQR) | (df[col] > Q3 + 1.5*IQR)]
    print(f"{col}: {len(outliers)} outliers detected")

# ========== STEP 9: Key Insights ==========
print("\n" + "="*60)
print("STEP 9: KEY INSIGHTS")
print("="*60)
print(f"Average Age: {df['Age'].mean():.1f} years")
print(f"Average Income: ${df['Income'].mean():,.2f}")
print(f"Average Spending: ${df['Spending'].mean():,.2f}")
print(f"Most common region: {df['Region'].mode()[0]}")
print(f"Gender ratio: {(df['Gender'].value_counts(normalize=True) * 100).to_dict()}")
        """,
            language="python",
        )

        st.info(
            "💡 **Pro Tip**: Always start with EDA before any modeling - it saves time and improves results!"
        )

    # -------------------- Reading and Writing Files --------------------
    elif st.session_state.current_topic == "Reading and Writing Files":
        st.header("📁 Reading and Writing Files")

        st.markdown("""
        **Pandas** supports reading and writing data from various file formats:

        ### Supported Formats:
        - **CSV** (.csv) - Most common
        - **Excel** (.xlsx, .xls)
        - **JSON** (.json)
        - **SQL** (databases)
        - **HTML** (tables)
        - **Parquet** (.parquet) - Efficient binary format
        - **Pickle** (.pkl) - Python objects
        """)

        st.code(
            """
import pandas as pd
import numpy as np

# ========== CREATE SAMPLE DATA ==========
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, 30, 35, 28, 32],
    'City': ['New York', 'London', 'Paris', 'Tokyo', 'Sydney'],
    'Salary': [70000, 80000, 75000, 85000, 90000],
    'Department': ['IT', 'HR', 'IT', 'Finance', 'HR']
}
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# ========== 1. CSV FILES ==========
print("\n" + "="*60)
print("1. CSV FILES")
print("="*60)

# Write to CSV
df.to_csv('employees.csv', index=False)
print("✓ Written to 'employees.csv'")

# Read from CSV
df_csv = pd.read_csv('employees.csv')
print("\nRead from CSV:")
print(df_csv.head())

# CSV with specific options
df.to_csv('employees_custom.csv',
            index=False,           # Don't save index
            sep=';',               # Use semicolon as separator
            encoding='utf-8')      # Specify encoding

# Read CSV with options
df_custom = pd.read_csv('employees_custom.csv',
                        sep=';',
                        usecols=['Name', 'Age', 'Salary'],  # Select specific columns
                        nrows=3)  # Read only first 3 rows
print("\nRead with custom options:")
print(df_custom)

# ========== 2. EXCEL FILES ==========
print("\n" + "="*60)
print("2. EXCEL FILES")
print("="*60)

# Write to Excel
df.to_excel('employees.xlsx', index=False, sheet_name='Employees')
print("✓ Written to 'employees.xlsx'")

# Read from Excel
df_excel = pd.read_excel('employees.xlsx', sheet_name='Employees')
print("\nRead from Excel:")
print(df_excel.head())

# Write multiple sheets
with pd.ExcelWriter('company_data.xlsx') as writer:
    df.to_excel(writer, sheet_name='Employees', index=False)
    df[['Name', 'Department']].to_excel(writer, sheet_name='Departments', index=False)
print("✓ Written multiple sheets to 'company_data.xlsx'")

# ========== 3. JSON FILES ==========
print("\n" + "="*60)
print("3. JSON FILES")
print("="*60)

# Write to JSON
df.to_json('employees.json', orient='records', indent=4)
print("✓ Written to 'employees.json'")

# Read from JSON
df_json = pd.read_json('employees.json')
print("\nRead from JSON:")
print(df_json.head())

# Different JSON orientations
df.to_json('employees_columns.json', orient='columns')
df.to_json('employees_index.json', orient='index')
df.to_json('employees_values.json', orient='values')

# ========== 4. PARQUET FILES (Efficient) ==========
print("\n" + "="*60)
print("4. PARQUET FILES (Most Efficient)")
print("="*60)

# Write to Parquet
df.to_parquet('employees.parquet', index=False)
print("✓ Written to 'employees.parquet'")

# Read from Parquet
df_parquet = pd.read_parquet('employees.parquet')
print("\nRead from Parquet:")
print(df_parquet.head())

# ========== 5. HTML FILES ==========
print("\n" + "="*60)
print("5. HTML FILES")
print("="*60)

# Write to HTML
df.to_html('employees.html', index=False)
print("✓ Written to 'employees.html'")

# Read HTML tables from URL (example)
# url = 'https://example.com/table.html'
# df_html = pd.read_html(url)[0]  # Read first table

# ========== 6. CLIPBOARD ==========
print("\n" + "="*60)
print("6. CLIPBOARD (Copy/Paste)")
print("="*60)

# Copy to clipboard
df.to_clipboard(index=False)
print("✓ Copied to clipboard (can paste in Excel)")

# Read from clipboard
# df_clipboard = pd.read_clipboard()

# ========== COMMON READ OPTIONS ==========
print("\n" + "="*60)
print("COMMON READ OPTIONS")
print("="*60)

# Example with various options
example_code = '''
# Common reading options:
df = pd.read_csv('file.csv',
    sep=',',                    # Delimiter
    header=0,                   # Row number for column names
    names=['col1', 'col2'],    # Custom column names
    index_col='ID',            # Column to use as index
    usecols=['col1', 'col2'],  # Columns to read
    dtype={'col1': int},       # Specify data types
    parse_dates=['date_col'],  # Parse as dates
    na_values=['NA', 'NULL'],  # Values to treat as NaN
    nrows=1000,                # Number of rows to read
    skiprows=5,                # Skip first N rows
    encoding='utf-8',          # File encoding
    compression='gzip'         # Handle compressed files
)
'''
print(example_code)

# ========== FILE SIZE COMPARISON ==========
print("\n" + "="*60)
print("FILE SIZE COMPARISON")
print("="*60)
import os

files = {
    'CSV': 'employees.csv',
    'Excel': 'employees.xlsx',
    'JSON': 'employees.json',
    'Parquet': 'employees.parquet'
}

for format_name, filename in files.items():
    if os.path.exists(filename):
        size = os.path.getsize(filename)
        print(f"{format_name:10s}: {size:6d} bytes")

print("\n💡 Tip: Parquet is usually the most efficient format for large datasets!")
        """,
            language="python",
        )

        st.success(
            "✅ **Best Practice**: Use CSV for compatibility, Parquet for performance, Excel for business users!"
        )

    # -------------------- Summary Functions --------------------
    elif st.session_state.current_topic == "Summary Functions":
        st.header("📈 Summary Functions")

        st.markdown("""
        **Summary Functions** provide quick statistical insights about your data.

        ### Key Summary Functions:
        - **Descriptive Stats**: mean(), median(), mode(), std(), var()
        - **Aggregations**: sum(), count(), min(), max()
        - **Distribution**: quantile(), describe()
        - **Custom**: agg(), apply()
        """)

        st.code(
            """
import pandas as pd
import numpy as np

# Create sample dataset
np.random.seed(42)
data = {
    'Product': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Headphones'] * 20,
    'Category': ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Accessories'] * 20,
    'Price': np.random.randint(20, 1500, 100),
    'Quantity': np.random.randint(1, 50, 100),
    'Rating': np.random.uniform(3.0, 5.0, 100).round(1),
    'Month': np.random.choice(['Jan', 'Feb', 'Mar', 'Apr'], 100)
}
df = pd.DataFrame(data)
df['Revenue'] = df['Price'] * df['Quantity']

print("Sample Data:")
print(df.head())

# ========== BASIC STATISTICS ==========
print("\n" + "="*60)
print("BASIC STATISTICS")
print("="*60)

print(f"Mean Price: ${df['Price'].mean():.2f}")
print(f"Median Price: ${df['Price'].median():.2f}")
print(f"Mode Price: ${df['Price'].mode()[0]:.2f}")
print(f"Std Dev Price: ${df['Price'].std():.2f}")
print(f"Variance Price: {df['Price'].var():.2f}")

print(f"\nMin Price: ${df['Price'].min():.2f}")
print(f"Max Price: ${df['Price'].max():.2f}")
print(f"Range: ${df['Price'].max() - df['Price'].min():.2f}")

# ========== AGGREGATIONS ==========
print("\n" + "="*60)
print("AGGREGATIONS")
print("="*60)

print(f"Total Revenue: ${df['Revenue'].sum():,.2f}")
print(f"Total Quantity Sold: {df['Quantity'].sum()}")
print(f"Number of Transactions: {df['Price'].count()}")
print(f"Average Rating: {df['Rating'].mean():.2f}")

# ========== DESCRIBE - COMPREHENSIVE SUMMARY ==========
print("\n" + "="*60)
print("DESCRIBE - COMPREHENSIVE SUMMARY")
print("="*60)

# Numerical columns
print("\nNumerical Columns Summary:")
print(df[['Price', 'Quantity', 'Rating', 'Revenue']].describe())

# Include all percentiles
print("\nDetailed Percentiles:")
print(df['Price'].describe(percentiles=[.1, .25, .5, .75, .9, .95, .99]))

# Categorical columns
print("\nCategorical Columns Summary:")
print(df[['Product', 'Category', 'Month']].describe())

# ========== QUANTILES ==========
print("\n" + "="*60)
print("QUANTILES")
print("="*60)

print(f"25th Percentile (Q1): ${df['Price'].quantile(0.25):.2f}")
print(f"50th Percentile (Median): ${df['Price'].quantile(0.50):.2f}")
print(f"75th Percentile (Q3): ${df['Price'].quantile(0.75):.2f}")
print(f"90th Percentile: ${df['Price'].quantile(0.90):.2f}")

# Inter-Quartile Range (IQR)
Q1 = df['Price'].quantile(0.25)
Q3 = df['Price'].quantile(0.75)
IQR = Q3 - Q1
print(f"\nInter-Quartile Range (IQR): ${IQR:.2f}")

# ========== VALUE COUNTS ==========
print("\n" + "="*60)
print("VALUE COUNTS")
print("="*60)

print("\nProduct Counts:")
print(df['Product'].value_counts())

print("\nCategory Distribution (%):")
print(df['Category'].value_counts(normalize=True) * 100)

print("\nTop 3 Most Frequent Products:")
print(df['Product'].value_counts().head(3))

# ========== UNIQUE VALUES ==========
print("\n" + "="*60)
print("UNIQUE VALUES")
print("="*60)

print(f"Unique Products: {df['Product'].nunique()}")
print(f"Unique Categories: {df['Category'].nunique()}")
print(f"Unique Months: {df['Month'].nunique()}")

print("\nAll Unique Products:")
print(df['Product'].unique())

# ========== CORRELATION ==========
print("\n" + "="*60)
print("CORRELATION")
print("="*60)

print("\nCorrelation Matrix:")
print(df[['Price', 'Quantity', 'Rating', 'Revenue']].corr())

print(f"\nCorrelation between Price and Quantity: {df['Price'].corr(df['Quantity']):.3f}")
print(f"Correlation between Price and Rating: {df['Price'].corr(df['Rating']):.3f}")

# ========== CUSTOM AGGREGATIONS WITH AGG ==========
print("\n" + "="*60)
print("CUSTOM AGGREGATIONS")
print("="*60)

# Multiple aggregations on one column
print("\nPrice Statistics:")
print(df['Price'].agg(['count', 'mean', 'median', 'std', 'min', 'max']))

# Multiple aggregations on multiple columns
print("\nMultiple Column Aggregations:")
print(df[['Price', 'Quantity', 'Rating']].agg(['mean', 'median', 'std']))

# Different aggregations for different columns
print("\nCustom Aggregations per Column:")
result = df.agg({
    'Price': ['mean', 'max', 'min'],
    'Quantity': ['sum', 'mean'],
    'Rating': ['mean', 'max'],
    'Revenue': ['sum', 'mean']
})
print(result)

# ========== CUMULATIVE STATISTICS ==========
print("\n" + "="*60)
print("CUMULATIVE STATISTICS")
print("="*60)

df_sorted = df.sort_values('Price')
print("\nFirst 10 rows with cumulative sum:")
print(df_sorted[['Product', 'Price']].head(10).assign(
    CumulativeSum = df_sorted['Price'].head(10).cumsum()
))

# ========== PERCENTILE RANK ==========
print("\n" + "="*60)
print("PERCENTILE RANK")
print("="*60)

df['Price_Rank'] = df['Price'].rank(pct=True) * 100
print("\nSample with Percentile Rank:")
print(df[['Product', 'Price', 'Price_Rank']].head(10))

# ========== CUSTOM SUMMARY FUNCTION ==========
print("\n" + "="*60)
print("CUSTOM SUMMARY FUNCTION")
print("="*60)

def custom_summary(series):
    return pd.Series({
        'Total': series.sum(),
        'Average': series.mean(),
        'Median': series.median(),
        'Std': series.std(),
        'Range': series.max() - series.min(),
        'CV': (series.std() / series.mean()) * 100  # Coefficient of Variation
    })

print("\nCustom Summary for Revenue:")
print(custom_summary(df['Revenue']))
        """,
            language="python",
        )

        st.info(
            "💡 **Quick Tip**: Use `.describe()` for quick overview, `.agg()` for custom analysis!"
        )

    # -------------------- Grouping & Sorting --------------------
    elif st.session_state.current_topic == "Grouping & Sorting":
        st.header("🔄 Grouping & Sorting")

        st.markdown("""
        **Grouping** allows you to split data into groups and apply functions to each group.
        **Sorting** arranges data in a specific order.

        ### Key Operations:
        - **groupby()**: Group data by columns
        - **agg()**: Apply multiple functions to groups
        - **sort_values()**: Sort by column values
        - **sort_index()**: Sort by index
        """)

        st.image(
            "https://www.dontusethiscode.com/_static/blog-images/groupby-apply.png",
            caption="GroupBy Operation",
        )

        st.code(
            """
import pandas as pd
import numpy as np

# Create comprehensive sample dataset
np.random.seed(42)
data = {
    'Date': pd.date_range('2024-01-01', periods=100, freq='D'),
    'Product': np.random.choice(['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Headphones'], 100),
    'Category': np.random.choice(['Electronics', 'Accessories'], 100),
    'Region': np.random.choice(['North', 'South', 'East', 'West'], 100),
    'Sales': np.random.randint(100, 5000, 100),
    'Quantity': np.random.randint(1, 20, 100),
    'Discount': np.random.uniform(0, 0.3, 100).round(2)
}
df = pd.DataFrame(data)
df['Revenue'] = df['Sales'] * df['Quantity']

print("Sample Data:")
print(df.head(10))

# ========== BASIC GROUPING ==========
print("\n" + "="*60)
print("BASIC GROUPING")
print("="*60)

# Group by single column
print("\nAverage Sales by Product:")
print(df.groupby('Product')['Sales'].mean().round(2))

# Group by single column with multiple aggregations
print("\nSales Statistics by Product:")
print(df.groupby('Product')['Sales'].agg(['count', 'mean', 'sum', 'min', 'max']).round(2))

# ========== MULTIPLE COLUMN GROUPING ==========
print("\n" + "="*60)
print("MULTIPLE COLUMN GROUPING")
print("="*60)

# Group by multiple columns
print("\nRevenue by Product and Region:")
result = df.groupby(['Product', 'Region'])['Revenue'].sum().round(2)
print(result)

# Unstack for better view
print("\nRevenue Pivot Table:")
print(df.groupby(['Product', 'Region'])['Revenue'].sum().unstack(fill_value=0))

# ========== MULTIPLE AGGREGATIONS ==========
print("\n" + "="*60)
print("MULTIPLE AGGREGATIONS")
print("="*60)

# Apply different functions to different columns
agg_dict = {
    'Sales': ['sum', 'mean', 'count'],
    'Quantity': ['sum', 'mean'],
    'Revenue': ['sum', 'max'],
    'Discount': 'mean'
}

print("\nComprehensive Statistics by Category:")
result = df.groupby('Category').agg(agg_dict).round(2)
print(result)

# ========== CUSTOM AGGREGATION FUNCTIONS ==========
print("\n" + "="*60)
print("CUSTOM AGGREGATION FUNCTIONS")
print("="*60)

def range_func(x):
    return x.max() - x.min()

def coef_var(x):
    return (x.std() / x.mean()) * 100

print("\nCustom Aggregations by Product:")
custom_agg = df.groupby('Product')['Sales'].agg([
    ('Total', 'sum'),
    ('Average', 'mean'),
    ('Std Dev', 'std'),
    ('Range', range_func),
    ('CV%', coef_var)
]).round(2)
print(custom_agg)

# ========== TRANSFORM (Keep original shape) ==========
print("\n" + "="*60)
print("TRANSFORM - ADD GROUP STATISTICS TO ORIGINAL DF")
print("="*60)

# Add group mean to each row
df['Product_Avg_Sales'] = df.groupby('Product')['Sales'].transform('mean')
df['Region_Total_Revenue'] = df.groupby('Region')['Revenue'].transform('sum')

print("\nFirst 10 rows with group statistics:")
print(df[['Product', 'Region', 'Sales', 'Product_Avg_Sales', 'Revenue', 'Region_Total_Revenue']].head(10))

# ========== FILTER GROUPS ==========
print("\n" + "="*60)
print("FILTER GROUPS")
print("="*60)

# Keep only groups with more than 15 records
filtered = df.groupby('Product').filter(lambda x: len(x) > 15)
print(f"\nProducts with more than 15 transactions:")
print(filtered['Product'].value_counts())

# ========== SORTING BY VALUES ==========
print("\n" + "="*60)
print("SORTING BY VALUES")
print("="*60)

# Sort by single column
print("\nTop 10 Highest Revenue Transactions:")
print(df.nlargest(10, 'Revenue')[['Product', 'Region', 'Revenue']])

# Sort by multiple columns
print("\nSorted by Category (asc) then Sales (desc):")
sorted_df = df.sort_values(['Category', 'Sales'], ascending=[True, False])
print(sorted_df[['Category', 'Product', 'Sales']].head(10))

# ========== SORTING GROUPED DATA ==========
print("\n" + "="*60)
print("SORTING GROUPED DATA")
print("="*60)

# Top 3 products by total revenue
print("\nTop 3 Products by Total Revenue:")
top_products = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(3)
print(top_products)

# Bottom 2 regions by average sales
print("\nBottom 2 Regions by Average Sales:")
bottom_regions = df.groupby('Region')['Sales'].mean().sort_values().head(2)
print(bottom_regions)

# ========== SORTING BY INDEX ==========
print("\n" + "="*60)
print("SORTING BY INDEX")
print("="*60)

indexed_df = df.set_index('Product')
print("\nSorted by Product Name (Index):")
print(indexed_df.sort_index().head())

# ========== PERCENTILE BY GROUP ==========
print("\n" + "="*60)
print("PERCENTILE BY GROUP")
print("="*60)

print("\n90th Percentile Sales by Category:")
percentiles = df.groupby('Category')['Sales'].quantile(0.9)
print(percentiles)

# ========== PIVOT TABLE (Advanced Grouping) ==========
print("\n" + "="*60)
print("PIVOT TABLE")
print("="*60)

pivot = pd.pivot_table(
    df,
    values='Revenue',
    index='Product',
    columns='Region',
    aggfunc=['sum', 'mean'],
    fill_value=0,
    margins=True  # Add totals
)
print("\nPivot Table - Revenue by Product and Region:")
print(pivot)

# ========== RESAMPLE (Time-based Grouping) ==========
print("\n" + "="*60)
print("TIME-BASED GROUPING (RESAMPLE)")
print("="*60)

df_time = df.set_index('Date')

# Weekly aggregation
weekly = df_time['Revenue'].resample('W').sum()
print("\nWeekly Total Revenue:")
print(weekly.head(10))

# Monthly aggregation
monthly = df_time.resample('M').agg({
    'Revenue': 'sum',
    'Sales': 'mean',
    'Quantity': 'sum'
})
print("\nMonthly Aggregations:")
print(monthly.head())

# ========== CROSS-TABULATION ==========
print("\n" + "="*60)
print("CROSS-TABULATION")
print("="*60)

crosstab = pd.crosstab(
    df['Product'],
    df['Region'],
    values=df['Revenue'],
    aggfunc='sum',
    margins=True
)
print("\nCross-tabulation: Revenue by Product and Region:")
print(crosstab)
        """,
            language="python",
        )

        st.success(
            "✅ **Pro Tip**: Combine groupby() with sort_values() for powerful insights!"
        )

    # -------------------- Indexing, Selecting & Assigning --------------------
    elif st.session_state.current_topic == "Indexing, Selecting & Assigning":
        st.header("🎯 Indexing, Selecting & Assigning")

        st.markdown("""
        **Indexing and Selection** are fundamental operations for accessing and modifying data.

        ### Selection Methods:
        - **[ ]**: Column selection
        - **.loc[ ]**: Label-based selection
        - **.iloc[ ]**: Position-based selection
        - **.at[ ]**: Fast scalar access (label)
        - **.iat[ ]**: Fast scalar access (position)
        - **Boolean indexing**: Conditional selection
        """)

        st.code(
            """
import pandas as pd
import numpy as np

# Create sample dataset
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace', 'Henry'],
    'Age': [25, 30, 35, 28, 32, 45, 29, 38],
    'City': ['New York', 'London', 'Paris', 'Tokyo', 'Sydney', 'Berlin', 'Toronto', 'Mumbai'],
    'Salary': [70000, 80000, 75000, 85000, 90000, 95000, 72000, 88000],
    'Department': ['IT', 'HR', 'IT', 'Finance', 'HR', 'IT', 'Finance', 'HR'],
    'Experience': [3, 7, 10, 5, 8, 15, 4, 12]
}
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)
print(f"\nShape: {df.shape}")

# ========== COLUMN SELECTION ==========
print("\n" + "="*60)
print("COLUMN SELECTION")
print("="*60)

# Single column (returns Series)
print("\nSingle column (Series):")
print(df['Name'])
print(f"Type: {type(df['Name'])}")

# Single column (returns DataFrame)
print("\nSingle column (DataFrame):")
print(df[['Name']])
print(f"Type: {type(df[['Name']])}")

# Multiple columns
print("\nMultiple columns:")
print(df[['Name', 'Age', 'Salary']])

# Select columns by condition
numeric_cols = df.select_dtypes(include=[np.number]).columns
print(f"\nNumeric columns: {numeric_cols.tolist()}")
print(df[numeric_cols])

# ========== ROW SELECTION WITH SLICING ==========
print("\n" + "="*60)
print("ROW SELECTION WITH SLICING")
print("="*60)

# First 3 rows
print("\nFirst 3 rows:")
print(df[:3])

# Rows 2 to 5
print("\nRows 2 to 5:")
print(df[2:5])

# Last 2 rows
print("\nLast 2 rows:")
print(df[-2:])

# ========== LOC - LABEL-BASED INDEXING ==========
print("\n" + "="*60)
print("LOC - LABEL-BASED INDEXING")
print("="*60)

# Single row by index
print("\nRow at index 2:")
print(df.loc[2])

# Multiple rows by index
print("\nRows 1, 3, 5:")
print(df.loc[[1, 3, 5]])

# Rows and specific columns
print("\nRows 0-3, columns Name and Salary:")
print(df.loc[0:3, ['Name', 'Salary']])

# All rows, specific columns
print("\nAll rows, Name and City columns:")
print(df.loc[:, ['Name', 'City']])

# Slice of rows and columns
print("\nRows 2-5, Age to Department:")
print(df.loc[2:5, 'Age':'Department'])

# ========== ILOC - POSITION-BASED INDEXING ==========
print("\n" + "="*60)
print("ILOC - POSITION-BASED INDEXING")
print("="*60)

# Single row by position
print("\nSecond row (position 1):")
print(df.iloc[1])

# Multiple rows by position
print("\nFirst, third, and fifth rows:")
print(df.iloc[[0, 2, 4]])

# Rows and columns by position
print("\nFirst 3 rows, first 2 columns:")
print(df.iloc[0:3, 0:2])

# All rows, specific columns by position
print("\nAll rows, columns 0 and 3:")
print(df.iloc[:, [0, 3]])

# Negative indexing
print("\nLast row:")
print(df.iloc[-1])

# ========== BOOLEAN INDEXING (FILTERING) ==========
print("\n" + "="*60)
print("BOOLEAN INDEXING (FILTERING)")
print("="*60)

# Single condition
print("\nEmployees with Salary > 80000:")
high_earners = df[df['Salary'] > 80000]
print(high_earners)

# Multiple conditions (AND)
print("\nIT employees with Salary > 75000:")
it_high_earners = df[(df['Department'] == 'IT') & (df['Salary'] > 75000)]
print(it_high_earners)

# Multiple conditions (OR)
print("\nEmployees in IT or HR:")
it_or_hr = df[(df['Department'] == 'IT') | (df['Department'] == 'HR')]
print(it_or_hr)

# NOT condition
print("\nEmployees NOT in IT:")
not_it = df[df['Department'] != 'IT']
print(not_it)

# ISIN - Multiple values
print("\nEmployees in specific cities:")
selected_cities = df[df['City'].isin(['New York', 'London', 'Tokyo'])]
print(selected_cities)

# String methods
print("\nNames starting with 'A':")
starts_with_a = df[df['Name'].str.startswith('A')]
print(starts_with_a)

# Between
print("\nEmployees with Age between 28 and 35:")
age_range = df[df['Age'].between(28, 35)]
print(age_range)

# ========== QUERY METHOD ==========
print("\n" + "="*60)
print("QUERY METHOD (Alternative syntax)")
print("="*60)

print("\nUsing query() - Salary > 80000 and Department == 'IT':")
result = df.query("Salary > 80000 and Department == 'IT'")
print(result)

print("\nQuery with variable:")
min_salary = 75000
result = df.query("Salary > @min_salary")
print(result)

# ========== AT & IAT - FAST SCALAR ACCESS ==========
print("\n" + "="*60)
print("AT & IAT - FAST SCALAR ACCESS")
print("="*60)

# Access single value by label
value = df.at[2, 'Name']
print(f"\nValue at row 2, column 'Name': {value}")

# Access single value by position
value = df.iat[2, 0]
print(f"Value at row 2, column 0: {value}")

# ========== ASSIGNING VALUES ==========
print("\n" + "="*60)
print("ASSIGNING VALUES")
print("="*60)

# Create copy to avoid modifying original
df_copy = df.copy()

# Assign to entire column
df_copy['Bonus'] = 5000
print("\nAdded Bonus column:")
print(df_copy.head())

# Assign based on calculation
df_copy['Total_Comp'] = df_copy['Salary'] + df_copy['Bonus']
print("\nCalculated Total Compensation:")
print(df_copy[['Name', 'Salary', 'Bonus', 'Total_Comp']].head())

# Conditional assignment
df_copy['Level'] = 'Junior'
df_copy.loc[df_copy['Experience'] >= 8, 'Level'] = 'Senior'
df_copy.loc[(df_copy['Experience'] >= 5) & (df_copy['Experience'] < 8), 'Level'] = 'Mid'
print("\nAssigned Level based on Experience:")
print(df_copy[['Name', 'Experience', 'Level']])

# Assign to specific cells
df_copy.at[0, 'Salary'] = 75000
print(f"\nUpdated salary for {df_copy.at[0, 'Name']}: ${df_copy.at[0, 'Salary']}")

# Multiple column assignment
df_copy = df_copy.assign(
    Salary_K=lambda x: x['Salary'] / 1000,
    City_Length=lambda x: x['City'].str.len()
)
print("\nAssigned multiple new columns:")
print(df_copy[['Name', 'Salary_K', 'City_Length']].head())

# ========== WHERE & MASK ==========
print("\n" + "="*60)
print("WHERE & MASK")
print("="*60)

# Replace values that don't meet condition
df_where = df.copy()
df_where['Salary_Capped'] = df_where['Salary'].where(df_where['Salary'] <= 85000, 85000)
print("\nCapped Salary at 85000:")
print(df_where[['Name', 'Salary', 'Salary_Capped']])

# Mask (opposite of where)
df_mask = df.copy()
df_mask['High_Salary'] = df_mask['Salary'].mask(df_mask['Salary'] < 80000, 'Standard')
print("\nMasked low salaries:")
print(df_mask[['Name', 'Salary', 'High_Salary']])

# ========== ADVANCED SELECTION ==========
print("\n" + "="*60)
print("ADVANCED SELECTION")
print("="*60)

# Get rows where any column is null
print("\nRows with any null values:")
print(df[df.isnull().any(axis=1)])

# Select rows with duplicates
df_dup = df.copy()
df_dup = pd.concat([df_dup, df_dup.iloc[[0, 1]]], ignore_index=True)
print("\nDuplicate rows:")
print(df_dup[df_dup.duplicated(keep=False)])

# nlargest / nsmallest
print("\nTop 3 highest salaries:")
print(df.nlargest(3, 'Salary')[['Name', 'Salary']])

print("\nBottom 2 by age:")
print(df.nsmallest(2, 'Age')[['Name', 'Age']])

# Sample random rows
print("\nRandom 3 rows:")
print(df.sample(3, random_state=42))
        """,
            language="python",
        )

        st.info(
            "💡 **Quick Guide**: Use .loc for labels, .iloc for positions, boolean indexing for conditions!"
        )

    # -------------------- Data Types and Missing Values --------------------
    elif st.session_state.current_topic == "Data Types and Missing Values":
        st.header("🔧 Data Types and Missing Values")

        st.markdown("""
        **Data Types** determine how data is stored and what operations can be performed.
        **Missing Values** are inevitable in real-world data and must be handled properly.

        ### Common Data Types:
        - **int64**: Integers
        - **float64**: Floating-point numbers
        - **object**: Strings (text)
        - **bool**: Boolean (True/False)
        - **datetime64**: Dates and times
        - **category**: Categorical data (efficient for repeated values)

        ### Missing Value Handling:
        - **Detection**: isnull(), notnull(), isna()
        - **Removal**: dropna()
        - **Filling**: fillna(), ffill(), bfill()
        - **Interpolation**: interpolate()
        """)

        st.code(
            """
import pandas as pd
import numpy as np

# Create dataset with various data types and missing values
data = {
    'ID': [1, 2, 3, 4, 5, 6, 7, 8],
    'Name': ['Alice', 'Bob', None, 'David', 'Eve', 'Frank', np.nan, 'Henry'],
    'Age': [25, 30, 35, None, 32, 45, 29, 38],
    'Salary': [70000.0, 80000.0, None, 85000.0, 90000.0, None, 72000.0, 88000.0],
    'Department': ['IT', 'HR', 'IT', None, 'HR', 'IT', 'Finance', 'HR'],
    'Join_Date': ['2020-01-15', '2019-06-20', '2018-03-10', None,
                    '2021-08-05', '2017-11-30', '2022-02-14', '2019-09-22'],
    'Is_Active': [True, True, False, True, None, True, True, False]
}
df = pd.DataFrame(data)

print("Original DataFrame with Missing Values:")
print(df)
print("\n" + "="*60)

# ========== DATA TYPES ==========
print("DATA TYPES")
print("="*60)

print("\nCurrent Data Types:")
print(df.dtypes)

print("\nDetailed Info:")
df.info()

# ========== TYPE CONVERSION ==========
print("\n" + "="*60)
print("TYPE CONVERSION")
print("="*60)

# Convert to numeric
df['Age'] = pd.to_numeric(df['Age'], errors='coerce')  # coerce invalid to NaN
print("\nAge converted to numeric:")
print(df['Age'].dtype)

# Convert to datetime
df['Join_Date'] = pd.to_datetime(df['Join_Date'], errors='coerce')
print("Join_Date converted to datetime:")
print(df['Join_Date'].dtype)

# Convert to category (memory efficient)
df['Department'] = df['Department'].astype('category')
print("Department converted to category:")
print(df['Department'].dtype)

# Convert to string
df['ID'] = df['ID'].astype(str)
print("ID converted to string:")
print(df['ID'].dtype)

print("\nUpdated Data Types:")
print(df.dtypes)

# ========== DETECTING MISSING VALUES ==========
print("\n" + "="*60)
print("DETECTING MISSING VALUES")
print("="*60)

# Check for missing values
print("\nMissing values per column:")
print(df.isnull().sum())

# Total missing values
total_missing = df.isnull().sum().sum()
print(f"\nTotal missing values: {total_missing}")

# Percentage of missing values
print("\nPercentage missing per column:")
print((df.isnull().sum() / len(df) * 100).round(2))

# Rows with any missing values
print(f"\nRows with any missing values: {df.isnull().any(axis=1).sum()}")

# Rows with all missing values
print(f"Rows with all missing values: {df.isnull().all(axis=1).sum()}")

# Check specific column
print(f"\nMissing values in 'Name': {df['Name'].isnull().sum()}")
print(f"Non-missing values in 'Salary': {df['Salary'].notnull().sum()}")

# Visualize missing data pattern
print("\nMissing Data Pattern (True = Missing):")
print(df.isnull())

# ========== FILTERING MISSING VALUES ==========
print("\n" + "="*60)
print("FILTERING MISSING VALUES")
print("="*60)

# Rows where specific column is missing
print("\nRows where Salary is missing:")
print(df[df['Salary'].isnull()])

# Rows where specific column is NOT missing
print("\nRows where Department is NOT missing:")
print(df[df['Department'].notnull()])

# ========== DROPPING MISSING VALUES ==========
print("\n" + "="*60)
print("DROPPING MISSING VALUES")
print("="*60)

# Drop rows with ANY missing values
df_dropna = df.dropna()
print(f"\nAfter dropping rows with ANY missing: {len(df_dropna)} rows remain")
print(df_dropna)

# Drop rows with ALL missing values
df_dropna_all = df.dropna(how='all')
print(f"\nAfter dropping rows with ALL missing: {len(df_dropna_all)} rows")

# Drop rows with missing values in specific columns
df_dropna_subset = df.dropna(subset=['Name', 'Salary'])
print(f"\nAfter dropping rows with missing Name or Salary: {len(df_dropna_subset)} rows")

# Drop columns with ANY missing values
df_dropna_cols = df.dropna(axis=1)
print(f"\nColumns after dropping those with ANY missing: {df_dropna_cols.columns.tolist()}")

# Drop columns with more than 20% missing
threshold = len(df) * 0.8  # Keep columns with at least 80% non-null
df_dropna_thresh = df.dropna(axis=1, thresh=threshold)
print(f"\nColumns after threshold: {df_dropna_thresh.columns.tolist()}")

# ========== FILLING MISSING VALUES ==========
print("\n" + "="*60)
print("FILLING MISSING VALUES")
print("="*60)

df_filled = df.copy()

# Fill with specific value
df_filled['Name'] = df_filled['Name'].fillna('Unknown')
print("\nName column after filling with 'Unknown':")
print(df_filled['Name'])

# Fill with mean
df_filled['Age'] = df_filled['Age'].fillna(df_filled['Age'].mean())
print(f"\nAge column after filling with mean ({df_filled['Age'].mean():.1f}):")
print(df_filled['Age'])

# Fill with median
df_filled['Salary'] = df_filled['Salary'].fillna(df_filled['Salary'].median())
print(f"\nSalary after filling with median ({df_filled['Salary'].median():.0f}):")
print(df_filled['Salary'])

# Fill with mode (most frequent)
df_filled['Department'] = df_filled['Department'].fillna(df_filled['Department'].mode()[0])
print(f"\nDepartment after filling with mode ({df_filled['Department'].mode()[0]}):")
print(df_filled['Department'])

# Fill with forward fill (use previous value)
df_ffill = df.copy()
df_ffill['Salary'] = df_ffill['Salary'].ffill()
print("\nSalary after forward fill:")
print(df_ffill['Salary'])

# Fill with backward fill (use next value)
df_bfill = df.copy()
df_bfill['Salary'] = df_bfill['Salary'].bfill()
print("\nSalary after backward fill:")
print(df_bfill['Salary'])

# Fill different columns with different values
df_multifill = df.copy()
fill_values = {
    'Name': 'Unknown',
    'Age': df['Age'].mean(),
    'Salary': df['Salary'].median(),
    'Department': 'Unassigned',
    'Is_Active': False
}
df_multifill = df_multifill.fillna(fill_values)
print("\nAfter filling with multiple strategies:")
print(df_multifill)

# ========== INTERPOLATION ==========
print("\n" + "="*60)
print("INTERPOLATION")
print("="*60)

# Create time series data with gaps
ts_data = {
    'Date': pd.date_range('2024-01-01', periods=10, freq='D'),
    'Value': [10, 20, None, None, 50, None, 70, 80, None, 100]
}
df_ts = pd.DataFrame(ts_data)

print("\nOriginal time series:")
print(df_ts)

# Linear interpolation
df_ts['Linear'] = df_ts['Value'].interpolate(method='linear')
print("\nLinear interpolation:")
print(df_ts)

# Polynomial interpolation
df_ts['Poly'] = df_ts['Value'].interpolate(method='polynomial', order=2)
print("\nPolynomial interpolation:")
print(df_ts[['Value', 'Linear', 'Poly']])

# ========== REPLACING VALUES ==========
print("\n" + "="*60)
print("REPLACING VALUES")
print("="*60)

df_replace = df.copy()

# Replace specific values
df_replace['Department'] = df_replace['Department'].replace('IT', 'Information Technology')
print("\nAfter replacing IT with Information Technology:")
print(df_replace['Department'])

# Replace multiple values
replacements = {'HR': 'Human Resources', 'Finance': 'Financial'}
df_replace['Department'] = df_replace['Department'].replace(replacements)
print("\nAfter multiple replacements:")
print(df_replace['Department'])

# Replace using regex
df_replace['Name'] = df_replace['Name'].str.replace(r'^A', 'Z', regex=True)
print("\nNames after regex replacement:")
print(df_replace['Name'])

# ========== CATEGORY TYPE OPTIMIZATION ==========
print("\n" + "="*60)
print("MEMORY OPTIMIZATION WITH CATEGORY TYPE")
print("="*60)

# Check memory usage before
df_mem = df.copy()
memory_before = df_mem['Department'].memory_usage(deep=True)

# Convert to category
df_mem['Department'] = df_mem['Department'].astype('category')
memory_after = df_mem['Department'].memory_usage(deep=True)

print(f"\nMemory before: {memory_before} bytes")
print(f"Memory after: {memory_after} bytes")
print(f"Savings: {((memory_before - memory_after) / memory_before * 100):.1f}%")

# ========== HANDLING OUTLIERS ==========
print("\n" + "="*60)
print("HANDLING OUTLIERS (Related to Data Quality)")
print("="*60)

# IQR method
Q1 = df['Salary'].quantile(0.25)
Q3 = df['Salary'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

print(f"\nSalary outlier bounds: [{lower_bound:.2f}, {upper_bound:.2f}]")

# Cap outliers
df_capped = df.copy()
df_capped['Salary'] = df_capped['Salary'].clip(lower=lower_bound, upper=upper_bound)
print("Salaries after capping outliers:")
print(df_capped['Salary'])
        """,
            language="python",
        )

        st.warning(
            "⚠️ **Important**: Always understand WHY data is missing before deciding how to handle it!"
        )
        st.success(
            "✅ **Best Practice**: Document your missing value handling decisions for reproducibility!"
        )

    # -------------------- Renaming and Combining --------------------
    elif st.session_state.current_topic == "Renaming and Combining":
        st.header("🔗 Renaming and Combining")

        st.markdown("""
        **Renaming** helps standardize column and index names.
        **Combining** DataFrames allows you to merge data from multiple sources.

        ### Renaming Methods:
        - **rename()**: Rename columns/index
        - **set_axis()**: Replace entire axis
        - **add_prefix() / add_suffix()**: Bulk renaming

        ### Combining Methods:
        - **concat()**: Stack DataFrames vertically or horizontally
        - **merge()**: SQL-style joins
        - **join()**: Join on index
        - **append()**: Add rows (deprecated in newer versions, use concat)
        """)

        st.image(
            "https://miro.medium.com/v2/resize:fit:1400/1*9eH1_7VbTZPZd9jBiGIyNA.png",
            caption="Merge Types Visualization",
            width=600,
        )

        st.code(
            """
import pandas as pd
import numpy as np

# ========== RENAMING COLUMNS ==========
print("="*60)
print("RENAMING COLUMNS")
print("="*60)

# Create sample DataFrame
df = pd.DataFrame({
    'A': [1, 2, 3],
    'B': [4, 5, 6],
    'C': [7, 8, 9]
})

print("Original DataFrame:")
print(df)

# Rename specific columns
df_renamed = df.rename(columns={'A': 'Alpha', 'B': 'Beta'})
print("\nAfter renaming A and B:")
print(df_renamed)

# Rename with function
df_upper = df.rename(columns=str.lower)
print("\nColumn names to lowercase:")
print(df_upper)

# Rename with lambda
df_prefixed = df.rename(columns=lambda x: f'col_{x}')
print("\nAdded prefix to columns:")
print(df_prefixed)

# Add prefix/suffix to all columns
df_prefix = df.add_prefix('feature_')
print("\nAdded 'feature_' prefix:")
print(df_prefix)

df_suffix = df.add_suffix('_data')
print("\nAdded '_data' suffix:")
print(df_suffix)

# Replace all column names
df_new_cols = df.copy()
df_new_cols.columns = ['X', 'Y', 'Z']
print("\nCompletely new column names:")
print(df_new_cols)

# ========== RENAMING INDEX ==========
print("\n" + "="*60)
print("RENAMING INDEX")
print("="*60)

df_idx = df.copy()
df_idx.index = ['row1', 'row2', 'row3']
print("\nCustom index names:")
print(df_idx)

# Rename index with rename
df_idx_renamed = df_idx.rename(index={'row1': 'first', 'row2': 'second'})
print("\nRenamed specific index values:")
print(df_idx_renamed)

# ========== CLEAN COLUMN NAMES ==========
print("\n" + "="*60)
print("CLEANING COLUMN NAMES")
print("="*60)

# DataFrame with messy column names
df_messy = pd.DataFrame({
    ' Name  ': ['Alice', 'Bob'],
    'AGE': [25, 30],
    'City Name': ['NY', 'LA'],
    'Salary($)': [70000, 80000]
})

print("Messy column names:")
print(df_messy.columns.tolist())

# Clean column names
df_clean = df_messy.copy()
df_clean.columns = (df_clean.columns
                    .str.strip()           # Remove spaces
                    .str.lower()           # Lowercase
                    .str.replace(' ', '_') # Replace spaces with underscore
                    .str.replace('(', '')  # Remove special chars
                    .str.replace(')', '')
                    .str.replace('$', ''))

print("\nCleaned column names:")
print(df_clean.columns.tolist())
print(df_clean)

# ========== CONCAT - VERTICAL STACKING ==========
print("\n" + "="*60)
print("CONCAT - VERTICAL STACKING (Add Rows)")
print("="*60)

df1 = pd.DataFrame({
    'ID': [1, 2, 3],
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Score': [85, 90, 88]
})

df2 = pd.DataFrame({
    'ID': [4, 5],
    'Name': ['David', 'Eve'],
    'Score': [92, 87]
})

print("DataFrame 1:")
print(df1)
print("\nDataFrame 2:")
print(df2)

# Vertical concatenation
df_concat_v = pd.concat([df1, df2], ignore_index=True)
print("\nVertically concatenated:")
print(df_concat_v)

# With keys to identify source
df_concat_keys = pd.concat([df1, df2], keys=['batch1', 'batch2'])
print("\nWith keys:")
print(df_concat_keys)

# ========== CONCAT - HORIZONTAL STACKING ==========
print("\n" + "="*60)
print("CONCAT - HORIZONTAL STACKING (Add Columns)")
print("="*60)

df_left = pd.DataFrame({
    'ID': [1, 2, 3],
    'Name': ['Alice', 'Bob', 'Charlie']
})

df_right = pd.DataFrame({
    'Age': [25, 30, 35],
    'City': ['NY', 'LA', 'SF']
})

print("Left DataFrame:")
print(df_left)
print("\nRight DataFrame:")
print(df_right)

# Horizontal concatenation
df_concat_h = pd.concat([df_left, df_right], axis=1)
print("\nHorizontally concatenated:")
print(df_concat_h)

# ========== MERGE - INNER JOIN ==========
print("\n" + "="*60)
print("MERGE - INNER JOIN (SQL-style)")
print("="*60)

employees = pd.DataFrame({
    'EmployeeID': [1, 2, 3, 4],
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'DeptID': [10, 20, 10, 30]
})

departments = pd.DataFrame({
    'DeptID': [10, 20, 30, 40],
    'Department': ['IT', 'HR', 'Finance', 'Marketing']
})

print("Employees:")
print(employees)
print("\nDepartments:")
print(departments)

# Inner join (keeps only matching rows)
df_inner = pd.merge(employees, departments, on='DeptID', how='inner')
print("\nInner Join:")
print(df_inner)

# ========== MERGE - LEFT JOIN ==========
print("\n" + "="*60)
print("MERGE - LEFT JOIN")
print("="*60)

# Left join (keeps all left rows)
df_left = pd.merge(employees, departments, on='DeptID', how='left')
print("Left Join (all employees):")
print(df_left)

# ========== MERGE - RIGHT JOIN ==========
print("\n" + "="*60)
print("MERGE - RIGHT JOIN")
print("="*60)

# Right join (keeps all right rows)
df_right = pd.merge(employees, departments, on='DeptID', how='right')
print("Right Join (all departments):")
print(df_right)

# ========== MERGE - OUTER JOIN ==========
print("\n" + "="*60)
print("MERGE - OUTER JOIN (FULL OUTER)")
print("="*60)

# Outer join (keeps all rows from both)
df_outer = pd.merge(employees, departments, on='DeptID', how='outer')
print("Outer Join (all rows):")
print(df_outer)

# ========== MERGE ON MULTIPLE COLUMNS ==========
print("\n" + "="*60)
print("MERGE ON MULTIPLE COLUMNS")
print("="*60)

sales = pd.DataFrame({
    'Year': [2023, 2023, 2024, 2024],
    'Quarter': ['Q1', 'Q2', 'Q1', 'Q2'],
    'Sales': [100, 150, 120, 180]
})

targets = pd.DataFrame({
    'Year': [2023, 2023, 2024, 2024],
    'Quarter': ['Q1', 'Q2', 'Q1', 'Q2'],
    'Target': [90, 140, 110, 170]
})

print("Sales:")
print(sales)
print("\nTargets:")
print(targets)

df_multi = pd.merge(sales, targets, on=['Year', 'Quarter'])
print("\nMerged on Year and Quarter:")
print(df_multi)

# ========== MERGE WITH DIFFERENT COLUMN NAMES ==========
print("\n" + "="*60)
print("MERGE WITH DIFFERENT COLUMN NAMES")
print("="*60)

orders = pd.DataFrame({
    'OrderID': [1, 2, 3],
    'CustomerID': [101, 102, 103],
    'Amount': [500, 300, 700]
})

customers = pd.DataFrame({
    'CustID': [101, 102, 103],
    'Name': ['Alice', 'Bob', 'Charlie']
})

print("Orders:")
print(orders)
print("\nCustomers:")
print(customers)

df_diff = pd.merge(orders, customers, left_on='CustomerID', right_on='CustID')
print("\nMerged with different column names:")
print(df_diff)

# Drop duplicate column
df_diff = df_diff.drop('CustID', axis=1)
print("\nAfter dropping duplicate column:")
print(df_diff)

# ========== JOIN ON INDEX ==========
print("\n" + "="*60)
print("JOIN ON INDEX")
print("="*60)

df_a = pd.DataFrame({
    'A': [1, 2, 3]
}, index=['a', 'b', 'c'])

df_b = pd.DataFrame({
    'B': [4, 5, 6]
}, index=['a', 'b', 'd'])

print("DataFrame A:")
print(df_a)
print("\nDataFrame B:")
print(df_b)

# Join on index
df_joined = df_a.join(df_b, how='inner')
print("\nJoined on index (inner):")
print(df_joined)

df_joined_outer = df_a.join(df_b, how='outer')
print("\nJoined on index (outer):")
print(df_joined_outer)

# ========== MERGE WITH INDICATOR ==========
print("\n" + "="*60)
print("MERGE WITH INDICATOR")
print("="*60)

df_indicator = pd.merge(employees, departments, on='DeptID', how='outer', indicator=True)
print("Merge with indicator column:")
print(df_indicator)

print("\nCount by source:")
print(df_indicator['_merge'].value_counts())

# ========== COMBINING WITH UPDATE ==========
print("\n" + "="*60)
print("UPDATE VALUES FROM ANOTHER DATAFRAME")
print("="*60)

df_original = pd.DataFrame({
    'ID': [1, 2, 3],
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Score': [85, 90, None]
})

df_updates = pd.DataFrame({
    'ID': [2, 3],
    'Score': [95, 88]
})

print("Original:")
print(df_original)
print("\nUpdates:")
print(df_updates)

# Merge and update
df_updated = df_original.merge(df_updates, on='ID', how='left', suffixes=('', '_new'))
df_updated['Score'] = df_updated['Score_new'].fillna(df_updated['Score'])
df_updated = df_updated.drop('Score_new', axis=1)

print("\nAfter update:")
print(df_updated)
        """,
            language="python",
        )

        st.success(
            "✅ **Pro Tip**: Use merge() for SQL-style joins, concat() for simple stacking!"
        )

    # -------------------- Reading SQL Databases --------------------
    elif st.session_state.current_topic == "Reading SQL Databases":
        st.header("🗄️ Reading SQL Databases")

        st.markdown("""
        **Pandas** can connect to SQL databases and read/write data directly.

        ### Supported Databases:
        - **SQLite** (built-in, no server needed)
        - **MySQL**
        - **PostgreSQL**
        - **SQL Server**
        - **Oracle**

        ### Key Functions:
        - **read_sql()**: Read SQL query results
        - **read_sql_table()**: Read entire table
        - **read_sql_query()**: Execute custom query
        - **to_sql()**: Write DataFrame to database
        """)

        st.code(
            """
import pandas as pd
import sqlite3
from sqlalchemy import create_engine
import numpy as np

# ========== CREATE SAMPLE SQLITE DATABASE ==========
print("="*60)
print("CREATING SAMPLE SQLite DATABASE")
print("="*60)

# Connect to SQLite (creates file if doesn't exist)
conn = sqlite3.connect('company.db')
cursor = conn.cursor()

# Create tables
cursor.execute('''
CREATE TABLE IF NOT EXISTS employees (
    EmployeeID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Department TEXT,
    Salary REAL,
    HireDate TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS departments (
    DeptID INTEGER PRIMARY KEY,
    DeptName TEXT NOT NULL,
    Location TEXT
)
''')

# Insert sample data
employees_data = [
    (1, 'Alice Johnson', 'IT', 75000, '2020-01-15'),
    (2, 'Bob Smith', 'HR', 65000, '2019-06-20'),
    (3, 'Charlie Brown', 'IT', 80000, '2018-03-10'),
    (4, 'David Lee', 'Finance', 90000, '2021-08-05'),
    (5, 'Eve Wilson', 'HR', 70000, '2020-11-30')
]

cursor.executemany('''
INSERT OR REPLACE INTO employees (EmployeeID, Name, Department, Salary, HireDate)
VALUES (?, ?, ?, ?, ?)
''', employees_data)

departments_data = [
    (1, 'IT', 'Building A'),
    (2, 'HR', 'Building B'),
    (3, 'Finance', 'Building C'),
    (4, 'Marketing', 'Building B')
]

cursor.executemany('''
INSERT OR REPLACE INTO departments (DeptID, DeptName, Location)
VALUES (?, ?, ?)
''', departments_data)

conn.commit()
print("✓ Database created and populated successfully")

# ========== READ ENTIRE TABLE ==========
print("\n" + "="*60)
print("READ ENTIRE TABLE")
print("="*60)

# Method 1: Using read_sql_table (requires SQLAlchemy)
# Read entire employees table
df_employees = pd.read_sql('SELECT * FROM employees', conn)
print("Employees Table:")
print(df_employees)

# Read departments table
df_departments = pd.read_sql('SELECT * FROM departments', conn)
print("\nDepartments Table:")
print(df_departments)

# ========== CUSTOM SQL QUERIES ==========
print("\n" + "="*60)
print("CUSTOM SQL QUERIES")
print("="*60)

# Simple SELECT with WHERE
query1 = "SELECT * FROM employees WHERE Salary > 70000"
df_high_salary = pd.read_sql(query1, conn)
print("Employees with Salary > 70000:")
print(df_high_salary)

# SELECT specific columns
query2 = "SELECT Name, Department, Salary FROM employees ORDER BY Salary DESC"
df_sorted = pd.read_sql(query2, conn)
print("\nEmployees sorted by salary (descending):")
print(df_sorted)

# Aggregate queries
query3 = '''
SELECT Department,
        COUNT(*) as EmployeeCount,
        AVG(Salary) as AvgSalary,
        MAX(Salary) as MaxSalary
FROM employees
GROUP BY Department
'''
df_dept_stats = pd.read_sql(query3, conn)
print("\nDepartment Statistics:")
print(df_dept_stats)

# JOIN query
query4 = '''
SELECT e.Name, e.Salary, e.Department, d.Location
FROM employees e
LEFT JOIN departments d ON e.Department = d.DeptName
'''
df_joined = pd.read_sql(query4, conn)
print("\nEmployees with Department Locations (JOIN):")
print(df_joined)

# ========== PARAMETERIZED QUERIES (Safe from SQL Injection) ==========
print("\n" + "="*60)
print("PARAMETERIZED QUERIES (Best Practice)")
print("="*60)

# Using parameters
min_salary = 70000
query_params = "SELECT * FROM employees WHERE Salary > ?"
df_params = pd.read_sql(query_params, conn, params=(min_salary,))
print(f"Employees with Salary > {min_salary}:")
print(df_params)

# Multiple parameters
dept = 'IT'
min_sal = 70000
query_multi = "SELECT * FROM employees WHERE Department = ? AND Salary > ?"
df_multi_params = pd.read_sql(query_multi, conn, params=(dept, min_sal))
print(f"\n{dept} employees with Salary > {min_sal}:")
print(df_multi_params)

# ========== WRITE DATAFRAME TO SQL ==========
print("\n" + "="*60)
print("WRITE DATAFRAME TO SQL")
print("="*60)

# Create new DataFrame
new_employees = pd.DataFrame({
    'EmployeeID': [6, 7, 8],
    'Name': ['Frank Miller', 'Grace Lee', 'Henry Chen'],
    'Department': ['IT', 'Marketing', 'Finance'],
    'Salary': [82000, 68000, 95000],
    'HireDate': ['2022-02-14', '2023-01-10', '2021-09-18']
})

print("New employees to add:")
print(new_employees)

# Write to database
new_employees.to_sql('employees', conn, if_exists='append', index=False)
print("\n✓ New employees added to database")

# Verify
df_updated = pd.read_sql('SELECT * FROM employees', conn)
print(f"\nTotal employees now: {len(df_updated)}")
print(df_updated)

# ========== UPDATE AND DELETE ==========
print("\n" + "="*60)
print("UPDATE AND DELETE OPERATIONS")
print("="*60)

# Update using SQL
cursor.execute("UPDATE employees SET Salary = 85000 WHERE EmployeeID = 1")
conn.commit()
print("✓ Updated salary for EmployeeID 1")

# Verify update
df_check = pd.read_sql("SELECT * FROM employees WHERE EmployeeID = 1", conn)
print(df_check)

# Delete using SQL
cursor.execute("DELETE FROM employees WHERE EmployeeID = 8")
conn.commit()
print("\n✓ Deleted employee with ID 8")

# ========== USING SQLAlchemy ENGINE ==========
print("\n" + "="*60)
print("USING SQLAlchemy ENGINE (Recommended)")
print("="*60)

# Create engine
engine = create_engine('sqlite:///company.db')

# Read with engine
df_engine = pd.read_sql('SELECT * FROM employees', engine)
print("Read using SQLAlchemy engine:")
print(df_engine.head())

# Write with engine
df_new_dept = pd.DataFrame({
    'DeptID': [5],
    'DeptName': ['Sales'],
    'Location': ['Building D']
})
df_new_dept.to_sql('departments', engine, if_exists='append', index=False)
print("\n✓ Added new department using engine")

# ========== CHUNKED READING (For Large Tables) ==========
print("\n" + "="*60)
print("CHUNKED READING (For Large Datasets)")
print("="*60)

# Read in chunks
chunk_size = 3
chunks = pd.read_sql('SELECT * FROM employees', conn, chunksize=chunk_size)

print(f"Reading in chunks of {chunk_size}:")
for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}:")
    print(chunk)

# ========== HANDLING DATES ==========
print("\n" + "="*60)
print("HANDLING DATES")
print("="*60)

# Read with date parsing
df_dates = pd.read_sql('SELECT * FROM employees', conn, parse_dates=['HireDate'])
print("Data types after parsing dates:")
print(df_dates.dtypes)
print("\nEmployees with HireDate as datetime:")
print(df_dates[['Name', 'HireDate']])

# Query with date filtering
recent_date = '2020-01-01'
query_date = f"SELECT * FROM employees WHERE HireDate >= '{recent_date}'"
df_recent = pd.read_sql(query_date, conn, parse_dates=['HireDate'])
print(f"\nEmployees hired after {recent_date}:")
print(df_recent[['Name', 'HireDate']])

# ========== REPLACE ENTIRE TABLE ==========
print("\n" + "="*60)
print("REPLACE ENTIRE TABLE")
print("="*60)

# Create new data
df_replace = pd.DataFrame({
    'DeptID': [1, 2, 3],
    'DeptName': ['Technology', 'People Ops', 'Accounting'],
    'Location': ['Floor 1', 'Floor 2', 'Floor 3']
})

# Replace existing table
df_replace.to_sql('departments', conn, if_exists='replace', index=False)
print("✓ Replaced entire departments table")

# Verify
df_verify = pd.read_sql('SELECT * FROM departments', conn)
print("\nUpdated departments table:")
print(df_verify)

# ========== CONNECTION WITH OTHER DATABASES ==========
print("\n" + "="*60)
print("CONNECTION EXAMPLES FOR OTHER DATABASES")
print("="*60)

print('''
# MySQL Connection:
from sqlalchemy import create_engine
engine = create_engine('mysql+pymysql://user:password@localhost/database')
df = pd.read_sql('SELECT * FROM table', engine)

# PostgreSQL Connection:
engine = create_engine('postgresql://user:password@localhost/database')
df = pd.read_sql('SELECT * FROM table', engine)

# SQL Server Connection:
engine = create_engine('mssql+pyodbc://user:password@server/database?driver=ODBC+Driver+17+for+SQL+Server')
df = pd.read_sql('SELECT * FROM table', engine)

# Oracle Connection:
engine = create_engine('oracle+cx_oracle://user:password@localhost:1521/database')
df = pd.read_sql('SELECT * FROM table', engine)
''')

# ========== BEST PRACTICES ==========
print("\n" + "="*60)
print("BEST PRACTICES")
print("="*60)

print('''
1. Use parameterized queries to prevent SQL injection
2. Use SQLAlchemy engine for better compatibility
3. Close connections when done
4. Use chunksize for large datasets
5. Parse dates explicitly with parse_dates parameter
6. Use if_exists parameter carefully:
    - 'fail': Raise error if table exists (default)
    - 'replace': Drop and recreate table
    - 'append': Add data to existing table
''')

# Clean up
conn.close()
print("\n✓ Database connection closed")
        """,
            language="python",
        )

        st.success(
            "✅ **Pro Tip**: Use SQLAlchemy for better database compatibility and connection pooling!"
        )
        st.warning(
            "⚠️ **Security**: Always use parameterized queries to prevent SQL injection attacks!"
        )


# =============== Section placeholders for future content ====================
elif st.session_state.current_section in [
    # "Machine Learning with Python",
    # "Data Analysis with Python",
    "Data Visualization with Python",
]:
    # ==================== SECTION 4: DATA VISUALIZATION WITH PYTHON ====================
    st.title("📊 Data Visualization with Python")

    # -------------------- Introduction to Data Visualization --------------------
    if st.session_state.current_topic == "Introduction to Data Visualization":
        st.header("📊 Introduction to Data Visualization")

        st.markdown("""
        **Data Visualization** is the graphical representation of information and data.
        Using visual elements like charts, graphs, and maps, it provides an accessible
        way to see and understand trends, outliers, and patterns in data.

        ### Why Visualize Data?
        - 🧠 **Human Brain**: Processes visual information 60,000x faster than text
        - 🔍 **Pattern Recognition**: Easily spot trends, correlations, and outliers
        - 📢 **Communication**: Convey complex insights quickly
        - 🎯 **Decision Making**: Support data-driven decisions

        ### Python Visualization Libraries:
        """)

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Basic Libraries")
            st.markdown("""
            - **Matplotlib**: Foundation, highly customizable
            - **Pandas**: Built-in plotting (uses Matplotlib)
            - **Seaborn**: Statistical visualization, beautiful defaults
            """)

        with col2:
            st.subheader("Advanced Libraries")
            st.markdown("""
            - **Plotly**: Interactive web-based visualizations
            - **Folium**: Interactive maps
            - **Dash**: Web applications for data visualization
            - **Streamlit**: Rapid data apps
            """)

        st.image(
            "https://media.licdn.com/dms/image/v2/D4D12AQEKKYj8i7FSTQ/article-cover_image-shrink_720_1280/article-cover_image-shrink_720_1280/0/1681803293856?e=2147483647&v=beta&t=YkbdKE6v4NApUzOq-IDD528r4dCmb5eblpK9ifaeGHo",
            caption="What are you trying to show 👀",
        )

        st.markdown("""
        ### Types of Visualizations:

        1. **Comparison**: Bar charts, grouped bars, radar charts
        2. **Distribution**: Histograms, box plots, violin plots, density plots
        3. **Relationship**: Scatter plots, line charts, bubble charts
        4. **Composition**: Pie charts, stacked bars, area charts, treemaps
        5. **Geospatial**: Maps, choropleth, heatmaps
        6. **Time Series**: Line charts, area charts, candlestick charts
        """)

        st.code(
            """
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Quick example: Multiple visualization types
np.random.seed(42)
data = pd.DataFrame({
    'Category': ['A', 'B', 'C', 'D', 'E'],
    'Values': [23, 45, 56, 78, 32],
    'Values2': [20, 35, 30, 65, 40]
})

# Create figure with subplots
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# Bar chart
axes[0, 0].bar(data['Category'], data['Values'], color='skyblue')
axes[0, 0].set_title('Bar Chart')
axes[0, 0].set_ylabel('Values')

# Line chart
axes[0, 1].plot(data['Category'], data['Values'], marker='o', color='coral')
axes[0, 1].set_title('Line Chart')
axes[0, 1].set_ylabel('Values')

# Scatter plot
axes[1, 0].scatter(data['Values'], data['Values2'], s=100, color='green', alpha=0.6)
axes[1, 0].set_title('Scatter Plot')
axes[1, 0].set_xlabel('Values')
axes[1, 0].set_ylabel('Values2')

# Pie chart
axes[1, 1].pie(data['Values'], labels=data['Category'], autopct='%1.1f%%')
axes[1, 1].set_title('Pie Chart')

plt.tight_layout()
plt.show()
        """,
            language="python",
        )

        st.success(
            "✅ **Key Principle**: Choose the right chart type for your data and message!"
        )

    # -------------------- Visualization with Pandas --------------------
    elif st.session_state.current_topic == "Visualization with Pandas":
        st.header("🐼 Visualization with Pandas")

        st.markdown("""
        **Pandas** has built-in plotting capabilities that use Matplotlib under the hood.
        It's quick and convenient for exploratory data analysis.

        ### Pandas Plot Types:
        - **line**: Line plot (**default**)
        - **bar**: Vertical bar chart
        - **barh**: Horizontal bar chart
        - **hist**: Histogram
        - **box**: Box plot
        - **kde**: Kernel Density Estimation
        - **area**: Area plot
        - **pie**: Pie chart
        - **scatter**: Scatter plot
        - **hexbin**: Hexagonal bin plot
        """)

        st.code(
            """
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Create sample dataset
np.random.seed(42)
dates = pd.date_range('2024-01-01', periods=100, freq='D')
df = pd.DataFrame({
    'Date': dates,
    'Sales': np.random.randint(100, 500, 100) + np.arange(100) * 2,
    'Expenses': np.random.randint(50, 300, 100) + np.arange(100) * 1.5,
    'Profit': np.random.randint(20, 200, 100),
    'Category': np.random.choice(['A', 'B', 'C'], 100)
})

print("Sample Data:")
print(df.head())

# ========== LINE PLOT ==========
print("\n" + "="*60)
print("LINE PLOT")
print("="*60)

# Basic line plot
df.plot(x='Date', y='Sales', figsize=(10, 5), title='Daily Sales',
        color='blue', linewidth=2)
plt.ylabel('Sales ($)')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# Multiple lines
df.plot(x='Date', y=['Sales', 'Expenses', 'Profit'],
        figsize=(12, 6), title='Financial Overview',
        style=['-', '--', '-.'])
plt.ylabel('Amount ($)')
plt.legend(loc='upper left')
plt.grid(True, alpha=0.3)
plt.show()

# ========== BAR CHART ==========
print("\n" + "="*60)
print("BAR CHART")
print("="*60)

# Vertical bar chart
category_sales = df.groupby('Category')['Sales'].sum()
category_sales.plot(kind='bar', figsize=(8, 6), color=['#FF6B6B', '#4ECDC4', '#45B7D1'],
                    title='Total Sales by Category', rot=0)
plt.ylabel('Total Sales ($)')
plt.xlabel('Category')
plt.tight_layout()
plt.show()

# Horizontal bar chart
category_sales.plot(kind='barh', figsize=(8, 6), color='coral',
                    title='Total Sales by Category (Horizontal)')
plt.xlabel('Total Sales ($)')
plt.tight_layout()
plt.show()

# Grouped bar chart
df_grouped = df.groupby('Category')[['Sales', 'Expenses']].mean()
df_grouped.plot(kind='bar', figsize=(10, 6), rot=0,
                title='Average Sales and Expenses by Category')
plt.ylabel('Amount ($)')
plt.legend(title='Metric')
plt.tight_layout()
plt.show()

# ========== HISTOGRAM ==========
print("\n" + "="*60)
print("HISTOGRAM")
print("="*60)

# Single histogram
df['Sales'].plot(kind='hist', bins=20, figsize=(10, 6),
                    color='skyblue', edgecolor='black',
                    title='Distribution of Sales')
plt.xlabel('Sales ($)')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

# Multiple histograms
df[['Sales', 'Expenses', 'Profit']].plot(kind='hist', bins=15,
                                            alpha=0.6, figsize=(12, 6),
                                            title='Distribution of Financial Metrics')
plt.xlabel('Amount ($)')
plt.ylabel('Frequency')
plt.legend(loc='upper right')
plt.tight_layout()
plt.show()

# ========== BOX PLOT ==========
print("\n" + "="*60)
print("BOX PLOT")
print("="*60)

# Single box plot
df[['Sales', 'Expenses', 'Profit']].plot(kind='box', figsize=(10, 6),
                                            title='Box Plot of Financial Metrics')
plt.ylabel('Amount ($)')
plt.tight_layout()
plt.show()

# Box plot by category
df.boxplot(column='Sales', by='Category', figsize=(10, 6))
plt.suptitle('Sales Distribution by Category')
plt.title('')
plt.ylabel('Sales ($)')
plt.tight_layout()
plt.show()

# ========== SCATTER PLOT ==========
print("\n" + "="*60)
print("SCATTER PLOT")
print("="*60)

# Basic scatter
df.plot(kind='scatter', x='Sales', y='Profit', figsize=(10, 6),
        alpha=0.5, s=50, color='green',
        title='Sales vs Profit Relationship')
plt.tight_layout()
plt.show()

# Scatter with color mapping
df.plot(kind='scatter', x='Sales', y='Profit', c='Expenses',
        colormap='viridis', figsize=(10, 6), s=80, alpha=0.7,
        title='Sales vs Profit (colored by Expenses)')
plt.colorbar(label='Expenses ($)')
plt.tight_layout()
plt.show()

# ========== AREA PLOT ==========
print("\n" + "="*60)
print("AREA PLOT")
print("="*60)

# Stacked area plot
df_area = df.groupby('Date')[['Sales', 'Expenses', 'Profit']].sum()
df_area.plot(kind='area', figsize=(12, 6), alpha=0.7,
                title='Cumulative Financial Metrics Over Time')
plt.ylabel('Amount ($)')
plt.legend(loc='upper left')
plt.tight_layout()
plt.show()

# ========== PIE CHART ==========
print("\n" + "="*60)
print("PIE CHART")
print("="*60)

# Simple pie chart
category_totals = df.groupby('Category')['Sales'].sum()
category_totals.plot(kind='pie', figsize=(8, 8), autopct='%1.1f%%',
                        colors=['#FF6B6B', '#4ECDC4', '#45B7D1'],
                        title='Sales Distribution by Category')
plt.ylabel('')  # Remove y-label for pie chart
plt.tight_layout()
plt.show()

# ========== DENSITY PLOT (KDE) ==========
print("\n" + "="*60)
print("DENSITY PLOT (KDE)")
print("="*60)

# Kernel Density Estimation
df['Sales'].plot(kind='kde', figsize=(10, 6), linewidth=2,
                    title='Sales Density Distribution')
plt.xlabel('Sales ($)')
plt.ylabel('Density')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# Multiple KDE plots
df[['Sales', 'Expenses', 'Profit']].plot(kind='kde', figsize=(12, 6),
                                            title='Density Comparison')
plt.xlabel('Amount ($)')
plt.ylabel('Density')
plt.legend(loc='upper right')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# ========== HEXBIN PLOT ==========
print("\n" + "="*60)
print("HEXBIN PLOT")
print("="*60)

# Hexagonal binning (good for large datasets)
df.plot(kind='hexbin', x='Sales', y='Profit', gridsize=20,
        figsize=(10, 6), cmap='YlOrRd',
        title='Sales vs Profit Density (Hexbin)')
plt.tight_layout()
plt.show()

# ========== CUSTOMIZATION ==========
print("\n" + "="*60)
print("CUSTOMIZATION OPTIONS")
print("="*60)

# Highly customized plot
ax = df.plot(x='Date', y='Sales', figsize=(14, 7),
                color='#2E86AB', linewidth=2.5,
                title='Sales Trend Analysis',
                fontsize=12, grid=True)

# Customize title
ax.set_title('Sales Trend Analysis', fontsize=16, fontweight='bold', pad=20)

# Customize axes
ax.set_xlabel('Date', fontsize=12, fontweight='bold')
ax.set_ylabel('Sales ($)', fontsize=12, fontweight='bold')

# Add horizontal line (mean)
mean_sales = df['Sales'].mean()
ax.axhline(y=mean_sales, color='red', linestyle='--',
            linewidth=2, label=f'Mean: ${mean_sales:.0f}')

# Customize grid
ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)

# Customize legend
ax.legend(loc='upper left', fontsize=10, framealpha=0.9)

# Add background color
ax.set_facecolor('#F5F5F5')

plt.tight_layout()
plt.show()

# ========== SUBPLOTS WITH PANDAS ==========
print("\n" + "="*60)
print("SUBPLOTS")
print("="*60)

# Create subplots
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Plot 1: Line
df.plot(x='Date', y='Sales', ax=axes[0, 0], color='blue', legend=False)
axes[0, 0].set_title('Sales Trend', fontweight='bold')
axes[0, 0].set_ylabel('Sales ($)')

# Plot 2: Bar
category_sales.plot(kind='bar', ax=axes[0, 1], color='coral', rot=0)
axes[0, 1].set_title('Sales by Category', fontweight='bold')
axes[0, 1].set_ylabel('Total Sales ($)')

# Plot 3: Histogram
df['Sales'].plot(kind='hist', ax=axes[1, 0], bins=20,
                    color='green', edgecolor='black')
axes[1, 0].set_title('Sales Distribution', fontweight='bold')
axes[1, 0].set_xlabel('Sales ($)')

# Plot 4: Box
df[['Sales', 'Expenses', 'Profit']].plot(kind='box', ax=axes[1, 1])
axes[1, 1].set_title('Financial Metrics Summary', fontweight='bold')
axes[1, 1].set_ylabel('Amount ($)')

plt.tight_layout()
plt.show()

# ========== STYLE OPTIONS ==========
print("\n" + "="*60)
print("AVAILABLE PLOT STYLES")
print("="*60)

print("Available matplotlib styles:")
print(plt.style.available)

# Use a style
plt.style.use('seaborn-v0_8-darkgrid')
df.plot(x='Date', y='Sales', figsize=(10, 6), title='Sales with Seaborn Style')
plt.tight_layout()
plt.show()
        """,
            language="python",
        )

        st.info(
            "💡 **Quick Tip**: Use `df.plot()` for rapid exploration, customize with Matplotlib for presentations!"
        )

    # -------------------- Basic Matplotlib --------------------
    elif st.session_state.current_topic == "Basic Visualization with Matplotlib":
        st.header("📈 Basic Visualization with Matplotlib")

        st.markdown("""
        **Matplotlib** is the foundational plotting library in Python. It provides fine-grained
        control over every aspect of your visualizations.

        ### Key Components:
        - **Figure**: The entire window/canvas
        - **Axes**: The plot area (can have multiple)
        - **Axis**: X and Y axes
        - **Artist**: Everything visible (lines, text, etc.)

        ### Basic Plot Types:
        - Line plots, Scatter plots, Bar charts
        - Histograms, Pie charts, Box plots
        """)

        st.image(
            "https://matplotlib.org/stable/_images/anatomy.png",
            caption="Matplotlib Anatomy",
            width=600,
        )

        st.code(
            """
import matplotlib.pyplot as plt
import numpy as np

# ========== BASIC LINE PLOT ==========
print("="*60)
print("BASIC LINE PLOT")
print("="*60)

# Simple line plot
x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.figure(figsize=(10, 6))
plt.plot(x, y)
plt.title('Sine Wave')
plt.xlabel('X axis')
plt.ylabel('Y axis')
plt.grid(True, alpha=0.3)
plt.show()

# Multiple lines
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.sin(x) + np.cos(x)

plt.figure(figsize=(12, 6))
plt.plot(x, y1, label='sin(x)', color='blue', linewidth=2)
plt.plot(x, y2, label='cos(x)', color='red', linestyle='--', linewidth=2)
plt.plot(x, y3, label='sin(x) + cos(x)', color='green', linestyle='-.', linewidth=2)
plt.title('Trigonometric Functions', fontsize=16, fontweight='bold')
plt.xlabel('X', fontsize=12)
plt.ylabel('Y', fontsize=12)
plt.legend(loc='upper right', fontsize=10)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# ========== SCATTER PLOT ==========
print("\n" + "="*60)
print("SCATTER PLOT")
print("="*60)

# Basic scatter
np.random.seed(42)
x = np.random.randn(100)
y = 2 * x + np.random.randn(100) * 0.5

plt.figure(figsize=(10, 6))
plt.scatter(x, y, alpha=0.6, s=50, color='coral')
plt.title('Scatter Plot Example')
plt.xlabel('X values')
plt.ylabel('Y values')
plt.grid(True, alpha=0.3)
plt.show()

# Colored scatter with sizes
x = np.random.rand(50) * 100
y = np.random.rand(50) * 100
colors = np.random.rand(50)
sizes = np.random.rand(50) * 500

plt.figure(figsize=(10, 6))
scatter = plt.scatter(x, y, c=colors, s=sizes, alpha=0.6, cmap='viridis', edgecolors='black')
plt.colorbar(scatter, label='Color Value')
plt.title('Bubble Chart', fontsize=16, fontweight='bold')
plt.xlabel('X axis')
plt.ylabel('Y axis')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# ========== BAR CHART ==========
print("\n" + "="*60)
print("BAR CHART")
print("="*60)

# Vertical bar chart
categories = ['Category A', 'Category B', 'Category C', 'Category D', 'Category E']
values = [23, 45, 56, 78, 32]

plt.figure(figsize=(10, 6))
bars = plt.bar(categories, values, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8'])
plt.title('Bar Chart Example', fontsize=16, fontweight='bold')
plt.xlabel('Categories')
plt.ylabel('Values')
plt.ylim(0, max(values) * 1.2)

# Add value labels on bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.0f}',
                ha='center', va='bottom', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.show()

# Horizontal bar chart
plt.figure(figsize=(10, 6))
plt.barh(categories, values, color='skyblue', edgecolor='navy')
plt.title('Horizontal Bar Chart', fontsize=16, fontweight='bold')
plt.xlabel('Values')
plt.ylabel('Categories')
plt.tight_layout()
plt.show()

# Grouped bar chart
x = np.arange(len(categories))
values1 = [23, 45, 56, 78, 32]
values2 = [20, 35, 48, 65, 40]
width = 0.35

plt.figure(figsize=(12, 6))
plt.bar(x - width/2, values1, width, label='Group 1', color='coral')
plt.bar(x + width/2, values2, width, label='Group 2', color='lightblue')
plt.title('Grouped Bar Chart', fontsize=16, fontweight='bold')
plt.xlabel('Categories')
plt.ylabel('Values')
plt.xticks(x, categories)
plt.legend()
plt.tight_layout()
plt.show()

# ========== HISTOGRAM ==========
print("\n" + "="*60)
print("HISTOGRAM")
print("="*60)

# Simple histogram
data = np.random.randn(1000)

plt.figure(figsize=(10, 6))
plt.hist(data, bins=30, color='green', alpha=0.7, edgecolor='black')
plt.title('Histogram of Normal Distribution', fontsize=16, fontweight='bold')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.show()

# Multiple histograms
data1 = np.random.randn(1000)
data2 = np.random.randn(1000) + 2

plt.figure(figsize=(10, 6))
plt.hist(data1, bins=30, alpha=0.5, label='Distribution 1', color='blue')
plt.hist(data2, bins=30, alpha=0.5, label='Distribution 2', color='red')
plt.title('Overlapping Histograms', fontsize=16, fontweight='bold')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.legend()
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.show()

# ========== PIE CHART ==========
print("\n" + "="*60)
print("PIE CHART")
print("="*60)

# Basic pie chart
sizes = [30, 25, 20, 15, 10]
labels = ['A', 'B', 'C', 'D', 'E']
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']
explode = (0.1, 0, 0, 0, 0)  # Explode first slice

plt.figure(figsize=(10, 8))
plt.pie(sizes, explode=explode, labels=labels, colors=colors,
        autopct='%1.1f%%', shadow=True, startangle=90)
plt.title('Pie Chart Example', fontsize=16, fontweight='bold')
plt.axis('equal')  # Equal aspect ratio ensures circular pie
plt.tight_layout()
plt.show()

# Donut chart
plt.figure(figsize=(10, 8))
plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%',
        startangle=90, pctdistance=0.85)
# Draw circle in center for donut
centre_circle = plt.Circle((0, 0), 0.70, fc='white')
fig = plt.gcf()
fig.gca().add_artist(centre_circle)
plt.title('Donut Chart', fontsize=16, fontweight='bold')
plt.axis('equal')
plt.tight_layout()
plt.show()

# ========== SUBPLOTS ==========
print("\n" + "="*60)
print("SUBPLOTS")
print("="*60)

# Create 2x2 grid of subplots
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Subplot 1: Line plot
x = np.linspace(0, 10, 100)
axes[0, 0].plot(x, np.sin(x), 'b-', linewidth=2)
axes[0, 0].set_title('Sine Wave', fontweight='bold')
axes[0, 0].set_xlabel('X')
axes[0, 0].set_ylabel('sin(X)')
axes[0, 0].grid(True, alpha=0.3)

# Subplot 2: Scatter
x = np.random.randn(50)
y = np.random.randn(50)
axes[0, 1].scatter(x, y, alpha=0.6, color='red')
axes[0, 1].set_title('Scatter Plot', fontweight='bold')
axes[0, 1].set_xlabel('X')
axes[0, 1].set_ylabel('Y')
axes[0, 1].grid(True, alpha=0.3)

# Subplot 3: Bar
categories = ['A', 'B', 'C', 'D']
values = [23, 45, 56, 78]
axes[1, 0].bar(categories, values, color='green')
axes[1, 0].set_title('Bar Chart', fontweight='bold')
axes[1, 0].set_ylabel('Values')

# Subplot 4: Histogram
data = np.random.randn(1000)
axes[1, 1].hist(data, bins=30, color='purple', alpha=0.7, edgecolor='black')
axes[1, 1].set_title('Histogram', fontweight='bold')
axes[1, 1].set_xlabel('Value')
axes[1, 1].set_ylabel('Frequency')

plt.tight_layout()
plt.show()

# ========== CUSTOMIZATION ==========
print("\n" + "="*60)
print("ADVANCED CUSTOMIZATION")
print("="*60)

# Highly customized plot
fig, ax = plt.subplots(figsize=(12, 7))

x = np.linspace(0, 10, 100)
y = np.sin(x)

# Main plot
ax.plot(x, y, color='#2E86AB', linewidth=3, label='sin(x)')

# Fill area under curve
ax.fill_between(x, y, alpha=0.3, color='#A23B72')

# Add horizontal and vertical lines
ax.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
ax.axvline(x=5, color='red', linestyle='--', linewidth=2, label='x=5')

# Customize spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_linewidth(2)
ax.spines['bottom'].set_linewidth(2)

# Titles and labels
ax.set_title('Highly Customized Plot', fontsize=18, fontweight='bold', pad=20)
ax.set_xlabel('X axis', fontsize=14, fontweight='bold')
ax.set_ylabel('Y axis', fontsize=14, fontweight='bold')

# Grid
ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)

# Legend
ax.legend(loc='upper right', fontsize=12, framealpha=0.9)

# Background color
ax.set_facecolor('#F5F5F5')

# Annotations
ax.annotate('Peak', xy=(np.pi/2, 1), xytext=(np.pi/2 + 1, 1.3),
            arrowprops=dict(arrowstyle='->', color='red', lw=2),
            fontsize=12, fontweight='bold', color='red')

plt.tight_layout()
plt.show()

# ========== SAVING FIGURES ==========
print("\n" + "="*60)
print("SAVING FIGURES")
print("="*60)

plt.figure(figsize=(10, 6))
plt.plot(x, np.sin(x))
plt.title('Save Example')
plt.savefig('my_plot.png', dpi=300, bbox_inches='tight')
plt.savefig('my_plot.pdf', bbox_inches='tight')  # Vector format
print("✓ Figures saved as PNG and PDF")
plt.show()
        """,
            language="python",
        )

        st.success(
            "✅ **Pro Tip**: Use `plt.style.use('style_name')` to change the overall look quickly!"
        )

    # -------------------- Advanced Matplotlib --------------------
    elif st.session_state.current_topic == "Advanced Visualization with Matplotlib":
        st.header("🎨 Advanced Visualization with Matplotlib")

        st.markdown("""
        **Advanced Matplotlib** techniques for creating publication-quality visualizations.

        ### Advanced Features:
        - Multiple axes and complex layouts
        - Contour and 3D plots
        - Animations
        - Custom colormaps
        - Twin axes
        - Inset plots
        """)

        st.code(
            """
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm

# ========== TWIN AXES (Two Y-axes) ==========
print("="*60)
print("TWIN AXES")
print("="*60)

# Create data
x = np.arange(0, 10, 0.1)
y1 = np.sin(x)
y2 = np.exp(x/5)

fig, ax1 = plt.subplots(figsize=(12, 6))

# First axis
color = 'tab:blue'
ax1.set_xlabel('X axis', fontsize=12)
ax1.set_ylabel('sin(x)', color=color, fontsize=12)
ax1.plot(x, y1, color=color, linewidth=2, label='sin(x)')
ax1.tick_params(axis='y', labelcolor=color)
ax1.grid(True, alpha=0.3)

# Second axis
ax2 = ax1.twinx()
color = 'tab:red'
ax2.set_ylabel('exp(x/5)', color=color, fontsize=12)
ax2.plot(x, y2, color=color, linewidth=2, linestyle='--', label='exp(x/5)')
ax2.tick_params(axis='y', labelcolor=color)

plt.title('Twin Axes Example', fontsize=16, fontweight='bold')
fig.tight_layout()
plt.show()

# ========== COMPLEX LAYOUTS WITH GRIDSPEC ==========
print("\n" + "="*60)
print("COMPLEX LAYOUTS WITH GRIDSPEC")
print("="*60)

import matplotlib.gridspec as gridspec

fig = plt.figure(figsize=(14, 10))
gs = gridspec.GridSpec(3, 3, figure=fig)

# Large plot spanning 2x2
ax1 = fig.add_subplot(gs[0:2, 0:2])
x = np.linspace(0, 10, 100)
ax1.plot(x, np.sin(x), 'b-', linewidth=2)
ax1.set_title('Main Plot (2x2)', fontweight='bold')
ax1.grid(True, alpha=0.3)

# Top right
ax2 = fig.add_subplot(gs[0, 2])
ax2.bar(['A', 'B', 'C'], [23, 45, 32], color='coral')
ax2.set_title('Bar Chart', fontsize=10, fontweight='bold')

# Middle right
ax3 = fig.add_subplot(gs[1, 2])
data = np.random.randn(100)
ax3.hist(data, bins=20, color='green', alpha=0.7)
ax3.set_title('Histogram', fontsize=10, fontweight='bold')

# Bottom spanning all columns
ax4 = fig.add_subplot(gs[2, :])
x = np.linspace(0, 10, 100)
ax4.plot(x, np.cos(x), 'r-', linewidth=2)
ax4.fill_between(x, np.cos(x), alpha=0.3, color='red')
ax4.set_title('Bottom Plot (spanning)', fontweight='bold')
ax4.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# ========== CONTOUR PLOTS ==========
print("\n" + "="*60)
print("CONTOUR PLOTS")
print("="*60)

# Create data
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x, y)
Z = np.sin(np.sqrt(X**2 + Y**2))

# Filled contour
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Filled contour
contour_filled = ax1.contourf(X, Y, Z, levels=20, cmap='viridis')
ax1.set_title('Filled Contour Plot', fontweight='bold')
ax1.set_xlabel('X')
ax1.set_ylabel('Y')
fig.colorbar(contour_filled, ax=ax1)

# Line contour with labels
contour_lines = ax2.contour(X, Y, Z, levels=10, colors='black', linewidths=1)
ax2.clabel(contour_lines, inline=True, fontsize=8)
ax2.set_title('Contour Lines with Labels', fontweight='bold')
ax2.set_xlabel('X')
ax2.set_ylabel('Y')

plt.tight_layout()
plt.show()

# ========== HEATMAP ==========
print("\n" + "="*60)
print("HEATMAP")
print("="*60)

# Create correlation-like data
np.random.seed(42)
data = np.random.rand(10, 10)

fig, ax = plt.subplots(figsize=(10, 8))
im = ax.imshow(data, cmap='coolwarm', aspect='auto')

# Add colorbar
cbar = plt.colorbar(im, ax=ax)
cbar.set_label('Value', rotation=270, labelpad=20)

# Labels
ax.set_xticks(np.arange(10))
ax.set_yticks(np.arange(10))
ax.set_xticklabels([f'Feature {i}' for i in range(10)], rotation=45, ha='right')
ax.set_yticklabels([f'Sample {i}' for i in range(10)])

# Add text annotations
for i in range(10):
    for j in range(10):
        text = ax.text(j, i, f'{data[i, j]:.2f}',
                        ha="center", va="center", color="black", fontsize=8)

ax.set_title('Heatmap with Annotations', fontsize=16, fontweight='bold', pad=20)
plt.tight_layout()
plt.show()

# ========== 3D SURFACE PLOT ==========
print("\n" + "="*60)
print("3D SURFACE PLOT")
print("="*60)

fig = plt.figure(figsize=(12, 8))
ax = fig.add_subplot(111, projection='3d')

# Create data
x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)
X, Y = np.meshgrid(x, y)
Z = np.sin(np.sqrt(X**2 + Y**2))

# Surface plot
surf = ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.9,
                        edgecolor='none', antialiased=True)

# Customize
ax.set_xlabel('X axis', fontsize=10)
ax.set_ylabel('Y axis', fontsize=10)
ax.set_zlabel('Z axis', fontsize=10)
ax.set_title('3D Surface Plot', fontsize=16, fontweight='bold', pad=20)

# Add colorbar
fig.colorbar(surf, ax=ax, shrink=0.5, aspect=5)

# Set viewing angle
ax.view_init(elev=30, azim=45)

plt.tight_layout()
plt.show()

# ========== 3D SCATTER ==========
print("\n" + "="*60)
print("3D SCATTER")
print("="*60)

fig = plt.figure(figsize=(12, 8))
ax = fig.add_subplot(111, projection='3d')

# Generate data
np.random.seed(42)
n = 200
x = np.random.randn(n)
y = np.random.randn(n)
z = np.random.randn(n)
colors = np.random.rand(n)

# 3D Scatter
scatter = ax.scatter(x, y, z, c=colors, cmap='viridis', s=50, alpha=0.6)

ax.set_xlabel('X', fontsize=10)
ax.set_ylabel('Y', fontsize=10)
ax.set_zlabel('Z', fontsize=10)
ax.set_title('3D Scatter Plot', fontsize=16, fontweight='bold', pad=20)

fig.colorbar(scatter, ax=ax, shrink=0.5, aspect=5)
plt.tight_layout()
plt.show()

# ========== INSET PLOTS ==========
print("\n" + "="*60)
print("INSET PLOTS")
print("="*60)

fig, ax = plt.subplots(figsize=(10, 6))

# Main plot
x = np.linspace(0, 10, 100)
y = np.sin(x)
ax.plot(x, y, 'b-', linewidth=2)
ax.set_title('Main Plot with Inset', fontsize=16, fontweight='bold')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.grid(True, alpha=0.3)

# Create inset
from mpl_toolkits.axes_grid1.inset_locator import inset_axes
axins = inset_axes(ax, width="40%", height="40%", loc='upper right')

# Plot in inset (zoomed region)
x2 = np.linspace(1, 2, 50)
y2 = np.sin(x2)
axins.plot(x2, y2, 'r-', linewidth=2)
axins.grid(True, alpha=0.3)
axins.set_title('Zoomed View', fontsize=8)

plt.tight_layout()
plt.show()

# ========== POLAR PLOT ==========
print("\n" + "="*60)
print("POLAR PLOT")
print("="*60)

fig = plt.figure(figsize=(10, 10))
ax = fig.add_subplot(111, projection='polar')

# Create data
theta = np.linspace(0, 2*np.pi, 100)
r = 1 + np.sin(5*theta)

# Polar plot
ax.plot(theta, r, linewidth=2, color='blue')
ax.fill(theta, r, alpha=0.3, color='cyan')
ax.set_title('Polar Plot (Rose Curve)', fontsize=16, fontweight='bold', pad=20)

plt.tight_layout()
plt.show()

# ========== ERRORBAR PLOT ==========
print("\n" + "="*60)
print("ERRORBAR PLOT")
print("="*60)

x = np.arange(0, 10, 1)
y = np.sin(x)
yerr = 0.1 + 0.2*np.random.rand(len(x))

fig, ax = plt.subplots(figsize=(10, 6))
ax.errorbar(x, y, yerr=yerr, fmt='o-', linewidth=2, markersize=8,
            capsize=5, capthick=2, elinewidth=2,
            color='blue', ecolor='red', label='Data with error bars')
ax.set_title('Error Bar Plot', fontsize=16, fontweight='bold')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# ========== VIOLIN PLOT ==========
print("\n" + "="*60)
print("VIOLIN PLOT")
print("="*60)

# Generate data
np.random.seed(42)
data = [np.random.normal(0, std, 100) for std in range(1, 5)]

fig, ax = plt.subplots(figsize=(10, 6))
parts = ax.violinplot(data, showmeans=True, showmedians=True)

# Customize colors
for pc in parts['bodies']:
    pc.set_facecolor('lightblue')
    pc.set_alpha(0.7)

ax.set_title('Violin Plot', fontsize=16, fontweight='bold')
ax.set_xlabel('Distribution')
ax.set_ylabel('Values')
ax.set_xticks([1, 2, 3, 4])
ax.set_xticklabels(['Group 1', 'Group 2', 'Group 3', 'Group 4'])
ax.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.show()

# ========== STREAM PLOT ==========
print("\n" + "="*60)
print("STREAM PLOT")
print("="*60)

# Vector field
x = np.linspace(-3, 3, 100)
y = np.linspace(-3, 3, 100)
X, Y = np.meshgrid(x, y)
U = -Y
V = X

fig, ax = plt.subplots(figsize=(10, 8))
strm = ax.streamplot(X, Y, U, V, density=1.5, color=np.sqrt(U**2 + V**2),
                        cmap='autumn', linewidth=1.5)
fig.colorbar(strm.lines, ax=ax)
ax.set_title('Stream Plot (Vector Field)', fontsize=16, fontweight='bold')
ax.set_xlabel('X')
ax.set_ylabel('Y')
plt.tight_layout()
plt.show()
        """,
            language="python",
        )

        st.success(
            "✅ **Advanced Tip**: Combine multiple techniques for publication-quality figures!"
        )

    # -------------------- Seaborn --------------------
    elif st.session_state.current_topic == "Visualization with Seaborn":
        st.header("🎨 Visualization with Seaborn")

        st.markdown("""
        **Seaborn** is built on top of Matplotlib and provides beautiful, statistical visualizations
        with less code.

        ### Key Features:
        - Beautiful default styles
        - Statistical plotting functions
        - Built-in themes
        - Easy complex visualizations
        - Great for exploratory analysis

        ### Main Plot Categories:
        - **Relational**: scatterplot, lineplot
        - **Categorical**: barplot, boxplot, violinplot
        - **Distribution**: histplot, kdeplot, ecdfplot
        - **Regression**: regplot, lmplot
        - **Matrix**: heatmap, clustermap
        """)

        st.info("[Seaborn Documentation](https://seaborn.pydata.org/)")

        st.code(
            """
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Set style
sns.set_theme(style="darkgrid")

# Create sample dataset
np.random.seed(42)
df = pd.DataFrame({
    'x': np.random.randn(100),
    'y': np.random.randn(100),
    'category': np.random.choice(['A', 'B', 'C'], 100),
    'value': np.random.randint(10, 100, 100),
    'group': np.random.choice(['Group1', 'Group2'], 100)
})

# ========== SCATTER PLOT ==========
print("="*60)
print("SCATTER PLOT")
print("="*60)

plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='x', y='y', hue='category', size='value',
                sizes=(50, 400), alpha=0.7, palette='Set2')
plt.title('Seaborn Scatter Plot', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

# ========== LINE PLOT ==========
print("\n" + "="*60)
print("LINE PLOT")
print("="*60)

# Time series data
dates = pd.date_range('2024-01-01', periods=100)
ts_df = pd.DataFrame({
    'date': dates,
    'value': np.cumsum(np.random.randn(100)),
    'category': np.random.choice(['A', 'B', 'C'], 100)
})

plt.figure(figsize=(12, 6))
sns.lineplot(data=ts_df, x='date', y='value', hue='category', linewidth=2.5)
plt.title('Seaborn Line Plot', fontsize=16, fontweight='bold')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ========== DISTRIBUTION PLOTS ==========
print("\n" + "="*60)
print("DISTRIBUTION PLOTS")
print("="*60)

# Load built-in dataset
tips = sns.load_dataset('tips')

# Histogram with KDE
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

sns.histplot(data=tips, x='total_bill', kde=True, ax=axes[0], color='skyblue')
axes[0].set_title('Histogram with KDE', fontweight='bold')

sns.kdeplot(data=tips, x='total_bill', hue='time', fill=True, ax=axes[1])
axes[1].set_title('KDE Plot by Time', fontweight='bold')

plt.tight_layout()
plt.show()

# ========== BOX PLOT ==========
print("\n" + "="*60)
print("BOX PLOT")
print("="*60)

plt.figure(figsize=(10, 6))
sns.boxplot(data=tips, x='day', y='total_bill', hue='sex', palette='Set3')
plt.title('Box Plot - Total Bill by Day and Sex', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

# ========== VIOLIN PLOT ==========
print("\n" + "="*60)
print("VIOLIN PLOT")
print("="*60)

plt.figure(figsize=(12, 6))
sns.violinplot(data=tips, x='day', y='total_bill', hue='sex',
                split=True, palette='muted', inner='quartile')
plt.title('Violin Plot - Total Bill Distribution', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

# ========== SWARM PLOT ==========
print("\n" + "="*60)
print("SWARM PLOT")
print("="*60)

plt.figure(figsize=(10, 6))
sns.swarmplot(data=tips, x='day', y='total_bill', hue='sex', palette='Set2')
plt.title('Swarm Plot - Individual Data Points', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

# ========== BAR PLOT ==========
print("\n" + "="*60)
print("BAR PLOT WITH ERROR BARS")
print("="*60)

plt.figure(figsize=(10, 6))
sns.barplot(data=tips, x='day', y='total_bill', hue='sex',
            errorbar='sd', palette='pastel')
plt.title('Bar Plot with Standard Deviation', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

# ========== COUNT PLOT ==========
print("\n" + "="*60)
print("COUNT PLOT")
print("="*60)

plt.figure(figsize=(10, 6))
sns.countplot(data=tips, x='day', hue='sex', palette='coolwarm')
plt.title('Count Plot - Frequency by Day', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

# ========== HEATMAP ==========
print("\n" + "="*60)
print("HEATMAP")
print("="*60)

# Correlation matrix
iris = sns.load_dataset('iris')
corr_matrix = iris.drop('species', axis=1).corr()

plt.figure(figsize=(10, 8))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0,
            square=True, linewidths=1, cbar_kws={"shrink": 0.8})
plt.title('Correlation Heatmap', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

# ========== PAIR PLOT ==========
print("\n" + "="*60)
print("PAIR PLOT")
print("="*60)

# Pairwise relationships
sns.pairplot(iris, hue='species', palette='husl', diag_kind='kde',
                plot_kws={'alpha': 0.6}, height=2.5)
plt.suptitle('Pair Plot - Iris Dataset', y=1.02, fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

# ========== REGRESSION PLOT ==========
print("\n" + "="*60)
print("REGRESSION PLOT")
print("="*60)

plt.figure(figsize=(10, 6))
sns.regplot(data=tips, x='total_bill', y='tip', scatter_kws={'alpha': 0.5},
            line_kws={'color': 'red', 'linewidth': 2})
plt.title('Regression Plot - Tip vs Total Bill', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

# ========== LM PLOT (Faceted Regression) ==========
print("\n" + "="*60)
print("LM PLOT (FACETED)")
print("="*60)

g = sns.lmplot(data=tips, x='total_bill', y='tip', hue='sex',
                col='time', height=5, aspect=1.2, palette='Set1')
g.fig.suptitle('Regression by Sex and Time', y=1.02, fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

# ========== JOINT PLOT ==========
print("\n" + "="*60)
print("JOINT PLOT")
print("="*60)

g = sns.jointplot(data=tips, x='total_bill', y='tip', kind='hex',
                    color='purple', height=8)
g.fig.suptitle('Joint Plot - Distribution and Relationship', y=1.02,
                fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

# Different joint plot kinds
kinds = ['scatter', 'kde', 'hist', 'reg']
fig, axes = plt.subplots(2, 2, figsize=(14, 14))

for i, kind in enumerate(kinds):
    row, col = i // 2, i % 2
    g = sns.jointplot(data=tips, x='total_bill', y='tip', kind=kind,
                        height=6)
    plt.close(g.fig)  # Close individual figures

# ========== CAT PLOT (Categorical Plot) ==========
print("\n" + "="*60)
print("CAT PLOT (CATEGORICAL)")
print("="*60)

g = sns.catplot(data=tips, x='day', y='total_bill', hue='sex',
                col='time', kind='box', height=5, aspect=1)
g.fig.suptitle('Categorical Plot - Faceted Box Plots', y=1.02,
                fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

# ========== FACET GRID ==========
print("\n" + "="*60)
print("FACET GRID")
print("="*60)

g = sns.FacetGrid(tips, col='time', row='sex', height=4, aspect=1.5)
g.map(sns.histplot, 'total_bill', kde=True, color='skyblue')
g.add_legend()
g.fig.suptitle('Facet Grid - Histograms by Time and Sex', y=1.02,
                fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

# ========== CLUSTERMAP ==========
print("\n" + "="*60)
print("CLUSTERMAP")
print("="*60)

# Create sample data
data_matrix = np.random.rand(10, 12)
g = sns.clustermap(data_matrix, cmap='viridis', annot=True, fmt='.2f',
                    linewidths=0.5, figsize=(12, 10))
plt.suptitle('Clustermap with Hierarchical Clustering', y=0.98,
                fontsize=16, fontweight='bold')
plt.show()

# ========== CUSTOM THEMES ==========
print("\n" + "="*60)
print("SEABORN THEMES")
print("="*60)

# Available styles
styles = ['darkgrid', 'whitegrid', 'dark', 'white', 'ticks']

fig, axes = plt.subplots(2, 3, figsize=(15, 10))
axes = axes.flatten()

for i, style in enumerate(styles):
    sns.set_style(style)
    ax = axes[i]
    x = np.linspace(0, 10, 100)
    ax.plot(x, np.sin(x))
    ax.set_title(f'Style: {style}', fontweight='bold')
    ax.grid(True, alpha=0.3)

axes[-1].axis('off')
plt.suptitle('Seaborn Styles', fontsize=18, fontweight='bold', y=1.00)
plt.tight_layout()
plt.show()

# ========== COLOR PALETTES ==========
print("\n" + "="*60)
print("COLOR PALETTES")
print("="*60)

palettes = ['deep', 'muted', 'pastel', 'bright', 'dark', 'colorblind']

fig, axes = plt.subplots(3, 2, figsize=(12, 10))
axes = axes.flatten()

for i, palette in enumerate(palettes):
    sns.set_palette(palette)
    data_vals = np.random.randn(5, 3)
    axes[i].bar(range(3), data_vals[0], color=sns.color_palette(palette, 3))
    axes[i].set_title(f'Palette: {palette}', fontweight='bold')
    axes[i].set_xticks([])

plt.suptitle('Seaborn Color Palettes', fontsize=18, fontweight='bold', y=1.00)
plt.tight_layout()
plt.show()

# ========== CUSTOM PLOT AESTHETICS ==========
print("\n" + "="*60)
print("CUSTOM AESTHETICS")
print("="*60)

# Reset to default
sns.set_theme()

# Customize
sns.set_context("talk")  # Options: paper, notebook, talk, poster
sns.set_style("whitegrid")
sns.set_palette("husl")

plt.figure(figsize=(12, 6))
sns.boxplot(data=tips, x='day', y='total_bill', hue='time')
plt.title('Customized Seaborn Plot', fontsize=18, fontweight='bold')
plt.tight_layout()
plt.show()
        """,
            language="python",
        )

        st.success(
            "✅ **Pro Tip**: Seaborn is perfect for statistical exploration - use it before Matplotlib customization!"
        )

    # -------------------- PyWaffle and WordCloud --------------------
    elif st.session_state.current_topic == "PyWaffle and WordCloud":
        st.header("🧇 PyWaffle and WordCloud")

        st.markdown("""
        **PyWaffle** creates waffle charts (square pie charts) - great for showing proportions.
        **WordCloud** generates word clouds from text data - perfect for text visualization.

        ### Use Cases:
        - **PyWaffle**: Proportions, percentages, categorical data
        - **WordCloud**: Text analysis, sentiment, keyword visualization
        """)

        st.image(
            "https://content.presentermedia.com/content/clipart/00025000/25614/idea_lightbulb_word_cloud_design_800_wht.jpg",
            caption="Word Cloud Example",
            width=500,
        )

        st.code(
            """
import matplotlib.pyplot as plt
import numpy as np
from wordcloud import WordCloud, STOPWORDS
import pandas as pd

# ========== WORDCLOUD - BASIC ==========
print("="*60)
print("WORDCLOUD - BASIC")
print("="*60)

# Sample text
text = '''
Python is a high-level programming language. Python is versatile and easy to learn.
Data science with Python is powerful. Machine learning Python libraries are amazing.
Visualization in Python makes data come alive. Python pandas numpy matplotlib seaborn
are essential tools for data analysis. Python community is very supportive.
'''

# Create wordcloud
wordcloud = WordCloud(width=800, height=400, background_color='white',
                        colormap='viridis', max_words=50).generate(text)

plt.figure(figsize=(12, 6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Basic Word Cloud', fontsize=16, fontweight='bold', pad=20)
plt.tight_layout()
plt.show()

# ========== WORDCLOUD - CUSTOM STOPWORDS ==========
print("\n" + "="*60)
print("WORDCLOUD - CUSTOM STOPWORDS")
print("="*60)

# Add custom stopwords
custom_stopwords = set(STOPWORDS)
custom_stopwords.update(['Python', 'python'])

wordcloud = WordCloud(width=1000, height=500, background_color='white',
                        stopwords=custom_stopwords, colormap='plasma',
                        max_words=100, relative_scaling=0.5,
                        min_font_size=10).generate(text)

plt.figure(figsize=(14, 7))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Word Cloud with Custom Stopwords', fontsize=16, fontweight='bold', pad=20)
plt.tight_layout()
plt.show()

# ========== WORDCLOUD - FROM DICTIONARY ==========
print("\n" + "="*60)
print("WORDCLOUD - FROM FREQUENCY DICTIONARY")
print("="*60)

# Word frequencies
word_freq = {
    'Python': 50, 'Data': 45, 'Machine': 40, 'Learning': 40,
    'Analysis': 35, 'Visualization': 30, 'Pandas': 28, 'NumPy': 26,
    'Matplotlib': 25, 'Seaborn': 22, 'Science': 38, 'AI': 20,
    'Statistics': 18, 'DataFrame': 15, 'Plot': 14, 'Chart': 12
}

wordcloud = WordCloud(width=1200, height=600, background_color='black',
                        colormap='cool', max_words=50).generate_from_frequencies(word_freq)

plt.figure(figsize=(14, 7))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Word Cloud from Frequencies', fontsize=16, fontweight='bold',
            pad=20, color='white')
plt.tight_layout()
plt.show()

# ========== WORDCLOUD - CUSTOM COLORS ==========
print("\n" + "="*60)
print("WORDCLOUD - CUSTOM COLORS")
print("="*60)

from wordcloud import ImageColorGenerator

# Different color schemes
colormaps = ['viridis', 'plasma', 'inferno', 'magma', 'rainbow']

fig, axes = plt.subplots(2, 3, figsize=(18, 12))
axes = axes.flatten()

for i, cmap in enumerate(colormaps):
    wc = WordCloud(width=400, height=300, background_color='white',
                    colormap=cmap, max_words=40).generate(text)
    axes[i].imshow(wc, interpolation='bilinear')
    axes[i].axis('off')
    axes[i].set_title(f'Colormap: {cmap}', fontweight='bold')

axes[-1].axis('off')
plt.suptitle('Word Clouds with Different Colormaps', fontsize=18, fontweight='bold')
plt.tight_layout()
plt.show()

# ========== WORDCLOUD - MASKED SHAPE ==========
print("\n" + "="*60)
print("WORDCLOUD - CUSTOM SHAPE (MASK)")
print("="*60)

# Create a circular mask
x, y = np.ogrid[:400, :400]
mask = (x - 200) ** 2 + (y - 200) ** 2 > 180 ** 2
mask = 255 * mask.astype(int)

wordcloud = WordCloud(width=400, height=400, background_color='white',
                        mask=mask, colormap='tab20', contour_width=2,
                        contour_color='steelblue').generate(text)

plt.figure(figsize=(10, 10))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Circular Word Cloud', fontsize=16, fontweight='bold', pad=20)
plt.tight_layout()
plt.show()

# ========== PYWAFFLE - INSTALLATION NOTE ==========
print("\n" + "="*60)
print("PYWAFFLE - WAFFLE CHARTS")
print("="*60)

# Note: Install with: pip install pywaffle

try:
    from pywaffle import Waffle

    # ========== BASIC WAFFLE CHART ==========
    print("\nBasic Waffle Chart:")

    data = {'Category A': 30, 'Category B': 20, 'Category C': 25, 'Category D': 25}

    fig = plt.figure(
        FigureClass=Waffle,
        rows=10,
        columns=10,
        values=data,
        colors=["#FF6B6B", "#4ECDC4", "#45B7D1", "#FFA07A"],
        title={'label': 'Basic Waffle Chart', 'loc': 'left',
                'fontsize': 16, 'fontweight': 'bold'},
        labels=[f"{k} ({v}%)" for k, v in data.items()],
        legend={'loc': 'upper left', 'bbox_to_anchor': (1, 1)},
        figsize=(10, 6)
    )
    plt.tight_layout()
    plt.show()

    # ========== WAFFLE WITH ICONS ==========
    print("\nWaffle Chart with Icons:")

    fig = plt.figure(
        FigureClass=Waffle,
        rows=8,
        columns=12,
        values=data,
        colors=["#E63946", "#F1FAEE", "#A8DADC", "#457B9D"],
        icons='user',
        font_size=20,
        icon_legend=True,
        title={'label': 'Waffle Chart with Icons', 'loc': 'left',
                'fontsize': 16, 'fontweight': 'bold'},
        labels=[f"{k}: {v}%" for k, v in data.items()],
        legend={'loc': 'upper left', 'bbox_to_anchor': (1, 1)},
        figsize=(12, 7)
    )
    plt.tight_layout()
    plt.show()

    # ========== MULTIPLE WAFFLE CHARTS ==========
    print("\nMultiple Waffle Charts:")

    data_dict = {
        'Group 1': [30, 20, 25, 25],
        'Group 2': [35, 25, 20, 20],
        'Group 3': [20, 30, 30, 20]
    }

    fig = plt.figure(figsize=(15, 5))

    for i, (group, values) in enumerate(data_dict.items(), 1):
        ax = fig.add_subplot(1, 3, i, aspect='equal')

        Waffle.make_waffle(
            ax=ax,
            rows=10,
            columns=10,
            values=values,
            colors=["#FF6B6B", "#4ECDC4", "#45B7D1", "#FFA07A"],
            title={'label': group, 'loc': 'center', 'fontweight': 'bold'},
            labels=['A', 'B', 'C', 'D'] if i == 1 else None,
            legend={'loc': 'upper left', 'bbox_to_anchor': (1, 1)} if i == 1 else None
        )

    plt.suptitle('Comparison of Multiple Groups', fontsize=16, fontweight='bold', y=1.00)
    plt.tight_layout()
    plt.show()

    # ========== VERTICAL WAFFLE ==========
    print("\nVertical Waffle Chart:")

    fig = plt.figure(
        FigureClass=Waffle,
        rows=15,
        columns=6,
        values=data,
        colors=["#264653", "#2A9D8F", "#E9C46A", "#F4A261"],
        vertical=True,
        title={'label': 'Vertical Waffle Chart', 'loc': 'left',
                'fontsize': 16, 'fontweight': 'bold'},
        labels=[f"{k} ({v}%)" for k, v in data.items()],
        legend={'loc': 'upper left', 'bbox_to_anchor': (1, 1)},
        figsize=(10, 8)
    )
    plt.tight_layout()
    plt.show()

    print("✓ PyWaffle charts created successfully")

except ImportError:
    print("⚠️ PyWaffle not installed. Install with: pip install pywaffle")
    print("\nYou can still use WordCloud!")

# ========== WORDCLOUD - REAL WORLD EXAMPLE ==========
print("\n" + "="*60)
print("REAL WORLD EXAMPLE - TEXT ANALYSIS")
print("="*60)

# Sample customer reviews
reviews = '''
Great product! Amazing quality. Very satisfied with the purchase.
Excellent service. Fast delivery. Highly recommend this product.
Good value for money. Quality is outstanding. Will buy again.
Customer support was helpful. Product exceeded expectations.
Love this product. Best purchase ever. Quality is superb.
Fast shipping. Great communication. Product as described.
Excellent quality. Good price. Highly satisfied customer.
Amazing experience. Will definitely recommend to friends.
Product is fantastic. Service was excellent. Very happy.
Outstanding quality. Great value. Exceeded my expectations.
'''

# Remove common words
stopwords = set(STOPWORDS)
stopwords.update(['product', 'Product'])

# Create professional wordcloud
wordcloud = WordCloud(
    width=1400,
    height=700,
    background_color='white',
    stopwords=stopwords,
    colormap='RdYlGn',
    max_words=60,
    relative_scaling=0.5,
    min_font_size=12,
    collocations=False  # Don't include bigrams
).generate(reviews)

plt.figure(figsize=(16, 8))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Customer Review Analysis - Word Cloud',
            fontsize=20, fontweight='bold', pad=20)
plt.tight_layout()
plt.show()

# Word frequency analysis
from collections import Counter
import re

# Extract words
words = re.findall(r'\b\\w+\b', reviews.lower())
words = [w for w in words if w not in stopwords and len(w) > 3]
word_counts = Counter(words)

print("\nTop 10 Most Frequent Words:")
for word, count in word_counts.most_common(10):
    print(f"{word:15s}: {count:3d}")
        """,
            language="python",
        )

        st.success(
            "✅ **Creative Tip**: Use word clouds for text data exploration and waffle charts for proportions!"
        )
        st.warning(
            "⚠️ **Installation**: Run `pip install pywaffle wordcloud` to use these libraries!"
        )

    # -------------------- Folium --------------------
    elif st.session_state.current_topic == "Folium: Generating Maps":
        st.header("🗺️ Folium: Generating Maps with Python")

        st.markdown("""
        **Folium** makes it easy to visualize data on interactive Leaflet maps.

        ### Key Features:
        - Interactive maps
        - Markers and popups
        - Choropleth maps
        - Heatmaps
        - GeoJSON support
        - Multiple tile layers

        ### Common Use Cases:
        - Geographic data visualization
        - Store locations
        - Delivery routes
        - Population density
        - COVID-19 tracking
        """)

        st.info(
            "[Folium Documentation](https://python-visualization.github.io/folium/latest/reference.html)"
        )

        st.code(
            """
import folium
from folium import plugins
import pandas as pd
import numpy as np

# ========== BASIC MAP ==========
print('='*60)
print('BASIC FOLIUM MAP')
print('='*60)

# Create a base map centered on New York City
nyc_map = folium.Map(
    location=[40.7128, -74.0060],
    zoom_start=12,
    tiles='OpenStreetMap'
)

# Save the map
nyc_map.save('basic_map.html')
print('Basic map created: basic_map.html')

# ========== MAP WITH MARKERS ==========
print('\n' + '='*60)
print('MAP WITH MARKERS')
print('='*60)

# Create map
marker_map = folium.Map(location=[40.7128, -74.0060], zoom_start=12)

# Add markers
locations = [
    {'name': 'Times Square', 'coords': [40.7580, -73.9855], 'color': 'red'},
    {'name': 'Central Park', 'coords': [40.7829, -73.9654], 'color': 'green'},
    {'name': 'Statue of Liberty', 'coords': [40.6892, -74.0445], 'color': 'blue'},
    {'name': 'Empire State Building', 'coords': [40.7484, -73.9857], 'color': 'purple'},
    {'name': 'Brooklyn Bridge', 'coords': [40.7061, -73.9969], 'color': 'orange'}
]

for loc in locations:
    folium.Marker(
        location=loc['coords'],
        popup=f"<b>{loc['name']}</b>",
        tooltip=loc['name'],
        icon=folium.Icon(color=loc['color'], icon='info-sign')
    ).add_to(marker_map)

marker_map.save('marker_map.html')
print('Map with markers created: marker_map.html')

# ========== CIRCLE MARKERS ==========
print('\n' + '='*60)
print('CIRCLE MARKERS')
print('='*60)

circle_map = folium.Map(location=[40.7128, -74.0060], zoom_start=11)

# Add circle markers with different sizes
for loc in locations:
    folium.CircleMarker(
        location=loc['coords'],
        radius=15,
        popup=loc['name'],
        color=loc['color'],
        fill=True,
        fillColor=loc['color'],
        fillOpacity=0.6
    ).add_to(circle_map)

circle_map.save('circle_marker_map.html')
print('Circle marker map created: circle_marker_map.html')

# ========== POPUP WITH HTML ==========
print('\n' + '='*60)
print('MARKERS WITH HTML POPUPS')
print('='*60)

html_map = folium.Map(location=[40.7128, -74.0060], zoom_start=12)

# Rich HTML popup
html_popup = '''
<div style="font-family: Arial; width: 200px;">
    <h3 style="color: #2E86AB;">Times Square</h3>
    <p><b>Location:</b> Manhattan, NYC</p>
    <p><b>Type:</b> Tourist Attraction</p>
    <img src="https://via.placeholder.com/180x100" width="180">
    <p><i>One of the worlds most visited tourist attractions</i></p>
</div>
'''

folium.Marker(
    location=[40.7580, -73.9855],
    popup=folium.Popup(html_popup, max_width=250),
    tooltip='Click for details',
    icon=folium.Icon(color='red', icon='star')
).add_to(html_map)

html_map.save('html_popup_map.html')
print('✓ HTML popup map created: html_popup_map.html')

# ========== DIFFERENT TILE LAYERS ==========
print('\n' + '='*60)
print('DIFFERENT MAP TILES')
print('='*60)

tile_map = folium.Map(location=[40.7128, -74.0060], zoom_start=12)

# Add different tile layers
folium.TileLayer('OpenStreetMap').add_to(tile_map)
folium.TileLayer('Stamen Terrain').add_to(tile_map)
folium.TileLayer('Stamen Toner').add_to(tile_map)
folium.TileLayer('Stamen Watercolor').add_to(tile_map)
folium.TileLayer('CartoDB positron').add_to(tile_map)
folium.TileLayer('CartoDB dark_matter').add_to(tile_map)

# Add layer control
folium.LayerControl().add_to(tile_map)

tile_map.save('tile_layers_map.html')
print("✓ Multi-tile map created: tile_layers_map.html")

# ========== HEATMAP ==========
print("\n" + "="*60)
print("HEATMAP")
print("="*60)

# Generate random data points
np.random.seed(42)
num_points = 100
heat_data = []

for _ in range(num_points):
    lat = 40.7128 + np.random.randn() * 0.05
    lon = -74.0060 + np.random.randn() * 0.05
    heat_data.append([lat, lon])

# Create heatmap
heat_map = folium.Map(location=[40.7128, -74.0060], zoom_start=11)

plugins.HeatMap(
    heat_data,
    min_opacity=0.3,
    max_zoom=13,
    radius=15,
    blur=20,
    gradient={0.4: 'blue', 0.6: 'lime', 0.8: 'yellow', 1.0: 'red'}
).add_to(heat_map)

heat_map.save('heatmap.html')
print("✓ Heatmap created: heatmap.html")

# ========== CHOROPLETH MAP ==========
print("\n" + "="*60)
print("CHOROPLETH MAP")
print("="*60)

# Sample data for US states
state_data = pd.DataFrame({
    'State': ['California', 'Texas', 'Florida', 'New York', 'Pennsylvania'],
    'Population': [39538223, 29145505, 21538187, 20201249, 13002700]
})

# For real choropleth, you would need GeoJSON file
# Example structure:
choropleth_example = '''
# You need a GeoJSON file for state boundaries
# Download from: https://raw.githubusercontent.com/python-visualization/folium/master/examples/data/us-states.json

import requests

# Get GeoJSON data
url = 'https://raw.githubusercontent.com/python-visualization/folium/master/examples/data/us-states.json'
geo_json_data = requests.get(url).json()

# Create choropleth
choropleth_map = folium.Map(location=[37.0902, -95.7129], zoom_start=4)

folium.Choropleth(
    geo_data=geo_json_data,
    name='choropleth',
    data=state_data,
    columns=['State', 'Population'],
    key_on='feature.id',
    fill_color='YlGnBu',
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name='Population'
).add_to(choropleth_map)

folium.LayerControl().add_to(choropleth_map)
choropleth_map.save('choropleth_map.html')
print("✓ Choropleth map created")
'''

print("Choropleth example code:")
print(choropleth_example)

# ========== MARKER CLUSTERS ==========
print("\n" + "="*60)
print("MARKER CLUSTERS")
print("="*60)

cluster_map = folium.Map(location=[40.7128, -74.0060], zoom_start=11)

# Create marker cluster
marker_cluster = plugins.MarkerCluster().add_to(cluster_map)

# Add many markers
np.random.seed(42)
for _ in range(100):
    lat = 40.7128 + np.random.randn() * 0.05
    lon = -74.0060 + np.random.randn() * 0.05

    folium.Marker(
        location=[lat, lon],
        popup=f"Point at ({lat:.4f}, {lon:.4f})",
        icon=folium.Icon(color='blue', icon='info-sign')
    ).add_to(marker_cluster)

cluster_map.save('cluster_map.html')
print("✓ Marker cluster map created: cluster_map.html")

# ========== POLYLINES (ROUTES) ==========
print("\n" + "="*60)
print("POLYLINES - ROUTES")
print("="*60)

route_map = folium.Map(location=[40.7128, -74.0060], zoom_start=12)

# Define route coordinates
route_coords = [
    [40.7580, -73.9855],  # Times Square
    [40.7829, -73.9654],  # Central Park
    [40.7484, -73.9857],  # Empire State
    [40.7061, -73.9969]   # Brooklyn Bridge
]

# Add polyline
folium.PolyLine(
    route_coords,
    color='red',
    weight=5,
    opacity=0.7,
    popup='NYC Tour Route',
    tooltip='Click for route info'
).add_to(route_map)

# Add start and end markers
folium.Marker(route_coords[0], popup='Start',
                icon=folium.Icon(color='green', icon='play')).add_to(route_map)
folium.Marker(route_coords[-1], popup='End',
                icon=folium.Icon(color='red', icon='stop')).add_to(route_map)

route_map.save('route_map.html')
print("✓ Route map created: route_map.html")

# ========== POLYGONS ==========
print("\n" + "="*60)
print("POLYGONS")
print("="*60)

polygon_map = folium.Map(location=[40.7128, -74.0060], zoom_start=12)

# Define polygon coordinates (Central Park area)
polygon_coords = [
    [40.7829, -73.9654],
    [40.7829, -73.9484],
    [40.7679, -73.9484],
    [40.7679, -73.9654]
]

# Add polygon
folium.Polygon(
    polygon_coords,
    color='green',
    fill=True,
    fillColor='green',
    fillOpacity=0.3,
    popup='Central Park Area',
    tooltip='Central Park'
).add_to(polygon_map)

polygon_map.save('polygon_map.html')
print("✓ Polygon map created: polygon_map.html")

# ========== MINI MAP ==========
print("\n" + "="*60)
print("MAP WITH MINI MAP")
print("="*60)

mini_map = folium.Map(location=[40.7128, -74.0060], zoom_start=12)

# Add minimap plugin
minimap = plugins.MiniMap(toggle_display=True)
mini_map.add_child(minimap)

mini_map.save('mini_map.html')
print("✓ Mini map created: mini_map.html")

# ========== FULLSCREEN CONTROL ==========
print("\n" + "="*60)
print("MAP WITH FULLSCREEN BUTTON")
print("="*60)

fullscreen_map = folium.Map(location=[40.7128, -74.0060], zoom_start=12)

# Add fullscreen button
plugins.Fullscreen(
    position='topright',
    title='Enter fullscreen',
    title_cancel='Exit fullscreen',
    force_separate_button=True
).add_to(fullscreen_map)

fullscreen_map.save('fullscreen_map.html')
print("✓ Fullscreen map created: fullscreen_map.html")

# ========== MEASURE CONTROL ==========
print("\n" + "="*60)
print("MAP WITH MEASUREMENT TOOL")
print("="*60)

measure_map = folium.Map(location=[40.7128, -74.0060], zoom_start=12)

# Add measurement tool
plugins.MeasureControl(position='topleft', primary_length_unit='kilometers').add_to(measure_map)

measure_map.save('measure_map.html')
print("✓ Measurement map created: measure_map.html")

# ========== FINAL COMPREHENSIVE MAP ==========
print("\n" + "="*60)
print("COMPREHENSIVE MAP")
print("="*60)

# Create comprehensive map with multiple features
comprehensive_map = folium.Map(
    location=[40.7128, -74.0060],
    zoom_start=12,
    tiles='OpenStreetMap'
)

# Add markers
for loc in locations:
    folium.Marker(
        location=loc["coords"],
        popup=f"<b>{loc['name']}</b>",
        tooltip=loc["name"],
        icon=folium.Icon(color=loc["color"], icon='star')
    ).add_to(comprehensive_map)

# Add a route
folium.PolyLine(
    route_coords,
    color='blue',
    weight=3,
    opacity=0.7
).add_to(comprehensive_map)

# Add layer control
folium.TileLayer('CartoDB positron').add_to(comprehensive_map)
folium.LayerControl().add_to(comprehensive_map)

# Add plugins
plugins.Fullscreen().add_to(comprehensive_map)
plugins.MeasureControl().add_to(comprehensive_map)

comprehensive_map.save('comprehensive_map.html')
print("✓ Comprehensive map created: comprehensive_map.html")

print("\n✅ All Folium maps have been created and saved as HTML files!")
print("Open them in your web browser to interact with the maps.")
        """,
            language="python",
        )

        st.success(
            "✅ **Pro Tip**: Folium maps are saved as HTML files - perfect for embedding in web applications!"
        )
        st.warning("⚠️ **Installation**: Run `pip install folium` to use this library!")
    elif st.session_state.current_topic == "Visualization with Plotly Express":
        st.header("📊 Visualization with Plotly Express")

        st.markdown("""
        **Plotly Express** is a high-level interface for creating interactive visualizations quickly.
        It's built on top of Plotly Graph Objects and provides a simple API for common plots.

        ### Key Features:
        - 🚀 **Simple syntax** - One line of code for complex plots
        - 🎨 **Beautiful defaults** - Professional-looking charts out of the box
        - 🖱️ **Interactive** - Zoom, pan, hover, export built-in
        - 📱 **Responsive** - Works on all devices
        - 🌐 **Web-ready** - Export as HTML or integrate in apps

        ### Common Plot Types:
        - Scatter, Line, Bar, Histogram, Box, Violin
        - Pie, Sunburst, Treemap, Funnel
        - Heatmap, Density, Contour
        - 3D plots, Maps, Animations
        """)

        st.code(
            """
import plotly.express as px
import pandas as pd
import numpy as np

# ========== SCATTER PLOT ==========
print('='*60)
print('SCATTER PLOT WITH PLOTLY EXPRESS')
print('='*60)

# Load built-in dataset
df = px.data.iris()

# Basic scatter plot
fig = px.scatter(df, x='sepal_width', y='sepal_length',
                 title='Iris Dataset - Sepal Dimensions')
fig.show()

# Scatter with color and size
fig = px.scatter(df, x='sepal_width', y='sepal_length',
                 color='species',  # Color by species
                 size='petal_length',  # Size by petal length
                 hover_data=['petal_width'],  # Show on hover
                 title='Interactive Scatter Plot',
                 labels={'sepal_width': 'Sepal Width (cm)',
                        'sepal_length': 'Sepal Length (cm)'},
                 color_discrete_sequence=px.colors.qualitative.Set1)
fig.update_layout(height=600)
fig.show()

# Scatter with trendline
fig = px.scatter(df, x='sepal_width', y='sepal_length',
                 color='species',
                 trendline='ols',  # Add linear regression line
                 title='Scatter Plot with Trendlines')
fig.show()

# ========== LINE PLOT ==========
print('\\n' + '='*60)
print('LINE PLOT')
print('='*60)

# Create time series data
dates = pd.date_range('2024-01-01', periods=100)
df_ts = pd.DataFrame({
    'Date': dates,
    'Sales': np.cumsum(np.random.randn(100)) + 100,
    'Expenses': np.cumsum(np.random.randn(100)) + 80,
    'Profit': np.cumsum(np.random.randn(100)) + 20
})

# Reshape for plotly
df_melted = df_ts.melt(id_vars='Date', var_name='Metric', value_name='Value')

# Line plot
fig = px.line(df_melted, x='Date', y='Value', color='Metric',
              title='Financial Metrics Over Time',
              labels={'Value': 'Amount ($)'},
              line_shape='spline')  # Smooth lines
fig.update_layout(hovermode='x unified', height=500)
fig.show()

# ========== BAR CHART ==========
print('\\n' + '='*60)
print('BAR CHART')
print('='*60)

# Sample data
df_bar = pd.DataFrame({
    'Category': ['A', 'B', 'C', 'D', 'E'],
    'Values': [23, 45, 56, 78, 32],
    'Values2': [20, 35, 48, 65, 40]
})

# Simple bar chart
fig = px.bar(df_bar, x='Category', y='Values',
             title='Simple Bar Chart',
             color='Values',
             color_continuous_scale='Blues',
             text='Values')
fig.update_traces(textposition='outside')
fig.show()

# Grouped bar chart
df_bar_melted = df_bar.melt(id_vars='Category', var_name='Group', value_name='Value')
fig = px.bar(df_bar_melted, x='Category', y='Value', color='Group',
             barmode='group',  # or 'stack'
             title='Grouped Bar Chart',
             text='Value')
fig.show()

# Horizontal bar chart
fig = px.bar(df_bar, y='Category', x='Values', orientation='h',
             title='Horizontal Bar Chart',
             color='Values',
             color_continuous_scale='Viridis')
fig.show()

# ========== HISTOGRAM ==========
print('\\n' + '='*60)
print('HISTOGRAM')
print('='*60)

# Normal distribution
data_normal = np.random.randn(1000)
fig = px.histogram(pd.DataFrame({'values': data_normal}), x='values',
                   nbins=50,
                   title='Histogram of Normal Distribution',
                   labels={'values': 'Value'},
                   marginal='box',  # Add box plot on top
                   color_discrete_sequence=['skyblue'])
fig.show()

# Multiple histograms
df_hist = px.data.tips()
fig = px.histogram(df_hist, x='total_bill', color='sex',
                   barmode='overlay',  # Overlapping
                   title='Total Bill Distribution by Gender',
                   opacity=0.7,
                   marginal='rug')  # Add rug plot
fig.show()

# ========== BOX PLOT ==========
print('\\n' + '='*60)
print('BOX PLOT')
print('='*60)

df_tips = px.data.tips()

fig = px.box(df_tips, x='day', y='total_bill', color='sex',
             title='Total Bill Distribution by Day and Gender',
             points='all',  # Show all points
             notched=True,  # Notched box plot
             hover_data=['tip', 'size'])
fig.show()

# ========== VIOLIN PLOT ==========
print('\\n' + '='*60)
print('VIOLIN PLOT')
print('='*60)

fig = px.violin(df_tips, x='day', y='total_bill', color='sex',
                box=True,  # Show box plot inside
                points='all',  # Show all points
                title='Violin Plot - Total Bill Distribution')
fig.show()

# ========== PIE CHART ==========
print('\\n' + '='*60)
print('PIE CHART')
print('='*60)

df_pie = pd.DataFrame({
    'Category': ['A', 'B', 'C', 'D', 'E'],
    'Values': [30, 25, 20, 15, 10]
})

fig = px.pie(df_pie, values='Values', names='Category',
             title='Pie Chart',
             color_discrete_sequence=px.colors.qualitative.Set3,
             hole=0.3)  # Donut chart
fig.update_traces(textposition='inside', textinfo='percent+label')
fig.show()

# ========== SUNBURST CHART ==========
print('\\n' + '='*60)
print('SUNBURST CHART')
print('='*60)

df_sunburst = pd.DataFrame({
    'labels': ['Total', 'A', 'B', 'C', 'A1', 'A2', 'B1', 'B2', 'C1'],
    'parents': ['', 'Total', 'Total', 'Total', 'A', 'A', 'B', 'B', 'C'],
    'values': [100, 40, 35, 25, 20, 20, 18, 17, 25]
})

fig = px.sunburst(df_sunburst, names='labels', parents='parents', values='values',
                  title='Sunburst Chart - Hierarchical Data',
                  color='values',
                  color_continuous_scale='RdYlGn')
fig.show()

# ========== TREEMAP ==========
print('\\n' + '='*60)
print('TREEMAP')
print('='*60)

fig = px.treemap(df_sunburst, path=['parents', 'labels'], values='values',
                 title='Treemap - Hierarchical Visualization',
                 color='values',
                 color_continuous_scale='Blues')
fig.show()

# ========== HEATMAP ==========
print('\\n' + '='*60)
print('HEATMAP')
print('='*60)

# Correlation matrix
df_iris = px.data.iris()
corr_matrix = df_iris.drop('species', axis=1).corr()

fig = px.imshow(corr_matrix,
                title='Correlation Heatmap',
                labels=dict(color='Correlation'),
                x=corr_matrix.columns,
                y=corr_matrix.columns,
                color_continuous_scale='RdBu_r',
                aspect='auto',
                text_auto='.2f')
fig.show()

# ========== DENSITY HEATMAP ==========
print('\\n' + '='*60)
print('DENSITY HEATMAP')
print('='*60)

fig = px.density_heatmap(df_tips, x='total_bill', y='tip',
                         marginal_x='histogram',
                         marginal_y='histogram',
                         title='2D Density Heatmap',
                         color_continuous_scale='Viridis')
fig.show()

# ========== 3D SCATTER ==========
print('\\n' + '='*60)
print('3D SCATTER PLOT')
print('='*60)

fig = px.scatter_3d(df_iris, x='sepal_length', y='sepal_width', z='petal_width',
                    color='species',
                    size='petal_length',
                    title='3D Scatter Plot - Iris Dataset',
                    opacity=0.7)
fig.update_layout(scene=dict(
    xaxis_title='Sepal Length',
    yaxis_title='Sepal Width',
    zaxis_title='Petal Width'
))
fig.show()

# ========== BUBBLE MAP ==========
print('\\n' + '='*60)
print('BUBBLE MAP')
print('='*60)

# World GDP data
df_gapminder = px.data.gapminder().query('year == 2007')

fig = px.scatter_geo(df_gapminder, locations='iso_alpha',
                     size='pop',
                     color='continent',
                     hover_name='country',
                     size_max=50,
                     title='World Population 2007',
                     projection='natural earth')
fig.show()

# ========== CHOROPLETH MAP ==========
print('\\n' + '='*60)
print('CHOROPLETH MAP')
print('='*60)

fig = px.choropleth(df_gapminder, locations='iso_alpha',
                    color='gdpPercap',
                    hover_name='country',
                    color_continuous_scale='Viridis',
                    title='GDP per Capita by Country (2007)',
                    labels={'gdpPercap': 'GDP per Capita'})
fig.show()

# ========== ANIMATED SCATTER ==========
print('\\n' + '='*60)
print('ANIMATED SCATTER PLOT')
print('='*60)

df_gap = px.data.gapminder()

fig = px.scatter(df_gap, x='gdpPercap', y='lifeExp',
                 animation_frame='year',  # Animate by year
                 animation_group='country',
                 size='pop',
                 color='continent',
                 hover_name='country',
                 log_x=True,
                 size_max=55,
                 range_x=[100, 100000],
                 range_y=[25, 90],
                 title='Animated Scatter: GDP vs Life Expectancy Over Time')
fig.show()

# ========== FUNNEL CHART ==========
print('\\n' + '='*60)
print('FUNNEL CHART')
print('='*60)

df_funnel = pd.DataFrame({
    'Stage': ['Visitors', 'Sign-ups', 'Active Users', 'Paying Customers', 'Renewals'],
    'Count': [10000, 5000, 2500, 1000, 800]
})

fig = px.funnel(df_funnel, x='Count', y='Stage',
                title='Sales Funnel',
                color='Stage',
                text='Count')
fig.show()

# ========== TIMELINE (GANTT) ==========
print('\\n' + '='*60)
print('TIMELINE / GANTT CHART')
print('='*60)

df_timeline = pd.DataFrame({
    'Task': ['Task 1', 'Task 2', 'Task 3', 'Task 4', 'Task 5'],
    'Start': ['2024-01-01', '2024-01-05', '2024-01-10', '2024-01-12', '2024-01-15'],
    'Finish': ['2024-01-10', '2024-01-15', '2024-01-20', '2024-01-25', '2024-01-30'],
    'Resource': ['Team A', 'Team B', 'Team A', 'Team C', 'Team B']
})

fig = px.timeline(df_timeline, x_start='Start', x_end='Finish', y='Task',
                  color='Resource',
                  title='Project Timeline')
fig.update_yaxes(autorange='reversed')
fig.show()

# ========== CUSTOMIZATION ==========
print('\\n' + '='*60)
print('ADVANCED CUSTOMIZATION')
print('='*60)

fig = px.scatter(df_iris, x='sepal_width', y='sepal_length',
                 color='species', size='petal_length',
                 title='Highly Customized Scatter Plot')

# Update layout
fig.update_layout(
    title={
        'text': 'Custom Styled Scatter Plot',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 24, 'color': '#2E86AB', 'family': 'Arial Black'}
    },
    plot_bgcolor='#F5F5F5',
    paper_bgcolor='white',
    font=dict(size=12, color='#333'),
    hovermode='closest',
    height=600,
    margin=dict(l=50, r=50, t=80, b=50)
)

# Update axes
fig.update_xaxes(
    title='Sepal Width (cm)',
    showgrid=True,
    gridwidth=1,
    gridcolor='lightgray',
    zeroline=True
)

fig.update_yaxes(
    title='Sepal Length (cm)',
    showgrid=True,
    gridwidth=1,
    gridcolor='lightgray'
)

fig.show()

# ========== SUBPLOTS WITH PLOTLY EXPRESS ==========
print('\\n' + '='*60)
print('FACETED PLOTS (SUBPLOTS)')
print('='*60)

# Facet by columns
fig = px.scatter(df_tips, x='total_bill', y='tip',
                 color='sex',
                 facet_col='day',  # Create subplots by day
                 title='Tips by Day (Faceted)')
fig.show()

# Facet by rows and columns
fig = px.scatter(df_tips, x='total_bill', y='tip',
                 facet_row='time',
                 facet_col='day',
                 color='sex',
                 title='Tips by Day and Time')
fig.show()

# ========== SAVING FIGURES ==========
print('\\n' + '='*60)
print('SAVING FIGURES')
print('='*60)

fig = px.scatter(df_iris, x='sepal_width', y='sepal_length', color='species')

# Save as HTML (interactive)
fig.write_html('plotly_scatter.html')
print('✓ Saved as HTML: plotly_scatter.html')

# Save as static image (requires kaleido)
# fig.write_image('plotly_scatter.png', width=1200, height=800)
# fig.write_image('plotly_scatter.pdf')

print('\\n✅ All Plotly Express visualizations created!')
print('Plotly figures are interactive - zoom, pan, hover, and export built-in!')
        """,
            language="python",
        )

        st.success(
            "✅ **Pro Tip**: Plotly Express is perfect for quick, interactive visualizations with minimal code!"
        )
        st.info(
            "💡 **Interactive Features**: All plots support zoom, pan, hover tooltips, and export to PNG!"
        )

    # -------------------- Visualization with Plotly Graph Objects --------------------
    elif st.session_state.current_topic == "Visualization with Plotly Graph Objects":
        st.header("🎨 Visualization with Plotly Graph Objects")

        st.markdown("""
        **Plotly Graph Objects** provides low-level control for creating highly customized
        interactive visualizations. It's more verbose than Plotly Express but offers complete control.

        ### When to Use Graph Objects:
        - 🎯 **Fine-grained control** over every element
        - 🔧 **Custom layouts** and complex designs
        - 📊 **Multiple traces** with different types
        - 🎨 **Advanced styling** and annotations
        - 🔄 **Dynamic updates** and animations

        ### Key Concepts:
        - **Figure**: Container for all plot elements
        - **Traces**: Individual plot elements (scatter, bar, etc.)
        - **Layout**: Overall appearance and configuration
        - **Subplots**: Multiple plots in one figure
        """)

        st.code(
            """
import plotly.graph_objects as go
import numpy as np
import pandas as pd

# ========== BASIC SCATTER PLOT ==========
print('='*60)
print('BASIC SCATTER WITH GRAPH OBJECTS')
print('='*60)

# Create data
x = np.linspace(0, 10, 50)
y = np.sin(x)

# Create figure
fig = go.Figure()

# Add trace
fig.add_trace(go.Scatter(
    x=x,
    y=y,
    mode='lines+markers',
    name='sin(x)',
    line=dict(color='blue', width=3),
    marker=dict(size=8, color='red', symbol='circle')
))

# Update layout
fig.update_layout(
    title='Sine Wave',
    xaxis_title='X axis',
    yaxis_title='Y axis',
    hovermode='x unified'
)

fig.show()

# ========== MULTIPLE TRACES ==========
print('\\n' + '='*60)
print('MULTIPLE TRACES')
print('='*60)

fig = go.Figure()

# Add multiple traces
x = np.linspace(0, 10, 100)

fig.add_trace(go.Scatter(x=x, y=np.sin(x), name='sin(x)',
                        line=dict(color='blue', width=2)))
fig.add_trace(go.Scatter(x=x, y=np.cos(x), name='cos(x)',
                        line=dict(color='red', width=2, dash='dash')))
fig.add_trace(go.Scatter(x=x, y=np.sin(x) + np.cos(x), name='sin(x)+cos(x)',
                        line=dict(color='green', width=2, dash='dot')))

fig.update_layout(
    title='Trigonometric Functions',
    xaxis_title='X',
    yaxis_title='Y',
    legend=dict(x=0.02, y=0.98, bgcolor='rgba(255,255,255,0.8)'),
    hovermode='x unified',
    height=500
)

fig.show()

# ========== BAR CHART ==========
print('\\n' + '='*60)
print('BAR CHART')
print('='*60)

categories = ['A', 'B', 'C', 'D', 'E']
values1 = [23, 45, 56, 78, 32]
values2 = [20, 35, 48, 65, 40]

fig = go.Figure()

# Add bars
fig.add_trace(go.Bar(
    x=categories,
    y=values1,
    name='Group 1',
    marker=dict(color='skyblue', line=dict(color='navy', width=2)),
    text=values1,
    textposition='outside'
))

fig.add_trace(go.Bar(
    x=categories,
    y=values2,
    name='Group 2',
    marker=dict(color='coral', line=dict(color='darkred', width=2)),
    text=values2,
    textposition='outside'
))

fig.update_layout(
    title='Grouped Bar Chart',
    xaxis_title='Categories',
    yaxis_title='Values',
    barmode='group',  # or 'stack'
    height=500
)

fig.show()

# ========== WATERFALL CHART ==========
print('\\n' + '='*60)
print('WATERFALL CHART')
print('='*60)

fig = go.Figure(go.Waterfall(
    name='Financial',
    orientation='v',
    measure=['relative', 'relative', 'relative', 'relative', 'total'],
    x=['Sales', 'Costs', 'Expenses', 'Taxes', 'Net Profit'],
    textposition='outside',
    text=['+60', '-25', '-15', '-5', '15'],
    y=[60, -25, -15, -5, 15],
    connector={'line': {'color': 'rgb(63, 63, 63)'}},
))

fig.update_layout(
    title='Financial Waterfall Chart',
    showlegend=False,
    height=500
)

fig.show()

# ========== CANDLESTICK CHART ==========
print('\\n' + '='*60)
print('CANDLESTICK CHART')
print('='*60)

# Create stock data
dates = pd.date_range('2024-01-01', periods=30)
np.random.seed(42)
open_prices = 100 + np.cumsum(np.random.randn(30))
close_prices = open_prices + np.random.randn(30)
high_prices = np.maximum(open_prices, close_prices) + abs(np.random.randn(30))
low_prices = np.minimum(open_prices, close_prices) - abs(np.random.randn(30))

fig = go.Figure(data=[go.Candlestick(
    x=dates,
    open=open_prices,
    high=high_prices,
    low=low_prices,
    close=close_prices,
    increasing_line_color='green',
    decreasing_line_color='red'
)])

fig.update_layout(
    title='Stock Price Candlestick Chart',
    yaxis_title='Price ($)',
    xaxis_rangeslider_visible=False,
    height=600
)

fig.show()

# ========== 3D SURFACE PLOT ==========
print('\\n' + '='*60)
print('3D SURFACE PLOT')
print('='*60)

# Create mesh grid
x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)
X, Y = np.meshgrid(x, y)
Z = np.sin(np.sqrt(X**2 + Y**2))

fig = go.Figure(data=[go.Surface(x=X, y=Y, z=Z, colorscale='Viridis')])

fig.update_layout(
    title='3D Surface Plot',
    scene=dict(
        xaxis_title='X',
        yaxis_title='Y',
        zaxis_title='Z',
        camera=dict(eye=dict(x=1.5, y=1.5, z=1.3))
    ),
    height=700
)

fig.show()

# ========== HEATMAP ==========
print('\\n' + '='*60)
print('HEATMAP')
print('='*60)

# Create correlation data
z = np.random.randn(10, 10)
x_labels = [f'Feature {i}' for i in range(10)]
y_labels = [f'Sample {i}' for i in range(10)]

fig = go.Figure(data=go.Heatmap(
    z=z,
    x=x_labels,
    y=y_labels,
    colorscale='RdBu',
    zmid=0,
    text=np.round(z, 2),
    texttemplate='%{text}',
    textfont={'size': 10},
    colorbar=dict(title='Value')
))

fig.update_layout(
    title='Heatmap with Annotations',
    height=600
)

fig.show()

# ========== SUBPLOTS ==========
print('\\n' + '='*60)
print('SUBPLOTS')
print('='*60)

from plotly.subplots import make_subplots

# Create subplots
fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=('Scatter', 'Bar', 'Line', 'Histogram'),
    specs=[[{'type': 'scatter'}, {'type': 'bar'}],
           [{'type': 'scatter'}, {'type': 'histogram'}]]
)

# Scatter plot
x = np.random.randn(50)
y = np.random.randn(50)
fig.add_trace(go.Scatter(x=x, y=y, mode='markers', name='Scatter',
                        marker=dict(size=8, color='blue')),
              row=1, col=1)

# Bar chart
categories = ['A', 'B', 'C', 'D']
values = [23, 45, 32, 56]
fig.add_trace(go.Bar(x=categories, y=values, name='Bar',
                    marker=dict(color='coral')),
              row=1, col=2)

# Line plot
x = np.linspace(0, 10, 50)
y = np.sin(x)
fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='Line',
                        line=dict(color='green', width=2)),
              row=2, col=1)

# Histogram
data = np.random.randn(500)
fig.add_trace(go.Histogram(x=data, name='Histogram',
                          marker=dict(color='purple')),
              row=2, col=2)

fig.update_layout(
    title_text='Multiple Subplots',
    showlegend=True,
    height=800
)

fig.show()

# ========== ANNOTATIONS ==========
print('\\n' + '='*60)
print('ANNOTATIONS AND SHAPES')
print('='*60)

x = np.linspace(0, 10, 100)
y = np.sin(x)

fig = go.Figure()

fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='sin(x)',
                        line=dict(color='blue', width=3)))

# Add annotations
fig.add_annotation(
    x=np.pi/2, y=1,
    text='Peak',
    showarrow=True,
    arrowhead=2,
    arrowsize=1,
    arrowwidth=2,
    arrowcolor='red',
    ax=40,
    ay=-40,
    font=dict(size=14, color='red'),
    bgcolor='yellow',
    bordercolor='red',
    borderwidth=2
)

# Add horizontal line
fig.add_hline(y=0, line_dash='dash', line_color='gray',
              annotation_text='Zero Line', annotation_position='right')

# Add vertical line
fig.add_vline(x=5, line_dash='dot', line_color='green',
              annotation_text='x=5', annotation_position='top')

# Add rectangle
fig.add_shape(
    type='rect',
    x0=7, y0=-0.5, x1=9, y1=0.5,
    line=dict(color='purple', width=2),
    fillcolor='purple',
    opacity=0.2
)

fig.update_layout(
    title='Annotations and Shapes',
    height=600
)

fig.show()

# ========== CUSTOM BUTTONS ==========
print('\\n' + '='*60)
print('INTERACTIVE BUTTONS')
print('='*60)

x = np.linspace(0, 10, 100)

fig = go.Figure()

# Add traces for different functions
fig.add_trace(go.Scatter(x=x, y=np.sin(x), name='sin(x)', visible=True))
fig.add_trace(go.Scatter(x=x, y=np.cos(x), name='cos(x)', visible=False))
fig.add_trace(go.Scatter(x=x, y=np.tan(x), name='tan(x)', visible=False))

# Add dropdown buttons
fig.update_layout(
    updatemenus=[
        dict(
            buttons=[
                dict(label='Sine',
                     method='update',
                     args=[{'visible': [True, False, False]},
                           {'title': 'Sine Function'}]),
                dict(label='Cosine',
                     method='update',
                     args=[{'visible': [False, True, False]},
                           {'title': 'Cosine Function'}]),
                dict(label='Tangent',
                     method='update',
                     args=[{'visible': [False, False, True]},
                           {'title': 'Tangent Function'}]),
                dict(label='All',
                     method='update',
                     args=[{'visible': [True, True, True]},
                           {'title': 'All Functions'}]),
            ],
            direction='down',
            showactive=True,
            x=0.17,
            xanchor='left',
            y=1.15,
            yanchor='top'
        ),
    ],
    title='Interactive Dropdown',
    height=600
)

fig.show()

# ========== SLIDER ANIMATION ==========
print('\\n' + '='*60)
print('SLIDER ANIMATION')
print('='*60)

# Create frames for animation
frames = []
x = np.linspace(0, 10, 100)

for k in range(0, 50):
    y = np.sin(x + k/5)
    frame = go.Frame(data=[go.Scatter(x=x, y=y, mode='lines')],
                     name=str(k))
    frames.append(frame)

# Create initial figure
fig = go.Figure(
    data=[go.Scatter(x=x, y=np.sin(x), mode='lines')],
    frames=frames
)

# Add play and pause buttons
fig.update_layout(
    updatemenus=[
        dict(
            type='buttons',
            buttons=[
                dict(label='Play',
                     method='animate',
                     args=[None, {'frame': {'duration': 50, 'redraw': True},
                                 'fromcurrent': True}]),
                dict(label='Pause',
                     method='animate',
                     args=[[None], {'frame': {'duration': 0, 'redraw': False},
                                   'mode': 'immediate'}])
            ],
            x=0.1,
            y=0,
            xanchor='right',
            yanchor='top'
        )
    ],
    sliders=[{
        'active': 0,
        'steps': [{'args': [[f.name], {'frame': {'duration': 0, 'redraw': True},
                                       'mode': 'immediate'}],
                   'label': f.name,
                   'method': 'animate'}
                  for f in frames],
        'x': 0.1,
        'len': 0.9,
        'xanchor': 'left',
        'y': 0,
        'yanchor': 'top'
    }],
    title='Animated Wave',
    height=600
)

fig.show()

# ========== ADVANCED STYLING ==========
print('\\n' + '='*60)
print('ADVANCED STYLING')
print('='*60)

fig = go.Figure()

x = np.linspace(0, 10, 100)
y = np.sin(x)

fig.add_trace(go.Scatter(
    x=x, y=y,
    mode='lines',
    line=dict(
        color='rgb(31, 119, 180)',
        width=4,
        shape='spline'
    ),
    fill='tozeroy',
    fillcolor='rgba(31, 119, 180, 0.3)',
    name='Data'
))

fig.update_layout(
    title={
        'text': 'Professional Styled Plot',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 24, 'color': '#2E86AB', 'family': 'Arial Black'}
    },
    xaxis=dict(
        title='X Axis',
        showgrid=True,
        gridwidth=1,
        gridcolor='LightGray',
        showline=True,
        linewidth=2,
        linecolor='black',
        mirror=True
    ),
    yaxis=dict(
        title='Y Axis',
        showgrid=True,
        gridwidth=1,
        gridcolor='LightGray',
        showline=True,
        linewidth=2,
        linecolor='black',
        mirror=True
    ),
    plot_bgcolor='white',
    paper_bgcolor='#F8F9FA',
    font=dict(family='Arial', size=12, color='#333'),
    hovermode='x unified',
    height=600,
    margin=dict(l=60, r=60, t=80, b=60)
)

fig.show()

print('\\n✅ All Graph Objects visualizations created!')
print('Graph Objects provide complete control over every aspect of your plots!')
        """,
            language="python",
        )

        st.success(
            "✅ **Advanced Tip**: Use Graph Objects when you need precise control over every plot element!"
        )
        st.info(
            "💡 **Performance**: For large datasets, consider using Scattergl instead of Scatter for better performance!"
        )

    # -------------------- Dash from Plotly --------------------
    elif st.session_state.current_topic == "Dash from Plotly":
        st.header("📊 Dash from Plotly")

        st.markdown("""
        **Dash** is a framework for building interactive web applications with Python.
        It's built on top of Plotly, Flask, and React.js.

        ### Key Features:
        - 🚀 **Pure Python** - No JavaScript required
        - 📊 **Interactive dashboards** - Real-time updates
        - 🎨 **Custom components** - Build complex UIs
        - 🔄 **Callbacks** - Connect inputs to outputs
        - 📱 **Responsive** - Mobile-friendly layouts

        ### Use Cases:
        - Business intelligence dashboards
        - Real-time monitoring systems
        - Data exploration tools
        - Machine learning model interfaces
        - Financial analysis platforms
        """)

        st.info("[Dash Dashboard Example](https://plotly.com/examples/)")

        st.code(
            """
# ========== BASIC DASH APP ==========
print('='*60)
print('BASIC DASH APPLICATION')
print('='*60)

# Installation:
# pip install dash dash-bootstrap-components

from dash import Dash, html, dcc, Input, Output, callback
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

# Initialize the app
app = Dash(__name__)

# Create sample data
df = pd.DataFrame({
    'Category': ['A', 'B', 'C', 'D', 'E'] * 10,
    'Value': np.random.randint(10, 100, 50),
    'Date': pd.date_range('2024-01-01', periods=50, freq='D')
})

# App layout
app.layout = html.Div([
    html.H1('My First Dash App', style={'textAlign': 'center', 'color': '#2E86AB'}),

    html.Div([
        html.Label('Select Category:'),
        dcc.Dropdown(
            id='category-dropdown',
            options=[{'label': cat, 'value': cat} for cat in df['Category'].unique()],
            value='A',
            style={'width': '50%'}
        )
    ], style={'padding': '20px'}),

    dcc.Graph(id='bar-chart'),

    html.Hr(),

    dcc.Graph(id='line-chart')
])

# Callbacks
@callback(
    Output('bar-chart', 'figure'),
    Output('line-chart', 'figure'),
    Input('category-dropdown', 'value')
)
def update_graphs(selected_category):
    # Filter data
    filtered_df = df[df['Category'] == selected_category]

    # Create bar chart
    bar_fig = px.bar(filtered_df, x='Date', y='Value',
                     title=f'Values for Category {selected_category}')

    # Create line chart
    line_fig = px.line(filtered_df, x='Date', y='Value',
                       title=f'Trend for Category {selected_category}')

    return bar_fig, line_fig

# Run the app
if __name__ == '__main__':
    app.run_server(debug=True)

# ========== DASHBOARD WITH MULTIPLE COMPONENTS ==========
print('\\n' + '='*60)
print('COMPREHENSIVE DASHBOARD')
print('='*60)

import dash_bootstrap_components as dbc

# Create app with Bootstrap theme
app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

# Sample data
np.random.seed(42)
df_sales = pd.DataFrame({
    'Date': pd.date_range('2024-01-01', periods=100, freq='D'),
    'Sales': np.cumsum(np.random.randn(100)) + 100,
    'Expenses': np.cumsum(np.random.randn(100)) + 80,
    'Region': np.random.choice(['North', 'South', 'East', 'West'], 100),
    'Product': np.random.choice(['Product A', 'Product B', 'Product C'], 100)
})

# App layout
app.layout = dbc.Container([
    dbc.Row([
        dbc.Col([
            html.H1('Sales Dashboard', className='text-center text-primary mb-4')
        ], width=12)
    ]),

    # KPI Cards
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4('Total Sales', className='card-title'),
                    html.H2(f'${df_sales["Sales"].sum():,.0f}',
                           className='text-success'),
                    html.P('↑ 12.5% from last month', className='text-muted')
                ])
            ], color='light')
        ], width=3),

        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4('Total Expenses', className='card-title'),
                    html.H2(f'${df_sales["Expenses"].sum():,.0f}',
                           className='text-danger'),
                    html.P('↓ 5.2% from last month', className='text-muted')
                ])
            ], color='light')
        ], width=3),

        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4('Profit', className='card-title'),
                    html.H2(f'${(df_sales["Sales"] - df_sales["Expenses"]).sum():,.0f}',
                           className='text-info'),
                    html.P('↑ 8.1% from last month', className='text-muted')
                ])
            ], color='light')
        ], width=3),

        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4('Avg Transaction', className='card-title'),
                    html.H2(f'${df_sales["Sales"].mean():,.0f}',
                           className='text-warning'),
                    html.P('↑ 3.7% from last month', className='text-muted')
                ])
            ], color='light')
        ], width=3)
    ], className='mb-4'),

    # Filters
    dbc.Row([
        dbc.Col([
            html.Label('Select Date Range:', className='fw-bold'),
            dcc.DatePickerRange(
                id='date-range',
                start_date=df_sales['Date'].min(),
                end_date=df_sales['Date'].max(),
                display_format='YYYY-MM-DD'
            )
        ], width=4),

        dbc.Col([
            html.Label('Select Region:', className='fw-bold'),
            dcc.Dropdown(
                id='region-filter',
                options=[{'label': 'All', 'value': 'All'}] +
                        [{'label': r, 'value': r} for r in df_sales['Region'].unique()],
                value='All',
                clearable=False
            )
        ], width=4),

        dbc.Col([
            html.Label('Select Product:', className='fw-bold'),
            dcc.Dropdown(
                id='product-filter',
                options=[{'label': 'All', 'value': 'All'}] +
                        [{'label': p, 'value': p} for p in df_sales['Product'].unique()],
                value='All',
                clearable=False
            )
        ], width=4)
    ], className='mb-4'),

    # Charts
    dbc.Row([
        dbc.Col([
            dcc.Graph(id='sales-trend')
        ], width=8),

        dbc.Col([
            dcc.Graph(id='region-pie')
        ], width=4)
    ], className='mb-4'),

    dbc.Row([
        dbc.Col([
            dcc.Graph(id='product-bar')
        ], width=6),

        dbc.Col([
            dcc.Graph(id='scatter-plot')
        ], width=6)
    ]),

    # Data table
    dbc.Row([
        dbc.Col([
            html.H3('Recent Transactions', className='mt-4 mb-3'),
            html.Div(id='data-table')
        ], width=12)
    ])

], fluid=True, style={'backgroundColor': '#f8f9fa', 'padding': '20px'})

# Callbacks
@callback(
    Output('sales-trend', 'figure'),
    Output('region-pie', 'figure'),
    Output('product-bar', 'figure'),
    Output('scatter-plot', 'figure'),
    Output('data-table', 'children'),
    Input('date-range', 'start_date'),
    Input('date-range', 'end_date'),
    Input('region-filter', 'value'),
    Input('product-filter', 'value')
)
def update_dashboard(start_date, end_date, region, product):
    # Filter data
    filtered_df = df_sales[
        (df_sales['Date'] >= start_date) &
        (df_sales['Date'] <= end_date)
    ]

    if region != 'All':
        filtered_df = filtered_df[filtered_df['Region'] == region]
    if product != 'All':
        filtered_df = filtered_df[filtered_df['Product'] == product]

    # Sales trend
    sales_fig = go.Figure()
    sales_fig.add_trace(go.Scatter(
        x=filtered_df['Date'],
        y=filtered_df['Sales'],
        name='Sales',
        line=dict(color='#2E86AB', width=3)
    ))
    sales_fig.add_trace(go.Scatter(
        x=filtered_df['Date'],
        y=filtered_df['Expenses'],
        name='Expenses',
        line=dict(color='#E63946', width=3)
    ))
    sales_fig.update_layout(
        title='Sales vs Expenses Trend',
        hovermode='x unified',
        height=400
    )

    # Region pie chart
    region_data = filtered_df.groupby('Region')['Sales'].sum().reset_index()
    pie_fig = px.pie(region_data, values='Sales', names='Region',
                     title='Sales by Region',
                     hole=0.4)
    pie_fig.update_layout(height=400)

    # Product bar chart
    product_data = filtered_df.groupby('Product')['Sales'].sum().reset_index()
    bar_fig = px.bar(product_data, x='Product', y='Sales',
                     title='Sales by Product',
                     color='Sales',
                     color_continuous_scale='Blues')
    bar_fig.update_layout(height=400)

    # Scatter plot
    scatter_fig = px.scatter(filtered_df, x='Sales', y='Expenses',
                            color='Region',
                            size='Sales',
                            title='Sales vs Expenses by Region',
                            hover_data=['Product'])
    scatter_fig.update_layout(height=400)

    # Data table
    table = dbc.Table.from_dataframe(
        filtered_df.tail(10)[['Date', 'Sales', 'Expenses', 'Region', 'Product']],
        striped=True,
        bordered=True,
        hover=True,
        responsive=True
    )

    return sales_fig, pie_fig, bar_fig, scatter_fig, table

# Run app
if __name__ == '__main__':
    app.run_server(debug=True, port=8050)

# ========== REAL-TIME UPDATING DASHBOARD ==========
print('\\n' + '='*60)
print('REAL-TIME DASHBOARD WITH INTERVALS')
print('='*60)

from datetime import datetime

app = Dash(__name__)

app.layout = html.Div([
    html.H1('Real-Time Data Dashboard', style={'textAlign': 'center'}),

    html.Div([
        html.H2(id='live-time'),
        dcc.Graph(id='live-graph'),
        dcc.Interval(
            id='interval-component',
            interval=1000,  # Update every second
            n_intervals=0
        )
    ])
])

# Store data in global variable (in production, use a database)
live_data = {'time': [], 'value': []}

@callback(
    Output('live-time', 'children'),
    Output('live-graph', 'figure'),
    Input('interval-component', 'n_intervals')
)
def update_live_data(n):
    # Add new data point
    current_time = datetime.now()
    new_value = np.random.randn()

    live_data['time'].append(current_time)
    live_data['value'].append(new_value)

    # Keep only last 50 points
    if len(live_data['time']) > 50:
        live_data['time'] = live_data['time'][-50:]
        live_data['value'] = live_data['value'][-50:]

    # Create figure
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=live_data['time'],
        y=live_data['value'],
        mode='lines+markers',
        name='Live Data',
        line=dict(color='#2E86AB', width=2)
    ))

    fig.update_layout(
        title='Real-Time Data Stream',
        xaxis_title='Time',
        yaxis_title='Value',
        hovermode='x unified',
        height=500
    )

    time_str = f'Current Time: {current_time.strftime("%Y-%m-%d %H:%M:%S")}'

    return time_str, fig

if __name__ == '__main__':
    app.run_server(debug=True)

print('\\n✅ Dash applications created!')
print('Run with: python your_app_name.py')
print('Then open: http://127.0.0.1:8050 in your browser')
        """,
            language="python",
        )

        st.success(
            "✅ **Production Tip**: Deploy Dash apps to Heroku, AWS, or Google Cloud for public access!"
        )
        st.warning(
            "⚠️ **Installation**: Run `pip install dash dash-bootstrap-components` to get started!"
        )

    # -------------------- Streamlit Mastering --------------------
    elif st.session_state.current_topic == "Streamlit Mastering":
        st.header("🚀 Streamlit Mastering")

        st.markdown("""
        **Streamlit** is the fastest way to build and share data apps. Turn Python scripts
        into interactive web apps in minutes!

        ### Why Streamlit?
        - ⚡ **Fastest Development** - Pure Python, no frontend knowledge needed
        - 🎨 **Beautiful UI** - Automatic, responsive layouts
        - 🔄 **Live Updates** - Hot reloading during development
        - 📊 **Native Chart Support** - Built-in plotting with Plotly, Matplotlib, Altair
        - 🎯 **Simple State Management** - st.session_state for persistence
        - 🚀 **Easy Deployment** - One-click deploy to Streamlit Cloud

        ### Core Concepts:
        - **Widgets**: Interactive components (`buttons`, `sliders`, `inputs`)
        - **Layouts**: `Columns`, `expanders`, `tabs`, `sidebar`
        - **State Management**: `session_state` for data persistence
        - **Caching**: `@st.cache_data` for performance
        - **Pages**: Multi-page apps with `st.navigation`
        """)

        st.code(
            """
# ========== BASIC STREAMLIT APP ==========
# File: app.py
# Installation: pip install streamlit
# Run with: streamlit run app.py

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ========== PAGE CONFIGURATION ==========
st.set_page_config(
    page_title='Streamlit Mastery',
    page_icon='🚀',
    layout='wide',  # or 'centered'
    initial_sidebar_state='expanded'
)

# ========== TITLE AND TEXT ==========
st.title('🚀 Streamlit Mastery Guide')
st.header('Complete Streamlit Tutorial')
st.subheader('Learn Everything About Streamlit')

st.write('This is regular text using st.write()')
st.markdown('**Bold text** and *italic text* with markdown')
st.markdown('## You can use markdown headers')

st.text('Fixed-width text for code snippets')
st.caption('Small caption text')

st.latex(r'E = mc^2')

st.code('''
def hello():
    print("Hello, Streamlit!")
''', language='python')

# ========== WIDGETS ==========
st.header('Interactive Widgets')

col1, col2 = st.columns(2)

with col1:
    # Button
    if st.button('Click Me!'):
        st.success('Button clicked!')

    # Checkbox
    agree = st.checkbox('I agree')
    if agree:
        st.write('Thank you for agreeing!')

    # Radio buttons
    choice = st.radio('Choose one:', ['Option 1', 'Option 2', 'Option 3'])
    st.write(f'You selected: {choice}')

    # Selectbox (dropdown)
    option = st.selectbox('Select an option:', ['A', 'B', 'C', 'D'])
    st.write(f'Selected: {option}')

    # Multiselect
    options = st.multiselect('Choose multiple:', ['Red', 'Green', 'Blue', 'Yellow'])
    st.write(f'Selected: {options}')

with col2:
    # Slider
    age = st.slider('Select your age', 0, 100, 25)
    st.write(f'Age: {age}')

    # Range slider
    range_values = st.slider('Select a range', 0.0, 100.0, (25.0, 75.0))
    st.write(f'Range: {range_values}')

    # Number input
    number = st.number_input('Enter a number', min_value=0, max_value=100, value=50)
    st.write(f'Number: {number}')

    # Text input
    name = st.text_input('Enter your name', 'John Doe')
    st.write(f'Hello, {name}!')

    # Text area
    text = st.text_area('Enter text', 'Type here...')
    st.write(f'You wrote: {text[:50]}...')

# ========== DATE AND TIME ==========
st.header('Date and Time Widgets')

col1, col2, col3 = st.columns(3)

with col1:
    date = st.date_input('Select a date')
    st.write(f'Date: {date}')

with col2:
    time = st.time_input('Select a time')
    st.write(f'Time: {time}')

with col3:
    # Color picker
    color = st.color_picker('Pick a color', '#00f900')
    st.write(f'Color: {color}')

# ========== FILE UPLOADER ==========
st.header('File Upload')

uploaded_file = st.file_uploader('Choose a CSV file', type='csv')
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write('File uploaded successfully!')
    st.dataframe(df.head())
    st.download_button(
        label='Download processed data',
        data=df.to_csv(index=False),
        file_name='processed_data.csv',
        mime='text/csv'
    )

# ========== DATA DISPLAY ==========
st.header('Displaying Data')

# Create sample data
df_sample = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 28],
    'Salary': [70000, 80000, 75000, 85000],
    'Department': ['IT', 'HR', 'IT', 'Finance']
})

# Display dataframe
st.write('**DataFrame:**')
st.dataframe(df_sample, use_container_width=True)

# Static table
st.write('**Static Table:**')
st.table(df_sample)

# Metrics
col1, col2, col3 = st.columns(3)
col1.metric('Average Salary', f'${df_sample["Salary"].mean():,.0f}', '+12%')
col2.metric('Total Employees', len(df_sample), '-2')
col3.metric('Avg Age', f'{df_sample["Age"].mean():.1f}', '+1.2')

# JSON
st.write('**JSON Display:**')
st.json({'name': 'Alice', 'age': 25, 'city': 'New York'})

# ========== CHARTS ==========
st.header('Data Visualization')

# Sample data for charts
chart_data = pd.DataFrame({
    'x': range(100),
    'y': np.cumsum(np.random.randn(100))
})

tab1, tab2, tab3 = st.tabs(['Line Chart', 'Bar Chart', 'Plotly'])

with tab1:
    st.line_chart(chart_data.set_index('x'))

with tab2:
    bar_data = pd.DataFrame({
        'Category': ['A', 'B', 'C', 'D'],
        'Values': [23, 45, 56, 32]
    })
    st.bar_chart(bar_data.set_index('Category'))

with tab3:
    fig = px.scatter(df_sample, x='Age', y='Salary', color='Department',
                     size='Salary', hover_data=['Name'])
    st.plotly_chart(fig, use_container_width=True)

# ========== LAYOUTS ==========
st.header('Layout Options')

# Columns
st.subheader('Columns')
col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.write('Column 1 (narrow)')
with col2:
    st.write('Column 2 (wide)')
with col3:
    st.write('Column 3 (narrow)')

# Expander
st.subheader('Expander')
with st.expander('Click to expand'):
    st.write('Hidden content here!')
    st.image('https://via.placeholder.com/300x200')

# Container
st.subheader('Container')
container = st.container()
container.write('This is inside a container')
st.write('This is outside')
container.write('This appears above outside text')

# Empty placeholder
placeholder = st.empty()
placeholder.text('This will be replaced')

# ========== SIDEBAR ==========
st.sidebar.title('Sidebar')
st.sidebar.write('This is the sidebar')
sidebar_option = st.sidebar.selectbox('Choose:', ['Option 1', 'Option 2'])
st.sidebar.button('Sidebar Button')

if st.sidebar.checkbox('Show advanced options'):
    st.sidebar.slider('Advanced setting', 0, 100, 50)

# ========== SESSION STATE ==========
st.header('Session State (Data Persistence)')

# Initialize state
if 'counter' not in st.session_state:
    st.session_state.counter = 0

col1, col2, col3 = st.columns(3)

with col1:
    if st.button('Increment'):
        st.session_state.counter += 1

with col2:
    if st.button('Decrement'):
        st.session_state.counter -= 1

with col3:
    if st.button('Reset'):
        st.session_state.counter = 0

st.write(f'Counter: {st.session_state.counter}')

# Store complex data
if 'data' not in st.session_state:
    st.session_state.data = []

new_item = st.text_input('Add item to list:')
if st.button('Add'):
    st.session_state.data.append(new_item)

st.write('Stored items:', st.session_state.data)

# ========== CACHING ==========
st.header('Caching for Performance')

@st.cache_data  # Cache data
def load_data():
    # Simulates expensive computation
    import time
    time.sleep(2)  # Simulate delay
    return pd.DataFrame({
        'x': range(100),
        'y': np.random.randn(100)
    })

if st.button('Load Data (cached)'):
    with st.spinner('Loading data...'):
        cached_data = load_data()
        st.success('Data loaded!')
        st.dataframe(cached_data.head())

# ========== PROGRESS AND STATUS ==========
st.header('Progress Indicators')

if st.button('Show Progress'):
    progress_bar = st.progress(0)
    status_text = st.empty()

    for i in range(100):
        progress_bar.progress(i + 1)
        status_text.text(f'Progress: {i+1}%')
        import time
        time.sleep(0.01)

    st.balloons()  # Celebration!

# Spinner
with st.spinner('Processing...'):
    import time
    time.sleep(1)
st.success('Done!')

# Status messages
st.info('This is an info message')
st.success('This is a success message')
st.warning('This is a warning message')
st.error('This is an error message')

# ========== FORMS ==========
st.header('Forms')

with st.form('my_form'):
    st.write('Fill out this form:')
    name = st.text_input('Name')
    age = st.slider('Age', 0, 100, 25)
    email = st.text_input('Email')

    submitted = st.form_submit_button('Submit')
    if submitted:
        st.write(f'Name: {name}, Age: {age}, Email: {email}')

st.success('✅ You have mastered Streamlit!')
st.balloons()
        """,
            language="python",
        )

        st.success(
            "✅ **You're using Streamlit right now!** This entire course is built with Streamlit!"
        )
        st.info(
            "💡 **Quick Start**: Save any code block above as `app.py` and run `streamlit run app.py`!"
        )

        # Interactive demo
        st.markdown("---")
        st.subheader("🎮 Try Streamlit Widgets Live!")

        col1, col2 = st.columns(2)

        with col1:
            demo_name = st.text_input("Your Name:", "Streamlit User")
            demo_age = st.slider("Your Age:", 0, 100, 25)
            demo_color = st.color_picker("Favorite Color:", "#2E86AB")

        with col2:
            st.write(f"**Hello, {demo_name}!**")
            st.write(f"You are {demo_age} years old.")
            st.markdown(
                f'<div style="background-color: {demo_color}; padding: 20px; border-radius: 10px; color: white; text-align: center;"><b>Your favorite color!</b></div>',
                unsafe_allow_html=True,
            )

        if st.button("🎉 Celebrate!"):
            st.balloons()
            st.success("You're a Streamlit pro now! 🚀")

# Continue with remaining topics in next response due to length...

# st.markdown(
#     f'<div class="section-header">📚 {st.session_state.current_section}</div>',
#     unsafe_allow_html=True,
# )

# st.info("""
# ### Coming Soon!

# This section will be added in the next update. For now, you can explore the complete
# **Python Basics for Data Science** section which covers:

# - Introduction
# - Data Types (Lists, Tuples, Sets, Dictionaries)
# - String Operations
# - Control Structures (IF, FOR, WHILE, List Comprehensions)
# - Functions (Regular and Lambda)
# - Exception Handling
# - Object-Oriented Programming
# - File Operations
# - Pandas for Data Loading
# - NumPy Fundamentals

# Please let me know when you're ready to add content for the other sections!
# """)

# st.markdown("### 👈 Navigate to Python Basics")
# st.markdown(
#     "Use the sidebar to explore the available topics in the Python Basics section."
# )

# Footer
st.markdown("---")
st.markdown(
    """
<div style='text-align: center; color: #666; padding: 2rem;'>
    <p>💡 Practice regularly to master these concepts</p>
    <p>🚀 Happy Learning!</p>
</div>
""",
    unsafe_allow_html=True,
)
