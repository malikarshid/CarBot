# CarBot Third-Party Notices & Original Attribution

This document outlines the original authorship, intellectual property attribution, and third-party open-source notices applicable to the **CarBot** platform (`C:\Project\Carbot_Main`).

---

## 1. Original Platform Authorship & Baseline Codebase

- **Original Foundation:** Developed by the original rights holder / upstream author.
- **Current Maintainer:** **Arshid Ahmad Malik** (`malikarshid01430@gmail.com`).
- **Copyright:** &copy; 2025–2026 Original Project Contributors and Arshid Ahmad Malik. All Rights Reserved.
- **Original Baseline Repository:** `C:\Project\Carbot_Main_PreAudit_Backup` (Commit `538f704e1af72b404b68ca1b188b0a9eb333a4fc`).
- **Attribution Policy:**
  - The baseline architectural structure, initial machine learning model files (`models/engine_health_model.h5`, `models/chatbot_model.h5`), core UI layouts, and domain workflows were adapted from the original project foundation.
  - The current version (2.2.0) has been modified, audited, refactored, hardened, and maintained by Arshid Ahmad Malik.
  - Any independent fork, downstream publication, or re-hosted repository must preserve visible attribution to both the original project contributors and current maintainer Arshid Ahmad Malik in `README.md`, `LICENSE`, and code headers.
  - No downstream publisher may claim exclusive initial authorship or strip original copyright notices from the baseline code.

---

## 2. Geocoding & Geospatial Data

### OpenStreetMap (Nominatim & Overpass API)
- **Component:** Map Tiles, Reverse Geocoding, and Proximity Queries
- **Copyright:** &copy; [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)
- **License:** Open Database License (ODbL) v1.0
- **Attribution Text Rendered in UI:**
  `&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors`
- **Notice:** Data is provided under the Open Database License. Map tiles are provided under CC-BY-SA 2.0.
- **Compliance in Code:**
  - `services/geospatial_service.py` provides custom User-Agent headers, implements request caching (5-minute TTL), respects rate limits (1 req/sec), and includes fallback directory data when external APIs throttle.
  - Interactive maps in `workshop.html` and `index.html` render explicit OSM tile attribution.

---

## 3. Client-Side Libraries & Frameworks

### Leaflet.js
- **Component:** Interactive Map Rendering (`static/js/index.js`, `workshop.html`)
- **Version:** 1.9.4 (via unpkg CDN)
- **Copyright:** &copy; 2010–2023 Vladimir Agafonkin, &copy; 2010–2011 CloudMade
- **License:** BSD 2-Clause License

### Three.js
- **Component:** 3D Vehicle & Engine Visualization (`static/js/carbot-3d.js`)
- **Version:** r128 (via cdnjs)
- **Copyright:** &copy; 2010–2026 Three.js authors (Ricardo Cabello / mrdoob)
- **License:** MIT License

---

## 4. Backend Dependencies & Runtime Libraries

| Dependency | Version Spec | License | Copyright Holder / Project |
| :--- | :--- | :--- | :--- |
| **Flask** | `>=3.0.0,<4.0.0` | BSD-3-Clause | Pallets Projects (Armin Ronacher & Contributors) |
| **Werkzeug** | `>=3.1.0` | BSD-3-Clause | Pallets Projects |
| **Jinja2** | `>=3.1.2` | BSD-3-Clause | Pallets Projects |
| **Click** | `>=8.1.3` | BSD-3-Clause | Pallets Projects |
| **Blinker** | `>=1.9.0` | MIT License | Pallets Projects |
| **itsdangerous** | `>=2.2.0` | BSD-3-Clause | Pallets Projects |
| **NumPy** | `>=1.26.0` | BSD-3-Clause | NumPy Developers (Travis Oliphant & Contributors) |
| **Requests** | `>=2.31.0` | Apache 2.0 | Kenneth Reitz & Python Software Foundation |
| **python-dotenv** | `>=1.0.0` | BSD-3-Clause | Saurabh Kumar & Contributors |
| **Gunicorn** | `>=21.2.0` | MIT License | Benoît Chesneau & Gunicorn Authors |
| **Pytest** | `>=8.0.0` | MIT License | Holger Krekel & Pytest Developers |

---

## 5. Visual Assets & Media

- **Automotive Part Photographs (`static/img/*.jpeg`):**
  - Stored locally for catalog reference (`engine.jpeg`, `break pad.jpeg`, `tyre.jpeg`, `spark plug.jpeg`, etc.).
  - Used strictly for demonstration and educational catalogue reference under fair use.
- **Video Demonstration Files (`*.mp4`):**
  - Excluded from version control via `.gitignore` to prevent repository bloat and respect personal demonstration privacy.

---

## 6. Permissions & Downstream Licensing Summary

1. **Original Code Rights:** Baseline code foundation originated from the original developer and rights holder.
2. **Current Maintenance:** Modified and maintained by Arshid Ahmad Malik.
3. **Attribution Requirement:** Any publication under an independent account must visibly credit the original foundation and current maintainer in `README.md` and `THIRD_PARTY_NOTICES.md`.
4. **No Warranty:** All third-party libraries and platform components are provided "AS IS", without warranties or liabilities of any kind.
