#raw = " The ANSWER is: 42 ". Clean it to "the answer is: 42", then extract only "42" and turn it into an int.

raw = " The Answer is: 42 "
clean = raw.strip().lower()
print(clean)

number = int(clean.split(":")[1].strip())
print(number, type(number))

#words = ["Large", "Language", "Model"]. Build "LLM" using a loop or indexing, then build "Large-Language-Model" using join.

words = ["Large", "Language", "Model"]
acronym = ""
for w in words:
    acronym = acronym + w[0]
print(acronym)
print("-".join(words))


#Write a prompt template with f-strings that takes role, task and max_words, and print it

role = "Python teacher"
task = "explain loops"
max_words = 50
prompt = f"Act as a {role} and {task} for a beginner in {max_words} words"
print(prompt)


# count how many times "the" appears?
cnt = "the cat and the hat and the bat"
print(cnt.count("the"))