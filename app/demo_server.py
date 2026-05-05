from flask import Flask

ARTICLES = [
    {'slug': 'biometric-attendance-rollout', 'title': 'Biometric Attendance Rollout Risks', 'category': 'Operations',
     'body': 'Biometric attendance devices improve control of work hours but create rollout risks: device downtime, template synchronization delays, privacy consent, and inconsistent network connectivity.'},
    {'slug': 'payroll-api-integration', 'title': 'Payroll API Integration Checklist', 'category': 'Integrations',
     'body': 'Payroll integrations require idempotent API calls, audit logs, schema validation, retry queues, and reconciliation between attendance records and payroll closing periods.'},
    {'slug': 'multi-tenant-saas-security', 'title': 'Multi-Tenant SaaS Security Notes', 'category': 'Security',
     'body': 'Multi-tenant SaaS platforms require tenant isolation, row-level security, encrypted credentials, scoped access tokens, and observability to detect suspicious activity.'},
    {'slug': 'scraping-quality-standards', 'title': 'Scraping Data Quality Standards', 'category': 'Data Quality',
     'body': 'Reliable scraping workflows validate mandatory fields, normalize inconsistent text, compare cross-source values, export CSV and JSON, and report extraction failures before delivery.'}
]


def create_app():
    app = Flask(__name__)

    @app.get('/')
    def index():
        links = ''.join(
            [f"<li><a class='article-link' href='/articles/{a['slug']}'>{a['title']}</a></li>" for a in ARTICLES])
        return f"<html><body><h1>AI Scraping Knowledge Portal</h1><ul>{links}</ul></body></html>"

    @app.get('/articles/<slug>')
    def article(slug):
        a = next((x for x in ARTICLES if x['slug'] == slug), None)
        if not a:
            return 'Not found', 404
        return f"<html><body><article data-role='knowledge-article'><h1 data-field='title'>{a['title']}</h1><p data-field='category'>{a['category']}</p><section data-field='body'>{a['body']}</section></article></body></html>"

    return app


def run(host='127.0.0.1', port=9000):
    create_app().run(host=host, port=port, debug=False)
