An Apache-style access log is available at /app/access.log.

Create a JSON report at:

/app/report.json

The report must contain the following fields:

{
  "total_requests": <integer>,
  "unique_ips": <integer>,
  "top_path": <string>
}

Success criteria:

1. total_requests equals the number of log entries in /app/access.log.
2. unique_ips equals the number of distinct client IP addresses in the log.
3. top_path equals the request path that appears most frequently in the log.
4. The report is valid JSON and is written to /app/report.json.