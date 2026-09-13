# Data Collection Specification

## Narrative Flows, Policy Response, and Community Information Integrity in Minnesota

## Purpose

This document defines the initial data structure for the exploratory phase of the project.

The collection system is designed around four linked empirical objects:

1. creators and channels;
2. narratives and claims;
3. policy and institutional events;
4. community-space observations.

The structure is provisional and should be revised after pilot collection.

## General collection principles

- Preserve original source URLs whenever possible.
- Record publication date and time when available.
- Separate observed facts from researcher interpretation.
- Preserve platform-specific identifiers where available.
- Do not infer cross-platform influence solely from similarity.
- Record uncertainty explicitly.
- Use stable IDs so records can be linked across inventories.
- Keep sensitive or private community information out of public-facing datasets.
- Use precise program names and event labels whenever possible.

---

# 1. Creator / Channel Inventory

**File:** `data/inventories/creator_channel_inventory.csv`

## Purpose

Identify actors that may produce, amplify, transform, contest, or bridge relevant narratives.

## Proposed fields

### Identification

- `actor_id`
- `actor_name`
- `account_name`
- `actor_type`
- `organization`
- `platform`
- `account_url`
- `platform_account_id`
- `location_or_scope`

### Actor type

Possible initial categories:

- `independent_creator`
- `influencer`
- `journalist`
- `news_outlet`
- `political_media`
- `elected_official`
- `political_organization`
- `government_agency`
- `advocacy_organization`
- `community_media`
- `community_organization`
- `other`

### Research relevance

- `case_family`
- `case_name`
- `narrative_topics`
- `reason_for_inclusion`
- `cross_platform_presence`
- `known_related_accounts`
- `community_orientation`
- `national_or_local_scope`

### Collection status

- `date_identified`
- `collection_priority`
- `collection_status`
- `data_access_method`
- `notes`

---

# 2. Narrative / Claim Inventory

**File:** `data/inventories/narrative_inventory.csv`

## Purpose

Track candidate narratives, recurring frames, and specific claims without treating them as equivalent.

## Proposed fields

### Identification

- `narrative_id`
- `case_family`
- `case_name`
- `working_narrative_label`
- `narrative_description`

### Classification

- `narrative_type`
- `related_program_or_event`
- `target_or_subject`
- `geographic_scope`
- `first_observed_date`
- `first_observed_platform`
- `first_observed_actor_id`

### Claim structure

- `claim_id`
- `claim_text_or_summary`
- `claim_type`
- `claim_status`
- `verification_source`
- `verification_date`
- `verification_notes`

### Circulation

- `platforms_observed`
- `actors_observed`
- `local_to_national`
- `cross_platform_evidence`
- `translation_observed`
- `localization_observed`
- `counter_narrative_observed`
- `correction_or_fact_check_observed`

### Research notes

- `researcher_notes`
- `confidence_in_classification`
- `needs_review`

---

# 3. Policy / Institutional Event Inventory

**File:** `data/inventories/policy_event_inventory.csv`

## Purpose

Create an independent chronology of political, governmental, administrative, legal, and institutional developments.

This inventory should be constructed separately from the narrative timeline so that temporal relationships can later be examined without assuming causality.

## Proposed fields

### Identification

- `event_id`
- `event_date`
- `event_time`
- `event_type`
- `institution_or_actor`
- `government_level`
- `program_or_policy_area`
- `case_family`
- `case_name`

### Event description

- `event_title`
- `event_description`
- `official_source_url`
- `secondary_source_url`
- `source_type`

### Possible event types

- `investigation`
- `audit`
- `compliance_action`
- `criminal_charge`
- `indictment`
- `court_decision`
- `hearing`
- `official_statement`
- `funding_action`
- `administrative_action`
- `program_change`
- `legislative_action`
- `enforcement_action`
- `other`

### Relationship to narrative environment

- `explicit_reference_to_media_or_platform_content`
- `referenced_creator_or_outlet`
- `referenced_claim_or_narrative`
- `documented_link_evidence`
- `relationship_status`

Possible `relationship_status` values:

- `explicit_reference`
- `documented_connection`
- `temporal_overlap_only`
- `no_known_connection`
- `unclear`

### Notes

- `researcher_notes`
- `verification_status`

---

# 4. Community-Space Observation Inventory

**File:** `data/inventories/community_space_inventory.csv`

## Purpose

Document how selected high-stakes narratives appear within ethically accessible immigrant and multilingual community information spaces.

This inventory should not be populated until access, privacy, consent, and possible IRB requirements are resolved.

## Proposed fields

### Space identification

- `community_space_id`
- `space_type`
- `platform_or_medium`
- `community_or_language`
- `public_private_status`
- `access_basis`

### Ethics

- `ethics_review_status`
- `irb_status`
- `consent_required`
- `quotation_allowed`
- `deidentification_required`

### Observation

- `observation_id`
- `observation_date`
- `case_family`
- `case_name`
- `narrative_id`
- `content_form`

Possible `content_form` values:

- `original_post`
- `repost`
- `screenshot`
- `video_clip`
- `translated_content`
- `summary`
- `commentary`
- `forwarded_claim`
- `correction`
- `discussion`

### Interpretation

- `language`
- `translation_present`
- `localization_present`
- `verification_discussion_present`
- `source_questioning_present`
- `community_response_notes`

### Data handling

- `raw_content_retained`
- `retention_location`
- `researcher_notes`

---

# Record linkage

The inventories should be linked through stable IDs.

- `actor_id` → creator/channel inventory
- `narrative_id` → narrative inventory
- `event_id` → policy-event inventory
- `community_space_id` → community-space inventory

Shared identifiers such as `case_family` and `case_name` will allow records to be connected across files.

## Initial case-family values

### `fraud_and_public_programs`

Initial cases:

- `feeding_our_future`
- `child_care_assistance`

### `immigration_enforcement_and_public_response`

Initial cases:

- `renee_good_killing`
- `alex_pretti_killing`

These identifiers describe the organizational structure of the project and should not be interpreted as coding conclusions.

---

# Pilot collection principle

The first collection round should be deliberately small.

Its purpose is to test:

- whether the proposed fields are useful;
- which fields can actually be collected consistently;
- where platform access creates limitations;
- whether the case boundaries are workable;
- how much researcher judgment is required;
- what additional ethical or methodological rules are needed.

The data structure should be revised after pilot collection before large-scale collection begins.
