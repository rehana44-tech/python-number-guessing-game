secret_no=6
guess_count=0
while guess_count<3:
    guess=int(input('Give your Guess '))
    print('')
    if guess==secret_no:
        print('Correct Guess :)')
        break
    else:
        print(' Try Again :(')
        guess_count+=1
        print(f"[{3-guess_count} guesses left]")

        print(f"(HINT: Number is between {secret_no -2} and {secret_no +2})")
        print('')
else:
      print('Better luck next time!')







