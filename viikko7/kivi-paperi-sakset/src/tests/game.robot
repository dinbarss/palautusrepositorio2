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

Player One Needs Three Wins And A Two Win Lead
    Start Player Vs Player Game
    FOR    ${round}    IN RANGE    2
        Player One Wins Round
    END
    Game Should Continue
    Players Tie
    Game Should Continue
    Player Two Wins Round
    Game Should Continue
    Player One Wins Round
    Game Should End With Winner    Pelaaja 1

Three To Two Is Not Enough To End The Game
    Start Player Vs Player Game
    FOR    ${round}    IN RANGE    2
        Player One Wins Round
    END
    FOR    ${round}    IN RANGE    2
        Player Two Wins Round
    END
    Player One Wins Round
    Game Should Continue
    Player One Wins Round
    Game Should End With Winner    Pelaaja 1

Five To Four Is Not Enough To End The Game
    Start Player Vs Player Game
    FOR    ${round}    IN RANGE    2
        Player One Wins Round
    END
    FOR    ${round}    IN RANGE    2
        Player Two Wins Round
    END
    Player One Wins Round
    Player Two Wins Round
    Player One Wins Round
    Player Two Wins Round
    Player One Wins Round
    Game Should Continue
    Player One Wins Round
    Game Should End With Winner    Pelaaja 1

Player Two Can Win With Three Wins And A Two Win Lead
    Start Player Vs Player Game
    Player One Wins Round
    FOR    ${round}    IN RANGE    3
        Player Two Wins Round
    END
    Game Should End With Winner    Pelaaja 2

*** Keywords ***
Start Player Vs Player Game
    &{mode}=    Create Dictionary    pelimuoto=a
    POST On Session    game    /uusi-peli    data=${mode}

Player One Wins Round
    Play Player Vs Player Round    k    s

Player Two Wins Round
    Play Player Vs Player Round    k    p

Players Tie
    Play Player Vs Player Round    k    k

Play Player Vs Player Round
    [Arguments]    ${first_move}    ${second_move}
    &{moves}=    Create Dictionary    ekan_siirto=${first_move}    tokan_siirto=${second_move}
    POST On Session    game    /siirto    data=${moves}

Game Should Continue
    ${response}=    GET On Session    game    /
    Should Contain    ${response.text}    move-form
    Should Not Contain    ${response.text}    game-over-note

Game Should End With Winner
    [Arguments]    ${winner}
    ${response}=    GET On Session    game    /
    Should Contain    ${response.text}    ${winner} voitti pelin!
    Should Contain    ${response.text}    game-over-note
    Should Not Contain    ${response.text}    move-form
