import sys
import os
from rnaio.core.analysis_logic import trace_analysis_out




def main() -> None:
    """Analyze the selected blueprint(s) and write reports under Trace_analysis."""
    wd = os.getcwd()
    folder = f"{wd}/Trace_analysis"
    if not os.path.exists(folder):
        os.makedirs(folder)
    print(folder)
    file = str("test.txt")
    if not file.endswith(".txt"):
        print(f"Expected a .txt file, but got: {file}")
        return
    if file in os.listdir():
        trace_analysis_out(file,outfile=f"{folder}/{file.split('.')[0]}_analysis.txt")
        pass
    else:
        print(f"File {file} was not found in the current folder.")


if __name__ == "__main__":

    main()