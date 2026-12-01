---
name: Bug report
about: When filing a bug report, use this template to provide all relevant info to help debugging efficiently.

---

**How to post a meaningful bug report**

1. *Read this whole template first.*
2. *Determine if you are on the right place:*
   - *App action from the webadmin or CLI (install, update, backup, restore,
     change_url...): you are in the right place!*
   - *Otherwise, the issue may be due to the app itself: see its docs or repository.*
   - *When in doubt, post here and we will figure it out together.*
3. *Delete the italic comments as you write over them below, and remove this guide.*
---

### Describe the bug

*A clear and concise description of what the bug is.*

### Context

- Hardware: *VPS bought online / Old laptop or computer / Raspberry Pi at home /
  Internet Cube with VPN / Other ARM board / ...*
- YunoHost version: x.x.x
- Server access: *Through SSH | through the webadmin | direct access via keyboard / screen | ...*
- Special context or tweaking on your YunoHost instance?: *no / yes*
  - If yes, please explain:
- Using, or trying to install package version/branch:
- If upgrading, current package version: *in the admin, or via `yunohost app info $app_id`*

### Steps to reproduce

- *CLI command performed? The command itself is enough, e.g.:*
    ```sh
    sudo yunohost app install the_app
    ```
- *Used the webadmin? Run the equivalent CLI command first.*
- *Error in your browser? Explain what you did:*
   1. *Go to '...'*
   2. *Click on '...'*
   3. *Scroll down to '...'*
   4. *See error*

### Expected behavior

*Clear, concise description of what you expected. Remove this section if the command above makes your intent clear.*

### Logs

*On failure, YunoHost makes sharing logs easy:*
- *Webadmin: the error message links to the log page, where you can 'Share with
  Yunopaste'. Missed it? Previous operations' logs: Tools > Logs.*
- *CLI: the share command is shown at the end of the operation and looks like
  `yunohost log display [log name] --share`. Missed it? Find a previous operation's
  log ID with `yunohost log list`.*

*After sharing, paste the YunoHost link directly here: the link is enough, no need to paste the whole log.*

*Screenshots welcome if they help explain the problem.*
