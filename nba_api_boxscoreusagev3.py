


import pandas as pd

from nba_api_fetcher.http import cached_nba_request, get_proxy, get_headers
from nba_api_fetcher.common import print_separator

from nba_api.stats.endpoints import (
    boxscoreusagev3
)

pd.set_option('display.max_columns', 100)
pd.set_option('display.width', 175)


game_id = '0022600381'

result, cached = cached_nba_request(
    boxscoreusagev3.BoxScoreUsageV3,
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

                   comment jerseyNum minutes  usagePercentage  percentageFieldGoalsMade  percentageFieldGoalsAttempted  percentageThreePointersMade  \
0                                      36:59            0.135                     0.176                          0.145                        0.500   
1                                      33:55            0.157                     0.148                          0.172                        0.364   
2                                      30:03            0.167                     0.107                          0.140                        0.000   
3                                      36:06            0.292                     0.276                          0.294                        0.077   
4                                      36:19            0.250                     0.303                          0.254                        0.091   
5                                      21:58            0.226                     0.133                          0.263                        0.222   
6                                      15:19            0.200                     0.417                          0.250                        0.000   
7                                      27:22            0.078                     0.095                          0.098                        0.250   
8                                       1:59            0.000                     0.000                          0.000                        0.000   
9   DNP - Coach's Decision                              0.000                     0.000                          0.000                        0.000   
10    DND - Injury/Illness                              0.000                     0.000                          0.000                        0.000   
11    DND - Injury/Illness                              0.000                     0.000                          0.000                        0.000   
12  DNP - Coach's Decision                              0.000                     0.000                          0.000                        0.000   
13  DNP - Coach's Decision                              0.000                     0.000                          0.000                        0.000   
14                                     32:59            0.187                     0.280                          0.193                        0.500   
15                                     36:26            0.244                     0.250                          0.246                        0.100   
16                                     27:46            0.219                     0.292                          0.235                        0.000   
17                                     36:41            0.143                     0.067                          0.118                        0.200   
18                                      6:10            0.143                     0.000                          0.000                        0.000   
19                                     21:06            0.234                     0.176                          0.250                        0.750   
20                                     24:18            0.245                     0.235                          0.268                        0.000   
21                                     15:38            0.200                     0.273                          0.240                        0.000   
22                                     27:07            0.111                     0.136                          0.125                        0.125   
23                                      9:35            0.143                     0.000                          0.214                        0.000   
24                                      1:07            0.000                     0.000                          0.000                        0.000   
25                                      1:07            0.667                     1.000                          1.000                        0.000   
26  DNP - Coach's Decision                              0.000                     0.000                          0.000                        0.000   

    percentageThreePointersAttempted  percentageFreeThrowsMade  percentageFreeThrowsAttempted  percentageReboundsOffensive  percentageReboundsDefensive  \
0                              0.286                     0.000                          0.000                        0.000                        0.261   
1                              0.313                     0.200                          0.133                        0.111                        0.125   
2                              0.033                     0.375                          0.364                        0.500                        0.316   
3                              0.211                     0.417                          0.529                        0.167                        0.333   
4                              0.121                     0.000                          0.000                        0.111                        0.190   
5                              0.320                     0.000                          0.000                        0.000                        0.056   
6                              0.000                     0.000                          0.000                        0.800                        0.231   
7                              0.211                     0.286                          0.182                        0.167                        0.120   
8                              0.000                     0.000                          0.000                        0.000                        0.000   
9                              0.000                     0.000                          0.000                        0.000                        0.000   
10                             0.000                     0.000                          0.000                        0.000                        0.000   
11                             0.000                     0.000                          0.000                        0.000                        0.000   
12                             0.000                     0.000                          0.000                        0.000                        0.000   
13                             0.000                     0.000                          0.000                        0.000                        0.000   
14                             0.182                     0.385                          0.353                        0.143                        0.059   
15                             0.200                     0.250                          0.235                        0.000                        0.050   
16                             0.000                     0.286                          0.182                        0.429                        0.412   
17                             0.200                     0.364                          0.286                        0.111                        0.200   
18                             0.000                     0.000                          0.000                        0.000                        0.333   
19                             0.444                     0.000                          0.000                        0.000                        0.143   
20                             0.286                     0.167                          0.364                        0.000                        0.273   
21                             0.000                     0.000                          0.125                        0.000                        0.167   
22                             0.091                     0.091                          0.133                        0.500                        0.294   
23                             0.375                     0.000                          0.000                        0.000                        0.200   
24                             0.000                     0.000                          0.000                        0.000                        0.000   
25                             0.000                     0.000                          0.000                        1.000                        0.000   
26                             0.000                     0.000                          0.000                        0.000                        0.000   

    percentageReboundsTotal  percentageAssists  percentageTurnovers  percentageSteals  percentageBlocks  percentageBlocksAllowed  percentagePersonalFouls  \
0                     0.188              0.000                0.133             0.000             0.000                    0.000                    0.111   
1                     0.121              0.053                0.182             0.000             0.000                    0.000                    0.200   
2                     0.370              0.143                0.286             0.333             1.000                    0.000                    0.273   
3                     0.278              0.318                0.250             0.000             0.000                    0.333                    0.167   
4                     0.167              0.565                0.357             0.400             0.000                    1.000                    0.222   
5                     0.042              0.308                0.182             0.500             0.000                    0.000                    0.333   
6                     0.389              0.125                0.182             0.333             1.000                    1.000                    0.250   
7                     0.129              0.000                0.000             0.000             0.000                    0.000                    0.143   
8                     0.000              0.000                0.000             0.000             0.000                    0.000                    0.000   
9                     0.000              0.000                0.000             0.000             0.000                    0.000                    0.000   
10                    0.000              0.000                0.000             0.000             0.000                    0.000                    0.000   
11                    0.000              0.000                0.000             0.000             0.000                    0.000                    0.000   
12                    0.000              0.000                0.000             0.000             0.000                    0.000                    0.000   
13                    0.000              0.000                0.000             0.000             0.000                    0.000                    0.000   
14                    0.083              0.056                0.125             0.250             0.000                    0.250                    0.231   
15                    0.034              0.136                0.286             0.000             0.333                    0.000                    0.231   
16                    0.417              0.125                0.143             0.250             0.000                    0.400                    0.333   
17                    0.172              0.391                0.250             0.333             0.000                    0.000                    0.000   
18                    0.200              0.500                1.000             0.000             0.000                    0.000                    0.000   
19                    0.111              0.182                0.286             0.000             0.000                    0.000                    0.222   
20                    0.231              0.000                0.167             0.333             0.000                    0.500                    0.400   
21                    0.143              0.429                0.200             0.333             0.000                    0.500                    0.000   
22                    0.360              0.286                0.000             0.333             0.333                    0.333                    0.250   
23                    0.167              0.333                0.000             0.000             1.000                    0.000                    0.000   
24                    0.000              0.000                0.000             0.000             0.000                    0.000                    0.000   
25                    0.500              0.000                0.000             0.000             0.000                    0.000                    0.000   
26                    0.000              0.000                0.000             0.000             0.000                    0.000                    0.000   

    percentagePersonalFoulsDrawn  percentagePoints  homeTeamId  awayTeamId  
0                          0.000             0.212  1610612754  1610612757  
1                          0.250             0.187  1610612754  1610612757  
2                          0.200             0.117  1610612754  1610612757  
3                          0.500             0.265  1610612754  1610612757  
4                          0.000             0.250  1610612754  1610612757  
5                          0.286             0.140  1610612754  1610612757  
6                          0.000             0.323  1610612754  1610612757  
7                          0.200             0.140  1610612754  1610612757  
8                          0.000             0.000  1610612754  1610612757  
9                          0.000             0.000  1610612754  1610612757  
10                         0.000             0.000  1610612754  1610612757  
11                         0.000             0.000  1610612754  1610612757  
12                         0.000             0.000  1610612754  1610612757  
13                         0.000             0.000  1610612754  1610612757  
14                         0.353             0.319  1610612754  1610612757  
15                         0.188             0.231  1610612754  1610612757  
16                         0.154             0.267  1610612754  1610612757  
17                         0.200             0.123  1610612754  1610612757  
18                         0.000             0.000  1610612754  1610612757  
19                         0.167             0.196  1610612754  1610612757  
20                         0.250             0.200  1610612754  1610612757  
21                         0.250             0.214  1610612754  1610612757  
22                         0.143             0.127  1610612754  1610612757  
23                         0.000             0.000  1610612754  1610612757  
24                         0.000             0.000  1610612754  1610612757  
25                         0.000             0.667  1610612754  1610612757  
26                         0.000             0.000  1610612754  1610612757  
****************************************************************************************************

       gameId      teamId  teamCity       teamName teamTricode teamSlug minutes  usagePercentage  percentageFieldGoalsMade  percentageFieldGoalsAttempted  \
0  0022600381  1610612754   Indiana         Pacers         IND   pacers  240:00              1.0                       1.0                            1.0   
1  0022600381  1610612757  Portland  Trail Blazers         POR  blazers  240:00              1.0                       1.0                            1.0   

   percentageThreePointersMade  percentageThreePointersAttempted  percentageFreeThrowsMade  percentageFreeThrowsAttempted  percentageReboundsOffensive  \
0                          1.0                               1.0                       1.0                            1.0                          1.0   
1                          1.0                               1.0                       1.0                            1.0                          1.0   

   percentageReboundsDefensive  percentageReboundsTotal  percentageAssists  percentageTurnovers  percentageSteals  percentageBlocks  percentageBlocksAllowed  \
0                          1.0                      1.0                1.0                  1.0               1.0               1.0                      1.0   
1                          1.0                      1.0                1.0                  1.0               1.0               1.0                      1.0   

   percentagePersonalFouls  percentagePersonalFoulsDrawn  percentagePoints  homeTeamId  awayTeamId  
0                      1.0                           1.0               1.0  1610612754  1610612757  
1                      1.0                           1.0               1.0  1610612754  1610612757  
****************************************************************************************************

"""