import pandas as pd
import os

FILE_PATH = "data/prompt_history.csv"

def save_prompt(prompt, score):
    df = pd.DataFrame([[prompt, score]], columns=["Prompt", "Score"])

    if os.path.exists(FILE_PATH):
        df.to_csv(FILE_PATH, mode="a", header=False, index=False)
    else:
        df.to_csv(FILE_PATH, index=False)
