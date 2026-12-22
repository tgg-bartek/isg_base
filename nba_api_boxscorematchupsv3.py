


import pandas as pd

from nba_api_fetcher.http import cached_nba_request, get_proxy, get_headers
from nba_api_fetcher.common import print_separator

from nba_api.stats.endpoints import (
    boxscorematchupsv3
)

pd.set_option('display.max_columns', 100)
pd.set_option('display.width', 175)


game_id = '0022600381'

result, cached = cached_nba_request(
    boxscorematchupsv3.BoxScoreMatchupsV3,
	game_id=game_id,
    proxy=get_proxy(),
    headers=get_headers(),
    ttl=3600,   # 1 hour
    no_store=False

)


player_stats = result.player_stats.get_data_frame()
print(player_stats)
print_separator()


"""
         gameId      teamId  teamCity       teamName teamTricode teamSlug  personIdOff firstNameOff familyNameOff       nameIOff     playerSlugOff positionOff commentOff  \
0    0022600381  1610612754   Indiana         Pacers         IND   pacers      1630174        Aaron       Nesmith     A. Nesmith     aaron-nesmith           F              
1    0022600381  1610612754   Indiana         Pacers         IND   pacers      1630174        Aaron       Nesmith     A. Nesmith     aaron-nesmith           F              
2    0022600381  1610612754   Indiana         Pacers         IND   pacers      1630174        Aaron       Nesmith     A. Nesmith     aaron-nesmith           F              
3    0022600381  1610612754   Indiana         Pacers         IND   pacers      1630174        Aaron       Nesmith     A. Nesmith     aaron-nesmith           F              
4    0022600381  1610612754   Indiana         Pacers         IND   pacers      1630174        Aaron       Nesmith     A. Nesmith     aaron-nesmith           F              
..          ...         ...       ...            ...         ...      ...          ...          ...           ...            ...               ...         ...        ...   
167  0022600381  1610612757  Portland  Trail Blazers         POR  blazers      1642959        Chris    Youngblood  C. Youngblood  chris-youngblood                          
168  0022600381  1610612757  Portland  Trail Blazers         POR  blazers      1642959        Chris    Youngblood  C. Youngblood  chris-youngblood                          
169  0022600381  1610612757  Portland  Trail Blazers         POR  blazers      1642959        Chris    Youngblood  C. Youngblood  chris-youngblood                          
170  0022600381  1610612757  Portland  Trail Blazers         POR  blazers      1642959        Chris    Youngblood  C. Youngblood  chris-youngblood                          
171  0022600381  1610612757  Portland  Trail Blazers         POR  blazers      1642959        Chris    Youngblood  C. Youngblood  chris-youngblood                          

    jerseyNumOff  personIdDef firstNameDef familyNameDef      nameIDef    playerSlugDef jerseyNumDef matchupMinutes  matchupMinutesSort  partialPossessions  \
0             23      1630166         Deni        Avdija     D. Avdija      deni-avdija            8           2:15               135.0                12.4   
1             23      1641739      Toumani        Camara     T. Camara   toumani-camara           33           0:33                33.0                 3.2   
2             23      1631321         Sidy       Cissoko    S. Cissoko     sidy-cissoko           91           1:36                96.0                 6.4   
3             23      1642270      Donovan       Clingan    D. Clingan  donovan-clingan           23           0:41                41.0                 3.6   
4             23      1630703        Scoot     Henderson  S. Henderson  scoot-henderson           00           0:32                32.0                 3.2   
..           ...          ...          ...           ...           ...              ...          ...            ...                 ...                 ...   
167           11       204456         T.J.     McConnell  T. McConnell     tj-mcconnell            9           0:13                13.0                 0.9   
168           11      1630174        Aaron       Nesmith    A. Nesmith    aaron-nesmith           23           0:18                18.0                 0.0   
169           11      1626162        Kelly     Oubre Jr.  K. Oubre Jr.   kelly-oubre-jr           10           0:01                 1.0                 0.2   
170           11      1627783       Pascal        Siakam     P. Siakam    pascal-siakam           43           0:01                 1.0                 0.0   
171           11      1630167          Obi        Toppin     O. Toppin       obi-toppin            1           0:22                22.0                 1.8   

     percentageDefenderTotalTime  percentageOffensiveTotalTime  percentageTotalTimeBothOn  switchesOn  playerPoints  teamPoints  matchupAssists  matchupPotentialAssists  \
0                       0.180000                      0.180000                      0.275           0             2           4               0                        0   
1                       0.040000                      0.044000                      0.057           0             6           7               0                        0   
2                       0.149533                      0.128000                      0.217           0             0           5               0                        0   
3                       0.064771                      0.054667                      0.080           0             2           2               0                        0   
4                       0.067086                      0.042667                      0.106           0             5          10               1                        0   
..                           ...                           ...                        ...         ...           ...         ...             ...                      ...   
167                     0.036313                      0.236364                      0.262           0             0           0               0                        0   
168                     0.023499                      0.327273                      0.251           0             0           0               0                        0   
169                     0.001704                      0.018182                      0.039           0             0           0               0                        0   
170                     0.001171                      0.018182                      0.053           0             0           0               0                        0   
171                     0.045643                      0.400000                      0.404           0             0           4               0                        0   

     matchupTurnovers  matchupBlocks  matchupFieldGoalsMade  matchupFieldGoalsAttempted  matchupFieldGoalsPercentage  matchupThreePointersMade  \
0                   0              0                      0                           0                        0.000                         0   
1                   1              0                      2                           3                        0.667                         2   
2                   0              0                      0                           0                        0.000                         0   
3                   0              1                      1                           1                        1.000                         0   
4                   0              0                      2                           3                        0.667                         0   
..                ...            ...                    ...                         ...                          ...                       ...   
167                 0              0                      0                           0                        0.000                         0   
168                 0              0                      0                           0                        0.000                         0   
169                 0              0                      0                           0                        0.000                         0   
170                 0              0                      0                           0                        0.000                         0   
171                 0              0                      0                           0                        0.000                         0   

     matchupThreePointersAttempted  matchupThreePointersPercentage  helpBlocks  helpFieldGoalsMade  helpFieldGoalsAttempted  helpFieldGoalsPercentage  matchupFreeThrowsMade  \
0                                0                           0.000           0                   0                        0                       0.0                      2   
1                                3                           0.667           0                   0                        0                       0.0                      0   
2                                0                           0.000           0                   0                        0                       0.0                      0   
3                                0                           0.000           0                   0                        0                       0.0                      0   
4                                0                           0.000           0                   0                        0                       0.0                      1   
..                             ...                             ...         ...                 ...                      ...                       ...                    ...   
167                              0                           0.000           0                   0                        0                       0.0                      0   
168                              0                           0.000           0                   0                        0                       0.0                      0   
169                              0                           0.000           0                   0                        0                       0.0                      0   
170                              0                           0.000           0                   0                        0                       0.0                      0   
171                              0                           0.000           0                   0                        0                       0.0                      0   

     matchupFreeThrowsAttempted  shootingFouls  homeTeamId  awayTeamId  
0                             2              1  1610612754  1610612757  
1                             0              0  1610612754  1610612757  
2                             0              0  1610612754  1610612757  
3                             0              0  1610612754  1610612757  
4                             1              1  1610612754  1610612757  
..                          ...            ...         ...         ...  
167                           0              0  1610612754  1610612757  
168                           0              0  1610612754  1610612757  
169                           0              0  1610612754  1610612757  
170                           0              0  1610612754  1610612757  
171                           0              0  1610612754  1610612757  

"""