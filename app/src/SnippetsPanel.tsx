import { useMemo, useState } from "react";
import { useT } from "./i18n";
import PanelEmpty from "./PanelEmpty";
import { Puzzle } from "lucide-react";
import { confirmNative, copyFallback } from "./dialog";

type SnippetCat = "control" | "browser" | "generic" | "api" | "files" | "checks" | "vars" | "structure";

type Snippet = { id: string; cat: SnippetCat; titleKey: string; descKey: string; code: string; source?: string };

type CustomSnippet = { id: string; title: string; code: string; updated: number };

const CUSTOM_KEY = "easyrf.snippets.custom.v1";
const CUSTOM_CAP = 100;

function loadCustom(): CustomSnippet[] {
  try {
    const arr = JSON.parse(localStorage.getItem(CUSTOM_KEY) ?? "[]");
    if (!Array.isArray(arr)) return [];
    return arr
      .filter((s: any) => s && typeof s.title === "string" && typeof s.code === "string")
      .map((s: any) => ({
        id: String(s.id ?? Date.now()),
        title: String(s.title).slice(0, 80),
        code: String(s.code).slice(0, 8000),
        updated: Number(s.updated ?? Date.now()),
      }))
      .slice(0, CUSTOM_CAP);
  } catch {
    return [];
  }
}

// User snippets live alongside the built-ins: same search, same insert,
// same copy. Stored globally (not per project) like custom dictionary words.
type CardSnippet = { id: string; cat: SnippetCat | "mine"; title: string; desc?: string; code: string; mine?: boolean; source?: string };

const CATS: { id: SnippetCat; key: string }[] = [
  { id: "control", key: "snippets.catControl" },
  { id: "browser", key: "snippets.catBrowser" },
  { id: "generic", key: "snippets.catGeneric" },
  { id: "api", key: "snippets.catApi" },
  { id: "files", key: "snippets.catFiles" },
  { id: "checks", key: "snippets.catChecks" },
  { id: "vars", key: "snippets.catVars" },
  { id: "structure", key: "snippets.catStructure" },
];

// Snippets: one-click Robot Framework building blocks inserted at the end
// of the open file. `source` drives auto-import via the existing insert
// pipeline (Library name or Resource path); omit it for BuiltIn-only code.
const SNIPPETS: Snippet[] = [
  // ---- Control ----
  {
    id: "for",
    cat: "control",
    titleKey: "snippets.for",
    descKey: "snippets.forHint",
    code: "FOR    ${item}    IN    @{ITEMS}\n    Log    ${item}\nEND",
  },
  {
    id: "for-range",
    cat: "control",
    titleKey: "snippets.forRange",
    descKey: "snippets.forRangeHint",
    code: "FOR    ${i}    IN RANGE    5\n    Log    ${i}\nEND",
  },
  {
    id: "if",
    cat: "control",
    titleKey: "snippets.if",
    descKey: "snippets.ifHint",
    code: "IF    ${cond}\n    Log    yes\nELSE\n    Log    no\nEND",
  },
  {
    id: "elseif",
    cat: "control",
    titleKey: "snippets.elseIf",
    descKey: "snippets.elseIfHint",
    code: "IF    ${a}\n    Log    a\nELSE IF    ${b}\n    Log    b\nELSE\n    Log    other\nEND",
  },
  {
    id: "try",
    cat: "control",
    titleKey: "snippets.try",
    descKey: "snippets.tryHint",
    code: "TRY\n    Click Some Button\nEXCEPT    Element not found\n    Log    fallback\nFINALLY\n    Close App\nEND",
  },
  {
    id: "while",
    cat: "control",
    titleKey: "snippets.while",
    descKey: "snippets.whileHint",
    code: "WHILE    ${retries} < 5\n    ${ok}=    Try Action\n    IF    ${ok}    BREAK\n    ${retries}=    Evaluate    ${retries} + 1\nEND",
  },
  {
    id: "repeat",
    cat: "control",
    titleKey: "snippets.repeat",
    descKey: "snippets.repeatHint",
    code: "Repeat Keyword    3    Log    hi",
  },
  {
    id: "exitloop",
    cat: "control",
    titleKey: "snippets.exitLoop",
    descKey: "snippets.exitLoopHint",
    code: "Exit For Loop If    ${done}",
  },
  {
    id: "runif",
    cat: "control",
    titleKey: "snippets.runif",
    descKey: "snippets.runifHint",
    code: "Run Keyword If    ${DEBUG}    Log To Console    debug on\nRun Keyword Unless    ${READY}    Wait Until Ready",
  },
  {
    id: "group",
    cat: "control",
    titleKey: "snippets.group",
    descKey: "snippets.groupHint",
    code: "GROUP    Login flow\n    Fill Username    ${USER}\n    Fill Password    ${PASS}\n    Click Login Button\nEND",
  },
  {
    id: "return",
    cat: "control",
    titleKey: "snippets.return",
    descKey: "snippets.returnHint",
    code: "Get Dashboard Title\n    [Documentation]    Returns the visible dashboard heading.\n    [Arguments]    ${timeout}=    10s\n    ${title}=    Get Text    h1.dashboard\n    RETURN    ${title}",
  },
  {
    id: "varsyntax",
    cat: "control",
    titleKey: "snippets.varsyntax",
    descKey: "snippets.varsyntaxHint",
    code: "VAR    ${token}    ${EMPTY}\nVAR    @{ids}    1    2    3    scope=TEST\nVAR    &{user}    name=test    role=admin",
  },
  {
    id: "skipif",
    cat: "control",
    titleKey: "snippets.skipif",
    descKey: "snippets.skipifHint",
    code: "Smoke On Chromium Only\n    [Documentation]    Skipped on other browsers.\n    Skip If    '${BROWSER}' != 'chromium'    Needs Chromium\n    Login As User    ${USER}",
  },
  // ---- Browser (Playwright) ----
  {
    id: "browser-open",
    cat: "browser",
    titleKey: "snippets.browserOpen",
    descKey: "snippets.browserOpenHint",
    code: "New Browser    headless=${False}\nNew Context    viewport={'width': 1280, 'height': 800}\nNew Page    ${URL}",
    source: "Browser",
  },
  {
    id: "browser-goto",
    cat: "browser",
    titleKey: "snippets.browserGoto",
    descKey: "snippets.browserGotoHint",
    code: "Go To    ${URL}",
    source: "Browser",
  },
  {
    id: "browser-click",
    cat: "browser",
    titleKey: "snippets.browserClick",
    descKey: "snippets.browserClickHint",
    code: "Click    ${LOCATOR}",
    source: "Browser",
  },
  {
    id: "browser-fill",
    cat: "browser",
    titleKey: "snippets.browserFill",
    descKey: "snippets.browserFillHint",
    code: "Fill Text    ${LOCATOR}    ${TEXT}\nPress Keys    ${LOCATOR}    Enter",
    source: "Browser",
  },
  {
    id: "browser-wait",
    cat: "browser",
    titleKey: "snippets.browserWait",
    descKey: "snippets.browserWaitHint",
    code: "Wait For Elements State    ${LOCATOR}    visible    timeout=10s",
    source: "Browser",
  },
  {
    id: "browser-text",
    cat: "browser",
    titleKey: "snippets.browserText",
    descKey: "snippets.browserTextHint",
    code: "${text}=    Get Text    ${LOCATOR}\nShould Contain    ${text}    ${EXPECTED}",
    source: "Browser",
  },
  {
    id: "browser-shot",
    cat: "browser",
    titleKey: "snippets.browserShot",
    descKey: "snippets.browserShotHint",
    code: "Take Screenshot    fullPage=${True}",
    source: "Browser",
  },
  // ---- Generic UI layer ----
  {
    id: "g-click",
    cat: "generic",
    titleKey: "snippets.gClick",
    descKey: "snippets.gClickHint",
    code: "Generic Click Element    ${LOCATOR}",
    source: "Libraries/Keywords/GenericClickables.py",
  },
  {
    id: "g-fill",
    cat: "generic",
    titleKey: "snippets.gFill",
    descKey: "snippets.gFillHint",
    code: "Generic Fill Input Field Element    ${LOCATOR}    ${TEXT}",
    source: "Libraries/Keywords/GenericFillers.py",
  },
  {
    id: "g-hover",
    cat: "generic",
    titleKey: "snippets.gHover",
    descKey: "snippets.gHoverHint",
    code: "Generic Hover On Element    ${LOCATOR}",
    source: "Libraries/Keywords/GenericClickables.py",
  },
  {
    id: "g-check",
    cat: "generic",
    titleKey: "snippets.gCheck",
    descKey: "snippets.gCheckHint",
    code: "Generic Check Element    ${LOCATOR}",
    source: "Libraries/Keywords/GenericTogglers.py",
  },
  {
    id: "g-upload",
    cat: "generic",
    titleKey: "snippets.gUpload",
    descKey: "snippets.gUploadHint",
    code: "Generic Upload File    ${LOCATOR}    ${FILE_PATH}",
    source: "Libraries/Keywords/GenericUploaders.py",
  },
  {
    id: "g-capture",
    cat: "generic",
    titleKey: "snippets.gCapture",
    descKey: "snippets.gCaptureHint",
    code: "${txt}=    Generic Capture Element Text    ${LOCATOR}",
    source: "Libraries/Keywords/GenericCaptures.py",
  },
  {
    id: "g-assert",
    cat: "generic",
    titleKey: "snippets.gAssert",
    descKey: "snippets.gAssertHint",
    code: "Assert Text    ${LOCATOR}    ${EXPECTED}",
    source: "Libraries/Keywords/GenericAssertors.py",
  },
  {
    id: "g-date",
    cat: "generic",
    titleKey: "snippets.gDate",
    descKey: "snippets.gDateHint",
    code: "Generic Date Picker    ${DATE}",
    source: "Libraries/Keywords/GenericPickers.py",
  },
  // ---- API ----
  {
    id: "api",
    cat: "api",
    titleKey: "snippets.api",
    descKey: "snippets.apiHint",
    code: "Health Should Be OK\n    [Documentation]    Calls the health endpoint.\n    ${resp}=    GET    /health\n    Should Be Equal As Strings    ${resp.status}    200",
    source: "RequestsLibrary",
  },
  {
    id: "api-session",
    cat: "api",
    titleKey: "snippets.apiSession",
    descKey: "snippets.apiSessionHint",
    code: "Create Session    api    ${BASE_URL}",
    source: "RequestsLibrary",
  },
  {
    id: "api-get",
    cat: "api",
    titleKey: "snippets.apiGet",
    descKey: "snippets.apiGetHint",
    code: "${resp}=    GET On Session    api    /users\n    Should Be Equal As Strings    ${resp.status}    200",
    source: "RequestsLibrary",
  },
  {
    id: "api-post",
    cat: "api",
    titleKey: "snippets.apiPost",
    descKey: "snippets.apiPostHint",
    code: "&{payload}=    Create Dictionary    name=test\n${resp}=    POST On Session    api    /users    json=${payload}\n    Should Be Equal As Strings    ${resp.status}    201",
    source: "RequestsLibrary",
  },
  // ---- Files & OS ----
  {
    id: "file-exists",
    cat: "files",
    titleKey: "snippets.fileExists",
    descKey: "snippets.fileExistsHint",
    code: "File Should Exist    ${PATH}",
    source: "OperatingSystem",
  },
  {
    id: "file-create",
    cat: "files",
    titleKey: "snippets.fileCreate",
    descKey: "snippets.fileCreateHint",
    code: "Create File    ${PATH}    ${CONTENT}",
    source: "OperatingSystem",
  },
  {
    id: "file-list",
    cat: "files",
    titleKey: "snippets.fileList",
    descKey: "snippets.fileListHint",
    code: "@{files}=    List Directory    ${DIR}",
    source: "OperatingSystem",
  },
  {
    id: "file-env",
    cat: "files",
    titleKey: "snippets.fileEnv",
    descKey: "snippets.fileEnvHint",
    code: "${v}=    Get Environment Variable    NAME    default=${EMPTY}",
    source: "OperatingSystem",
  },
  // ---- Checks ----
  {
    id: "check-equal",
    cat: "checks",
    titleKey: "snippets.checkEqual",
    descKey: "snippets.checkEqualHint",
    code: "Should Be Equal    ${ACTUAL}    ${EXPECTED}",
  },
  {
    id: "check-contains",
    cat: "checks",
    titleKey: "snippets.checkContains",
    descKey: "snippets.checkContainsHint",
    code: "Should Contain    ${TEXT}    ${PART}",
  },
  {
    id: "check-len",
    cat: "checks",
    titleKey: "snippets.checkLen",
    descKey: "snippets.checkLenHint",
    code: "Length Should Be    ${ITEMS}    3",
  },
  {
    id: "check-true",
    cat: "checks",
    titleKey: "snippets.checkTrue",
    descKey: "snippets.checkTrueHint",
    code: "Should Be True    ${COND}",
  },
  // ---- Variables ----
  {
    id: "vars",
    cat: "vars",
    titleKey: "snippets.vars",
    descKey: "snippets.varsHint",
    code: "*** Variables ***\n${BASE_URL}      https://staging.example.com\n${USER}          test.user\n${PASS}          secret\n@{BROWSERS}     chromium",
  },
  {
    id: "vars-list",
    cat: "vars",
    titleKey: "snippets.varsList",
    descKey: "snippets.varsListHint",
    code: "@{items}=    Create List    a    b    c",
    source: "Collections",
  },
  {
    id: "vars-dict",
    cat: "vars",
    titleKey: "snippets.varsDict",
    descKey: "snippets.varsDictHint",
    code: "&{user}=    Create Dictionary    name=test    role=admin",
    source: "Collections",
  },
  {
    id: "vars-time",
    cat: "vars",
    titleKey: "snippets.varsTime",
    descKey: "snippets.varsTimeHint",
    code: "${now}=    Get Current Date",
    source: "DateTime",
  },
  {
    id: "vars-rand",
    cat: "vars",
    titleKey: "snippets.varsRand",
    descKey: "snippets.varsRandHint",
    code: "${r}=    Generate Random String    8",
    source: "String",
  },
  // ---- Structure ----
  {
    id: "bdd",
    cat: "structure",
    titleKey: "snippets.bdd",
    descKey: "snippets.bddHint",
    code: "Given User Is On Login Page\nWhen User Logs In With    ${USER}    ${PASS}\nThen Dashboard Should Be Visible",
  },
  {
    id: "test",
    cat: "structure",
    titleKey: "snippets.test",
    descKey: "snippets.testHint",
    code: "Smoke Login\n    [Documentation]    Happy-path login.\n    [Tags]    smoke\n    [Setup]    Open App\n    Login As User    ${USER}    ${PASS}\n    Dashboard Should Be Visible\n    [Teardown]    Close App",
  },
  {
    id: "keyword",
    cat: "structure",
    titleKey: "snippets.keyword",
    descKey: "snippets.keywordHint",
    code: "Login As User\n    [Documentation]    Logs in with the given credentials.\n    [Arguments]    ${user}    ${password}\n    Fill Username    ${user}\n    Fill Password    ${password}\n    Click Login Button",
  },
  {
    id: "setup",
    cat: "structure",
    titleKey: "snippets.setup",
    descKey: "snippets.setupHint",
    code: "*** Settings ***\nSuite Setup       Open App\nSuite Teardown    Close App\nTest Setup        Reset State\nTest Teardown     Capture Screenshot On Failure",
  },
  {
    id: "tags-block",
    cat: "structure",
    titleKey: "snippets.tagsBlock",
    descKey: "snippets.tagsBlockHint",
    code: "Tagged Smoke\n    [Documentation]    Tagged regression sample.\n    [Tags]    smoke    regression\n    Log    hello",
  },
  {
    id: "teardown-capture",
    cat: "structure",
    titleKey: "snippets.teardownCapture",
    descKey: "snippets.teardownCaptureHint",
    code: "Test Teardown     Run Keyword If Test Failed    Take Screenshot",
    source: "Browser",
  },
  {
    id: "wait",
    cat: "control",
    titleKey: "snippets.wait",
    descKey: "snippets.waitHint",
    code: "Wait Until Keyword Succeeds    30s    2s    Dashboard Should Be Visible\nGet Text    id=status    ==    Ready",
  },
];

/** One-click inserts straight from the Generic UI layer. `resource` is the
 *  auto-imported Resource path; `args` are placeholder values. */
const GENERIC_KW: { name: string; resource: string; args: string[] }[] = [
  { name: "Generic Click Element", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}"] },
  { name: "Generic Hover On Element", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}"] },
  { name: "Generic Click Element Using Javascript", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}"] },
  { name: "Generic Fill Input Field Element", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LOCATOR}", "${TEXT}"] },
  { name: "Generic Unfilled Input Field Element", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LOCATOR}"] },
  { name: "Fill Input Field Using Javascript", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LOCATOR}", "${TEXT}"] },
  { name: "Generic Check Element", resource: "Libraries/Keywords/GenericTogglers.py", args: ["${LOCATOR}"] },
  { name: "Generic Uncheck Element", resource: "Libraries/Keywords/GenericTogglers.py", args: ["${LOCATOR}"] },
  { name: "Toggle An Toggler", resource: "Libraries/Keywords/GenericTogglers.py", args: ["${LOCATOR}"] },
  { name: "Generic Upload File", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LOCATOR}", "${FILE_PATH}"] },
  { name: "Generic Capture Element Text", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Element Attribute", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}", "href"] },
  { name: "Assert Text", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${EXPECTED}"] },
  { name: "Verify Expected Element State", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "visible"] },
  { name: "Capture & Assert Text", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${EXPECTED}"] },
  { name: "Generic Date Picker", resource: "Libraries/Keywords/GenericPickers.py", args: ["${DATE}"] },
  { name: "Generic Menu Element Picker", resource: "Libraries/Keywords/GenericClickables.py", args: ["${MENU}", "${ITEM}"] },
  { name: "Generic XPath Creator By Element Text", resource: "Libraries/Keywords/GenericGetters.py", args: ["${TEXT}"] },
  { name: "Add Image Source To Logs", resource: "Libraries/Keywords/GenericReporting.py", args: ["${IMAGE_PATH}"] },
  { name: "Generic Custom Automation Alertion", resource: "Libraries/Keywords/GenericAlertion.py", args: ["${MESSAGE}"] },

  { name: "Generic Double Click Element", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}"] },
  { name: "Generic Right Click Element", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}"] },
  { name: "Generic Click Element With Modifier Key", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}", "ctrl"] },
  { name: "Generic Click Element By Text", resource: "Libraries/Keywords/GenericClickables.py", args: ["${TEXT}"] },
  { name: "Generic Drag And Drop", resource: "Libraries/Keywords/GenericClickables.py", args: ["${SOURCE}", "${TARGET}"] },
  { name: "Generic Focus Element", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}"] },
  { name: "Generic Blur Element", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}"] },
  { name: "Generic Fill Secret Input Field Element", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LOCATOR}", "${PASSWORD}"] },
  { name: "Generic Append Text To Input Field", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LOCATOR}", "${TEXT}"] },
  { name: "Generic Fill Input Field By Label", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LABEL}", "${TEXT}"] },
  { name: "Generic Press Key", resource: "Libraries/Keywords/GenericFillers.py", args: ["Enter"] },
  { name: "Generic Press Key Sequence", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LOCATOR}", "Control+A", "Delete"] },
  { name: "Generic Capture Input Value", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Element Texts", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Element Count", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Checkbox State", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Element Visibility", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Computed CSS Property", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}", "color"] },
  { name: "Generic Capture Page Title", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Page URL", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Assert Element Visible", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Hidden", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Enabled", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Disabled", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Contains Text", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${EXPECTED}"] },
  { name: "Generic Assert Element Count", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "1"] },
  { name: "Generic Assert Input Value", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${EXPECTED}"] },
  { name: "Generic Assert Checkbox State", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${True}"] },
  { name: "Generic Assert Page Title", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${TITLE}"] },
  { name: "Generic Assert Page URL", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${URL}"] },
  { name: "Generic Assert Computed CSS Property", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "color", "rgb(0, 0, 0)"] },
  { name: "Generic Assert Attribute Contains", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "class", "active"] },
  { name: "Generic Verify Checkbox Checked State", resource: "Libraries/Keywords/GenericTogglers.py", args: ["${LOCATOR}"] },
  { name: "Generic Select Radio Button By Label", resource: "Libraries/Keywords/GenericTogglers.py", args: ["${LABEL}"] },
  { name: "Generic Toggle Checkbox By Label", resource: "Libraries/Keywords/GenericTogglers.py", args: ["${LABEL}", "${True}"] },
  { name: "Generic Upload Multiple Files", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LOCATOR}", "${FILES}"] },
  { name: "Generic Clear Upload Field", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LOCATOR}"] },
  { name: "Generic Verify File Selected", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LOCATOR}", "${FILE_NAME}"] },
  { name: "Generic Select Dropdown Option", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${OPTION}"] },
  { name: "Generic Select Multiple Dropdown Options", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${OPTIONS}"] },
  { name: "Generic Get Selected Dropdown Option", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}"] },
  { name: "Generic Clear Dropdown Selection", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}"] },
  { name: "Generic Select Autocomplete Option", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${TEXT}"] },
  { name: "Generic Fill Date Input", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${DATE}"] },
  { name: "Generic Locator Creator By Test Id", resource: "Libraries/Keywords/GenericGetters.py", args: ["${TEST_ID}"] },
  { name: "Generic Locator Creator By Role", resource: "Libraries/Keywords/GenericGetters.py", args: ["button", "Save"] },
  { name: "Generic Locator Creator By Placeholder", resource: "Libraries/Keywords/GenericGetters.py", args: ["${PLACEHOLDER}"] },
  { name: "Generic Locator Creator By Label", resource: "Libraries/Keywords/GenericGetters.py", args: ["${LABEL}"] },
  { name: "Generic XPath Creator By Element Index", resource: "Libraries/Keywords/GenericGetters.py", args: ["button", "1"] },
  { name: "Generic Log Step Message", resource: "Libraries/Keywords/GenericReporting.py", args: ["${MESSAGE}"] },
  { name: "Generic Highlight Element", resource: "Libraries/Keywords/GenericReporting.py", args: ["${LOCATOR}"] },
  { name: "Generic Attach File To Logs", resource: "Libraries/Keywords/GenericReporting.py", args: ["${FILE_PATH}"] },
  { name: "Generic Accept Browser Alert", resource: "Libraries/Keywords/GenericAlertion.py", args: [] },
  { name: "Generic Dismiss Browser Alert", resource: "Libraries/Keywords/GenericAlertion.py", args: [] },
  { name: "Generic Enter Text In Browser Prompt", resource: "Libraries/Keywords/GenericAlertion.py", args: ["${TEXT}"] },
  { name: "Generic Wait For Element Visible", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element Hidden", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element Detached", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element Enabled", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element Disabled", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Text", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "${TEXT}"] },
  { name: "Generic Wait For Attribute Value", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "href", "${VALUE}"] },
  { name: "Generic Wait For URL", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${URL}"] },
  { name: "Generic Wait For Title", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${TITLE}"] },
  { name: "Generic Wait For Element Count", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "1"] },
  { name: "Generic Wait For Load State", resource: "Libraries/Keywords/GenericWaiters.py", args: [] },
  { name: "Generic Wait For Javascript Condition", resource: "Libraries/Keywords/GenericWaiters.py", args: ["document.readyState === 'complete'"] },
  { name: "Generic Scroll To Top", resource: "Libraries/Keywords/GenericScrollers.py", args: [] },
  { name: "Generic Scroll To Bottom", resource: "Libraries/Keywords/GenericScrollers.py", args: [] },
  { name: "Generic Scroll By Pixels", resource: "Libraries/Keywords/GenericScrollers.py", args: ["0", "500"] },
  { name: "Generic Scroll To Element", resource: "Libraries/Keywords/GenericScrollers.py", args: ["${LOCATOR}"] },
  { name: "Generic Scroll To Bottom Until Stable", resource: "Libraries/Keywords/GenericScrollers.py", args: [] },
  { name: "Generic Hover Element By Text", resource: "Libraries/Keywords/GenericClickables.py", args: ["${TEXT}"] },
  { name: "Generic Click Element By Role", resource: "Libraries/Keywords/GenericClickables.py", args: ["button", "Save"] },
  { name: "Generic Click Element If Visible", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}"] },
  { name: "Generic Fill Input Field By Placeholder", resource: "Libraries/Keywords/GenericFillers.py", args: ["${PLACEHOLDER}", "${TEXT}"] },
  { name: "Generic Capture Element Bounding Box", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Element HTML", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Attribute Map", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Page Scroll Position", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Element Scroll Position", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Not Contains Text", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${UNEXPECTED}"] },
  { name: "Generic Assert Element Focused", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Has Attribute", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "class"] },
  { name: "Generic Assert Element In Viewport", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Dropdown Options", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element Clickable", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element In Viewport", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element Stable", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Scroll To Horizontal", resource: "Libraries/Keywords/GenericScrollers.py", args: ["0"] },
  { name: "Generic Scroll Element To Top", resource: "Libraries/Keywords/GenericScrollers.py", args: ["${LOCATOR}"] },
  { name: "Generic Scroll Element To Bottom", resource: "Libraries/Keywords/GenericScrollers.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Table Rows", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}"] },
  { name: "Generic Capture Table Headers", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}"] },
  { name: "Generic Capture Table Column", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0"] },
  { name: "Generic Capture Table Cell Text", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0", "0"] },
  { name: "Generic Click Table Cell By Text", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "${TEXT}"] },
  { name: "Generic Get Table Row Index", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "${TEXT}"] },
  { name: "Generic Assert Table Contains Row", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "${ROW}"] },
  { name: "Generic Assert Table Cell Equals", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0", "0", "${EXPECTED}"] },
  { name: "Generic Click Link By Text", resource: "Libraries/Keywords/GenericClickables.py", args: ["${TEXT}"] },
  { name: "Generic Click Element By Test Id", resource: "Libraries/Keywords/GenericClickables.py", args: ["${TEST_ID}"] },
  { name: "Generic Hover Element By Role", resource: "Libraries/Keywords/GenericClickables.py", args: ["button", "Save"] },
  { name: "Generic Fill Input Field By Test Id", resource: "Libraries/Keywords/GenericFillers.py", args: ["${TEST_ID}", "${TEXT}"] },
  { name: "Generic Clear Input Field By Label", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LABEL}"] },
  { name: "Generic Type Text With Delay", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LOCATOR}", "${TEXT}", "0.2s"] },
  { name: "Generic Capture Page Source", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Body Text", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Active Element", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Element Tag Name", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Element Class List", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Element Computed Styles", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}", "color,display"] },
  { name: "Generic Assert Element Has Class", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "active"] },
  { name: "Generic Assert Element Has No Class", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "disabled"] },
  { name: "Generic Assert Element Not Have Attribute", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "disabled"] },
  { name: "Generic Assert Element Value Empty", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Page Contains Text", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${TEXT}"] },
  { name: "Generic Select Dropdown Option By Value", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${VALUE}"] },
  { name: "Generic Select Dropdown Option By Index", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "0"] },
  { name: "Generic Assert Dropdown Has Option", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${OPTION}"] },
  { name: "Generic Assert Dropdown Selected Option", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${OPTION}"] },
  { name: "Generic Select Date Range", resource: "Libraries/Keywords/GenericPickers.py", args: ["${START_LOCATOR}", "${START_DATE}", "${END_LOCATOR}", "${END_DATE}"] },
  { name: "Generic Wait For Element Value", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "${VALUE}"] },
  { name: "Generic Wait For Element To Have Class", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "active"] },
  { name: "Generic Wait For Attribute Present", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "disabled"] },
  { name: "Generic Wait For Attribute Missing", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "disabled"] },
  { name: "Generic Wait For Text To Be Empty", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Scroll Page To Fraction", resource: "Libraries/Keywords/GenericScrollers.py", args: ["0.5"] },
  { name: "Generic Capture Screenshot", resource: "Libraries/Keywords/GenericReporting.py", args: ["${LOCATOR}"] },
  { name: "Generic Log Page Info", resource: "Libraries/Keywords/GenericReporting.py", args: ["${MESSAGE}"] },
  { name: "Generic Assert Table Row Count", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "10"] },
  { name: "Generic Open URL", resource: "Libraries/Keywords/GenericNavigations.py", args: ["${URL}"] },
  { name: "Generic Reload Page", resource: "Libraries/Keywords/GenericNavigations.py", args: [] },
  { name: "Generic Go Back", resource: "Libraries/Keywords/GenericNavigations.py", args: [] },
  { name: "Generic Go Forward", resource: "Libraries/Keywords/GenericNavigations.py", args: [] },
  { name: "Generic Locator Creator By Id", resource: "Libraries/Keywords/GenericGetters.py", args: ["${ID}"] },
  { name: "Generic Locator Creator By Name", resource: "Libraries/Keywords/GenericGetters.py", args: ["${NAME}"] },
  { name: "Generic Locator Creator By Class", resource: "Libraries/Keywords/GenericGetters.py", args: ["${CLASS}"] },
  { name: "Generic Locator Creator By Aria Label", resource: "Libraries/Keywords/GenericGetters.py", args: ["${LABEL}"] },
  { name: "Generic Locator Creator By Title", resource: "Libraries/Keywords/GenericGetters.py", args: ["${TITLE}"] },
  { name: "Generic Locator Creator By Href", resource: "Libraries/Keywords/GenericGetters.py", args: ["${HREF}"] },
  { name: "Generic Capture Element Text Content", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Cookies", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Cookie", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${COOKIE_NAME}"] },
  { name: "Generic Capture Local Storage Item", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${KEY}"] },
  { name: "Generic Capture Session Storage Item", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${KEY}"] },
  { name: "Generic Capture All Local Storage", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture All Session Storage", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Fill Content Editable", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LOCATOR}", "${TEXT}"] },
  { name: "Generic Clear Content Editable", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LOCATOR}"] },
  { name: "Generic Fill Input Field By Name", resource: "Libraries/Keywords/GenericFillers.py", args: ["${NAME}", "${TEXT}"] },
  { name: "Generic Fill Input Field By Id", resource: "Libraries/Keywords/GenericFillers.py", args: ["${ID}", "${TEXT}"] },
  { name: "Generic Click Element By Placeholder", resource: "Libraries/Keywords/GenericClickables.py", args: ["${PLACEHOLDER}"] },
  { name: "Generic Click Element By Label", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LABEL}"] },
  { name: "Generic Click First Visible Element", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}"] },
  { name: "Generic Select Dropdown Option By Label", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${LABEL}"] },
  { name: "Generic Fill Time Input", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "14:30"] },
  { name: "Generic Wait For Text To Change", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "${PREVIOUS_TEXT}"] },
  { name: "Generic Wait For Element Count At Least", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "1"] },
  { name: "Generic Wait For Any Element Visible", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATORS}"] },
  { name: "Generic Scroll Element By Pixels", resource: "Libraries/Keywords/GenericScrollers.py", args: ["${LOCATOR}", "0", "300"] },
  { name: "Generic Scroll To Text", resource: "Libraries/Keywords/GenericScrollers.py", args: ["${TEXT}"] },
  { name: "Generic Log Element Info", resource: "Libraries/Keywords/GenericReporting.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Table Row By Index", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0"] },
  { name: "Generic Capture Table Row By Text", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "${TEXT}"] },
  { name: "Generic Get Table Column Index", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "${HEADER}"] },
  { name: "Generic Assert Element Text Matches Regexp", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", ".*"] },
  { name: "Generic Assert Element Empty", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Not Empty", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Set Local Storage Item", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}", "${VALUE}"] },
  { name: "Generic Remove Local Storage Item", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}"] },
  { name: "Generic Clear Local Storage", resource: "Libraries/Keywords/GenericStorage.py", args: [] },
  { name: "Generic Set Session Storage Item", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}", "${VALUE}"] },
  { name: "Generic Remove Session Storage Item", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}"] },
  { name: "Generic Clear Session Storage", resource: "Libraries/Keywords/GenericStorage.py", args: [] },
  { name: "Generic Clear All Web Storage", resource: "Libraries/Keywords/GenericStorage.py", args: [] },
  { name: "Generic Set Cookie", resource: "Libraries/Keywords/GenericStorage.py", args: ["${NAME}", "${VALUE}"] },
  { name: "Generic Delete Cookie", resource: "Libraries/Keywords/GenericStorage.py", args: ["${NAME}"] },
  { name: "Generic Clear Cookies", resource: "Libraries/Keywords/GenericStorage.py", args: [] },
  { name: "Generic Open New Tab", resource: "Libraries/Keywords/GenericTabs.py", args: ["${URL}"] },
  { name: "Generic Get Tab Count", resource: "Libraries/Keywords/GenericTabs.py", args: [] },
  { name: "Generic Switch To Tab By Index", resource: "Libraries/Keywords/GenericTabs.py", args: ["0"] },
  { name: "Generic Switch To First Tab", resource: "Libraries/Keywords/GenericTabs.py", args: [] },
  { name: "Generic Switch To Last Tab", resource: "Libraries/Keywords/GenericTabs.py", args: [] },
  { name: "Generic Switch To Tab By URL", resource: "Libraries/Keywords/GenericTabs.py", args: ["${URL_PART}"] },
  { name: "Generic Close Current Tab", resource: "Libraries/Keywords/GenericTabs.py", args: [] },
  { name: "Generic Close Other Tabs", resource: "Libraries/Keywords/GenericTabs.py", args: [] },
  { name: "Generic Locator Creator By Attribute", resource: "Libraries/Keywords/GenericGetters.py", args: ["${ATTRIBUTE}", "${VALUE}"] },
  { name: "Generic Capture Visible Element Count", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Form Values", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Fill Input Field By Aria Label", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LABEL}", "${TEXT}"] },
  { name: "Generic Fill Input Field By Title", resource: "Libraries/Keywords/GenericFillers.py", args: ["${TITLE}", "${TEXT}"] },
  { name: "Generic Click Element By Aria Label", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LABEL}"] },
  { name: "Generic Click Element By Title", resource: "Libraries/Keywords/GenericClickables.py", args: ["${TITLE}"] },
  { name: "Generic Click Element If Enabled", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}"] },
  { name: "Generic Select Dropdown Options By Label", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${LABELS}"] },
  { name: "Generic Assert Element Scrollable", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Not In Viewport", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element Focused", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element Blurred", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element Editable", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element Scrollable", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Scroll To Left", resource: "Libraries/Keywords/GenericScrollers.py", args: [] },
  { name: "Generic Scroll To Right", resource: "Libraries/Keywords/GenericScrollers.py", args: [] },
  { name: "Generic Scroll To Element Centered", resource: "Libraries/Keywords/GenericScrollers.py", args: ["${LOCATOR}"] },
  { name: "Generic Attach JSON To Logs", resource: "Libraries/Keywords/GenericReporting.py", args: ["${DATA}"] },
  { name: "Generic Log Key Values", resource: "Libraries/Keywords/GenericReporting.py", args: ["${TITLE}", "${DATA}"] },
  { name: "Generic Capture Table Rows Where", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0", "${TEXT}"] },
  { name: "Generic Capture Table Row Count", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}"] },
  { name: "Generic Click Table Row By Text", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "${TEXT}"] },
  { name: "Generic Open URL In New Tab", resource: "Libraries/Keywords/GenericNavigations.py", args: ["${URL}"] },
  { name: "Generic Handle Browser Alert", resource: "Libraries/Keywords/GenericAlertion.py", args: ["accept"] },
  { name: "Generic Shadow Element Exists", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Shadow Count", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Shadow Click", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Shadow Fill", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}", "${TEXT}"] },
  { name: "Generic Shadow Get Text", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Shadow Get Attribute", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}", "${ATTRIBUTE}"] },
  { name: "Generic Shadow Wait For Visible", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Fill Form", resource: "Libraries/Keywords/GenericForms.py", args: ["&{VALUES}"] },
  { name: "Generic Submit Form", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Reset Form", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Validate Form", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Assert Form Valid", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Capture Form Field Labels", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Locator Creator By Text Exact", resource: "Libraries/Keywords/GenericGetters.py", args: ["${TEXT}"] },
  { name: "Generic Locator Creator By Text Contains", resource: "Libraries/Keywords/GenericGetters.py", args: ["${TEXT}"] },
  { name: "Generic Locator Creator By Attribute Prefix", resource: "Libraries/Keywords/GenericGetters.py", args: ["${ATTRIBUTE}", "${PREFIX}"] },
  { name: "Generic Capture Viewport Size", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Page Dimensions", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Document Ready State", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Performance Navigation Timing", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Broken Image Sources", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Assert No Broken Images", resource: "Libraries/Keywords/GenericAssertors.py", args: [] },
  { name: "Generic Assert Element Attribute Empty", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${ATTRIBUTE}"] },
  { name: "Generic Assert Element Value Not Empty", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Fill Input Field If Visible", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LOCATOR}", "${TEXT}"] },
  { name: "Generic Click Element By Href", resource: "Libraries/Keywords/GenericClickables.py", args: ["${HREF}"] },
  { name: "Generic Click Element If Exists", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}"] },
  { name: "Generic Select Dropdown Option If Present", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${OPTION}"] },
  { name: "Generic Select Radio Button By Value", resource: "Libraries/Keywords/GenericPickers.py", args: ["${VALUE}"] },
  { name: "Generic Check All Checkboxes", resource: "Libraries/Keywords/GenericTogglers.py", args: ["${CONTAINER_LOCATOR}"] },
  { name: "Generic Uncheck All Checkboxes", resource: "Libraries/Keywords/GenericTogglers.py", args: ["${CONTAINER_LOCATOR}"] },
  { name: "Generic Capture Checked Checkbox Values", resource: "Libraries/Keywords/GenericTogglers.py", args: ["${CONTAINER_LOCATOR}"] },
  { name: "Generic Wait For Page Text", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${TEXT}"] },
  { name: "Generic Wait For Network Idle", resource: "Libraries/Keywords/GenericWaiters.py", args: [] },
  { name: "Generic Wait For Element Count To Be Zero", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Attach XML To Logs", resource: "Libraries/Keywords/GenericReporting.py", args: ["${XML}"] },
  { name: "Generic Attach HTML To Logs", resource: "Libraries/Keywords/GenericReporting.py", args: ["${HTML}"] },
  { name: "Generic Capture Table Column By Header", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "${HEADER}"] },
  { name: "Generic Click Table Cell By Coordinates", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0", "0"] },
  { name: "Generic Select Tab By Text", resource: "Libraries/Keywords/GenericComponents.py", args: ["${TAB_TEXT}"] },
  { name: "Generic Get Active Tab Text", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Select Accordion By Title", resource: "Libraries/Keywords/GenericComponents.py", args: ["${TITLE}"] },
  { name: "Generic Select Pagination Page", resource: "Libraries/Keywords/GenericComponents.py", args: ["${PAGE_NUMBER}"] },
  { name: "Generic Select Toggle Switch By Label", resource: "Libraries/Keywords/GenericComponents.py", args: ["${LABEL}", "${True}"] },
  { name: "Generic Select Breadcrumb Item", resource: "Libraries/Keywords/GenericComponents.py", args: ["${TEXT}"] },
  { name: "Generic Select Chip By Text", resource: "Libraries/Keywords/GenericComponents.py", args: ["${TEXT}"] },
  { name: "Generic Locator Creator By Placeholder Contains", resource: "Libraries/Keywords/GenericGetters.py", args: ["${PLACEHOLDER}"] },
  { name: "Generic Locator Creator By Label Contains", resource: "Libraries/Keywords/GenericGetters.py", args: ["${LABEL}"] },
  { name: "Generic Locator Creator For Link", resource: "Libraries/Keywords/GenericGetters.py", args: ["${TEXT}"] },
  { name: "Generic Capture Local Storage Keys", resource: "Libraries/Keywords/GenericStorage.py", args: [] },
  { name: "Generic Capture Session Storage Keys", resource: "Libraries/Keywords/GenericStorage.py", args: [] },
  { name: "Generic Capture Cookie Names", resource: "Libraries/Keywords/GenericStorage.py", args: [] },
  { name: "Generic Wait For Tab Count", resource: "Libraries/Keywords/GenericTabs.py", args: ["2"] },
  { name: "Generic Drag And Drop By Offset", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}", "50", "0"] },
  { name: "Generic Click Element By Index", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}", "0"] },
  { name: "Generic Click Submit Button", resource: "Libraries/Keywords/GenericClickables.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Set Range Input", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LOCATOR}", "50"] },
  { name: "Generic Select Dropdown Option Exact Label", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${LABEL}"] },
  { name: "Generic Capture Dropdown Selected Options", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Dropdown Option Count", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "5"] },
  { name: "Generic Capture Invalid Form Fields", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Log Table", resource: "Libraries/Keywords/GenericReporting.py", args: ["${DATA}"] },
  { name: "Generic Wait For Select Option", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "${OPTION}"] },
  { name: "Generic Capture Modal Title", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Select Modal Button By Text", resource: "Libraries/Keywords/GenericComponents.py", args: ["${BUTTON_TEXT}"] },
  { name: "Generic Close Modal", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Locator Creator By Image Alt", resource: "Libraries/Keywords/GenericGetters.py", args: ["${ALT_TEXT}"] },
  { name: "Generic Locator Creator By Input Type", resource: "Libraries/Keywords/GenericGetters.py", args: ["${TYPE}"] },
  { name: "Generic Capture Browser Timezone", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Page Language", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Meta Content", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${NAME}"] },
  { name: "Generic Capture Horizontal Overflow", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Resource Timing Summary", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Assert Element Attribute Equals", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${ATTRIBUTE}", "${EXPECTED}"] },
  { name: "Generic Assert Element Text Equals", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${EXPECTED}"] },
  { name: "Generic Assert Page Has No Horizontal Overflow", resource: "Libraries/Keywords/GenericAssertors.py", args: [] },
  { name: "Generic Wait For URL To Change", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${PREVIOUS_URL}"] },
  { name: "Generic Wait For Cookie", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${COOKIE_NAME}"] },
  { name: "Generic Click Element By Text If Exists", resource: "Libraries/Keywords/GenericClickables.py", args: ["${TEXT}"] },
  { name: "Generic Hover Element By Test Id", resource: "Libraries/Keywords/GenericClickables.py", args: ["${TEST_ID}"] },
  { name: "Generic Click Last Visible Element", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}"] },
  { name: "Generic Append Text By Label", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LABEL}", "${TEXT}"] },
  { name: "Generic Select Dropdown Option By Text Contains", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${TEXT}"] },
  { name: "Generic Select Dropdown Options By Value", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${VALUES}"] },
  { name: "Generic Capture Checkbox Count", resource: "Libraries/Keywords/GenericTogglers.py", args: ["${CONTAINER_LOCATOR}"] },
  { name: "Generic Capture Table Cell By Header", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0", "${HEADER}"] },
  { name: "Generic Assert Table Column Contains", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0", "${EXPECTED}"] },
  { name: "Generic Capture Form Field Count", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Shadow Select Dropdown Option", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}", "${OPTION}"] },
  { name: "Generic Shadow Toggle Checkbox", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}", "${True}"] },
  { name: "Generic Capture Local Storage Length", resource: "Libraries/Keywords/GenericStorage.py", args: [] },
  { name: "Generic Capture Session Storage Length", resource: "Libraries/Keywords/GenericStorage.py", args: [] },
  { name: "Generic Set Viewport Size", resource: "Libraries/Keywords/GenericViewport.py", args: ["1280", "720"] },
  { name: "Generic Set Window Size", resource: "Libraries/Keywords/GenericViewport.py", args: ["1280", "720"] },
  { name: "Generic Press Enter", resource: "Libraries/Keywords/GenericKeyboard.py", args: [] },
  { name: "Generic Press Escape", resource: "Libraries/Keywords/GenericKeyboard.py", args: [] },
  { name: "Generic Press Tab", resource: "Libraries/Keywords/GenericKeyboard.py", args: [] },
  { name: "Generic Submit By Enter", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Select All Text In Input", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Maximize Window", resource: "Libraries/Keywords/GenericViewport.py", args: [] },
  { name: "Generic Switch To Tab By Title", resource: "Libraries/Keywords/GenericTabs.py", args: ["${TITLE_PART}"] },
  { name: "Generic Set Multiple Local Storage Items", resource: "Libraries/Keywords/GenericStorage.py", args: ["&{ITEMS}"] },
  { name: "Generic Set Multiple Session Storage Items", resource: "Libraries/Keywords/GenericStorage.py", args: ["&{ITEMS}"] },
  { name: "Generic Capture Performance Paint Timing", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Assert Visible Element Count", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "1"] },
  { name: "Generic Assert Element Attribute Present", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${ATTRIBUTE}"] },
  { name: "Generic Wait For Visible Element Count At Least", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "1"] },
  { name: "Generic Capture Dropdown Option Count", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Table Cell By Header Equals", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0", "${HEADER}", "${EXPECTED}"] },
  { name: "Generic Click Element By Id", resource: "Libraries/Keywords/GenericClickables.py", args: ["${ID}"] },
  { name: "Generic Click Element By Name", resource: "Libraries/Keywords/GenericClickables.py", args: ["${NAME}"] },
  { name: "Generic Click Element By Class", resource: "Libraries/Keywords/GenericClickables.py", args: ["${CLASS}"] },
  { name: "Generic Fill Input Field By Attribute", resource: "Libraries/Keywords/GenericFillers.py", args: ["${ATTRIBUTE}", "${VALUE}", "${TEXT}"] },
  { name: "Generic Capture Selected Radio Button", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Wait For Modal Visible", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Wait For Modal Hidden", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Assert Form Invalid", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Shadow Capture Text List", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Attach CSV To Logs", resource: "Libraries/Keywords/GenericReporting.py", args: ["${ROWS}"] },
  { name: "Generic Fill OTP Inputs", resource: "Libraries/Keywords/GenericFillers.py", args: ["${OTP_CODE}"] },
  { name: "Generic Capture OTP Value", resource: "Libraries/Keywords/GenericFillers.py", args: [] },
  { name: "Generic Capture Element Aria Attributes", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Page Meta Tags", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Links", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Image Sources", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Assert Element Has Role", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "button"] },
  { name: "Generic Assert Element Aria Label", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${LABEL}"] },
  { name: "Generic Assert Element Has No Horizontal Overflow", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Text Not Empty", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Cookie Removed", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${COOKIE_NAME}"] },
  { name: "Generic Click Table Cell By Header", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0", "${HEADER}"] },
  { name: "Generic Capture Table Unique Column Values", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0"] },
  { name: "Generic Select List Item By Text", resource: "Libraries/Keywords/GenericComponents.py", args: ["${TEXT}"] },
  { name: "Generic Capture List Item Texts", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Focus First Invalid Field", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Shadow Click By Text", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${TEXT}"] },
  { name: "Generic Shadow Scroll Into View", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Click Image By Alt", resource: "Libraries/Keywords/GenericClickables.py", args: ["${ALT_TEXT}"] },
  { name: "Generic Hover Element By Placeholder", resource: "Libraries/Keywords/GenericClickables.py", args: ["${PLACEHOLDER}"] },
  { name: "Generic Log Browser Info", resource: "Libraries/Keywords/GenericReporting.py", args: ["${MESSAGE}"] },
  { name: "Generic Capture Duplicate Ids", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Capture Images Missing Alt", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Capture Inputs Without Labels", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Capture Empty Buttons", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Capture Accessibility Summary", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Assert No Duplicate Ids", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Assert No Images Missing Alt", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Assert No Unlabeled Inputs", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Assert No Empty Buttons", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Assert No Accessibility Violations", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Capture Alert Banner Texts", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Dismiss Alert Banner", resource: "Libraries/Keywords/GenericComponents.py", args: ["${TEXT}"] },
  { name: "Generic Select Menu Item By Text", resource: "Libraries/Keywords/GenericComponents.py", args: ["${TEXT}"] },
  { name: "Generic Capture CSS Variable", resource: "Libraries/Keywords/GenericCaptures.py", args: ["--accent"] },
  { name: "Generic Assert Page Not Contains Text", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${TEXT}"] },
  { name: "Generic Assert Element Not Aria Hidden", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Tag Name", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "button"] },
  { name: "Generic Wait For Element Attached", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Class Removed", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "loading"] },
  { name: "Generic Wait For Title To Change", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${PREVIOUS_TITLE}"] },
  { name: "Generic Click Element By Attribute", resource: "Libraries/Keywords/GenericClickables.py", args: ["data-action", "save"] },
  { name: "Generic Select Autocomplete Option Containing", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${TEXT}"] },
  { name: "Generic Capture Checkbox States", resource: "Libraries/Keywords/GenericTogglers.py", args: ["${CONTAINER_LOCATOR}"] },
  { name: "Generic Shadow Get Input Value", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Cookie Exists", resource: "Libraries/Keywords/GenericStorage.py", args: ["${COOKIE_NAME}"] },
  { name: "Generic Close Tab By Index", resource: "Libraries/Keywords/GenericTabs.py", args: ["0"] },
  { name: "Generic Press Shortcut", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["Control+A"] },
  { name: "Generic Clear Input Field By Shortcut", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Locator Creator By Value", resource: "Libraries/Keywords/GenericGetters.py", args: ["${VALUE}"] },
  { name: "Generic Iframe Count", resource: "Libraries/Keywords/GenericIframes.py", args: [] },
  { name: "Generic Iframe Element Exists", resource: "Libraries/Keywords/GenericIframes.py", args: ["${FRAME}", "${INNER}"] },
  { name: "Generic Iframe Click", resource: "Libraries/Keywords/GenericIframes.py", args: ["${FRAME}", "${INNER}"] },
  { name: "Generic Iframe Click By Text", resource: "Libraries/Keywords/GenericIframes.py", args: ["${FRAME}", "${TEXT}"] },
  { name: "Generic Iframe Fill", resource: "Libraries/Keywords/GenericIframes.py", args: ["${FRAME}", "${INNER}", "${TEXT}"] },
  { name: "Generic Iframe Get Text", resource: "Libraries/Keywords/GenericIframes.py", args: ["${FRAME}", "${INNER}"] },
  { name: "Generic Iframe Get Attribute", resource: "Libraries/Keywords/GenericIframes.py", args: ["${FRAME}", "${INNER}", "${ATTRIBUTE}"] },
  { name: "Generic Dispatch Event", resource: "Libraries/Keywords/GenericComponents.py", args: ["${LOCATOR}", "change"] },
  { name: "Generic Dispatch Custom Event", resource: "Libraries/Keywords/GenericComponents.py", args: ["${LOCATOR}", "custom-event"] },
  { name: "Generic Assert Page Has Language Attribute", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Assert Element Focusable", resource: "Libraries/Keywords/GenericAccessibility.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Elements Missing Accessible Name", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Assert No Elements Missing Accessible Name", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Capture Headings", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Element Direction", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Class Added", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "active"] },
  { name: "Generic Wait For Attribute Value To Change", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "aria-expanded", "false"] },
  { name: "Generic Click Table Header To Sort", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "${HEADER}"] },
  { name: "Generic Fill DateTime Input", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "2030-01-01T10:00"] },
  { name: "Generic Click Element At Position", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATOR}", "10", "10"] },
  { name: "Generic Capture Form Values By Label", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Shadow Hover", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Locator Creator By Tag", resource: "Libraries/Keywords/GenericGetters.py", args: ["button"] },
  { name: "Generic Click First Available Element", resource: "Libraries/Keywords/GenericClickables.py", args: ["${LOCATORS}"] },
  { name: "Generic Double Click Element By Text", resource: "Libraries/Keywords/GenericClickables.py", args: ["${TEXT}"] },
  { name: "Generic Fill Input Field And Press Enter", resource: "Libraries/Keywords/GenericFillers.py", args: ["${LOCATOR}", "${TEXT}"] },
  { name: "Generic Capture Selection Text", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Page Visibility State", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Visible Tooltip Text", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Capture Breadcrumb Texts", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Capture Stepper Steps", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Select Stepper Step By Text", resource: "Libraries/Keywords/GenericComponents.py", args: ["${TEXT}"] },
  { name: "Generic Assert Element Interactive", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Attribute Starts With", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${ATTRIBUTE}", "${PREFIX}"] },
  { name: "Generic Wait For Any Text", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${TEXTS}"] },
  { name: "Generic Wait For Element Text One Of", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "${TEXTS}"] },
  { name: "Generic Wait For Element Count To Change", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "${PREVIOUS_COUNT}"] },
  { name: "Generic Capture Table Column Sum", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0"] },
  { name: "Generic Assert Table Sorted By Column", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0"] },
  { name: "Generic Capture Required Form Fields", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Shadow Capture Attributes", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Shadow Clear Input", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Capture Cookie Details", resource: "Libraries/Keywords/GenericStorage.py", args: ["${COOKIE_NAME}"] },
  { name: "Generic Assert Local Storage Item", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}", "${VALUE}"] },
  { name: "Generic Assert Session Storage Item", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}", "${VALUE}"] },
  { name: "Generic Assert Cookie Present", resource: "Libraries/Keywords/GenericStorage.py", args: ["${COOKIE_NAME}"] },
  { name: "Generic Assert Cookie Value", resource: "Libraries/Keywords/GenericStorage.py", args: ["${COOKIE_NAME}", "${VALUE}"] },
  { name: "Generic Get Tab Count", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Select Tab By Index", resource: "Libraries/Keywords/GenericComponents.py", args: ["0"] },
  { name: "Generic Assert Table Header Contains", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "${HEADER}"] },
  { name: "Generic Wait For All Elements Visible", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For All Elements Hidden", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element Count At Most", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "0"] },
  { name: "Generic Assert Visible Element Count At Least", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "1"] },
  { name: "Generic Assert Element Attribute Not Empty", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${ATTRIBUTE}"] },
  { name: "Generic Assert Page Has Title", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Assert No Empty Headings", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Press Space", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Press Arrow Down", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Press Arrow Up", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Press Arrow Left", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Press Arrow Right", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Right Click Element By Text", resource: "Libraries/Keywords/GenericClickables.py", args: ["${TEXT}"] },
  { name: "Generic Hover Element By Id", resource: "Libraries/Keywords/GenericClickables.py", args: ["${ID}"] },
  { name: "Generic Iframe Element Count", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${SELECTOR}"] },
  { name: "Generic Capture URL Query Parameters", resource: "Libraries/Keywords/GenericNavigations.py", args: [] },
  { name: "Generic Get URL Query Parameter", resource: "Libraries/Keywords/GenericNavigations.py", args: ["${PARAM}"] },
  { name: "Generic Assert URL Starts With", resource: "Libraries/Keywords/GenericNavigations.py", args: ["${PREFIX}"] },
  { name: "Generic Assert URL Ends With", resource: "Libraries/Keywords/GenericNavigations.py", args: ["${SUFFIX}"] },
  { name: "Generic Capture URL Hash", resource: "Libraries/Keywords/GenericNavigations.py", args: [] },
  { name: "Generic Capture DOM Summary", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Page Text Length", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Element Client Dimensions", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Active Element Info", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Assert Element Text Matches Regex", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${PATTERN}"] },
  { name: "Generic Assert Element Value Matches Regex", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${PATTERN}"] },
  { name: "Generic Assert Page Text Matches Regex", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${PATTERN}"] },
  { name: "Generic Assert Element Attribute Matches Regex", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${ATTRIBUTE}", "${PATTERN}"] },
  { name: "Generic Assert Table Row Count At Least", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${TABLE_LOCATOR}", "1"] },
  { name: "Generic Wait For Element Enabled", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element Disabled", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For URL To Contain", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${FRAGMENT}"] },
  { name: "Generic Wait For URL To Change", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${PREVIOUS_URL}"] },
  { name: "Generic Wait For Text To Disappear", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${TEXT}"] },
  { name: "Generic Capture Form Action", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Capture Form Method", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Capture Form Input Types", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Clear Form Field By Name", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}", "${FIELD_NAME}"] },
  { name: "Generic Set Mobile Viewport", resource: "Libraries/Keywords/GenericViewport.py", args: [] },
  { name: "Generic Set Tablet Viewport", resource: "Libraries/Keywords/GenericViewport.py", args: [] },
  { name: "Generic Set Desktop Viewport", resource: "Libraries/Keywords/GenericViewport.py", args: [] },
  { name: "Generic Capture Viewport Orientation", resource: "Libraries/Keywords/GenericViewport.py", args: [] },
  { name: "Generic Assert Viewport Orientation", resource: "Libraries/Keywords/GenericViewport.py", args: ["landscape"] },
  { name: "Generic Assert Element Has Accessible Name", resource: "Libraries/Keywords/GenericAccessibility.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Images Missing Alt Text", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Assert All Images Have Alt Text", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Assert Local Storage Key Absent", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}"] },
  { name: "Generic Assert Session Storage Key Absent", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}"] },
  { name: "Generic Capture Radio Button Count", resource: "Libraries/Keywords/GenericPickers.py", args: [] },
  { name: "Generic Select Radio Button By Text", resource: "Libraries/Keywords/GenericPickers.py", args: ["${TEXT}"] },
  { name: "Generic Press Home", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Press End", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Press Page Up", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Press Page Down", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Toast Messages", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Wait For Toast Visible", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Wait For Toast Hidden", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Click Toast Action By Text", resource: "Libraries/Keywords/GenericComponents.py", args: ["${TEXT}"] },
  { name: "Generic Capture Iframe Sources", resource: "Libraries/Keywords/GenericIframes.py", args: [] },
  { name: "Generic Iframe Wait For Element", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${SELECTOR}"] },
  { name: "Generic Iframe Wait For Text", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${TEXT}"] },
  { name: "Generic Iframe Capture Input Value", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${SELECTOR}"] },
  { name: "Generic Attach Text To Logs", resource: "Libraries/Keywords/GenericReporting.py", args: ["${TEXT}"] },
  { name: "Generic Attach Markdown To Logs", resource: "Libraries/Keywords/GenericReporting.py", args: ["${MARKDOWN}"] },
  { name: "Generic Log Current URL", resource: "Libraries/Keywords/GenericReporting.py", args: [] },
  { name: "Generic Log Storage Snapshot", resource: "Libraries/Keywords/GenericReporting.py", args: [] },
  { name: "Generic Assert Cookie Absent", resource: "Libraries/Keywords/GenericStorage.py", args: ["${COOKIE_NAME}"] },
  { name: "Generic Capture Web Storage Size", resource: "Libraries/Keywords/GenericStorage.py", args: [] },
  { name: "Generic Capture Page Scroll Percentage", resource: "Libraries/Keywords/GenericScrollers.py", args: [] },
  { name: "Generic Assert Page Scrolled To Top", resource: "Libraries/Keywords/GenericScrollers.py", args: [] },
  { name: "Generic Assert Page Scrolled To Bottom", resource: "Libraries/Keywords/GenericScrollers.py", args: [] },
  { name: "Generic Scroll Element To Horizontal Fraction", resource: "Libraries/Keywords/GenericScrollers.py", args: ["${LOCATOR}", "0.5"] },
  { name: "Generic Capture Table Column Numeric Stats", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0"] },
  { name: "Generic Assert Table Cell Contains", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0", "0", "${TEXT}"] },
  { name: "Generic Capture Form Summary", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Assert Form Has Field", resource: "Libraries/Keywords/GenericForms.py", args: ["${FIELD_NAME}"] },
  { name: "Generic Capture Form Field Names", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Capture Page Fonts", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture All CSS Custom Properties", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Element Pseudo Style", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Focusable Elements", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Capture Inputs Missing Labels", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Assert All Inputs Have Labels", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Assert Page Has Main Landmark", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Press Backspace", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Press Delete", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Shadow Wait For Text", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}", "${TEXT}"] },
  { name: "Generic Shadow Wait For Hidden", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Shadow Dispatch Event", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}", "click"] },
  { name: "Generic Shadow Click By Index", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}", "0"] },
  { name: "Generic Capture Upload Field Info", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LOCATOR}"] },
  { name: "Generic Upload File By Label", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LABEL}", "${FILE}"] },
  { name: "Generic Capture Selected Upload Files", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Upload Field Accepts", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LOCATOR}", ".pdf"] },
  { name: "Generic Capture Checkbox Labels", resource: "Libraries/Keywords/GenericTogglers.py", args: [] },
  { name: "Generic Assert Checkbox Count At Least", resource: "Libraries/Keywords/GenericTogglers.py", args: ["1"] },
  { name: "Generic Capture Dropdown Disabled Options", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Dropdown Option Absent", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${OPTION}"] },
  { name: "Generic Capture Dropdown Optgroups", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Form Submit Buttons", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Assert Form Field Enabled", resource: "Libraries/Keywords/GenericForms.py", args: ["${FIELD_NAME}"] },
  { name: "Generic Log Performance Summary", resource: "Libraries/Keywords/GenericReporting.py", args: [] },
  { name: "Generic Capture Element Overflow", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Media Elements", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Image Details", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Assert Table Cell Matches Regex", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0", "0", ".*"] },
  { name: "Generic Wait For Attribute Empty", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "${ATTRIBUTE}"] },
  { name: "Generic Wait For Element Count Equal", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "0"] },
  { name: "Generic Assert Cookie Contains", resource: "Libraries/Keywords/GenericStorage.py", args: ["${COOKIE_NAME}", "${VALUE}"] },
  { name: "Generic Capture URL Parts", resource: "Libraries/Keywords/GenericNavigations.py", args: [] },
  { name: "Generic Assert URL Matches Regex", resource: "Libraries/Keywords/GenericNavigations.py", args: [".*"] },
  { name: "Generic Click Pagination Next", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Click Pagination Previous", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Scroll To Element If Not In Viewport", resource: "Libraries/Keywords/GenericScrollers.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Screen Dimensions", resource: "Libraries/Keywords/GenericViewport.py", args: [] },
  { name: "Generic Capture Device Pixel Ratio", resource: "Libraries/Keywords/GenericViewport.py", args: [] },
  { name: "Generic Capture Open Dialogs", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Capture Modal Buttons", resource: "Libraries/Keywords/GenericComponents.py", args: ["${MODAL_LOCATOR}"] },
  { name: "Generic Capture Table Column Empty Count", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0"] },
  { name: "Generic Capture Table Cell By Row Text And Header", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "${ROW_TEXT}", "${HEADER}"] },
  { name: "Generic Wait For URL To Equal", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${URL}"] },
  { name: "Generic Wait For Cookie Value", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${COOKIE_NAME}", "${VALUE}"] },
  { name: "Generic Wait For Local Storage Item Value", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${KEY}", "${VALUE}"] },
  { name: "Generic Assert Element Value Equals", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${VALUE}"] },
  { name: "Generic Assert Element Value Contains", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${VALUE}"] },
  { name: "Generic Assert Element Aria Expanded", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "true"] },
  { name: "Generic Locator Creator By Href Contains", resource: "Libraries/Keywords/GenericGetters.py", args: ["${FRAGMENT}"] },
  { name: "Generic Locator Creator By Attribute Contains", resource: "Libraries/Keywords/GenericGetters.py", args: ["${ATTRIBUTE}", "${FRAGMENT}"] },
  { name: "Generic Capture Page Text Sample", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Element Aria State", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Local Storage Empty", resource: "Libraries/Keywords/GenericStorage.py", args: [] },
  { name: "Generic Assert Session Storage Empty", resource: "Libraries/Keywords/GenericStorage.py", args: [] },
  { name: "Generic Capture Form Values By Name", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Assert Form Field Disabled", resource: "Libraries/Keywords/GenericForms.py", args: ["${FIELD_NAME}"] },
  { name: "Generic Capture Dropdown Option Index", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${OPTION}"] },
  { name: "Generic Select Dropdown Options By Index", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "0"] },
  { name: "Generic Assert Element Scrolled To Top", resource: "Libraries/Keywords/GenericScrollers.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Scrolled To Bottom", resource: "Libraries/Keywords/GenericScrollers.py", args: ["${LOCATOR}"] },
  { name: "Generic Iframe Clear Input", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${SELECTOR}"] },
  { name: "Generic Iframe Assert Element Visible", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${SELECTOR}"] },
  { name: "Generic Shadow Capture HTML", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Shadow Assert Element Visible", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Assert Upload Field Multiple", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Tabs", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Capture Accordion Items", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Capture Pagination State", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Assert Table Cell Greater Than", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0", "0", "0"] },
  { name: "Generic Assert Table Cell Less Than", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0", "0", "100"] },
  { name: "Generic Wait For Title To Contain", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${FRAGMENT}"] },
  { name: "Generic Wait For Session Storage Item Value", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${KEY}", "${VALUE}"] },
  { name: "Generic Wait For Element Text Length At Least", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "1"] },
  { name: "Generic Assert Element Text Not Matches Regex", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${PATTERN}"] },
  { name: "Generic Assert Element Attribute Not Matches Regex", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${ATTRIBUTE}", "${PATTERN}"] },
  { name: "Generic Assert Page Text Not Matches Regex", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${PATTERN}"] },
  { name: "Generic Capture Heading Hierarchy", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Landmark Elements", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Assert Local Storage Item Contains", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}", "${VALUE}"] },
  { name: "Generic Assert Session Storage Item Contains", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}", "${VALUE}"] },
  { name: "Generic Capture Form Validation Messages", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Focus Form Field By Name", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}", "${FIELD_NAME}"] },
  { name: "Generic Capture Dropdown Options Containing", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${TEXT}"] },
  { name: "Generic Capture URL Path Segments", resource: "Libraries/Keywords/GenericNavigations.py", args: [] },
  { name: "Generic Capture Page Max Scroll", resource: "Libraries/Keywords/GenericScrollers.py", args: [] },
  { name: "Generic Iframe Focus Element", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${SELECTOR}"] },
  { name: "Generic Shadow Focus Element", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Shadow Capture Tag Name", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Upload Files From Directory", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LOCATOR}", "${DIRECTORY}"] },
  { name: "Generic Assert Viewport Width At Least", resource: "Libraries/Keywords/GenericViewport.py", args: ["1024"] },
  { name: "Generic Assert Viewport Height At Least", resource: "Libraries/Keywords/GenericViewport.py", args: ["768"] },
  { name: "Generic Attach Text File To Logs", resource: "Libraries/Keywords/GenericReporting.py", args: ["${FILE_PATH}"] },
  { name: "Generic Log Element Box", resource: "Libraries/Keywords/GenericReporting.py", args: ["${LOCATOR}"] },
  { name: "Generic Press Function Key", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["1"] },
  { name: "Generic Press Shift Tab", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Get Active Tab Index", resource: "Libraries/Keywords/GenericTabs.py", args: [] },
  { name: "Generic Close Tabs Other Than Active", resource: "Libraries/Keywords/GenericTabs.py", args: [] },
  { name: "Generic Capture Selected Radio Buttons", resource: "Libraries/Keywords/GenericTogglers.py", args: [] },
  { name: "Generic Locator Creator By Id Contains", resource: "Libraries/Keywords/GenericGetters.py", args: ["${ID_PART}"] },
  { name: "Generic Locator Creator By Title Contains", resource: "Libraries/Keywords/GenericGetters.py", args: ["${TITLE_PART}"] },
  { name: "Generic Capture Script Sources", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Capture Stylesheet Links", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Assert Element Readonly", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Has No Vertical Overflow", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element Aria Expanded", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "true"] },
  { name: "Generic Wait For Selected Dropdown Option", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "${OPTION}"] },
  { name: "Generic Wait For Form Valid", resource: "Libraries/Keywords/GenericWaiters.py", args: [] },
  { name: "Generic Capture Local Storage JSON Item", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}"] },
  { name: "Generic Capture Form Dirty Fields", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Reset Form Field By Name", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}", "${FIELD_NAME}"] },
  { name: "Generic Capture Chip Texts", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Capture Table Footer Cells", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}"] },
  { name: "Generic Assert URL Path Equals", resource: "Libraries/Keywords/GenericNavigations.py", args: ["/home"] },
  { name: "Generic Assert URL Origin Equals", resource: "Libraries/Keywords/GenericNavigations.py", args: ["https://example.com"] },
  { name: "Generic Iframe Capture Text List", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${SELECTOR}"] },
  { name: "Generic Iframe Select Dropdown Option", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${SELECTOR}", "${OPTION}"] },
  { name: "Generic Shadow Assert Text Contains", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}", "${TEXT}"] },
  { name: "Generic Shadow Capture Visible Count", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Assert No File Selected", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LOCATOR}"] },
  { name: "Generic Attach JSON File To Logs", resource: "Libraries/Keywords/GenericReporting.py", args: ["${FILE_PATH}"] },
  { name: "Generic Press Key Multiple Times", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${KEY}", "2"] },
  { name: "Generic Switch To Next Tab", resource: "Libraries/Keywords/GenericTabs.py", args: [] },
  { name: "Generic Switch To Previous Tab", resource: "Libraries/Keywords/GenericTabs.py", args: [] },
  { name: "Generic Capture Indeterminate Checkboxes", resource: "Libraries/Keywords/GenericTogglers.py", args: [] },
  { name: "Generic Locator Creator By Class Contains", resource: "Libraries/Keywords/GenericGetters.py", args: ["${CLASS}"] },
  { name: "Generic Locator Creator By Test Id Contains", resource: "Libraries/Keywords/GenericGetters.py", args: ["${TEST_ID}"] },
  { name: "Generic Capture Element Label Text", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Page Color Scheme", resource: "Libraries/Keywords/GenericCaptures.py", args: [] },
  { name: "Generic Assert Element Editable", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Has Placeholder", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For URL To Match Regex", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${PATTERN}"] },
  { name: "Generic Set Local Storage JSON Item", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}", "${VALUE}"] },
  { name: "Generic Capture Form Field Info", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}"] },
  { name: "Generic Clear Form Fields By Name", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}", "${FIELD_NAMES}"] },
  { name: "Generic Capture Dropdown Selected Option Texts", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}"] },
  { name: "Generic Select Accordion By Index", resource: "Libraries/Keywords/GenericComponents.py", args: ["0"] },
  { name: "Generic Scroll Page By Viewport Height", resource: "Libraries/Keywords/GenericScrollers.py", args: ["1"] },
  { name: "Generic Iframe Capture HTML", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${SELECTOR}"] },
  { name: "Generic Shadow Capture Computed Property", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}", "display"] },
  { name: "Generic Shadow Assert Element Hidden", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Assert URL Contains", resource: "Libraries/Keywords/GenericNavigations.py", args: ["${FRAGMENT}"] },
  { name: "Generic Assert URL Not Contains", resource: "Libraries/Keywords/GenericNavigations.py", args: ["${FRAGMENT}"] },
  { name: "Generic Assert Page Has Exactly One H1", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Attach CSV File To Logs", resource: "Libraries/Keywords/GenericReporting.py", args: ["${FILE_PATH}"] },
  { name: "Generic Attach XML File To Logs", resource: "Libraries/Keywords/GenericReporting.py", args: ["${FILE_PATH}"] },
  { name: "Generic Assert Tab Count", resource: "Libraries/Keywords/GenericTabs.py", args: ["2"] },
  { name: "Generic Close Tab By Title", resource: "Libraries/Keywords/GenericTabs.py", args: ["${TITLE}"] },
  { name: "Generic Assert Checkbox By Label Checked", resource: "Libraries/Keywords/GenericTogglers.py", args: ["${LABEL}"] },
  { name: "Generic Locator Creator By Attribute Ends With", resource: "Libraries/Keywords/GenericGetters.py", args: ["${ATTRIBUTE}", "${SUFFIX}"] },
  { name: "Generic Locator Creator By Text Starts With", resource: "Libraries/Keywords/GenericGetters.py", args: ["${TEXT}"] },
  { name: "Generic Capture Element Visibility Ratio", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Element Accessibility Name", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Not Readonly", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Has Accessible Description", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element Readonly", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Form Invalid", resource: "Libraries/Keywords/GenericWaiters.py", args: [] },
  { name: "Generic Capture Session Storage JSON Item", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}"] },
  { name: "Generic Set Session Storage JSON Item", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}", "${VALUE}"] },
  { name: "Generic Submit Form By Button Text", resource: "Libraries/Keywords/GenericForms.py", args: ["${TEXT}"] },
  { name: "Generic Assert Form Field Required", resource: "Libraries/Keywords/GenericForms.py", args: ["${FIELD_NAME}"] },
  { name: "Generic Capture Dropdown Enabled Options", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}"] },
  { name: "Generic Collapse All Accordions", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Assert Table Column All Non Empty", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0"] },
  { name: "Generic Scroll To Element Horizontally Centered", resource: "Libraries/Keywords/GenericScrollers.py", args: ["${LOCATOR}"] },
  { name: "Generic Iframe Scroll Into View", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${SELECTOR}"] },
  { name: "Generic Shadow Capture Element Box", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Clear Upload Field By Label", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LABEL}"] },
  { name: "Generic Capture Window Position", resource: "Libraries/Keywords/GenericViewport.py", args: [] },
  { name: "Generic Log Environment Info", resource: "Libraries/Keywords/GenericReporting.py", args: [] },
  { name: "Generic Press Context Menu Key", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture All Tab Info", resource: "Libraries/Keywords/GenericTabs.py", args: [] },
  { name: "Generic Assert Any Checkbox Checked", resource: "Libraries/Keywords/GenericTogglers.py", args: [] },
  { name: "Generic Capture Checkbox Count By Name", resource: "Libraries/Keywords/GenericTogglers.py", args: [] },
  { name: "Generic Locator Creator By Attribute Starts With", resource: "Libraries/Keywords/GenericGetters.py", args: ["${ATTRIBUTE}", "${PREFIX}"] },
  { name: "Generic Locator Creator By Text Ends With", resource: "Libraries/Keywords/GenericGetters.py", args: ["${TEXT}"] },
  { name: "Generic Capture Element Z Index", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Element Opacity", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Has Tabindex", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Not Editable", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Element Not Readonly", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Selected Dropdown Value", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "${VALUE}"] },
  { name: "Generic Assert Local Storage Key Present", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}"] },
  { name: "Generic Assert Session Storage Key Present", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}"] },
  { name: "Generic Enable Form Field By Name", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}", "${FIELD_NAME}"] },
  { name: "Generic Disable Form Field By Name", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}", "${FIELD_NAME}"] },
  { name: "Generic Capture Radio Button Groups", resource: "Libraries/Keywords/GenericPickers.py", args: [] },
  { name: "Generic Expand All Accordions", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Assert Table Column All Numeric", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0"] },
  { name: "Generic Iframe Capture Element Box", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${SELECTOR}"] },
  { name: "Generic Assert Upload Field Required", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert URL Host Equals", resource: "Libraries/Keywords/GenericNavigations.py", args: ["example.com"] },
  { name: "Generic Assert URL Scheme Equals", resource: "Libraries/Keywords/GenericNavigations.py", args: ["https"] },
  { name: "Generic Assert Page Language Equals", resource: "Libraries/Keywords/GenericAccessibility.py", args: ["en"] },
  { name: "Generic Attach HTML File To Logs", resource: "Libraries/Keywords/GenericReporting.py", args: ["${FILE_PATH}"] },
  { name: "Generic Switch To Tab By Index If Exists", resource: "Libraries/Keywords/GenericTabs.py", args: ["0"] },
  { name: "Generic Capture Active Tab Info", resource: "Libraries/Keywords/GenericTabs.py", args: [] },
  { name: "Generic Locator Creator By Name Contains", resource: "Libraries/Keywords/GenericGetters.py", args: ["${NAME}"] },
  { name: "Generic Locator Creator By Attribute Not Contains", resource: "Libraries/Keywords/GenericGetters.py", args: ["${ATTRIBUTE}", "${VALUE}"] },
  { name: "Generic Capture Element Typography", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Element Background", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Text Length At Least", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "1"] },
  { name: "Generic Assert Element Text Length At Most", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "100"] },
  { name: "Generic Wait For Attribute Not Empty", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "${ATTRIBUTE}"] },
  { name: "Generic Wait For Checkbox Checked", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Local Storage Item Not Contains", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}", "${VALUE}"] },
  { name: "Generic Assert Session Storage Item Not Contains", resource: "Libraries/Keywords/GenericStorage.py", args: ["${KEY}", "${VALUE}"] },
  { name: "Generic Set Form Field Value By Name", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}", "${FIELD_NAME}", "${VALUE}"] },
  { name: "Generic Set Checkbox In Form By Name", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}", "${FIELD_NAME}"] },
  { name: "Generic Assert Dropdown Enabled", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Selected Tab Index", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Capture Table Column Duplicate Values", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0"] },
  { name: "Generic Capture Element Max Scroll", resource: "Libraries/Keywords/GenericScrollers.py", args: ["${LOCATOR}"] },
  { name: "Generic Iframe Assert Element Count At Least", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${SELECTOR}", "1"] },
  { name: "Generic Shadow Scroll To Bottom", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Assert Upload Field Disabled", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Viewport Width At Most", resource: "Libraries/Keywords/GenericViewport.py", args: ["1920"] },
  { name: "Generic Assert Viewport Height At Most", resource: "Libraries/Keywords/GenericViewport.py", args: ["1080"] },
  { name: "Generic Assert URL Path Starts With", resource: "Libraries/Keywords/GenericNavigations.py", args: ["/home"] },
  { name: "Generic Assert No Skipped Heading Levels", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Attach YAML File To Logs", resource: "Libraries/Keywords/GenericReporting.py", args: ["${FILE_PATH}"] },
  { name: "Generic Press Shift Enter", resource: "Libraries/Keywords/GenericKeyboard.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Tab Title By Index", resource: "Libraries/Keywords/GenericTabs.py", args: ["0"] },
  { name: "Generic Assert Checkbox By Name Checked", resource: "Libraries/Keywords/GenericTogglers.py", args: ["${FIELD_NAME}"] },
  { name: "Generic Capture Unchecked Checkboxes", resource: "Libraries/Keywords/GenericTogglers.py", args: [] },
  { name: "Generic Locator Creator By Class Not Contains", resource: "Libraries/Keywords/GenericGetters.py", args: ["${CLASS}"] },
  { name: "Generic Locator Creator By Tag And Class", resource: "Libraries/Keywords/GenericGetters.py", args: ["${TAG}", "${CLASS}"] },
  { name: "Generic Capture Element Cursor", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Element Border", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Has Cursor Pointer", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Placeholder Equals", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}", "${PLACEHOLDER}"] },
  { name: "Generic Wait For Local Storage Item Absent", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${KEY}"] },
  { name: "Generic Wait For Session Storage Item Absent", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${KEY}"] },
  { name: "Generic Remove Local Storage Keys By Prefix", resource: "Libraries/Keywords/GenericStorage.py", args: ["${PREFIX}"] },
  { name: "Generic Remove Session Storage Keys By Prefix", resource: "Libraries/Keywords/GenericStorage.py", args: ["${PREFIX}"] },
  { name: "Generic Capture Form Field Value By Name", resource: "Libraries/Keywords/GenericForms.py", args: ["${FORM_LOCATOR}", "${FIELD_NAME}"] },
  { name: "Generic Assert Form Field Empty", resource: "Libraries/Keywords/GenericForms.py", args: ["${FIELD_NAME}"] },
  { name: "Generic Capture Dropdown Selected Option Index", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}"] },
  { name: "Generic Select Chip By Index", resource: "Libraries/Keywords/GenericComponents.py", args: ["0"] },
  { name: "Generic Assert Table Column Has No Duplicates", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0"] },
  { name: "Generic Scroll To Text If Exists", resource: "Libraries/Keywords/GenericScrollers.py", args: ["${TEXT}"] },
  { name: "Generic Iframe Assert Text Contains", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${TEXT}"] },
  { name: "Generic Iframe Assert Element Hidden", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${SELECTOR}"] },
  { name: "Generic Shadow Assert Element Not Exists", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Capture Upload Field Accept Types", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Viewport Aspect Ratio", resource: "Libraries/Keywords/GenericViewport.py", args: [] },
  { name: "Generic Assert Page Has No Empty Links", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
  { name: "Generic Assert Focusable Elements Count At Least", resource: "Libraries/Keywords/GenericAccessibility.py", args: ["1"] },
  { name: "Generic Close Tabs By URL", resource: "Libraries/Keywords/GenericTabs.py", args: ["${URL_PART}"] },
  { name: "Generic Capture Tab URL By Index", resource: "Libraries/Keywords/GenericTabs.py", args: ["0"] },
  { name: "Generic Capture Disabled Checkboxes", resource: "Libraries/Keywords/GenericTogglers.py", args: [] },
  { name: "Generic Set Checkbox By Name Checked", resource: "Libraries/Keywords/GenericTogglers.py", args: ["${FIELD_NAME}"] },
  { name: "Generic Locator Creator By Href Ends With", resource: "Libraries/Keywords/GenericGetters.py", args: ["${HREF_SUFFIX}"] },
  { name: "Generic Locator Creator By Aria Label Contains", resource: "Libraries/Keywords/GenericGetters.py", args: ["${LABEL}"] },
  { name: "Generic Capture Element Box Shadow", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Element Outline", resource: "Libraries/Keywords/GenericCaptures.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Text Overflows", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Assert Element Has Outline", resource: "Libraries/Keywords/GenericAssertors.py", args: ["${LOCATOR}"] },
  { name: "Generic Wait For Selected Radio Button", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${GROUP_NAME}", "${VALUE}"] },
  { name: "Generic Wait For Element Style Contains", resource: "Libraries/Keywords/GenericWaiters.py", args: ["${LOCATOR}", "display", "block"] },
  { name: "Generic Capture Local Storage Keys By Prefix", resource: "Libraries/Keywords/GenericStorage.py", args: ["${PREFIX}"] },
  { name: "Generic Capture Session Storage Keys By Prefix", resource: "Libraries/Keywords/GenericStorage.py", args: ["${PREFIX}"] },
  { name: "Generic Assert Form Has Submit Button", resource: "Libraries/Keywords/GenericForms.py", args: [] },
  { name: "Generic Select Dropdown Option By Value Contains", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}", "${VALUE}"] },
  { name: "Generic Capture Dropdown Selected Option Values", resource: "Libraries/Keywords/GenericPickers.py", args: ["${LOCATOR}"] },
  { name: "Generic Capture Stepper Current Step", resource: "Libraries/Keywords/GenericComponents.py", args: [] },
  { name: "Generic Capture Table Cell Link Href", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0", "0"] },
  { name: "Generic Assert Table Cell Empty", resource: "Libraries/Keywords/GenericTables.py", args: ["${TABLE_LOCATOR}", "0", "0"] },
  { name: "Generic Scroll Element To Left", resource: "Libraries/Keywords/GenericScrollers.py", args: ["${LOCATOR}"] },
  { name: "Generic Scroll Element To Right", resource: "Libraries/Keywords/GenericScrollers.py", args: ["${LOCATOR}"] },
  { name: "Generic Iframe Assert Element Text Contains", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${SELECTOR}", "${TEXT}"] },
  { name: "Generic Iframe Click If Exists", resource: "Libraries/Keywords/GenericIframes.py", args: ["iframe", "${SELECTOR}"] },
  { name: "Generic Shadow Scroll To Top", resource: "Libraries/Keywords/GenericShadowDom.py", args: ["${SELECTOR}"] },
  { name: "Generic Upload File And Verify", resource: "Libraries/Keywords/GenericUploaders.py", args: ["${LOCATOR}", "${FILE_PATH}"] },
  { name: "Generic Set Viewport Orientation", resource: "Libraries/Keywords/GenericViewport.py", args: ["landscape"] },
  { name: "Generic Capture URL Filename", resource: "Libraries/Keywords/GenericNavigations.py", args: [] },
  { name: "Generic Assert Page Has Meta Description", resource: "Libraries/Keywords/GenericAccessibility.py", args: [] },
];

function importLabel(source?: string): string | null {
  if (!source) return null;
  if (!source.includes("/") && !source.includes(".")) return `Library    ${source}`;
  const low = source.toLowerCase();
  if (low.endsWith(".resource") || low.endsWith(".robot")) return `Resource    ${source.split("/").slice(-1)[0]}`;
  return `Library    ${source}`;
}

export default function SnippetsPanel({ onInsert }: { onInsert: (text: string, source?: string) => void }) {
  const { t } = useT();
  const [filter, setFilter] = useState("");
  const [cat, setCat] = useState<SnippetCat | "all" | "mine">("all");
  const [copied, setCopied] = useState("");
  const [custom, setCustom] = useState<CustomSnippet[]>(loadCustom);
  const [form, setForm] = useState<{ id: string; title: string; code: string } | null>(null);
  const [genericFilter, setGenericFilter] = useState("");

  function saveCustom(next: CustomSnippet[]) {
    setCustom(next);
    try {
      localStorage.setItem(CUSTOM_KEY, JSON.stringify(next.slice(0, CUSTOM_CAP)));
    } catch { /* ignore */ }
  }

  function persistForm() {
    if (!form || !form.title.trim() || !form.code.trim()) return;
    const entry: CustomSnippet = {
      id: form.id || `${Date.now()}`,
      title: form.title.trim().slice(0, 80),
      code: form.code.replace(/\r\n/g, "\n").slice(0, 8000),
      updated: Date.now(),
    };
    if (form.id && custom.some((c) => c.id === form.id)) {
      saveCustom(custom.map((c) => (c.id === form.id ? entry : c)));
    } else {
      saveCustom([entry, ...custom]);
    }
    setForm(null);
  }

  const shown: CardSnippet[] = useMemo(() => {
    const f = filter.trim().toLowerCase();
    const builtin: CardSnippet[] = SNIPPETS.map((s) => ({
      id: s.id, cat: s.cat, title: t(s.titleKey as any) as string, desc: t(s.descKey as any) as string, code: s.code, source: s.source,
    }));
    const mine: CardSnippet[] = custom.map((c) => ({ id: `custom-${c.id}`, cat: "mine" as const, title: c.title, code: c.code, mine: true }));
    let all = [...mine, ...builtin];
    if (cat === "mine") all = all.filter((s) => s.mine);
    else if (cat !== "all") all = all.filter((s) => s.cat === cat);
    if (!f) return all;
    return all.filter((s) => `${s.title}\n${s.code}\n${s.desc ?? ""}`.toLowerCase().includes(f));
  }, [filter, t, custom, cat]);

  const shownGeneric = useMemo(() => {
    const f = genericFilter.trim().toLowerCase();
    if (!f) return GENERIC_KW;
    return GENERIC_KW.filter((g) => `${g.name}\n${g.resource}`.toLowerCase().includes(f));
  }, [genericFilter]);

  const counts = useMemo(() => {
    const m = new Map<string, number>();
    for (const s of SNIPPETS) m.set(s.cat, (m.get(s.cat) ?? 0) + 1);
    return m;
  }, []);

  async function copy(code: string, id: string) {
    try {
      await navigator.clipboard.writeText(code);
    } catch {
      copyFallback(code);
    }
    setCopied(id);
    setTimeout(() => setCopied(""), 1500);
  }

  return (
    <div className="panel">
      <div className="panel-card panel-toolbar">
        <input value={filter} onChange={(e) => setFilter(e.target.value)}
          placeholder={t("snippets.filterPh")} style={{ flex: "1 1 140px", minWidth: 0, maxWidth: "100%" }} />
        <select value={cat} onChange={(e) => setCat(e.target.value as any)} title={t("snippets.catHint")}>
          <option value="all">{t("snippets.catAll")} ({SNIPPETS.length + custom.length})</option>
          <option value="mine">★ {t("snippets.customBadge")} ({custom.length})</option>
          {CATS.map((c) => (
            <option key={c.id} value={c.id}>{t(c.key as any)} ({counts.get(c.id) ?? 0})</option>
          ))}
        </select>
        <button onClick={() => setForm({ id: "", title: "", code: "" })}>+ {t("snippets.customNew")}</button>
        <span className="muted" style={{ fontSize: 12 }}>{t("snippets.hint")}</span>
      </div>
      <div className="row wrap" style={{ marginBottom: 8 }}>
        <button className={cat === "all" ? "active" : ""} onClick={() => setCat("all")}>{t("snippets.catAll")}</button>
        {CATS.map((c) => (
          <button key={c.id} className={cat === c.id ? "active" : ""} onClick={() => setCat(cat === c.id ? "all" : c.id)} title={t(c.key as any)}>
            {t(c.key as any)}
          </button>
        ))}
      </div>
      {form && (
        <div className="panel-card">
          <div className="row wrap">
            <label style={{ flex: "1 1 200px", fontSize: 12 }}>{t("snippets.customTitle")}
              <input value={form.title} autoFocus onChange={(e) => setForm({ ...form, title: e.target.value })}
                placeholder={t("snippets.customTitlePh")} dir="auto" style={{ width: "100%", marginTop: 2 }} />
            </label>
          </div>
          <label style={{ display: "block", fontSize: 12, marginTop: 6 }}>{t("snippets.customCode")}
            <textarea value={form.code} onChange={(e) => setForm({ ...form, code: e.target.value })}
              placeholder={t("snippets.customCodePh")} dir="ltr" rows={5}
              style={{ width: "100%", marginTop: 2, fontFamily: "var(--mono)", fontSize: 12 }} />
          </label>
          <div className="row" style={{ marginTop: 8, justifyContent: "flex-end" }}>
            <button onClick={() => setForm(null)}>{t("common.cancel")}</button>
            <button className="primary" disabled={!form.title.trim() || !form.code.trim()} onClick={persistForm}>{t("common.save")}</button>
          </div>
        </div>
      )}
      <details className="panel-card" style={{ marginBottom: 10 }}>
        <summary style={{ cursor: "pointer", fontWeight: 600, fontSize: 13 }}>
          <Puzzle size={13} style={{ verticalAlign: "-2px" }} /> {t("snippets.genericTitle")} ({shownGeneric.length})
          <span className="muted" style={{ fontWeight: 400, marginInlineStart: 8 }}>{t("snippets.genericHint")}</span>
        </summary>
        <div className="row" style={{ marginTop: 8 }}>
          <input value={genericFilter} onChange={(e) => setGenericFilter(e.target.value)}
            placeholder={t("snippets.genericFilterPh")} style={{ flex: 1, minWidth: 140 }} />
        </div>
        {!shownGeneric.length && <PanelEmpty id="snippets" title={t("snippets.empty")} />}
        <div style={{ display: "flex", flexDirection: "column", gap: 4, marginTop: 8, maxHeight: 260, overflow: "auto" }}>
          {shownGeneric.map((g) => {
            const line = `${g.name}    ${g.args.join("    ")}`;
            return (
              <div key={g.name} className="row" style={{ alignItems: "center" }}>
                <code dir="ltr" className="muted" style={{ flex: 1, minWidth: 0, overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap", fontSize: 11.5 }} title={`${line}\n${g.resource}`}>
                  {g.name}
                </code>
                <span className="pill" title={g.resource} style={{ fontSize: 10, maxWidth: 150, overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>
                  {g.resource.split("/").slice(-1)[0]}
                </span>
                <button onClick={() => void copy(line, `generic-${g.name}`)} title={t("snippets.copyHint")}>
                  {copied === `generic-${g.name}` ? t("snippets.copied") : t("snippets.copy")}
                </button>
                <button className="primary" onClick={() => onInsert(line, g.resource)} title={t("snippets.insertHint")}>+ {t("snippets.insert")}</button>
              </div>
            );
          })}
        </div>
      </details>
      {!shown.length && <PanelEmpty id="snippets" title={t("snippets.empty")} />}
      <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(min(180px, 100%), 1fr))", gap: 10, minWidth: 0 }}>
        {shown.map((s) => (
          <div key={s.id} className="panel-card" style={{ minWidth: 0, maxWidth: "100%" }}>
            <div className="row wrap" style={{ alignItems: "center" }}>
              <b dir="auto" style={{ minWidth: 0, overflowWrap: "anywhere" }}>{s.title}</b>
              {s.mine && <span className="pill" style={{ fontSize: 10 }}>{t("snippets.customBadge")}</span>}
              {!s.mine && <span className="pill" style={{ fontSize: 10 }}>{t(CATS.find((c) => c.id === s.cat)?.key as any)}</span>}
              <span style={{ flex: 1 }} />
              <button className="primary" onClick={() => onInsert(s.code, s.source)} title={t("snippets.insertHint")}>+ {t("snippets.insert")}</button>
              <button onClick={() => void copy(s.code, s.id)} title={t("snippets.copyHint")}>
                {copied === s.id ? t("snippets.copied") : t("snippets.copy")}
              </button>
              {s.mine && (
                <>
                  <button onClick={() => {
                    const c = custom.find((x) => `custom-${x.id}` === s.id);
                    if (c) setForm({ id: c.id, title: c.title, code: c.code });
                  }} title={t("snippets.customEditHint")}>✎</button>
                  <button onClick={() => {
                    const c = custom.find((x) => `custom-${x.id}` === s.id);
                    if (!c) return;
                    void confirmNative(t("snippets.customDelete", { n: c.title })).then((ok) => {
                      if (ok) saveCustom(custom.filter((x) => x.id !== c.id));
                    });
                  }} title={t("snippets.customDeleteHint")} style={{ color: "var(--red)" }}>✕</button>
                </>
              )}
            </div>
            {s.desc && <div className="muted" dir="auto" style={{ fontSize: 11, margin: "2px 0 6px" }}>{s.desc}</div>}
            {s.source && (
              <div className="muted" dir="ltr" style={{ fontSize: 10.5, fontFamily: "var(--mono)", marginBottom: 4, overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }} title={s.source}>
                ➕ {importLabel(s.source)}
              </div>
            )}
            <pre className="log" dir="ltr" style={{ maxHeight: 160, fontSize: 11.5, textAlign: "left" }}>{s.code}</pre>
          </div>
        ))}
      </div>
    </div>
  );
}
