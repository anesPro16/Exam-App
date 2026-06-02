# Question

import random
from utils import get_valid_option

class Question:
	""" Konstruktor (__init__) untuk menerima data saat object dibuat """
	def __init__(self, quest_text, option_answer, correct_answer):
		self.quest_text = quest_text
		self.option_answer = option_answer
		self.correct_answer = correct_answer

		# mengacak jawabannya sendiri saat dibuat
		random.shuffle(self.option_answer)

	# tampilkan soal
	def display_question(self):
		# logika print soal dan looping pilihan A, B, C, D
		print(f"\n{self.quest_text}")

		abjad = ["A", "B", "C", "D"]
		for i in range(len(self.option_answer)):
			print(f"{abjad[i]}. {self.option_answer[i]}")


	def check_answer(self, user_answer):
		# logika if-else untuk mengecek apakah user_answer == self.correct_answer

		# list option
		abjad = ["A", "B", "C", "D"]

		# cari urutan ke-berapa huruf yang dipilih user
		index_option = abjad.index(user_answer)

		# ambil teks jawaban asli dari list berdasarkan urutan
		ori_answer = self.option_answer[index_option]

		if ori_answer == self.correct_answer:
			return True
		else:
			return False