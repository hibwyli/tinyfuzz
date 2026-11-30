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


IGNORE_NAMES = {'EOFError', 'e', 'defect', 'socket.gaierror', 'source.error', 'http.client.HTTPException', 'timeout', 'StopAsyncIteration', 'NameError', 'ContentTooShortError', 'NannyNag', '_GiveupOnFastCopy', 'LZMAError', 'BrokenPipeError', 'SameFileError', 'IMAP4.error', 'binascii.Error', 'py_exc', 'xml.dom.InuseAttributeErr', 'exception', 'ResponseNotReady', 'TokenError', 'termios.error', 'exceptions.IncompleteReadError', 'IndexError', 'EmptyHeaderError', 'IncompleteRead', 'Fault', 'ConversionError', 'NotImplementedError', 'DistutilsByteCompileError', 'NNTPReplyError', 'error', 'event', 'error_temp', 'self.readonly', 'URLError', 'SystemExit', 'InvalidFileException', 'RecursionError', 're', 'dat', 'DistutilsGetoptError', 'self.abort', 'socket.timeout', 'LookupError', 'ZipAppError', 'SMTPException', 'EOFHeaderError', 'UnknownFileError', 'BlockingIOError', 'HeaderError', 'TypeError', 'NoOptionError', 'typ', 'xml.dom.WrongDocumentErr', 'UnicodeDecodeError', 'InterpolationDepthError', 'self.error', 'self._trailing_error', 'error_perm', 'HTTPError', 'FileExistsError', 'DistutilsOptionError', 'OptionValueError', 'SyntaxError', 'InvalidHeaderError', 'socket.error', 'DistutilsError', 'errors.CharsetError', 'xml.dom.NotSupportedErr', 'DuplicateSectionError', 'BadZipFile', 'xml.dom.IndexSizeErr', 's.error', 'DistutilsExecError', '_reraised_exceptions', 'Empty', 'DistutilsPlatformError', 'SubsequentHeaderError', 'last_exception', 'StatisticsError', 'SMTPSenderRefused', 'HeaderParseError', 'exceptions.TimeoutError', 'SSLError', 'http.client.LineTooLong', 'IllegalMonthError', 'CompileError', 'Exception', 'SAXNotRecognizedException', 'TarError', 'AssertionError', 'xml.dom.HierarchyRequestErr', 'UnicodeEncodeError', 'UnsupportedOperation', 'urllib.error.HTTPError', 'py_compile.PyCompileError', 'CannotSendRequest', 'exceptions.CancelledError', 'Full', 'NotConnected', 'CompressionError', 'ImportError', 'SMTPConnectError', 'RegError', 'DuplicateOptionError', 'OverflowError', 'a_s.all_defects', 'AttributeError', 'io.UnsupportedOperation', 'Error', 'QueueEmpty', 'ParseEscape', 'DistutilsSetupError', 'NoSuchMailboxError', 'PyCompileError', 'CertificateError', 'PermissionError', 'TruncatedHeaderError', 'ExternalClashError', 'expat.error', 'JSONDecodeError', 'OSError', 'symlink_exception', 'ArgumentError', 'GetoptError', 'FormatError', 'error_proto', 're.error', 'AddressValueError', 'IsADirectoryError', '_InvalidEwError', 'ftplib.error_perm', 'UnknownProtocol', 'ZeroDivisionError', 'StreamError', 'exc_info', '_GiveupOnSendfile', 'exceptions.LimitOverrunError', 'xml.dom.InvalidCharacterErr', 'ZipImportError', 'val', 'RuntimeError', 'xml.dom.NamespaceErr', 'UnicodeError', 'SAXReaderNotAvailable', 'ResponseError', 'xml.dom.NoModificationAllowedErr', 'SMTPNotSupportedError', 'v', 'LibError', 'BaseException', 'LargeZipFile', 'SMTPHeloError', 'SMTPAuthenticationError', 'CCompilerError', 'DistutilsInternalError', 'ValueError', 'errors.MultipartConversionError', 'DistutilsFileError', 'exc', 'QueueFull', 'exceptions.InvalidStateError', 'FileNotFoundError', 'SMTPRecipientsRefused', 'Verbose', 'NNTPPermanentError', 'urllib.error.URLError', 'NoSectionError', 'ExtractError', 'uu.Error', 'http.client.RemoteDisconnected', 'ChildProcessError', 'SMTPDataError', 'CannotSendHeader', 'ProtocolError', 'InterruptedError', 'NNTPDataError', 'InterpolationMissingOptionError', 'self._exception', 'ftperrors', 'getopt.GetoptError', 'd.exception', 'xml.dom.NotFoundErr', 'struct.error', 'SAXNotSupportedException', 'ReadError', 'NotEmptyError', 'getopt.error', '_error', 'KeyboardInterrupt', 'self._error', 'DistutilsModuleError', 'NNTPError', 'ftplib.all_errors', 'LinkError', 'exceptions.SendfileNotAvailableError', 'CycleError', 'IndentationError', 'err', 'exc.with_traceback', 'CookieError', 'error_reply', 'tokenize.TokenError', 'SMTPResponseException', 'ZoneInfoNotFoundError', 'DistutilsArgError', 'SpecialFileError', 'SMTPServerDisconnected', 'KeyError', 'errors.HeaderParseError', 'IllegalWeekdayError', 'BdbQuit', 'StopIteration', 'message', 'exceptions', 'ConnectionError'}


def ignored(e):
    cls = type(e)
    return (cls.__name__ in IGNORE_NAMES or
            f"{cls.__module__}.{cls.__name__}" in IGNORE_NAMES)


MODULE_NAMES = ['_pyio', 'base64', 'calendar', 'dis', 'fnmatch', 'getopt', 'heapq', 'locale', 'lzma', 'pickle', 'shlex', 'socket', 'statistics', 'string', 'textwrap']

def chain_0(data):
    fuzz_input = decode('str', data)
    try:
        import string
        result0 = string.capwords(fuzz_input)
        arg0 = 6
        obj0 = string.Formatter()
        result1 = obj0.format_field(arg0, result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_1(data):
    fuzz_input = decode('str', data)
    try:
        import string
        arg0 = '4\nM|?\nz`ldd9<\x0bR)Ye97\\xTzv#'
        result0 = string.capwords(arg0, fuzz_input)
        arg1 = 6
        obj0 = string.Formatter()
        result1 = obj0.format_field(arg1, result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_4(data):
    fuzz_input = decode('str', data)
    try:
        import string
        obj0 = string.Formatter()
        arg0 = [b'\x93\xe9w\xd9\x84n\x177\x06F!\xe5\x08\xf2\xad', b'r\xe4f\x94A7tF\x81\x1aXs\xc5\xa9\x1e~P\xd7\x05\xa9\x9ay%\xa4\n\xff', b'pe\x16\x15\xf5\xf3\x06S\x86Z\xdf\x9c\x9f\x8f\x87\x1dt\x9b\x87|J\x96']
        arg1 = None
        result0 = obj0.vformat(fuzz_input, arg0, arg1)
        arg2 = 6
        result1 = obj0.format_field(arg2, result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_12(data):
    fuzz_input = decode('bool', data)
    try:
        import locale
        result0 = locale.getpreferredencoding(fuzz_input)
        result1 = locale.normalize(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_13(data):
    fuzz_input = decode('int', data)
    try:
        import heapq
        arg0 = [615]
        result0 = heapq.nlargest(fuzz_input, arg0)
        arg1 = True
        result1 = heapq.merge(result0, arg1)
    except Exception as e:
        if not ignored(e):
            raise

def chain_183(data):
    fuzz_input = decode('str', data)
    try:
        import textwrap
        arg0 = 'b*IO_'
        result0 = textwrap.indent(fuzz_input, arg0)
        arg1 = -717
        arg2 = 'P8O3^o+\x0c`Qw(S{o(fE:AszB0e-('
        obj0 = textwrap.TextWrapper()
        result1 = obj0.__init__(arg1, arg2, result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_185(data):
    fuzz_input = decode('str', data)
    try:
        import textwrap
        result0 = textwrap.dedent(fuzz_input)
        arg0 = 141
        arg1 = '"n'
        obj0 = textwrap.TextWrapper()
        result1 = obj0.__init__(arg0, arg1, result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_186(data):
    fuzz_input = decode('str', data)
    try:
        import textwrap
        arg0 = 979
        result0 = textwrap.shorten(fuzz_input, arg0)
        arg1 = 99
        arg2 = '|4\x0b+\x0c#0&m\x0b'
        obj0 = textwrap.TextWrapper()
        result1 = obj0.__init__(arg1, arg2, result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_187(data):
    fuzz_input = decode('int', data)
    try:
        import textwrap
        arg0 = 'A\tQbN^Z7s(40<fhE'
        result0 = textwrap.shorten(arg0, fuzz_input)
        arg1 = 873
        arg2 = 'JSIZx?A:1AL{'
        obj0 = textwrap.TextWrapper()
        result1 = obj0.__init__(arg1, arg2, result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_200(data):
    fuzz_input = decode('str', data)
    try:
        import statistics
        result0 = statistics.median_grouped(fuzz_input)
        obj0 = statistics.NormalDist()
        result1 = obj0.__init__(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_202(data):
    fuzz_input = decode('str', data)
    try:
        import statistics
        result0 = statistics.median(fuzz_input)
        arg0 = '._:JQN=Pu<x&}\x0c.}1[*.'
        result1 = statistics.stdev(arg0, result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_203(data):
    fuzz_input = decode('str', data)
    try:
        import statistics
        result0 = statistics.harmonic_mean(fuzz_input)
        arg0 = ",?}'|hj\x0c!}7~OOWiMMo\nb~P)\x0c;+"
        result1 = statistics.median_grouped(arg0, result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_204(data):
    fuzz_input = decode('str', data)
    try:
        import statistics
        result0 = statistics.fmean(fuzz_input)
        arg0 = 'U#A9Mx`km'
        result1 = statistics.stdev(arg0, result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_205(data):
    fuzz_input = decode('str', data)
    try:
        import socket
        result0 = socket.getfqdn(fuzz_input)
        obj0 = socket.socket()
        result1 = obj0.__init__(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_213(data):
    fuzz_input = decode('str', data)
    try:
        import shlex
        result0 = shlex.quote(fuzz_input)
        obj0 = shlex.shlex()
        result1 = obj0.__init__(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_214(data):
    fuzz_input = decode('str', data)
    try:
        import shlex
        result0 = shlex.split(fuzz_input)
        result1 = shlex.join(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_215(data):
    fuzz_input = decode('bool', data)
    try:
        import shlex
        arg0 = "[W!W,}GfwZ\\~&&}'A<"
        result0 = shlex.split(arg0, fuzz_input)
        result1 = shlex.join(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_216(data):
    fuzz_input = decode('bool', data)
    try:
        import shlex
        arg0 = "Cjx%jXK'l\x0b{fS#'S!\rN,5Z<(c|3"
        result0 = shlex.split(arg0, fuzz_input)
        result1 = shlex.join(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_239(data):
    fuzz_input = decode('int', data)
    try:
        import pickle
        result0 = pickle.encode_long(fuzz_input)
        result1 = pickle.decode_long(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_256(data):
    fuzz_input = decode('int', data)
    try:
        import lzma
        arg0 = 'n||E5Q\\^d($6m/b'
        result0 = lzma.decompress(arg0, fuzz_input)
        arg1 = 'GYj3\x0c%fNVd^CLJ-G:]n6]Oy?+nPr;wv'
        arg2 = 726
        arg3 = -379
        arg4 = -601
        obj0 = lzma.LZMAFile()
        result1 = obj0.__init__(arg1, arg2, arg3, arg4, result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_308(data):
    fuzz_input = decode('int', data)
    try:
        import heapq
        arg0 = [b'']
        result0 = heapq.nsmallest(fuzz_input, arg0)
        arg1 = False
        result1 = heapq.merge(result0, arg1)
    except Exception as e:
        if not ignored(e):
            raise

def chain_318(data):
    fuzz_input = decode('str', data)
    try:
        import getopt
        arg0 = 'h =`SqC?;\x0bX`]_Fac'
        result0 = getopt.short_has_arg(fuzz_input, arg0)
        arg1 = [411, 377, -847]
        arg2 = '^AN.PW9V6\nVux?q#y+HtuNE'
        arg3 = ['l{9OicyW7p.{\ndao{lp4ae\x0b_qdbkZ', 'mJN?N]GhE<Y|)(}', ']}}mN"4FY[4w', '[2?]/T` {/ uRm1b*IW ']
        result1 = getopt.do_shorts(arg1, result0, arg2, arg3)
    except Exception as e:
        if not ignored(e):
            raise

def chain_327(data):
    fuzz_input = decode('str', data)
    try:
        import fnmatch
        arg0 = [b'<x\xa8', b'd\x91\x9b\x93\xfa\x87p\xdd\xc3\x80\n\x0cB\xc8\x9bi\x92\x027\x9f\xb7S\xee\x98\xf5\x87\xba\xef\x95,', b'\x03', b'\x11y\x8b\xe4CO\x0b-Z7\xa0\x11\x98\xa7q\xd1', b'\xd3E']
        result0 = fnmatch.filter(arg0, fuzz_input)
        arg1 = ')'
        result1 = fnmatch.fnmatch(arg1, result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_369(data):
    fuzz_input = decode('int', data)
    try:
        import dis
        result0 = dis.pretty_flags(fuzz_input)
        arg0 = -673
        arg1 = 840
        obj0 = dis.Bytecode()
        result1 = obj0.__init__(arg0, arg1, result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_387(data):
    fuzz_input = decode('int', data)
    try:
        import calendar
        result0 = calendar.isleap(fuzz_input)
        arg0 = 557
        arg1 = 14
        obj0 = calendar.HTMLCalendar()
        result1 = obj0.formatmonth(arg0, arg1, result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_397(data):
    fuzz_input = decode('bytes', data)
    try:
        import base64
        result0 = base64.a85decode(fuzz_input)
        result1 = base64.decode(result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_403(data):
    fuzz_input = decode('str', data)
    try:
        import base64
        result0 = base64.b32decode(fuzz_input)
        arg0 = -374
        arg1 = True
        arg2 = True
        result1 = base64.a85decode(arg0, arg1, arg2, result0)
    except Exception as e:
        if not ignored(e):
            raise

def chain_414(data):
    fuzz_input = decode('str', data)
    try:
        import _pyio
        arg0 = ';Lj'
        result0 = _pyio.open(arg0, fuzz_input)
        obj0 = _pyio.BytesIO()
        result1 = obj0.__init__(result0)
    except Exception as e:
        if not ignored(e):
            raise

CHAINS = {0: chain_0, 1: chain_1, 4: chain_4, 12: chain_12, 13: chain_13, 183: chain_183, 185: chain_185, 186: chain_186, 187: chain_187, 200: chain_200, 202: chain_202, 203: chain_203, 204: chain_204, 205: chain_205, 213: chain_213, 214: chain_214, 215: chain_215, 216: chain_216, 239: chain_239, 256: chain_256, 308: chain_308, 318: chain_318, 327: chain_327, 369: chain_369, 387: chain_387, 397: chain_397, 403: chain_403, 414: chain_414}

if any(a.startswith("--chain=") for a in sys.argv):
    sys.path.insert(0, str(Path("cpython/Lib").resolve()))
    with atheris.instrument_imports():
        for m in MODULE_NAMES:
            try:
                __import__(m)
            except Exception:
                pass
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
    best_cov = 0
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
        print(f"chain {current}: cov {start} -> {end} (best {best_cov}), budget {budget}", flush=True)
        if end > best_cov:
            best_cov = end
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
