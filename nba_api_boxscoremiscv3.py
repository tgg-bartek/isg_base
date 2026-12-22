


import pandas as pd

from nba_api_fetcher.http import cached_nba_request, get_proxy, get_headers
from nba_api_fetcher.common import print_separator

from nba_api.stats.endpoints import (
    boxscoremiscv3
)

pd.set_option('display.max_columns', 100)
pd.set_option('display.width', 175)


game_id = '0022600381'

result, cached = cached_nba_request(
    boxscoremiscv3.BoxScoreMiscV3,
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

                   comment jerseyNum minutes  pointsOffTurnovers  pointsSecondChance  pointsFastBreak  pointsPaint  oppPointsOffTurnovers  oppPointsSecondChance  \
0                                 33   36:59                   0                   3                3            0                     19                     12   
1                                 29   33:55                   0                   0                0            0                     19                     12   
2                                 23   30:03                   0                   4                0            6                      7                     10   
3                                  8   36:06                   6                   0                7           14                     15                      9   
4                                  1   36:19                   4                   5                0           18                     22                     12   
5                                 00   21:58                   0                   3                0            0                     15                      7   
6                                 35   15:19                   2                   4                0           10                     20                      2   
7                                 91   27:22                   0                   0                0            0                     23                      6   
8                                 11    1:59                   0                   0                0            0                      0                      0   
9   DNP - Coach's Decision        10                           0                   0                0            0                      0                      0   
10    DND - Injury/Illness        16                           0                   0                0            0                      0                      0   
11    DND - Injury/Illness         5                           0                   0                0            0                      0                      0   
12  DNP - Coach's Decision         9                           0                   0                0            0                      0                      0   
13  DNP - Coach's Decision         2                           0                   0                0            0                      0                      0   
14                                23   32:59                   6                   6                3            2                     10                     14   
15                                43   36:26                   3                   0                2           12                     10                     15   
16                                40   27:46                   4                   0                0           14                      8                     10   
17                                 2   36:41                   3                   2                0            0                     10                     17   
18                                 3    6:10                   0                   0                0            0                      4                      2   
19                                 1   21:06                   3                   0                0            0                      4                      9   
20                                10   24:18                   4                   0                2            4                      4                      9   
21                                 9   15:38                   2                   0                0            6                      2                      7   
22                                18   27:07                   3                   4                1            4                      6                      8   
23                                32    9:35                   0                   0                0            0                      2                      4   
24                                 5    1:07                   0                   0                0            0                      0                      0   
25                                24    1:07                   0                   2                0            2                      0                      0   
26  DNP - Coach's Decision        22                           0                   0                0            0                      0                      0   

    oppPointsFastBreak  oppPointsPaint  blocks  blocksAgainst  foulsPersonal  foulsDrawn  homeTeamId  awayTeamId  
0                    8              34       0              0              2           0  1610612754  1610612757  
1                    4              34       0              0              3           3  1610612754  1610612757  
2                    2              24       5              0              3           2  1610612754  1610612757  
3                    1              26       0              1              3           7  1610612754  1610612757  
4                    8              34       0              1              4           0  1610612754  1610612757  
5                    6              22       0              0              4           2  1610612754  1610612757  
6                    5              16       1              1              2           0  1610612754  1610612757  
7                    6              30       0              0              2           2  1610612754  1610612757  
8                    0               0       0              0              0           0  1610612754  1610612757  
9                    0               0       0              0              0           0  1610612754  1610612757  
10                   0               0       0              0              0           0  1610612754  1610612757  
11                   0               0       0              0              0           0  1610612754  1610612757  
12                   0               0       0              0              0           0  1610612754  1610612757  
13                   0               0       0              0              0           0  1610612754  1610612757  
14                  10              36       0              1              3           6  1610612754  1610612757  
15                  10              32       1              0              3           3  1610612754  1610612757  
16                  10              28       0              2              2           2  1610612754  1610612757  
17                  10              36       0              0              0           3  1610612754  1610612757  
18                   2              12       0              0              0           0  1610612754  1610612757  
19                   0              28       0              0              2           2  1610612754  1610612757  
20                   1              24       0              1              4           3  1610612754  1610612757  
21                   0              18       0              1              0           2  1610612754  1610612757  
22                   7              18       1              1              2           2  1610612754  1610612757  
23                   0               8       1              0              0           0  1610612754  1610612757  
24                   0               0       0              0              0           0  1610612754  1610612757  
25                   0               0       0              0              0           0  1610612754  1610612757  
26                   0               0       0              0              0           0  1610612754  1610612757  
****************************************************************************************************

       gameId      teamId  teamCity       teamName teamTricode teamSlug minutes  pointsOffTurnovers  pointsSecondChance  pointsFastBreak  pointsPaint  oppPointsOffTurnovers  \
0  0022600381  1610612754   Indiana         Pacers         IND   pacers  240:00                  28                  14                8           44                     12   
1  0022600381  1610612757  Portland  Trail Blazers         POR  blazers  240:00                  12                  19               10           48                     28   

   oppPointsSecondChance  oppPointsFastBreak  oppPointsPaint  blocks  blocksAgainst  foulsPersonal  foulsDrawn  homeTeamId  awayTeamId  
0                     19                  10              48       3              6             16          23  1610612754  1610612757  
1                     14                   8              44       6              3             23          16  1610612754  1610612757  
****************************************************************************************************

"""