# Thematic Synthesis & 7-Step Peer-Review Revision Guide

Adapted from the non-biomedical academic rigor standards of **K-Dense-AI (`literature-review` v1.11 & `scientific-writing` v2.3)** for Operations Research, Supply Chain Management, and Forecasting theses.

---

## 1. Core Principles for Chapter 2 (Thematic Synthesis)

1. **Organize by Theme and Methodological Tension—NEVER by Author:**
   - **Prohibited ("Book-Report Style"):** *"Clark and Scarf (1960) proved X. Next, Sherbrooke (1968) studied Y. Then Eppen (1979) showed Z."*
   - **Required ("Thematic Synthesis"):** Trace how mathematical assumptions evolve across papers—e.g., how Clark & Scarf's exact DP under stationary backorders hit the curse of dimensionality in multi-location networks, motivating Eppen's variance-pooling bounds and later simulation/SAA approximations.
2. **Anchor Every Stream to One Explicit Positioning Question:**
   - *Stream 1 (Multi-Echelon & Multi-Location):* Why is exact multi-echelon DP intractable for $>1,000$ heterogeneous SKUs under correlated channel demand?
   - *Stream 2 (Risk Pooling):* When do warehouse centralization savings outweigh outbound fulfillment/distance penalties?
   - *Stream 3 (Lateral Transshipment & Virtual Pooling):* How does ex-post virtual pooling dominate fixed channel allocation without physical depot consolidation?
   - *Stream 4 (Decision-Focused Forecasting & Data-Driven SAA):* Why does forecast accuracy (WAPE/RMSE) diverge from inventory cost, and how do empirical residual scenarios hedge non-Gaussian tail risk better than parametric Newsvendor or pure point forecasts?
3. **Close Chapter 2 with the Dual Tables + Explicit Gap Synthesis:**
   - Place **Table A (Detailed Positioning Matrix)** and **Table B (Algorithmic Comparison)** immediately after the four thematic subsections.
   - Write a short bridging synthesis (`2.2.X Positioning of This Study`) summarizing the exact 4–5 structural and algorithmic intersections where **This Thesis** is unique—without claiming superiority on dimensions not tested (e.g., acknowledge single-period static SAA and show that ML helps some segments while hurting intermittent/erratic CZ SKUs).

---

## 2. 7-Step Peer-Review Revision Protocol (Adapted for Thesis Defense)

Whenever responding to reviewer or committee feedback (e.g., thin literature review, missing working-capital quantification, single-period vs. multi-period MOQ/container discussion):

1. **Classify Each Comment:** Tag as *Literature Gap*, *Methodological Extension / Boundary Discussion*, *Quantitative Metric Missing*, or *Operational Validation*.
2. **Map to Affected Artifacts:** Identify exact thesis sections, tables, figures, code notebooks, and result CSVs touched by each comment.
3. **Update Registries, Scripts, & Tables First:** Re-extract any missing numbers directly from verified CSVs (`03a`, `03b`, `03d`, `06`) and update **Table A**, **Table B**, and the expanded reference list BEFORE drafting prose.
4. **Draft Bounded Revisions:** Update Chapter 2 (thematic streams + tables), Chapter 5/6 (working capital & multi-period/MOQ/container discussion), and operational walk-through documentation using verified quantities only.
5. **Re-Run Audits:** Execute `citation-checker` (`check_existence.py`) on the revised bibliography and check consistency across Abstract, Chapter 2, Chapter 5, Chapter 6, and Slides.
6. **Build the Response Matrix:** Fill [Response to Reviewer Comments Template](../resources/reviewer_response_template.md) mapping every reviewer point $\to$ concrete change $\to$ exact page/section/table location.
7. **Human Sign-Off:** Present updated prose, tables, and audit verdict to the author/advisor for final academic approval.

---

## 3. APA 7 Bibliography Rules for OR/SCM & Preprints

- **Journal Articles:** `Author, A. A., & Author, B. B. (Year). Article title in sentence case. *Journal Name in Title Case*, *Volume*(Issue), pages–pages. https://doi.org/...`
- **arXiv Preprints (only if unpublished):** `Author, A. A. (Year). Title. *arXiv preprint arXiv:XXXX.XXXXX*. https://doi.org/10.48550/arXiv.XXXX.XXXXX`
- **Never** leave out a DOI when CrossRef/OpenAlex returns one (e.g., `Zhang, 2003` -> `https://doi.org/10.1016/S0925-2312(01)00702-0`).
- **Flag Weak Venues:** Avoid citing predatory or non-peer-reviewed general repositories when peer-reviewed Q1 equivalents exist for the same concept (e.g., use Silver, Pyke, & Thomas / Syntetos & Boylan / Fildes et al. rather than generic unrefereed summaries for ABC-XYZ).
