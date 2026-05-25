from tools.log_parser_tool import load_all_logs
from workflows.analysis_workflow import run_analysis


def main():

    parsed_logs = load_all_logs("logs")

    result = run_analysis(parsed_logs)

    print("\n=========== FINAL ANALYSIS ===========\n")

    print(result)


if __name__ == "__main__":
    main()