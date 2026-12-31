"""CLI for Survey Response Analyser. Mock/offline by default."""
import argparse
from survey_response_analyser import run_demo

def main():
    ap=argparse.ArgumentParser(description="Survey Response Analyser")
    ap.add_argument("--demo",action="store_true",help="run the offline mock demo (default)")
    ap.parse_args()
    print(run_demo())

if __name__=="__main__":
    main()
