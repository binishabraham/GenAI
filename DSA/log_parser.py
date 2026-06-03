import re


def parse_logs(filname):
    print("parsing logs")
    error_count = {}
    with open(filname,"r",encoding="utf8") as f:
        for line in f:
            match = re.match(r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (\w+) (\w+)', line)
            if match:
                time = match.group(1)
                day = time.split("-")[2].split(" ")[0]
                print(day)
                severity = match.group(2)
                desc = match.group(3)
                if day in error_count:
                    if severity in error_count[day]:
                        error_count[day][severity] += 1
                    else:
                        error_count[day].append({"severity",1})
                else:
                    error_count[day] = {severity,1}

    return error_count



def main():
    print("inside main")
    filename = "logfile.txt"
    log_details = parse_logs(filename)
    print(log_details)


if __name__ == "__main__":
    main()