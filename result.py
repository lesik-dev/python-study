def check_guess(secret_number, guess):
    if secret_number > guess:
        return "замало"
    elif secret_number < guess:
        return "забагато"
    else:
        return "вгадав"