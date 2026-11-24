# CarBot Git Ownership & Provenance Audit Report

**Platform Owner:** Arshid Ahmad Malik  
**Repository Identity:** Clean Independent CarBot Repository  
**Version:** 2.2.0  
**Audit Date:** November 2026  

---

## 1. Provenance Inspection Findings

1. **Previous Git State:**
   - Previous commit history contained an initial baseline checkpoint.
   - Author and committer metadata were registered under `Arshid Ahmad Malik <malikarshid01430@gmail.com>`.
   - No external remotes (`origin`, `upstream`) were configured.
   - No external Git submodules were present.
   - No third-party proprietary copyright claims were found in the codebase.
2. **Third-Party Open-Source Attributions:**
   - **OpenStreetMap & Nominatim/Overpass:** Geocoding and map tile data used in compliance with OpenStreetMap attribution guidelines (`© OpenStreetMap contributors`).
   - **Leaflet.js:** Open-source JavaScript mapping library (BSD-2-Clause).
   - **Three.js:** Open-source WebGL 3D rendering library (MIT License).
3. **Safety Backup Preserved:**
   - A complete verified pre-audit backup was created at `C:\Project\Carbot_Main_PreAudit_Backup`.
4. **Clean Independent Repository Initialization:**
   - To establish a clean, independent Git history free from legacy checkpoints, untracked artifacts, or leftover files:
     - The legacy `.git` folder was reset after verifying the backup.
     - A fresh Git repository was initialized.
     - The default branch is set to `main`.
     - Git author identity is verified as:
       - **Name:** Arshid Ahmad Malik
       - **Email:** malikarshid01430@gmail.com
     - Staged files strictly exclude `.env`, `.env.*`, database files (`*.db`), media files (`*.mp4`), swap files, and test caches.
     - Single verified initial commit created.
