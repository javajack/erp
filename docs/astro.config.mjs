// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import mermaid from 'astro-mermaid';
import { readdir, readFile, writeFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';

const site = 'https://javajack.github.io';
// The dev server runs at the root so content links work unchanged; builds use the GitHub Pages path.
const base = process.argv.includes('dev') ? '' : '/erp';

const section = (label, directory, collapsed = true) => ({ label, collapsed, items: [{ autogenerate: { directory } }] });

// Content pages link to each other with root-absolute paths such as /core/ledger-kernel/.
// The published site is served under a base path, so prefix those links once the HTML is built.
function baseLinks() {
	return {
		name: 'base-links',
		hooks: {
			/** @param {{ dir: URL }} options */
			'astro:build:done': async ({ dir }) => {
				if (!base) return;
				const root = fileURLToPath(dir);
				const files = (await readdir(root, { recursive: true })).filter((f) => f.endsWith('.html'));
				for (const f of files) {
					const path = join(root, f);
					const html = await readFile(path, 'utf8');
					const out = html.replace(/(<a\b[^>]*?\shref=")(\/(?!\/)[^"]*)"/g, (m, pre, href) =>
						href === base || href.startsWith(base + '/') ? m : pre + base + href + '"',
					);
					if (out !== html) await writeFile(path, out);
				}
			},
		},
	};
}

// https://astro.build/config
export default defineConfig({
	site,
	base: base || '/',
	integrations: [
		mermaid({ theme: 'neutral', autoTheme: true }),
		starlight({
			title: 'Finance Core Spec',
			description: 'Specification for an AI-first, API- and MCP-driven accounting and finance platform for Indian SMEs. By Rakesh Waghela.',
			social: [{ icon: 'linkedin', label: 'Rakesh Waghela on LinkedIn', href: 'https://www.linkedin.com/in/rakeshwaghela' }],
			components: { Footer: './src/components/overrides/Footer.astro' },
			head: [
        // Google Consent Mode v2 - MUST load BEFORE gtag.js (synchronous)
        {
          tag: "script",
          content: `
						// Initialize dataLayer and gtag function
						window.dataLayer = window.dataLayer || [];
						function gtag(){dataLayer.push(arguments);}

						// Regional scoping: Detect if user is in GDPR region
						function isGDPRRegion() {
							// Check timezone as proxy for region (EU timezones)
							const tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
							const euTimezones = ['Europe/', 'Atlantic/Reykjavik', 'Atlantic/Azores', 'Atlantic/Madeira'];
							return euTimezones.some(zone => tz.startsWith(zone));
						}

						// Set consent defaults based on region
						// GDPR regions: denied by default (show banner)
						// Other regions: granted by default (no banner, better measurement)
						const isGDPR = isGDPRRegion();

						gtag('consent', 'default', {
							'ad_storage': 'denied',
							'ad_user_data': 'denied',
							'ad_personalization': 'denied',
							'analytics_storage': isGDPR ? 'denied' : 'granted',
							'functionality_storage': 'granted',
							'personalization_storage': 'denied',
							'security_storage': 'granted',
							'wait_for_update': 500,
						});

						// Store GDPR flag for banner logic
						window.__isGDPRRegion = isGDPR;
					`,
        },
        // Google Analytics - Load gtag.js (async, after consent default)
        {
          tag: "script",
          attrs: {
            async: true,
            src: "https://www.googletagmanager.com/gtag/js?id=G-G986QLPFZ1",
          },
        },
        {
          tag: "script",
          content: `
						window.dataLayer = window.dataLayer || [];
						function gtag(){dataLayer.push(arguments);}
						gtag('js', new Date());
						gtag('config', 'G-G986QLPFZ1', {
							'anonymize_ip': true,
							'cookie_flags': 'SameSite=None;Secure'
						});
					`,
        },
        // Cloudflare Web Analytics
        {
          tag: "script",
          attrs: {
            defer: true,
            src: "https://static.cloudflareinsights.com/beacon.min.js",
            "data-cf-beacon": '{"token": "7ce325bb227e4b42a8406f369ff4e788"}',
          },
        },
        // Cookie consent banner (injected via script)
        { tag: 'script', attrs: { defer: true, src: base + '/cookie-consent.js' } },
			],
			customCss: ['./src/styles/custom.css'],
			tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 3 },
			lastUpdated: false,
			sidebar: [
				section('Start here', 'start', false),
				section('Evidence', 'evidence'),
				section('Product', 'product'),
				section('Core domain', 'core'),
				section('Finance workflows', 'workflows'),
				section('Multi-entity', 'multi-entity'),
				section('India compliance packs', 'compliance'),
				section('Modules', 'modules'),
				section('Sector packs', 'sectors'),
				section('Accounting reports', 'reports'),
				section('AI and interfaces', 'ai'),
				section('Adaptability', 'adaptability'),
				section('Platform', 'platform'),
				section('Roadmap', 'roadmap'),
				section('Domain specifications', 'domain-specs'),
				{
					label: 'Source knowledge base',
					collapsed: true,
					items: [
						{ label: 'Overview', link: '/kb/' },
						{ label: 'Method and limits', link: '/kb/method/' },
						{ label: 'Coverage and audit status', link: '/kb/status/' },
						...[
							['Accounting', 'accounting'],
							['Selling and buying', 'trade'],
							['Inventory', 'inventory'],
							['Manufacturing', 'manufacturing'],
							['India GST and compliance', 'india-gst'],
							['Payroll', 'payroll'],
							['Human resources', 'hr'],
							['Assets and projects', 'assets-projects'],
							['Setup, CRM and support', 'setup-crm'],
							['Lending', 'lending'],
							['Payment gateways', 'payments'],
							['Framework behaviour', 'framework'],
							['Reference', 'reference'],
						].map(([label, dir]) => ({ label, collapsed: true, items: [{ autogenerate: { directory: 'kb/' + dir } }] })),
					],
				},
			],
		}),
		baseLinks(),
	],
});
