"""
Builds the matched-pair dataset from the raw replication package.

Besides the durations used by the confirmatory analysis, each pair gets the
columns needed by the checks added in PROTOCOL.md, Amendment 2: the commit
counts of both members (to check the matching rule), the month each member
entered the project (to measure follow-up time) and anonymous person codes
(to resample clusters of dependent pairs).
"""

# --- IMPORTS ---
from pathlib import Path

import json
import pandas as pd


# --- GLOBALS ---
# input and output files, resolved from the repository root
REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = REPO_ROOT / 'data' / 'raw'
PROFILES_FILE = RAW_DIR / 'activity_profiles.json'
EVENT_FILE = RAW_DIR / 'event_contributors.csv'
ORGANIC_FILE = RAW_DIR / 'organic_contributors.csv'
TIMESERIES_FILE = RAW_DIR / 'contribution_index_timeseries.json'
PAIRS_FILE = REPO_ROOT / 'data' / 'processed' / 'pairs.csv'

# position of the activity duration (months) inside raw_dims
DURATION_INDEX = 4

# an organic contributor's id is its event pair's id plus this suffix
ORGANIC_SUFFIX = '__organic'

# whether each event comes with a mentor
MENTORSHIP_BY_EVENT = {
    'gsoc': True,
    'lfx': True,
    'hacktoberfest': False,
    '24pr': False,
}

# matching rule stated by the original study: organic commits in
# [0.5, 1.5] times the event member's commits
COMMIT_RATIO_RANGE = (0.5, 1.5)

# sizes the dataset must have, as reported by the replication package
EXPECTED_PAIRS = 2001
EXPECTED_REPOS = 330
EXPECTED_PAIRS_BY_EVENT = {
    'gsoc': 739,
    '24pr': 576,
    'hacktoberfest': 516,
    'lfx': 170,
}

# columns of pairs.csv, in order (the first eight are the original ones)
PAIR_COLUMNS = [
    'pair_id',
    'repo',
    'event_type',
    'mentorship',
    'duration_event',
    'duration_organic',
    'D',
    'self_matched',
    'commits_event',
    'commits_organic',
    'within_commit_rule',
    'start_event',
    'start_organic',
    'active_months_event',
    'active_months_organic',
    'person_event',
    'person_organic',
    'email_has_username',
]


# --- CODE ---
def load_profiles(path: Path) -> pd.DataFrame:
    """
    Load one row per contributor with the fields the pairing needs.

    :param path: Path to activity_profiles.json.

    :return: The contributor profiles.
    """
    # read the raw profiles
    with path.open(encoding='utf-8') as file:
        records = json.load(file)

    # keep only the fields used, pulling the duration out of raw_dims
    return pd.DataFrame(
        [
            {
                'contributor_id': record['contributor_id'],
                'contributor_type': record['contributor_type'],
                'event_type': record['event_type'],
                'repo': record['repo'],
                'username': record['username'],
                'duration': record['raw_dims'][DURATION_INDEX],
            }
            for record in records
        ]
    )


def load_windows(path: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Load the first month, span and active months of each contributor.

    The monthly series cover most, not all, contributors. Event members are
    keyed by (username, repo) and organic members by (email, repo); keys
    that appear more than once are dropped, since they cannot be assigned.

    :param path: Path to contribution_index_timeseries.json.

    :return: The event windows and the organic windows (first month, span
        in months and number of months with some activity).
    """
    with path.open(encoding='utf-8') as file:
        series = json.load(file)

    windows = {}
    for group, key in (('event', 'username'), ('organic', 'email')):
        frame = pd.DataFrame(
            [
                {
                    'key': str(record[key]).lower(),
                    'repo': record['repo'],
                    'start': record['start'],
                    'span': record['length'],
                    'active': sum(value > 0 for value in record['ci']),
                }
                for record in series[group]
            ]
        )
        windows[group] = frame.drop_duplicates(['key', 'repo'], keep=False)

    return windows['event'], windows['organic']


def person_codes(keys: pd.Series, prefix: str) -> pd.Series:
    """
    Replace identities by anonymous, deterministic codes.

    :param keys: One identity per row (username or email), lower case.
    :param prefix: Letter that starts every code.

    :return: Codes such as E0001, the same code for the same identity.
    """
    ordered = sorted(keys.dropna().unique())
    code_of = {key: f'{prefix}{i + 1:04d}' for i, key in enumerate(ordered)}
    return keys.map(code_of)


def build_pairs(
    profiles: pd.DataFrame,
    organic_info: pd.DataFrame,
    event_windows: pd.DataFrame,
    organic_windows: pd.DataFrame,
) -> pd.DataFrame:
    """
    Join each event contributor to its organic match, one row per pair.

    :param profiles: The contributor profiles.
    :param organic_info: organic_contributors.csv (emails and commit counts).
    :param event_windows: First month and span of event members.
    :param organic_windows: First month and span of organic members.

    :return: The pairs, sorted by pair_id.
    """
    # the pair id is the event contributor's id
    profiles = profiles.assign(
        pair_id=profiles['contributor_id'].str.removesuffix(ORGANIC_SUFFIX)
    )
    events = profiles[profiles['contributor_type'] == 'event']
    organics = profiles[profiles['contributor_type'] == 'organic']

    # join both members; an unmatched member is kept, with a missing duration
    columns = ['pair_id', 'repo', 'username', 'duration']
    pairs = events[[*columns, 'event_type']].merge(
        organics[columns],
        on='pair_id',
        how='outer',
        suffixes=('_event', '_organic'),
    )

    # derive the mentorship flag and the paired difference
    pairs['mentorship'] = pairs['event_type'].map(MENTORSHIP_BY_EVENT)
    pairs['D'] = pairs['duration_event'] - pairs['duration_organic']

    # both members are the same github account (protocol amendment 1)
    usernames = pairs[['username_event', 'username_organic']]
    usernames = usernames.apply(lambda column: column.str.lower())
    pairs['self_matched'] = (
        usernames['username_event'] == usernames['username_organic']
    )
    pairs = pairs.rename(columns={'repo_event': 'repo'})

    # commit counts of both members and the matching rule (amendment 2)
    info = organic_info.set_index('matched_event_contribution_id')
    pairs['commits_event'] = pairs['pair_id'].map(info['event_commits'])
    pairs['commits_organic'] = pairs['pair_id'].map(info['commit_count'])
    ratio = pairs['commits_organic'] / pairs['commits_event']
    low, high = COMMIT_RATIO_RANGE
    pairs['within_commit_rule'] = ratio.between(low, high)

    # first month of each member, kept only when the monthly series spans
    # exactly the duration in raw_dims, so both sources agree (amendment 2)
    # (one organic member has no email: its own id stands in for it)
    pairs['key_event'] = usernames['username_event']
    pairs['key_organic'] = (
        pairs['pair_id']
        .map(info['email'])
        .str.lower()
        .fillna('id:' + pairs['pair_id'] + ORGANIC_SUFFIX)
    )
    for member, windows in (
        ('event', event_windows),
        ('organic', organic_windows),
    ):
        window = pairs[[f'key_{member}', 'repo']].merge(
            windows,
            left_on=[f'key_{member}', 'repo'],
            right_on=['key', 'repo'],
            how='left',
        )
        agrees = window['span'].to_numpy() == pairs[f'duration_{member}']
        pairs[f'start_{member}'] = window['start'].where(agrees).to_numpy()
        pairs[f'active_months_{member}'] = (
            window['active'].where(agrees).astype('Int64').to_numpy()
        )

    # organic email that contains the event username: a possible
    # self-match the username comparison could not see (reported only)
    pairs['email_has_username'] = [
        len(user) >= 4 and user in email and not same
        for user, email, same in zip(
            pairs['key_event'], pairs['key_organic'], pairs['self_matched']
        )
    ]

    # anonymous codes, so dependent pairs can be resampled together
    pairs['person_event'] = person_codes(pairs['key_event'], 'E')
    pairs['person_organic'] = person_codes(pairs['key_organic'], 'O')

    return pairs.sort_values('pair_id').reset_index(drop=True)


def validate_pairs(
    pairs: pd.DataFrame,
    profiles: pd.DataFrame,
    events: pd.DataFrame,
) -> None:
    """
    Check the pairs against the design and print the result of each check.

    :param pairs: The pairs built by build_pairs.
    :param profiles: The contributor profiles the pairs came from.
    :param events: event_contributors.csv.

    :raises AssertionError: Listing every check that failed.

    :return: None.
    """
    durations = pairs[['duration_event', 'duration_organic']]
    integer = all(pd.api.types.is_integer_dtype(d) for d in durations.dtypes)
    counts = pairs['event_type'].value_counts().to_dict()
    repos = pairs['repo'].nunique()
    event_commits = pairs['pair_id'].map(
        events.set_index('contribution_id')['commit_count']
    )

    # each check, mapped to whether it passed
    checks = {
        f'{EXPECTED_PAIRS} pairs (found {len(pairs)})': (
            len(pairs) == EXPECTED_PAIRS
        ),
        'every contributor is in a pair': len(profiles) == 2 * len(pairs),
        'no duplicated pair ids': not pairs['pair_id'].duplicated().any(),
        'no missing durations': not durations.isna().any(axis=None),
        'durations are whole months >= 1': (
            integer and (durations >= 1).all(axis=None)
        ),
        f'{EXPECTED_REPOS} repos (found {repos})': repos == EXPECTED_REPOS,
        'both members of each pair in the same repo': (
            pairs['repo'] == pairs['repo_organic']
        ).all(),
        'mentorship known for every event': pairs['mentorship'].notna().all(),
        f'pairs per event: {counts}': counts == EXPECTED_PAIRS_BY_EVENT,
        'commit counts known for every pair': (
            pairs[['commits_event', 'commits_organic']].notna().all(axis=None)
        ),
        'event commits agree in both raw files': (
            event_commits == pairs['commits_event']
        ).all(),
        'every member has a person code': (
            pairs[['person_event', 'person_organic']].notna().all(axis=None)
        ),
    }

    # print every check, then fail listing the ones that did not pass
    status = {True: 'ok', False: 'FAIL'}
    for check, passed in checks.items():
        print(f'  [{status[bool(passed)]}] {check}')

    failed = [check for check, passed in checks.items() if not passed]
    assert not failed, f'Failed checks: {failed}'


def main() -> None:
    """
    Build, validate and save the pairs.

    :return: None.
    """
    # load the raw files
    profiles = load_profiles(PROFILES_FILE)
    events = pd.read_csv(EVENT_FILE)
    organic_info = pd.read_csv(ORGANIC_FILE)
    event_windows, organic_windows = load_windows(TIMESERIES_FILE)
    print(
        f'Loaded {len(profiles)} contributor profiles from '
        f'{PROFILES_FILE.relative_to(REPO_ROOT)}'
    )

    # pair and validate
    pairs = build_pairs(profiles, organic_info, event_windows, organic_windows)
    validate_pairs(pairs, profiles, events)
    print('All validations passed.')

    # self-matched pairs are left out of the primary analysis
    self_matched = int(pairs['self_matched'].sum())
    print(
        f'Self-matched pairs: {self_matched} '
        f'(primary analysis keeps {len(pairs) - self_matched})'
    )

    # what the amendment 2 columns cover
    primary = pairs[~pairs['self_matched']]
    dated = primary[['start_event', 'start_organic']].notna().all(axis=1)
    print(
        f'Primary pairs outside the commit rule: '
        f'{int((~primary["within_commit_rule"]).sum())}; '
        f'with the entry month of both members: {int(dated.sum())}'
    )

    # save with fixed line endings, so the output is byte-identical everywhere
    PAIRS_FILE.parent.mkdir(parents=True, exist_ok=True)
    pairs[PAIR_COLUMNS].to_csv(PAIRS_FILE, index=False, lineterminator='\n')
    print(f'Wrote {PAIRS_FILE.relative_to(REPO_ROOT)}')


if __name__ == '__main__':
    main()
