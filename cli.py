import argparse
from pathlib import Path
from .runner import load_exercise, run_submission

def main(argv=None):
    parser = argparse.ArgumentParser(description="Run local Python practice exercises.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    run_parser = sub.add_parser("run")
    run_parser.add_argument("exercise", type=Path)
    run_parser.add_argument("solution", type=Path)
    args = parser.parse_args(argv)

    if args.command == "list":
        for path in sorted(Path("exercises").glob("*.json")):
            print(path)
        return 0

    exercise = load_exercise(args.exercise)
    results = run_submission(args.solution, exercise)
    for index, result in enumerate(results, start=1):
        print(f"Case {index}: {'PASS' if result['passed'] else 'FAIL'}")
        if not result["passed"]:
            print("  expected output:", repr(exercise["cases"][index - 1]["expected"]))
            print("  actual output:  ", repr(result["stdout"]))
            if result["stderr"]:
                print("  stderr:", result["stderr"].strip())
    passed = sum(item["passed"] for item in results)
    print(f"\n{passed}/{len(results)} cases passed")
    return 0 if passed == len(results) else 1

if __name__ == "__main__":
    raise SystemExit(main())
