

from __future__ import annotations
import hashlib
import pickle
import time
from nba_api.stats.library.http import NBAStatsHTTP
from fake_useragent import UserAgent
from diskcache import Cache


cache = Cache('./nba_cache')


DECODO_USR = 'sp7xk1q0gg'
DECODO_PWD = 'yc75y_hYw2wcGcYUo1'


def get_proxy():
    return f"http://{DECODO_USR}:{DECODO_PWD}@dc.decodo.com:10000"  # port 10000 rotating proxy


def get_headers():
    headers = NBAStatsHTTP.headers.copy()
    headers['User-Agent'] = UserAgent().random
    return headers


def cached_nba_request(
    endpoint_class,
    retries: int = 3,
    retry_delay: int = 2,
    backoff: int = 2,
    timeout: int = 30,
    headers: [dict | None] = None,
    proxy: [str | list | None] = None,
    ttl: [int | None] = 30 * 24 * 3600,
    force_refresh: bool = False,
    no_store: bool = False,
    **kwargs
):
    """

    A generic helper for executing `nba_api` endpoint requests with
    caching, configurable TTL, custom HTTP headers, proxy support, and automatic retries.


    endpoint_class: (required): The `nba_api` endpoint class to execute (e.g. `BoxScoreTraditionalV3`, `LeagueGameFinder`)
    ttl: (int, optional): Cache lifetime in seconds. Set to `None` to never expire.
    retries: (int): Number of retry attempts after the initial request fails.
    retry_delay: (int): Initial delay between retries, in seconds.
    backoff: (int): Exponential backoff multiplier. Each subsequent retry waits longer than the previous one.
    headers: (dict, optional): Optional dictionary of custom HTTP headers, e.g. `User-Agent` or `Referer`.
    proxy (str|list, optional): HTTP/HTTPS proxy for requests. or False or "" to disable. Proxy format 'http://user:password@123.123.123.123:8080'
    force_refresh: (bool): If `True`, bypasses the cache and executes a new request. The result replaces the existing cached entry.
    **kwargs: Additional keyword arguments passed directly to the endpoint class.
        These should contain the endpoint-specific parameters, such as `game_id`, `season`, or `team_id`.

    Returns a tuple:

    (result, cached)

    - `result`: The instantiated `nba_api` endpoint object.
    - `cached`: A boolean indicating whether the result was retrieved from the cache (`True`) or fetched from the API (`False`).

    After all attempts fail, the last encountered exception is raised.
    """

    # Build request parameters
    params = {
        'endpoint': endpoint_class.__name__,
        'kwargs': kwargs,
    }

    cache_key = hashlib.md5(
        pickle.dumps(params, protocol=pickle.HIGHEST_PROTOCOL)
    ).hexdigest()

    # Check cache
    if not force_refresh:
        cached_result = cache.get(cache_key)

        if cached_result is not None:
            return cached_result, True

    # Request with retry
    last_exception = None

    for attempt in range(retries + 1):
        try:
            request_kwargs = {
                **kwargs,
                'timeout': timeout,
            }

            if headers is not None:
                request_kwargs['headers'] = headers

            if proxy is not None:
                request_kwargs['proxy'] = proxy

            result = endpoint_class(**request_kwargs)

            if not no_store:
                # Save to cache
                if ttl is None:
                    cache.set(cache_key, result)
                else:
                    cache.set(cache_key, result, expire=ttl)

            return result, False

        except Exception as exc:
            last_exception = exc

            if attempt < retries:
                delay = retry_delay * (backoff ** attempt)
                time.sleep(delay)

    raise last_exception


