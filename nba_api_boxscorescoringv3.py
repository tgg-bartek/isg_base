


import pandas as pd

from nba_api_fetcher.http import cached_nba_request, get_proxy, get_headers
from nba_api_fetcher.common import print_separator

from nba_api.stats.endpoints import (
    boxscorescoringv3
)

pd.set_option('display.max_columns', 100)
pd.set_option('display.width', 175)


game_id = '0022600381'

result, cached = cached_nba_request(
    boxscorescoringv3.BoxScoreScoringV3,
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

                   comment jerseyNum minutes  percentageFieldGoalsAttempted2pt  percentageFieldGoalsAttempted3pt  percentagePoints2pt  percentagePointsMidrange2pt  \
0                                      36:59                             0.000                             1.000                0.000                        0.000   
1                                      33:55                             0.000                             1.000                0.000                        0.000   
2                                      30:03                             0.875                             0.125                0.667                        0.000   
3                                      36:06                             0.600                             0.400                0.636                        0.000   
4                                      36:19                             0.765                             0.235                0.857                        0.000   
5                                      21:58                             0.200                             0.800                0.000                        0.000   
6                                      15:19                             1.000                             0.000                1.000                        0.000   
7                                      27:22                             0.000                             1.000                0.000                        0.000   
8                                       1:59                             0.000                             0.000                0.000                        0.000   
9   DNP - Coach's Decision                                               0.000                             0.000                0.000                        0.000   
10    DND - Injury/Illness                                               0.000                             0.000                0.000                        0.000   
11    DND - Injury/Illness                                               0.000                             0.000                0.000                        0.000   
12  DNP - Coach's Decision                                               0.000                             0.000                0.000                        0.000   
13  DNP - Coach's Decision                                               0.000                             0.000                0.000                        0.000   
14                                     32:59                             0.636                             0.364                0.364                        0.273   
15                                     36:26                             0.625                             0.375                0.667                        0.000   
16                                     27:46                             1.000                             0.000                0.875                        0.000   
17                                     36:41                             0.250                             0.750                0.000                        0.000   
18                                      6:10                             0.000                             0.000                0.000                        0.000   
19                                     21:06                             0.111                             0.889                0.000                        0.000   
20                                     24:18                             0.455                             0.545                0.889                        0.444   
21                                     15:38                             1.000                             0.000                1.000                        0.000   
22                                     27:07                             0.667                             0.333                0.500                        0.000   
23                                      9:35                             0.000                             1.000                0.000                        0.000   
24                                      1:07                             0.000                             0.000                0.000                        0.000   
25                                      1:07                             1.000                             0.000                1.000                        0.000   
26  DNP - Coach's Decision                                               0.000                             0.000                0.000                        0.000   

    percentagePoints3pt  percentagePointsFastBreak  percentagePointsFreeThrow  percentagePointsOffTurnovers  percentagePointsPaint  percentageAssisted2pt  \
0                 1.000                      0.167                      0.000                         0.000                  0.000                  0.000   
1                 0.857                      0.000                      0.143                         0.000                  0.000                  0.000   
2                 0.000                      0.000                      0.333                         0.000                  0.667                  1.000   
3                 0.136                      0.318                      0.227                         0.273                  0.636                  0.571   
4                 0.143                      0.000                      0.000                         0.190                  0.857                  0.333   
5                 1.000                      0.000                      0.000                         0.000                  0.000                  0.000   
6                 0.000                      0.000                      0.000                         0.200                  1.000                  0.600   
7                 0.750                      0.000                      0.250                         0.000                  0.000                  0.000   
8                 0.000                      0.000                      0.000                         0.000                  0.000                  0.000   
9                 0.000                      0.000                      0.000                         0.000                  0.000                  0.000   
10                0.000                      0.000                      0.000                         0.000                  0.000                  0.000   
11                0.000                      0.000                      0.000                         0.000                  0.000                  0.000   
12                0.000                      0.000                      0.000                         0.000                  0.000                  0.000   
13                0.000                      0.000                      0.000                         0.000                  0.000                  0.000   
14                0.409                      0.136                      0.227                         0.273                  0.091                  0.750   
15                0.167                      0.111                      0.167                         0.167                  0.667                  0.333   
16                0.000                      0.000                      0.125                         0.250                  0.875                  0.857   
17                0.600                      0.000                      0.400                         0.300                  0.000                  0.000   
18                0.000                      0.000                      0.000                         0.000                  0.000                  0.000   
19                1.000                      0.000                      0.000                         0.333                  0.000                  0.000   
20                0.000                      0.222                      0.111                         0.444                  0.444                  1.000   
21                0.000                      0.000                      0.000                         0.333                  1.000                  0.333   
22                0.375                      0.125                      0.125                         0.375                  0.500                  0.500   
23                0.000                      0.000                      0.000                         0.000                  0.000                  0.000   
24                0.000                      0.000                      0.000                         0.000                  0.000                  0.000   
25                0.000                      0.000                      0.000                         0.000                  1.000                  0.000   
26                0.000                      0.000                      0.000                         0.000                  0.000                  0.000   

    percentageUnassisted2pt  percentageAssisted3pt  percentageUnassisted3pt  percentageAssistedFGM  percentageUnassistedFGM  homeTeamId  awayTeamId  
0                     0.000                    1.0                      0.0                  1.000                    0.000  1610612754  1610612757  
1                     0.000                    1.0                      0.0                  1.000                    0.000  1610612754  1610612757  
2                     0.000                    0.0                      0.0                  1.000                    0.000  1610612754  1610612757  
3                     0.429                    1.0                      0.0                  0.625                    0.375  1610612754  1610612757  
4                     0.667                    1.0                      0.0                  0.400                    0.600  1610612754  1610612757  
5                     0.000                    1.0                      0.0                  1.000                    0.000  1610612754  1610612757  
6                     0.400                    0.0                      0.0                  0.600                    0.400  1610612754  1610612757  
7                     0.000                    1.0                      0.0                  1.000                    0.000  1610612754  1610612757  
8                     0.000                    0.0                      0.0                  0.000                    0.000  1610612754  1610612757  
9                     0.000                    0.0                      0.0                  0.000                    0.000  1610612754  1610612757  
10                    0.000                    0.0                      0.0                  0.000                    0.000  1610612754  1610612757  
11                    0.000                    0.0                      0.0                  0.000                    0.000  1610612754  1610612757  
12                    0.000                    0.0                      0.0                  0.000                    0.000  1610612754  1610612757  
13                    0.000                    0.0                      0.0                  0.000                    0.000  1610612754  1610612757  
14                    0.250                    1.0                      0.0                  0.857                    0.143  1610612754  1610612757  
15                    0.667                    1.0                      0.0                  0.429                    0.571  1610612754  1610612757  
16                    0.143                    0.0                      0.0                  0.857                    0.143  1610612754  1610612757  
17                    0.000                    0.5                      0.5                  0.500                    0.500  1610612754  1610612757  
18                    0.000                    0.0                      0.0                  0.000                    0.000  1610612754  1610612757  
19                    0.000                    1.0                      0.0                  1.000                    0.000  1610612754  1610612757  
20                    0.000                    0.0                      0.0                  1.000                    0.000  1610612754  1610612757  
21                    0.667                    0.0                      0.0                  0.333                    0.667  1610612754  1610612757  
22                    0.500                    1.0                      0.0                  0.667                    0.333  1610612754  1610612757  
23                    0.000                    0.0                      0.0                  0.000                    0.000  1610612754  1610612757  
24                    0.000                    0.0                      0.0                  0.000                    0.000  1610612754  1610612757  
25                    1.000                    0.0                      0.0                  0.000                    1.000  1610612754  1610612757  
26                    0.000                    0.0                      0.0                  0.000                    0.000  1610612754  1610612757  
****************************************************************************************************

       gameId      teamId  teamCity       teamName teamTricode teamSlug minutes  percentageFieldGoalsAttempted2pt  percentageFieldGoalsAttempted3pt  percentagePoints2pt  \
0  0022600381  1610612754   Indiana         Pacers         IND   pacers  240:00                             0.583                             0.417                0.540   
1  0022600381  1610612757  Portland  Trail Blazers         POR  blazers  240:00                             0.471                             0.529                0.444   

   percentagePointsMidrange2pt  percentagePoints3pt  percentagePointsFastBreak  percentagePointsFreeThrow  percentagePointsOffTurnovers  percentagePointsPaint  \
0                          0.1                0.300                      0.080                      0.160                         0.280                  0.440   
1                          0.0                0.444                      0.093                      0.111                         0.111                  0.444   

   percentageAssisted2pt  percentageUnassisted2pt  percentageAssisted3pt  percentageUnassisted3pt  percentageAssistedFGM  percentageUnassistedFGM  homeTeamId  awayTeamId  
0                  0.630                    0.370                    0.9                      0.1                  0.703                    0.297  1610612754  1610612757  
1                  0.542                    0.458                    1.0                      0.0                  0.725                    0.275  1610612754  1610612757  
****************************************************************************************************
"""