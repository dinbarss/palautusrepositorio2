*** Settings ***
Library    Process
Library    RequestsLibrary

*** Variables ***
${BASE_URL}    http://127.0.0.1:5002
${PROJECT_SRC}    ${CURDIR}/..

*** Keywords ***
Start Game Server
    Start Process    uv    run    flask    --app    web_app    run    --no-reload    --port    5002
    ...    cwd=${PROJECT_SRC}    alias=game-server

Stop Game Server
    Terminate Process    game-server

Create Fresh Client
    Create Session    game    ${BASE_URL}
    Wait Until Keyword Succeeds    15s    500ms    Home Page Should Be Available

Home Page Should Be Available
    ${response}=    GET On Session    game    /
    Should Be Equal As Integers    ${response.status_code}    200
