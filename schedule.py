import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path


def load_schedule(path):
    """予定表をJSONファイルから読み込む。"""
    with path.open("r", encoding="utf-8-sig") as file:
        return json.load(file)


def filter_by_date(events, target_date):
    """指定日の予定を開始時刻順にして返す。"""
    matching_events = [
        event for event in events
        if datetime.fromisoformat(event["start"]).date() == target_date
    ]
    return sorted(matching_events, key=lambda event: datetime.fromisoformat(event["start"]))


def format_event(event):
    """予定1件を表示用の文字列にする。"""
    start = datetime.fromisoformat(event["start"]).strftime("%H:%M")
    end = datetime.fromisoformat(event["end"]).strftime("%H:%M")
    title = event.get("title", "")
    location = event.get("location")
    line = f"{start}-{end} {title}"
    if location:
        line += f" @{location}"
    return line


def main():
    schedule_path = Path(__file__).resolve().parent / "schedule.json"

    if len(sys.argv) > 2:
        print("日付は1つだけ指定してください。例: py schedule.py 2026-10-02")
        return

    try:
        target_date = (
            date.fromisoformat(sys.argv[1])
            if len(sys.argv) == 2
            else datetime.now(timezone(timedelta(hours=9))).date()
        )
    except ValueError:
        print("日付の形式が正しくありません。YYYY-MM-DD で指定してください。")
        return

    try:
        events = load_schedule(schedule_path)
    except FileNotFoundError:
        print(f"予定表ファイルが見つかりません: {schedule_path.name}")
        return

    todays_events = filter_by_date(events, target_date)
    print(f"{target_date.isoformat()} の予定 {len(todays_events)} 件")
    for event in todays_events:
        print(format_event(event))


if __name__ == "__main__":
    main()
