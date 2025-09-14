from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
import random

# Function to generate pre-algebra problems
def generate_pre_algebra_problems(topic, count=10):
    problems = []
    answers = []
    seen_problems = set()
    units = ["cm", "in", "ft"]
    while len(problems) < count:
        if topic == "equations":
            a = random.randint(1, 20)
            sign = random.choice(["+", "-"])
            if sign == "+":
                b = random.randint(1, 20)
                c = a * random.randint(1, 20) + b
                prob = f"Solve for x: {a if a != 1 else ''}x {sign} {b} = {c}"
                ans = str((c - b) // a)
            else:
                b = random.randint(1, 20)
                c = a * random.randint(1, 20) - b
                prob = f"Solve for x: {a if a != 1 else ''}x {sign} {b} = {c}"
                ans = str((c + b) // a)
        elif topic == "inequalities":
            a = random.randint(1, 20)
            sign = random.choice(["+", "-"])
            if sign == "+":
                b = random.randint(1, 20)
                c = a * random.randint(1, 20) + b
                comparison = random.choice(['<', '>'])
                prob = f"Solve for x: {a if a != 1 else ''}x {sign} {b} {comparison} {c}"
                if comparison == '<':
                    ans = f"x < {(c - b) // a}"
                else:
                    ans = f"x > {(c - b) // a}"
            else:
                b = random.randint(1, 20)
                c = a * random.randint(1, 20) - b
                comparison = random.choice(['<', '>'])
                prob = f"Solve for x: {a if a != 1 else ''}x {sign} {b} {comparison} {c}"
                if comparison == '<':
                    ans = f"x < {(c + b) // a}"
                else:
                    ans = f"x > {(c + b) // a}"
        elif topic == "order_of_operations":
            a, b, c = random.randint(1, 10), random.randint(1, 10), random.randint(1, 10)
            op = random.choice(["×", "÷"])
            if op == "×":
                prob = f"Simplify: {a} + ({b} {op} {c}) - {a} ="
                ans = str(b * c)
            else:
                while b % c != 0 or c == 0:
                    b, c = random.randint(1, 10), random.randint(1, 10)
                prob = f"Simplify: {a} + ({b} {op} {c}) - {a} ="
                ans = str(b // c)
        elif topic == "mixed_review":
            topics = ["equations", "inequalities", "order_of_operations"]
            sub_topic = random.choice(topics)
            if sub_topic == "equations":
                a = random.randint(1, 20)
                sign = random.choice(["+", "-"])
                if sign == "+":
                    b = random.randint(1, 20)
                    c = a * random.randint(1, 20) + b
                    prob = f"Solve: {a if a != 1 else ''}x {sign} {b} = {c}"
                    ans = str((c - b) // a)
                else:
                    b = random.randint(1, 20)
                    c = a * random.randint(1, 20) - b
                    prob = f"Solve: {a if a != 1 else ''}x {sign} {b} = {c}"
                    ans = str((c + b) // a)
            elif sub_topic == "inequalities":
                a = random.randint(1, 20)
                sign = random.choice(["+", "-"])
                if sign == "+":
                    b = random.randint(1, 20)
                    c = a * random.randint(1, 20) + b
                    comparison = random.choice(['<', '>'])
                    prob = f"Solve: {a if a != 1 else ''}x {sign} {b} {comparison} {c}"
                    if comparison == '<':
                        ans = f"x < {(c - b) // a}"
                    else:
                        ans = f"x > {(c - b) // a}"
                else:
                    b = random.randint(1, 20)
                    c = a * random.randint(1, 20) - b
                    comparison = random.choice(['<', '>'])
                    prob = f"Solve: {a if a != 1 else ''}x {sign} {b} {comparison} {c}"
                    if comparison == '<':
                        ans = f"x < {(c + b) // a}"
                    else:
                        ans = f"x > {(c + b) // a}"
            elif sub_topic == "order_of_operations":
                a, b, c = random.randint(1, 10), random.randint(1, 10), random.randint(1, 10)
                op = random.choice(["×", "÷"])
                if op == "×":
                    prob = f"Evaluate: {a} + ({b} {op} {c}) - {a} ="
                    ans = str(b * c)
                else:
                    while b % c != 0 or c == 0:
                        b, c = random.randint(1, 10), random.randint(1, 10)
                    prob = f"Evaluate: {a} + ({b} {op} {c}) - {a} ="
                    ans = str(b // c)
        if prob not in seen_problems:
            seen_problems.add(prob)
            problems.append(prob)
            answers.append(ans)
    return problems, answers

# Function to draw a copyright page
def draw_copyright_page(c, page_num):
    c.setFont("Helvetica", 12)
    width, height = letter
    margin = 0.5 * inch
    c.drawCentredString(width / 2, height - 2 * inch, "Copyright © 2025 William Nagel")
    c.drawCentredString(width / 2, height - 2.5 * inch, "All rights reserved.")
    c.drawCentredString(width / 2, height - 3 * inch, "Published by William Nagel")
    c.drawCentredString(width / 2, margin, f"Page {page_num}")
    c.showPage()

# Function to draw a dedication page
def draw_dedication_page(c, page_num):
    c.setFont("Helvetica", 12)
    width, height = letter
    margin = 0.5 * inch
    c.drawCentredString(width / 2, height / 2, "To young mathematicians everywhere, may you explore pre-algebra with curiosity!")
    c.drawCentredString(width / 2, margin, f"Page {page_num}")
    c.showPage()

# Function to draw a table of contents page
def draw_table_of_contents_page(c, page_num):
    c.setFont("Helvetica", 12)
    width, height = letter
    margin = 0.5 * inch
    offset_x, offset_y = margin, height - 2 * inch
    right_x = width - margin
    c.drawCentredString(width / 2, offset_y, "Table of Contents")
    c.drawString(offset_x, offset_y - 50, "Equations Practice")
    c.drawRightString(right_x, offset_y - 50, "Pages 5–14")
    c.drawString(offset_x, offset_y - 70, "Inequalities Practice")
    c.drawRightString(right_x, offset_y - 70, "Pages 15–24")
    c.drawString(offset_x, offset_y - 90, "Order of Operations Practice")
    c.drawRightString(right_x, offset_y - 90, "Pages 25–34")
    c.drawString(offset_x, offset_y - 110, "Mixed Review")
    c.drawRightString(right_x, offset_y - 110, "Pages 35–44")
    c.drawString(offset_x, offset_y - 130, "Answer Key for Equations")
    c.drawRightString(right_x, offset_y - 130, "Pages 45–54")
    c.drawString(offset_x, offset_y - 150, "Answer Key for Inequalities")
    c.drawRightString(right_x, offset_y - 150, "Pages 55–64")
    c.drawString(offset_x, offset_y - 170, "Answer Key for Order of Operations")
    c.drawRightString(right_x, offset_y - 170, "Pages 65–74")
    c.drawString(offset_x, offset_y - 190, "Answer Key for Mixed Review")
    c.drawRightString(right_x, offset_y - 190, "Pages 75–84")
    c.drawCentredString(width / 2, margin, f"Page {page_num}")
    c.showPage()

# Function to draw an introduction page
def draw_introduction_page(c, page_num):
    c.setFont("Helvetica", 12)
    width, height = letter
    margin = 0.5 * inch
    offset_y = height - 2 * inch
    text = "Welcome to the Pre-Algebra Adventure Workbook! This book helps young learners master pre-algebra topics like equations, inequalities, and order of operations. Each section offers 10 pages of practice, followed by mixed review pages with challenges. Track your progress and enjoy the journey!"
    words = text.split()
    line = ""
    for word in words:
        test_line = f"{line} {word}".strip()
        if c.stringWidth(test_line, "Helvetica", 12) > width - 2 * margin:
            c.drawCentredString(width / 2, offset_y, line)
            offset_y -= 20
            line = word
        else:
            line = test_line
    if line:
        c.drawCentredString(width / 2, offset_y, line)
    c.drawCentredString(width / 2, margin, f"Page {page_num}")
    c.showPage()

# Function to draw a problem page
def draw_problem_page(c, title, problems, page_num, absolute_page):
    c.setFont("Helvetica", 12)
    width, height = letter
    margin = 0.5 * inch
    offset_x, offset_y = margin, height - margin
    c.drawString(offset_x, offset_y, title)
    c.drawString(offset_x, offset_y - 30, f"Page {page_num}")
    for i, prob in enumerate(problems):
        c.drawString(offset_x, offset_y - 50 - i * 50, f"{i+1}. {prob}")
    c.drawCentredString(width / 2, margin, f"Page {absolute_page}")
    c.showPage()

# Function to draw answer key for one topic
def draw_answer_page(c, title, answers_list, start_page):
    c.setFont("Helvetica", 12)
    width, height = letter
    margin = 0.5 * inch
    offset_x, offset_y = margin, height - margin
    c.drawString(offset_x, offset_y, f"Answer Key: {title}")
    for page_num, answers in enumerate(answers_list, 1):
        c.drawString(offset_x, offset_y - 30, f"Page {page_num}")
        for i, ans in enumerate(answers):
            c.drawString(offset_x + 20, offset_y - 50 - i * 50, f"{i+1}. {ans}")
        c.drawCentredString(width / 2, margin, f"Page {start_page + page_num - 1}")
        c.showPage()
    return start_page + len(answers_list)

# Main generation
c = canvas.Canvas("pre_algebra_workbook_interior.pdf", pagesize=letter)
answers_dict = {"Equations": [], "Inequalities": [], "Order of Operations": [], "Mixed Review": []}
riddles = [
    "I am the solution to 2x + 3 = 7", "I am x where 3x - 4 < 15",
    "I am 5 + (2 × 3) - 5 =", "I am 6 + (3 ÷ 2) - 6 =",
    "I am x where 4x - 1 = 9", "I am x where 2x + 5 > 11",
    "I am 8 + (4 ÷ 2) - 8 =", "I am x where 5x - 3 < 12",
    "I am the solution to 3x + 4 = 13", "I am x where 2x - 1 > 5"
]
riddle_answers = ["2", "x > 4", "6", "0", "2", "x < 3", "0", "x < 3", "3", "x > 3"]

# Front matter pages
draw_copyright_page(c, 1)
draw_dedication_page(c, 2)
draw_table_of_contents_page(c, 3)
draw_introduction_page(c, 4)

# Generate activity pages (10 per topic, 10 mixed review)
topics = ["Equations"] * 10 + ["Inequalities"] * 10 + ["Order of Operations"] * 10 + ["Mixed Review"] * 10
page_counts = {"Equations": 0, "Inequalities": 0, "Order of Operations": 0, "Mixed Review": 0}
absolute_page = 5
for i, topic in enumerate(topics):
    page_counts[topic] += 1
    page_num = page_counts[topic]
    problems, answers = generate_pre_algebra_problems(topic.lower().replace(" ", "_"))
    title = f"{topic} Practice" if topic != "Mixed Review" else f"Mixed Review {page_num}"
    if topic == "Mixed Review" and page_num <= 10:
        problems.append(riddles[page_num-1])
        answers.append(riddle_answers[page_num-1])
    draw_problem_page(c, title, problems, page_num, absolute_page)
    answers_dict[topic].append(answers)
    absolute_page += 1

# Generate answer key
absolute_page = 45
for topic in ["Equations", "Inequalities", "Order of Operations", "Mixed Review"]:
    absolute_page = draw_answer_page(c, topic, answers_dict[topic], absolute_page)

# Save the PDF
c.save()

print("Interior PDF generated: pre_algebra_workbook_interior.pdf")