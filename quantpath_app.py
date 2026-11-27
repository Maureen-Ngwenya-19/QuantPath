
import flet as ft


# =====================================================
# QUANTPATH
# Discover Your Future in Quantitative Finance
# =====================================================

NAVY = "#0B132B"
DARK = "#111C36"
CARD = "#1B2947"
GREEN = "#10B981"
TEAL = "#14B8A6"
GOLD = "#F5C451"
WHITE = "#F8FAFC"
GREY = "#AAB7CC"
RED = "#F87171"


def main(page: ft.Page):

    # -------------------------------------------------
    # PAGE SETTINGS
    # -------------------------------------------------

    page.title = "QuantPath | Quantitative Finance"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = NAVY
    page.padding = 0
    page.scroll = ft.ScrollMode.AUTO
    page.window.width = 1200
    page.window.height = 900
    page.window.min_width = 350
    page.window.min_height = 600

    # -------------------------------------------------
    # REUSABLE COMPONENTS
    # -------------------------------------------------

    def heading(title, subtitle):
        return ft.Column(
            controls=[
                ft.Text(
                    title,
                    size=25,
                    weight=ft.FontWeight.BOLD,
                    color=WHITE,
                ),
                ft.Text(
                    subtitle,
                    size=14,
                    color=GREY,
                ),
            ],
            spacing=5,
        )

    def action_button(label, callback, color=GREEN):
        return ft.Button(
            content=ft.Text(
                label,
                weight=ft.FontWeight.BOLD,
            ),
            on_click=callback,
            style=ft.ButtonStyle(
                bgcolor={
                    ft.ControlState.DEFAULT: color,
                    ft.ControlState.HOVERED: TEAL,
                    ft.ControlState.PRESSED: GOLD,
                },
                color={
                    ft.ControlState.DEFAULT: NAVY,
                    ft.ControlState.HOVERED: WHITE,
                    ft.ControlState.PRESSED: NAVY,
                },
                elevation={
                    ft.ControlState.DEFAULT: 2,
                    ft.ControlState.HOVERED: 8,
                    ft.ControlState.PRESSED: 1,
                },
                padding=18,
                animation_duration=250,
            ),
        )

    def make_card(title, description, accent=GREEN):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(
                        title,
                        size=18,
                        weight=ft.FontWeight.BOLD,
                        color=accent,
                    ),
                    ft.Text(
                        description,
                        size=14,
                        color=WHITE,
                    ),
                ],
                spacing=10,
            ),
            bgcolor=CARD,
            padding=20,
            border_radius=15,
            width=340,
            border=ft.Border.all(1, "#30415F"),
        )

    def section(title, subtitle, controls):
        return ft.Container(
            content=ft.Column(
                controls=[
                    heading(title, subtitle),
                    *controls,
                ],
                spacing=18,
            ),
            padding=24,
            bgcolor=DARK,
            border_radius=18,
        )

    def text_field(label, hint, multiline=False):
        return ft.TextField(
            label=label,
            hint_text=hint,
            multiline=multiline,
            min_lines=1,
            max_lines=3 if multiline else 1,
            color=WHITE,
            border_color=GREY,
            focused_border_color=TEAL,
            label_style=ft.TextStyle(color=GREY),
            bgcolor=CARD,
            border_radius=10,
        )

    def card_row(cards):
        return ft.Row(
            controls=cards,
            spacing=15,
            wrap=True,
            vertical_alignment=ft.CrossAxisAlignment.STRETCH,
        )

    # -------------------------------------------------
    # RESULT MESSAGES
    # -------------------------------------------------

    profile_result = ft.Text(
        "",
        size=14,
        color=GREEN,
    )

    career_result = ft.Text(
        "",
        size=15,
        color=GREEN,
    )

    knowledge_result = ft.Text(
        "",
        size=15,
        color=GOLD,
    )

    # =================================================
    # 1. PERSONAL PROFILE
    # =================================================

    name_input = text_field(
        "Full Name",
        "Enter your full name",
    )

    email_input = text_field(
        "Email Address",
        "example@email.com",
    )

    age_input = text_field(
        "Age",
        "Enter your age",
    )

    education_input = text_field(
        "Education Level",
        "e.g. Higher Certificate, Diploma or Degree",
    )

    interest_input = text_field(
        "Career Interest",
        "e.g. Data Science, Trading or Programming",
    )

    def save_profile(e):

        name = (name_input.value or "").strip()
        email = (email_input.value or "").strip()
        age = (age_input.value or "").strip()
        education = (education_input.value or "").strip()
        interest = (interest_input.value or "").strip()

        if not all([name, email, age, education, interest]):
            profile_result.value = (
                "Please complete all your personal details."
            )
            profile_result.color = RED
            page.update()
            return

        if "@" not in email or "." not in email.split("@")[-1]:
            profile_result.value = "Please enter a valid email address."
            profile_result.color = RED
            page.update()
            return

        try:
            age_number = int(age)

            if age_number < 1 or age_number > 120:
                raise ValueError

        except ValueError:
            profile_result.value = "Please enter a valid age."
            profile_result.color = RED
            page.update()
            return

        profile_result.value = (
            "YOUR PROFILE HAS BEEN CREATED!\n\n"
            f"Name: {name}\n"
            f"Email: {email}\n"
            f"Age: {age_number}\n"
            f"Education: {education}\n"
            f"Career Interest: {interest}\n\n"
            "Welcome to QuantPath. Start exploring your future!"
        )

        profile_result.color = GREEN
        page.update()

    profile_section = section(
        "Create Your QuantPath Profile",
        "Tell us about yourself so you can begin your career discovery journey.",
        [
            name_input,
            email_input,
            age_input,
            education_input,
            interest_input,
            action_button(
                "Create My Profile",
                save_profile,
                GREEN,
            ),
            ft.Container(
                content=profile_result,
                bgcolor=CARD,
                padding=15,
                border_radius=12,
            ),
        ],
    )

    # =================================================
    # 2. CAREER EXPLORATION
    # =================================================

    career_section = section(
        "Explore Quantitative Finance Careers",
        "Discover career paths that combine mathematics, finance and technology.",
        [
            card_row([
                make_card(
                    "01 | Quantitative Researcher",
                    "Develop mathematical and statistical models "
                    "to understand financial markets. Research investment "
                    "strategies and test financial theories.",
                    GREEN,
                ),
                make_card(
                    "02 | Quantitative Trader",
                    "Use mathematical models, market information "
                    "and trading strategies to make financial decisions.",
                    GOLD,
                ),
            ]),
            card_row([
                make_card(
                    "03 | Quantitative Developer",
                    "Build financial software, algorithms and "
                    "automated systems using programming languages "
                    "such as Python and C++.",
                    TEAL,
                ),
                make_card(
                    "04 | Quantitative Risk Analyst",
                    "Analyse financial uncertainty, measure risk "
                    "and help organisations manage potential losses.",
                    RED,
                ),
            ]),
            card_row([
                make_card(
                    "05 | Quantitative Data Scientist",
                    "Use data analysis, statistics and machine learning "
                    "to discover patterns and make predictions.",
                    GREEN,
                ),
            ]),
        ],
    )

    # =================================================
    # 3. SKILLS DEVELOPMENT
    # =================================================

    skills_section = section(
        "Skills You Can Develop",
        "Learn about the technical skills used in quantitative finance.",
        [
            card_row([
                make_card(
                    "Mathematics",
                    "Algebra, calculus, linear algebra, mathematical "
                    "reasoning and optimisation.",
                ),
                make_card(
                    "Statistics",
                    "Probability, distributions, hypothesis testing, "
                    "correlation and statistical modelling.",
                ),
            ]),
            card_row([
                make_card(
                    "Programming",
                    "Python, NumPy, pandas, algorithms and "
                    "data structures.",
                    TEAL,
                ),
                make_card(
                    "Financial Knowledge",
                    "Financial markets, investment strategies, "
                    "portfolio analysis and risk management.",
                    GOLD,
                ),
            ]),
            card_row([
                make_card(
                    "Data Visualisation",
                    "Charts, dashboards, communicating insights "
                    "and interpreting financial information.",
                ),
                make_card(
                    "Machine Learning",
                    "Predictive modelling, model evaluation, "
                    "forecasting and pattern recognition.",
                    TEAL,
                ),
            ]),
        ],
    )

    # =================================================
    # 4. CAREER DISCOVERY QUIZ
    # =================================================

    career_questions = [
        (
            "1. Which activity interests you most?",
            "e.g. research, trading, programming, risk or data",
        ),
        (
            "2. What would you most enjoy working with?",
            "e.g. markets, mathematics, code or datasets",
        ),
        (
            "3. Which problem would you prefer to solve?",
            "e.g. predicting prices, building systems or measuring risk",
        ),
        (
            "4. Which skill would you most like to develop?",
            "e.g. statistics, finance, programming or machine learning",
        ),
        (
            "5. Which working environment appeals to you?",
            "e.g. research team, trading desk or software team",
        ),
    ]

    career_inputs = [
        text_field(question, hint)
        for question, hint in career_questions
    ]

    career_keywords = {
        "Quantitative Researcher": [
            "research", "mathematics", "statistics",
            "probability", "model", "predict",
        ],
        "Quantitative Trader": [
            "trading", "markets", "finance",
            "price", "investment", "trader",
        ],
        "Quantitative Developer": [
            "programming", "code", "software",
            "systems", "python", "developer",
        ],
        "Quantitative Risk Analyst": [
            "risk", "loss", "uncertainty",
            "exposure", "risk management",
        ],
        "Quantitative Data Scientist": [
            "data", "datasets", "machine learning",
            "analytics", "analysis", "visualisation",
        ],
    }

    career_descriptions = {
        "Quantitative Researcher":
            "You may enjoy developing mathematical models, "
            "studying financial markets and testing investment strategies.",

        "Quantitative Trader":
            "You may enjoy financial markets, trading strategies, "
            "market movements and data-informed decisions.",

        "Quantitative Developer":
            "You may enjoy programming, building financial software, "
            "automating systems and implementing mathematical models.",

        "Quantitative Risk Analyst":
            "You may enjoy measuring financial risk, analysing "
            "uncertainty and helping organisations make informed decisions.",

        "Quantitative Data Scientist":
            "You may enjoy analysing large datasets, machine learning, "
            "data visualisation and financial forecasting.",
    }

    def calculate_career(e):

        scores = {
            career: 0
            for career in career_keywords
        }

        answers = [
            (field.value or "").lower().strip()
            for field in career_inputs
        ]

        if not any(answers):
            career_result.value = "Please answer at least one question."
            page.update()
            return

        for answer in answers:
            for career, keywords in career_keywords.items():
                if any(word in answer for word in keywords):
                    scores[career] += 1

        best_career = max(scores, key=scores.get)

        career_result.value = (
            f"YOUR SUGGESTED CAREER: {best_career}\n\n"
            f"{career_descriptions[best_career]}\n\n"
            f"Keyword matches: {scores[best_career]} out of 5.\n\n"
            "This is an introductory suggestion based on your written "
            "answers, not a formal career assessment."
        )

        page.update()

    career_quiz_section = section(
        "Discover Your Career Path",
        "Answer the questions to receive a suggested quantitative finance career.",
        [
            *career_inputs,
            action_button(
                "Discover My Career",
                calculate_career,
                GREEN,
            ),
            ft.Container(
                content=career_result,
                bgcolor=CARD,
                padding=18,
                border_radius=12,
            ),
        ],
    )

    # =================================================
    # 5. QUANTITATIVE FINANCE KNOWLEDGE QUIZ
    # =================================================

    knowledge_questions = [
        (
            "1. What is quantitative finance?",
            ["mathematics", "statistics", "computing"],
        ),
        (
            "2. Which Python library is commonly used for numerical calculations?",
            ["numpy"],
        ),
        (
            "3. What does standard deviation measure?",
            ["spread", "variation", "dispersion"],
        ),
        (
            "4. What is probability?",
            ["likelihood", "chance", "possibility"],
        ),
        (
            "5. What is time-series analysis?",
            ["over time", "time"],
        ),
        (
            "6. What is backtesting?",
            ["historical data", "past data", "history"],
        ),
        (
            "7. What is risk management?",
            ["risk", "uncertainty", "loss"],
        ),
    ]

    knowledge_inputs = [
        text_field(
            question,
            "Type your answer here",
        )
        for question, keywords in knowledge_questions
    ]

    def mark_knowledge_quiz(e):

        score = 0
        total = len(knowledge_questions)

        for index, (question, keywords) in enumerate(
            knowledge_questions
        ):
            answer = (
                knowledge_inputs[index].value or ""
            ).lower().strip()

            if any(word in answer for word in keywords):
                score += 1

        percentage = (score / total) * 100

        if percentage >= 80:
            feedback = (
                "Excellent work! You have a strong starting foundation."
            )
        elif percentage >= 50:
            feedback = (
                "Good effort! Continue developing your quantitative skills."
            )
        else:
            feedback = (
                "Keep learning! Review the concepts and try again."
            )

        knowledge_result.value = (
            f"YOUR RESULT: {score}/{total}\n"
            f"Percentage: {percentage:.0f}%\n\n"
            f"{feedback}"
        )

        page.update()

    knowledge_quiz_section = section(
        "Test Your Quantitative Finance Knowledge",
        "Complete these seven questions to test your understanding.",
        [
            *knowledge_inputs,
            action_button(
                "Submit Knowledge Quiz",
                mark_knowledge_quiz,
                GOLD,
            ),
            ft.Container(
                content=knowledge_result,
                bgcolor=CARD,
                padding=18,
                border_radius=12,
            ),
        ],
    )

    # =================================================
    # 6. LEARNING ROADMAP
    # =================================================

    roadmap_section = section(
        "Your QuantPath Learning Roadmap",
        "Follow these steps to start building your quantitative finance skills.",
        [
            make_card(
                "STEP 01 | Build Your Foundation",
                "Study algebra, probability, statistics, "
                "mathematical reasoning and financial concepts.",
                GREEN,
            ),
            make_card(
                "STEP 02 | Learn Python",
                "Practise Python programming, NumPy, pandas "
                "and data visualisation.",
                TEAL,
            ),
            make_card(
                "STEP 03 | Explore Financial Data",
                "Work with historical financial data, returns, "
                "market trends and volatility.",
                GOLD,
            ),
            make_card(
                "STEP 04 | Build Projects",
                "Create a portfolio analysis, forecasting model "
                "or simple trading backtesting project.",
                GREEN,
            ),
            make_card(
                "STEP 05 | Choose Your Specialisation",
                "Explore quantitative trading, research, "
                "development, risk analysis and data science.",
                TEAL,
            ),
        ],
    )

    # =================================================
    # 7. FOOTER
    # =================================================

    footer = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "QUANTPATH",
                    size=26,
                    weight=ft.FontWeight.BOLD,
                    color=GREEN,
                ),
                ft.Text(
                    "Discover your potential. Develop your skills. "
                    "Build your future.",
                    color=GREY,
                    size=14,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    "Educational Project | Quantitative Finance",
                    color=GREY,
                    size=12,
                ),
                ft.Text(
                    "LEARN  •  EXPLORE  •  GROW",
                    color=GOLD,
                    size=12,
                    weight=ft.FontWeight.BOLD,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
        ),
        padding=30,
        bgcolor=DARK,
        border_radius=15,
    )

    # =================================================
    # 8. HEADER
    # =================================================

    header = ft.Container(
        content=ft.Row(
            controls=[
                ft.Column(
                    controls=[
                        ft.Text(
                            "QUANTPATH",
                            size=27,
                            weight=ft.FontWeight.BOLD,
                            color=GREEN,
                        ),
                        ft.Text(
                            "DISCOVER YOUR FUTURE IN QUANTITATIVE FINANCE",
                            size=10,
                            color=GREY,
                        ),
                    ],
                    spacing=3,
                ),
                ft.Container(expand=True),
                ft.Text(
                    "LEARN • EXPLORE • GROW",
                    color=GOLD,
                    size=12,
                    weight=ft.FontWeight.BOLD,
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        ),
        padding=25,
        bgcolor=DARK,
    )

    # =================================================
    # 9. HERO SECTION
    # =================================================

    hero = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "Your future in finance starts here.",
                    size=34,
                    weight=ft.FontWeight.BOLD,
                    color=WHITE,
                ),
                ft.Text(
                    "Explore quantitative finance careers, discover "
                    "your interests and test your knowledge of "
                    "mathematics, statistics, programming and finance.",
                    size=16,
                    color=GREY,
                ),
                ft.Row(
                    controls=[
                        ft.Container(
                            content=ft.Text(
                                "CAREER DISCOVERY",
                                color=NAVY,
                                weight=ft.FontWeight.BOLD,
                            ),
                            bgcolor=GREEN,
                            padding=12,
                            border_radius=8,
                        ),
                        ft.Container(
                            content=ft.Text(
                                "SKILLS DEVELOPMENT",
                                color=NAVY,
                                weight=ft.FontWeight.BOLD,
                            ),
                            bgcolor=GOLD,
                            padding=12,
                            border_radius=8,
                        ),
                    ],
                    wrap=True,
                ),
            ],
            spacing=18,
        ),
        padding=30,
        bgcolor=CARD,
        border_radius=20,
    )

    # =================================================
    # 10. COMPLETE ONE-PAGE APPLICATION
    # =================================================

    page.add(
        ft.Column(
            controls=[
                header,
                ft.Container(
                    content=ft.Column(
                        controls=[
                            hero,
                            profile_section,
                            career_section,
                            skills_section,
                            career_quiz_section,
                            knowledge_quiz_section,
                            roadmap_section,
                            footer,
                        ],
                        spacing=25,
                    ),
                    padding=25,
                ),
            ],
            spacing=0,
        )
    )


# =====================================================
# START APPLICATION
# =====================================================

ft.run(main)
