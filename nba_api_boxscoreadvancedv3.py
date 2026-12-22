


import pandas as pd

from nba_api_fetcher.http import cached_nba_request, get_proxy, get_headers
from nba_api_fetcher.common import print_separator

from nba_api.stats.endpoints import (
    boxscoreadvancedv3
)

pd.set_option('display.max_columns', 100)
pd.set_option('display.width', 175)


game_id = '0022600381'

result, cached = cached_nba_request(
    boxscoreadvancedv3.BoxScoreAdvancedV3,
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

                   comment jerseyNum minutes  estimatedOffensiveRating  offensiveRating  estimatedDefensiveRating  defensiveRating  estimatedNetRating  netRating  \
0                                      36:59                     111.8            111.8                     104.0            104.0                 7.8        7.8   
1                                      33:55                     107.1            107.1                     111.8            111.8                -4.6       -4.6   
2                                      30:03                     128.3            128.3                     110.3            110.3                18.0       18.0   
3                                      36:06                     115.3            115.3                     107.2            107.2                 8.0        8.0   
4                                      36:19                     112.0            112.0                     106.8            106.8                 5.2        5.2   
5                                      21:58                      95.6             95.6                     102.2            102.2                -6.7       -6.7   
6                                      15:19                      88.6             88.6                      85.3             85.3                 3.3        3.3   
7                                      27:22                     101.8            101.8                      93.0             93.0                 8.8        8.8   
8                                       1:59                     100.0            100.0                      50.0             50.0                50.0       50.0   
9   DNP - Coach's Decision                                         0.0              0.0                       0.0              0.0                 0.0        0.0   
10    DND - Injury/Illness                                         0.0              0.0                       0.0              0.0                 0.0        0.0   
11    DND - Injury/Illness                                         0.0              0.0                       0.0              0.0                 0.0        0.0   
12  DNP - Coach's Decision                                         0.0              0.0                       0.0              0.0                 0.0        0.0   
13  DNP - Coach's Decision                                         0.0              0.0                       0.0              0.0                 0.0        0.0   
14                                     32:59                     103.0            103.0                     123.5            123.5               -20.5      -20.5   
15                                     36:26                     109.9            109.9                     109.6            109.6                 0.3        0.3   
16                                     27:46                     107.1            107.1                     114.0            114.0                -6.9       -6.9   
17                                     36:41                     111.0            111.0                     112.0            112.0                -1.0       -1.0   
18                                      6:10                      91.7             91.7                     107.1            107.1               -15.5      -15.5   
19                                     21:06                     104.5            104.5                     131.8            131.8               -27.3      -27.3   
20                                     24:18                      91.8             91.8                      94.0             94.0                -2.2       -2.2   
21                                     15:38                      84.8             84.8                     112.5            112.5               -27.7      -27.7   
22                                     27:07                     114.5            114.5                     101.8            101.8                12.8       12.8   
23                                      9:35                      65.0             65.0                      61.9             61.9                 3.1        3.1   
24                                      1:07                     150.0            150.0                       0.0              0.0               150.0      150.0   
25                                      1:07                     150.0            150.0                       0.0              0.0               150.0      150.0   
26  DNP - Coach's Decision                                         0.0              0.0                       0.0              0.0                 0.0        0.0   

    assistPercentage  assistToTurnover  assistRatio  offensiveReboundPercentage  defensiveReboundPercentage  reboundPercentage  turnoverRatio  effectiveFieldGoalPercentage  \
0              0.000              0.00          0.0                       0.000                       0.162              0.082           16.7                         0.900   
1              0.043              0.50          7.1                       0.029                       0.081              0.056           14.3                         0.600   
2              0.120              1.50         20.0                       0.125                       0.207              0.164           13.3                         0.375   
3              0.333              2.33         21.2                       0.049                       0.235              0.133            9.1                         0.425   
4              0.565              2.60         37.1                       0.029                       0.114              0.072           14.3                         0.618   
5              0.308              2.00         25.0                       0.000                       0.042              0.020           12.5                         0.300   
6              0.143              0.50         11.1                       0.333                       0.167              0.233           22.2                         0.833   
7              0.000              0.00          0.0                       0.043                       0.091              0.071            0.0                         0.750   
8              0.000              0.00          0.0                       0.000                       0.000              0.000            0.0                         0.000   
9              0.000              0.00          0.0                       0.000                       0.000              0.000            0.0                         0.000   
10             0.000              0.00          0.0                       0.000                       0.000              0.000            0.0                         0.000   
11             0.000              0.00          0.0                       0.000                       0.000              0.000            0.0                         0.000   
12             0.000              0.00          0.0                       0.000                       0.000              0.000            0.0                         0.000   
13             0.000              0.00          0.0                       0.000                       0.000              0.000            0.0                         0.000   
14             0.056              1.00          6.7                       0.030                       0.034              0.032            6.7                         0.773   
15             0.143              1.50         13.0                       0.000                       0.024              0.013            8.7                         0.469   
16             0.118              2.00         12.5                       0.107                       0.280              0.189            6.3                         0.583   
17             0.321              4.50         42.9                       0.026                       0.100              0.063            9.5                         0.375   
18             0.200              0.50         33.3                       0.000                       0.250              0.100           66.7                         0.000   
19             0.143              1.00         15.4                       0.000                       0.053              0.026           15.4                         0.500   
20             0.000              0.00          0.0                       0.000                       0.111              0.056            7.7                         0.364   
21             0.375              3.00         30.0                       0.000                       0.083              0.036           10.0                         0.500   
22             0.211              0.00         36.4                       0.143                       0.161              0.153            0.0                         0.583   
23             0.250              0.00         25.0                       0.000                       0.100              0.045            0.0                         0.000   
24             0.000              0.00          0.0                       0.000                       0.000              0.000            0.0                         0.000   
25             0.000              0.00          0.0                       1.000                       0.000              0.500            0.0                         0.500   
26             0.000              0.00          0.0                       0.000                       0.000              0.000            0.0                         0.000   

    trueShootingPercentage  usagePercentage  estimatedUsagePercentage  estimatedPace    pace  pacePer40  possessions    PIE  homeTeamId  awayTeamId  
0                    0.900            0.135                     0.135          97.98   97.98      81.65         76.0  0.112  1610612754  1610612757  
1                    0.643            0.157                     0.157          97.67   97.67      81.39         70.0  0.057  1610612754  1610612757  
2                    0.461            0.167                     0.167          94.25   94.25      78.54         60.0  0.094  1610612754  1610612757  
3                    0.459            0.292                     0.292          93.72   93.72      78.10         72.0  0.121  1610612754  1610612757  
4                    0.618            0.250                     0.250          97.81   97.81      81.51         75.0  0.176  1610612754  1610612757  
5                    0.300            0.226                     0.226          98.33   98.33      81.94         45.0 -0.012  1610612754  1610612757  
6                    0.833            0.200                     0.200         108.09  108.09      90.08         35.0  0.281  1610612754  1610612757  
7                    0.820            0.078                     0.078          99.11   99.11      82.59         56.0  0.082  1610612754  1610612757  
8                    0.000            0.000                     0.000         108.91  108.91      90.76          5.0  0.000  1610612754  1610612757  
9                    0.000            0.000                     0.000           0.00    0.00       0.00          0.0  0.000  1610612754  1610612757  
10                   0.000            0.000                     0.000           0.00    0.00       0.00          0.0  0.000  1610612754  1610612757  
11                   0.000            0.000                     0.000           0.00    0.00       0.00          0.0  0.000  1610612754  1610612757  
12                   0.000            0.000                     0.000           0.00    0.00       0.00          0.0  0.000  1610612754  1610612757  
13                   0.000            0.000                     0.000           0.00    0.00       0.00          0.0  0.000  1610612754  1610612757  
14                   0.806            0.187                     0.187          98.24   98.24      81.87         67.0  0.124  1610612754  1610612757  
15                   0.507            0.244                     0.244          94.86   94.86      79.05         71.0  0.055  1610612754  1610612757  
16                   0.621            0.219                     0.219          97.67   97.67      81.39         56.0  0.167  1610612754  1610612757  
17                   0.512            0.143                     0.143          96.83   96.83      80.69         73.0  0.111  1610612754  1610612757  
18                   0.000            0.143                     0.143         101.19  101.19      84.32         12.0  0.000  1610612754  1610612757  
19                   0.500            0.234                     0.234         100.09  100.09      83.41         44.0  0.022  1610612754  1610612757  
20                   0.353            0.245                     0.245          97.78   97.78      81.48         49.0 -0.014  1610612754  1610612757  
21                   0.466            0.200                     0.200          99.77   99.77      83.14         33.0  0.133  1610612754  1610612757  
22                   0.581            0.111                     0.111          99.13   99.13      82.61         55.0  0.151  1610612754  1610612757  
23                   0.000            0.143                     0.143         102.68  102.68      85.57         20.0 -0.031  1610612754  1610612757  
24                   0.000            0.000                     0.000         107.46  107.46      89.55          2.0  0.000  1610612754  1610612757  
25                   0.500            0.667                     0.667         107.46  107.46      89.55          2.0  3.000  1610612754  1610612757  
26                   0.000            0.000                     0.000           0.00    0.00       0.00          0.0  0.000  1610612754  1610612757  
****************************************************************************************************

       gameId      teamId  teamCity       teamName teamTricode teamSlug minutes  estimatedOffensiveRating  offensiveRating  estimatedDefensiveRating  defensiveRating  \
0  0022600381  1610612754   Indiana         Pacers         IND   pacers  240:00                     526.3            105.3                     568.4            113.7   
1  0022600381  1610612757  Portland  Trail Blazers         POR  blazers  240:00                     568.4            113.7                     526.3            105.3   

   estimatedNetRating  netRating  assistPercentage  assistToTurnover  assistRatio  offensiveReboundPercentage  defensiveReboundPercentage  reboundPercentage  \
0               -42.1       -8.4             0.703              2.17         19.5                       0.240                       0.604              0.418   
1                42.1        8.4             0.725              1.53         20.4                       0.396                       0.760              0.582   

   estimatedTeamTurnoverPercentage  turnoverRatio  effectiveFieldGoalPercentage  trueShootingPercentage  usagePercentage  estimatedUsagePercentage  estimatedPace  pace  \
0                           12.632           12.6                         0.500                   0.531              1.0                     0.981           19.0  95.0   
1                           20.000           20.0                         0.565                   0.584              1.0                     0.973           19.0  95.0   

   pacePer40  possessions    PIE  homeTeamId  awayTeamId  
0      79.17         95.0  0.472  1610612754  1610612757  
1      79.17         95.0  0.528  1610612754  1610612757  
****************************************************************************************************
"""