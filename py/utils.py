from collections.abc import Callable
import threading
import pygame
from time import sleep

class ProgramLine:
		lineNumber : int
		originalCmd : str
		action : Callable

		def __init__(self, lineNumber:int, originalCmd : str, action : Callable) -> None:
			self.lineNumber = lineNumber
			self.originalCmd = originalCmd
			self.action = action

		def exec(self) -> None:
			print(f"Executing line {self.lineNumber} : {self.originalCmd}")
			self.action()
			sleep(0.5)

class Program:
	programLines : dict[int, ProgramLine]
	apple2 : 'Apple2'

	def __init__(self) -> None:
		self.programLines = {}

	def addLine(self, lineNumber : int, originalCmd : str, action : Callable) -> None:
		self.programLines[lineNumber] = ProgramLine(lineNumber, originalCmd, action)

	def run(self) -> None:
		print("Starting program execution.")
		startLine : int = 10
		currentLine : int = startLine

		while True:
			if currentLine not in self.programLines:
				print("End of program.")
				break

			line = self.programLines[currentLine]
			line.exec()
			currentLine += 10

		print("Program execution finished.")

	def setApple2(self, apple2 : 'Apple2') -> None:
		self.apple2 = apple2


COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
class Apple2:
	mode : str = ""
	cursorH : int
	cursorV : int
	sizeH : int
	sizeV : int
	screen : pygame.surface.Surface
	font : pygame.font.Font
	displayedText : list[list[str]]
	running : bool = True
	program : Program

	def __init__(self) -> None:
		# Init Pygame
		pygame.init()
		pygame.display.set_caption("Apple2")

		#Monospace Font
		self.font = pygame.font.SysFont("Noto Mono", 30)
		self.sizeH, self.sizeV = self.font.size("M")
		self.screen = pygame.display.set_mode((self.sizeH * 40, self.sizeV * 24))

		self._clearDisplayedText()

	def _render(self) -> None:
		# Black by default?
		self.screen.fill(COLOR_BLACK)
		
		# Verif if mode TEXT
		# Print the text
		for lineNb, lineText in enumerate(self.displayedText):
			rendu = self.font.render("".join(lineText), True, COLOR_WHITE)
			self.screen.blit(rendu, (0, lineNb * self.sizeV))

		# Update
		pygame.display.flip()

	def _clearDisplayedText(self) -> None:
		self.displayedText = [[" " for _ in range(40)] for _ in range(24)]

	def run(self, program:Program) -> None:
		print("Starting Apple2 emulation.")
		program.setApple2(self)
		self.program = program

		# Run the program in a separate thread?
		threadProgram = threading.Thread(target=program.run)
		threadProgram.start()

		while self.running:
			for ev in pygame.event.get():
				if ev.type == pygame.QUIT:
					self.running = False
					continue

			self._render()
		pygame.quit()

		threadProgram.join()
		print("Apple2 emulation ended.")

	def TEXT(self) -> None:
		# Set in mode TEXT
		self.mode = "TEXT"

	def HOME(self) -> None:
		# Clear and set cursor upper left
		self._clearDisplayedText()
		self.cursorH = 0
		self.cursorV = 0

	def PRINT(self, s:str) -> None:
		# Add to buffer at the relevant position ?
		for c in s:
			if self.cursorH >= 40:
				self.cursorV +=1
				self.cursorH = 0

			self.displayedText[self.cursorV][self.cursorH] = c
			self.cursorH += 1

		
