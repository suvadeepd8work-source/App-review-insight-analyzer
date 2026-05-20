import argparse
import subprocess
import sys

def run_script(script_path, *args):
    cmd = [sys.executable, script_path] + list(args)
    print(f"\n======================================")
    print(f"Running: {script_path}")
    print(f"======================================\n")
    result = subprocess.run(cmd)
    if result.returncode != 0:
        print(f"\nError executing {script_path}")
        sys.exit(result.returncode)

def main():
    parser = argparse.ArgumentParser(description="GROWW App Review Insight Analyzer CLI")
    parser.add_argument('--phase', type=int, choices=[1,2,3,4,5,0], default=0, help="Phase to run (1-5). 0 runs all phases.")
    parser.add_argument('--email', type=str, help="Recipient email for Phase 5")
    parser.add_argument('--name', type=str, help="Recipient name for Phase 5")
    
    args = parser.parse_args()
    
    if args.phase == 1 or args.phase == 0:
        run_script("Phase_1_Data_Acquisition/scraper.py")
    if args.phase == 2 or args.phase == 0:
        run_script("Phase_2_Data_Processing/cleaner.py")
    if args.phase == 3 or args.phase == 0:
        run_script("Phase_3_Theme_Engine/run_phase3.py")
    if args.phase == 4 or args.phase == 0:
        run_script("Phase_4_Note_Generator/note_builder.py")
    if args.phase == 5 or args.phase == 0:
        if not args.email:
            print("\nError: --email is required to run Phase 5.")
            print("Usage: python main.py --phase 5 --email your@email.com --name YourName")
            if args.phase == 5:
                sys.exit(1)
        else:
            name_arg = [args.name] if args.name else []
            run_script("Phase_5_Email_Delivery/email_sender.py", args.email, *name_arg)
            
    print("\nPipeline execution completed successfully!")

if __name__ == "__main__":
    main()
