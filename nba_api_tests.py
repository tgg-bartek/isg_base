


"""

       gameId         gameCode  gameStatus gameStatusText  period gameClock           gameTimeUTC                gameEt  regulationPeriods seriesGameNumber gameLabel  \
0  0022500309  20251201/ATLDET           3          Final       4            2025-12-02T00:00:00Z  2025-12-01T19:00:00Z                  4
1  0022500310  20251201/CLEIND           3          Final       4            2025-12-02T00:00:00Z  2025-12-01T19:00:00Z                  4
2  0022500311  20251201/MILWAS           3          Final       4            2025-12-02T00:00:00Z  2025-12-01T19:00:00Z                  4
3  0022500312  20251201/CHABKN           3          Final       4            2025-12-02T00:30:00Z  2025-12-01T19:30:00Z                  4
4  0022500313  20251201/LACMIA           3          Final       4            2025-12-02T00:30:00Z  2025-12-01T19:30:00Z                  4
5  0022500314  20251201/CHIORL           3          Final       4            2025-12-02T00:30:00Z  2025-12-01T19:30:00Z                  4
6  0022500315  20251201/DALDEN           3          Final       4            2025-12-02T02:00:00Z  2025-12-01T21:00:00Z                  4
7  0022500316  20251201/HOUUTA           3          Final       4            2025-12-02T02:00:00Z  2025-12-01T21:00:00Z                  4
8  0022500317  20251201/PHXLAL           3          Final       4            2025-12-02T03:00:00Z  2025-12-01T22:00:00Z                  4

  gameSubLabel seriesText  ifNecessary seriesConference poRoundDesc gameSubtype  isNeutral
0                                False                                               False
1                                False                                               False
2                                False                                               False
3                                False                                               False
4                                False                                               False
5                                False                                               False
6                                False                                               False
7                                False                                               False
8                                False                                               False
"""

# scores_df = scoreboard.line_score.get_data_frame()
# print(scores_df)

"""
        gameId      teamId     teamCity   teamName teamTricode   teamSlug  wins  losses  score  seed inBonus  timeoutsRemaining
0   0022500309  1610612765      Detroit    Pistons         DET    pistons    17       4     99     0    None                  0
1   0022500309  1610612737      Atlanta      Hawks         ATL      hawks    13       9     98     0    None                  0
2   0022500310  1610612754      Indiana     Pacers         IND     pacers     4      17    119     0    None                  0
3   0022500310  1610612739    Cleveland  Cavaliers         CLE  cavaliers    13       9    135     0    None                  0
4   0022500311  1610612764   Washington    Wizards         WAS    wizards     3      16    129     0    None                  1
5   0022500311  1610612749    Milwaukee      Bucks         MIL      bucks     9      13    126     0    None                  0
6   0022500312  1610612751     Brooklyn       Nets         BKN       nets     4      16    116     0    None                  1
7   0022500312  1610612766    Charlotte    Hornets         CHA    hornets     6      15    103     0    None                  1
8   0022500313  1610612748        Miami       Heat         MIA       heat    14       7    140     0    None                  1
9   0022500313  1610612746           LA   Clippers         LAC   clippers     5      16    123     0    None                  0
10  0022500314  1610612753      Orlando      Magic         ORL      magic    13       8    125     0    None                  0
11  0022500314  1610612741      Chicago      Bulls         CHI      bulls     9      11    120     0    None                  0
12  0022500315  1610612743       Denver    Nuggets         DEN    nuggets    14       6    121     0    None                  0
13  0022500315  1610612742       Dallas  Mavericks         DAL  mavericks     7      15    131     0    None                  0
14  0022500316  1610612762         Utah       Jazz         UTA       jazz     7      13    133     0    None                  0
15  0022500316  1610612745      Houston    Rockets         HOU    rockets    13       5    125     0    None                  0
16  0022500317  1610612747  Los Angeles     Lakers         LAL     lakers    15       5    108     0    None                  0
17  0022500317  1610612756      Phoenix       Suns         PHX       suns    13       9    125     0    None                  1
"""
#
#
# ##### SCORES BY QUARTER
# from nba_api.stats.endpoints import boxscoresummaryv3
#
#
# summary = boxscoresummaryv3.BoxScoreSummaryV3(
#     game_id=game_id
# )
#
# line_score_df = summary.line_score.get_data_frame()
# print(line_score_df)
#
# """
#        gameId      teamId  teamCity       teamName teamTricode teamSlug  teamWins  teamLosses  period1Score  period2Score  period3Score  period4Score  score
# 0  0022600381  1610612754   Indiana         Pacers         IND   pacers        11          16            16            31            25            28    100
# 1  0022600381  1610612757  Portland  Trail Blazers         POR  blazers        16          11            27            35            21            25    108
# """
#
#
# ##### TRADITIONAL BOXSCORE
# from nba_api.stats.endpoints import boxscoretraditionalv3
#
# boxscore = boxscoretraditionalv3.BoxScoreTraditionalV3(
#     game_id=game_id
# )
# player_stats = boxscore.player_stats.get_data_frame()
# print(player_stats)
#
# """
#         gameId      teamId  teamCity       teamName teamTricode teamSlug  personId firstName    familyName            nameI           playerSlug position  \
# 0   0022600381  1610612754   Indiana         Pacers         IND   pacers   1630174     Aaron       Nesmith       A. Nesmith        aaron-nesmith        F
# 1   0022600381  1610612754   Indiana         Pacers         IND   pacers   1627783    Pascal        Siakam        P. Siakam        pascal-siakam        F
# 2   0022600381  1610612754   Indiana         Pacers         IND   pacers   1627826     Ivica         Zubac         I. Zubac          ivica-zubac        C
# 3   0022600381  1610612754   Indiana         Pacers         IND   pacers   1629614    Andrew      Nembhard      A. Nembhard      andrew-nembhard        G
# 4   0022600381  1610612754   Indiana         Pacers         IND   pacers   1643552    Braden         Smith         B. Smith         braden-smith        G
# 5   0022600381  1610612754   Indiana         Pacers         IND   pacers   1630167       Obi        Toppin        O. Toppin           obi-toppin
# 6   0022600381  1610612754   Indiana         Pacers         IND   pacers   1626162     Kelly     Oubre Jr.     K. Oubre Jr.       kelly-oubre-jr
# 7   0022600381  1610612754   Indiana         Pacers         IND   pacers    204456      T.J.     McConnell     T. McConnell         tj-mcconnell
# 8   0022600381  1610612754   Indiana         Pacers         IND   pacers   1641771     Jalen       Slawson       J. Slawson        jalen-slawson
# 9   0022600381  1610612754   Indiana         Pacers         IND   pacers   1630643       Jay          Huff          J. Huff             jay-huff
# 10  0022600381  1610612754   Indiana         Pacers         IND   pacers   1641716    Jarace        Walker        J. Walker        jarace-walker
# 11  0022600381  1610612754   Indiana         Pacers         IND   pacers   1641738      Kobe         Brown         K. Brown           kobe-brown
# 12  0022600381  1610612754   Indiana         Pacers         IND   pacers   1626204     Larry     Nance Jr.     L. Nance Jr.       larry-nance-jr
# 13  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1641739   Toumani        Camara        T. Camara       toumani-camara        F
# 14  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1643257    Jayson          Kent          J. Kent          jayson-kent        F
# 15  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642270   Donovan       Clingan       D. Clingan      donovan-clingan        C
# 16  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1630166      Deni        Avdija        D. Avdija          deni-avdija        G
# 17  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1629630        Ja        Morant        J. Morant            ja-morant        G
# 18  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1630703     Scoot     Henderson     S. Henderson      scoot-henderson
# 19  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1629057    Robert  Williams III  R. Williams III  robert-williams-iii
# 20  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1631321      Sidy       Cissoko       S. Cissoko         sidy-cissoko
# 21  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642959     Chris    Youngblood    C. Youngblood     chris-youngblood
# 22  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642382   Branden       Carlson       B. Carlson      branden-carlson
# 23  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642905    Hansen          Yang        Y. Hansen          hansen-yang
# 24  0022600381  1610612757  Portland  Trail Blazers         POR  blazers    201950      Jrue       Holiday       J. Holiday         jrue-holiday
# 25  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1630695     Micah        Potter        M. Potter         micah-potter
# 26  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642910      John         Tonje         J. Tonje           john-tonje
#
#                    comment jerseyNum minutes  fieldGoalsMade  fieldGoalsAttempted  fieldGoalsPercentage  threePointersMade  threePointersAttempted  threePointersPercentage  \
# 0                                      32:59               7                   11                 0.636                  3                       4                    0.750
# 1                                      36:26               7                   16                 0.438                  1                       6                    0.167
# 2                                      27:46               7                   12                 0.583                  0                       0                    0.000
# 3                                      36:41               2                    8                 0.250                  2                       6                    0.333
# 4                                       6:10               0                    0                 0.000                  0                       0                    0.000
# 5                                      21:06               3                    9                 0.333                  3                       8                    0.375
# 6                                      24:18               4                   11                 0.364                  0                       6                    0.000
# 7                                      15:38               3                    6                 0.500                  0                       0                    0.000
# 8                                      27:07               3                    6                 0.500                  1                       2                    0.500
# 9                                       9:35               0                    3                 0.000                  0                       3                    0.000
# 10                                      1:07               0                    0                 0.000                  0                       0                    0.000
# 11                                      1:07               1                    2                 0.500                  0                       0                    0.000
# 12  DNP - Coach's Decision                                 0                    0                 0.000                  0                       0                    0.000
# 13                                     36:59               6                   10                 0.600                  6                      10                    0.600
# 14                                     33:55               4                   10                 0.400                  4                      10                    0.400
# 15                                     30:03               3                    7                 0.429                  0                       1                    0.000
# 16                                     36:06               8                   20                 0.400                  1                       8                    0.125
# 17                                     36:19              10                   17                 0.588                  1                       4                    0.250
# 18                                     21:58               2                   10                 0.200                  2                       8                    0.250
# 19                                     15:19               5                    6                 0.833                  0                       0                    0.000
# 20                                     27:22               2                    4                 0.500                  2                       4                    0.500
# 21                                      1:59               0                    0                 0.000                  0                       0                    0.000
# 22  DNP - Coach's Decision                                 0                    0                 0.000                  0                       0                    0.000
# 23    DND - Injury/Illness                                 0                    0                 0.000                  0                       0                    0.000
# 24    DND - Injury/Illness                                 0                    0                 0.000                  0                       0                    0.000
# 25  DNP - Coach's Decision                                 0                    0                 0.000                  0                       0                    0.000
# 26  DNP - Coach's Decision                                 0                    0                 0.000                  0                       0                    0.000
#
#     freeThrowsMade  freeThrowsAttempted  freeThrowsPercentage  reboundsOffensive  reboundsDefensive  reboundsTotal  assists  steals  blocks  turnovers  foulsPersonal  \
# 0                5                    6                 0.833                  1                  1              2        1       1       0          1              3
# 1                3                    4                 0.750                  0                  1              1        3       0       1          2              3
# 2                2                    2                 1.000                  3                  7             10        2       1       0          1              2
# 3                4                    4                 1.000                  1                  4              5        9       1       0          2              0
# 4                0                    0                 0.000                  0                  1              1        1       0       0          2              0
# 5                0                    0                 0.000                  0                  1              1        2       0       0          2              2
# 6                1                    4                 0.250                  0                  3              3        0       2       0          1              4
# 7                0                    1                 0.000                  0                  1              1        3       2       0          1              0
# 8                1                    2                 0.500                  4                  5              9        4       2       1          0              2
# 9                0                    0                 0.000                  0                  1              1        1       0       1          0              0
# 10               0                    0                 0.000                  0                  0              0        0       0       0          0              0
# 11               0                    0                 0.000                  1                  0              1        0       0       0          0              0
# 12               0                    0                 0.000                  0                  0              0        0       0       0          0              0
# 13               0                    0                 0.000                  0                  6              6        0       0       0          2              2
# 14               2                    2                 1.000                  1                  3              4        1       0       0          2              3
# 15               3                    4                 0.750                  3                  6              9        3       1       5          2              3
# 16               5                    9                 0.556                  2                  8             10        7       0       0          3              3
# 17               0                    0                 0.000                  1                  4              5       13       2       0          5              4
# 18               0                    0                 0.000                  0                  1              1        4       2       0          2              4
# 19               0                    0                 0.000                  4                  3              7        1       1       1          2              2
# 20               2                    2                 1.000                  1                  3              4        0       0       0          0              2
# 21               0                    0                 0.000                  0                  0              0        0       0       0          0              0
# 22               0                    0                 0.000                  0                  0              0        0       0       0          0              0
# 23               0                    0                 0.000                  0                  0              0        0       0       0          0              0
# 24               0                    0                 0.000                  0                  0              0        0       0       0          0              0
# 25               0                    0                 0.000                  0                  0              0        0       0       0          0              0
# 26               0                    0                 0.000                  0                  0              0        0       0       0          0              0
#
#     points  plusMinusPoints  homeTeamId  awayTeamId
# 0       22            -15.0  1610612754  1610612757
# 1       18             -2.0  1610612754  1610612757
# 2       16             -5.0  1610612754  1610612757
# 3       10             -3.0  1610612754  1610612757
# 4        0             -4.0  1610612754  1610612757
# 5        9            -12.0  1610612754  1610612757
# 6        9             -2.0  1610612754  1610612757
# 7        6             -8.0  1610612754  1610612757
# 8        8              5.0  1610612754  1610612757
# 9        0              0.0  1610612754  1610612757
# 10       0              3.0  1610612754  1610612757
# 11       2              3.0  1610612754  1610612757
# 12       0              0.0  1610612754  1610612757
# 13      18              7.0  1610612754  1610612757
# 14      14             -1.0  1610612754  1610612757
# 15       9             13.0  1610612754  1610612757
# 16      22              9.0  1610612754  1610612757
# 17      21              6.0  1610612754  1610612757
# 18       6             -3.0  1610612754  1610612757
# 19      10              2.0  1610612754  1610612757
# 20       8              4.0  1610612754  1610612757
# 21       0              3.0  1610612754  1610612757
# 22       0              0.0  1610612754  1610612757
# 23       0              0.0  1610612754  1610612757
# 24       0              0.0  1610612754  1610612757
# 25       0              0.0  1610612754  1610612757
# 26       0              0.0  1610612754  1610612757
# """
#
# team_stats = boxscore.team_stats.get_data_frame()
# print(team_stats)
#
# """
#        gameId      teamId  teamCity       teamName teamTricode teamSlug minutes  fieldGoalsMade  fieldGoalsAttempted  fieldGoalsPercentage  threePointersMade  \
# 0  0022600381  1610612754   Indiana         Pacers         IND   pacers  240:00              37                   84                 0.440                 10
# 1  0022600381  1610612757  Portland  Trail Blazers         POR  blazers  240:00              40                   84                 0.476                 16
#
#    threePointersAttempted  threePointersPercentage  freeThrowsMade  freeThrowsAttempted  freeThrowsPercentage  reboundsOffensive  reboundsDefensive  reboundsTotal  assists  \
# 0                      35                    0.286              16                   23                 0.696                 10                 25             35       26
# 1                      45                    0.356              12                   17                 0.706                 12                 34             46       29
#
#    steals  blocks  turnovers  foulsPersonal  points  plusMinusPoints  homeTeamId  awayTeamId
# 0       9       3         12             16     100             -8.0  1610612754  1610612757
# 1       6       6         18             23     108              8.0  1610612754  1610612757
# """
#
# ##### INACTIVE PLAYERS
# from nba_api.stats.endpoints import boxscoresummaryv3
#
# boxscore_summary = boxscoresummaryv3.BoxScoreSummaryV3(
#     game_id=game_id
# )
#
# inactive_players = boxscore_summary.inactive_players.get_data_frame()
# print(inactive_players)
#
# """
#        gameId      teamId  personId firstName  familyName jerseyNum
# 0  0022600381  1610612754   1630169    Tyrese  Haliburton      0
# 1  0022600381  1610612754   1631245   Quenton     Jackson      29
# 2  0022600381  1610612754   1641767       Ben    Sheppard      26
# 3  0022600381  1610612754   1642277    Johnny      Furphy      12
# 4  0022600381  1610612757   1630249       Vit      Krejci      27
# 5  0022600381  1610612757   1631101   Shaedon      Sharpe      17
# 6  0022600381  1610612757    203081    Damian     Lillard      0
# """
#
#
# ##### MISC BOXSCORE
# from nba_api.stats.endpoints import boxscoremiscv3
#
# boxscore = boxscoremiscv3.BoxScoreMiscV3(
#     game_id=game_id
# )
#
# player_stats = boxscore.player_stats.get_data_frame()
# print(player_stats)
#
# """
#         gameId      teamId  teamCity       teamName teamTricode teamSlug  personId firstName    familyName            nameI           playerSlug position  \
# 0   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1641739   Toumani        Camara        T. Camara       toumani-camara        F
# 1   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1643257    Jayson          Kent          J. Kent          jayson-kent        F
# 2   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642270   Donovan       Clingan       D. Clingan      donovan-clingan        C
# 3   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1630166      Deni        Avdija        D. Avdija          deni-avdija        G
# 4   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1629630        Ja        Morant        J. Morant            ja-morant        G
# 5   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1630703     Scoot     Henderson     S. Henderson      scoot-henderson
# 6   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1629057    Robert  Williams III  R. Williams III  robert-williams-iii
# 7   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1631321      Sidy       Cissoko       S. Cissoko         sidy-cissoko
# 8   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642959     Chris    Youngblood    C. Youngblood     chris-youngblood
# 9   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642382   Branden       Carlson       B. Carlson      branden-carlson
#
#
#                    comment jerseyNum minutes  pointsOffTurnovers  pointsSecondChance  pointsFastBreak  pointsPaint  oppPointsOffTurnovers  oppPointsSecondChance  \
# 0                                 33   36:59                   0                   3                3            0                     19                     12
# 1                                 29   33:55                   0                   0                0            0                     19                     12
# 2                                 23   30:03                   0                   4                0            6                      7                     10
# 3                                  8   36:06                   6                   0                7           14                     15                      9
# 4                                  1   36:19                   4                   5                0           18                     22                     12
# 5                                 00   21:58                   0                   3                0            0                     15                      7
# 6                                 35   15:19                   2                   4                0           10                     20                      2
# 7                                 91   27:22                   0                   0                0            0                     23                      6
# 8                                 11    1:59                   0                   0                0            0                      0                      0
# 9   DNP - Coach's Decision        10                           0                   0                0            0                      0                      0
# 10    DND - Injury/Illness        16                           0                   0                0            0                      0                      0
# 11    DND - Injury/Illness         5                           0                   0                0            0                      0                      0
# 12  DNP - Coach's Decision         9                           0                   0                0            0                      0                      0
# 13  DNP - Coach's Decision         2                           0                   0                0            0                      0                      0
# 14                                23   32:59                   6                   6                3            2                     10                     14
# 15                                43   36:26                   3                   0                2           12                     10                     15
# 16                                40   27:46                   4                   0                0           14                      8                     10
# 17                                 2   36:41                   3                   2                0            0                     10                     17
# 18                                 3    6:10                   0                   0                0            0                      4                      2
# 19                                 1   21:06                   3                   0                0            0                      4                      9
# 20                                10   24:18                   4                   0                2            4                      4                      9
# 21                                 9   15:38                   2                   0                0            6                      2                      7
# 22                                18   27:07                   3                   4                1            4                      6                      8
# 23                                32    9:35                   0                   0                0            0                      2                      4
# 24                                 5    1:07                   0                   0                0            0                      0                      0
# 25                                24    1:07                   0                   2                0            2                      0                      0
# 26  DNP - Coach's Decision        22                           0                   0                0            0                      0                      0
#
#     oppPointsFastBreak  oppPointsPaint  blocks  blocksAgainst  foulsPersonal  foulsDrawn  homeTeamId  awayTeamId
# 0                    8              34       0              0              2           0  1610612754  1610612757
# 1                    4              34       0              0              3           3  1610612754  1610612757
# 2                    2              24       5              0              3           2  1610612754  1610612757
# 3                    1              26       0              1              3           7  1610612754  1610612757
# 4                    8              34       0              1              4           0  1610612754  1610612757
# 5                    6              22       0              0              4           2  1610612754  1610612757
# 6                    5              16       1              1              2           0  1610612754  1610612757
# 7                    6              30       0              0              2           2  1610612754  1610612757
# 8                    0               0       0              0              0           0  1610612754  1610612757
# 9                    0               0       0              0              0           0  1610612754  1610612757
# 10                   0               0       0              0              0           0  1610612754  1610612757
# 11                   0               0       0              0              0           0  1610612754  1610612757
# 12                   0               0       0              0              0           0  1610612754  1610612757
# 13                   0               0       0              0              0           0  1610612754  1610612757
# 14                  10              36       0              1              3           6  1610612754  1610612757
# 15                  10              32       1              0              3           3  1610612754  1610612757
# 16                  10              28       0              2              2           2  1610612754  1610612757
# 17                  10              36       0              0              0           3  1610612754  1610612757
# 18                   2              12       0              0              0           0  1610612754  1610612757
# 19                   0              28       0              0              2           2  1610612754  1610612757
# 20                   1              24       0              1              4           3  1610612754  1610612757
# 21                   0              18       0              1              0           2  1610612754  1610612757
# 22                   7              18       1              1              2           2  1610612754  1610612757
# 23                   0               8       1              0              0           0  1610612754  1610612757
# 24                   0               0       0              0              0           0  1610612754  1610612757
# 25                   0               0       0              0              0           0  1610612754  1610612757
# 26                   0               0       0              0              0           0  1610612754  1610612757
# """
#
# team_stats = boxscore.team_stats.get_data_frame()
# print(team_stats)
#
# """
#        gameId      teamId  teamCity       teamName teamTricode teamSlug minutes  pointsOffTurnovers  pointsSecondChance  pointsFastBreak  pointsPaint  oppPointsOffTurnovers  \
# 0  0022600381  1610612754   Indiana         Pacers         IND   pacers  240:00                  28                  14                8           44                     12
# 1  0022600381  1610612757  Portland  Trail Blazers         POR  blazers  240:00                  12                  19               10           48                     28
#
#    oppPointsSecondChance  oppPointsFastBreak  oppPointsPaint  blocks  blocksAgainst  foulsPersonal  foulsDrawn  homeTeamId  awayTeamId
# 0                     19                  10              48       3              6             16          23  1610612754  1610612757
# 1                     14                   8              44       6              3             23          16  1610612754  1610612757
# """
#
# ##### PLAY by PLAY
# from nba_api.stats.endpoints import playbyplayv3
#
#
# pbp = playbyplayv3.PlayByPlayV3(
#     game_id=game_id
# )
#
# # Play-by-play DataFrame
# pbp_df = pbp.play_by_play.get_data_frame()
#
# print(pbp_df[:20])
#
# """
#         gameId  actionNumber        clock  period      teamId teamTricode    personId playerName  playerNameI  xLegacy  yLegacy  shotDistance shotResult  isFieldGoal  \
# 0   0022600381             2  PT12M00.00S       1           0                       0                                0        0             0                       0
# 1   0022600381             4  PT12M00.00S       1  1610612754         IND     1627826      Zubac     I. Zubac        0        0             0                       0
# 2   0022600381             7  PT11M42.00S       1  1610612757         POR     1641739     Camara    T. Camara       87      241            26     Missed            1
# 3   0022600381             8  PT11M39.00S       1  1610612754         IND     1627826      Zubac     I. Zubac        0        0             0                       0
# 4   0022600381             9  PT11M37.00S       1  1610612754         IND     1643552      Smith     B. Smith        0        0             0                       0
# 5   0022600381             9  PT11M37.00S       1  1610612757         POR     1642270    Clingan   D. Clingan        0        0             0                       0
# 6   0022600381            11  PT11M30.00S       1  1610612757         POR     1643257       Kent      J. Kent     -174      214            28     Missed            1
# 7   0022600381            12  PT11M29.00S       1           0              1610612757                                0        0             0                       0
# 8   0022600381            15  PT11M18.00S       1  1610612757         POR     1629630     Morant    J. Morant       32      113            12       Made            1
# 9   0022600381            16  PT11M02.00S       1  1610612754         IND     1630174    Nesmith   A. Nesmith      149       65            16       Made            1
# 10  0022600381            18  PT10M47.00S       1  1610612757         POR     1642270    Clingan   D. Clingan       11       19             2       Made            1
# 11  0022600381            21  PT10M27.00S       1  1610612754         IND     1629614   Nembhard  A. Nembhard     -232      180            29     Missed            1
# 12  0022600381            22  PT10M23.00S       1  1610612757         POR     1630166     Avdija    D. Avdija        0        0             0                       0
# 13  0022600381            23  PT10M14.00S       1  1610612757         POR     1642270    Clingan   D. Clingan        4       14             1       Made            1
# 14  0022600381            25  PT10M13.00S       1           0              1610612754                                0        0             0                       0
# 15  0022600381            26  PT09M55.00S       1  1610612754         IND     1627783     Siakam    P. Siakam      -63       29             7       Made            1
# 16  0022600381            27  PT09M42.00S       1  1610612757         POR     1643257       Kent      J. Kent        0        0             0                       0
# 17  0022600381            29  PT09M42.00S       1  1610612757         POR     1643257       Kent      J. Kent        0        0             0                       0
# 18  0022600381            30  PT09M24.00S       1  1610612754         IND     1627783     Siakam    P. Siakam     -116       18            12     Missed            1
# 19  0022600381            31  PT09M20.00S       1  1610612757         POR     1642270    Clingan   D. Clingan        0        0             0                       0
#
#    scoreHome scoreAway  pointsTotal location                                        description   actionType                   subType  videoAvailable  shotValue  actionId
# 0          0         0            0                           Start of 1st Period (7:11 PM EST)       period                     start               0          0         1
# 1                                 0        h           Jump Ball Zubac vs. Clingan: Tip to Kent    Jump Ball                                         0          0         2
# 2                                 0        v                      MISS Camara 26' 3PT Jump Shot  Missed Shot                 Jump Shot               0          3         3
# 3                                 0        h                        Zubac REBOUND (Off:0 Def:1)      Rebound                   Unknown               0          0         4
# 4                                 0        h                    Smith Bad Pass Turnover (P1.T1)     Turnover                  Bad Pass               0          0         5
# 5                                 0        v                              Clingan STEAL (1 STL)                                                      0          0         6
# 6                                 0        v                        MISS Kent 28' 3PT Jump Shot  Missed Shot                 Jump Shot               0          3         7
# 7                                 0        v                              Trail Blazers Rebound      Rebound                   Unknown               0          0         8
# 8          0         2            2        v                 Morant 12' Fadeaway Jumper (2 PTS)    Made Shot        Fadeaway Jump Shot               1          2         9
# 9          2         2            4        h  Nesmith 16' Pullup Jump Shot (2 PTS) (Smith 1 ...    Made Shot          Pullup Jump shot               0          2        10
# 10         2         4            6        v  Clingan 2' Cutting Layup Shot (2 PTS) (Morant ...    Made Shot        Cutting Layup Shot               1          2        11
# 11                                0        h                    MISS Nembhard 29' 3PT Jump Shot  Missed Shot                 Jump Shot               0          3        12
# 12                                0        v                       Avdija REBOUND (Off:0 Def:1)      Rebound                   Unknown               0          0        13
# 13         2         6            8        v  Clingan 1' Alley Oop Layup (4 PTS) (Avdija 1 AST)    Made Shot      Alley Oop Layup shot               1          2        14
# 14                                0        h           PACERS Timeout: Regular (Full 1 Short 0)      Timeout                   Regular               0          0        15
# 15         4         6           10        h             Siakam 7' Turnaround Jump Shot (2 PTS)    Made Shot      Turnaround Jump Shot               1          2        16
# 16                                0        v                      Kent OFF.Foul (P1) (B.Nansel)         Foul                 Offensive               0          0        17
# 17                                0        v               Kent Offensive Foul Turnover (P1.T1)     Turnover   Offensive Foul Turnover               0          0        18
# 18                                0        h           MISS Siakam 12' Turnaround Fadeaway Shot  Missed Shot  Turnaround Fadeaway shot               0          2        19
# 19                                0        v                      Clingan REBOUND (Off:0 Def:1)      Rebound                   Unknown               0          0        20
# """
#
#
# #### TEAM ROSTERS
# from nba_api.stats.endpoints import commonteamroster
#
# team_id = 1610612741  # Chicago Bulls
# season = '2025-26'
#
# roster = commonteamroster.CommonTeamRoster(
#     team_id=team_id,
#     season=season,
#     timeout=60
# )
#
# roster_df = roster.common_team_roster.get_data_frame()
# coaches_df = roster.coaches.get_data_frame()
# print(roster_df)
#
# """
#         TeamID SEASON LeagueID              PLAYER    NICKNAME         PLAYER_SLUG NUM POSITION HEIGHT WEIGHT    BIRTH_DATE   AGE EXP                       SCHOOL  \
# 0   1610612741   2025       00       Collin Sexton      Collin       collin-sexton   2        G    6-3    190  JAN 04, 1999  27.0   7                      Alabama
# 1   1610612741   2025       00         Josh Giddey        Josh         josh-giddey   3        G    6-7    214  OCT 10, 2002  23.0   4           NBA Global Academy
# 2   1610612741   2025       00         Mac McClung         Mac         mac-mcclung   5        G    6-2    185  JAN 06, 1999  27.0   3                   Texas Tech
# 3   1610612741   2025       00      Rob Dillingham         Rob      rob-dillingham   7        G    6-2    175  JAN 04, 2005  21.0   1                     Kentucky
# 4   1610612741   2025       00       Yuki Kawamura        Yuki       yuki-kawamura   8        G    5-7    159  MAY 02, 2001  25.0   1  Yokohama B-Corsairs (Japan)
# 5   1610612741   2025       00      Leonard Miller     Leonard      leonard-miller  11        F   6-10    220  NOV 26, 2003  22.0   2          NBA G League Ignite
# 6   1610612741   2025       00        Zach Collins        Zach        zach-collins  12      F-C    6-9    240  NOV 19, 1997  28.0   8                      Gonzaga
# 7   1610612741   2025       00       Nick Richards        Nick       nick-richards  13        C   6-11    245  NOV 29, 1997  28.0   5                     Kentucky
# 8   1610612741   2025       00       Matas Buzelis       Matas       matas-buzelis  14        F    6-8    196  OCT 13, 2004  21.0   1          NBA G League Ignite
# 9   1610612741   2025       00    Mouhamadou Gueye  Mouhamadou    mouhamadou-gueye  16        F    6-9    210  JUL 06, 1998  27.0   1                   Pittsburgh
# 10  1610612741   2025       00     Anfernee Simons    Anfernee     anfernee-simons  22        G    6-3    200  JUN 08, 1999  27.0   7            Edgewater HS (FL)
# 11  1610612741   2025       00        Noa Essengue         Noa        noa-essengue  24        F    6-8    194  DEC 18, 2006  19.0   R                          NaN
# 12  1610612741   2025       00         Jalen Smith       Jalen         jalen-smith  25      F-C    6-8    244  MAR 16, 2000  26.0   5                     Maryland
# 13  1610612741   2025       00  Guerschon Yabusele   Guerschon  guerschon-yabusele  28        F    6-7    265  DEC 17, 1995  30.0   3                Rouen, France
# 14  1610612741   2025       00           Tre Jones         Tre           tre-jones  30        G    6-1    190  JAN 08, 2000  26.0   5                         Duke
# 15  1610612741   2025       00         Isaac Okoro       Isaac         isaac-okoro  35      F-G    6-4    225  JAN 26, 2001  25.0   5                       Auburn
# 16  1610612741   2025       00    Patrick Williams     Patrick    patrick-williams  44        F    6-6    235  AUG 26, 2001  24.0   5                Florida State
# 17  1610612741   2025       00     Lachlan Olbrich     Lachlan     lachlan-olbrich  47        C    6-8    236  DEC 30, 2003  22.0   R                    Illawarra
#
#     PLAYER_ID                              HOW_ACQUIRED
# 0     1629012               Traded from CHA on 02/04/26
# 1     1630581               Traded from OKC on 06/21/24
# 2     1630644                        Signed on 02/05/26
# 3     1642265               Traded from MIN on 02/05/26
# 4     1642530                        Signed on 07/19/25
# 5     1631159               Traded from MIN on 02/05/26
# 6     1628380               Traded from SAS on 02/03/25
# 7     1630208               Traded from PHX on 02/05/26
# 8     1641824                    #11 Pick in 2024 Draft
# 9     1631338                        Signed on 09/08/25
# 10    1629014                                       NaN
# 11    1642855                    #12 Pick in 2025 Draft
# 12    1630188                        Signed on 07/08/24
# 13    1627824               Traded from NYK on 02/05/26
# 14    1630200               Traded from SAS on 02/03/25
# 15    1630171               Traded from CLE on 07/06/25
# 16    1630172                     #4 Pick in 2020 Draft
# 17    1642950  Draft Rights Traded from LAL on 06/30/25
# """
#
#
# ##### FIXTURES
# from nba_api.stats.endpoints import scheduleleaguev2
#
# season = '2026-27'
#
# schedule = scheduleleaguev2.ScheduleLeagueV2(
#     season=season,
#     league_id='00'
# )
#
# fixtures_df = schedule.season_games.get_data_frame()
# print(fixtures_df[:3])
#
# """
# leagueId seasonYear             gameDate      gameId         gameCode  gameStatus gameStatusText  gameSequence           gameDateEst           gameTimeEst  \
# 0       00    2026-27  10/03/2026 00:00:00  0012600009  20261003/MIATOR           3          Final             1  2026-10-03T00:00:00Z  1900-01-01T19:00:00Z
# 1       00    2026-27  10/04/2026 00:00:00  0012600066  20261004/GSWLAC           3          Final             1  2026-10-04T00:00:00Z  1900-01-01T19:00:00Z
# 2       00    2026-27  10/04/2026 00:00:00  0012600067  20261004/UTADEN           3          Final             2  2026-10-04T00:00:00Z  1900-01-01T19:00:00Z
#
#         gameDateTimeEst           gameDateUTC           gameTimeUTC       gameDateTimeUTC          awayTeamTime          homeTeamTime  day  monthNum  weekNumber weekName  \
# 0  2026-10-03T19:00:00Z  2026-10-03T04:00:00Z  1900-01-01T23:00:00Z  2026-10-03T23:00:00Z  2026-10-03T19:00:00Z  2026-10-03T19:00:00Z  Sat        10           0
# 1  2026-10-04T19:00:00Z  2026-10-04T04:00:00Z  1900-01-01T23:00:00Z  2026-10-04T23:00:00Z  2026-10-04T16:00:00Z  2026-10-04T16:00:00Z  Sun        10           0
# 2  2026-10-04T19:00:00Z  2026-10-04T04:00:00Z  1900-01-01T23:00:00Z  2026-10-04T23:00:00Z  2026-10-04T17:00:00Z  2026-10-04T17:00:00Z  Sun        10           0
#
#   ifNecessary seriesGameNumber  gameLabel     gameSubLabel seriesText            arenaName arenaState    arenaCity postponedStatus branchLink gameSubtype  isNeutral  \
# 0       false                   Preseason  NBA Canada Game                Videotron Centre         QC  Quebec City               N                             False
# 1       false                   Preseason                              Stan Sheriff Center         HI     Honolulu               N                             False
# 2       false                   Preseason                                 CU Events Center         CO      Boulder               N                             False
#
#    homeTeam_teamId homeTeam_teamName homeTeam_teamCity homeTeam_teamTricode homeTeam_teamSlug  homeTeam_wins  homeTeam_losses  homeTeam_score  homeTeam_seed  \
# 0       1610612761           Raptors           Toronto                  TOR           raptors              0                1             105              0
# 1       1610612746          Clippers                LA                  LAC          clippers              1                0             104              0
# 2       1610612743           Nuggets            Denver                  DEN           nuggets              0                1              97              0
#
#    awayTeam_teamId awayTeam_teamName awayTeam_teamCity awayTeam_teamTricode awayTeam_teamSlug  awayTeam_wins  awayTeam_losses  awayTeam_score  awayTeam_seed  ...  \
# 0       1610612748              Heat             Miami                  MIA              heat              1                0             129              0  ...
# 1       1610612744          Warriors      Golden State                  GSW          warriors              0                1             101              0  ...
# 2       1610612762              Jazz              Utah                  UTA              jazz              1                0             109              0  ...
#
#    homeRadioBroadcasters_broadcasterDescription homeRadioBroadcasters_tapeDelayComments homeRadioBroadcasters_broadcasterVideoLink  homeRadioBroadcasters_broadcasterTeamId  \
# 0                                           NaN                                     NaN                                        NaN                                      NaN
# 1                                                                                                                                                              1.610613e+09
# 2                                           NaN                                     NaN                                        NaN                                      NaN
#
#   homeRadioBroadcasters_broadcasterRanking homeRadioBroadcasters_localizationRegion homeOttBroadcasters_broadcasterScope  homeOttBroadcasters_broadcasterMedia  \
# 0                                     None                                      NaN                                  NaN                                   NaN
# 1                                     None                                                                           NaN                                   NaN
# 2                                     None                                      NaN                                  NaN                                   NaN
#
#    homeOttBroadcasters_broadcasterId homeOttBroadcasters_broadcasterDisplay homeOttBroadcasters_broadcasterAbbreviation  homeOttBroadcasters_broadcasterDescription  \
# 0                                NaN                                    NaN                                         NaN                                         NaN
# 1                                NaN                                    NaN                                         NaN                                         NaN
# 2                                NaN                                    NaN                                         NaN                                         NaN
#
#   homeOttBroadcasters_tapeDelayComments homeOttBroadcasters_broadcasterVideoLink homeOttBroadcasters_broadcasterTeamId  homeOttBroadcasters_broadcasterRanking  \
# 0                                   NaN                                      NaN                                   NaN                                    None
# 1                                   NaN                                      NaN                                   NaN                                    None
# 2                                   NaN                                      NaN                                   NaN                                    None
#
#    homeOttBroadcasters_localizationRegion awayTvBroadcasters_broadcasterScope awayTvBroadcasters_broadcasterMedia  awayTvBroadcasters_broadcasterId  \
# 0                                     NaN                                away                                  tv                         1001835.0
# 1                                     NaN                                 NaN                                 NaN                               NaN
# 2                                     NaN                                away                                  tv                             122.0
#
#   awayTvBroadcasters_broadcasterDisplay awayTvBroadcasters_broadcasterAbbreviation awayTvBroadcasters_broadcasterDescription  awayTvBroadcasters_tapeDelayComments  \
# 0       WPLG Local 10/Local10+ Platinum                              WPLG/Local10+
# 1                                   NaN                                        NaN                                       NaN                                   NaN
# 2                                  KJZZ                                       KJZZ
#
#              awayTvBroadcasters_broadcasterVideoLink awayTvBroadcasters_broadcasterTeamId  awayTvBroadcasters_broadcasterRanking awayTvBroadcasters_localizationRegion  \
# 0  https://local10plusplatinum.maz.tv/open?deepli...                         1.610613e+09                                   None
# 1                                                NaN                                  NaN                                   None                                   NaN
# 2                                                                            1.610613e+09                                   None
#
#   awayRadioBroadcasters_broadcasterScope awayRadioBroadcasters_broadcasterMedia awayRadioBroadcasters_broadcasterId awayRadioBroadcasters_broadcasterDisplay  \
# 0                                   away                                  radio                           1001857.0                                 560 WQAM
# 1                                   away                                  radio                              1597.0                            95.7 The Game
# 2                                   away                                  radio                           1001848.0                    KSL 97.5 FM / S: KTUB
#
#    awayRadioBroadcasters_broadcasterAbbreviation  awayRadioBroadcasters_broadcasterDescription awayRadioBroadcasters_tapeDelayComments  \
# 0                                       560 WQAM
# 1                                        KGMZ-FM
# 2                                    KSL-FM/KTUB
#
#   awayRadioBroadcasters_broadcasterVideoLink awayRadioBroadcasters_broadcasterTeamId  awayRadioBroadcasters_broadcasterRanking awayRadioBroadcasters_localizationRegion  \
# 0                                                                       1.610613e+09                                      None
# 1                                                                       1.610613e+09                                      None
# 2                                                                       1.610613e+09                                      None
#
#   awayOttBroadcasters_broadcasterScope awayOttBroadcasters_broadcasterMedia awayOttBroadcasters_broadcasterId awayOttBroadcasters_broadcasterDisplay  \
# 0                                  NaN                                  NaN                               NaN                                    NaN
# 1                                  NaN                                  NaN                               NaN                                    NaN
# 2                                 away                                  ott                         1001035.0                                  Jazz+
#
#    awayOttBroadcasters_broadcasterAbbreviation  awayOttBroadcasters_broadcasterDescription awayOttBroadcasters_tapeDelayComments awayOttBroadcasters_broadcasterVideoLink  \
# 0                                          NaN                                         NaN                                   NaN                                      NaN
# 1                                          NaN                                         NaN                                   NaN                                      NaN
# 2                                      DTC-UTA
#
#   awayOttBroadcasters_broadcasterTeamId  awayOttBroadcasters_broadcasterRanking awayOttBroadcasters_localizationRegion
# 0                                   NaN                                    None                                    NaN
# 1                                   NaN                                    None                                    NaN
# 2                          1.610613e+09                                    None
# """
#
