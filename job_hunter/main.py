"""
🎯 Job Hunter Agent
=====================
Searches the web for matching job openings at top product
companies, generates a beautiful HTML report with interview
prep kits, and opens it in your browser.

Usage:
    python main.py                       # Full search (all companies)
    python main.py --category "Big Tech" # Filter by category
    python main.py --quick               # Quick mode (fewer searches)
    python main.py --enrich              # Also scrape job pages for details
"""

import os
import sys
import time
import logging
import argparse
import webbrowser
from datetime import datetime

# Ensure utf-8 output encoding for Windows terminal to support emojis
if sys.stdout and hasattr(sys.stdout, 'reconfigure') and sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# ── Rich console for beautiful CLI output ──────────────────────
try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
    from rich.table import Table
    from rich.text import Text
    from rich import print as rprint
    HAS_RICH = True
except ImportError:
    HAS_RICH = False

from config import PROFILE, SEARCH_CONFIG
from companies_db import COMPANIES, get_companies_by_category, get_all_categories
from job_searcher import JobSearcher
from report_builder import build_report

# ── Logging setup ──────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s │ %(levelname)-7s │ %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("job_hunter")

if HAS_RICH:
    console = Console()


def print_banner():
    """Print the startup banner."""
    if HAS_RICH:
        banner = Text()
        banner.append("\n  🎯 JOB HUNTER AGENT v1.0\n", style="bold bright_cyan")
        banner.append(f"  Profile: ", style="dim")
        banner.append(f"{PROFILE['name']}", style="bold white")
        banner.append(f" — {PROFILE['current_role']} @ {PROFILE['current_company']}\n", style="dim")
        banner.append(f"  Target:  ", style="dim")
        banner.append(f"≥{PROFILE['min_target_ctc_lpa']} LPA", style="bold green")
        banner.append(f" | {PROFILE['experience_years']} yrs exp\n", style="dim")
        banner.append(f"  Time:    ", style="dim")
        banner.append(f"{datetime.now().strftime('%B %d, %Y at %I:%M %p')}\n", style="white")
        console.print(Panel(banner, border_style="bright_blue", padding=(0, 2)))
    else:
        print("\n" + "=" * 60)
        print("  🎯 JOB HUNTER AGENT v1.0")
        print(f"  Profile: {PROFILE['name']} — {PROFILE['current_role']} @ {PROFILE['current_company']}")
        print(f"  Target:  ≥{PROFILE['min_target_ctc_lpa']} LPA | {PROFILE['experience_years']} yrs exp")
        print(f"  Time:    {datetime.now().strftime('%B %d, %Y at %I:%M %p')}")
        print("=" * 60 + "\n")


def print_summary(stats: dict, report_path: str):
    """Print the final summary."""
    if HAS_RICH:
        table = Table(title="📊 Search Summary", border_style="dim", padding=(0, 2))
        table.add_column("Metric", style="cyan", no_wrap=True)
        table.add_column("Value", style="bold white")
        table.add_row("Total Listings", str(stats["total_results"]))
        table.add_row("Unique Companies", str(stats["unique_companies"]))
        for src, count in stats["by_source"].items():
            table.add_row(f"  └─ {src}", str(count))
        console.print()
        console.print(table)
        console.print()
        console.print(f"  📄 Report saved to: [bold link={report_path}]{report_path}[/]", style="green")
        console.print()
    else:
        print(f"\n📊 Search Summary:")
        print(f"   Total Listings:   {stats['total_results']}")
        print(f"   Unique Companies: {stats['unique_companies']}")
        for src, count in stats["by_source"].items():
            print(f"   └─ {src}: {count}")
        print(f"\n📄 Report saved to: {report_path}\n")


def run(args):
    """Main execution flow."""
    print_banner()

    # ── Determine target companies ─────────────────────────
    if args.category:
        targets = get_companies_by_category(args.category)
        if not targets:
            print(f"❌ No companies found in category '{args.category}'.")
            print(f"   Available: {', '.join(get_all_categories())}")
            sys.exit(1)
        logger.info("Filtering by category: %s (%d companies)", args.category, len(targets))
    else:
        targets = COMPANIES

    if args.quick:
        # Quick mode: take first 10 companies only
        targets = targets[:10]
        logger.info("⚡ Quick mode: searching %d companies", len(targets))

    # ── Search ─────────────────────────────────────────────
    searcher = JobSearcher()

    if HAS_RICH:
        with Progress(
            SpinnerColumn(style="bright_cyan"),
            TextColumn("[bold]{task.description}"),
            BarColumn(bar_width=30, style="bright_blue", complete_style="bright_green"),
            TaskProgressColumn(),
            console=console,
        ) as progress:
            task = progress.add_task("Searching for jobs...", total=len(targets))

            for company in targets:
                progress.update(task, description=f"🔍 {company['name']}...")
                try:
                    results = searcher.search_company(company)
                    searcher.results.extend(results)
                except Exception as e:
                    logger.error("Error with %s: %s", company["name"], e)
                progress.advance(task)
    else:
        total = len(targets)
        for idx, company in enumerate(targets, 1):
            print(f"  [{idx}/{total}] 🔍 Searching {company['name']}...")
            try:
                results = searcher.search_company(company)
                searcher.results.extend(results)
            except Exception as e:
                logger.error("Error with %s: %s", company["name"], e)

    # ── Deduplicate across companies (same URL found multiple times) ──
    seen = set()
    unique_results = []
    for r in searcher.results:
        key = r["url"]
        if key not in seen:
            seen.add(key)
            unique_results.append(r)
    searcher.results = unique_results

    # ── Sort by skill match ────────────────────────────────
    searcher.results.sort(key=lambda r: r["skill_match_count"], reverse=True)

    # ── Enrich top results ─────────────────────────────────
    if args.enrich:
        logger.info("🔬 Enriching top results with page details...")
        searcher.enrich_top_results(top_n=args.enrich_count)

    # ── Generate report ────────────────────────────────────
    stats = searcher.get_stats()
    logger.info("📝 Generating HTML report...")
    report_path = build_report(searcher.results, stats)

    # ── Summary ────────────────────────────────────────────
    print_summary(stats, report_path)

    # ── Open in browser ────────────────────────────────────
    if not args.no_open:
        logger.info("🌐 Opening report in browser...")
        webbrowser.open(f"file:///{os.path.abspath(report_path)}")

    return report_path


def main():
    parser = argparse.ArgumentParser(
        description="🎯 Job Hunter Agent — Find your next dream role",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                          # Full search
  python main.py --category "Big Tech"    # Only FAANG+
  python main.py --category "Security"    # Security companies
  python main.py --quick                  # Quick mode (10 companies)
  python main.py --enrich                 # Scrape job pages for details
  python main.py --no-open                # Don't auto-open browser

Available categories:
  Big Tech, Tier-1 Product, Security, Indian Unicorn, Product
        """,
    )
    parser.add_argument(
        "--category", "-c",
        type=str,
        default=None,
        help="Filter companies by category",
    )
    parser.add_argument(
        "--quick", "-q",
        action="store_true",
        help="Quick mode — fewer companies, faster results",
    )
    parser.add_argument(
        "--enrich", "-e",
        action="store_true",
        help="Scrape job listing pages to extract detailed requirements",
    )
    parser.add_argument(
        "--enrich-count",
        type=int,
        default=30,
        help="Number of top results to enrich (default: 30)",
    )
    parser.add_argument(
        "--no-open",
        action="store_true",
        help="Don't auto-open the report in browser",
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Verbose logging output",
    )

    args = parser.parse_args()

    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    try:
        run(args)
    except KeyboardInterrupt:
        print("\n\n⛔ Interrupted by user. Partial results may have been saved.")
        sys.exit(0)
    except Exception as e:
        logger.exception("Fatal error: %s", e)
        sys.exit(1)


if __name__ == "__main__":
    main()
