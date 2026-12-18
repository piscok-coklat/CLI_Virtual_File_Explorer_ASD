# BAGIAN ZAIDAN ALFAIZ

import argparse

from btree import MIN_ORDER
from filesystem import DEFAULT_BTREE_ORDER, VirtualFileSystem

EXIT_COMMAND = "exit"
RANGE_SEPARATOR = ".."


class UsageError(Exception):
    """ mencetak usage klo command gak sesuai """


def parse_tokens(line):
    return line.strip().split()


def parse_size_range(text):
    parts = text.split(RANGE_SEPARATOR)
    if len(parts) != 2:
        raise ValueError("range: <min>..<max>")
    return int(parts[0]), int(parts[1])


def cmd_mkdir(vfs, args):
    if len(args) != 1:
        raise UsageError()
    return vfs.mkdir(args[0])


def cmd_touch(vfs, args):
    if len(args) != 3 or args[1] != "--size":
        raise UsageError()
    try:
        size = int(args[2])
    except ValueError:
        return "Error: harus angka bulat."
    return vfs.touch(args[0], size)


def cmd_cd(vfs, args):
    if len(args) > 1:
        raise UsageError()
    return vfs.cd(args[0] if len(args) == 1 else "/")


def cmd_ls(vfs, args):
    if len(args) != 0:
        raise UsageError()
    return vfs.ls()


def cmd_stat(vfs, args):
    if len(args) != 1:
        raise UsageError()
    return vfs.stat(args[0])


def cmd_ln(vfs, args):
    if len(args) != 2:
        raise UsageError()
    return vfs.ln(args[0], args[1])


def cmd_tree(vfs, args):
    if args not in ([], ["--follow-links"]):
        raise UsageError()
    return vfs.tree(follow_links=(len(args) == 1))

def cmd_find(vfs, args):
    if len(args) != 2 or args[0] != "--size":
        raise UsageError()
    try:
        min_size, max_size = parse_size_range(args[1])
    except ValueError:
        return "error: format range harus angka"
    return vfs.find_by_size(min_size, max_size)


def cmd_rm(vfs, args):
    if len(args) != 1:
        raise UsageError()
    return vfs.rm(args[0])


def cmd_check(vfs, args):
    if len(args) != 0:
        raise UsageError()
    problems = vfs.check_consistency()
    if len(problems) == 0:
        return "data structure konsisten"
    return "\n".join(["ada masalah konsistensi:"] + [f"- {p}" for p in problems])

COMMANDS = (
    ("mkdir", cmd_mkdir, "mkdir     <name>"),
    ("touch", cmd_touch, "touch     <name> --size <n>"),
    ("cd", cmd_cd, "cd        <path>"),
    ("ls", cmd_ls, "ls"),
    ("stat", cmd_stat, "stat      <path>"),
    ("ln", cmd_ln, "ln        <target> <name>"),
    ("tree", cmd_tree, "tree      [--follow-links]"),
    ("find", cmd_find, "find      --size <min>..<max>"),
    ("rm", cmd_rm, "rm        <name>"),
    ("check", cmd_check, "check"),
)


def help_text():
    lines = ["Perintah tersedia:"]
    for _, _, usage in COMMANDS:
        lines.append(f"  {usage}")
    lines.append("  help")
    lines.append(f"  {EXIT_COMMAND}")
    return "\n".join(lines)


def run_line(vfs, line):
    tokens = parse_tokens(line)
    if len(tokens) == 0:
        return None

    name, args = tokens[0], tokens[1:]
    if name == "help":
        return help_text()

    for command_name, handler, usage in COMMANDS:
        if command_name == name:
            try:
                return handler(vfs, args)
            except UsageError:
                return f"Usage: {usage}"
    return f"Perintah '{name}' gak dikenali. Ketik 'help'."


def build_argument_parser():
    parser = argparse.ArgumentParser(description="CLI Virtual File Explorer")
    parser.add_argument(
        "--btree-order",
        type=int,
        default=DEFAULT_BTREE_ORDER,
        help=f"{MIN_ORDER} {DEFAULT_BTREE_ORDER})",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="cek konsistensi",
    )
    return parser


def main(argv=None):
    parser = build_argument_parser()
    options = parser.parse_args(argv)
    try:
        vfs = VirtualFileSystem(btree_order=options.btree_order)
    except ValueError as error:
        parser.error(str(error))

    print("=== CLI Virtual File Explorer ===")
    print(f"Ketik 'help' untuk daftar perintah, '{EXIT_COMMAND}' untuk keluar.\n")

    while True:
        try:
            raw = input(f"vfs:{vfs.cwd.get_full_path()}$ ")
        except (EOFError, KeyboardInterrupt):
            print("\nKeluar.")
            break

        if parse_tokens(raw) == [EXIT_COMMAND]:
            break

        output = run_line(vfs, raw)
        if output is not None:
            print(output)

        if options.verify:
            for problem in vfs.check_consistency():
                print(f"[VERIFY] {problem}")


if __name__ == "__main__":
    main()