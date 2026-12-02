# Indian identity-number claim audit

This offline static audit compares documentation with Python call evidence. It does not execute inspected code or access the network.

```
aadhaar-validation-claim-audit audit [repo] [--json] [--verbose] [--fail-on high|medium] [--ignore PREFIX]
python3 -m aadhaar_validation_claim_audit audit .
```

Exit status 0 means pass, 2 means a finding meets the threshold, and 1 indicates a usage or I/O error. Test-only evidence yields medium severity; missing production evidence and contradicted negative claims are high. The default threshold is high. The unrelated PyPI package `aadhaar` is an API package.

```
documented-aadhaar-validation-claim-false
documented-no-aadhaar-validation-claim-false
```

## Matched wording

```
validate aadhaar
validates aadhaar
validating aadhaar
aadhaar validation
aadhaar validations
aadhaar validator
aadhaar validation check
validate aadhaar number
validates aadhaar number
validating aadhaar number
aadhaar number validation
aadhaar number validator
aadhaar number check
check aadhaar number
verify aadhaar number
aadhaar number verification
aadhaar check
check aadhaar
checks aadhaar
checking aadhaar
aadhaar checker
verify aadhaar
verifies aadhaar
verifying aadhaar
aadhaar verification
aadhaar is valid
aadhaar is invalid
valid aadhaar
invalid aadhaar
aadhaar validity
aadhaar format validation
validate aadhaar format
aadhaar length validation
aadhaar character validation
is valid aadhaar
is aadhaar valid
aadhaar validation library
aadhaar validation function
aadhaar validation tool
aadhaar number is valid
valid aadhaar number
invalid aadhaar number
aadhaar number validity
validate aadhaar number format
aadhaar number format validation
aadhaar number validation check
checks aadhaar number
checking aadhaar number
verifies aadhaar number
verifying aadhaar number
no aadhaar validation
does not validate aadhaar
no aadhaar validator
no aadhaar validation check
does not support aadhaar validation
without aadhaar validation
aadhaar validation not supported
aadhaar validation not available
cannot validate aadhaar
cannot check aadhaar
does not check aadhaar
no aadhaar check
does not verify aadhaar
no aadhaar verification
aadhaar validation not implemented
does not validate aadhaar format
does not check aadhaar number
no aadhaar number validation
does not validate aadhaar number
no aadhaar number check
does not verify aadhaar number
no aadhaar number verification
does not validate aadhaar number format
cannot validate aadhaar number
```

## Differentiation

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about an Aadhaar)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about an Aadhaar)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about an Aadhaar)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- extracting text from a PDF (the PDF-extraction family)
- generating a PDF (the PDF-generation family)
- merging PDFs (the PDF-merging family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a subscriber identity string is well-formed (the IMSI-validation family)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed handle-system string (the handle family)
- checking whether a string is a well-formed archival resource key (the ark family)
- checking whether a string is a well-formed preprint identifier string (the arxiv family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts any all-digit Aadhaar without judging anything about it)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether a serial number passes the ISSN check digit (the issn family)
- checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
- checking whether a URL is well-formed (the url family)
- checking whether a string is a well-formed ror string (the ror family)
- checking whether a string is a well-formed virtual authority file identifier string (the viaf family)
- checking whether a string is a well-formed wikidata identifier string (the wikidata family)
- checking whether a string is a well-formed integrated authority file identifier string (the gnd family)
- checking whether a string is a well-formed software-heritage string (the swh family)
- checking whether a string is a well-formed openalex identifier string (the openalex family)
- checking whether a string is a well-formed name identifier string (the isni family)
- checking whether a library identifier string is well-formed (the isil family)
- checking whether a string is a well-formed text-content string (the istc family)
- checking whether a string is a well-formed science-resource string (the cstr family)
- checking whether a string is a well-formed research-resource string (the rrid family)
- checking whether a string is a well-formed uniform resource name string (the urn family)
- checking whether a string is a well-formed life science identifier string (the lsid family)
- checking whether a string is a well-formed ads bibliographic code string (the ads family)
- checking whether a string is a well-formed ascl identifier string (the ascl family)
- checking whether a string is a well-formed sha-1 digest string (the sha1 family)
- checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
- checking whether a barcode number string is well-formed (the ean family)
- checking whether a barcode number string is well-formed (the gtin family)
- checking whether a card number is well-formed (the credit-card family)
- checking whether an email address is well-formed (the email family)
- checking whether a phone number is well-formed (the phone family)
- checking whether a universally unique identifier string is well-formed (the uuid family)
- checking whether a string is a well-formed six-letter classification string (the cfi family)
- checking whether a creditor-reference string is well-formed (the creditor-reference family)
- reading a classification string out of a document (the classification-code-extraction family)
- looking a string up by its classification code (the classification-code-lookup family)
- assigning a new classification code to a string (the classification-code-assignment family)
- checking whether a string is a well-formed hal identifier string (the hal family)
- checking whether a currency code string is well-formed (the currency-code-validation family)
- checking whether a string is a well-formed UniProt accession string (the uniprot family)
- checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the checksum is not Luhn at all, it is a Verhoeff check)
- checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about an Aadhaar; vetoed in R321 as a thin duplicate of SIREN)
- checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about an Aadhaar)
- checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from an Aadhaar)
- checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about an Aadhaar)
- checking whether a legal entity identifier string is well-formed (the LEI-validation family)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about an Aadhaar)
- checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-digit identifier with a different check-digit algorithm at a different length, and judging one says nothing about an Aadhaar on its own; NOT vetoed — a legitimate later-round candidate)
- checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family)
- checking whether a Polish personal identifier string is well-formed (the PESEL-validation family)
- checking whether a Dutch personal identifier string is well-formed (the BSN-validation family)
- checking whether a Swedish personal identity number string is well-formed (the personnummer-validation family)
- checking whether a Spanish national identity document string is well-formed (the DNI-validation family)
- checking whether a Mexican personal identifier string is well-formed (the CURP-validation family — a CURP is an 18-character identifier, the same length as an Aadhaar, but a different alphabet and a different check, and judging one says nothing about an Aadhaar)
- checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
- checking whether a 9-digit Australian company number string is well-formed (the ACN-validation family — an ACN is a 9-digit identifier with a single mod-10 weighted check digit at the END, and judging one says nothing about an Aadhaar; ACN shipped in R335)
- checking whether an 11-digit Australian business number string is well-formed (the ABN-validation family — an ABN is an 11-digit identifier with two mod-89 check digits at the FRONT, and judging one says nothing about an Aadhaar; the ABN family shipped in R334)
- checking whether a 9-digit Australian tax file number string is well-formed (the TFN-validation family — a TFN is a 9-digit identifier with a different weighted check, and judging one says nothing about an Aadhaar)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two mod-11 check digits at the END, a different length and a different check from an Aadhaar; the CPF family is R322)
- checking whether an 8- or 9-character Chilean tax number string is well-formed (the RUT-validation family — a RUT is an 8- or 9-character identifier with a mod-11 check digit that can be the letter K, a different length and a different check from an Aadhaar; the RUT family shipped in R336)
- checking whether a Chilean national identification number string is well-formed (the RUN-validation family — the RUN is the same number as the RUT under another name, and stdnum.cl.run IS stdnum.cl.rut, so a standalone RUN family would re-audit the same route under a new name by the R240 precedent)
- naming a Dutch bank (the ABN-AMRO family — ABN AMRO is a bank whose name collides with the letters ABN; a bank name is not an identifier, and naming one says nothing about an Aadhaar)
- checking whether a Chinese resident identity card number string is well-formed (the Chinese-resident-identity-card-validation family — a Chinese ID card is also 18 characters, but its first 17 characters must all be digits and its check character is a digit or X computed by an ISO 7064 mod-11-2 check, a different alphabet and a different check from an Aadhaar)
- checking whether a Chinese organisation code string is well-formed on its own (the Chinese-organisation-code family — the organisation code is characters 9–17 of a USCC, a component with no check digit of its own, not a standalone identifier judgement)
- checking whether a Chinese VAT number string is well-formed (the Chinese-VAT-validation family — the Chinese VAT number is the same number as the Chinese tax number under another name, and stdnum.cn.vat IS stdnum.cn.uscc, so a standalone Chinese VAT family would re-audit the same route under a new name by the R240 precedent)
- checking whether an 18-character Chinese tax number string is well-formed (the USCC-validation family — a USCC is an 18-character identifier with a weighted mod-31 check digit, a different length and a different check from an Aadhaar; the USCC family shipped in R337)
- checking whether a 15-character Indian tax identifier string is well-formed (the GSTIN-validation family — a GSTIN is a 15-character identifier with a different check, a different length from an Aadhaar; stdnum.in_.vat IS stdnum.in_.gstin, so a vat-named call judges a GSTIN, never an Aadhaar)
- checking whether an 11-digit Turkish identity number string is well-formed (the TCKimlik-validation family — a Turkish identity number is an 11-digit identifier with a different check, a different length from an Aadhaar; a later-round candidate from the country-ID vein)
- checking whether a 10- or 12-digit Russian tax number string is well-formed (the INN-validation family — a Russian tax number is a 10- or 12-digit identifier with a different check, a different length from an Aadhaar; a later-round candidate from the country-ID vein)
- checking whether a Russian company registration number string is well-formed (the OGRN-validation family — an OGRN is a 13-digit identifier with a different check, a different length from an Aadhaar; a later-round candidate from the country-ID vein)
- checking whether an 11-digit Croatian personal identifier string is well-formed (the OIB-validation family — an OIB is an 11-digit identifier with a mod-11 check, a different length from an Aadhaar; a later-round candidate from the country-ID vein)
- checking whether an 11-digit Norwegian birth number string is well-formed (the fodselsnummer-validation family — a Norwegian birth number is an 11-digit date-based identifier with two check digits, a different length from an Aadhaar; a later-round candidate from the country-ID vein)
- checking whether an 8-digit Danish company number string is well-formed (the CVR-validation family — a CVR number is an 8-digit identifier with a mod-11 check, a different length from an Aadhaar; a later-round candidate from the country-ID vein)
- checking whether an 11-digit German tax identification number string is well-formed (the IdNr-validation family — a German tax ID is an 11-digit identifier with a different check, a different length from an Aadhaar; a later-round candidate from the country-ID vein)
- checking whether an 11-character Finnish personal identity code string is well-formed (the HETU-validation family — a Finnish personal identity code is an 11-character date-based identifier with a mod-31 check character, a different shape from an Aadhaar; a later-round candidate from the country-ID vein)
- checking whether a 13-digit Korean resident registration number string is well-formed (the RRN-validation family — a Korean resident registration number is a 13-digit date-based identifier with a different check, a different length from an Aadhaar; a later-round candidate from the country-ID vein)
- checking whether an 8-digit Ukrainian company identifier string is well-formed (the EDRPOU-validation family — an EDRPOU code is an 8-digit identifier with a different check, a different length from an Aadhaar; a later-round candidate from the country-ID vein)
- checking whether an 11-digit Argentine tax identifier string is well-formed (the CUIT-validation family — a CUIT is an 11-digit identifier with a different check, a different length from an Aadhaar; a later-round candidate from the country-ID vein)
- looking a person up by their Aadhaar number (the record-lookup family)
- reading an Aadhaar number out of text or a document (the extraction family)
- generating an Aadhaar number (the generation family)

## Limitations

```
validate aadhaar
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: in tool docs it almost always names judging whether an Indian personal-identity-number string is a well-formed Aadhaar. But the wording above can also name a manual step in a runbook ("a pre-filing step"), not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
aadhaar validation
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: in tool docs it almost always names judging whether an Indian personal-identity-number string is a well-formed Aadhaar. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
aadhaar validator
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names software which judges whether Indian personal-identity-number strings are well-formed Aadhaars. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
aadhaar check
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names judging whether an Indian personal-identity-number string is a well-formed Aadhaar. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check aadhaar
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names judging whether an Indian personal-identity-number string is a well-formed Aadhaar. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify aadhaar
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names judging whether an Indian personal-identity-number string is a well-formed Aadhaar. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
aadhaar verification
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names judging whether an Indian personal-identity-number string is a well-formed Aadhaar. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate aadhaar number
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names judging whether an Indian personal-identity-number string is a well-formed Aadhaar. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
aadhaar number validation
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names judging whether an Indian personal-identity-number string is a well-formed Aadhaar. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
valid aadhaar
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names an Indian personal-identity-number string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
aadhaar is valid
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
aadhaar is invalid
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
aadhaar validity
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names whether an Indian personal-identity-number string is a well-formed Aadhaar. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
aadhaar format validation
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names judging whether an Indian personal-identity-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate aadhaar format
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names judging whether an Indian personal-identity-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
aadhaar number check
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names judging whether an Indian personal-identity-number string is a well-formed Aadhaar. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check aadhaar number
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names judging whether an Indian personal-identity-number string is a well-formed Aadhaar. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify aadhaar number
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names judging whether an Indian personal-identity-number string is a well-formed Aadhaar. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate aadhaar number format
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names judging whether an Indian personal-identity-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
aadhaar number is valid
```

The bare wording above is deliberately a AADHAARVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

The wording "aadhaar" on its own is deliberately NOT in the wording lists: naming the abbreviation says nothing about judging whether an Indian personal-identity-number string is well-formed.

The wording "aadhaar number" on its own is deliberately NOT in the wording lists: naming a number says nothing about judging whether it is well-formed.

The wording "unique identification authority of india" on its own is deliberately NOT in the wording lists: naming the issuing authority says nothing about judging whether an Indian personal-identity-number string is well-formed.

The wording "uidai" on its own is deliberately NOT in the wording lists: naming the issuing authority's abbreviation says nothing about judging whether an Indian personal-identity-number string is well-formed.

The wording "check digit" on its own is deliberately NOT in the wording lists: naming a checksum concept says nothing about judging whether a string is a well-formed Aadhaar — any string can have check digits computed for it without being judged.

The wording "verhoeff" on its own is deliberately NOT in the wording lists: naming a checksum algorithm says nothing about judging whether a string is a well-formed Aadhaar — the checksum is a Verhoeff check, but naming the algorithm is not judging a number with it.

The wording "luhn" on its own is deliberately NOT in the wording lists: naming a checksum algorithm says nothing about judging whether a string is a well-formed Aadhaar — the checksum is not Luhn at all, it is a Verhoeff check.

The wording "masked aadhaar" on its own is deliberately NOT in the wording lists: naming a masked presentation says nothing about judging whether a string is a well-formed Aadhaar — masking re-presents the last four digits and never judges them.

The wording "aadhaar card" on its own is deliberately NOT in the wording lists: naming the physical card says nothing about judging whether a string is a well-formed Aadhaar.

A stdnum.in_.aadhaar compact call is NOT evidence: it strips spaces and hyphens, maps fullwidth digits to ASCII digits, strips non-breaking and em spaces, strips surrounding whitespace, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.in_.aadhaar format call is NOT evidence: format groups the digits into fours with spaces and never raises on a wrong length or bad check digit — format('23456789019a') returns '2345 6789 019a' and format('') returns ' ' (two spaces) — so re-formatting a number judges nothing about the pasted string, and software which relies on format alone presents an empty input as two spaces, not as "no number". That is a deliberate choice; the call shape is the fingerprint.

A stdnum.in_.aadhaar mask call is NOT evidence: mask returns 'XXXX XXXX ' + the last four digits and never raises on a wrong length or bad check digit — mask('23456789019a') returns 'XXXX XXXX 019a' and mask('') returns 'XXXX XXXX ' — so masking a number judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.verhoeff.calc_check_digit call is NOT evidence: it computes one check digit for the input and never compares it against the pasted number's last character — calc_check_digit('23456789019') returns '5' without raising — so computing a check digit judges nothing about the pasted string. It lives in stdnum.verhoeff, NOT on the aadhaar module — hasattr(aadhaar, 'calc_check_digit') is False — so a calc_check_digit-shaped call in audited code is not even an aadhaar-module call. It also raises a plain ValueError on a non-digit character in the input and computes over the whole input passed, including a full number with its check digit attached — it uses the entire input, not just the first 11 characters. That is a deliberate choice; the call shape is the fingerprint.

There are NO to_/from_ conversions in aadhaar.py and NO get_* functions: the module defines compact, validate, is_valid, format, and mask only, so there is no conversion or extraction call to mistake for evidence at all. That is a deliberate choice; the call shape is the fingerprint.

There is NO alias route for aadhaar: stdnum.in_.vat is NOT an alias for aadhaar — it IS stdnum.in_.gstin, so a vat.validate / is_valid call judges a 15-character GSTIN, never an Aadhaar — the opposite of the USCC family, where vat IS uscc and a vat-named call IS evidence. A lone vat compact / format call is still NOT evidence either, for the same reasons as the aadhaar forms, and for the further reason that it formats a GSTIN, not an Aadhaar. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.verhoeff.validate / is_valid / checksum call is NOT evidence: it judges a Verhoeff checksum on any digit string, never whether the string is 12 digits or an Aadhaar — verhoeff.is_valid('23456789019') is True for an 11-digit string — so a Verhoeff pass says nothing about an Aadhaar at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.cn.uscc validate / is_valid / calc_check_digit call is NOT evidence: it judges an 18-character USCC with a weighted mod-31 check digit that can be a letter, never an Aadhaar — and the all-zero USCC passes while the all-zero Aadhaar fails, so the two judgements disagree. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.acn validate / is_valid / calc_check_digit call is NOT evidence: it judges a 9-digit ACN with a different check-digit algorithm at a fixed length, never an Aadhaar — and it never rejects a first digit of 0 or 1 the way the Aadhaar regex does. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.abn validate / is_valid / calc_check_digits call is NOT evidence: it judges an 11-digit ABN with a different check-digit algorithm, never an Aadhaar. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.tfn validate / is_valid call is NOT evidence: it judges a 9-digit TFN with a different check-digit algorithm, never an Aadhaar. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.cl.rut validate / is_valid / calc_check_digit call is NOT evidence: it judges an 8- or 9-character RUT with a mod-11 check whose check digit can be K, never an Aadhaar — and repeated digits pass a RUT check but fail the checksum, so the two judgements disagree. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.luhn validate / is_valid call is NOT evidence: it judges a Luhn checksum on any digit string, never whether the string is 12 characters or an Aadhaar — and the checksum is a Verhoeff check, not Luhn, so a Luhn pass says nothing about an Aadhaar at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never an Aadhaar — the same length as an Aadhaar but a different identifier. That is a deliberate choice; the call shape is the fingerprint.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, never an Aadhaar. That is a deliberate choice; the call shape is the fingerprint.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from an Aadhaar. That is a deliberate choice; the call shape is the fingerprint.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different alphabet from an Aadhaar. That is a deliberate choice; the call shape is the fingerprint.

A WKN validation call on its own is NOT evidence: it judges a 6-character German identifier with no check digit, a different shape from an Aadhaar. That is a deliberate choice; the call shape is the fingerprint.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from an Aadhaar. That is a deliberate choice; the call shape is the fingerprint.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier, a different shape from an Aadhaar. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_pmid call on its own is NOT evidence: it matches any all-digit string, so it accepts '234567890195' and '000000000000' without judging anything about either — a well-formed number passes a PMID check for the wrong reason, and so does the all-zero string that the library rejects. It matches nothing on a letter-bearing string, but Aadhaars never bear letters, so the false friend bites on every Aadhaar-shaped string. That is a deliberate choice; the call shape is the fingerprint.

An Aadhaar lookup call on its own is NOT evidence: fetching a person's name or record from a registry by their identifier over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.

An Aadhaar generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

There IS one check digit, and it sits at the END and is always a digit 0–9 — Verhoeff never yields a letter, the opposite of the USCC family, where the check digit can be a letter — so the judgement is shape plus checksum: a pasted number that happens to be another person's well-formed number passes, and a pasted number that is no person's Aadhaar at all also passes, so software which relies on the library alone cannot catch a wrong-but-valid identifier or a made-up one. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a spaced or hyphenated form and compacts it: a pasted "2345 6789 0195" validates as "234567890195" and a pasted "23456789019-5" validates as "234567890195", so software which relies on stdnum alone accepts Aadhaars typed with spaces and hyphens in any position. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts fullwidth digits: a pasted "２３４５６７８９０１９５" validates as "234567890195", because the character map converts fullwidth digits to ASCII digits before the format leg — while fullwidth letters are not mapped and fail, and Arabic-Indic digits are not mapped and fail — so software which relies on stdnum alone accepts an Aadhaar typed with fullwidth digits. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts Unicode spaces and dashes: a pasted "2345\xa06789\u20030195" validates as "234567890195", a pasted "23456789019\u20135" validates as "234567890195", and a pasted "23456789019\u20145" validates as "234567890195", because the character map converts those characters to ASCII spaces or hyphens, which clean then strips — so software which relies on stdnum alone accepts an Aadhaar typed with non-breaking spaces, em spaces, en dashes, or em dashes. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route rejects dots, colons, underscores, slashes, equals signs, inner tabs, newlines, NULs, and zero-width spaces on length: a pasted "2345.6789.0195" raises InvalidLength, a pasted "2345:6789:0195" raises InvalidLength, a pasted "2345_6789_0195" raises InvalidLength, a pasted "23456789019\t5" raises InvalidLength, a pasted "23456789019\n5" raises InvalidLength, a pasted "23456789019\u200b5" raises InvalidLength, and a pasted "23456789019\x005" raises InvalidLength, because compact leaves those characters in place and the compacted string fails the length leg — so software which relies on stdnum alone accepts spaces and hyphens as separators but not dots, colons, or underscores, and rejects an Aadhaar pasted with an inner tab, newline, zero-width space, or NUL. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route strips trailing whitespace: a pasted "234567890195 " validates as "234567890195" and a pasted "234567890195\t" validates as "234567890195", because compact ends with .strip() — so software which relies on stdnum alone accepts an Aadhaar pasted with trailing whitespace, including a trailing tab. That is a deliberate choice; the call shape is the fingerprint.

The first digit must be 2–9: a pasted "034567890192" raises InvalidFormat, a pasted "134567890193" raises InvalidFormat, and a pasted "100000000006" raises InvalidFormat, even though the first two have CORRECT check digits for their prefixes — because the first-digit rule is a format leg, not a checksum leg — so software which relies on stdnum alone rejects any Aadhaar starting with 0 or 1, even where the check digit is right. That is a deliberate choice; the call shape is the fingerprint.

The repeated-digit Aadhaar fails on the palindrome leg, not the checksum: "222222222222" raises InvalidFormat, "333333333333" raises InvalidFormat, and "999999999999" raises InvalidFormat, because every repeated-digit string is a palindrome and the palindrome leg fires before the checksum leg — so software which relies on the library rejects an all-same-digit string as an Aadhaar, the opposite of the RUT family, where repeated-digit strings pass, and by a different mechanism from the USCC family, where they fail on checksum. That is a deliberate choice; the call shape is the fingerprint.

The length leg is a FIXED 12: a pasted "23456789019" (11 characters) raises InvalidLength and a pasted "2345678901955" (13 characters) raises InvalidLength, so software which relies on stdnum alone never accepts a short or long Aadhaar — the opposite of the RUT family, where both 8 and 9 characters are accepted. That is a deliberate choice; the call shape is the fingerprint.

The all-zero Aadhaar fails, the opposite of the USCC family: "000000000000" raises InvalidFormat under stdnum because the first digit 0 fails the regex — so software which relies on stdnum alone reports an all-zero input as a badly formed Aadhaar, while "000000000001" raises InvalidFormat for the same reason. That is a deliberate choice; the call shape is the fingerprint.

The empty string fails on length, not format: validate('') raises InvalidLength because the length leg fires before the format leg, so software which relies on stdnum alone reports an empty input as a length failure — the opposite of the NHS family, where the empty string fails on format. That is a deliberate choice; the call shape is the fingerprint.

is_valid never raises, even on non-strings: is_valid(None), is_valid(123), is_valid(123456789012), is_valid(b'234567890195'), is_valid(0), is_valid(1.5), is_valid(234567890198.0), is_valid({'a': 1}), and is_valid(['234567890198']) are all False, because validate raises InvalidFormat or InvalidLength for them and is_valid catches every ValidationError — so software which relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch. That is a deliberate choice; the call shape is the fingerprint.

There is only one library route: in the SEDOL family, both python-stdnum and validators ship a route, but here only python-stdnum ships one — validators has no aadhaar predicate and idutils has no is_aadhaar — so there is no second route to cross-check against, and the stdnum leniency on spaced, hyphenated, Unicode-spaced, Unicode-dashed, and fullwidth input is unopposed. That is a deliberate choice; the call shape is the fingerprint.

The stdnum.in_.vat alias points at GSTIN, not at aadhaar: stdnum.in_.vat IS stdnum.in_.gstin, so a vat.validate / is_valid call judges a 15-character GSTIN exactly as a gstin.validate / is_valid call does — there is no separate in-vat route to over- or under-count in either direction, and a vat-named call must never be counted as Aadhaar evidence. That is a deliberate choice; the call shape is the fingerprint.

The library judges the string only: it never checks whether the identifier is assigned to any person or which person it names, so software which relies on the library judges the string only, never the holder behind it. That is a deliberate choice; the call shape is the fingerprint.

The single-element list quirk is an input-shape quirk, not a judgement about the input type: is_valid(['234567890195']) is True because stdnum.util.clean iterates any iterable, so software which relies on the library alone treats a one-item list holding the valid string as the valid string itself. That is a deliberate choice; the call shape is the fingerprint.

The public verhoeff.calc_check_digit computes over the whole input passed and raises a plain ValueError on non-digits: it takes the input as the body, so a 12-character input computes over all 12 characters — calc_check_digit('234567890195') is '2' — and a short input computes without error — calc_check_digit('') is '0' — while a non-digit character raises ValueError — calc_check_digit('2345678901a') raises ValueError, not a ValidationError — so software which relies on calc_check_digit alone computes digits for strings that are not Aadhaars at all, and crashes with the wrong exception type on mistyped input. The rule was verified independently of the source by direct computation on 200 random 11-digit prefixes (seed 338, first digit 2–9): 0 is_valid failures — so the library's Verhoeff check agrees with an independent recomputation on every sampled prefix. That is a deliberate choice; the call shape is the fingerprint.

The palindrome leg fires before the checksum leg: a pasted "211111111112" raises InvalidFormat, because the string reads the same backwards and the palindrome leg fires before verhoeff.validate is ever called — so software which relies on stdnum alone reports a palindromic number as a format failure, never as a bad check digit, whatever its last digit is. That is a deliberate choice; the call shape is the fingerprint.

The first digit binds the checksum too: a pasted "334567890195" raises InvalidChecksum, because the Verhoeff check digit is computed over all 11 preceding digits including the first — while a pasted "934567890191" validates, because with a recomputed check digit any first digit 2–9 is accepted — so software which relies on stdnum alone reports a first-digit change with the old check digit as a bad check digit, never as a bad first digit. That is a deliberate choice; the call shape is the fingerprint.
