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


MODULE_NAMES = ['ipaddress']

def chain_0(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_address(fuzz_input)
    except IGNORE:
        pass

def chain_3(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_network(fuzz_input)
    except IGNORE:
        pass

def chain_6(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_interface(fuzz_input)
    except IGNORE:
        pass

def chain_8(data):
    fuzz_input = decode('int', data)
    try:
        import ipaddress
        result0 = ipaddress.v4_int_to_packed(fuzz_input)
    except IGNORE:
        pass

def chain_9(data):
    fuzz_input = decode('int', data)
    try:
        import ipaddress
        result0 = ipaddress.v6_int_to_packed(fuzz_input)
    except IGNORE:
        pass

def chain_12(data):
    fuzz_input = decode('int', data)
    try:
        import ipaddress
        arg0 = 791
        result0 = ipaddress._count_righthand_zero_bits(fuzz_input, arg0)
    except IGNORE:
        pass

def chain_23(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        arg0 = 1
        obj0 = ipaddress.IPv4Interface(arg0)
        result0 = obj0.__eq__(fuzz_input)
    except IGNORE:
        pass

def chain_41(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv6Network(fuzz_input)
    except IGNORE:
        pass

def chain_46(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_address(fuzz_input)
        result1 = ipaddress.get_mixed_type_key(result0)
    except IGNORE:
        pass

def chain_49(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_address(fuzz_input)
        obj0 = ipaddress._BaseNetwork()
        result1 = obj0.__lt__(result0)
    except IGNORE:
        pass

def chain_50(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_address(fuzz_input)
        obj0 = ipaddress._BaseNetwork()
        result1 = obj0.__eq__(result0)
    except IGNORE:
        pass

def chain_142(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_network(fuzz_input)
        result1 = ipaddress._split_optional_netmask(result0)
    except IGNORE:
        pass

def chain_143(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_network(fuzz_input)
        result1 = ipaddress.get_mixed_type_key(result0)
    except IGNORE:
        pass

def chain_146(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_network(fuzz_input)
        obj0 = ipaddress._BaseAddress()
        result1 = obj0.__lt__(result0)
    except IGNORE:
        pass

def chain_188(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_network(fuzz_input)
        result1 = ipaddress.get_mixed_type_key(fuzz_input)
    except IGNORE:
        pass

def chain_278(data):
    fuzz_input = decode('bool', data)
    try:
        import ipaddress
        arg0 = '2001:658:22a:cafe:200::1/64'
        result0 = ipaddress.ip_network(arg0, fuzz_input)
        obj0 = ipaddress._BaseAddress()
        result1 = obj0.__lt__(result0)
    except IGNORE:
        pass

def chain_295(data):
    fuzz_input = decode('bool', data)
    try:
        import ipaddress
        arg0 = '1.1.1.1/24'
        result0 = ipaddress.ip_network(arg0, fuzz_input)
        result1 = ipaddress.get_mixed_type_key(result0)
    except IGNORE:
        pass

def chain_340(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_interface(fuzz_input)
        result1 = ipaddress._split_optional_netmask(result0)
    except IGNORE:
        pass

def chain_434(data):
    fuzz_input = decode('int', data)
    try:
        import ipaddress
        result0 = ipaddress.v4_int_to_packed(fuzz_input)
        result1 = ipaddress.ip_address(result0)
    except IGNORE:
        pass

def chain_453(data):
    fuzz_input = decode('int', data)
    try:
        import ipaddress
        result0 = ipaddress.v6_int_to_packed(fuzz_input)
        result1 = ipaddress.ip_address(result0)
    except IGNORE:
        pass

def chain_566(data):
    fuzz_input = decode('int', data)
    try:
        import ipaddress
        arg0 = -276
        result0 = ipaddress._count_righthand_zero_bits(fuzz_input, arg0)
        obj0 = ipaddress._IPAddressBase()
        result1 = obj0._report_invalid_netmask(result0)
    except IGNORE:
        pass

def chain_684(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.packed()
    except IGNORE:
        pass

def chain_685(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.is_reserved()
    except IGNORE:
        pass

def chain_686(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.is_private()
    except IGNORE:
        pass

def chain_687(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.is_global()
    except IGNORE:
        pass

def chain_688(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.is_multicast()
    except IGNORE:
        pass

def chain_689(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.is_unspecified()
    except IGNORE:
        pass

def chain_690(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.is_loopback()
    except IGNORE:
        pass

def chain_691(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Address(fuzz_input)
        result0 = obj0.is_link_local()
    except IGNORE:
        pass

def chain_776(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Interface(fuzz_input)
        result0 = obj0.__lt__(fuzz_input)
    except IGNORE:
        pass

def chain_781(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Interface(fuzz_input)
        result0 = obj0.hostmask()
    except IGNORE:
        pass

def chain_785(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Interface(fuzz_input)
        result0 = obj0.__hash__()
    except IGNORE:
        pass

def chain_786(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Interface(fuzz_input)
        result0 = obj0.ip()
    except IGNORE:
        pass

def chain_787(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Interface(fuzz_input)
        result0 = obj0.with_prefixlen()
    except IGNORE:
        pass

def chain_788(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Interface(fuzz_input)
        result0 = obj0.with_netmask()
    except IGNORE:
        pass

def chain_789(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Interface(fuzz_input)
        result0 = obj0.with_hostmask()
    except IGNORE:
        pass

def chain_929(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        arg0 = '10.1.1.0/26'
        obj0 = ipaddress.IPv4Interface(arg0)
        result0 = obj0.__eq__(fuzz_input)
        result1 = obj0.__lt__(fuzz_input)
    except IGNORE:
        pass

def chain_975(data):
    fuzz_input = decode('float', data)
    try:
        import ipaddress
        obj0 = ipaddress.IPv4Network(fuzz_input)
        result0 = obj0.is_global()
    except IGNORE:
        pass

CHAINS = [chain_0, chain_3, chain_6, chain_8, chain_9, chain_12, chain_23, chain_41, chain_46, chain_49, chain_50, chain_142, chain_143, chain_146, chain_188, chain_278, chain_295, chain_340, chain_434, chain_453, chain_566, chain_684, chain_685, chain_686, chain_687, chain_688, chain_689, chain_690, chain_691, chain_776, chain_781, chain_785, chain_786, chain_787, chain_788, chain_789, chain_929, chain_975]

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
    ids = list(range(len(CHAINS)))
    current = random.choice(ids)
    budget = 5
    tried = set()
    while True:
        proc = subprocess.run(
            [sys.executable, __file__, f"--chain={current}",
             f"-max_total_time={budget}"],
            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
        )
        covs = [int(n) for n in re.findall(rb"cov:\s*(\d+)", proc.stderr)]
        if not covs:
            break
        start, end = covs[0], covs[-1]
        print(f"chain {current}: cov {start} -> {end}, budget {budget}", flush=True)
        if end > start:
            budget = min(budget * 2, 30)
        else:
            tried.add(current)
            rest = [c for c in ids if c not in tried]
            if not rest:
                tried.clear()
                rest = ids[:]
            current = random.choice(rest)
            budget = 5
