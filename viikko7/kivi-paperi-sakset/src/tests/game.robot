*** Settings ***
Resource    resource.robot
Suite Setup    Start Game Server
Suite Teardown    Stop Game Server
Test Setup    Create Fresh Client
Test Teardown    Delete All Sessions

*** Test Cases ***
Home Page Shows All Game Modes
    ${response}=    GET On Session    game    /
    Should Contain    ${response.text}    Kivi, paperi, sakset
    Should Contain    ${response.text}    Pelaaja vastaan pelaaja
    Should Contain    ${response.text}    Pelaaja vastaan tietokone
    Should Contain    ${response.text}    Pelaaja vastaan parannettu tietokone

Player Vs Player Round Updates Score
    &{mode}=    Create Dictionary    pelimuoto=a
    POST On Session    game    /uusi-peli    data=${mode}
    &{moves}=    Create Dictionary    ekan_siirto=k    tokan_siirto=s
    ${response}=    POST On Session    game    /siirto    data=${moves}
    Should Contain    ${response.text}    Pelaaja 1 voitti kierroksen
    Should Match Regexp    ${response.text}    (?s)<div class="score">\\s*<span>Pelaaja 1</span>\\s*<strong>1</strong>\\s*</div>

Basic AI Round Updates Score
    &{mode}=    Create Dictionary    pelimuoto=b
    POST On Session    game    /uusi-peli    data=${mode}
    &{move}=    Create Dictionary    ekan_siirto=k
    ${response}=    POST On Session    game    /siirto    data=${move}
    Should Contain    ${response.text}    Tietokone voitti kierroksen
    Should Match Regexp    ${response.text}    (?s)<div class="score">\\s*<span>Tietokone</span>\\s*<strong>1</strong>\\s*</div>

Improved AI Keeps Score Across Rounds
    &{mode}=    Create Dictionary    pelimuoto=c
    POST On Session    game    /uusi-peli    data=${mode}
    &{first_move}=    Create Dictionary    ekan_siirto=k
    POST On Session    game    /siirto    data=${first_move}
    &{second_move}=    Create Dictionary    ekan_siirto=p
    ${response}=    POST On Session    game    /siirto    data=${second_move}
    Should Contain    ${response.text}    Pelaaja 1 voitti kierroksen
    Should Match Regexp    ${response.text}    (?s)<div class="score">\\s*<span>Pelaaja 1</span>\\s*<strong>1</strong>\\s*</div>
    Should Match Regexp    ${response.text}    (?s)<div class="score draws">\\s*<span>Tasapelit</span>\\s*<strong>1</strong>\\s*</div>
