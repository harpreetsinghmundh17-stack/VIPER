import socket
import concurrent.futures
import sys

print("""
██╗   ██╗██╗██████╗ ███████╗██████╗ 
██║   ██║██║██╔══██╗██╔════╝██╔══██╗
██║   ██║██║██████╔╝█████╗  ██████╔╝
╚██╗ ██╔╝██║██╔═══╝ ██╔══╝  ██╔══██╗
 ╚████╔╝ ██║██║     ███████╗██║  ██║
  ╚═══╝  ╚═╝╚═╝     ╚══════╝╚═╝  ╚═╝
    Subdomain Finder v2.0 | By You
""")

subdomains = [
    "www", "mail", "ftp", "admin", "blog", "dev", "test", "shop",
    "api", "portal", "vpn", "remote", "server", "ns1", "ns2", "smtp",
    "pop", "imap", "webmail", "cpanel", "secure", "login", "app",
    "beta", "stage", "staging", "old", "new", "demo", "cdn", "media",
    "static", "assets", "images", "mobile", "m", "wap", "forum",
    "support", "help", "chat", "video", "search", "news", "store",
    "pay", "payment", "billing", "account", "dashboard", "db",
    "database", "backup", "git", "jenkins", "jira", "wiki", "docs",
    "download", "uploads", "cloud", "host", "web", "web1", "web2",
    "mx", "mx1", "mx2", "dns", "dns1", "dns2", "proxy", "gateway",
    "firewall", "monitor", "nagios", "zabbix", "grafana", "kibana",
    "elastic", "redis", "mysql", "mongo", "postgres", "oracle",
    "dev1", "dev2", "test1", "test2", "uat", "prod", "production",
    "internal", "intranet", "extranet", "private", "public", "corp",
    "office", "remote1", "remote2", "vpn1", "vpn2", "citrix",
    "exchange", "autodiscover", "outlook", "owa", "sharepoint",
    "teams", "meet", "conference", "zoom", "slack", "crm", "erp",
    "sap", "oracle", "salesforce", "hubspot", "zendesk", "freshdesk",
    "ticket", "tickets", "helpdesk", "servicedesk", "itsm",
    "monitoring", "logs", "logging", "analytics", "metrics",
    "grafana", "prometheus", "alertmanager", "splunk", "siem",
    "auth", "sso", "ldap", "ad", "activedirectory", "radius",
    "token", "oauth", "identity", "idp", "saml", "okta", "ping",
    "aws", "azure", "gcp", "k8s", "kubernetes", "docker", "ci",
    "cd", "pipeline", "build", "deploy", "release", "artifacts",
    "repo", "registry", "nexus", "sonar", "sonarqube", "gitlab",
    "github", "bitbucket", "svn", "cvs", "code", "review",
    "staging1", "staging2", "preprod", "sandbox", "lab", "labs",
    "research", "poc", "prototype", "alpha", "rc", "nightly",
    "status", "health", "uptime", "ping", "check", "probe",
    "smtp1", "smtp2", "relay", "bounce", "newsletter", "campaign",
    "marketing", "ads", "ad", "track", "tracking", "pixel",
    "partner", "partners", "affiliate", "reseller", "wholesale",
    "investor", "ir", "press", "media", "events", "careers", "jobs",
    "hr", "people", "culture", "brand", "design", "ux", "ui",
    "feedback", "survey", "forms", "form", "signup", "register",
    "signin", "logout", "profile", "settings", "preferences",
    "notification", "notifications", "alerts", "messages", "inbox",
    "outbox", "sent", "draft", "trash", "archive", "calendar",
    "contacts", "address", "map", "maps", "directions", "location",
    "geo", "ip", "whois", "lookup", "scan", "crawl", "spider",
    "bot", "robot", "agent", "worker", "queue", "job", "cron",
    "scheduler", "task", "service", "microservice", "api1", "api2",
    "api3", "apiv1", "apiv2", "apiv3", "rest", "graphql", "soap",
    "rpc", "grpc", "websocket", "ws", "wss", "stream", "streaming",
    "live", "broadcast", "radio", "podcast", "music", "audio",
    "photo", "photos", "gallery", "album", "portfolio", "showcase"
]

def check_subdomain(domain, sub):
    url = f"{sub}.{domain}"
    try:
        ip = socket.gethostbyname(url)
        print(f"  [FOUND] {url} --> {ip}")
        return url
    except:
        return None

def find_subdomains(domain):
    print(f"Scanning subdomains for: {domain}")
    print(f"Checking {len(subdomains)} possible subdomains...\n")
    found = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
        futures = {executor.submit(check_subdomain, domain, sub): sub for sub in subdomains}
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            if result:
                found.append(result)

    found.sort()
    print(f"\nDone. {len(found)} subdomains found!")
    return found

domain = sys.argv[1] if len(sys.argv) > 1 else "google.com"
find_subdomains(domain)
