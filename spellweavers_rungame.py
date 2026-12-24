import argparse
from pathlib import Path

from spellweavers.engine import match_process_json

if __name__ == '__main__':
    DEFAULT_MATCH_ID = 123456

    supported_locales = ['en']

    available_spellbooks = {
        1: {'code': 'Warlocks', 'title': "RavenBlack's Warlocks - ParaFC Maladroit"},
        2: {'code': 'Spellbinder', 'title': "Bartle's Spellbinder - Original Ruleset"},
    }

    match_players_init_template: dict[int, list[dict[str, str | int]]] = {
        2: [
            {'player_id': 2, 'player_name': 'TestWarlock', 'gender': 1, 'team_id': 1, 'lang': 'en'},
            {'player_id': 3, 'player_name': 'TestFoe', 'gender': 0, 'team_id': 2, 'lang': 'en'},
        ],
        3: [
            {'player_id': 2, 'player_name': 'TestWarlock', 'gender': 1, 'team_id': 1, 'lang': 'en'},
            {'player_id': 3, 'player_name': 'TestFoe', 'gender': 0, 'team_id': 2, 'lang': 'en'},
            {'player_id': 4, 'player_name': 'TestFoe2', 'gender': 2, 'team_id': 3, 'lang': 'en'},
        ],
        4: [
            {'player_id': 2, 'player_name': 'TestWarlock', 'gender': 1, 'team_id': 1, 'lang': 'en'},
            {'player_id': 3, 'player_name': 'TestFoe', 'gender': 0, 'team_id': 2, 'lang': 'en'},
            {'player_id': 4, 'player_name': 'TestAlly', 'gender': 2, 'team_id': 1, 'lang': 'en'},
            {'player_id': 5, 'player_name': 'TestFoe2', 'gender': 2, 'team_id': 2, 'lang': 'en'},
        ],
    }

    parser = argparse.ArgumentParser(description='Play one game from a JSON file with orders and print its log.')
    parser.add_argument('-f', required=True, metavar='FILE', help='JSON file with orders')
    parser.add_argument(
        '-s',
        type=int,
        default=1,
        choices=available_spellbooks,
        help='ruleset: 1 Warlocks, 2 Spellbinder (default: %(default)s)',
    )
    parser.add_argument(
        '-p',
        type=int,
        default=2,
        choices=match_players_init_template,
        help='number of players (default: %(default)s)',
    )
    parser.add_argument(
        '-pov',
        type=int,
        default=-1,
        metavar='ID',
        help='whose view of the log to print: a participant ID, 0 for the common view, '
        '-1 to see everything (default: %(default)s)',
    )
    parser.add_argument(
        '-m',
        type=int,
        default=DEFAULT_MATCH_ID,
        metavar='MATCH_ID',
        help='match ID, the same as in the orders (default: %(default)s)',
    )
    parser.add_argument('-seed', type=int, help='seed for random decisions (default: none)')
    parser.add_argument('-l', default='en', choices=supported_locales, help='language (default: %(default)s)')
    parser.add_argument('-silent', type=int, default=0, choices=[0, 1], help='1 prints nothing (default: %(default)s)')
    args = parser.parse_args()

    if not Path(args.f).is_file():
        parser.error(f'file not found: {args.f}')
    if args.pov not in range(-1, args.p + 1):
        parser.error(f'argument -pov: must be from -1 to {args.p}, the number of players')

    spellbook_code = available_spellbooks[args.s]['code']
    match_players_init = match_players_init_template[args.p]

    match_data = match_process_json(args.m, spellbook_code, match_players_init, args.f, args.seed)

    match_data.match_init_output(spellbook_code, args.l)
    match_data.log_match_history(args.pov)
    match_data.log_actor_statuses(args.pov)

    if not args.silent:
        for ss in match_data.log:
            print(ss)
