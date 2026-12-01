# DesignScore User Manual

**Document status:** As-built implementation guide  
**Application:** DesignScore Flask application  
**Participant:** ______________________________  
**Date:** ______________________________

## 1. Access

Open the application URL supplied by the administrator (normally a local deployment such as `http://127.0.0.1:5000`). The root route sends signed-out users to the login page and signed-in users to the dashboard.

## 2. Create an account

1. Select **Create Account**.
2. Enter a username, email address and password of at least eight characters.
3. Submit the form.

Registration creates a normal `user` account. Administrator accounts must already exist or be provisioned through direct database/user-management procedures.

## 3. Sign in and out

Enter your registered email and password, then select Sign in. Disabled accounts cannot log in. Select **Logout** to clear the session.

## 4. Use the dashboard

After login, the dashboard shows account and assessment information and provides the design upload control.

Supported filename extensions are:

- PNG
- JPG/JPEG
- WEBP
- BMP
- GIF

The configured maximum request size is 10 MB. The uploader extension is checked, but content-signature/MIME validation is not implemented; uploaded content must still be a readable image.

## 5. Analyse a design

1. Open **Dashboard**.
2. Select or drag an image into the upload area.
3. Submit the analysis.
4. Wait while the CV analysis and optional AI components run.
5. Open the returned result page.

The implementation can continue with the rule-based assessment if CLIP or NIMA is unavailable. An unavailable AI result is displayed or stored as unavailable rather than as a zero.

## 6. Interpret the result

The result separates the following views:

- **Rule-based/Design Quality assessment:** eight 0–100 principle scores and an overall 0–100 mean. Letter grades run from A (90+) to E (below 60).
- **Combined score:** a 0–100 score created from available CV, CLIP and NIMA components. Default weights are CV 50%, CLIP 25% and NIMA 25%; separate configuration can change weights. Missing components are excluded and the remaining weights are renormalised.
- **CLIP result:** an optional 0–100 AI visual impression.
- **NIMA result:** an optional native 0–10 aesthetic estimate.
- **Suitability:** automatic guidance for social media, printing, professional use and general digital sharing.

These outputs are guidance, not proof of professional acceptance. The rule-based system is heuristic and the AI components have not been validated by a completed project-specific human-rating study.

## 7. Review principles and feedback

The eight checked principles are:

1. Contrast
2. Colour harmony
3. Typography
4. Alignment
5. White space
6. Readability
7. Layout
8. Visual hierarchy

The page identifies strengths and areas for improvement. Recommendations are normally ordered weakest-first. Images, text, colour and purpose may cause heuristics to miss or misinterpret design qualities.

## 8. View the full report and PDF

From a result page:

- Select **View Full Report** for the report page.
- Select **Download Report** to receive `DesignScore_Assessment_Report.pdf`.
- Use the browser print/save-as-PDF action if the report page is preferable to the generated PDF.

Only the assessment owner or an administrator may open or download a report. Downloaded names and report contents should be checked before distribution.

## 9. View history and profile

- **History** lists the user's most recent 30 assessments.
- **Profile** shows account details, password controls and recent designs.
- **Change Password** requires the current password, a new password of at least eight characters and matching confirmation.

## 10. Privacy and account behaviour

Assessment records are associated with a logged-in account. Direct access to uploaded design files is denied to users who do not own the file or are not administrators. A disabled or deleted account loses access.

An administrator can delete another account. That action permanently removes the account, its assessment records and attempted upload cleanup; users should export or retain any report they need before deletion.

## 11. Common user limitations

- GIF and unusual image encodings may not produce the expected analysis.
- Failed image decoding can leave an uploaded file without a successful assessment record.
- Model-dependent results require locally available or downloadable CLIP/NIMA weights.
- Printing suitability uses pixel dimensions and cannot determine physical printer DPI.
- Logout is currently a GET link; close or end the session without sharing the browser session.

## 12. Support details to provide

Record the following without including passwords:

| Field | Entry |
|---|---|
| Username/email | ______________________________ |
| Route/page | ______________________________ |
| Date and approximate time | ______________________________ |
| File type and size | ______________________________ |
| Visible error message | ______________________________ |
| Browser and version | ______________________________ |
| Screenshot/evidence path | ______________________________ |
