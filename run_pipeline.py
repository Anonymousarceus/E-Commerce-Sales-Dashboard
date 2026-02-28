"""
run_pipeline.py
───────────────
Master script: generates data → cleans → exports → launches dashboard.
Usage:  python run_pipeline.py [--no-dashboard]
"""

import sys
import os

# Ensure scripts are importable
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'scripts'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'dashboard'))

def main():
    skip_dashboard = '--no-dashboard' in sys.argv

    print("=" * 60)
    print("  E-COMMERCE SALES DASHBOARD – FULL PIPELINE")
    print("=" * 60)

    # Step 1 – Generate synthetic data
    print("\n\n📌 STEP 1: Generating synthetic dataset …\n")
    from scripts.generate_dataset import main as generate_main
    generate_main()

    # Step 2 – Clean & transform
    print("\n\n📌 STEP 2: Cleaning & transforming data …\n")
    from scripts.data_cleaning import main as cleaning_main
    cleaning_main()

    # Step 3 – Static charts
    print("\n\n📌 STEP 3: Generating static analysis charts …\n")
    from scripts.analysis import main as analysis_main
    analysis_main()

    # Step 4 – Interactive dashboard
    if skip_dashboard:
        print("\n\n📌 STEP 4: Skipped (--no-dashboard flag)\n")
    else:
        print("\n\n📌 STEP 4: Launching interactive dashboard …\n")
        from dashboard.dashboard import app
        print("🚀  Open http://127.0.0.1:8050 in your browser")
        app.run(debug=False, host='127.0.0.1', port=8050)

    print("\n✅  Pipeline complete!")


if __name__ == '__main__':
    main()
