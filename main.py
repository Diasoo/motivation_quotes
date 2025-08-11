from source.motivation_quotes import MotivationQuote
from source.quotes import quotes

quote: MotivationQuote = MotivationQuote(quotes)

run: str = "run"
while run != "q" and run != "quit":
    print(quote.return_random_quote())
    run = input('Press ENTER to continue or "q" to quit: ')
