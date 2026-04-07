#!/usr/bin/env python3
"""
Visitor Monitor - Real-time visualization of site visitors
"""

import os
import time
import re
from datetime import datetime
from collections import defaultdict

LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "visitors.log")
REFRESH_INTERVAL = 2  # seconds

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

def parse_log():
    """Parse the visitors log and return statistics."""
    if not os.path.exists(LOG_FILE):
        return None
    
    visitors = []
    unique_ips = set()
    hourly_visits = defaultdict(int)
    device_types = defaultdict(int)
    
    with open(LOG_FILE, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            # Parse: 2026-02-18 05:23:58 | IP: 127.0.0.1 | Referer: Direct | UA: curl/8.5.0
            match = re.match(r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) \| IP: ([\d.]+) \| Referer: (.+?) \| UA: (.+)', line)
            if match:
                timestamp_str, ip, referer, ua = match.groups()
                timestamp = datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')
                
                visitors.append({
                    'timestamp': timestamp,
                    'ip': ip,
                    'referer': referer,
                    'ua': ua
                })
                
                unique_ips.add(ip)
                hourly_visits[timestamp.strftime('%H:00')] += 1
                
                # Detect device type
                ua_lower = ua.lower()
                if 'iphone' in ua_lower or 'android' in ua_lower:
                    device_types['Mobile'] += 1
                elif 'ipad' in ua_lower or 'tablet' in ua_lower:
                    device_types['Tablet'] += 1
                elif 'curl' in ua_lower or ua == 'Unknown':
                    device_types['Bot/Unknown'] += 1
                else:
                    device_types['Desktop'] += 1
    
    return {
        'total_visits': len(visitors),
        'unique_visitors': len(unique_ips),
        'hourly_visits': dict(hourly_visits),
        'device_types': dict(device_types),
        'recent_visitors': visitors[-10:] if visitors else [],
        'all_ips': unique_ips
    }

def create_bar(value, max_value, width=30):
    """Create a visual bar."""
    if max_value == 0:
        return '░' * width
    filled = int((value / max_value) * width)
    return '█' * filled + '░' * (width - filled)

def display_stats(stats):
    """Display visitor statistics visually."""
    clear_screen()
    
    if not stats:
        print("No visitors log found.")
        return
    
    print("\n" + "═" * 60)
    print("  🌐  ANNIVERSARY SITE VISITOR MONITOR  🌐")
    print("═" * 60)
    
    # Main stats
    print(f"\n  📊 OVERVIEW")
    print(f"  ├── Total Page Views:   {stats['total_visits']}")
    print(f"  └── Unique Visitors:    {stats['unique_visitors']}")
    
    # Device breakdown
    print(f"\n  📱 DEVICES")
    device_total = sum(stats['device_types'].values()) or 1
    for device, count in sorted(stats['device_types'].items(), key=lambda x: -x[1]):
        pct = (count / device_total) * 100
        bar = create_bar(count, max(stats['device_types'].values()), 20)
        print(f"  ├── {device:12} {bar} {count:3} ({pct:.0f}%)")
    
    # Hourly activity
    print(f"\n  ⏰ HOURLY ACTIVITY")
    if stats['hourly_visits']:
        max_hourly = max(stats['hourly_visits'].values())
        for hour in sorted(stats['hourly_visits'].keys()):
            count = stats['hourly_visits'][hour]
            bar = create_bar(count, max_hourly, 25)
            print(f"  │ {hour} {bar} {count}")
    
    # Recent visitors
    print(f"\n  👥 RECENT VISITORS (Last 10)")
    print("  " + "─" * 56)
    for v in stats['recent_visitors'][-10:]:
        time_str = v['timestamp'].strftime('%H:%M:%S')
        ip = v['ip'][:15].ljust(15)
        ua_short = v['ua'][:30] + "..." if len(v['ua']) > 30 else v['ua']
        print(f"  │ {time_str} │ {ip} │ {ua_short}")
    
    print("\n" + "═" * 60)
    print(f"  Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  Press Ctrl+C to exit")
    print("═" * 60 + "\n")

def main():
    print("Starting visitor monitor...")
    print(f"Watching: {LOG_FILE}")
    
    try:
        while True:
            stats = parse_log()
            display_stats(stats)
            time.sleep(REFRESH_INTERVAL)
    except KeyboardInterrupt:
        print("\n\nMonitor stopped.")

if __name__ == "__main__":
    main()
