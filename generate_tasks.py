import argparse
from task_synthesizer import TaskSynthesizer

def main():
    parser = argparse.ArgumentParser(description="ForgeBench Task Factory")
    parser.add_argument("--repo", default="pallets/click")
    parser.add_argument("--commit", default="7ed23d8c11")
    parser.add_argument("--count", type=int, default=5)
    parser.add_argument("--output-dir", default="./generated_tasks")
    args = parser.parse_args()

    print(f"[*] Starting ForgeBench Task Generation Pipeline...")
    print(f"[*] Target Repo: {args.repo} @ commit {args.commit}")
    
    synthesizer = TaskSynthesizer(args.output_dir)
    generated = synthesizer.synthesize_all()

    print(f"\n[ SUCCESS ] Successfully generated {len(generated)} Harbor task packages in '{args.output_dir}'")

if __name__ == "__main__":
    main()
