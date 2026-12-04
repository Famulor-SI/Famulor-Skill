# Custom code in Famulor

Check whether the workspace plan includes custom code. Workspace owners and admins can configure code that uses saved credentials.

1. In **Agents → Tools**, add a **Code tool**. Start with the Airtable example and run it with the record ID `demo`. It returns labeled sample data without a request.
2. Configure the real inputs. For a token, select a saved connection or choose **New custom credential**. Keep keys out of code, fixed values, prompts and test transcripts. The editor highlights syntax errors.
3. Enter a sample record under **Test** and select **Run** below the inputs. Review **What the agent receives**, the request status and the error line. Get explicit confirmation before running a test that can access or change external data.
4. Save and assign the tool to the assistant. Saving changes updates assistants already using the tool. Repeat the test after editing the code or inputs.

Code tools run in voice, customer web chat, messaging and native email. A successful tool test verifies the code and its configured inputs. Verify each required channel with an authorized QA conversation and the corresponding run record. Simulations return synthetic tool results.

For REST, use `POST /api/v1/tools/test` with `type: "code"`, `config`, sample `values` and optional `variables`. The command is `famulor test-tool`. The TypeScript operation is `testTool`. Check the public [custom code guide](https://docs.famulor.io/assistants/custom-code) for the current tool and automation setup.

In **Automations → Run Code**, a module exports `run` and returns an object. Map inputs to the step, test in a QA workflow and review the returned fields before activating it.
