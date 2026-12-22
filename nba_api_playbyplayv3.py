



import pandas as pd

from nba_api_fetcher.http import cached_nba_request, get_proxy, get_headers
from nba_api_fetcher.common import print_separator

from nba_api.stats.endpoints import playbyplayv3


pd.set_option('display.max_columns', 100)
pd.set_option('display.width', 200)


game_id = '0022600381'

result, cached = cached_nba_request(
    playbyplayv3.PlayByPlayV3,
    game_id=game_id,
    proxy=get_proxy(),
    headers=get_headers(),
    ttl=3600,   # 1 hour
    no_store=False

)


play_by_play = result.play_by_play.get_data_frame()
print(play_by_play[:50])
print_separator()

"""
        gameId  actionNumber        clock  period      teamId teamTricode    personId    playerName      playerNameI  xLegacy  yLegacy  shotDistance shotResult  isFieldGoal scoreHome scoreAway  \
0   0022600381             2  PT12M00.00S       1           0                       0                                       0        0             0                       0         0         0   
1   0022600381             4  PT12M00.00S       1  1610612754         IND     1627826         Zubac         I. Zubac        0        0             0                       0                       
2   0022600381             7  PT11M42.00S       1  1610612757         POR     1641739        Camara        T. Camara       87      241            26     Missed            1                       
3   0022600381             8  PT11M39.00S       1  1610612754         IND     1627826         Zubac         I. Zubac        0        0             0                       0                       
4   0022600381             9  PT11M37.00S       1  1610612754         IND     1643552         Smith         B. Smith        0        0             0                       0                       
5   0022600381             9  PT11M37.00S       1  1610612757         POR     1642270       Clingan       D. Clingan        0        0             0                       0                       
6   0022600381            11  PT11M30.00S       1  1610612757         POR     1643257          Kent          J. Kent     -174      214            28     Missed            1                       
7   0022600381            12  PT11M29.00S       1           0              1610612757                                       0        0             0                       0                       
8   0022600381            15  PT11M18.00S       1  1610612757         POR     1629630        Morant        J. Morant       32      113            12       Made            1         0         2   
9   0022600381            16  PT11M02.00S       1  1610612754         IND     1630174       Nesmith       A. Nesmith      149       65            16       Made            1         2         2   
10  0022600381            18  PT10M47.00S       1  1610612757         POR     1642270       Clingan       D. Clingan       11       19             2       Made            1         2         4   
11  0022600381            21  PT10M27.00S       1  1610612754         IND     1629614      Nembhard      A. Nembhard     -232      180            29     Missed            1                       
12  0022600381            22  PT10M23.00S       1  1610612757         POR     1630166        Avdija        D. Avdija        0        0             0                       0                       
13  0022600381            23  PT10M14.00S       1  1610612757         POR     1642270       Clingan       D. Clingan        4       14             1       Made            1         2         6   
14  0022600381            25  PT10M13.00S       1           0              1610612754                                       0        0             0                       0                       
15  0022600381            26  PT09M55.00S       1  1610612754         IND     1627783        Siakam        P. Siakam      -63       29             7       Made            1         4         6   
16  0022600381            27  PT09M42.00S       1  1610612757         POR     1643257          Kent          J. Kent        0        0             0                       0                       
17  0022600381            29  PT09M42.00S       1  1610612757         POR     1643257          Kent          J. Kent        0        0             0                       0                       
18  0022600381            30  PT09M24.00S       1  1610612754         IND     1627783        Siakam        P. Siakam     -116       18            12     Missed            1                       
19  0022600381            31  PT09M20.00S       1  1610612757         POR     1642270       Clingan       D. Clingan        0        0             0                       0                       
20  0022600381            32  PT09M17.00S       1  1610612757         POR     1630166        Avdija        D. Avdija      -17       38             4       Made            1         4         8   
21  0022600381            34  PT09M01.00S       1  1610612754         IND     1629614      Nembhard      A. Nembhard     -128       45            14     Missed            1                       
22  0022600381            35  PT08M59.00S       1  1610612754         IND     1627826         Zubac         I. Zubac        0        0             0                       0                       
23  0022600381            36  PT08M58.00S       1  1610612754         IND     1627826         Zubac         I. Zubac       16        0             2     Missed            1                       
24  0022600381            36  PT08M58.00S       1  1610612757         POR     1642270       Clingan       D. Clingan        0        0             0                       0                       
25  0022600381            37  PT08M58.00S       1           0              1610612757                                       0        0             0                       0                       
26  0022600381            39  PT08M46.00S       1  1610612757         POR     1630166        Avdija        D. Avdija       -1       37             4       Made            1         4        10   
27  0022600381            41  PT08M36.00S       1  1610612754         IND     1627783        Siakam        P. Siakam      144      216            26     Missed            1                       
28  0022600381            42  PT08M33.00S       1  1610612757         POR     1630166        Avdija        D. Avdija        0        0             0                       0                       
29  0022600381            43  PT08M25.00S       1  1610612757         POR     1643257          Kent          J. Kent      241        8            24     Missed            1                       
30  0022600381            44  PT08M23.00S       1  1610612754         IND     1643552         Smith         B. Smith        0        0             0                       0                       
31  0022600381            45  PT08M20.00S       1  1610612754         IND     1643552         Smith         B. Smith        0        0             0                       0                       
32  0022600381            46  PT08M10.00S       1  1610612757         POR     1629630        Morant        J. Morant      -43       33             5       Made            1         4        12   
33  0022600381            47  PT07M53.00S       1  1610612754         IND     1630174       Nesmith       A. Nesmith       90       33            10       Made            1         6        12   
34  0022600381            48  PT07M33.00S       1  1610612757         POR     1641739        Camara        T. Camara     -243       23            24       Made            1         6        15   
35  0022600381            51  PT07M07.00S       1  1610612754         IND     1627783        Siakam        P. Siakam      -43      121            13       Made            1         8        15   
36  0022600381            56  PT06M57.00S       1  1610612754         IND     1643552         Smith         B. Smith        0        0             0                       0                       
37  0022600381            57  PT06M57.00S       1  1610612754         IND     1627783        Siakam        P. Siakam        0        0             0                       0                       
38  0022600381            58  PT06M57.00S       1  1610612754         IND     1629614      Nembhard      A. Nembhard        0        0             0                       0                       
39  0022600381            60  PT06M57.00S       1  1610612757         POR     1643257          Kent          J. Kent        0        0             0                       0                       
40  0022600381            61  PT06M47.00S       1  1610612757         POR     1641739        Camara        T. Camara       94      241            26       Made            1         8        18   
41  0022600381            63  PT06M18.00S       1  1610612754         IND     1627826         Zubac         I. Zubac       69       91            11       Made            1        10        18   
42  0022600381            65  PT05M59.00S       1  1610612757         POR     1630703     Henderson     S. Henderson      222       22             0     Missed            1                       
43  0022600381            66  PT05M57.00S       1  1610612754         IND      204456     McConnell     T. McConnell        0        0             0                       0                       
44  0022600381            67  PT05M52.00S       1  1610612757         POR     1629630        Morant        J. Morant        0        0             0                       0                       
45  0022600381            71  PT05M52.00S       1  1610612757         POR     1642270       Clingan       D. Clingan        0        0             0                       0                       
46  0022600381            72  PT05M52.00S       1  1610612757         POR     1630166        Avdija        D. Avdija        0        0             0                       0                       
47  0022600381            73  PT05M44.00S       1  1610612754         IND     1627826         Zubac         I. Zubac      -73       40             8     Missed            1                       
48  0022600381            74  PT05M43.00S       1  1610612757         POR     1641739        Camara        T. Camara        0        0             0                       0                       
49  0022600381            75  PT05M36.00S       1  1610612757         POR     1629057  Williams III  R. Williams III      -24       22             3       Made            1        10        20   

    pointsTotal location                                        description    actionType                            subType  videoAvailable  shotValue  actionId  
0             0                           Start of 1st Period (7:11 PM EST)        period                              start               1          0         1  
1             0        h           Jump Ball Zubac vs. Clingan: Tip to Kent     Jump Ball                                                  1          0         2  
2             0        v                      MISS Camara 26' 3PT Jump Shot   Missed Shot                          Jump Shot               1          3         3  
3             0        h                        Zubac REBOUND (Off:0 Def:1)       Rebound                            Unknown               1          0         4  
4             0        h                    Smith Bad Pass Turnover (P1.T1)      Turnover                           Bad Pass               1          0         5  
5             0        v                              Clingan STEAL (1 STL)                                                                1          0         6  
6             0        v                        MISS Kent 28' 3PT Jump Shot   Missed Shot                          Jump Shot               1          3         7  
7             0        v                              Trail Blazers Rebound       Rebound                            Unknown               1          0         8  
8             2        v                 Morant 12' Fadeaway Jumper (2 PTS)     Made Shot                 Fadeaway Jump Shot               1          2         9  
9             4        h  Nesmith 16' Pullup Jump Shot (2 PTS) (Smith 1 ...     Made Shot                   Pullup Jump shot               1          2        10  
10            6        v  Clingan 2' Cutting Layup Shot (2 PTS) (Morant ...     Made Shot                 Cutting Layup Shot               1          2        11  
11            0        h                    MISS Nembhard 29' 3PT Jump Shot   Missed Shot                          Jump Shot               1          3        12  
12            0        v                       Avdija REBOUND (Off:0 Def:1)       Rebound                            Unknown               1          0        13  
13            8        v  Clingan 1' Alley Oop Layup (4 PTS) (Avdija 1 AST)     Made Shot               Alley Oop Layup shot               1          2        14  
14            0        h           PACERS Timeout: Regular (Full 1 Short 0)       Timeout                            Regular               0          0        15  
15           10        h             Siakam 7' Turnaround Jump Shot (2 PTS)     Made Shot               Turnaround Jump Shot               1          2        16  
16            0        v                      Kent OFF.Foul (P1) (B.Nansel)          Foul                          Offensive               1          0        17  
17            0        v               Kent Offensive Foul Turnover (P1.T1)      Turnover            Offensive Foul Turnover               1          0        18  
18            0        h           MISS Siakam 12' Turnaround Fadeaway Shot   Missed Shot           Turnaround Fadeaway shot               1          2        19  
19            0        v                      Clingan REBOUND (Off:0 Def:1)       Rebound                            Unknown               1          0        20  
20           12        v  Avdija 4' Running Finger Roll Layup (2 PTS) (C...     Made Shot     Running Finger Roll Layup Shot               1          2        21  
21            0        h  MISS Nembhard 14' Driving Floating Bank Jump Shot   Missed Shot    Driving Floating Bank Jump Shot               1          2        22  
22            0        h                        Zubac REBOUND (Off:1 Def:1)       Rebound                            Unknown               1          0        23  
23            0        h                        MISS Zubac 2' Putback Layup   Missed Shot                 Putback Layup Shot               1          2        24  
24            0        v                              Clingan BLOCK (1 BLK)                                                                1          2        25  
25            0        v                              Trail Blazers Rebound       Rebound                            Unknown               0          0        26  
26           14        v  Avdija 4' Cutting Finger Roll Layup Shot (4 PT...     Made Shot     Cutting Finger Roll Layup Shot               1          2        27  
27            0        h                      MISS Siakam 26' 3PT Jump Shot   Missed Shot                          Jump Shot               1          3        28  
28            0        v                       Avdija REBOUND (Off:0 Def:2)       Rebound                            Unknown               1          0        29  
29            0        v                        MISS Kent 24' 3PT Jump Shot   Missed Shot                          Jump Shot               1          3        30  
30            0        h                        Smith REBOUND (Off:0 Def:1)       Rebound                            Unknown               1          0        31  
31            0        h  Smith Out of Bounds - Bad Pass Turnover Turnov...      Turnover  Out of Bounds - Bad Pass Turnover               1          0        32  
32           16        v        Morant 5' Driving Finger Roll Layup (4 PTS)     Made Shot     Driving Finger Roll Layup Shot               1          2        33  
33           18        h  Nesmith 10' Driving Floating Bank Jump Shot (4...     Made Shot    Driving Floating Bank Jump Shot               1          2        34  
34           21        v    Camara 24' 3PT Jump Shot (3 PTS) (Avdija 2 AST)     Made Shot                          Jump Shot               1          3        35  
35           23        h                 Siakam 13' Fadeaway Jumper (4 PTS)     Made Shot                 Fadeaway Jump Shot               1          2        36  
36            0        h                              SUB: Toppin FOR Smith  Substitution                                                  0          0        37  
37            0        h                          SUB: Oubre Jr. FOR Siakam  Substitution                                                  0          0        38  
38            0        h                        SUB: McConnell FOR Nembhard  Substitution                                                  0          0        39  
39            0        v                            SUB: Henderson FOR Kent  Substitution                                                  0          0        40  
40           26        v  Camara 26' 3PT Pullup Jump Shot (6 PTS) (Moran...     Made Shot                   Pullup Jump shot               1          3        41  
41           28        h  Zubac 11' Floating Jump Shot (2 PTS) (McConnel...     Made Shot                 Floating Jump shot               1          2        42  
42            0        v                       MISS Henderson 3PT Jump Shot   Missed Shot                          Jump Shot               1          3        43  
43            0        h                    McConnell REBOUND (Off:0 Def:1)       Rebound                            Unknown               1          0        44  
44            0        v                    Morant P.FOUL (P1.T1) (B.Forte)          Foul                           Personal               1          0        45  
45            0        v                      SUB: Williams III FOR Clingan  Substitution                                                  0          0        46  
46            0        v                            SUB: Cissoko FOR Avdija  Substitution                                                  0          0        47  
47            0        h            MISS Zubac 8' Turnaround Bank Hook Shot   Missed Shot          Turnaround Bank Hook Shot               1          2        48  
48            0        v                       Camara REBOUND (Off:0 Def:1)       Rebound                            Unknown               1          0        49  
49           30        v  Williams III 3' Alley Oop Dunk (2 PTS) (Morant...     Made Shot                Alley Oop Dunk Shot               1          2        50  
****************************************************************************************************
"""

