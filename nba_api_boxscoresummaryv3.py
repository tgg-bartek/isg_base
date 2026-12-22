


import pandas as pd

from nba_api_fetcher.http import cached_nba_request, get_proxy, get_headers
from nba_api_fetcher.common import print_separator

from nba_api.stats.endpoints import (
    boxscoresummaryv3
)

pd.set_option('display.max_columns', 100)
pd.set_option('display.width', 175)


game_id = '0022600381'

result, cached = cached_nba_request(
    boxscoresummaryv3.BoxScoreSummaryV3,
	game_id=game_id,
    proxy=get_proxy(),
    headers=get_headers(),
    ttl=3600,   # 1 hour
    no_store=False

)

game_summary = result.game_summary.get_data_frame()
print(game_summary)
print_separator()

game_info = result.game_info.get_data_frame()
print(game_info)
print_separator()

arena_info = result.arena_info.get_data_frame()
print(arena_info)
print_separator()

officials = result.officials.get_data_frame()
print(officials)
print_separator()

line_score = result.line_score.get_data_frame()
print(line_score)
print_separator()

inactive_players = result.inactive_players.get_data_frame()
print(inactive_players)
print_separator()

last_five_meetings = result.last_five_meetings.get_data_frame()
print(last_five_meetings)
print_separator()

other_stats = result.other_stats.get_data_frame()
print(other_stats)
print_separator()

available_video = result.available_video.get_data_frame()
print(available_video)
print_separator()


"""
       gameId         gameCode  gameStatus gameStatusText  period    gameClock           gameTimeUTC                gameEt  awayTeamId  homeTeamId duration  attendance  \
0  0022600381  20261217/PORIND           3          Final       4  PT00M00.00S  2026-12-18T00:00:00Z  2026-12-17T19:00:00Z  1610612757  1610612754     2:23       16846   

   sellout  
0        0  
****************************************************************************************************

       gameId              gameDate  attendance gameDuration
0  0022600381  2026-12-17T19:00:00Z       16846         2:23
****************************************************************************************************

       gameId  arenaId              arenaName     arenaCity arenaState arenaCountry arenaTimezone
0  0022600381  1000063  Gainbridge Fieldhouse  Indianapolis         IN           US       Eastern
****************************************************************************************************

       gameId  personId          name      nameI firstName familyName jerseyNum
0  0022600381    101283   Brian Forte   B. Forte     Brian      Forte      45  
1  0022600381    202035  Brett Nansel  B. Nansel     Brett     Nansel      44  
2  0022600381   1627534     Andy Nagy    A. Nagy      Andy       Nagy      18  
****************************************************************************************************

       gameId      teamId  teamCity       teamName teamTricode teamSlug  teamWins  teamLosses  period1Score  period2Score  period3Score  period4Score  score
0  0022600381  1610612754   Indiana         Pacers         IND   pacers        11          16            16            31            25            28    100
1  0022600381  1610612757  Portland  Trail Blazers         POR  blazers        16          11            27            35            21            25    108
****************************************************************************************************

       gameId      teamId  personId firstName  familyName jerseyNum
0  0022600381  1610612754   1630169    Tyrese  Haliburton      0   
1  0022600381  1610612754   1631245   Quenton     Jackson      29  
2  0022600381  1610612754   1641767       Ben    Sheppard      26  
3  0022600381  1610612754   1642277    Johnny      Furphy      12  
4  0022600381  1610612757   1630249       Vit      Krejci      27  
5  0022600381  1610612757   1631101   Shaedon      Sharpe      17  
6  0022600381  1610612757    203081    Damian     Lillard      0   
****************************************************************************************************

   recencyOrder      gameId           gameTimeUTC                gameEt  gameStatus gameStatusText  awayTeamId awayTeamCity   awayTeamName awayTeamTricode  awayTeamScore  \
0             1  0022501001  2026-03-18T23:30:00Z  2026-03-18T19:30:00Z           3          Final  1610612757     Portland  Trail Blazers             POR            127   
1             2  0022500929  2026-03-09T01:00:00Z  2026-03-08T21:00:00Z           3          Final  1610612754      Indiana         Pacers             IND            111   
2             3  0022400716  2025-02-05T03:00:00Z  2025-02-04T22:00:00Z           3          Final  1610612754      Indiana         Pacers             IND             89   
3             4  0022400288  2024-11-28T00:00:00Z  2024-11-27T19:00:00Z           3          Final  1610612757     Portland  Trail Blazers             POR            114   
4             5  0022300590  2024-01-20T03:00:00Z  2024-01-19T22:00:00Z           3          Final  1610612754      Indiana         Pacers             IND            115   

   awayTeamWins  awayTeamLosses  homeTeamId homeTeamCity   homeTeamName homeTeamTricode  homeTeamScore  homeTeamWins  homeTeamLosses  
0            34              36  1610612754      Indiana         Pacers             IND            119            15              55  
1            15              49  1610612757     Portland  Trail Blazers             POR            131            31              34  
2            28              21  1610612757     Portland  Trail Blazers             POR            112            22              29  
3             7              12  1610612754      Indiana         Pacers             IND            121             9              10  
4            24              18  1610612757     Portland  Trail Blazers             POR            118            12              29  
****************************************************************************************************

       gameId      teamId  teamCity       teamName teamTricode  points  reboundsTotal  assists  steals  blocks  turnovers  fieldGoalsPercentage  threePointersPercentage  \
0  0022600381  1610612754   Indiana         Pacers         IND   100.0           35.0     26.0     9.0     3.0       12.0                 0.440                    0.286   
1  0022600381  1610612757  Portland  Trail Blazers         POR   108.0           47.0     29.0     6.0     6.0       18.0                 0.471                    0.356   

   freeThrowsPercentage  pointsInThePaint  pointsSecondChance  pointsFastBreak  biggestLead  leadChanges  timesTied  biggestScoringRun  turnoversTeam  turnoversTotal  \
0                 0.696              44.0                14.0              8.0          0.0          0.0        1.0               10.0            0.0            12.0   
1                 0.706              48.0                19.0             10.0         15.0          0.0        1.0                8.0            1.0            19.0   

   reboundsTeam  pointsFromTurnovers  benchPoints  
0          11.0                 28.0         34.0  
1          12.0                 12.0         24.0  
****************************************************************************************************

       gameId  videoAvailableFlag  ptAvailable  ptXYZAvailable  whStatus  hustleStatus  historicalStatus
0  0022600381                   1            1               0         1             1                 0
****************************************************************************************************

"""