

import pandas as pd

from nba_api_fetcher.http import cached_nba_request, get_proxy, get_headers
from nba_api_fetcher.common import print_separator

from nba_api.stats.endpoints import (
    boxscoretraditionalv3
)

pd.set_option('display.max_columns', 100)
pd.set_option('display.width', 175)

game_id = '0022600381'

result, cached = cached_nba_request(
    boxscoretraditionalv3.BoxScoreTraditionalV3,
    game_id=game_id,
    proxy=get_proxy(),
    headers=get_headers(),
    ttl=3600,   # 1 hour
    no_store=False

)

player_stats = result.player_stats.get_data_frame()
print(player_stats)
print_separator()

team_stats = result.team_stats.get_data_frame()
print(team_stats)
print_separator()

team_starter_bench_stats = result.team_starter_bench_stats.get_data_frame()
print(team_starter_bench_stats)
print_separator()

"""
        gameId      teamId  teamCity       teamName teamTricode teamSlug  personId firstName    familyName            nameI           playerSlug position  \
0   0022600381  1610612754   Indiana         Pacers         IND   pacers   1630174     Aaron       Nesmith       A. Nesmith        aaron-nesmith        F   
1   0022600381  1610612754   Indiana         Pacers         IND   pacers   1627783    Pascal        Siakam        P. Siakam        pascal-siakam        F   
2   0022600381  1610612754   Indiana         Pacers         IND   pacers   1627826     Ivica         Zubac         I. Zubac          ivica-zubac        C   
3   0022600381  1610612754   Indiana         Pacers         IND   pacers   1629614    Andrew      Nembhard      A. Nembhard      andrew-nembhard        G   
4   0022600381  1610612754   Indiana         Pacers         IND   pacers   1643552    Braden         Smith         B. Smith         braden-smith        G   
5   0022600381  1610612754   Indiana         Pacers         IND   pacers   1630167       Obi        Toppin        O. Toppin           obi-toppin            
6   0022600381  1610612754   Indiana         Pacers         IND   pacers   1626162     Kelly     Oubre Jr.     K. Oubre Jr.       kelly-oubre-jr            
7   0022600381  1610612754   Indiana         Pacers         IND   pacers    204456      T.J.     McConnell     T. McConnell         tj-mcconnell            
8   0022600381  1610612754   Indiana         Pacers         IND   pacers   1641771     Jalen       Slawson       J. Slawson        jalen-slawson            
9   0022600381  1610612754   Indiana         Pacers         IND   pacers   1630643       Jay          Huff          J. Huff             jay-huff            
10  0022600381  1610612754   Indiana         Pacers         IND   pacers   1641716    Jarace        Walker        J. Walker        jarace-walker            
11  0022600381  1610612754   Indiana         Pacers         IND   pacers   1641738      Kobe         Brown         K. Brown           kobe-brown            
12  0022600381  1610612754   Indiana         Pacers         IND   pacers   1626204     Larry     Nance Jr.     L. Nance Jr.       larry-nance-jr            
13  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1641739   Toumani        Camara        T. Camara       toumani-camara        F   
14  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1643257    Jayson          Kent          J. Kent          jayson-kent        F   
15  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642270   Donovan       Clingan       D. Clingan      donovan-clingan        C   
16  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1630166      Deni        Avdija        D. Avdija          deni-avdija        G   
17  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1629630        Ja        Morant        J. Morant            ja-morant        G   
18  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1630703     Scoot     Henderson     S. Henderson      scoot-henderson            
19  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1629057    Robert  Williams III  R. Williams III  robert-williams-iii            
20  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1631321      Sidy       Cissoko       S. Cissoko         sidy-cissoko            
21  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642959     Chris    Youngblood    C. Youngblood     chris-youngblood            
22  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642382   Branden       Carlson       B. Carlson      branden-carlson            
23  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642905    Hansen          Yang        Y. Hansen          hansen-yang            
24  0022600381  1610612757  Portland  Trail Blazers         POR  blazers    201950      Jrue       Holiday       J. Holiday         jrue-holiday            
25  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1630695     Micah        Potter        M. Potter         micah-potter            
26  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642910      John         Tonje         J. Tonje           john-tonje            

                   comment jerseyNum minutes  fieldGoalsMade  fieldGoalsAttempted  fieldGoalsPercentage  threePointersMade  threePointersAttempted  threePointersPercentage  \
0                                      32:59               7                   11                 0.636                  3                       4                    0.750   
1                                      36:26               7                   16                 0.438                  1                       6                    0.167   
2                                      27:46               7                   12                 0.583                  0                       0                    0.000   
3                                      36:41               2                    8                 0.250                  2                       6                    0.333   
4                                       6:10               0                    0                 0.000                  0                       0                    0.000   
5                                      21:06               3                    9                 0.333                  3                       8                    0.375   
6                                      24:18               4                   11                 0.364                  0                       6                    0.000   
7                                      15:38               3                    6                 0.500                  0                       0                    0.000   
8                                      27:07               3                    6                 0.500                  1                       2                    0.500   
9                                       9:35               0                    3                 0.000                  0                       3                    0.000   
10                                      1:07               0                    0                 0.000                  0                       0                    0.000   
11                                      1:07               1                    2                 0.500                  0                       0                    0.000   
12  DNP - Coach's Decision                                 0                    0                 0.000                  0                       0                    0.000   
13                                     36:59               6                   10                 0.600                  6                      10                    0.600   
14                                     33:55               4                   10                 0.400                  4                      10                    0.400   
15                                     30:03               3                    8                 0.375                  0                       1                    0.000   
16                                     36:06               8                   20                 0.400                  1                       8                    0.125   
17                                     36:19              10                   17                 0.588                  1                       4                    0.250   
18                                     21:58               2                   10                 0.200                  2                       8                    0.250   
19                                     15:19               5                    6                 0.833                  0                       0                    0.000   
20                                     27:22               2                    4                 0.500                  2                       4                    0.500   
21                                      1:59               0                    0                 0.000                  0                       0                    0.000   
22  DNP - Coach's Decision                                 0                    0                 0.000                  0                       0                    0.000   
23    DND - Injury/Illness                                 0                    0                 0.000                  0                       0                    0.000   
24    DND - Injury/Illness                                 0                    0                 0.000                  0                       0                    0.000   
25  DNP - Coach's Decision                                 0                    0                 0.000                  0                       0                    0.000   
26  DNP - Coach's Decision                                 0                    0                 0.000                  0                       0                    0.000   

    freeThrowsMade  freeThrowsAttempted  freeThrowsPercentage  reboundsOffensive  reboundsDefensive  reboundsTotal  assists  steals  blocks  turnovers  foulsPersonal  \
0                5                    6                 0.833                  1                  1              2        1       1       0          1              3   
1                3                    4                 0.750                  0                  1              1        3       0       1          2              3   
2                2                    2                 1.000                  3                  7             10        2       1       0          1              2   
3                4                    4                 1.000                  1                  4              5        9       1       0          2              0   
4                0                    0                 0.000                  0                  1              1        1       0       0          2              0   
5                0                    0                 0.000                  0                  1              1        2       0       0          2              2   
6                1                    4                 0.250                  0                  3              3        0       2       0          1              4   
7                0                    1                 0.000                  0                  1              1        3       2       0          1              0   
8                1                    2                 0.500                  4                  5              9        4       2       1          0              2   
9                0                    0                 0.000                  0                  1              1        1       0       1          0              0   
10               0                    0                 0.000                  0                  0              0        0       0       0          0              0   
11               0                    0                 0.000                  1                  0              1        0       0       0          0              0   
12               0                    0                 0.000                  0                  0              0        0       0       0          0              0   
13               0                    0                 0.000                  0                  6              6        0       0       0          2              2   
14               2                    2                 1.000                  1                  3              4        1       0       0          2              3   
15               3                    4                 0.750                  4                  6             10        3       1       5          2              3   
16               5                    9                 0.556                  2                  8             10        7       0       0          3              3   
17               0                    0                 0.000                  1                  4              5       13       2       0          5              4   
18               0                    0                 0.000                  0                  1              1        4       2       0          2              4   
19               0                    0                 0.000                  4                  3              7        1       1       1          2              2   
20               2                    2                 1.000                  1                  3              4        0       0       0          0              2   
21               0                    0                 0.000                  0                  0              0        0       0       0          0              0   
22               0                    0                 0.000                  0                  0              0        0       0       0          0              0   
23               0                    0                 0.000                  0                  0              0        0       0       0          0              0   
24               0                    0                 0.000                  0                  0              0        0       0       0          0              0   
25               0                    0                 0.000                  0                  0              0        0       0       0          0              0   
26               0                    0                 0.000                  0                  0              0        0       0       0          0              0   

    points  plusMinusPoints  homeTeamId  awayTeamId  
0       22            -15.0  1610612754  1610612757  
1       18             -2.0  1610612754  1610612757  
2       16             -5.0  1610612754  1610612757  
3       10             -3.0  1610612754  1610612757  
4        0             -4.0  1610612754  1610612757  
5        9            -12.0  1610612754  1610612757  
6        9             -2.0  1610612754  1610612757  
7        6             -8.0  1610612754  1610612757  
8        8              5.0  1610612754  1610612757  
9        0              0.0  1610612754  1610612757  
10       0              3.0  1610612754  1610612757  
11       2              3.0  1610612754  1610612757  
12       0              0.0  1610612754  1610612757  
13      18              7.0  1610612754  1610612757  
14      14             -1.0  1610612754  1610612757  
15       9             13.0  1610612754  1610612757  
16      22              9.0  1610612754  1610612757  
17      21              6.0  1610612754  1610612757  
18       6             -3.0  1610612754  1610612757  
19      10              2.0  1610612754  1610612757  
20       8              4.0  1610612754  1610612757  
21       0              3.0  1610612754  1610612757  
22       0              0.0  1610612754  1610612757  
23       0              0.0  1610612754  1610612757  
24       0              0.0  1610612754  1610612757  
25       0              0.0  1610612754  1610612757  
26       0              0.0  1610612754  1610612757  
****************************************************************************************************

       gameId      teamId  teamCity       teamName teamTricode teamSlug minutes  fieldGoalsMade  fieldGoalsAttempted  fieldGoalsPercentage  threePointersMade  \
0  0022600381  1610612754   Indiana         Pacers         IND   pacers  240:00              37                   84                 0.440                 10   
1  0022600381  1610612757  Portland  Trail Blazers         POR  blazers  240:00              40                   85                 0.471                 16   

   threePointersAttempted  threePointersPercentage  freeThrowsMade  freeThrowsAttempted  freeThrowsPercentage  reboundsOffensive  reboundsDefensive  reboundsTotal  assists  \
0                      35                    0.286              16                   23                 0.696                 10                 25             35       26   
1                      45                    0.356              12                   17                 0.706                 13                 34             47       29   

   steals  blocks  turnovers  foulsPersonal  points  plusMinusPoints  homeTeamId  awayTeamId  
0       9       3         12             16     100             -8.0  1610612754  1610612757  
1       6       6         18             23     108              8.0  1610612754  1610612757  
****************************************************************************************************

       gameId      teamId  teamCity       teamName teamTricode teamSlug minutes  fieldGoalsMade  fieldGoalsAttempted  fieldGoalsPercentage  threePointersMade  \
0  0022600381  1610612754   Indiana         Pacers         IND   pacers  140:02              23                   47                 0.489                  6   
1  0022600381  1610612754   Indiana         Pacers         IND   pacers  140:02              14                   37                 0.378                  4   
2  0022600381  1610612757  Portland  Trail Blazers         POR  blazers  173:22              31                   65                 0.477                 12   
3  0022600381  1610612757  Portland  Trail Blazers         POR  blazers  173:22               9                   20                 0.450                  4   

   threePointersAttempted  threePointersPercentage  freeThrowsMade  freeThrowsAttempted  freeThrowsPercentage  reboundsOffensive  reboundsDefensive  reboundsTotal  assists  \
0                      16                    0.375              14                   16                 0.875                  5                 14             19       16   
1                      19                    0.211               2                    7                 0.286                  5                 11             16       10   
2                      33                    0.364              10                   15                 0.667                  8                 27             35       24   
3                      12                    0.333               2                    2                 1.000                  5                  7             12        5   

   steals  blocks  turnovers  foulsPersonal  points startersBench  homeTeamId  awayTeamId  
0       3       1          8              8      66      Starters  1610612754  1610612757  
1       6       2          4              8      34         Bench  1610612754  1610612757  
2       3       5         14             15      84      Starters  1610612754  1610612757  
3       3       1          4              8      24         Bench  1610612754  1610612757  
****************************************************************************************************

"""