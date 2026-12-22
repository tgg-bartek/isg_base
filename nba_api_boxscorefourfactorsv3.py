


import pandas as pd

from nba_api_fetcher.http import cached_nba_request, get_proxy, get_headers
from nba_api_fetcher.common import print_separator

from nba_api.stats.endpoints import (
    boxscorefourfactorsv3
)

pd.set_option('display.max_columns', 100)
pd.set_option('display.width', 175)


game_id = '0022600381'

result, cached = cached_nba_request(
    boxscorefourfactorsv3.BoxScoreFourFactorsV3,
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

                   comment jerseyNum minutes  effectiveFieldGoalPercentage  freeThrowAttemptRate  teamTurnoverPercentage  offensiveReboundPercentage  \
0                                 33   36:59                         0.580                 0.087                   0.193                       0.000   
1                                 29   33:55                         0.560                 0.259                   0.165                       0.029   
2                                 23   30:03                         0.605                 0.193                   0.115                       0.125   
3                                  8   36:06                         0.522                 0.250                   0.159                       0.049   
4                                  1   36:19                         0.575                 0.119                   0.185                       0.029   
5                                 00   21:58                         0.513                 0.132                   0.243                       0.000   
6                                 35   15:19                         0.563                 0.250                   0.337                       0.333   
7                                 91   27:22                         0.610                 0.268                   0.260                       0.043   
8                                 11    1:59                         0.333                 2.000                   0.000                       0.000   
9   DNP - Coach's Decision        10                                 0.000                 0.000                   0.000                       0.000   
10    DND - Injury/Illness        16                                 0.000                 0.000                   0.000                       0.000   
11    DND - Injury/Illness         5                                 0.000                 0.000                   0.000                       0.000   
12  DNP - Coach's Decision         9                                 0.000                 0.000                   0.000                       0.000   
13  DNP - Coach's Decision         2                                 0.000                 0.000                   0.000                       0.000   
14                                23   32:59                         0.491                 0.298                   0.122                       0.030   
15                                43   36:26                         0.508                 0.262                   0.099                       0.000   
16                                40   27:46                         0.520                 0.216                   0.125                       0.107   
17                                 2   36:41                         0.515                 0.206                   0.109                       0.026   
18                                 3    6:10                         0.455                 0.182                   0.168                       0.000   
19                                 1   21:06                         0.528                 0.250                   0.156                       0.000   
20                                10   24:18                         0.476                 0.268                   0.120                       0.000   
21                                 9   15:38                         0.460                 0.320                   0.154                       0.000   
22                                18   27:07                         0.542                 0.313                   0.131                       0.143   
23                                32    9:35                         0.321                 0.500                   0.157                       0.000   
24                                 5    1:07                         0.500                 1.000                   0.000                       0.000   
25                                24    1:07                         0.500                 1.000                   0.000                       1.000   
26  DNP - Coach's Decision        22                                 0.000                 0.000                   0.000                       0.000   

    oppEffectiveFieldGoalPercentage  oppFreeThrowAttemptRate  oppTeamTurnoverPercentage  oppOffensiveReboundPercentage  homeTeamId  awayTeamId  
0                             0.516                    0.281                      0.147                          0.258  1610612754  1610612757  
1                             0.500                    0.219                      0.089                          0.273  1610612754  1610612757  
2                             0.528                    0.208                      0.090                          0.269  1610612754  1610612757  
3                             0.526                    0.310                      0.106                          0.226  1610612754  1610612757  
4                             0.532                    0.274                      0.152                          0.276  1610612754  1610612757  
5                             0.487                    0.333                      0.131                          0.217  1610612754  1610612757  
6                             0.462                    0.308                      0.203                          0.133  1610612754  1610612757  
7                             0.441                    0.275                      0.116                          0.138  1610612754  1610612757  
8                             0.000                    0.667                      0.000                          0.000  1610612754  1610612757  
9                             0.000                    0.000                      0.000                          0.000  1610612754  1610612757  
10                            0.000                    0.000                      0.000                          0.000  1610612754  1610612757  
11                            0.000                    0.000                      0.000                          0.000  1610612754  1610612757  
12                            0.000                    0.000                      0.000                          0.000  1610612754  1610612757  
13                            0.000                    0.000                      0.000                          0.000  1610612754  1610612757  
14                            0.643                    0.304                      0.158                          0.227  1610612754  1610612757  
15                            0.522                    0.206                      0.160                          0.355  1610612754  1610612757  
16                            0.617                    0.213                      0.174                          0.190  1610612754  1610612757  
17                            0.543                    0.174                      0.146                          0.333  1610612754  1610612757  
18                            0.682                    0.000                      0.154                          0.000  1610612754  1610612757  
19                            0.650                    0.200                      0.180                          0.500  1610612754  1610612757  
20                            0.488                    0.186                      0.215                          0.476  1610612754  1610612757  
21                            0.660                    0.200                      0.288                          0.455  1610612754  1610612757  
22                            0.510                    0.180                      0.224                          0.346  1610612754  1610612757  
23                            0.393                    0.143                      0.391                          0.444  1610612754  1610612757  
24                            0.000                    0.000                      0.500                          0.000  1610612754  1610612757  
25                            0.000                    0.000                      0.500                          0.000  1610612754  1610612757  
26                            0.000                    0.000                      0.000                          0.000  1610612754  1610612757  
****************************************************************************************************

       gameId      teamId  teamCity       teamName teamTricode teamSlug minutes  effectiveFieldGoalPercentage  freeThrowAttemptRate  teamTurnoverPercentage  \
0  0022600381  1610612754   Indiana         Pacers         IND   pacers  240:00                         0.500                 0.274                   0.126   
1  0022600381  1610612757  Portland  Trail Blazers         POR  blazers  240:00                         0.565                 0.200                   0.200   

   offensiveReboundPercentage  oppEffectiveFieldGoalPercentage  oppFreeThrowAttemptRate  oppTeamTurnoverPercentage  oppOffensiveReboundPercentage  homeTeamId  awayTeamId  
0                       0.240                            0.565                    0.200                      0.200                          0.396  1610612754  1610612757  
1                       0.396                            0.500                    0.274                      0.126                          0.240  1610612754  1610612757  
****************************************************************************************************
"""