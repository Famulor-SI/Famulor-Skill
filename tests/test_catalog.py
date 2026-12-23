"""Offline contract coverage and public projection regression checks."""
import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/famulor-skill"


def module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


sync = module(ROOT / "scripts/sync-api-catalog.py", "sync_api_catalog")
lookup = module(SKILL / "scripts/find-operation.py", "find_operation")


class PublicCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = json.loads((SKILL / "references/api/catalog.json").read_text())
        cls.inbox_preview = json.loads((ROOT / "tests/fixtures/history-inbox-preview.json").read_text())

    def test_unique_complete_release_catalog(self):
        operations = self.catalog["operations"]
        self.assertEqual(len(operations), 674)
        index = {op["operationId"]: op for op in operations}
        self.assertEqual(index["getWorkspaceBriefing"]["method"], "GET")
        self.assertEqual(index["getAnonymousCallBlocking"]["method"], "GET")
        self.assertEqual(index["updateAnonymousCallBlocking"]["method"], "PATCH")
        self.assertEqual(index["updateAnonymousCallBlocking"]["path"], "/settings/anonymous-calls")
        comparison = index["compareAssistantTest"]
        self.assertEqual(comparison["method"], "POST")
        self.assertEqual(comparison["cli"]["command"], "compare-assistant-test")
        self.assertEqual({f["name"] for f in comparison["cli"]["bodyFields"]}, {"confirmation_id", "version_id"})
        self.assertEqual(len({op["operationId"] for op in operations}), 674)
        self.assertEqual(len({(op["method"], op["path"]) for op in operations}), 674)
        self.assertEqual(len({op["group"] for op in operations}), 43)
        self.assertEqual(sum(op["cli"]["hidden"] for op in operations), 2)
        for op in operations:
            self.assertEqual(op["sdkMethod"], "client.api." + op["operationId"])
            self.assertFalse(op["path"].startswith(("/api/", "/admin/", "/internal/")))

    def test_history_inbox_contract_matches_published_operations(self):
        guide = (SKILL / "references/history-inbox.md").read_text()
        availability = guide.split("## Check", 1)[0]
        self.assertIn("Check availability", availability)
        self.assertIn("verify", availability)
        self.assertIn("get_history_triage", availability)
        self.assertEqual(len(self.inbox_preview["operations"]), 8)
        self.assertEqual(len(self.inbox_preview["tools"]), 7)
        self.assertIn("--dry-run", guide.split("famulor create-history-task", 1)[1].splitlines()[0])
        published = {op["operationId"]: op for op in self.catalog["operations"]}
        for op in self.inbox_preview["operations"]:
            current = published[op["operationId"]]
            self.assertEqual((current["method"], current["path"]), (op["method"], op["path"]))
            self.assertEqual(current["cli"]["command"], op["cli"]["command"])
        toolsets = "\n".join(p.read_text() for p in (SKILL / "references/toolsets").glob("*.md"))
        for tool in self.inbox_preview["tools"]:
            self.assertIn(f"`{tool}`", toolsets)
            self.assertIn(f"`{tool}`", guide)

    def test_history_inbox_workflow(self):
        operations = {op["operationId"]: op for op in self.inbox_preview["operations"]}
        guide = (SKILL / "references/history-inbox.md").read_text()
        calls = (SKILL / "references/toolsets/calls.md").read_text()
        for operation, method, path in (
            ("listHistoryInbox", "GET", "/history/inbox"),
            ("getHistoryInboxSettings", "GET", "/history/inbox/settings"),
            ("updateHistoryInboxSettings", "PUT", "/history/inbox/settings"),
        ):
            op = operations[operation]
            self.assertEqual((op["method"], op["path"]), (method, path))
        for name in ("get_history_inbox_settings", "update_history_inbox_settings", "update_history_inbox_statuses"):
            self.assertIn(name, guide)
        self.assertIn("update_history_inbox_statuses", calls)
        self.assertEqual(operations["listHistoryInbox"]["cli"]["command"], "list-history-inbox")
        self.assertIn("famulor list-history-inbox", guide)

    def test_history_tasks_and_milian_notes(self):
        operations = {op["operationId"]: op for op in self.inbox_preview["operations"]}
        guide = (SKILL / "references/history-inbox.md").read_text()
        calls = (SKILL / "references/toolsets/calls.md").read_text()
        for operation, method, path in (
            ("listHistoryTasks", "GET", "/history/tasks"),
            ("createHistoryTask", "POST", "/history/tasks"),
            ("getHistoryTask", "GET", "/history/tasks/{id}"),
            ("updateHistoryTask", "PATCH", "/history/tasks/{id}"),
            ("deleteHistoryTask", "DELETE", "/history/tasks/{id}"),
        ):
            op = operations[operation]
            self.assertEqual((op["method"], op["path"]), (method, path))
        for name in ("list_history_tasks", "get_history_task", "create_history_task", "update_history_task", "delete_history_task"):
            self.assertIn(name, guide)
            self.assertIn(name, self.inbox_preview["tools"])
        self.assertIn("add_history_comment", calls)
        for text in ("ask_milian", "milian:write", "@Milian yes", "include_team_tasks", "due_at"):
            self.assertIn(text, guide)

    def test_whatsapp_callback_example_previews_the_published_request(self):
        op = next(o for o in self.catalog["operations"] if o["operationId"] == "startWhatsAppOutboundCall")
        guide = (SKILL / "references/messaging-and-channels.md").read_text()
        section = guide.split("### Test a real WhatsApp callback", 1)[1].split("\n### ", 1)[0]
        example = section.split("```sh", 1)[1].split("```", 1)[0]
        self.assertIn("famulor " + op["cli"]["command"], example)
        flags = {s for s in example.split() if s.startswith("--")}
        self.assertEqual(flags, {"--connector-id", "--assistant-id", "--to-number", "--dry-run"})
        self.assertLessEqual(flags - {"--dry-run"}, {field["flag"] for field in op["cli"]["bodyFields"]})
        self.assertIn("explicit approval", section)
        self.assertIn("History", section)
        self.assertIn("start_whatsapp_outbound_call", section)

    def test_loop_post_call_and_triage_workflow(self):
        operations = {op["operationId"]: op for op in self.catalog["operations"]}
        guide = (SKILL / "references/loop-history.md").read_text()
        telephony = (SKILL / "references/toolsets/telephony.md").read_text()
        for action, method in (("get", "GET"), ("update", "PATCH")):
            for resource, suffix, tool, field in (
                ("Preferences", "", "preferences", "transcription_enabled"),
                ("Config", "/config", "config", "fields"),
            ):
                op = operations[action + "LoopPostCall" + resource]
                self.assertEqual((op["method"], op["path"]), (method, "/loop/post-call" + suffix))
                self.assertIn("famulor " + op["cli"]["command"], guide)
                name = action + "_loop_post_call_" + tool
                self.assertIn(name, guide)
                self.assertIn(name, telephony)
                if method == "PATCH":
                    self.assertEqual([f["name"] for f in op["cli"]["bodyFields"] if f["required"]], [field])
            triage = operations[action + "HistoryTriage"]
            kind = next(p for p in triage["cli"]["parameters"] if p["name"] == "kind")
            self.assertIn("loop", kind["enum"])
            self.assertIn("famulor " + triage["cli"]["command"] + " loop", guide)
        for action, method in (("get", "GET"), ("request", "POST")):
            op = operations[action + "LoopCallTranscription"]
            self.assertEqual((op["method"], op["path"]), (method, "/loop/calls/{id}/transcription"))
            self.assertIn(action + "_loop_call_transcription", telephony)
            for term in (action + "_loop_call_transcription", "famulor " + op["cli"]["command"], op["sdkMethod"]):
                self.assertIn(term, guide)
        self.assertEqual({f["name"] for f in op["cli"]["bodyFields"] if f["required"]}, {"request_id", "expected_generation"})
        for term in ("can_transcribe", "estimated_credits", "same request ID", "previous transcript"):
            self.assertIn(term, guide)
        for term in ("get_loop_call", "recording_id", "assignable_user_ids", "loop.call.completed"):
            self.assertIn(term, guide)

    def test_mission_failure_check_is_optional_and_bounded(self):
        spec = self.catalog["definitions"]["#/components/schemas/MissionVersionSpec"]
        self.assertNotIn("readCheck", spec.get("required", []))
        check = spec["properties"]["readCheck"]
        self.assertEqual(check["properties"]["kind"]["enum"], ["automation_failures"])
        minutes = check["properties"]["lookbackMinutes"]
        self.assertEqual((minutes["minimum"], minutes["maximum"]), (1, 1440))

    def test_widget_settings_are_in_catalog_and_guide(self):
        theme = self.catalog["definitions"]["#/components/schemas/WidgetTheme"]["properties"]
        for key in ("attribution_enabled", "attribution_consent_required", "terms_enabled", "powered_by_hidden"):
            self.assertEqual(theme[key]["type"], "boolean")
        self.assertEqual(theme["color_scheme"]["enum"], ["light", "dark", "auto"])
        self.assertIn("text_overrides", theme)
        update = next(op for op in self.catalog["operations"] if op["operationId"] == "updateWidgetConnector")
        fields = {field["name"] for field in update["cli"]["bodyFields"]}
        self.assertTrue({"allow_all_origins", "origin_include_www", "origin_allow_http"} <= fields)
        cards = self.catalog["definitions"]["#/components/schemas/InteractiveResponses"]["properties"]["cards"]
        self.assertEqual(cards["required"], ["enabled"])
        guide = (SKILL / "references/messaging-and-channels.md").read_text()
        for term in ("attribution_enabled", "attribution_consent_required", "AiWidget.setContext",
                     "AiWidget.setConsent", "aiWidgetQueue", "metadata.attribution", "data.attribution",
                     "interactive_responses", "allow_all_origins", "origin_include_www", "origin_allow_http",
                     "color_scheme", "text_overrides", "terms_enabled", "terms_accepted", "powered_by_hidden"):
            self.assertIn(term, guide)

    def test_widget_continuity_and_team_chat(self):
        theme = self.catalog["definitions"]["#/components/schemas/WidgetTheme"]["properties"]
        self.assertEqual(theme["continue_on_navigation"]["type"], "boolean")
        self.assertEqual(theme["chat_handoff_enabled"]["type"], "boolean")
        self.assertEqual(theme["chat_survey"]["enum"], ["emoji", "stars"])
        guide = (SKILL / "references/messaging-and-channels.md").read_text()
        pages = guide.split("### Conversations across pages", 1)[1].split("\n### ", 1)[0]
        for term in ("continue_on_navigation", "on by default", "up to 30 seconds", "up to 2 minutes",
                     "Continue across pages", "complete theme"):
            self.assertIn(term, pages)
        team = guide.split("### Team chat and ratings", 1)[1].split("\n### ", 1)[0]
        operations = {op["operationId"]: op for op in self.catalog["operations"]}
        for operation, tool in (("listWidgetHandoffs", "list_widget_handoffs"),
                                ("updateWidgetHandoff", "update_widget_handoff"),
                                ("getWidgetHandoffReport", "get_widget_handoff_report")):
            self.assertIn("famulor " + operations[operation]["cli"]["command"], team)
            self.assertIn(tool, team)
        fields = {f["name"] for f in operations["updateWidgetHandoff"]["cli"]["bodyFields"] if f["required"]}
        self.assertEqual(fields, {"call_id", "action", "revision"})

    def test_assistant_drafts_and_playbooks(self):
        operations = {op["operationId"]: op for op in self.catalog["operations"]}
        guide = (SKILL / "references/assistant-design.md").read_text()
        for action, method, suffix in (("get", "GET", ""), ("save", "PATCH", ""),
                                       ("publish", "POST", "/publish"), ("discard", "DELETE", "")):
            op = operations[action + "AssistantDraft"]
            self.assertEqual((op["method"], op["path"]), (method, "/assistants/{id}/draft" + suffix))
            self.assertIn("famulor " + op["cli"]["command"], guide)
            self.assertIn(action + "_assistant_draft", guide)
        self.assertIn("use_draft", {f["name"] for f in operations["runAssistantTest"]["cli"]["bodyFields"]})
        self.assertIn("use_draft", (SKILL / "references/testing-and-evaluation.md").read_text())
        definitions = self.catalog["definitions"]
        self.assertEqual(definitions["#/components/schemas/AssistantInput"]["properties"]["playbook_ids"]["maxItems"], 25)
        self.assertEqual(definitions["#/components/schemas/MissionVersionSpec"]["properties"]["playbooks"]["maxItems"], 3)
        steps = definitions["#/components/schemas/PlaybookStep"]["properties"]["type"]["enum"]
        section = guide.split("### Playbooks", 1)[1].split("\n## ", 1)[0]
        for step in steps:
            self.assertIn(f"`{step}`", section)

    def test_hold_music_upload_and_addon_renewals(self):
        operations = {op["operationId"]: op for op in self.catalog["operations"]}
        guide = (SKILL / "references/api-and-sdk.md").read_text()
        upload = operations["createHoldMusicUpload"]
        self.assertEqual({f["name"] for f in upload["cli"]["bodyFields"] if f["required"]},
                         {"name", "content_type", "size_bytes", "rights_confirmed"})
        self.assertIn("hold_music", self.catalog["definitions"]["#/components/schemas/LoopSettingsInput"]["properties"])
        for term in ("create_hold_music_upload", "complete_hold_music_upload", "rights_confirmed", "custom:<id>",
                     "list_addon_subscriptions", "cancel_addon_subscription", "resume_addon_subscription"):
            self.assertIn(term, guide)

    def test_channel_send_builtins_keep_destination_in_configuration(self):
        tool = self.catalog["definitions"]["#/components/schemas/BuiltinTool"]["properties"]
        self.assertLess(tool["type"]["enum"].index("send_email"), tool["type"]["enum"].index("send_whatsapp_template"))
        self.assertIn("notify_team", tool["type"]["enum"])
        for field in ("whatsapp_connector_id", "whatsapp_template_id", "notify_connector_id"):
            self.assertEqual(tool[field]["format"], "uuid", field)
        self.assertEqual(tool["whatsapp_to_mode"]["enum"], ["caller", "custom"])
        for field in ("whatsapp_template_name", "whatsapp_template_language",
                      "whatsapp_template_category", "whatsapp_template_variables"):
            self.assertTrue(tool[field]["readOnly"], field)
        self.assertEqual(tool["notify_channel_label"]["maxLength"], 120)
        self.assertEqual(tool["notify_include_contact"]["type"], "boolean")
        self.assertEqual(tool["notify_include_history_link"]["type"], "boolean")

    def test_all_references_resolve_and_detail_is_scoped(self):
        for op in self.catalog["operations"]:
            detail = lookup.operation_contract(self.catalog, op)
            for ref in lookup.schema_references(detail["operation"]):
                self.assertIn(ref, detail["definitions"])
            for definition in detail["definitions"].values():
                for ref in lookup.schema_references(definition):
                    self.assertIn(ref, detail["definitions"])
        plain = next(op for op in self.catalog["operations"] if op["operationId"] == "getMe")
        self.assertEqual(lookup.operation_contract(self.catalog, plain)["definitions"], {})

    def test_generated_markdown_matches_json(self):
        for name, content in sync.render(self.catalog).items():
            self.assertEqual((SKILL / "references/api" / name).read_text(), content, name)

    def test_schema_projection_keeps_constraints_not_sample_values(self):
        source = {"type": "object", "description": "private implementation prose", "example": {"token": "secret"},
                  "required": ["mode"], "properties": {
                      "mode": {"type": "string", "enum": ["a", "b"], "default": "a"},
                      "token": {"type": "string", "writeOnly": True, "example": "secret"},
                      "choices": {"type": "array", "minItems": 1, "items": {"oneOf": [{"type": "string"}, {"type": "integer"}]}}}}
        result = sync.project_schema(source)
        self.assertEqual(result["required"], ["mode"])
        self.assertEqual(result["properties"]["mode"]["enum"], ["a", "b"])
        self.assertTrue(result["properties"]["token"]["writeOnly"])
        self.assertNotIn("secret", json.dumps(result))
        self.assertNotIn("default", result["properties"]["mode"])
        self.assertEqual(result["properties"]["choices"]["minItems"], 1)

    def test_projection_has_no_examples_descriptions_or_response_properties(self):
        def visit(value):
            if isinstance(value, dict):
                self.assertFalse({"example", "examples", "default", "description"} & value.keys())
                for key, child in value.items():
                    if key == "properties":
                        for schema in child.values():
                            visit(schema)
                    else:
                        visit(child)
            elif isinstance(value, list):
                for child in value:
                    visit(child)
        for op in self.catalog["operations"]:
            visit(op["requestBody"])
            for content_types in op["responses"].values():
                self.assertTrue(isinstance(content_types, list))
                self.assertTrue(all(isinstance(item, str) for item in content_types))
        for definition in self.catalog["definitions"].values():
            visit(definition)
        # Property names can legitimately be 'description' or 'default'; inspect
        # schema nodes rather than banning those strings from public contracts.

    def test_offline_lookup_exact_command_and_search(self):
        result = subprocess.run([sys.executable, str(SKILL / "scripts/find-operation.py"), "list-assistants"],
                                check=True, capture_output=True, text=True)
        self.assertEqual(json.loads(result.stdout)["operation"]["operationId"], "listAssistants")
        matches = lookup.search(self.catalog, "whatsapp")
        self.assertTrue(any(op["operationId"] == "listWhatsAppTemplates" for op in matches))
        self.assertEqual(lookup.search(self.catalog, "nonexistent-unique-operation"), [])

    def test_regenerator_rejects_stale_client_contract(self):
        with self.assertRaisesRegex(ValueError, "CLI catalog is stale"):
            sync.build_catalog({}, {"specSha256": "old"}, {}, "2026-10-21", "new")
        with self.assertRaisesRegex(ValueError, "SDK descriptors are stale"):
            sync.verify_sdk_hash('export const contractHash = "' + 'a' * 64 + '";', 'b' * 64)

    def test_navigation_links_follow_published_schema_tags_and_overrides(self):
        spec = {"paths": {
            "/things": {"get": {"summary": "List a segment's things", "tags": ["Actual tag"]}},
            "/test": {"post": {"summary": "Send conversation.ended", "tags": ["Things"]}},
            "/custom": {"get": {"summary": "Custom", "tags": ["Things"], "x-mint": {"href": "/guide/custom"}}},
            "/not-published": {"get": {"summary": "Not published", "tags": ["Things"]}},
            "/hidden": {"get": {"summary": "Hidden", "tags": ["Things"], "x-hidden": True}},
            "/legacy": {"get": {"summary": "Legacy", "tags": ["Things"]}},
        }}
        navigation = {"navigation": {"languages": [
            {"language": "en", "groups": [{"group": "Different label", "openapi": "/api-reference/openapi.json",
              "pages": ["GET /things", "POST /test", "GET /custom", "GET /hidden",
                        {"group": "Legacy", "openapi": "/legacy.json", "pages": ["GET /legacy"]}]}]},
            {"language": "de", "openapi": "/api-reference/openapi.json", "pages": ["GET /not-published"]},
        ]}}
        links = sync.navigation_links(navigation, spec)
        self.assertEqual(links[("GET", "/things")], "https://docs.famulor.io/api-reference/actual-tag/list-a-segments-things")
        self.assertEqual(links[("POST", "/test")], "https://docs.famulor.io/api-reference/things/send-conversationended")
        self.assertEqual(links[("GET", "/custom")], "https://docs.famulor.io/guide/custom")
        self.assertEqual(len(links), 3)

    def test_reviewed_url_alias_does_not_guess_a_renamed_slug(self):
        spec = {"paths": {"/things": {"get": {"summary": "Renamed", "tags": ["Things"]}}}}
        override = [{"method": "GET", "path": "/things", "url": "https://docs.famulor.io/api-reference/things/original-title"}]
        links = sync.documentation_links(None, spec=spec, overrides=override)
        self.assertEqual(links[("GET", "/things")], override[0]["url"])
        with self.assertRaisesRegex(ValueError, "absent operation"):
            sync.documentation_links(None, spec={"paths": {}}, overrides=override)


if __name__ == "__main__":
    unittest.main()
