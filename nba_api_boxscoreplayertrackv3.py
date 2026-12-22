


import pandas as pd

from nba_api_fetcher.http import cached_nba_request, get_proxy, get_headers
from nba_api_fetcher.common import print_separator

from nba_api.stats.endpoints import (
    boxscoreplayertrackv3
)

pd.set_option('display.max_columns', 100)
pd.set_option('display.width', 175)


game_id = '0022600381'

result, cached = cached_nba_request(
    boxscoreplayertrackv3.BoxScorePlayerTrackV3,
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


"""
        gameId      teamId  teamCity       teamName teamTricode teamSlug  personId firstName    familyName            nameI           playerSlug position  \
0   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1641739   Toumani        Camara        T. Camara       toumani-camara        F   
1   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1643257    Jayson          Kent          J. Kent          jayson-kent        F   
2   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642270   Donovan       Clingan       D. Clingan      donovan-clingan        C   
3   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1630166      Deni        Avdija        D. Avdija          deni-avdija        G   
4   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1629630        Ja        Morant        J. Morant            ja-morant        G   
5   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1630703     Scoot     Henderson     S. Henderson      scoot-henderson            
6   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1629057    Robert  Williams III  R. Williams III  robert-williams-iii            
7   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1631321      Sidy       Cissoko       S. Cissoko         sidy-cissoko            
8   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642959     Chris    Youngblood    C. Youngblood     chris-youngblood            
9   0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642382   Branden       Carlson       B. Carlson      branden-carlson            
10  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642905    Hansen          Yang        Y. Hansen          hansen-yang            
11  0022600381  1610612757  Portland  Trail Blazers         POR  blazers    201950      Jrue       Holiday       J. Holiday         jrue-holiday            
12  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1630695     Micah        Potter        M. Potter         micah-potter            
13  0022600381  1610612757  Portland  Trail Blazers         POR  blazers   1642910      John         Tonje         J. Tonje           john-tonje            
14  0022600381  1610612754   Indiana         Pacers         IND   pacers   1630174     Aaron       Nesmith       A. Nesmith        aaron-nesmith        F   
15  0022600381  1610612754   Indiana         Pacers         IND   pacers   1627783    Pascal        Siakam        P. Siakam        pascal-siakam        F   
16  0022600381  1610612754   Indiana         Pacers         IND   pacers   1627826     Ivica         Zubac         I. Zubac          ivica-zubac        C   
17  0022600381  1610612754   Indiana         Pacers         IND   pacers   1629614    Andrew      Nembhard      A. Nembhard      andrew-nembhard        G   
18  0022600381  1610612754   Indiana         Pacers         IND   pacers   1643552    Braden         Smith         B. Smith         braden-smith        G   
19  0022600381  1610612754   Indiana         Pacers         IND   pacers   1630167       Obi        Toppin        O. Toppin           obi-toppin            
20  0022600381  1610612754   Indiana         Pacers         IND   pacers   1626162     Kelly     Oubre Jr.     K. Oubre Jr.       kelly-oubre-jr            
21  0022600381  1610612754   Indiana         Pacers         IND   pacers    204456      T.J.     McConnell     T. McConnell         tj-mcconnell            
22  0022600381  1610612754   Indiana         Pacers         IND   pacers   1641771     Jalen       Slawson       J. Slawson        jalen-slawson            
23  0022600381  1610612754   Indiana         Pacers         IND   pacers   1630643       Jay          Huff          J. Huff             jay-huff            
24  0022600381  1610612754   Indiana         Pacers         IND   pacers   1641716    Jarace        Walker        J. Walker        jarace-walker            
25  0022600381  1610612754   Indiana         Pacers         IND   pacers   1641738      Kobe         Brown         K. Brown           kobe-brown            
26  0022600381  1610612754   Indiana         Pacers         IND   pacers   1626204     Larry     Nance Jr.     L. Nance Jr.       larry-nance-jr            

                   comment jerseyNum minutes  speed  distance  reboundChancesOffensive  reboundChancesDefensive  reboundChancesTotal  touches  secondaryAssists  \
0                                 33   36:59   4.59      2.79                        3                       10                   13       55                 0   
1                                 29   33:55   4.53      2.54                        2                        6                    8       31                 0   
2                                 23   30:03   4.12      2.05                        5                        9                   14       47                 0   
3                                  8   36:06   4.19      2.49                        4                       13                   17       93                 2   
4                                  1   36:19   4.29      2.57                        3                        5                    8       81                 1   
5                                 00   21:58   4.61      1.67                        1                        4                    5       40                 0   
6                                 35   15:19   4.76      1.20                        5                        5                   10       19                 0   
7                                 91   27:22   4.26      1.92                        1                        5                    6       17                 1   
8                                 11    1:59   4.87      0.16                        0                        0                    0        1                 0   
9   DNP - Coach's Decision        10    0:00   0.00      0.00                        0                        0                    0        0                 0   
10    DND - Injury/Illness        16    0:00   0.00      0.00                        0                        0                    0        0                 0   
11    DND - Injury/Illness         5    0:00   0.00      0.00                        0                        0                    0        0                 0   
12  DNP - Coach's Decision         9    0:00   0.00      0.00                        0                        0                    0        0                 0   
13  DNP - Coach's Decision         2    0:00   0.00      0.00                        0                        0                    0        0                 0   
14                                23   32:59   4.52      2.48                        2                        4                    6       53                 0   
15                                43   36:26   4.42      2.66                        1                        3                    4       50                 1   
16                                40   27:46   4.09      1.88                        8                       10                   18       54                 0   
17                                 2   36:41   4.33      2.62                        1                       10                   11       94                 2   
18                                 3    6:10   5.29      0.52                        0                        2                    2       14                 0   
19                                 1   21:06   4.51      1.58                        1                        4                    5       38                 0   
20                                10   24:18   4.32      1.72                        0                        6                    6       27                 0   
21                                 9   15:38   4.63      1.19                        0                        2                    2       43                 1   
22                                18   27:07   4.55      2.04                        7                        7                   14       26                 0   
23                                32    9:35   4.46      0.69                        2                        4                    6       11                 0   
24                                 5    1:07   2.62      0.04                        0                        0                    0        0                 0   
25                                24    1:07   3.93      0.06                        1                        0                    1        2                 0   
26  DNP - Coach's Decision        22    0:00   0.00      0.00                        0                        0                    0        0                 0   

    freeThrowAssists  passes  assists  contestedFieldGoalsMade  contestedFieldGoalsAttempted  contestedFieldGoalPercentage  uncontestedFieldGoalsMade  \
0                  0      46        0                        0                             0                         0.000                          5   
1                  0      20        1                        1                             1                         1.000                          3   
2                  0      37        3                        2                             5                         0.400                          1   
3                  0      70        7                        5                             9                         0.556                          3   
4                  0      60       13                        6                             7                         0.857                          4   
5                  1      32        4                        0                             1                         0.000                          2   
6                  0      14        1                        4                             5                         0.800                          1   
7                  0      17        0                        0                             0                         0.000                          2   
8                  0       1        0                        0                             0                         0.000                          0   
9                  0       0        0                        0                             0                         0.000                          0   
10                 0       0        0                        0                             0                         0.000                          0   
11                 0       0        0                        0                             0                         0.000                          0   
12                 0       0        0                        0                             0                         0.000                          0   
13                 0       0        0                        0                             0                         0.000                          0   
14                 0      37        1                        3                             4                         0.750                          4   
15                 1      39        3                        5                             6                         0.833                          2   
16                 0      40        2                        5                             8                         0.625                          2   
17                 2      87        9                        0                             0                         0.000                          2   
18                 0      11        1                        0                             0                         0.000                          0   
19                 0      33        2                        0                             1                         0.000                          3   
20                 0      19        0                        3                             4                         0.750                          1   
21                 0      38        3                        2                             3                         0.667                          1   
22                 0      21        4                        2                             3                         0.667                          1   
23                 0       8        1                        0                             0                         0.000                          0   
24                 0       0        0                        0                             0                         0.000                          0   
25                 0       0        0                        1                             1                         1.000                          0   
26                 0       0        0                        0                             0                         0.000                          0   

    uncontestedFieldGoalsAttempted  uncontestedFieldGoalsPercentage  fieldGoalPercentage  defendedAtRimFieldGoalsMade  defendedAtRimFieldGoalsAttempted  \
0                                9                            0.556                0.600                            1                                 1   
1                                9                            0.333                0.400                            0                                 0   
2                                2                            0.500                0.429                            2                                 5   
3                               11                            0.273                0.400                            1                                 1   
4                               10                            0.400                0.588                            2                                 2   
5                                9                            0.222                0.200                            0                                 0   
6                                1                            1.000                0.833                            0                                 0   
7                                4                            0.500                0.500                            0                                 1   
8                                0                            0.000                0.000                            0                                 0   
9                                0                            0.000                0.000                            0                                 0   
10                               0                            0.000                0.000                            0                                 0   
11                               0                            0.000                0.000                            0                                 0   
12                               0                            0.000                0.000                            0                                 0   
13                               0                            0.000                0.000                            0                                 0   
14                               7                            0.571                0.636                            2                                 2   
15                              10                            0.200                0.438                            1                                 3   
16                               4                            0.500                0.583                            2                                 2   
17                               7                            0.286                0.250                            0                                 1   
18                               0                            0.000                0.000                            1                                 1   
19                               8                            0.375                0.333                            1                                 1   
20                               7                            0.143                0.364                            3                                 4   
21                               3                            0.333                0.500                            0                                 0   
22                               2                            0.500                0.500                            1                                 3   
23                               3                            0.000                0.000                            2                                 3   
24                               0                            0.000                0.000                            0                                 0   
25                               1                            0.000                0.500                            0                                 0   
26                               0                            0.000                0.000                            0                                 0   

    defendedAtRimFieldGoalPercentage  homeTeamId  awayTeamId  
0                              1.000  1610612754  1610612757  
1                              0.000  1610612754  1610612757  
2                              0.400  1610612754  1610612757  
3                              1.000  1610612754  1610612757  
4                              1.000  1610612754  1610612757  
5                              0.000  1610612754  1610612757  
6                              0.000  1610612754  1610612757  
7                              0.000  1610612754  1610612757  
8                              0.000  1610612754  1610612757  
9                              0.000  1610612754  1610612757  
10                             0.000  1610612754  1610612757  
11                             0.000  1610612754  1610612757  
12                             0.000  1610612754  1610612757  
13                             0.000  1610612754  1610612757  
14                             1.000  1610612754  1610612757  
15                             0.333  1610612754  1610612757  
16                             1.000  1610612754  1610612757  
17                             0.000  1610612754  1610612757  
18                             1.000  1610612754  1610612757  
19                             1.000  1610612754  1610612757  
20                             0.750  1610612754  1610612757  
21                             0.000  1610612754  1610612757  
22                             0.333  1610612754  1610612757  
23                             0.667  1610612754  1610612757  
24                             0.000  1610612754  1610612757  
25                             0.000  1610612754  1610612757  
26                             0.000  1610612754  1610612757  
****************************************************************************************************

       gameId      teamId  teamCity       teamName teamTricode teamSlug minutes speed  distance  reboundChancesOffensive  reboundChancesDefensive  reboundChancesTotal  \
0  0022600381  1610612754   Indiana         Pacers         IND   pacers  240:00  None     17.49                       23                       52                   75   
1  0022600381  1610612757  Portland  Trail Blazers         POR  blazers  240:00  None     17.39                       24                       57                   81   

   touches  secondaryAssists  freeThrowAssists  passes  assists  contestedFieldGoalsMade  contestedFieldGoalsAttempted  contestedFieldGoalPercentage  \
0      412                 4                 3     333       26                       21                            30                         0.700   
1      384                 4                 1     297       29                       18                            28                         0.643   

   uncontestedFieldGoalsMade  uncontestedFieldGoalsAttempted  uncontestedFieldGoalsPercentage  fieldGoalPercentage  defendedAtRimFieldGoalsMade  \
0                         16                              52                            0.308                0.440                           13   
1                         21                              55                            0.382                0.476                            6   

   defendedAtRimFieldGoalsAttempted  defendedAtRimFieldGoalPercentage  homeTeamId  awayTeamId  
0                                20                              0.65  1610612754  1610612757  
1                                10                              0.60  1610612754  1610612757  
****************************************************************************************************

"""