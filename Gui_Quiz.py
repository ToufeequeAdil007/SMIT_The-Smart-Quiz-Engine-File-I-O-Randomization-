import random
import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
import os

class QuizGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Quiz Engine - Dashboard")
        self.root.geometry("1000x700")
        self.root.resizable(False, False)
        
        # Quiz data
        self.questions_file = 'questions.txt'
        self.leaderboard_file = 'leaderboard.txt'
        self.questions = []
        self.current_questions = []
        self.current_question_index = 0
        self.score = 0
        self.total_questions = 5
        
        # Colors - Modern Dashboard Theme
        self.bg_primary = "#1a1a2e"
        self.bg_secondary = "#16213e"
        self.accent_blue = "#0f3460"
        self.accent_cyan = "#00d4ff"
        self.accent_purple = "#9d4edd"
        self.accent_green = "#06ffa5"
        self.accent_orange = "#ff6b35"
        self.text_primary = "#ffffff"
        self.text_secondary = "#b8c1ec"
        self.card_bg = "#252a48"
        
        self.root.configure(bg=self.bg_primary)
        
        # Load questions
        self.load_questions()
        
        # Show dashboard
        self.show_dashboard()
    
    def load_questions(self):
        """Load questions from file or create sample file."""
        try:
            with open(self.questions_file, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line and '|' in line:
                        parts = [p.strip() for p in line.split('|')]
                        if len(parts) == 4:
                            self.questions.append({
                                'question': parts[0],
                                'option_a': parts[1],
                                'option_b': parts[2],
                                'answer': parts[3].upper()
                            })
        except FileNotFoundError:
            self.create_sample_questions()
            self.load_questions()
    
    def create_sample_questions(self):
        """Create sample questions file."""
        sample_questions = [
            "What is the capital of France? | Paris | London | A",
            "Is Python a programming language? | Yes | No | A",
            "What is 5 + 7? | 12 | 13 | A",
            "Is the Earth flat? | Yes | No | B",
            "What color is the sky on a clear day? | Blue | Green | A",
            "Does water boil at 100°C at sea level? | Yes | No | A",
            "Is HTML a programming language? | Yes | No | B",
            "What is the largest planet in our solar system? | Jupiter | Saturn | A",
            "Do cats bark? | Yes | No | B",
            "Is AI short for Artificial Intelligence? | Yes | No | A",
            "Is 2 + 2 equal to 4? | Yes | No | A",
            "Is the Sun a star? | Yes | No | A"
        ]
        
        with open(self.questions_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(sample_questions))
    
    def clear_window(self):
        """Clear all widgets from window."""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def get_statistics(self):
        """Calculate user statistics from leaderboard."""
        stats = {
            'total_games': 0,
            'total_score': 0,
            'best_score': 0,
            'avg_score': 0,
            'recent_scores': []
        }
        
        try:
            with open(self.leaderboard_file, 'r', encoding='utf-8') as f:
                for line in f:
                    parts = [p.strip() for p in line.strip().split('|')]
                    if len(parts) == 3:
                        score = int(parts[1])
                        stats['total_games'] += 1
                        stats['total_score'] += score
                        stats['best_score'] = max(stats['best_score'], score)
                        stats['recent_scores'].append(score)
            
            if stats['total_games'] > 0:
                stats['avg_score'] = stats['total_score'] / stats['total_games']
                stats['recent_scores'] = stats['recent_scores'][-5:]
        except:
            pass
        
        return stats
    
    def show_dashboard(self):
        """Display main dashboard with statistics."""
        self.clear_window()
        
        # Main container
        main_frame = tk.Frame(self.root, bg=self.bg_primary)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header_frame = tk.Frame(main_frame, bg=self.bg_secondary, height=100)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        header_frame.pack_propagate(False)
        
        header_content = tk.Frame(header_frame, bg=self.bg_secondary)
        header_content.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        title = tk.Label(
            header_content,
            text="SMART QUIZ",
            font=("Arial", 36, "bold"),
            bg=self.bg_secondary,
            fg=self.accent_cyan
        )
        title.pack()
        
        subtitle = tk.Label(
            header_content,
            text="Test Your Knowledge & Track Your Progress",
            font=("Arial", 12),
            bg=self.bg_secondary,
            fg=self.text_secondary
        )
        subtitle.pack()
        
        # Content area
        content_frame = tk.Frame(main_frame, bg=self.bg_primary)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=20)
        
        # Left side - Statistics Cards
        left_frame = tk.Frame(content_frame, bg=self.bg_primary)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 20))
        
        stats_label = tk.Label(
            left_frame,
            text="YOUR STATISTICS",
            font=("Arial", 14, "bold"),
            bg=self.bg_primary,
            fg=self.text_primary,
            anchor=tk.W
        )
        stats_label.pack(fill=tk.X, pady=(0, 15))
        
        stats = self.get_statistics()
        
        # Statistics cards
        self.create_stat_card(left_frame, "Total Games", str(stats['total_games']), self.accent_blue)
        self.create_stat_card(left_frame, "Best Score", f"{stats['best_score']}/{self.total_questions}", self.accent_green)
        self.create_stat_card(left_frame, "Average Score", f"{stats['avg_score']:.1f}", self.accent_purple)
        
        # Right side - Action Cards
        right_frame = tk.Frame(content_frame, bg=self.bg_primary)
        right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        action_label = tk.Label(
            right_frame,
            text="QUICK ACTIONS",
            font=("Arial", 14, "bold"),
            bg=self.bg_primary,
            fg=self.text_primary,
            anchor=tk.W
        )
        action_label.pack(fill=tk.X, pady=(0, 15))
        
        # Action buttons
        self.create_action_card(
            right_frame,
            "START NEW QUIZ",
            f"Answer {self.total_questions} random questions",
            self.accent_cyan,
            self.start_quiz
        )
        
        self.create_action_card(
            right_frame,
            "VIEW LEADERBOARD",
            "See top performers and rankings",
            self.accent_purple,
            self.show_leaderboard
        )
        
        self.create_action_card(
            right_frame,
            "QUIZ STATISTICS",
            "Detailed performance analytics",
            self.accent_orange,
            self.show_detailed_stats
        )
        
        # Footer
        footer_frame = tk.Frame(main_frame, bg=self.bg_primary, height=60)
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM)
        footer_frame.pack_propagate(False)
        
        footer_content = tk.Frame(footer_frame, bg=self.bg_primary)
        footer_content.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        questions_info = tk.Label(
            footer_content,
            text=f"Questions Available: {len(self.questions)}",
            font=("Arial", 11),
            bg=self.bg_primary,
            fg=self.text_secondary
        )
        questions_info.pack(side=tk.LEFT, padx=20)
        
        quit_btn = tk.Button(
            footer_content,
            text="EXIT APPLICATION",
            font=("Arial", 10),
            bg=self.bg_secondary,
            fg=self.text_secondary,
            relief=tk.FLAT,
            cursor="hand2",
            command=self.root.quit,
            padx=20,
            pady=8
        )
        quit_btn.pack(side=tk.LEFT)
    
    def create_stat_card(self, parent, title, value, color):
        """Create a statistics card."""
        card = tk.Frame(parent, bg=self.card_bg, relief=tk.FLAT)
        card.pack(fill=tk.X, pady=8)
        
        content = tk.Frame(card, bg=self.card_bg)
        content.pack(padx=20, pady=15)
        
        title_label = tk.Label(
            content,
            text=title,
            font=("Arial", 11),
            bg=self.card_bg,
            fg=self.text_secondary
        )
        title_label.pack(anchor=tk.W)
        
        value_label = tk.Label(
            content,
            text=value,
            font=("Arial", 28, "bold"),
            bg=self.card_bg,
            fg=color
        )
        value_label.pack(anchor=tk.W, pady=(5, 0))
    
    def create_action_card(self, parent, title, description, color, command):
        """Create an action card button."""
        card = tk.Frame(parent, bg=self.card_bg, relief=tk.FLAT, cursor="hand2")
        card.pack(fill=tk.X, pady=8)
        
        card.bind("<Button-1>", lambda e: command())
        
        # Hover effects
        def on_enter(e):
            card.config(bg=color)
            title_label.config(bg=color)
            desc_label.config(bg=color)
        
        def on_leave(e):
            card.config(bg=self.card_bg)
            title_label.config(bg=self.card_bg)
            desc_label.config(bg=self.card_bg)
        
        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)
        
        content = tk.Frame(card, bg=self.card_bg)
        content.pack(padx=20, pady=15, fill=tk.X)
        content.bind("<Button-1>", lambda e: command())
        
        title_label = tk.Label(
            content,
            text=title,
            font=("Arial", 14, "bold"),
            bg=self.card_bg,
            fg=self.text_primary,
            cursor="hand2"
        )
        title_label.pack(anchor=tk.W)
        title_label.bind("<Button-1>", lambda e: command())
        
        desc_label = tk.Label(
            content,
            text=description,
            font=("Arial", 10),
            bg=self.card_bg,
            fg=self.text_secondary,
            cursor="hand2"
        )
        desc_label.pack(anchor=tk.W, pady=(3, 0))
        desc_label.bind("<Button-1>", lambda e: command())
    
    def start_quiz(self):
        """Initialize and start the quiz."""
        if len(self.questions) < self.total_questions:
            self.total_questions = len(self.questions)
        
        self.current_questions = random.sample(self.questions, self.total_questions)
        self.current_question_index = 0
        self.score = 0
        self.show_question()
    
    def show_question(self):
        """Display current question."""
        self.clear_window()
        
        if self.current_question_index >= len(self.current_questions):
            self.show_results()
            return
        
        q_data = self.current_questions[self.current_question_index]
        
        # Main container
        main_frame = tk.Frame(self.root, bg=self.bg_primary)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header with progress
        header_frame = tk.Frame(main_frame, bg=self.bg_secondary)
        header_frame.pack(fill=tk.X, pady=(0, 30))
        
        progress_container = tk.Frame(header_frame, bg=self.bg_secondary)
        progress_container.pack(pady=20, padx=40)
        
        question_num = tk.Label(
            progress_container,
            text=f"QUESTION {self.current_question_index + 1} OF {self.total_questions}",
            font=("Arial", 12, "bold"),
            bg=self.bg_secondary,
            fg=self.text_secondary
        )
        question_num.pack()
        
        # Progress bar
        progress_bg = tk.Frame(progress_container, bg=self.accent_blue, height=8, width=600)
        progress_bg.pack(pady=10)
        
        progress_width = int(600 * (self.current_question_index / self.total_questions))
        progress_fill = tk.Frame(progress_bg, bg=self.accent_cyan, height=8, width=progress_width)
        progress_fill.place(x=0, y=0)
        
        score_label = tk.Label(
            progress_container,
            text=f"Current Score: {self.score}/{self.current_question_index}",
            font=("Arial", 11),
            bg=self.bg_secondary,
            fg=self.accent_green
        )
        score_label.pack()
        
        # Question card
        question_card = tk.Frame(main_frame, bg=self.card_bg)
        question_card.pack(padx=60, pady=20, fill=tk.BOTH, expand=True)
        
        question_label = tk.Label(
            question_card,
            text=q_data['question'],
            font=("Arial", 20, "bold"),
            bg=self.card_bg,
            fg=self.text_primary,
            wraplength=800,
            justify=tk.CENTER
        )
        question_label.pack(pady=40)
        
        # Answer buttons
        answer_frame = tk.Frame(question_card, bg=self.card_bg)
        answer_frame.pack(pady=20, padx=40)
        
        btn_a = tk.Frame(answer_frame, bg=self.accent_blue, cursor="hand2")
        btn_a.pack(fill=tk.X, pady=10)
        btn_a.bind("<Button-1>", lambda e: self.check_answer('A'))
        
        def on_enter_a(e):
            btn_a.config(bg=self.accent_cyan)
            label_a.config(bg=self.accent_cyan)
        
        def on_leave_a(e):
            btn_a.config(bg=self.accent_blue)
            label_a.config(bg=self.accent_blue)
        
        btn_a.bind("<Enter>", on_enter_a)
        btn_a.bind("<Leave>", on_leave_a)
        
        label_a = tk.Label(
            btn_a,
            text=f"A) {q_data['option_a']}",
            font=("Arial", 16),
            bg=self.accent_blue,
            fg=self.text_primary,
            cursor="hand2",
            padx=30,
            pady=20
        )
        label_a.pack(fill=tk.X)
        label_a.bind("<Button-1>", lambda e: self.check_answer('A'))
        
        btn_b = tk.Frame(answer_frame, bg=self.accent_blue, cursor="hand2")
        btn_b.pack(fill=tk.X, pady=10)
        btn_b.bind("<Button-1>", lambda e: self.check_answer('B'))
        
        def on_enter_b(e):
            btn_b.config(bg=self.accent_cyan)
            label_b.config(bg=self.accent_cyan)
        
        def on_leave_b(e):
            btn_b.config(bg=self.accent_blue)
            label_b.config(bg=self.accent_blue)
        
        btn_b.bind("<Enter>", on_enter_b)
        btn_b.bind("<Leave>", on_leave_b)
        
        label_b = tk.Label(
            btn_b,
            text=f"B) {q_data['option_b']}",
            font=("Arial", 16),
            bg=self.accent_blue,
            fg=self.text_primary,
            cursor="hand2",
            padx=30,
            pady=20
        )
        label_b.pack(fill=tk.X)
        label_b.bind("<Button-1>", lambda e: self.check_answer('B'))
    
    def check_answer(self, user_answer):
        """Check if answer is correct and show feedback."""
        q_data = self.current_questions[self.current_question_index]
        correct = user_answer == q_data['answer']
        
        if correct:
            self.score += 1
            messagebox.showinfo(
                "Correct!",
                "That's the right answer!\n\n" + 
                f"Score: {self.score}/{self.current_question_index + 1}"
            )
        else:
            correct_option = q_data['option_a'] if q_data['answer'] == 'A' else q_data['option_b']
            messagebox.showerror(
                "Wrong!",
                f"The correct answer was:\n{q_data['answer']}) {correct_option}\n\n" +
                f"Score: {self.score}/{self.current_question_index + 1}"
            )
        
        self.current_question_index += 1
        self.show_question()
    
    def show_results(self):
        """Display final quiz results."""
        self.clear_window()
        
        percentage = (self.score / self.total_questions) * 100
        
        # Main container
        main_frame = tk.Frame(self.root, bg=self.bg_primary)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Results card
        result_card = tk.Frame(main_frame, bg=self.card_bg)
        result_card.pack(padx=100, pady=60, fill=tk.BOTH, expand=True)
        
        title = tk.Label(
            result_card,
            text="QUIZ COMPLETE!",
            font=("Arial", 32, "bold"),
            bg=self.card_bg,
            fg=self.accent_cyan
        )
        title.pack(pady=30)
        
        score_frame = tk.Frame(result_card, bg=self.card_bg)
        score_frame.pack(pady=20)
        
        score_label = tk.Label(
            score_frame,
            text=f"{self.score}",
            font=("Arial", 72, "bold"),
            bg=self.card_bg,
            fg=self.accent_green
        )
        score_label.pack(side=tk.LEFT)
        
        separator = tk.Label(
            score_frame,
            text="/",
            font=("Arial", 72),
            bg=self.card_bg,
            fg=self.text_secondary
        )
        separator.pack(side=tk.LEFT, padx=10)
        
        total_label = tk.Label(
            score_frame,
            text=f"{self.total_questions}",
            font=("Arial", 72, "bold"),
            bg=self.card_bg,
            fg=self.text_secondary
        )
        total_label.pack(side=tk.LEFT)
        
        percentage_label = tk.Label(
            result_card,
            text=f"{percentage:.1f}% Correct",
            font=("Arial", 18),
            bg=self.card_bg,
            fg=self.text_secondary
        )
        percentage_label.pack()
        
        # Grade
        if percentage == 100:
            grade = "PERFECT!"
            grade_color = self.accent_green
        elif percentage >= 80:
            grade = "EXCELLENT!"
            grade_color = self.accent_cyan
        elif percentage >= 60:
            grade = "GOOD JOB!"
            grade_color = self.accent_purple
        else:
            grade = "KEEP PRACTICING!"
            grade_color = self.accent_orange
        
        grade_label = tk.Label(
            result_card,
            text=grade,
            font=("Arial", 24, "bold"),
            bg=self.card_bg,
            fg=grade_color
        )
        grade_label.pack(pady=20)
        
        # Name entry
        name_label = tk.Label(
            result_card,
            text="Enter your name:",
            font=("Arial", 12),
            bg=self.card_bg,
            fg=self.text_secondary
        )
        name_label.pack(pady=(20, 5))
        
        self.name_entry = tk.Entry(
            result_card,
            font=("Arial", 14),
            width=25,
            justify=tk.CENTER,
            bg=self.bg_secondary,
            fg=self.text_primary,
            insertbackground=self.text_primary,
            relief=tk.FLAT
        )
        self.name_entry.pack(pady=5, ipady=8)
        self.name_entry.focus()
        
        # Buttons
        button_frame = tk.Frame(result_card, bg=self.card_bg)
        button_frame.pack(pady=30)
        
        save_btn = tk.Button(
            button_frame,
            text="SAVE & VIEW LEADERBOARD",
            font=("Arial", 12, "bold"),
            bg=self.accent_green,
            fg=self.text_primary,
            relief=tk.FLAT,
            cursor="hand2",
            command=self.save_and_show_leaderboard,
            padx=25,
            pady=12
        )
        save_btn.pack(side=tk.LEFT, padx=10)
        
        dashboard_btn = tk.Button(
            button_frame,
            text="BACK TO DASHBOARD",
            font=("Arial", 12, "bold"),
            bg=self.accent_blue,
            fg=self.text_primary,
            relief=tk.FLAT,
            cursor="hand2",
            command=self.show_dashboard,
            padx=25,
            pady=12
        )
        dashboard_btn.pack(side=tk.LEFT, padx=10)
    
    def save_and_show_leaderboard(self):
        """Save score and show leaderboard."""
        name = self.name_entry.get().strip() or "Anonymous"
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        try:
            with open(self.leaderboard_file, 'a', encoding='utf-8') as f:
                f.write(f"{name} | {self.score} | {timestamp}\n")
        except Exception as e:
            messagebox.showerror("Error", f"Could not save score: {e}")
        
        self.show_leaderboard()
    
    def show_leaderboard(self):
        """Display leaderboard screen."""
        self.clear_window()
        
        # Main container
        main_frame = tk.Frame(self.root, bg=self.bg_primary)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header_frame = tk.Frame(main_frame, bg=self.bg_secondary)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title = tk.Label(
            header_frame,
            text="LEADERBOARD",
            font=("Arial", 28, "bold"),
            bg=self.bg_secondary,
            fg=self.accent_cyan
        )
        title.pack(pady=25)
        
        # Leaderboard content
        content_frame = tk.Frame(main_frame, bg=self.card_bg)
        content_frame.pack(padx=60, pady=20, fill=tk.BOTH, expand=True)
        
        # Table header
        header_row = tk.Frame(content_frame, bg=self.bg_secondary)
        header_row.pack(fill=tk.X, padx=20, pady=20)
        
        headers = [("RANK", 100), ("NAME", 300), ("SCORE", 150), ("DATE", 250)]
        for text, width in headers:
            label = tk.Label(
                header_row,
                text=text,
                font=("Arial", 11, "bold"),
                bg=self.bg_secondary,
                fg=self.text_secondary,
                width=width // 8,
                anchor=tk.W
            )
            label.pack(side=tk.LEFT, padx=10)
        
        # Scrollable entries
        canvas = tk.Canvas(content_frame, bg=self.card_bg, highlightthickness=0)
        scrollbar = tk.Scrollbar(content_frame, orient=tk.VERTICAL, command=canvas.yview)
        entries_frame = tk.Frame(canvas, bg=self.card_bg)
        
        entries_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=entries_frame, anchor=tk.NW)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=20)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 20))
        
        # Load entries
        try:
            with open(self.leaderboard_file, 'r', encoding='utf-8') as f:
                entries = []
                for line in f:
                    parts = [p.strip() for p in line.strip().split('|')]
                    if len(parts) == 3:
                        entries.append({
                            'name': parts[0],
                            'score': int(parts[1]),
                            'date': parts[2]
                        })
                
                entries.sort(key=lambda x: x['score'], reverse=True)
                
                # Display entries
                for i, entry in enumerate(entries[:50], 1):
                    row = tk.Frame(entries_frame, bg=self.card_bg)
                    row.pack(fill=tk.X, pady=5)
                    
                    if i <= 3:
                        rank_colors = [self.accent_green, self.text_secondary, self.accent_orange]
                        rank_text = f"[{i}]"
                        rank_color = rank_colors[i-1]
                    else:
                        rank_text = str(i)
                        rank_color = self.text_secondary
                    
                    rank_label = tk.Label(
                        row,
                        text=rank_text,
                        font=("Arial", 11, "bold"),
                        bg=self.card_bg,
                        fg=rank_color,
                        width=12,
                        anchor=tk.W
                    )
                    rank_label.pack(side=tk.LEFT, padx=10)
                    
                    name_label = tk.Label(
                        row,
                        text=entry['name'],
                        font=("Arial", 11),
                        bg=self.card_bg,
                        fg=self.text_primary,
                        width=37,
                        anchor=tk.W
                    )
                    name_label.pack(side=tk.LEFT, padx=10)
                    
                    score_label = tk.Label(
                        row,
                        text=str(entry['score']),
                        font=("Arial", 11, "bold"),
                        bg=self.card_bg,
                        fg=self.accent_cyan,
                        width=18,
                        anchor=tk.W
                    )
                    score_label.pack(side=tk.LEFT, padx=10)
                    
                    date_label = tk.Label(
                        row,
                        text=entry['date'],
                        font=("Arial", 11),
                        bg=self.card_bg,
                        fg=self.text_secondary,
                        width=31,
                        anchor=tk.W
                    )
                    date_label.pack(side=tk.LEFT, padx=10)
                
        except FileNotFoundError:
            no_data = tk.Label(
                entries_frame,
                text="No scores yet. Be the first!",
                font=("Arial", 14),
                bg=self.card_bg,
                fg=self.text_secondary
            )
            no_data.pack(pady=50)
        
        # Back button
        back_btn = tk.Button(
            main_frame,
            text="BACK TO DASHBOARD",
            font=("Arial", 12, "bold"),
            bg=self.accent_blue,
            fg=self.text_primary,
            relief=tk.FLAT,
            cursor="hand2",
            command=self.show_dashboard,
            padx=30,
            pady=12
        )
        back_btn.pack(pady=20)
    
    def show_detailed_stats(self):
        """Display detailed statistics page with visual graphs."""
        self.clear_window()
        
        stats = self.get_statistics()
        
        # Main container
        main_frame = tk.Frame(self.root, bg=self.bg_primary)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header_frame = tk.Frame(main_frame, bg=self.bg_secondary)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title = tk.Label(
            header_frame,
            text="PERFORMANCE ANALYTICS",
            font=("Arial", 28, "bold"),
            bg=self.bg_secondary,
            fg=self.accent_purple
        )
        title.pack(pady=25)
        
        # Content container
        content_frame = tk.Frame(main_frame, bg=self.bg_primary)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=40)
        
        # --- SECTION 1: LIFETIME SUMMARY ---
        summary_label = tk.Label(
            content_frame,
            text="LIFETIME SUMMARY",
            font=("Arial", 14, "bold"),
            bg=self.bg_primary,
            fg=self.text_secondary,
            anchor=tk.W
        )
        summary_label.pack(fill=tk.X, pady=(0, 10))
        
        summary_grid = tk.Frame(content_frame, bg=self.bg_primary)
        summary_grid.pack(fill=tk.X, pady=(0, 30))
        
        # We create 3 columns for the stats
        grid_frame_1 = tk.Frame(summary_grid, bg=self.bg_primary)
        grid_frame_1.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 10))
        self.create_stat_card(grid_frame_1, "Total Games Played", str(stats['total_games']), self.accent_blue)
        
        grid_frame_2 = tk.Frame(summary_grid, bg=self.bg_primary)
        grid_frame_2.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=10)
        self.create_stat_card(grid_frame_2, "All Time High", str(stats['best_score']), self.accent_green)
        
        grid_frame_3 = tk.Frame(summary_grid, bg=self.bg_primary)
        grid_frame_3.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(10, 0))
        self.create_stat_card(grid_frame_3, "Average Score", f"{stats['avg_score']:.2f}", self.accent_orange)

        # --- SECTION 2: RECENT PERFORMANCE GRAPH ---
        graph_label = tk.Label(
            content_frame,
            text="RECENT PERFORMANCE (LAST 5 GAMES)",
            font=("Arial", 14, "bold"),
            bg=self.bg_primary,
            fg=self.text_secondary,
            anchor=tk.W
        )
        graph_label.pack(fill=tk.X, pady=(0, 10))
        
        graph_card = tk.Frame(content_frame, bg=self.card_bg)
        graph_card.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        if not stats['recent_scores']:
            no_data = tk.Label(
                graph_card,
                text="No games played yet. Play a quiz to see analytics!",
                font=("Arial", 12),
                bg=self.card_bg,
                fg=self.text_secondary
            )
            no_data.pack(expand=True)
        else:
            # Simple bar visualization logic
            graph_container = tk.Frame(graph_card, bg=self.card_bg)
            graph_container.pack(fill=tk.BOTH, expand=True, padx=40, pady=30)
            
            # Find max score to scale the bars (prevent division by zero)
            max_recent = max(stats['recent_scores']) if stats['recent_scores'] else 1
            max_possible = max(self.total_questions, max_recent)
            
            for i, score in enumerate(stats['recent_scores']):
                bar_frame = tk.Frame(graph_container, bg=self.card_bg)
                bar_frame.pack(fill=tk.X, pady=8)
                
                # Label (Game X)
                lbl = tk.Label(
                    bar_frame, 
                    text=f"Game {i+1}", 
                    width=8, 
                    font=("Arial", 10),
                    bg=self.card_bg, 
                    fg=self.text_secondary,
                    anchor=tk.W
                )
                lbl.pack(side=tk.LEFT)
                
                # The Visual Bar Area
                bar_area = tk.Frame(bar_frame, bg=self.bg_primary, height=20)
                bar_area.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)
                
                # Calculate width percentage
                width_pct = score / max_possible
                
                # The Filled Bar
                bar_fill = tk.Frame(bar_area, bg=self.accent_cyan, height=20)
                bar_fill.place(relx=0, rely=0, relheight=1, relwidth=width_pct)
                
                # Score Number Display
                score_num = tk.Label(
                    bar_frame,
                    text=f"{score}",
                    font=("Arial", 10, "bold"),
                    bg=self.card_bg,
                    fg=self.text_primary,
                    width=3
                )
                score_num.pack(side=tk.LEFT)

        # Back Button
        back_btn = tk.Button(
            main_frame,
            text="BACK TO DASHBOARD",
            font=("Arial", 12, "bold"),
            bg=self.accent_blue,
            fg=self.text_primary,
            relief=tk.FLAT,
            cursor="hand2",
            command=self.show_dashboard,
            padx=30,
            pady=12
        )
        back_btn.pack(pady=10)

# --- MAIN EXECUTION BLOCK ---
if __name__ == "__main__":
    try:
        # Create root window
        root = tk.Tk()
        
        # Optional: Add an icon if you have one
        # root.iconbitmap('quiz_icon.ico') 
        
        # Initialize application
        app = QuizGUI(root)
        
        # Start main loop
        root.mainloop()
    except Exception as e:
        print(f"An error occurred: {e}")