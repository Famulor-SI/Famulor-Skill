# Custom code in Famulor

Check whether the workspace plan includes custom code. Workspace owners and admins can configure code that uses saved credentials.

1. In **Agents → Tools**, add a **Code tool**. Start with the Airtable example and run it with the record ID `demo`. It returns labeled sample data without a request.
2. Configure the real inputs and use a saved connection for any token. Keep keys out of code, fixed values, prompts and test transcripts. The editor highlights syntax errors.
3. Test the current configuration with a sample record. Review **What the agent receives**, the request status and the error line. Get explicit confirmation before running a test that can access or change external data.
4. Save and assign the tool to the assistant. Saving changes updates assistants already using the tool. Repeat the test after editing the code or inputs.

Voice and customer web chat call the code tool through the LiveKit worker. Messaging and native email use the app. A successful tool test verifies the code and its configured inputs. Verify each required channel with an authorized QA conversation and the corresponding run record. Simulations return synthetic tool results.

For REST, use `POST /api/v1/tools/test` with `type: "code"`, `config`, sample `values` and optional `variables`. The command is `famulor test-tool`. The TypeScript operation is `testTool`. Check the public [custom code guide](https://docs.famulor.io/assistants/custom-code) for the current tool and automation setup.

In **Automations → Run Code**, a module exports `run` and returns an object. Map inputs to the step, test in a QA workflow and review the returned fields before activating it.
