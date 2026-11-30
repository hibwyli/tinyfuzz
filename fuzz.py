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


IGNORE_NAMES = {'AssertionError', 'v', 'ftplib.all_errors', 'exceptions.CancelledError', 'FormatError', 'UnsupportedOperation', 'IndentationError', 'defect', 'Fault', 'ArgumentError', 're.error', 'TruncatedHeaderError', 'UnknownProtocol', 'error_temp', 'NNTPError', 'a_s.all_defects', 'DistutilsPlatformError', 'socket.gaierror', 'exc.with_traceback', 'expat.error', 'CertificateError', 'DistutilsExecError', 'IncompleteRead', 'exceptions.IncompleteReadError', 'errors.HeaderParseError', 'MemoryError', 'AddressValueError', 'SMTPAuthenticationError', 'UnicodeError', 'DistutilsGetoptError', 'errors.MultipartConversionError', 'error_perm', 'CCompilerError', 'QueueFull', 'ftperrors', 'e', 'SMTPDataError', 'UnicodeDecodeError', 'TokenError', 'ConversionError', 'RegError', 'RuntimeError', 'CompressionError', 'http.client.HTTPException', 'typ', 'UnicodeEncodeError', 'ZoneInfoNotFoundError', '_GiveupOnFastCopy', 'xml.dom.InvalidCharacterErr', 'TarError', 'InterruptedError', 'err', 'tokenize.TokenError', 'http.client.RemoteDisconnected', 'self.abort', 'xml.dom.NoModificationAllowedErr', 'QueueEmpty', 'CannotSendRequest', 'SAXNotRecognizedException', '_reraised_exceptions', 'PermissionError', 'SMTPHeloError', 'ImportError', 'self._error', 'OptionValueError', 'KeyError', 'xml.dom.HierarchyRequestErr', 'struct.error', 'DuplicateOptionError', 'NotConnected', 'SameFileError', 'SMTPRecipientsRefused', 'BadZipFile', 'Exception', 'ChildProcessError', 'py_exc', 'val', 'exceptions.SendfileNotAvailableError', 'last_exception', 'EOFError', 'EmptyHeaderError', 'ParseEscape', 'ZipImportError', 'LookupError', 'SpecialFileError', 'socket.timeout', 'self._exception', 'DistutilsByteCompileError', 'http.client.LineTooLong', 'PyCompileError', 'xml.dom.IndexSizeErr', 'KeyboardInterrupt', 'BdbQuit', 'xml.dom.NotFoundErr', 'SMTPConnectError', 'xml.dom.WrongDocumentErr', 'error_proto', 'Full', 'SMTPException', 'EOFHeaderError', 'ModuleNotFoundError', 'SMTPServerDisconnected', 'io.UnsupportedOperation', 'Verbose', 'message', 'BlockingIOError', 'NotEmptyError', 'SSLError', 'StatisticsError', 'self._trailing_error', 'SMTPResponseException', 'DistutilsFileError', 're', 'IMAP4.error', 'SystemExit', 'InterpolationMissingOptionError', 'exceptions.TimeoutError', 'Error', 'FileExistsError', 'StopIteration', 'DistutilsModuleError', 'NannyNag', 'ftplib.error_perm', 'LargeZipFile', 'exc', 'timeout', 'HeaderParseError', 'URLError', 'UnknownFileError', 'InterpolationDepthError', '_InvalidEwError', 'termios.error', 'SAXNotSupportedException', 'DistutilsSetupError', 'NoSuchMailboxError', 'ContentTooShortError', 'InvalidFileException', 'BaseException', 'NNTPPermanentError', 'getopt.GetoptError', '_GiveupOnSendfile', 'event', 'RecursionError', 'CannotSendHeader', 'NotImplementedError', 'LibError', 'ProtocolError', 'ValueError', 'source.error', 'exc_info', 'OSError', 'AttributeError', 'SAXReaderNotAvailable', 'IndexError', 'ExtractError', 'JSONDecodeError', 'DistutilsError', 'getopt.error', 'ResponseError', 'LinkError', 'socket.error', 'OverflowError', 'DistutilsInternalError', 'uu.Error', 'TypeError', 'urllib.error.HTTPError', 'binascii.Error', 'FileNotFoundError', 'SMTPNotSupportedError', 'exceptions.LimitOverrunError', 'LZMAError', 'symlink_exception', 'xml.dom.InuseAttributeErr', 'BrokenPipeError', 'StopAsyncIteration', 'SyntaxError', 'NNTPDataError', 'xml.dom.NamespaceErr', 'CookieError', 'dat', 'NNTPReplyError', 'SubsequentHeaderError', 'error', 'exception', 'DistutilsArgError', 'InvalidHeaderError', 'py_compile.PyCompileError', 'GetoptError', 'ExternalClashError', 'ZeroDivisionError', 'IllegalMonthError', 'DistutilsOptionError', 'ZipAppError', 'errors.CharsetError', 'CompileError', 'urllib.error.URLError', '_error', 'DuplicateSectionError', 'error_reply', 'HeaderError', 'StreamError', 'd.exception', 'ConnectionError', 'NoOptionError', 'NameError', 'self.error', 'ReadError', 'IsADirectoryError', 'Empty', 'exceptions.InvalidStateError', 'SMTPSenderRefused', 'CycleError', 'exceptions', 'ResponseNotReady', 'HTTPError', 's.error', 'xml.dom.NotSupportedErr', 'NoSectionError', 'self.readonly', 'IllegalWeekdayError'}


def ignored(e):
    cls = type(e)
    return (cls.__name__ in IGNORE_NAMES or
            f"{cls.__module__}.{cls.__name__}" in IGNORE_NAMES)


MODULE_NAMES = ['_osx_support', '_pydecimal', '_pyio', 'base64', 'bz2', 'calendar', 'compileall', 'difflib', 'dis', 'fileinput', 'fnmatch', 'ftplib', 'functools', 'getopt', 'gettext', 'glob', 'gzip', 'hashlib', 'heapq', 'hmac', 'imaplib', 'ipaddress', 'linecache', 'locale', 'lzma', 'mimetypes']

def chain_1(data):
    fuzz_input = decode('str', data)
    try:
        import _osx_support
        arg0 = '"M\r~-K!d{t[GF6c>6e_M@\r)Qt;oJTW'
        result0 = _osx_support.compiler_fixup(fuzz_input, arg0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_6(data):
    fuzz_input = decode('str', data)
    try:
        import _pydecimal
        result0 = _pydecimal.setcontext(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_10(data):
    fuzz_input = decode('str', data)
    try:
        import _pyio
        arg0 = 'FbiO6'
        result0 = _pyio.open(arg0, fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_70(data):
    fuzz_input = decode('str', data)
    try:
        import base64
        result0 = base64.b32encode(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_71(data):
    fuzz_input = decode('str', data)
    try:
        import base64
        result0 = base64.b32decode(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_72(data):
    fuzz_input = decode('bool', data)
    try:
        import base64
        arg0 = '3DLvS}B}9omCiz|mcr&uF{q(3x+E8|Rv'
        result0 = base64.b32decode(arg0, fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_75(data):
    fuzz_input = decode('str', data)
    try:
        import base64
        result0 = base64.b16decode(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_76(data):
    fuzz_input = decode('bool', data)
    try:
        import base64
        arg0 = '-xYR=KKWBa1Q*<_HT#lw-}4v0Jn8a8'
        result0 = base64.b16decode(arg0, fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_86(data):
    fuzz_input = decode('int', data)
    try:
        import base64
        result0 = base64.b85encode(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_88(data):
    fuzz_input = decode('int', data)
    try:
        import base64
        result0 = base64.b85decode(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_122(data):
    fuzz_input = decode('str', data)
    try:
        import bz2
        arg0 = '|HV\x0b6A U\x0cPJX-IE{<'
        result0 = bz2.open(arg0, fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_126(data):
    fuzz_input = decode('int', data)
    try:
        import bz2
        arg0 = 'y3'
        result0 = bz2.compress(arg0, fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_127(data):
    fuzz_input = decode('str', data)
    try:
        import bz2
        result0 = bz2.decompress(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_135(data):
    fuzz_input = decode('int', data)
    try:
        import calendar
        result0 = calendar.isleap(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_138(data):
    fuzz_input = decode('int', data)
    try:
        import calendar
        arg0 = -259
        arg1 = -191
        result0 = calendar.weekday(fuzz_input, arg0, arg1)
    except Exception as e:
        if not ignored(e):
            raise

def chain_142(data):
    fuzz_input = decode('int', data)
    try:
        import calendar
        arg0 = 355
        result0 = calendar.monthrange(arg0, fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_143(data):
    fuzz_input = decode('int', data)
    try:
        import calendar
        result0 = calendar.setfirstweekday(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_194(data):
    fuzz_input = decode('str', data)
    try:
        import compileall
        arg0 = 572
        arg1 = 'OS\x0b{x+\\c)\x0c|HGi\r\'\x0cap<Fi]<C "y0 ['
        arg2 = False
        arg3 = '[/=\t%\x0biOa'
        result0 = compileall.compile_dir(fuzz_input, arg0, arg1, arg2, arg3)
    except Exception as e:
        if not ignored(e):
            raise

def chain_218(data):
    fuzz_input = decode('int', data)
    try:
        import compileall
        result0 = compileall.compile_path(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_330(data):
    fuzz_input = decode('str', data)
    try:
        import difflib
        arg0 = ['+R>*8tA6.u']
        result0 = difflib.get_close_matches(fuzz_input, arg0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_331(data):
    fuzz_input = decode('int', data)
    try:
        import difflib
        arg0 = 'R'
        arg1 = [416.5787620645972, -991.3776734640412, 586.6712690065633, 429.806690648732]
        result0 = difflib.get_close_matches(arg0, arg1, fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_370(data):
    fuzz_input = decode('int', data)
    try:
        import dis
        result0 = dis.pretty_flags(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_377(data):
    fuzz_input = decode('str', data)
    try:
        import dis
        result0 = dis.findlabels(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_664(data):
    fuzz_input = decode('int', data)
    try:
        import fileinput
        arg0 = [False, True, False, True, False]
        arg1 = None
        result0 = fileinput.input(arg0, arg1, fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_669(data):
    fuzz_input = decode('str', data)
    try:
        import fnmatch
        arg0 = 'm'
        result0 = fnmatch.fnmatch(fuzz_input, arg0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_672(data):
    fuzz_input = decode('str', data)
    try:
        import fnmatch
        arg0 = 'Lc|\x0cj=*ajyTM"*-gB^'
        result0 = fnmatch.fnmatchcase(fuzz_input, arg0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_676(data):
    fuzz_input = decode('str', data)
    try:
        import ftplib
        result0 = ftplib.parse150(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_687(data):
    fuzz_input = decode('int', data)
    try:
        import functools
        result0 = functools.lru_cache(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_702(data):
    fuzz_input = decode('str', data)
    try:
        import getopt
        arg0 = [b'I\xf1\x1d\xe9Q"\xcfa\xaf\xda\xe0\x07K-`\xbd\xff\x10Z', b'\xc8\xcf\xa9\xfez\xe1\x92\xa9zF\xdb', b'', b'\xb8\x85\x05O\xda\xaa\xdfY)S\x95,\xc6\xde\x1d\x0c\xdc\nx\xfd\x89\xef']
        result0 = getopt.getopt(arg0, fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_713(data):
    fuzz_input = decode('str', data)
    try:
        import gettext
        result0 = gettext.c2py(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_734(data):
    fuzz_input = decode('int', data)
    try:
        import gettext
        arg0 = '1CaA(D_E#cQX1GRC4PXLY~kl>yT'
        arg1 = '})i)=<B{c`V6n9g\r'
        arg2 = 'T)M\r6H2JucY+]NuNaa~=v~=K\\]vx\tH,'
        result0 = gettext.dngettext(arg0, arg1, arg2, fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_746(data):
    fuzz_input = decode('int', data)
    try:
        import gettext
        arg0 = '#wM&"IF#\\8o>Y?.a{i<n6|r.1X9t,'
        arg1 = ''
        arg2 = 'd3mK^4fL'
        arg3 = 'o\rS9wC2r3,sp!'
        result0 = gettext.dnpgettext(arg0, arg1, arg2, arg3, fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_760(data):
    fuzz_input = decode('int', data)
    try:
        import gettext
        arg0 = '+Xm#b'
        arg1 = '{4+OQ!;\n\x0bj6zlLYrDbA-\\lc3U'
        arg2 = '},\nG<\x0b0O*"0\\TKf#$ULoUJV~;YHP+'
        result0 = gettext.npgettext(arg0, arg1, arg2, fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_765(data):
    fuzz_input = decode('str', data)
    try:
        import glob
        arg0 = '+(9jf}l/,7]/"#g%o7L=sxhO'
        result0 = glob.glob0(fuzz_input, arg0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_767(data):
    fuzz_input = decode('str', data)
    try:
        import glob
        arg0 = ''
        result0 = glob.glob1(fuzz_input, arg0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_768(data):
    fuzz_input = decode('str', data)
    try:
        import glob
        arg0 = "Ob'RAsXJHea`jKeGVZtbP\x0b|kffy"
        result0 = glob.glob1(arg0, fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_771(data):
    fuzz_input = decode('str', data)
    try:
        import gzip
        result0 = gzip.open(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_774(data):
    fuzz_input = decode('str', data)
    try:
        import gzip
        arg0 = '6="*\t"[CYV&[d~i?.m)g><b}IP'
        result0 = gzip.open(arg0, fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_783(data):
    fuzz_input = decode('str', data)
    try:
        import hashlib
        arg0 = '|Zv"9dAu \t\x0bvXK?\'EQXe;T'
        arg1 = 'V-=>2jI/\\R(H{P9KaT:>Yk(~5o\n'
        arg2 = 'Xl\r*SJ|zf[G'
        result0 = hashlib.pbkdf2_hmac(fuzz_input, arg0, arg1, arg2)
    except Exception as e:
        if not ignored(e):
            raise

def chain_794(data):
    fuzz_input = decode('int', data)
    try:
        import heapq
        arg0 = [False, False, True]
        result0 = heapq.nsmallest(fuzz_input, arg0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_796(data):
    fuzz_input = decode('int', data)
    try:
        import heapq
        arg0 = [False, True, False]
        result0 = heapq.nlargest(fuzz_input, arg0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_798(data):
    fuzz_input = decode('str', data)
    try:
        import hmac
        result0 = hmac.new(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_828(data):
    fuzz_input = decode('str', data)
    try:
        import imaplib
        result0 = imaplib.Internaldate2tuple(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_829(data):
    fuzz_input = decode('int', data)
    try:
        import imaplib
        result0 = imaplib.Int2AP(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_885(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_address(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_886(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_network(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_888(data):
    fuzz_input = decode('str', data)
    try:
        import ipaddress
        result0 = ipaddress.ip_interface(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_923(data):
    fuzz_input = decode('str', data)
    try:
        import linecache
        arg0 = -114
        result0 = linecache.getline(fuzz_input, arg0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_947(data):
    fuzz_input = decode('bool', data)
    try:
        import locale
        result0 = locale.getpreferredencoding(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_969(data):
    fuzz_input = decode('str', data)
    try:
        import lzma
        arg0 = 533
        arg1 = 940
        arg2 = -194
        arg3 = 'z'
        arg4 = [True, True, True, True]
        arg5 = '5hAgTw\r*\nUK'
        arg6 = 'M&?OHO@?Q38U0Muic\rkv8]C2~Ym'
        result0 = lzma.open(fuzz_input, arg0, arg1, arg2, arg3, arg4, arg5, arg6)
    except Exception as e:
        if not ignored(e):
            raise

def chain_982(data):
    fuzz_input = decode('int', data)
    try:
        import lzma
        arg0 = 'M'
        result0 = lzma.decompress(arg0, fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

def chain_998(data):
    fuzz_input = decode('str', data)
    try:
        import mimetypes
        result0 = mimetypes.guess_type(fuzz_input)
    except Exception as e:
        if not ignored(e):
            raise

CHAINS = {1: chain_1, 6: chain_6, 10: chain_10, 70: chain_70, 71: chain_71, 72: chain_72, 75: chain_75, 76: chain_76, 86: chain_86, 88: chain_88, 122: chain_122, 126: chain_126, 127: chain_127, 135: chain_135, 138: chain_138, 142: chain_142, 143: chain_143, 194: chain_194, 218: chain_218, 330: chain_330, 331: chain_331, 370: chain_370, 377: chain_377, 664: chain_664, 669: chain_669, 672: chain_672, 676: chain_676, 687: chain_687, 702: chain_702, 713: chain_713, 734: chain_734, 746: chain_746, 760: chain_760, 765: chain_765, 767: chain_767, 768: chain_768, 771: chain_771, 774: chain_774, 783: chain_783, 794: chain_794, 796: chain_796, 798: chain_798, 828: chain_828, 829: chain_829, 885: chain_885, 886: chain_886, 888: chain_888, 923: chain_923, 947: chain_947, 969: chain_969, 982: chain_982, 998: chain_998}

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
