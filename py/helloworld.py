from utils import Apple2, Program

if __name__ == "__main__":
	apple2 = Apple2()
	program = Program()
	
	program.addLine(
		10, 
		"TEXT : HOME", 
		lambda : (apple2.TEXT() or apple2.HOME())
	)

	program.addLine(
		20, 
		'PRINT "HELLO WORLD"', 
		lambda : apple2.PRINT("HELLO WORLD")
	)

	apple2.run(program)