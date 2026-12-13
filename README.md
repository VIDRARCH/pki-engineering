# Certificate renewal queue

**VIDRARCH / Security Systems Engineer** · [Engineering portfolio](https://vidrarch.github.io/lab.html)

Sort a public certificate inventory by expiry and flag overdue or approaching renewals.

## Run locally

Use Python 3.11 or newer from this folder. No packages, network access or credentials are required.

```sh
python -m unittest -v
python review.py sample.json
```

Open `report.html` locally. Rename the previous report before rerunning. The program refuses to overwrite a file. Compare the ordered sample outcomes with **Review, Review, Clear, Unknown**.

## Data and interpretation

Use ISO calendar dates in UTC for one snapshot. Thirty days is a planning threshold. Exact expiry time, revocation, trust paths, bindings and renewal ownership require separate verification. Never supply private keys or certificate bundles.

Use [sample.json](sample.json) as the input contract. Keep the same field names and types. A malformed record can stop the batch. Keep real inputs outside this checkout. Reports can contain input labels.

```mermaid
flowchart LR
  A[Local JSON] --> B[Validate records]
  B --> C[Apply review rules]
  C --> D[Escaped HTML report]
  D --> E[Human review]
```

## Verification

[Tests](test_review.py) cover expected outcomes, malformed input, escaped HTML and a rule boundary. See [review.py](review.py) for the complete decision logic. These examples make no changes to security settings.
