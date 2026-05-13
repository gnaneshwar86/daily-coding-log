import os
from datetime import datetime, timedelta
from random import randint

# CONFIG
DAYS = 360
FREQUENCY = 20        # % of days with commits
MIN_COMMITS = 1
MAX_COMMITS = 8       # up to 7–8 commits some days

REPO_URL = "https://github.com/gnaneshwar86/daily-coding-log.git"


def run(cmd):
    os.system(cmd)


def create_log_file(date, index):
    date_str = date.strftime("%Y-%m-%d")
    folder = date.strftime("%Y-%m")

    if not os.path.exists(folder):
        os.makedirs(folder)

    file_path = f"{folder}/{date_str}_{index}.md"

    with open(file_path, "w") as f:
        f.write(f"# Coding Log - {date_str}\n\n")
        f.write(f"- Work session {index+1}\n")

        # Random realistic entries
        activities = [
            "Solved LeetCode problem",
            "Worked on EventMate backend",
            "Improved React UI",
            "Fixed bug in API",
            "Practiced DSA",
            "Learned DevOps concept",
        ]

        f.write(f"- {activities[randint(0, len(activities)-1)]}\n")

    return file_path


def main():
    run("git init")
    run("git checkout -b main")

    today = datetime.now()

    for i in range(DAYS):
        day = today - timedelta(days=i)

        # 50% chance of activity
        if randint(1, 100) <= FREQUENCY:

            # random commits per day (1–8)
            commits_today = randint(MIN_COMMITS, MAX_COMMITS)

            for c in range(commits_today):
                create_log_file(day, c)

                run("git add .")

                # random time in a day
                hour = randint(9, 23)
                minute = randint(0, 59)

                commit_date = day.strftime(f"%Y-%m-%d {hour}:{minute}:00")

                run(
                    f'git commit --date="{commit_date}" -m "Work update {day.strftime("%Y-%m-%d")} #{c+1}"'
                )

    run(f"git remote add origin {REPO_URL}")
    run("git push -u origin main")


if __name__ == "__main__":
    main()