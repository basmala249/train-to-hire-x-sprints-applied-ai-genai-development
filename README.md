# GlobalTech Retail Chatbot Prototype

A small prototype that uses the Google Gemini API with negative prompting
to keep customer service replies safe and professional.

## Setup

1. Install the required libraries:
   ```
   pip install google-generativeai python-dotenv
   ```

2. Create your `.env` file from the template and add your own API key:
    ```
    copy .env.example .env
    ```


Then open `.env` and replace `your-api-key-here` with your Gemini API key.

## Run
   ```
   python src/gemini_bot_prototype.py
   ```


## Project Structure

- `src/gemini_bot_prototype.py`: the chatbot script
- `docs/strategy_memo.md`: the strategy memo
- `data/sample_translations.csv`: sample data for BLEU evaluation

## Note

The script uses a current Gemini model because `gemini-pro` has been retired.