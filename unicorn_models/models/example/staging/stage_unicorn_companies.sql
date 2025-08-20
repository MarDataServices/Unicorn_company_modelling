{{ config(materialized='table') }}
SELECT
    "Company",
    "Valuation",
    "Industry",
    "City",
    "Country",
    "Year Founded",
    "Funding"
FROM {{ source('public', 'unicorn_companies') }}

