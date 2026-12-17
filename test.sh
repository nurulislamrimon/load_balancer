#!/bin/sh
# 30 requests must split evenly: 10 per instance.
got=$(for i in $(seq 30); do curl -fsS http://localhost:8080/whoami; echo; done | sort | uniq -c | awk '{print $2"="$1}' | xargs)
echo "$got"
[ "$got" = "app1=10 app2=10 app3=10" ] && echo PASS || { echo FAIL; exit 1; }
