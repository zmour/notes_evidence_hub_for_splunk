# Notes & Evidence Hub for Splunk

**Download:** [notes-and-evidence-hub-for-splunk_110.tgz](https://github.com/zmour/notes_evidence_hub_for_splunk/releases/latest)

Version 1.1.0 - Author: Ali Zemour (ali.zemour@gmail.com)

Analysts write notes in findings, in investigations and in response plans, and those notes do not follow each other. This app copies the notes of each finding into the investigation it belongs to (and back), renders them as Markdown with clickable links and images, keeps a register of every screenshot and file attached to a case (name, size, type, SHA-256, who and when), lets you search all notes at once and exports a case evidence pack for legal or audit.

## Installation
Install from Splunkbase (or *Apps > Install app from file*) on the search head. The app works right after installation: there is nothing to configure, every page detects the data it needs.

Requires **Splunk Enterprise Security** 7.x or 8.x (Splunk Cloud or Enterprise). ES 8 investigations are read and updated through the ES public REST API v2 (`missioncontrol/public/v2`); ES 7 notables through `notable_update`.

## Pages
- **Overview**: KPIs, 3D flow map authors → investigations → evidence
- **Case notes**: Markdown view of one case and its evidence pack
- **Search**: full-text search in all notes
- **Sync**: finding ⇄ investigation note sync, dry run
- **Evidence**: evidence register with SHA-256

## How to use it
1. Let *Notes Hub - Collect notes* run once (every 15 minutes, enabled by default, read-only).
2. Open *Case notes*, paste an investigation ID: all notes are shown as Markdown, links are clickable.
3. Open *Sync*, keep Dry run on, submit and read the plan; switch Dry run off to copy the notes.
4. Register each screenshot or file on *Evidence* with its SHA-256; export the evidence pack from *Case notes*.

### Alerting
Every alert ships **disabled**. Open *Settings > Searches, reports, and alerts*, enable the ones you need and add actions:
- **Email**: built in, set the recipients.
- **Microsoft Teams**: use the built-in *Webhook* action with a Teams workflow URL.
- **ServiceNow event or incident**: install the *Splunk Add-on for ServiceNow* and add its *ServiceNow Event Integration* or *ServiceNow Incident Integration* action.

### Requirements and compatibility
Splunk Enterprise 9.2+ and Splunk Cloud Platform. The 3D flow map panel needs Dashboard Studio support for custom visualizations (Splunk Cloud 10.1.2507+ / Enterprise 10.2+); on older versions only that panel stays empty.

### Support
Developer supported. Contact: ali.zemour@gmail.com

## Third-party software
three.js (MIT), see LICENSES/three.js-LICENSE.txt.
Splunk Enterprise SDK for Python (Apache 2.0), vendored in lib/splunklib.

## Release notes

### 1.1.0
- New icons.

## License

Apache-2.0. Bundled libraries keep their own license.
