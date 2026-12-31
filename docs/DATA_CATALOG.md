# Data Catalog and Knowledge Source Register

This register defines planned data sources, their purpose and handling.

## Source categories

  -------------------------------------------------------------------------------------
  Source            Examples           Primary use                 Handling
  ----------------- ------------------ --------------------------- --------------------
  TXT               Company policies   Knowledge retrieval         Parse, chunk, embed,
                    and procedures                                 index

  PDF               Manuals, incident  Knowledge retrieval         Extract text; OCR if
                    guides, technical                              scanned
                    references                                     

  Excel             SLA matrices,      Structured lookup or        Parse tables and
                    product plans,     selective RAG               validate schema
                    business tables                                

  CSV               Ticket samples and Classification/evaluation   Structured
                    evaluation cases                               processing

  HTML              Help articles      Knowledge retrieval         Extract main content
                                                                   and metadata

  Websites          Public             Knowledge retrieval         Controlled
                    product/security                               crawler/loader
                    documentation                                  

  REST APIs         Account, order,    Live investigation          Authenticated API
                    payment services                               calls

  PostgreSQL        Tickets, accounts, System of record            Controlled
                    orders,                                        repository/service
                    transactions                                   layer

  GraphQL           Optional           Integration exercise        Typed API client
                    enterprise API                                 
  -------------------------------------------------------------------------------------

## Initial synthetic corpus targets

-   At least 25 substantial TXT documents.
-   At least 8 selected PDF resources.
-   Excel files for product plans, SLA matrix and business tables.
-   CSV files for synthetic tickets and evaluation cases.
-   HTML/web resources for technical knowledge.
-   Mock REST services for account, order and payment information.
-   PostgreSQL records for tickets, customers, orders, subscriptions,
    payments and approvals.

## Proposed TXT document groups

### Billing

-   Billing and subscription policy
-   Payment failure troubleshooting
-   Invoice disputes
-   Tax and billing FAQs
-   Payment retry and reconciliation procedure

### Technical

-   Login/authentication troubleshooting
-   API error reference
-   Application error troubleshooting
-   Service outage procedure
-   Network/connectivity troubleshooting

### Account

-   Account management policy
-   MFA setup and recovery
-   Password reset procedure
-   Account lockout procedure
-   User roles and permissions

### Cancellation and refunds

-   Subscription cancellation policy
-   Refund eligibility policy
-   Refund exceptions
-   Payment reversal procedure

### Orders and delivery

-   Order processing policy
-   Order status and tracking procedure
-   Delivery delays and exceptions
-   Missing or damaged order procedure

### General support and governance

-   Support ticket lifecycle
-   SLA policy
-   Escalation matrix
-   Customer communication guidelines
-   Security incident reporting
-   Data privacy and acceptable use

## Metadata baseline

Candidate fields: - `document_id` - `source_uri` - `file_name` -
`document_type` - `department` - `category` - `version` -
`effective_from` - `effective_to` - `status` - `owner` -
`access_classification` - `tenant_id` where applicable -
`ingestion_timestamp` - `content_hash` - `page_number` or source
location

Define required and optional fields during ingestion design.

## Licensing and privacy

-   Record origin and licence for every external resource.
-   Respect attribution and non-commercial requirements.
-   Do not put real customer or employee data into the learning corpus.
-   Label synthetic records clearly.
-   Never commit secrets, tokens, credentials or private source data.
