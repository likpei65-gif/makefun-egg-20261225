import os
line = "Fry the egg in chili crisp until the edges lace and crackle, then slide it over hot rice with a splash of soy \u2014 one egg, full breakfast."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt","w",encoding="utf-8").write(line+"\n")
