import { test } from "node:test";
import assert from "node:assert/strict";
import { html, raw } from "../../src/html.js";

test("interpolated values are escaped; nested html and arrays are not double-escaped", () => {
  const evil = `<script>alert("x")</script> & 'q'`;
  assert.equal(String(html`<p>${evil}</p>`), "<p>&lt;script&gt;alert(&quot;x&quot;)&lt;/script&gt; &amp; &#39;q&#39;</p>");
  assert.equal(String(html`<ul>${["a<", "b"].map((x) => html`<li>${x}</li>`)}</ul>`), "<ul><li>a&lt;</li><li>b</li></ul>");
  assert.equal(String(html`${null}${undefined}${false}${0}`), "0");
  assert.equal(String(html`${raw("<b>")}`), "<b>");
});
