# Leaked Credential Incident Response Runbook

## Scenario

A teammate accidentally pushed a working cloud API key to a public GitHub repository. The credential has been publicly exposed for approximately 20 minutes.

## Incident Response Procedure

### 1. Revoke the exposed credential immediately

Contact the cloud provider and revoke or disable the exposed API key.

**Justification:** Anyone who has accessed the public repository may have copied the credential. Revoking it prevents further use of the compromised key.

### 2. Generate and securely store a replacement credential

Create a new API key and store it in an approved secrets manager. Update the application or services that depend on the credential.

**Justification:** The application needs a valid credential to continue operating securely. The replacement must not be committed to Git.

### 3. Investigate possible unauthorized usage

Review cloud provider audit logs and access records for suspicious activity during and after the exposure period.

**Justification:** The exposed credential may have been used by an unauthorized person. Reviewing activity helps identify possible misuse and its impact.

### 4. Notify the responsible team

Inform the project lead, security team, and other relevant team members about the incident. Record the time of discovery, actions taken, and affected services.

**Justification:** Communication ensures that everyone understands the incident and can coordinate the response.

### 5. Remove the exposed credential from the current repository version

Remove the secret from the affected file, replace it with an environment variable or secure secret-management reference, and commit the correction.

**Justification:** This prevents the credential from appearing in the latest version of the application.

### 6. Review and clean Git history

Assess the repository history and coordinate appropriate history-cleaning measures if necessary. Inform collaborators before rewriting shared history.

**Justification:** Removing a file from the latest commit does not remove its contents from previous commits. History cleaning reduces continued exposure but cannot guarantee that existing copies have disappeared.

### 7. Improve preventive controls

Introduce secret scanning, pre-commit checks, restricted repository access where appropriate, and team awareness training.

**Justification:** Preventive controls reduce the likelihood of similar incidents occurring again.

## Why History Rewriting Is Not the First Action

Rewriting Git history is not the first response because it does not invalidate an exposed credential. Someone may already have copied the key or used it. The immediate priority is to revoke the credential and prevent further unauthorized access.

History rewriting is also insufficient by itself because other people may already have cloned the repository, downloaded its contents, or retained copies of the exposed commit. Therefore, credential revocation and rotation remain essential even after repository history has been cleaned.

## Conclusion

A leaked credential must be treated as compromised immediately. The response should prioritize revocation, secure replacement, investigation, communication, repository cleanup, and preventive controls.
