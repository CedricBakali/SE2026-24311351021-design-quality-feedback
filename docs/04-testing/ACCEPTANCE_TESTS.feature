Feature: DesignScore existing and proposed acceptance behavior

  @FR-001 @FR-002 @EXISTING
  Scenario: A normal user registers and signs in
    Given a normal user opens the registration page
    When the user submits a unique valid email and a password of at least eight characters
    Then the account is created with the user role
    And the user can sign in

  @FR-008 @FR-027 @EXISTING
  Scenario: A normal user uploads a valid design
    Given the normal user is signed in
    When the user submits a PNG image within the upload limit
    Then the system returns a result URL
    And an owned assessment is saved

  @FR-008 @EXISTING
  Scenario: The system rejects a missing upload
    Given the normal user is signed in
    When the user submits an empty analysis request
    Then the system shows a clear upload error

  # Pending implementation: content-signature validation
  @FR-009 @PROPOSED
  Scenario: A renamed non-image file is rejected
    Given the normal user is signed in
    When the user submits a text file renamed with a PNG extension
    Then the proposed validation rejects the file before persistence

  @FR-016 @FR-020 @EXISTING
  Scenario: The ordinary result stays simple
    Given the normal user owns a completed assessment
    When the user opens the result page
    Then one combined score is shown
    And appearance and intended-use suitability are explained in plain language
    And technical principle scores and model identifiers are not shown

  @FR-019 @EXISTING
  Scenario: All intended uses are assessed
    Given an image and combined score are available
    When the assessment is completed
    Then Social media, Printing, Professional use and General digital sharing are present

  @FR-013 @FR-014 @FR-015 @EXISTING
  Scenario: Missing AI components do not discard the CV assessment
    Given the CV assessment is available
    And CLIP or NIMA cannot be loaded
    When the design is assessed
    Then the available components are combined and renormalized
    And no missing component is silently substituted with zero

  @FR-017 @FR-018 @FR-019 @EXISTING
  Scenario: Poor image quality receives improvement guidance
    Given a completed assessment has a poor combined quality level
    When the result is displayed
    Then the system presents improvement suggestions before or with the suitability guidance

  @FR-022 @EXISTING
  Scenario: A PDF report is downloaded
    Given the normal user owns a completed assessment
    When the user downloads the full report
    Then the response is a genuine PDF attachment

  @FR-007 @FR-022 @EXISTING
  Scenario: An ordinary user cannot view another owner's assessment
    Given two normal users exist
    When one user requests another user's result or PDF
    Then the system denies the request

  @FR-006 @FR-023 @FR-024 @EXISTING
  Scenario: An administrator manages another account
    Given an active administrator is signed in
    And another account has assessments and uploaded designs
    When the administrator deletes that account
    Then the account and its assessments are removed
    And upload cleanup is attempted

  # Proposed scenario: lecturer override does not exist in the current code
  @PROPOSED @NO_IMPLEMENTATION
  Scenario: A proposed lecturer reviews and records an override
    Given a proposed lecturer role and review interface are implemented
    And an assessment already has an original automated score
    When the lecturer submits a new score with a rationale
    Then the original score remains preserved
    And the override and audit record are stored separately
