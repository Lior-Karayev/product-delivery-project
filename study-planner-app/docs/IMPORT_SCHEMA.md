# JSON import: schema version 1

This is the file format that the Study Planner browser extension exports and the MVP imports (FR-02.3; PM decision Q1). Building the extension itself is out of scope.

- Machine-readable schema: [`schema/study-planner-import.v1.schema.json`](../schema/study-planner-import.v1.schema.json)
- Sample files: [`fixtures/sample-import.json`](../fixtures/sample-import.json) and [`fixtures/sample-import-updated.json`](../fixtures/sample-import-updated.json), a later export with one changed deadline and new items
- Invalid samples: `fixtures/invalid-*.json`

## Shape

```json
{
  "schemaVersion": 1,
  "source": "study-planner-browser-extension",
  "exportedAt": "2027-03-01T08:00:00+02:00",
  "courses": [
    {
      "externalId": "kin-pdm-301",
      "name": "Product Delivery and Management",
      "code": "PDM-301",
      "sections": [ { "externalId": "pdm-hw", "name": "Homework" } ],
      "assignments": [
        { "externalId": "pdm-a2", "title": "Homework 1", "deadline": "2027-03-14T23:59:00+02:00",
          "section": "pdm-hw", "notes": "optional" }
      ]
    }
  ]
}
```

| Field | Rule |
|---|---|
| `schemaVersion` | Must be `1`. Any other value is rejected with "Unsupported schemaVersion". |
| `externalId` | Stable ID from the source, 1–100 characters (letters, digits and `. _ : -`). Course IDs must be unique in the file. Section and assignment IDs must be unique within their course. |
| `name` / `title` | Required. Maximum length: 120 characters for a course name, 80 for a section name, 200 for an assignment title. |
| `deadline` | Optional. Accepted forms:<ul><li>`null`</li><li>`YYYY-MM-DD`: the end of that day, 23:59</li><li>local `YYYY-MM-DDTHH:MM`</li><li>ISO 8601 with `Z` or an offset: converted to `APP_TIMEZONE`</li></ul> |
| `section` | Optional `externalId` of a section in the same course. An assignment is in at most one section. |
| Limits | 1 MB, 200 courses, 50 sections and 500 assignments per course, 2,000 assignments in total. |
| Other properties | Ignored, so newer exports still import. |

## Import behaviour

1. **The whole file is validated first.** If anything is wrong, nothing is written. The user sees a list of up to 20 problems, each with its path, for example `courses[0].assignments[1].deadline is not a valid date`.
2. **Valid files are merged in one transaction**, matched by `externalId`:

| Item in the file | What happens |
|---|---|
| New | Added |
| Already imported, unchanged | Left as it is (no duplicate) |
| Already imported, changed in the file, not edited by the user | Updated from the file |
| Edited by the user in the app (e.g. new title or deadline, or moved to another section) | **Kept as the user left it** |
| Deleted by the user in the app | **Not restored** |

3. **Completion status is never changed by an import.**
4. **Imports are per account.** The same file imported by two users creates two separate copies.
