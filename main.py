from monitor import get_system_stats
from report import save_report

def main():
    print("Gathering system statistics...")
    stats = get_system_stats()
    print(f"Stats collected: {stats}")
    report_path = save_report(stats)
    print(f"Report saved to {report_path}")

if __name__ == "__main__":
    main()
