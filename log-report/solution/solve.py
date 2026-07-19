import json
import re
from collections import Counter
from typing import Counter as CounterType, Set

def parse_log(log_path: str) -> dict:
    paths: CounterType[str] = Counter()
    ips: Set[str] = set()
    total: int = 0
    
    with open(log_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            parts = line.split()
            if parts:
                ips.add(parts[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1

    top_path = paths.most_common(1)[0][0] if paths else ""
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": top_path,
    }

def main() -> None:
    try:
        report_data = parse_log("/app/access.log")
        
        # Write to report.json for the test suite
        with open("/app/report.json", "w", encoding="utf-8") as out:
            json.dump(report_data, out)
        print("wrote /app/report.json")
        
        # Write to out.json for the artifact collection config
        with open("/app/out.json", "w", encoding="utf-8") as out:
            json.dump(report_data, out)
        print("wrote /app/out.json")
    except Exception as e:
        print(f"Error executing log parser: {e}")
        raise

if __name__ == "__main__":
    main()

