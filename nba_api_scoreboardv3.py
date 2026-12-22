



"""

NBA 3rd party lib nba_api
https://github.com/swar/nba_api

https://www.nba.com/game/0022600381


"""

import pandas as pd

from nba_api_fetcher.http import cached_nba_request, get_proxy, get_headers
from nba_api_fetcher.common import print_separator

from nba_api.stats.endpoints import (
    scoreboardv3
)

pd.set_option('display.max_columns', 100)
pd.set_option('display.width', 175)


scoreboard, cached = cached_nba_request(
    scoreboardv3.ScoreboardV3,
    game_date='2025-12-01',
    proxy=get_proxy(),
    headers=get_headers(),
    ttl=3600,   # 1 hour
    no_store=False

)

scoreboard_info = scoreboard.scoreboard_info.get_data_frame()
print(scoreboard_info)
print_separator()

game_header = scoreboard.game_header.get_data_frame()
print(game_header)
print_separator()

line_score = scoreboard.line_score.get_data_frame()
print(line_score)
print_separator()

game_leaders = scoreboard.game_leaders.get_data_frame()
print(game_leaders)
print_separator()

team_leaders = scoreboard.team_leaders.get_data_frame()
print(team_leaders)
print_separator()

broadcasters = scoreboard.broadcasters.get_data_frame()
print(broadcasters)
print_separator()


"""
     gameDate leagueId                       leagueName
0  2025-12-01       00  National Basketball Association
****************************************************************************************************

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
****************************************************************************************************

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
****************************************************************************************************

        gameId      teamId leaderType  personId                name         playerSlug jerseyNum position teamTricode  points  rebounds  assists
0   0022500309  1610612765       home   1630595     Cade Cunningham    cade-cunningham         2        G         DET      18         8        8
1   0022500309  1610612737       away   1630552       Jalen Johnson      jalen-johnson         1        F         ATL      29        13        7
2   0022500310  1610612754       home   1627783       Pascal Siakam      pascal-siakam        43        F         IND      26         7        2
3   0022500310  1610612739       away   1628378    Donovan Mitchell   donovan-mitchell        45        G         CLE      43         9        6
4   0022500311  1610612764       home   1641715        Cam Whitmore       cam-whitmore         1        F         WAS      17         5        1
5   0022500311  1610612749       away   1629645    Kevin Porter Jr.    kevin-porter-jr         7      G-F         MIL      30         4        5
6   0022500312  1610612751       home   1629008  Michael Porter Jr.  michael-porter-jr        17        F         BKN      35         7        4
7   0022500312  1610612766       away   1630163         LaMelo Ball        lamelo-ball         1        G         CHA      12         5       14
8   0022500313  1610612748       home   1628389         Bam Adebayo        bam-adebayo        13      C-F         MIA      27        14        3
9   0022500313  1610612746       away    202695       Kawhi Leonard      kawhi-leonard         2        F         LAC      36         7        2
10  0022500314  1610612753       home   1630217        Desmond Bane       desmond-bane         3        G         ORL      37         6        5
11  0022500314  1610612741       away   1630581         Josh Giddey        josh-giddey         3        G         CHI      22         9        6
12  0022500315  1610612743       home    203999        Nikola Jokić       nikola-jokić        15        C         DEN      29        20       13
13  0022500315  1610612742       away   1642948       Ryan Nembhard      ryan-nembhard         9        G         DAL      28         3       10
14  0022500316  1610612762       home   1641718      Keyonte George     keyonte-george         3        G         UTA      28         4        8
15  0022500316  1610612745       away   1630578      Alperen Sengun     alperen-sengun        28        C         HOU      31         8       14
16  0022500317  1610612747       home   1629029         Luka Dončić        luka-dončić        77      F-G         LAL      38        11        5
17  0022500317  1610612756       away   1628415       Dillon Brooks      dillon-brooks         3      G-F         PHX      33         2        2
****************************************************************************************************

        gameId      teamId leaderType  personId              name        playerSlug jerseyNum position teamTricode  points  rebounds  assists  seasonLeadersFlag
0   0022500309  1610612765       home   1630595   Cade Cunningham   cade-cunningham         2        G         DET    23.9       5.5      9.9                  0
1   0022500309  1610612737       away   1630552     Jalen Johnson     jalen-johnson         1        F         ATL    22.5      10.3      7.9                  0
2   0022500310  1610612754       home   1627783     Pascal Siakam     pascal-siakam        43        F         IND    24.0       6.6      3.8                  0
3   0022500310  1610612739       away   1628378  Donovan Mitchell  donovan-mitchell        45        G         CLE    27.9       4.5      5.7                  0
4   0022500311  1610612764       home   1642267    Bub Carrington    bub-carrington         7        G         WAS    10.7       3.4      4.6                  0
5   0022500311  1610612749       away   1631157      Ryan Rollins      ryan-rollins        13        G         MIL    17.3       4.6      5.6                  0
6   0022500312  1610612751       home   1629651       Nic Claxton       nic-claxton        33        C         BKN    11.7       6.9      3.7                  0
7   0022500312  1610612766       away   1630163       LaMelo Ball       lamelo-ball         1        G         CHA    20.1       4.8      7.1                  0
8   0022500313  1610612748       home   1628389       Bam Adebayo       bam-adebayo        13      C-F         MIA    20.1      10.0      3.2                  0
9   0022500313  1610612746       away    202695     Kawhi Leonard     kawhi-leonard         2        F         LAC    27.9       6.4      3.6                  0
10  0022500314  1610612753       home   1631094    Paolo Banchero    paolo-banchero         5        F         ORL    22.2       8.4      5.2                  0
11  0022500314  1610612741       away   1641824     Matas Buzelis     matas-buzelis        14        F         CHI    16.3       5.8      2.1                  0
12  0022500315  1610612743       home    203999      Nikola Jokić      nikola-jokić        15        C         DEN    27.7      12.9     10.7                  0
13  0022500315  1610612742       away   1642843      Cooper Flagg      cooper-flagg        32        F         DAL    21.0       6.7      4.5                  0
14  0022500316  1610612762       home   1642268    Isaiah Collier    isaiah-collier         8        G         UTA    11.7       2.5      7.2                  0
15  0022500316  1610612745       away    201142      Kevin Durant      kevin-durant         7        F         HOU    26.0       5.5      4.8                  0
16  0022500317  1610612747       home   1629029       Luka Dončić       luka-dončić        77      F-G         LAL    33.5       7.7      8.3                  0
17  0022500317  1610612756       away   1626164      Devin Booker      devin-booker         1        G         PHX    26.1       3.9      6.0                  0
****************************************************************************************************

        gameId broadcasterType  broadcasterId broadcastDisplay  broadcasterTeamId broadcasterDescription
0   0022500309   nationalRadio        1001098         SiriusXM                 -1                       
1   0022500309          homeTv        1001235           FDSNDT         1610612765                       
2   0022500309       homeRadio           1187              WWJ         1610612765                       
3   0022500309          awayTv        1001230       FDSNSE-ATL         1610612737                       
4   0022500309       awayRadio           1491             WZGC         1610612737                       
5   0022500310   nationalRadio        1001098         SiriusXM                 -1                       
6   0022500310          homeTv        1001236           FDSNIN         1610612754                       
7   0022500310       homeRadio           1641       WFNI-FM/AM         1610612754                       
8   0022500310          awayTv        1001232           FDSNOH         1610612739                       
9   0022500310       awayRadio           1040        WTAM/WMMS         1610612739                       
10  0022500311   nationalRadio        1001098         SiriusXM                 -1                       
11  0022500311          homeTv        1001046             MNMT         1610612764                       
12  0022500311       homeRadio           1486     WFED/WJFK-FM         1610612764                       
13  0022500311          awayTv        1001241           FDSNWI         1610612749                       
14  0022500311       awayRadio           1697       WTMJ-AM/FM         1610612749                       
15  0022500312   nationalRadio        1001098         SiriusXM                 -1                       
16  0022500312          homeTv            175              YES         1610612751                       
17  0022500312       homeRadio           1020             WFAN         1610612751                       
18  0022500312          awayTv        1001231       FDSNSE-CHA         1610612766                       
19  0022500312       awayRadio        1000862          WFNZ-FM         1610612766                       
20  0022500313   nationalRadio        1001098         SiriusXM                 -1                       
21  0022500313          homeTv        1001240           FDSNSU         1610612748                       
22  0022500313       homeRadio        1001523     WQAM-FM/WAQI         1610612748                       
23  0022500313          awayTv        1001237           FDSNSC         1610612746                       
24  0022500313       awayRadio        1000289        KLAC/KTMZ         1610612746                       
25  0022500314      nationalTv        1001453          Peacock                 -1                       
26  0022500314   nationalRadio        1001098         SiriusXM                 -1                       
27  0022500314          homeTv        1001248           FDSNFL         1610612753                       
28  0022500314       homeRadio        1000273       WYGM-FM/AM         1610612753                       
29  0022500314       awayRadio           1687             WSCR         1610612741                       
30  0022500315   nationalRadio        1001098         SiriusXM                 -1                       
31  0022500315          homeTv        1000162         ALT/KTVD         1610612743                       
32  0022500315       homeRadio           1730          KKSE-FM         1610612743                       
33  0022500315          awayTv        1001225             KFAA         1610612742                       
34  0022500315       awayRadio        1000695        KEGL/KFZO         1610612742                       
35  0022500316   nationalRadio        1001098         SiriusXM                 -1                       
36  0022500316          homeTv            122             KJZZ         1610612762                       
37  0022500316       homeRadio        1000859    KZNS/KSL/KTUB         1610612762                       
38  0022500316          awayTv        1001056             SCHN         1610612745                       
39  0022500316       awayRadio        1001508        KBME/KLTN         1610612745                       
40  0022500317      nationalTv        1001453          Peacock                 -1                       
41  0022500317   nationalRadio        1001098         SiriusXM                 -1                       
42  0022500317          homeTv           1651           SPECSN         1610612747                       
43  0022500317       homeRadio        1000286    KSPN/KWKW-LAL         1610612747                       
44  0022500317       awayRadio           1598        KMVP/KSUN         1610612756                       
****************************************************************************************************

"""

