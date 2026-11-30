"""Atheris harness: L1 driver + L2 worker."""
import sys
import re
import random
import subprocess
from pathlib import Path
import atheris

IGNORE = (ValueError, TypeError, AttributeError, OSError, LookupError,
          AssertionError, EOFError, ModuleNotFoundError, OverflowError,
          NameError, SyntaxError)


def decode(t, data):
    s = data.decode("utf-8", "replace")
    if s.startswith("%&$%"):
        s = s[4:].split("%&$%")[0]
    if t == "int":
        try:
            return int(s)
        except ValueError:
            return 0
    if t == "float":
        try:
            return float(s)
        except ValueError:
            return 0.0
    if t == "bool":
        return bool(s)
    return s


IGNORE_NAMES = {'AddressValueError', 'AttributeError', 'AssertionError', 'NotImplementedError', 'TypeError', 'ValueError', 'OverflowError', 'NetmaskValueError', 'IndexError'}


def ignored(e):
    cls = type(e)
    return (cls.__name__ in IGNORE_NAMES or
            f"{cls.__module__}.{cls.__name__}" in IGNORE_NAMES)


MODULE_NAMES = ['ipaddress']

def chain_0(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_address(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_3(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_network(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_6(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_interface(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_8(data):
    fuzz_input = decode('int', data)
    try:
        import ipaddress
        result0 = ipaddress.v4_int_to_packed(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_9(data):
    fuzz_input = decode('int', data)
    try:
        import ipaddress
        result0 = ipaddress.v6_int_to_packed(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_12(data):
    fuzz_input = decode('int', data)
    try:
        import ipaddress
        arg0 = 627
        result0 = ipaddress._count_righthand_zero_bits(fuzz_input, arg0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_34(data):
    fuzz_input = decode('int', data)
    try:
        import ipaddress
        arg0 = 1
        obj0 = ipaddress.IPv6Address(arg0)
        result0 = obj0.__eq__(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_40(data):
    fuzz_input = decode('int', data)
    try:
        import ipaddress
        arg0 = '::1%scope'
        obj0 = ipaddress.IPv6Interface(arg0)
        result0 = obj0.__eq__(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_41(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv6Network(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_46(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_address(fuzz_input)
        result1 = ipaddress.get_mixed_type_key(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_49(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_address(fuzz_input)
        obj0 = ipaddress._BaseNetwork()
        result1 = obj0.__lt__(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_50(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_address(fuzz_input)
        obj0 = ipaddress._BaseNetwork()
        result1 = obj0.__eq__(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_142(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_network(fuzz_input)
        result1 = ipaddress.get_mixed_type_key(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_144(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_network(fuzz_input)
        obj0 = ipaddress._BaseAddress()
        result1 = obj0.__lt__(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_157(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_network(fuzz_input)
        result1 = ipaddress._split_optional_netmask(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_188(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_network(fuzz_input)
        result1 = ipaddress.get_mixed_type_key(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_323(data):
    fuzz_input = decode('bool', data)
    try:
        import ipaddress
        arg0 = '1.1.1.1/16'
        result0 = ipaddress.ip_network(arg0, fuzz_input)
        obj0 = ipaddress._BaseAddress()
        result1 = obj0.__lt__(arg0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_340(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_interface(fuzz_input)
        result1 = ipaddress._split_optional_netmask(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_434(data):
    fuzz_input = decode('int', data)
    try:
        import ipaddress
        result0 = ipaddress.v4_int_to_packed(fuzz_input)
        result1 = ipaddress.ip_address(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_453(data):
    fuzz_input = decode('int', data)
    try:
        import ipaddress
        result0 = ipaddress.v6_int_to_packed(fuzz_input)
        result1 = ipaddress.ip_address(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_566(data):
    fuzz_input = decode('int', data)
    try:
        import ipaddress
        arg0 = -489
        result0 = ipaddress._count_righthand_zero_bits(fuzz_input, arg0)
        obj0 = ipaddress._IPAddressBase()
        result1 = obj0._report_invalid_netmask(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_684(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.packed()
    except Exception as e:
        if not ignored(e):
            raise

def chain_685(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.is_reserved()
    except Exception as e:
        if not ignored(e):
            raise

def chain_686(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.is_private()
    except Exception as e:
        if not ignored(e):
            raise

def chain_687(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.is_global()
    except Exception as e:
        if not ignored(e):
            raise

def chain_688(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.is_multicast()
    except Exception as e:
        if not ignored(e):
            raise

def chain_689(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.is_unspecified()
    except Exception as e:
        if not ignored(e):
            raise

def chain_690(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.is_loopback()
    except Exception as e:
        if not ignored(e):
            raise

def chain_691(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.is_link_local()
    except Exception as e:
        if not ignored(e):
            raise

def chain_775(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Interface(fuzz_input)
        result0 = obj0.__eq__(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_776(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Interface(fuzz_input)
        result0 = obj0.__lt__(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_781(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Interface(fuzz_input)
        result0 = obj0.hostmask()
    except Exception as e:
        if not ignored(e):
            raise

def chain_785(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Interface(fuzz_input)
        result0 = obj0.__hash__()
    except Exception as e:
        if not ignored(e):
            raise

def chain_786(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Interface(fuzz_input)
        result0 = obj0.ip()
    except Exception as e:
        if not ignored(e):
            raise

def chain_787(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Interface(fuzz_input)
        result0 = obj0.with_prefixlen()
    except Exception as e:
        if not ignored(e):
            raise

def chain_788(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Interface(fuzz_input)
        result0 = obj0.with_netmask()
    except Exception as e:
        if not ignored(e):
            raise

def chain_789(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Interface(fuzz_input)
        result0 = obj0.with_hostmask()
    except Exception as e:
        if not ignored(e):
            raise

def chain_901(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        arg0 = 1
        obj0 = ipaddress.IPv4Interface(arg0)
        result0 = obj0.__eq__(fuzz_input)
        result1 = obj0.__str__()
    except Exception as e:
        if not ignored(e):
            raise

def chain_975(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Network(fuzz_input)
        result0 = obj0.is_global()
    except Exception as e:
        if not ignored(e):
            raise

CHAINS = {0: chain_0, 3: chain_3, 6: chain_6, 8: chain_8, 9: chain_9, 12: chain_12, 34: chain_34, 40: chain_40, 41: chain_41, 46: chain_46, 49: chain_49, 50: chain_50, 142: chain_142, 144: chain_144, 157: chain_157, 188: chain_188, 323: chain_323, 340: chain_340, 434: chain_434, 453: chain_453, 566: chain_566, 684: chain_684, 685: chain_685, 686: chain_686, 687: chain_687, 688: chain_688, 689: chain_689, 690: chain_690, 691: chain_691, 775: chain_775, 776: chain_776, 781: chain_781, 785: chain_785, 786: chain_786, 787: chain_787, 788: chain_788, 789: chain_789, 901: chain_901, 975: chain_975}

if any(a.startswith("--chain=") for a in sys.argv):
    sys.path.insert(0, str(Path("cpython/Lib").resolve()))
    with atheris.instrument_imports():
        for m in MODULE_NAMES:
            __import__(m)
    index = int(next(a for a in sys.argv if a.startswith("--chain=")).split("=")[1])
    argv = [a for a in sys.argv if not a.startswith("--chain=")]

    def TestOneInput(data):
        CHAINS[index](data)

    atheris.Setup(argv, TestOneInput)
    atheris.Fuzz()
else:
    ids = list(CHAINS)
    if not ids:
        sys.exit("no valid chains")
    current = random.choice(ids)
    budget = 5
    tried = set()
    crashed = set()
    while True:
        proc = subprocess.run(
            [sys.executable, __file__, f"--chain={current}",
             f"-max_total_time={budget}"],
            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
        )
        if proc.returncode != 0:
            arts = list(Path(".").glob("crash-*")) + list(Path(".").glob("oom-*"))
            art = arts[-1].name if arts else "n/a"
            print(f"chain {current}: CRASH rc={proc.returncode} artifact={art}",
                  flush=True)
            crashed.add(current)
            rest = [c for c in ids if c not in tried and c not in crashed]
            if not rest:
                rest = [c for c in ids if c not in crashed]
            if not rest:
                sys.exit("all chains crashed")
            current = random.choice(rest)
            budget = 5
            continue
        covs = [int(n) for n in re.findall(rb"cov:\s*(\d+)", proc.stderr)]
        if not covs:
            tried.add(current)
            rest = [c for c in ids if c not in tried and c not in crashed]
            if not rest:
                tried.clear()
                rest = [c for c in ids if c not in crashed]
            if not rest:
                sys.exit("all chains exhausted")
            current = random.choice(rest)
            budget = 5
            continue
        start, end = covs[0], covs[-1]
        print(f"chain {current}: cov {start} -> {end}, budget {budget}", flush=True)
        if end > start:
            budget = min(budget * 2, 30)
        else:
            tried.add(current)
            rest = [c for c in ids if c not in tried and c not in crashed]
            if not rest:
                tried.clear()
                rest = [c for c in ids if c not in crashed]
            if not rest:
                sys.exit("all chains exhausted")
            current = random.choice(rest)
            budget = 5
