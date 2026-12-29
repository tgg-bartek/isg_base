


import pandas as pd

from nba_api_fetcher.http import cached_nba_request, get_proxy, get_headers
from nba_api_fetcher.common import print_separator

from nba_api.stats.endpoints import (
	scheduleleaguev2
)

pd.set_option('display.max_columns', 100)
pd.set_option('display.width', 175)


result, cached = cached_nba_request(
    scheduleleaguev2.ScheduleLeagueV2,
    season='2025-26',
	league_id='00',
    proxy=get_proxy(),
    headers=get_headers(),
    ttl=3600,   # 1 hour
    no_store=False

)


fixtures_df = result.season_games.get_data_frame()
print(fixtures_df[:3])

