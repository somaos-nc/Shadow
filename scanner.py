import argparse
import sys
from core.scanner_logic import run_batch_scan


def main():
    parser = argparse.ArgumentParser(
        description="SIRIAQ: Structural Shadow Divergence Batch Scanner"
    )
    parser.add_argument(
        "tickers",
        nargs="+",
        help="One or more ticker symbols to scan (e.g., AAPL MSFT NVDA)"
    )
    parser.add_argument(
        "--csv",
        default="scan_results.csv",
        help="Path to save the CSV results (default: scan_results.csv)"
    )

    args = parser.parse_args()

    print(f"\n[*] Initiating resonance scan for: {', '.join(args.tickers)}")
    print("[*] Accessing organizational coherence fields...\n")

    try:
        results_df = run_batch_scan(args.tickers)

        # Print to Console
        print(results_df.to_string(index=False))

        # Save to CSV
        results_df.to_csv(args.csv, index=False)
        print(f"\n[+] Scan complete. Results saved to: {args.csv}\n")

    except Exception as e:
        print(f"\n[!] Catastrophic failure during batch scan: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
