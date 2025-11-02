def convert(text):

    first_step = text.replace(":(", "🙁")
    final = first_step.replace(":)", "🙂")

    return final

final = input("Hello :) Goodbye :( ")
result_final = convert(final)
print(result_final)