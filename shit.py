import ast 
import os
import io
import getpass
import hashlib
import tempfile
import pickle 

import string 
import random
import sys
import json
import glob
import importlib.util
from re import findall
import sys
from pathlib import Path
from types import resolve_bases 

py_files = glob.glob('./cpython/**/*.py', recursive=True)
py_files = [x for x in py_files if "test" not in  x] 
print(len(py_files))
# We parse shit with ast 
all_apis = None

result =  {
    "imports" :[] , 
    "functions" :[] , 
    "classes" : []
}  

IMMUTABLE = {
    "int", "float", "complex", "bool",
    "str", "bytes", "tuple", "frozenset", "NoneType" , "BytesIO"
    } 



EXCEP_LIST = ("test", "site-packages", "importlib", "concurrent", "subprocess",
              "multiprocessing", "inspect", "trace", "traceback", "lib2to3",
              "idlelib", "dbm.ndbm", "dbm.gnu", "msilib", "pdb", "pty",
              "antigravity", "encodings", "cmd", "code", "codeop", "pydoc",
              "tkinter", "turtle", "turtledemo", "webbrowser", "ensurepip")


def loop(node,current_class=None,current_function=None,filePath=None) : 

 

    if  isinstance(node,ast.ClassDef) : 
        if current_function is not None  : 
            return
        if node.name.startswith("_"):
            return

        current_class =  {
            "name" :  node.name ,  
            "bases" : [ast.unparse(x) for x in node.bases]  , 
            "functions" :[] 
        }
        result["classes"].append(current_class)  
    elif  isinstance(node,  (ast.FunctionDef,ast.AsyncFunctionDef)) : 
        for x  in  node.args.defaults:  
            print(f"SHIT : {x}") 
        if current_function is not None : 

            return
        if node.name.startswith("_") and node.name != "__init__":
            return
        #  Make an id for function name

        if current_class:
            qualname = f"{current_class['name']}.{node.name}"
        else:
            qualname = node.name

        current_function =  {
            "name": node.name,
            "qualname": qualname,
            "api_id": (
                filePath,
                qualname
            ),
            "params"  :[x.arg for x in (node.args.posonlyargs + node.args.args + node.args.kwonlyargs) if x.arg !="self"]     , 
            "defaults" : [ 
                ast.unparse(x) for x in node.args.defaults
            ]  , 
            "returns" : [] ,
            "exceptions" : [],
            "input_types": {
                x.arg: {ast.unparse(x.annotation)}
                for x in (node.args.posonlyargs + node.args.args + node.args.kwonlyargs)
                if x.arg != "self" and x.annotation is not None
            },
        }
        if current_class : 
            current_class["functions"].append(current_function)
        else : 
            result['functions'].append(current_function)

    elif isinstance(node,ast.Return) and current_function : 
        value = ast.unparse(node.value) if node.value else None
        current_function['returns'].append(value)

    elif isinstance(node,ast.Raise) and current_function : 
        value = ast.unparse(node.exc) if node.exc else "re-raise"
        current_function["exceptions"].append(value)

    elif isinstance(node,ast.ExceptHandler) and current_function : 
        if node.type : 
            current_function['exceptions'].append(
                ast.unparse(node.type)) 

    elif isinstance(node,ast.Import) : 
        result["imports"] += [x.name for x in node.names]

    elif isinstance(node,ast.ImportFrom) : 
        result['imports'].append(node.module) 

    for child in ast.iter_child_nodes(node) : 
        loop(child,current_class,current_function,filePath)

def findTypeAPI(filePath, test=None) :  
    testPath =  "./cpython/Lib/test/test_ipaddress.py"  
    cpython_lib = str(Path(testPath).resolve().parents[1])
    if cpython_lib not in sys.path:
        sys.path.append(cpython_lib)
    tracerCode = open("tracer.py").read()
    testCode = open(testPath).read()

    current_namespace = globals()
    current_namespace["TRACE_TARGET_FILE"] = str(Path(filePath).resolve())

    module_name = Path(filePath).stem
    spec = importlib.util.spec_from_file_location(module_name, filePath)
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)

    exec(tracerCode, current_namespace, current_namespace)
    original_argv = sys.argv
    sys.argv = [sys.argv[0]]
    try: 
        exec(testCode, current_namespace, current_namespace)
    except (SystemExit, Exception):
        pass
    finally:
        sys.settrace(None)
        sys.argv = original_argv

    inputs = current_namespace["input_types"]
    outputs = current_namespace["output_types"]
    values = current_namespace["arg_values"]
    return inputs, outputs, values


def phase1(code,filePath) : 
    code = open(filePath,'r').read()
    result["imports"].clear()
    result["functions"].clear()
    result["classes"].clear()
    # Static extraction  
    res = None 
    tree = ast.parse(code)

    loop(tree,filePath= str(Path(filePath).resolve()))
    print(len(py_files))
    # Dynamic refinement to convert from untyped into type
    # we use test file of that features to find the type of input and output
    #  Run this file with powerful of python tracer to get the type 

    inputType, outputType, argValues = findTypeAPI(filePath)

    apis = result["functions"] + [
        method
        for cls in result["classes"]
        for method in cls["functions"]
    ]
    for api in apis:
        api["input_types"] = dict(inputType.get(api["api_id"], {}))
        api["output_types"] = outputType.get(api["api_id"], set())
        api["input_values"] = dict(argValues.get(api["api_id"], {}))

    # Typed API description
    return result


def phase1_global():
    result["imports"].clear()
    result["functions"].clear()
    result["classes"].clear()
    for path in sorted(Path("cpython/Lib").rglob("*.py")):
        rel = str(path.relative_to("cpython/Lib"))
        if any(ex in rel for ex in EXCEP_LIST):
            continue
        if any(part.startswith("_") for part in Path(rel).parts[:-1]):
            continue
        try:
            tree = ast.parse(path.read_text())
        except Exception:
            continue
        loop(tree, filePath=str(path.resolve()))

    for cls in result["classes"]:
        if not any(m["name"] == "__init__" for m in cls["functions"]):
            src_file = cls["functions"][0]["api_id"][0] if cls["functions"] else ""
            cls["functions"].append({
                "name": "__init__",
                "qualname": f"{cls['name']}.__init__",
                "api_id": (src_file, f"{cls['name']}.__init__"),
                "params": [],
                "defaults": [],
                "returns": [],
                "exceptions": [],
                "input_types": {},
            })

    by_class = {cls["name"]: cls for cls in result["classes"]}
    for cls in result["classes"]:
        for base in cls["bases"]:
            parent = by_class.get(base)
            if parent is None:
                continue
            have = {m["name"] for m in cls["functions"]}
            for method in parent["functions"]:
                if method["name"] in have:
                    continue
                copied = dict(method)
                copied["qualname"] = f"{cls['name']}.{method['name']}"
                copied["api_id"] = (method["api_id"][0], copied["qualname"])
                cls["functions"].append(copied)

    apis = [x for x in result["functions"] if not x["name"].startswith("_")]
    apis += [
        method for cls in result["classes"] for method in cls["functions"]
        if not method["name"].startswith("_") or method["name"] == "__init__"
    ]
    result["functions"] = [x for x in result["functions"] if x in apis]
    for cls in result["classes"]:
        cls["functions"] = [x for x in cls["functions"] if x in apis]

    NAME_TYPES = {'ticks': 'int', 'data': 'str', 'name': 'str', 's': 'str', 'use_datetime': 'bool', 'use_builtin_types': 'bool', 'params': 'dict', 'methodname': 'str', 'methodresponse': 'int', 'encoding': 'str', 'allow_none': 'int', 'max_decode': 'int', 'out': 'Marshaller', 'values': 'tuple', 'write': 'builtin_function_or_method', 'value': 'str', 'escape': 'function', 'tag': 'str', 'attrs': 'dict', 'text': 'str', 'host': 'str', 'handler': 'function', 'request_body': 'bytes', 'verbose': 'int', 'obj': 'ClassWithAnnotation', 'attr': 'str', 'allow_dotted_names': 'bool', 'instance': 'TestInstance', 'function': 'function', 'object': 'int', 'funcs': 'dict', 'classes': 'dict', 'methods': 'dict', 'server_name': 'str', 'package_documentation': 'str', 'sourcelines': 'list', 'unixfrom': 'str', 'payload': 'Message', 'i': 'int', 'decode': 'bool', 'charset': 'str', 'failobj': 'str', 'ctype': 'str', 'type': 'str', 'header': 'str', 'requote': 'bool', 'boundary': 'str', 'preferencelist': 'tuple', 'pair': 'tuple', 'fieldvalues': 'list', 'timeval': 'float', 'localtime': 'bool', 'usegmt': 'bool', 'dt': 'datetime', 'idstring': 'str', 'domain': 'str', 'addr': 'str', 'str': 'str', 'language': 'str', 'errors': 'str', 'fallback_charset': 'str', 'isdst': 'int', 'header_enc': 'int', 'output_charset': 'str', 'string': 'str', 'maxlengths': 'generator', 'pred': 'builtin_function_or_method', 'line': 'str', 'headersonly': 'bool', 'msg': 'str', 'subtype': 'str', 'cte': 'str', 'disposition': 'str', 'filename': 'str', 'cid': 'str', 'headers': 'HTTPMessage', 'message': 'str', 'maintype': 'str', 'key': 'str', 'typekey': 'type', 'bytearray': 'bytes', 'header_bytes': 'bytes', 'maxlinelen': 'int', 'eol': 'str', 'cls': 'type', 'decoded_seq': 'list', 'continuation_ws': 'str', 'octet': 'int', 'c': 'int', 'body': 'str', 'encoded': 'str', 'file': 'str', 'flag': 'str', 'mode': 'int', 'timestamp': 'float', 'cond': 'bool', 'title': 'str', 'application': 'function', 'environ': 'dict', 'wsgi_input': 'BufferedReader', 'wsgi_errors': 'StringIO', 'status': 'str', 'iterator': 'list', 'port': 'int', 'app': 'function', 'server_class': 'type', 'handler_class': 'type', '_name': 'str', '_value': 'str', 'include_query': 'int', 'header_name': 'str', 'fp': 'BytesIO', '_class': 'type', 'default': 'str', 'level': 'int', 'method': 'str', 'url': 'str', 'encode_chunked': 'bool', 't': 'int', 'tz': 'str', 'match': 'Match', 'header_values': 'list', 'lists': 'list', 'ns_headers': 'list', 'A': 'str', 'B': 'str', 'request': 'Request', 'path': 'str', 'h': 'float', 'adict': 'dict', 'mapping': 'dict', 'cookie': 'Cookie', 'now': 'float', 'blocked_domains': 'list', 'policy': 'DefaultCookiePolicy', 'response': 'FakeResponse', 'ignore_discard': 'bool', 'ignore_expires': 'bool', 'K': 'str', 'val': 'str', 'coded_val': 'str', 'input': 'str', 'final': 'bool', 'label': 'str', 'state': 'int', 'max': 'int', 'char': 'str', 'index': 'int', 'pos': 'int', 'extended': 'str', 'j': 'int', 'bias': 'int', 'N': 'int', 'delta': 'int', 'first': 'bool', 'numchars': 'int', 'baselen': 'int', 'deltas': 'list', 'extpos': 'int', 'base': 'str', 'infile': 'str', 'outfile': 'str', 'source': 'str', 'prefix': 'str', 'uri': 'str', 'sysid': 'str', 'notation_name': 'str', 'pubid': 'str', 'context': 'str', 'entities': 'dict', 'qname': 'str', 'content': 'str', 'target': 'str', 'system_id': 'str', 'bytefile': 'BytesIO', 'charfile': 'StringIO', 'exception': 'SAXParseException', 'locator': 'ExpatLocator', 'namespaceURI': 'str', 'localName': 'str', 'node': 'Module', 'attname': 'str', 'qualifiedName': 'str', 'deep': 'int', 'doctype': 'DocumentType', 'publicId': 'str', 'systemId': 'str', 'tagName': 'str', 'qName': 'str', 'id': 'int', 'n': 'int', 'namespaces': 'dict', 'aname': 'str', 'has_internal_subset': 'int', 'stream_or_string': 'str', 'parser': 'ConfigParser', 'chars': 'str', 'element': 'Element', 'parent': 'Element', 'attrib': 'dict', 'xml_declaration': 'bool', 'default_namespace': 'str', 'short_empty_elements': 'bool', 'elem': 'Element', 'tree': 'Element', 'space': 'str', 'events': 'tuple', 'sequence': 'list', 'xml_data': 'str', 'from_file': 'str', 'elements': 'list', 'loader': 'method', 'max_depth': 'int', 'pattern': 'str', 'next': 'method-wrapper', 'token': 'tuple', 'base_name': 'str', 'base_dir': 'str', 'compress': 'str', 'dry_run': 'int', 'owner': 'str', 'group': 'str', 'formats': 'list', 'format': 'int', 'root_dir': 'str', 'version': 'str', 'sources': 'list', 'targets': 'list', 'missing': 'str', 'dir': 'str', 'anchor': 'int', 'is_regex': 'int', 'allfiles': 'list', 'cmd': 'str', 'search_path': 'int', 'executable': 'str', 'v': 'int', 'width': 'int', 'opt': 'str', 'option_table': 'list', 'alias': 'dict', 'negative_alias': 'dict', 'src': 'str', 'dst': 'str', 'preserve_mode': 'int', 'preserve_times': 'int', 'update': 'int', 'link': 'str', 'contents': 'list', 'plat_specific': 'int', 'standard_lib': 'int', 'compiler': 'UnixCCompiler', 'fn': 'str', 'vars': 'dict', 'output_file': 'str', 'objects': 'list', 'output_libname': 'str', 'output_dir': 'str', 'target_desc': 'str', 'output_filename': 'str', 'libraries': 'list', 'library_dirs': 'list', 'runtime_library_dirs': 'list', 'export_symbols': 'list', 'extra_postargs': 'list', 'build_temp': 'str', 'target_lang': 'str', 'pathname': 'str', 'new_root': 'str', 'local_vars': 'dict', 'exc': 'Mock', 'func': 'function', 'args': 'list', 'py_files': 'list', 'optimize': 'int', 'force': 'bool', 'script_name': 'str', 'stop_after': 'str', 'vstring': 'str', 'options': 'list', 'option_order': 'list', 'files': 'list', 'preserve_symlinks': 'int', 'directory': 'str', 'osname': 'str', 'macros': 'list', 'include_dirs': 'list', 'action': 'str', 'head': 'str', 'lang': 'str', 'ext': 'Extension', 'module': 'str', 'module_file': 'str', 'include_bytecode': 'int', 'facility': 'int', 'priority': 'str', 'levelName': 'str', 'record': 'LogRecord', 'queue': 'module', 'fname': 'StringIO', 'defaults': 'dict', 'disable_existing_loggers': 'bool', 'config': 'dict', 'verify': 'function', 'o': 'dict', '_w': 'builtin_function_or_method', 'timeout': 'float', 'cafile': 'str', 'cadefault': 'bool', 'opener': 'OpenerDirector', 'reporthook': 'function', 'l': 'int', 'proto': 'int', 'req': 'Request', 'code': 'str', 'hdrs': 'HTTPMessage', 'proxy': 'str', 'realm': 'str', 'user': 'str', 'passwd': 'str', 'authuri': 'str', 'test': 'tuple', 'http_class': 'MockHTTPClass', 'errcode': 'int', 'errmsg': 'str', 'retry': 'bool', 'useragent': 'str', 'scheme': 'str', 'allow_fragments': 'bool', 'components': 'tuple', 'qs': 'str', 'keep_blank_values': 'bool', 'strict_parsing': 'bool', 'max_num_fields': 'int', 'separator': 'str', 'safe': 'str', 'bs': 'bytes', 'query': 'dict', 'doseq': 'bool', 'quote_via': 'function', 'defport': 'int', 'pid': 'int', 'loop': '_UnixSelectorEventLoop', 'coro': 'coroutine', 'fs': 'list', 'return_when': 'str', 'fut': 'coroutine', 'delay': 'int', 'result': 'int', 'coro_or_future': 'coroutine', 'return_exceptions': 'bool', 'arg': 'str', 'limit': 'int', 'predicate': 'function', 'watcher': 'SafeChildWatcher', 'when': 'Mock', 'callback': 'function', 'executor': 'Mock', 'family': 'AddressFamily', 'flags': 'int', 'sockaddr': 'tuple', 'protocol_factory': 'Mock', 'backlog': 'int', 'start_serving': 'bool', 'transport': 'Mock', 'offset': 'int', 'fallback': 'object', 'pipe': '_SentinelObject', 'stdin': 'int', 'stdout': 'int', 'stderr': 'int', 'fd': 'int', 'sock': 'Mock', 'nbytes': 'int', 'buf': 'int', 'address': 'str', 'sig': 'int', 'enabled': 'Mock', 'signal': 'int', 'main': 'coroutine', 'debug': 'bool', 'factory': 'function', 'future': 'coroutine', 'client_connected_cb': 'function', 'item': 'int', 'sizehint': 'int', 'f': 'BytesIO', 'a': 'int', 'b': 'int', 'frame': 'frame', 'locals': 'dict', 'reader': 'function', 'einfo': 'tuple', 'fmt': 'PlistFormat', 'pdict': 'dict', 'maxlevels': 'int', 'ddir': 'str', 'quiet': 'bool', 'legacy': 'bool', 'workers': 'int', 'stripdir': 'str', 'prependdir': 'str', 'limit_sl_dest': 'str', 'hardlink_dupes': 'bool', 'fullname': 'str', 'skip_curdir': 'int', 'entry': 'dict', 'caps': 'dict', 'MIMEtype': 'str', 'plist': 'list', 'field': 'str', 'seq': 'list', 'x': 'int', 'random': 'Mock', 'population': 'list', 'weights': 'range', 'cum_weights': 'range', 'k': 'int', 'low': 'int', 'high': 'int', 'mu': 'int', 'sigma': 'int', 'lambd': 'float', 'kappa': 'int', 'alpha': 'float', 'beta': 'float', 'strict': 'bool', 'last': 'IPv4Address', 'addresses': 'list', 'shortopts': 'str', 'longopts': 'list', 'opts': 'list', 'optstring': 'str', 'nframes': 'int', 'exclusive_upper_bound': 'int', 'p': 'str', 'statement': 'str', 'sort': 'int', 'globals': 'dict', 'compresslevel': 'int', 'newline': 'str', 'output': 'BytesIO', 'mtime': 'int', 'year': 'int', 'y1': 'int', 'y2': 'int', 'month': 'int', 'day': 'int', 'firstweekday': 'int', 'cols': 'list', 'colwidth': 'int', 'spacing': 'int', 'tuple': 'struct_time', 'theweek': 'list', 'weekday': 'int', 'theyear': 'int', 'themonth': 'int', 'w': 'int', 'm': 'int', 'withyear': 'bool', 'css': 'str', 'addrstring': 'str', 'debuglevel': 'int', 'challenge': 'bytes', 'password': 'str', 'initial_response_ok': 'bool', 'from_addr': 'str', 'to_addrs': 'str', 'mail_options': 'tuple', 'rcpt_options': 'tuple', 'lineno': 'int', 'module_globals': 'dict', 'option': 'str', 'usage': 'str', 'heading': 'str', 'process': 'bool', 'dest': 'str', 'opt_str': 'str', 'formatter': 'IndentedHelpFormatter', 'sitedir': 'str', 'known_paths': 'set', 'comments': 'bool', 'posix': 'bool', 'split_command': 'list', 'tok': 'str', 'f1': 'str', 'f2': 'str', 'shallow': 'bool', 'common': 'list', 'klass': 'type', 'preferred': 'bool', 'using': 'str', 'plural': 'str', 'localedir': 'str', 'all': 'bool', 'class_': 'type', 'codeset': 'list', 'names': 'list', 'msgid1': 'str', 'msgid2': 'str', 'resp': 'str', 'num': 'int', 'date_time': 'int', 'capability': 'str', 'mailbox': 'str', 'readonly': 'bool', 'message_set': 'bytes', 'command': 'str', 'lib': 'str', 'chunksize': 'int', 'release': 'str', 'csd': 'str', 'ptype': 'str', 'versioninfo': 'tuple', 'machine': 'str', 'vendor': 'str', 'vminfo': 'tuple', 'osinfo': 'tuple', 'system': 'str', 'bits': 'str', 'linkage': 'str', 'aliased': 'int', 'terse': 'int', 'folder': 'str', 'actions': 'list', 'groups': 'list', 'namespace': 'UUID', 'timespec': 'str', 'bases': 'tuple', 'kwds': 'dict', 'exec_body': 'function', 'fget': 'function', 'fset': 'function', 'fdel': 'function', 'pat': 'str', 'indent': 'int', 'stmt': 'str', 'setup': 'str', 'timer': 'FakeTimer', 'number': 'int', 'repeat': 'int', '_wrap_timer': 'method', 'inp': 'str', 'lo': 'int', 'hi': 'int', 'typ': 'ABCMeta', 'globalns': 'dict', 'localns': 'dict', 'include_extras': 'bool', 'typename': 'str', 'fields': 'list', 'total': 'bool', 'start': 'str', 'paths': 'list', 'default_factory': '_MISSING_TYPE', 'init': 'bool', 'repr': 'bool', 'hash': 'bool', 'compare': 'bool', 'metadata': 'SimpleNameSpace', 'eq': 'bool', 'order': 'bool', 'unsafe_hash': 'bool', 'frozen': 'bool', 'class_or_instance': 'type', 'dict_factory': 'type', 'tuple_factory': 'type', 'cls_name': 'str', 'exist_ok': 'bool', 'top': 'str', 'topdown': 'bool', 'onerror': 'builtin_function_or_method', 'followlinks': 'bool', 'follow_symlinks': 'bool', 'dir_fd': 'int', 'env': 'dict', 'buffering': 'int', 'max_denominator': 'int', 'length': 'int', 'digits': 'int', 'linkname': 'str', 'members': 'list', 'numeric_owner': 'bool', 'depth': 'int', 'tb': 'traceback', 'co': 'code', 'first_line': 'int', 'lasti': 'int', 'steps': 'list', 'kind': 'str', 'check_home': 'bool', 'expand': 'bool', 'map': 'type', 'use_poll': 'bool', 'count': 'int', 'ignore_all': 'bool', 'suffix': 'str', 'delete': 'bool', 'memo': 'dict', '_nil': 'list', 'zip64': 'bool', 'pwd': 'str', 'comment': 'bytes', 'force_zip64': 'bool', 'member': 'str', 'zinfo_or_arcname': 'str', 'compress_type': 'int', 'add': 'str', 'super': 'type', 'compile_type': 'str', 'list': 'list', 'pack_item': 'method', 'position': 'int', 'unpack_item': 'method', 'category': 'type', 'append': 'bool', 'daemonic': 'bool', 'haystack': 'bytes', 'needle': 'bytes', 'term': 'int', 'repl': 'str', 'maxsplit': 'int', 'in_file': 'BufferedReader', 'out_file': 'BufferedWriter', 'backtick': 'bool', 'protocol': 'int', 'writeback': 'bool', 'dict': 'type', 'stripquotes': 'bool', 'pickle': 'bytes', 'inplace': 'object', 'backup': 'object', 'openhook': 'object', 'data_encoding': 'str', 'file_encoding': 'str', 'rng': 'range', 'keepends': 'bool', 'mod_name': 'str', 'init_globals': 'dict', 'run_name': 'str', 'alter_sys': 'bool', 'path_name': 'str', 'recursive': 'bool', 'section': 'str', 'filenames': 'list', 'raw': 'bool', 'wrapper': 'function', 'wrapped': 'function', 'assigned': 'tuple', 'updated': 'tuple', 'mycmp': 'function', 'maxsize': 'int', 'typed': 'bool', 'debug_override': 'bool', 'details': 'tuple', 'clock_seq': 'int', 'hex': 'builtin_function_or_method', 'bytes': 'type', 'int': 'type', 'buffers': 'list', 'fds': 'list', 'bufsize': 'int', 'maxfds': 'int', 'source_address': 'tuple', 'reuse_port': 'bool', 'dualstack_ipv6': 'bool', 'cert': 'dict', 'hostname': 'str', 'purpose': 'Purpose', 'capath': 'str', 'cadata': 'str', 'keyfile': 'str', 'certfile': 'str', 'server_side': 'bool', 'cert_reqs': 'VerifyMode', 'ssl_version': '_SSLMethod', 'do_handshake_on_connect': 'bool', 'suppress_ragged_eofs': 'bool', 'cert_time': 'str', 'der_cert_bytes': 'bytes', 'pem_cert_string': 'str', 'ca_certs': 'str', 'protocol_code': '_SSLMethod', 'server_hostname': 'str', 'session': 'Session', 'incoming': 'MemoryBIO', 'outgoing': 'MemoryBIO', 'server_name_callback': 'function', 'alpn_protocols': 'list', 'ctx': 'SSLContext', 'quotetabs': 'bool', 'prompt': 'str', 'stream': 'Mock', 'compact': 'bool', 'sort_dicts': 'bool', 'word': 'str', 'possibilities': 'list', 'cutoff': 'float', 'ch': 'str', 'ws': 'str', 'fromfile': 'str', 'tofile': 'str', 'fromfiledate': 'str', 'tofiledate': 'str', 'lineterm': 'str', 'dfunc': 'function', 'charjunk': 'function', 'which': 'str', 'fromlines': 'list', 'tolines': 'list', 'fromdesc': 'str', 'todesc': 'str', 'numlines': 'int', 'interval': 'int', 'xbar': 'float', 'other': 'NormalDist', 'header_str': 'str', 'date': 'date', 'group_pattern': 'str', 'hdr': 'str', 'end': 'int', 'usenetrc': 'bool', 'cfile': 'str', 'dfile': 'str', 'doraise': 'bool', 'invalidation_mode': 'PycInvalidationMode', 'template': 'tuple', 'gid': 'int', 'terminator': 'str', 'funcobj': 'function', 'cm': 'TestCM', 'self': 'Template', 'signalnum': 'Signals', 'how': 'Sigmasks', 'mask': 'tuple', 'ob_type': 'type', 'pickle_function': 'builtin_function_or_method', 'constructor_ob': 'builtin_function_or_method', 'fillvalue': 'str', 'iterable': 'list', 'readline': 'method-wrapper', 'sample': 'str', 'delimiters': 'str', 'argument': 'tuple', 'kwargs': 'object', 'event': 'Event', 'blocking': 'bool', 's1': 'stat_result', 's2': 'stat_result', 'fp1': 'int', 'fp2': 'int', 'cfgdict': 'dict', 'ob': 'function', 'angle': 'int', 'fullcircle': 'float', 'distance': 'int', 'y': 'float', 'digestmod': 'str', 'digest': 'str', 'interpreter': 'str', 'filter': 'function', 'compressed': 'bool', 'archive': 'str', 'banner': 'str', 'exitmsg': 'str', 'sep': 'str', 'format_spec': 'str', 'format_string': 'str', 'importer': 'zipimporter', 'path_item': 'str', 'module_or_name': 'str', 'package': 'str', 'resource': 'str', 'enumeration': 'EnumMeta', 'check': 'int', 'filters': 'list', 'preset': 'str', 'memlimit': 'float', 'dict_type': 'type', 'sort_keys': 'bool', 'skipkeys': 'bool', 'pswd': 'str', 'howmuch': 'int', 'heap': 'list', 'reverse': 'bool', 'func_name': 'tuple', 'left': 'tuple', 'right': 'tuple', 'r': 'float', 'g': 'float', 'q': 'float', 'altchars': 'bytes', 'validate': 'bool', 'casefold': 'bool', 'map01': 'bytes', 'foldspaces': 'bool', 'wrapcol': 'int', 'pad': 'bool', 'adobe': 'bool', 'ignorechars': 'bytes', 'doc': 'str', 'modname': 'str', 'maxlen': 'int', 'cl': 'type', 'cache': 'dict', 'forceload': 'int', 'thing': 'EnumMeta', 'renderer': '_PlainTextDoc', 'symbol': 'str', 'grouping': 'bool', 'monetary': 'bool', 'percent': 'str', 'international': 'bool', 'localename': 'str', 'envvars': 'tuple', 'locale': 'str', 'do_setlocale': 'bool', 'type_comments': 'bool', 'feature_version': 'tuple', 'node_or_string': 'Constant', 'annotate_fields': 'bool', 'include_attributes': 'bool', 'new_node': 'Constant', 'old_node': 'Constant', 'clean': 'bool', 'padded': 'bool', 'ast_obj': 'Module', 'fsrc': 'BufferedReader', 'fdst': '_SocketWriter', 'symlinks': 'bool', 'ignore': 'function', 'copy_function': 'function', 'ignore_dangling_symlinks': 'bool', 'dirs_exist_ok': 'bool', 'ignore_errors': 'bool', 'extra_args': 'list', 'description': 'str', 'extensions': 'list', 'extract_dir': 'str', 'peer': 'tuple', 'rest': 'int', 'acct': 'str', 'blocksize': 'int', 'facts': 'list', 'fromname': 'str', 'toname': 'str', 'dirname': 'str', 'check_hostname': 'str', 'qname_aware_attrs': 'str', 'buflen': 'int', 'is_argument': 'bool', 'method_name': 'str', 'dirs': 'str', 'errorlevel': 'int', 'fullurl': 'str', 'extension': 'str', 'newfile': 'str', 'toplevel': 'int', 'field_names': 'str', 'extra_objects': 'str', 'strip_text': 'str', 'entityName': 'str', 'profile': 'str', 'flushLevel': 'int', 'extra_link_args': 'str', 'stacklevel': 'int', 'appname': 'str', 'field_name': 'str', 'default_name': 'str', 'respect_handler_level': 'int', 'newname': 'str', 'buffer_size': 'int', 'local_hostname': 'str', 'targetpath': 'str', 'extra_preargs': 'str', 'close_fileobj': 'str', 'libname': 'str', 'direct': 'str', 'extrasaction': 'str', 'text_or_uri': 'str', 'ext_name': 'str', 'notationName': 'str', 'flags_or_addr': 'int', 'sampwidth': 'int', 'qname_aware_tags': 'str', 'tabsize': 'int', 'ssl_context': 'str', 'size': 'int', 'is_parameter_entity': 'bool', 'oldname': 'str', 'allow_nan': 'bool', 'time_string': 'str', 'src_dir': 'str', 'epilog': 'str', 'fqname': 'str', 'plat_name': 'str', 'output_progname': 'str', 'subdir': 'str', 'is_pe': 'bool', 'extra_compile_args': 'str', 'fileobj': 'str', 'package_dir': 'str', 'compname': 'str', 'extra': 'str', 'is_class': 'bool', 'max_length': 'int', 'partname': 'str', 'path_specified': 'str', 'endchars': 'str', 'build_dir': 'str', 'env_dir': 'str', 'cert_file': 'str', 'module_name': 'str', 'help_string': 'str', 'counts': 'int', 'other_path': 'str', 'target_is_directory': 'str', 'codecname': 'str', 'funcname': 'str', 'tagname': 'str', 'date_string': 'str', 'fromfile_prefix_chars': 'str', 'comment_url': 'str', 'attrname': 'str', 'optname': 'str', 'key_file': 'str', '_ignored_flags': 'int', 'is_safe': 'bool', 'targetname': 'str', 'name_finfo_dlen_rlen': 'str', 'copybufsize': 'int', 'fileno': 'str', 'skip_host': 'str', 'rename': 'str', 'replace_paths': 'str', 'blksize': 'int', 'hash_name': 'str', 'fixer_names': 'str', 'ename': 'str', 'mailhost': 'str', 'ignore_zeros': 'bool', 'libnames': 'str', 'qnames': 'str', 'convert_charrefs': 'str', 'fieldnames': 'str', 'message_num': 'int', 'doctypeName': 'str', 'packagename': 'str', 'file_or_filename': 'str', 'input_charset': 'str', 'backupCount': 'int', 'newurl': 'str', 'executable_path': 'str', 'option_strings': 'str', 'file_info': 'str', 'maxheaderlen': 'int', 'outputfile': 'str', 'tarfile': 'str', 'name_size': 'str', 'logdir': 'str', 'allow_broadcast': 'bool', '_charset': 'str', 'basename': 'str', 'use_last_error': 'bool', 'display_name': 'str', 'counter': 'int', 'request_text': 'str', 'sslcontext': 'str', 'base_url': 'str', 'len': 'int', 'faultString': 'str', 'is_authenticated': 'bool', 'arcname': 'str', 'path_pattern': 'str', 'dklen': 'int', 'newChild': 'str', 'oldChild': 'str', 'refChild': 'str', 'exc_info': 'bool', 'delim': 'str', 'feature': 'str', 'parameters': 'dict', 'root': 'str', 'stem': 'str', 'call_list': 'list', 'blankline': 'str', 'align': 'str', 'lines': 'list', 'font': 'str', 'hdlr': 'function', 'inheritable': 'bool', 'restype': 'type', 'info': 'str', 'nchannels': 'int', 'framerate': 'int', 'optionstr': 'str', 'content_manager': 'object', 'styles': 'list', 'mechanism': 'str', 'authobject': 'object', 'oldmailbox': 'str', 'newmailbox': 'str', 'limits': 'dict', 'records': 'list', 'option_list': 'list', 'password_mgr': 'object', 'nonce': 'str', 'algorithm': 'str', 'builder': 'object', 'server_title': 'str', 'server_documentation': 'str', 'callable': 'function', 'partial': 'function', 'defects': 'list', 'allowcomments': 'bool', 'hide': 'bool', 'to': 'str', 'utc': 'bool', 'element_factory': 'type', 'dispatcher': 'object', 'dec': 'int', 'plat': 'str', 'message_spec': 'str', 'second': 'int', 'logtype': 'str', 'multithread': 'bool', 'bhi': 'int', 'stdscr': 'object', 'translate': 'dict', 'decl': 'str', 'persistent': 'bool', 'delayfunc': 'function', 'exp': 'float', 'lprefix': 'str', 'rounds': 'int', 'variable': 'str', 'currentTime': 'str', 'space_around_delimiters': 'bool', 'old': 'str', 'ciphers': 'list'}
    for api in apis:
        api.setdefault("output_types", set())
        api.setdefault("input_values", {})
        for p in api.get("params", []):
            if not api["input_types"].get(p):
                t = NAME_TYPES.get(p)
                if not t and p and not p.startswith("_"):
                    t = "str"
                if t:
                    api["input_types"][p] = {t}

        defaults = api.get("defaults", [])
        params = api.get("params", [])
        for i, raw in enumerate(defaults[-len(params):]) if params else []:
            p = params[i]
            if api["input_types"].get(p):
                continue
            try:
                v = ast.literal_eval(raw)
            except Exception:
                continue
            t = type(v).__name__
            if t == "NoneType":
                continue
            api["input_types"][p] = {t}
    def infer_return(expr):
        if expr is None:
            return None
        try:
            node = ast.parse(expr.strip(), mode="eval").body
        except Exception:
            return None
        if isinstance(node, ast.Constant):
            return type(node.value).__name__
        if isinstance(node, (ast.List, ast.Tuple, ast.Set, ast.Dict)):
            return type(node).__name__
        if isinstance(node, ast.Call):
            name = ast.unparse(node.func)
            if name in ("len", "int", "hash", "id", "abs", "round", "index", "count"):
                return "int"
            if name in ("str", "repr"):
                return "str"
            if name in ("float",):
                return "float"
            if name in ("bool", "isinstance", "issubclass", "hasattr"):
                return "bool"
            if name in ("bytes", "bytearray"):
                return "bytes"
            if name in ("list", "tuple", "dict", "set"):
                return name
        if isinstance(node, ast.BinOp):
            return "int" if isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)) else "float"
        if isinstance(node, ast.Compare):
            return "bool"
        if isinstance(node, ast.Name):
            if node.id == "self":
                return "self"
            if node.id in ("comments", "resp", "result", "line", "s", "data", "text", "name"):
                return "str"
            return None
        if isinstance(node, ast.Attribute):
            return "str"
        expr_l = expr.lower()
        if "join(" in expr_l or "startswith" in expr_l:
            return "str"
        if " is not none" in expr_l or " and " in expr_l or "all(" in expr_l:
            return "bool"
        if ".fileno()" in expr_l or "sum(" in expr_l:
            return "int"
        if "keysview" in expr_l or "valuesview" in expr_l:
            return "list"
        return None

    for api in apis:
        types = set()
        for expr in api.get("returns", []):
            t = infer_return(expr)
            if t:
                types.add(t)
        if types:
            api["output_types"] = types

    return result

def buildChains(apidesc) : 
    global all_apis  

    functions = list(apidesc["functions"])

    methods =   []
    for cls in apidesc["classes"]:
        for method in cls["functions"]:
            method["parent_class"] = cls["name"]
            methods.append(method) 

    all_apis = list({api["api_id"]: api for api in reversed(functions + methods)}.values())

    data = None
    print('WTF : ' , sys.argv)
    if   len(sys.argv) > 1 and sys.argv[1] == "SHIT"  : 
        try :  
            with open("data.json", "r", encoding="utf-8") as f:
                data = json.load(f)
        except : 
            pass

    if data : 
        return data

    print(f"We have: {[x['name'] for x in apidesc['functions']]}")
    # L1 fuzzing

    # We find  the input match output between functions

    # Call sequence mutation
    chains1 = []
    # Case 1 : B(A_output)
    for source in all_apis:
        for output in source.get("output_types", set()):
            outputs = output[1] if isinstance(output, tuple) else [output]

            for target in all_apis:

                inputs = [target["input_types"].get(name, set())
                          for name in target["params"]]
                if len(outputs) == len(inputs) and all(out in inp for out, inp in zip(outputs, inputs)):
                    chains1.append({
                        "source": source["api_id"],
                        "target": target["api_id"],
                        "unpack_return": isinstance(output, tuple),
                    }) 
    # Case 2  : B(other_args, A_output)
    chains2 = []
    for source in all_apis:
        for output in source.get("output_types", set()):
            output_type = output[0] if isinstance(output, tuple) else output

            for target in all_apis:
                for index, name in enumerate(target["params"]):
                    input_types = target["input_types"].get(name, set())
                    if output_type in input_types:
                        chains2.append({
                            "source": source["api_id"],
                            "target": target["api_id"],
                            "target_arg": index

                        })
    # Case 3 : Mutable arguments like a fucking list
    chains3 = []
    for source in all_apis:
        for arg_index, name in enumerate(source["params"]):
            types = source["input_types"].get(name, set())
            for input_type in types:
                if input_type not in IMMUTABLE:
                    for target in all_apis:
                        if target["api_id"] == source["api_id"]:
                            continue

                        for target_index, target_name in enumerate(target["params"]):
                            target_types = target["input_types"].get(target_name, set())
                            if input_type in target_types:
                                chains3.append({
                                    "source": source["api_id"],
                                    "source_arg": arg_index,
                                    "target": target["api_id"],
                                    "target_arg": target_index,
                                })
                            # mutable
    # Case 4 : shared link  , Class Object shit 

    chain_shared_obj =  []
    for cl in apidesc['classes']: 
        res  = {}
        init_method = ([x  for x in cl['functions'] if x['name'] == '__init__' ] or [None] )[0] 
        nor_methods = ([x  for x in cl['functions'] if x['name'] != '__init__' ] or [None] )

        # link from init -> method
        for  nor in nor_methods :
            if nor is None:
                continue

            if init_method :  
                chain_shared_obj.append({
                    "parent_class" : cl['name'],
                    "source" : init_method['api_id'],
                    "target" : nor['api_id'],
                    })

            # link from method -> method
            for target_method in nor_methods:
                if target_method is None or target_method['api_id'] == nor['api_id']:
                    continue

                chain_shared_obj.append({
                    "parent_class" : cl['name'],
                    "source" : nor['api_id'],
                    "target" : target_method['api_id'],
                    })


    # Combine full chain with matching from with to
    # SLOP ALERT , I dont know dsa sorry guys
    link_groups = (chains1, chains2, chains3, chain_shared_obj)
    outgoing_links = {}
    for case_number, links in enumerate(link_groups, start=1):
        for link in links:
            outgoing_links.setdefault(link["source"], []).append(
                (case_number, link)
            )

    constructors = {}
    for cls in apidesc["classes"]:
        init_method = next(
            (func for func in cls["functions"] if func["name"] == "__init__"),
            None,
        )
        if init_method:
            module = init_method["api_id"][0]
            constructors[(module, cls["name"])] = init_method["api_id"]

    fuzz_input_types = {
        "bytes", "str", "IO", "BytesIO", "StringIO", "ANY",
        "int", "float", "bool",
    }
    BLOCK_MODULES = ("getpass", "cmd", "code", "codeop", "pydoc",
                     "webbrowser", "tkinter", "turtle", "pdb", "pty",
                     "ensurepip", "ssl", "socketserver")
    BLOCK_FUNCS = ("chmod", "chown", "remove", "unlink", "rmdir", "rmtree",
                   "removedirs", "rename", "replace", "truncate", "mkdir",
                   "makedirs", "symlink", "kill", "system", "popen",
                   "execv", "execl", "spawn", "terminate", "unlink")
    fuzz_points = []
    for api in all_apis:
        if any(m in api["api_id"][0] for m in BLOCK_MODULES):
            continue
        if any(f in api["name"].lower() for f in BLOCK_FUNCS):
            continue
        for arg_index, arg_name in enumerate(api["params"]):
            for input_type in api["input_types"].get(arg_name, set()):
                if input_type in fuzz_input_types:
                    fuzz_points.append({
                        "api": api,
                        "arg_index": arg_index,
                        "arg_name": arg_name,
                        "input_type": input_type,
                    })

    def edge_signature(case_number, link):
        return (
            case_number,
            link["source"],
            link["target"],
            link.get("source_arg"),
            link.get("target_arg"),
            link.get("parent_class"),
            link.get("unpack_return"),
        )

    ordered = []
    modules_seen = set()
    for fp in fuzz_points:
        mod = Path(fp["api"]["api_id"][0]).stem
        if mod not in modules_seen:
            modules_seen.add(mod)
            ordered.append(fp)
    ordered += [fp for fp in fuzz_points if fp not in ordered]

    queue = []
    seen_chains = set()
    queue_limit = 12000
    max_chains = 12000
    for fuzz_point in ordered:
        if len(queue) >= queue_limit:
            break

        entrypoint = fuzz_point["api"]
        parent_class = entrypoint.get("parent_class")
        constructor = constructors.get(
            (entrypoint["api_id"][0], parent_class)
        )

        constructor_link = None
        if constructor and entrypoint["name"] != "__init__":
            constructor_link = next(
                (
                    link
                    for link in chain_shared_obj
                    if link["source"] == constructor
                    and link["target"] == entrypoint["api_id"]
                ),
                None,
            )
        if constructor_link:
            apis = [constructor, entrypoint["api_id"]]
            steps = [(4, constructor_link)]
        else:
            apis = [entrypoint["api_id"]]
            steps = []

        signature = (
            tuple(apis),
            fuzz_point["arg_index"],
            fuzz_point["input_type"],
            tuple(edge_signature(case, link) for case, link in steps),
        )
        if signature not in seen_chains:
            seen_chains.add(signature)
            queue.append({
                "apis": apis,
                "steps": steps,
                "fuzz_point": {
                    "api_id": entrypoint["api_id"],
                    "arg_index": fuzz_point["arg_index"],
                    "arg_name": fuzz_point["arg_name"],
                    "input_type": fuzz_point["input_type"],
                },
            })

    max_chain_length = 5
    bfs_cap = max_chains * 2
    expansion_budget = max_chains

    # Reserve expansion budget for every depth. The one-hop pass below used
    # to consume the whole cap, so BFS never got a chance to create a chain
    # longer than two APIs.
    depth_caps = {}
    remaining = expansion_budget
    for depth in range(2, max_chain_length + 1):
        slots_left = max_chain_length - depth
        cap = remaining if slots_left == 0 else max(1, remaining // 2)
        depth_caps[depth] = cap
        remaining -= cap
    depth_counts = {depth: 0 for depth in depth_caps}

    full_chains = list(queue)
    # Give each seed a chance to reach a nearby consumer before the global
    # budget is spent on the huge fan-out of the first few APIs. Rare,
    # descriptive argument names tend to be the more useful value-flow sinks.
    from collections import Counter
    arg_frequency = Counter(
        name for api in all_apis for name in api["params"]
    )
    api_by_id = {api["api_id"]: api for api in all_apis}

    def add_generated_chain(new_chain):
        new_chain["generated"] = True
        full_chains.append(new_chain)
        queue.append(new_chain)
        depth = len(new_chain["apis"])
        depth_counts[depth] = depth_counts.get(depth, 0) + 1

    for chain in queue[:]:
        if len(full_chains) >= bfs_cap:
            break
        source = chain["apis"][-1]
        next_depth = len(chain["apis"]) + 1
        if next_depth > max_chain_length:
            continue
        if depth_counts.get(next_depth, 0) >= depth_caps.get(next_depth, 0):
            continue
        local_links = [
            (case, link) for case, link in outgoing_links.get(source, [])
            if case == 2 and link["target"][0] == source[0]
            and link["target"] not in chain["apis"]
        ]
        if not local_links:
            continue
        def link_priority(item):
            target = api_by_id[item[1]["target"]]
            name = target["params"][item[1]["target_arg"]]
            return (arg_frequency[name], -len(name), target["qualname"])
        case_number, link = min(local_links, key=link_priority)
        new_apis = chain["apis"] + [link["target"]]
        new_steps = chain["steps"] + [(case_number, link)]
        signature = (
            tuple(new_apis), chain["fuzz_point"]["arg_index"],
            chain["fuzz_point"]["input_type"],
            tuple(edge_signature(case, step_link)
                  for case, step_link in new_steps),
        )
        if signature not in seen_chains:
            seen_chains.add(signature)
            add_generated_chain({"apis": new_apis, "steps": new_steps,
                                 "fuzz_point": chain["fuzz_point"]})

    queue_index = 0
    while queue_index < len(queue) and len(full_chains) < bfs_cap:
        chain = queue[queue_index]
        queue_index += 1

        if len(chain["apis"]) >= max_chain_length:
            continue

        current_api = chain["apis"][-1]
        for case_number, link in outgoing_links.get(current_api, []):
            if len(full_chains) >= bfs_cap:
                break

            target = link["target"]
            if target in chain["apis"]:
                continue

            new_apis = chain["apis"] + [target]
            new_depth = len(new_apis)
            if depth_counts.get(new_depth, 0) >= depth_caps.get(new_depth, 0):
                continue

            new_steps = chain["steps"] + [(case_number, link)]
            signature = (
                tuple(new_apis),
                chain["fuzz_point"]["arg_index"],
                chain["fuzz_point"]["input_type"],
                tuple(
                    edge_signature(case, step_link)
                    for case, step_link in new_steps
                ),
            )
            if signature in seen_chains:
                continue

            seen_chains.add(signature)
            new_chain = {
                "apis": new_apis,
                "steps": new_steps,
                "fuzz_point": chain["fuzz_point"],
            }
            add_generated_chain(new_chain)

    # Correctness runs chains in list order. Put generated value-flow chains
    # before single-API seeds so the interesting chains are not starved by a
    # 12000-entry seed queue. Chains that feed a format_spec are especially
    # valuable (they reach allocation-heavy formatting paths), so try those
    # first.
    def chain_priority(chain):
        format_flow = any(
            case == 2 and
            api_by_id[link["target"]]["params"][link["target_arg"]]
            == "format_spec"
            for case, link in chain["steps"]
        )
        return (
            not format_flow,
            not chain.get("generated", False),
            len(chain["steps"]) == 0,
            len(chain["steps"]),
        )

    full_chains.sort(key=chain_priority)

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(full_chains[:1000], f, indent=4)
    return full_chains


def  arg_resolve(args) : 
    # What problem this solving ? 

    # remove dup
    return []

def is_literal_value(value):
    """True only for values whose repr can be parsed back as a literal.

    Tracer-observed values can be arbitrary objects; their repr contains a
    memory address, which made generated harnesses differ on every run.
    """
    try:
        ast.literal_eval(repr(value))
    except (ValueError, SyntaxError, TypeError, MemoryError):
        return False
    return True


def random_value(type_name):
    if type_name == "bool":
        return random.choice([True, False])

    if type_name == "int":
        return random.randint(-1000, 1000)

    if type_name == "float":
        return random.uniform(-1000, 1000)

    if type_name == "str":
        return "".join(
            random.choices(string.printable, k=random.randint(0, 32))
        )

    if type_name == "bytes":
        return random.randbytes(random.randint(0, 32))

    if type_name == "NoneType":
        return None

    if type_name == "list":
        element_type = random.choice(["bool", "int", "float", "str", "bytes"])
        return [
            random_value(element_type)
            for _ in range(random.randint(1, 5))
        ]

    if type_name == "tuple":
        element_type = random.choice(["bool", "int", "float", "str", "bytes"])
        return tuple(
            random_value(element_type)
            for _ in range(random.randint(1, 5))
        )

    if type_name == "dict":
        key_type = random.choice(["bool", "int", "float", "str", "bytes"])
        value_type = random.choice(["bool", "int", "float", "str", "bytes"])
        return {
            random_value(key_type): random_value(value_type)
        }

    if type_name == "set":
        return set()

    return None

def  findEmtpyArgs(chains) : 
    #for chain in chains : 

        #if len(chain['steps']) == 3  : 
        #    print(chains.index(chain))
        #    exit()

# We check this chain only , later will loop all
    for  chain in chains : 
        # Find fuzzing point first
        #chain = chains[866]
        fuzzPoint = chain['fuzz_point']
        apis = chain['apis'] 

        #print(f"{len(chain['steps'])} steps , fuzz point at  : { fuzzPoint}")
        paramsPerStep = []
        for api in apis : 
            paramsPerStep.append([x for x in all_apis if x["api_id"] == tuple(api)][0]['params'])

        # Get provided input from chain
        provided_args  = set()
        for type , link in  chain['steps'] : 
            #print(f"Case {type} {link}")
            match type : 
                case 1:
                    provided_args.add((tuple(link["target"]), "ALL"))
                case  2 :
                    provided_args.add((tuple(link["target"]),link["target_arg"]))
                case  3:
                    provided_args.add((tuple(link["target"]),link["target_arg"]))
                case _ : 
                    pass

        #print(f"Provided  args   :  {provided_args}")
        unresolveArgs = []

        for api, params in zip(apis, paramsPerStep): 
            # This look up consume so large flops  ,  which is better way ? 
            api_desc = next(x for x in all_apis if x["api_id"] == tuple(api))
            default_start = len(params) - len(api_desc["defaults"])

            #print("API DESC : " , api_desc)
            for index, param in enumerate(params):
                # remove fuzz point 
                if (
                    tuple(api) == tuple(fuzzPoint["api_id"])
                    and index == fuzzPoint["arg_index"]
                ):
                    continue
                # Remove  provided args
                if (
                    (tuple(api), "ALL") in provided_args
                    or (tuple(api), index) in provided_args
                ):
                   continue
                # Use default 
                has_default = index >= default_start
                if has_default: 
                    continue

                # remove dependency supplied point
                unresolveArgs.append({
                    "api_id": tuple(api),
                    "arg_index": index,
                    "arg_name": param,
                })

        #if len(unresolveArgs) > 0 : 
            #print("Unresolved : " , unresolveArgs)
            #print("FOUND IT at index :  " , chains.index(chain))
            #exit(0)


        # Resolve args here
        #print("Provided args : " , provided_args)
        #print("Unresolved args: ",  unresolveArgs) 

        # Store object 
        object_pool = chain.setdefault("object_pool", {})
        constructor_failed = False

        for arg in unresolveArgs:
            api_desc = next(x for x in all_apis if x["api_id"] == tuple(arg["api_id"]))
            force_numeric_value = (
                arg["arg_name"] == "value"
                and "format_spec" in api_desc["params"]
            )
            observed = [
                value for value in
                api_desc.get("input_values", {}).get(arg["arg_name"], [])
                if is_literal_value(value)
            ]
            if observed and not force_numeric_value and random.random() < 0.5:
                arg["value"] = random.choice(observed)
                arg["input_type"] = arg["value"].__class__.__name__
                continue

            input_types = api_desc["input_types"].get(arg["arg_name"], set())

            library_classes = {cl["name"] for cl in apidesc["classes"]}
            if force_numeric_value:
                # Formatter.format_field(value, format_spec) accepts any
                # object. A number makes a long numeric spec reach the
                # padding-allocation path instead of being rejected by
                # str.__format__.
                selected_type = "int"
            elif input_types:
                library_candidates = input_types & library_classes
                selected_type = (
                    sorted(library_candidates)[0]
                    if library_candidates
                    else random.choice(sorted(input_types))
                )
            else:
                fallback_types = {
                    "bool", "int", "float", "str", "bytes", "NoneType",
                    "list", "tuple", "dict", "set",
                } | library_classes
                selected_type = random.choice(sorted(fallback_types))

            if selected_type in library_classes:
                if selected_type in object_pool : 
                    # Reuse object
                    arg["input_type"] = selected_type
                    arg["value"] = object_pool[selected_type]
                    continue 
                    


                # We find the shit have 2 steps : 
                print("FOUND IT at index :  " , chains.index(chain))
                print("TYPE : " , selected_type)
                print("STEPS  : " , len(chain['steps']))
                print("Chain :" ,  chain)
                # exit(0)  
                #  LIbrary type , have object previous -> reuse  else call constructor  
                # So we need a way to detect if the previous chain have a object right ? 
                # Basically when the first chain will also meet a class and call constructor
                # Just create a handle type here

                # Now construct the object
                class_desc = next(
                    cl for cl in apidesc["classes"]
                    if cl["name"] == selected_type
                )

                constructor = next(
                    (fn for fn in class_desc["functions"]
                     if fn["name"] == "__init__"), None
                )
                if constructor is None:
                    chain["valid"] = False
                    chain["failure"] = {
                        "stage": "constructor",
                        "type": selected_type,
                        "error": "no __init__ in apisec",
                    }
                    constructor_failed = True
                    break
                constructor_values = []
                default_start = (len(constructor['params']) - len(constructor['defaults'])) 
                for index, param_name in enumerate(constructor['params'])  :
                    if index >= default_start:
                        continue

                    possible_types = constructor["input_types"].get(
                        param_name, set()
                    )

                    if (
                        selected_type in {
                            "IPv4Address", "IPv6Address",
                            "IPv4Interface", "IPv6Interface",
                            "IPv4Network", "IPv6Network",
                        }
                        and param_name == "address"
                        and "int" in possible_types
                    ):
                        constructor_values.append(random.randint(0, 5))
                    else:
                        param_type = random.choice(sorted(possible_types)) if possible_types else "int"
                        constructor_values.append(random_value(param_type))


                module_name = Path(arg["api_id"][0]).stem
                if module_name not in sys.modules:
                    try:
                        __import__(module_name)
                    except Exception:
                        chain["valid"] = False
                        chain["failure"] = {"stage": "constructor",
                                            "error": "module/class unavailable"}
                        constructor_failed = True
                        break
                module = sys.modules[module_name]
                class_object = getattr(module, selected_type, None)
                if class_object is None:
                    chain["valid"] = False
                    constructor_failed = True
                    break
                try:
                    obj = class_object(*constructor_values)
                except Exception as error:
                    chain["valid"] = False
                    chain["failure"] = {
                        "stage": "constructor",
                        "type": selected_type,
                        "error": repr(error),
                    }
                    constructor_failed = True
                    break

                object_pool[selected_type] = obj
                arg["value"] = obj
                arg["input_type"] = selected_type
                continue
            else : 
                arg["input_type"] = selected_type
                arg["value"] = 6 if force_numeric_value else random_value(selected_type)

        if constructor_failed:
            print("\nInvalid chain : ", chain.get("failure"))
            continue

        chain["valid"] = True
        chain["resolved_args"] = unresolveArgs
        print("\nResolved chain : " , chain)


def chain_to_source(chain, module_name=None):
    resolved_args = chain.get("resolved_args", [])
    fuzz_point = chain["fuzz_point"]
    modules = sorted({Path(api[0]).stem for api in chain["apis"]})
    tree = ast.Module(
        body=[ast.Import(names=[ast.alias(name=m) for m in modules])],
        type_ignores=[],
    )
    argument_counter = 0
    result_counter = 0
    receiver_counter = 0
    receivers = {}

    def get_api(api_id):
        return next(
            api for api in all_apis
            if tuple(api["api_id"]) == tuple(api_id)
        )

    def value_node(arg):
        if is_literal_value(arg["value"]):
            return ast.Constant(value=arg["value"])
        # A live object cannot be written into source (its repr contains a
        # memory address). Construct a fresh instance instead; if its
        # constructor needs arguments, correctness will drop the chain.
        mod = Path(arg["api_id"][0]).stem
        return ast.Call(
            func=ast.Attribute(
                value=ast.Name(id=mod, ctx=ast.Load()),
                attr=arg["input_type"],
                ctx=ast.Load(),
            ),
            args=[],
            keywords=[],
        )

    def build_args(api_id):
        args = {
            arg["arg_index"]: value_node(arg)
            for arg in resolved_args
            if tuple(arg["api_id"]) == tuple(api_id)
        }
        if tuple(fuzz_point["api_id"]) == tuple(api_id):
            args[fuzz_point["arg_index"]] = ast.Name(
                id="fuzz_input",
                ctx=ast.Load(),
            )
        return args

    def materialize_args(args):
        nonlocal argument_counter
        for index in sorted(args):
            if isinstance(args[index], ast.Name):
                continue
            variable_name = f"arg{argument_counter}"
            argument_counter += 1
            tree.body.append(
                ast.Assign(
                    targets=[ast.Name(id=variable_name, ctx=ast.Store())],
                    value=args[index],
                )
            )
            args[index] = ast.Name(id=variable_name, ctx=ast.Load())

    def get_receiver(parent_class, api_id=None):
        nonlocal receiver_counter
        if parent_class in receivers:
            return receivers[parent_class]

        variable_name = f"obj{receiver_counter}"
        receiver_counter += 1
        mod = Path(api_id[0]).stem if api_id else module_name
        value = ast.Call(
            func=ast.Attribute(
                value=ast.Name(id=mod, ctx=ast.Load()),
                attr=parent_class,
                ctx=ast.Load(),
            ),
            args=[],
            keywords=[],
        )
        tree.body.append(
            ast.Assign(
                targets=[ast.Name(id=variable_name, ctx=ast.Store())],
                value=value,
            )
        )
        receivers[parent_class] = variable_name
        return variable_name

    first_api = chain["apis"][0]
    current_args = build_args(first_api)
    materialize_args(current_args)
    first_args = [current_args[index] for index in sorted(current_args)]

    if first_api[1].endswith(".__init__"):
        current_result = "obj0"
        current_receiver = current_result
        receiver_counter = 1
        receivers[first_api[1].rsplit(".", 1)[0]] = current_receiver
        first_func = ast.Attribute(
            value=ast.Name(id=Path(first_api[0]).stem, ctx=ast.Load()),
            attr=first_api[1].rsplit(".", 1)[0],
            ctx=ast.Load(),
        )
    else:
        current_result = "result0"
        current_receiver = None
        result_counter = 1
        first_func = ast.Attribute(
            value=ast.Name(id=Path(first_api[0]).stem, ctx=ast.Load()),
            attr=first_api[1],
            ctx=ast.Load(),
        )

    tree.body.append(
        ast.Assign(
            targets=[ast.Name(id=current_result, ctx=ast.Store())],
            value=ast.Call(func=first_func, args=first_args, keywords=[]),
        )
    )

    for case_type, link in chain["steps"]:
        target = link["target"]
        target_desc = get_api(target)

        if case_type == 1:
            source_result = ast.Name(id=current_result, ctx=ast.Load())
            if link.get("unpack_return", False):
                call_args = [ast.Starred(value=source_result, ctx=ast.Load())]
                target_args = {
                    index: ast.Subscript(
                        value=ast.Name(id=current_result, ctx=ast.Load()),
                        slice=ast.Constant(value=index),
                        ctx=ast.Load(),
                    )
                    for index in range(len(target_desc["params"]))
                }
            else:
                call_args = [source_result]
                target_args = {0: source_result}
        else:
            target_args = build_args(target)
            if case_type == 2:
                target_args[link["target_arg"]] = ast.Name(
                    id=current_result,
                    ctx=ast.Load(),
                )
            elif case_type == 3:
                target_args[link["target_arg"]] = current_args[link["source_arg"]]
            elif case_type != 4:
                raise ValueError(f"Unknown chain case: {case_type}")
            materialize_args(target_args)
            call_args = [target_args[index] for index in sorted(target_args)]

        target_parent = target_desc.get("parent_class")
        if case_type == 4 or target_parent:
            receiver = current_receiver
            if receiver is None or case_type != 4:
                receiver = get_receiver(target_parent or link["parent_class"], target)
            target_func = ast.Attribute(
                value=ast.Name(id=receiver, ctx=ast.Load()),
                attr=target[1].rsplit(".", 1)[-1],
                ctx=ast.Load(),
            )
            current_receiver = receiver
        else:
            target_func = ast.Attribute(
                value=ast.Name(id=Path(target[0]).stem, ctx=ast.Load()),
                attr=target[1].rsplit(".", 1)[-1],
                ctx=ast.Load(),
            )
            current_receiver = None

        result_name = f"result{result_counter}"
        result_counter += 1
        tree.body.append(
            ast.Assign(
                targets=[ast.Name(id=result_name, ctx=ast.Store())],
                value=ast.Call(func=target_func, args=call_args, keywords=[]),
            )
        )
        current_result = result_name
        current_args = target_args

    return ast.unparse(ast.fix_missing_locations(tree))


def write_harnesses(chains, module_name, output_path="harness.py"):
    harnesses = []
    for index, chain in enumerate(chains):
        try:
            source = chain_to_source(chain, module_name)
        except Exception as error:
            source = f"# Could not generate chain {index}: {error!r}"
        harnesses.append(f"# Chain {index}\n{source}")

    Path(output_path).write_text("\n\n===\n\n".join(harnesses))



def phase3() : 
    # L2 fuzzing

    pass



code = """
class Calculator:
    def divide(self, a: int, b=1) -> float:
        if b == 0:
            raise ValueError("b cannot be zero")

        try:
            return a / b
        except TypeError:
            return  0


def greet(name="world"):
    return "Hello " + name
""" 

filePath = "./cpython/Lib/ipaddress.py"
#testPath =  "./cpython/Lib/test/test_colorsys.py"


#print(code)
MODE = sys.argv[1] if len(sys.argv) > 1 else "all"

if MODE in ("genspec", "all"):
    apidesc = phase1_global()
    with open("apisec.json", "wb") as f:
        f.write(pickle.dumps(apidesc))
    print("apisec written:", len(apidesc["functions"]), "functions")
    if MODE == "genspec":
        sys.exit(0)

if MODE in ("build", "all"):
    if not Path("apisec.json").exists():
        sys.exit("apisec.json missing: run 'python3 shit.py genspec' first")
    with open("apisec.json", "rb") as f:
        apidesc = pickle.loads(f.read())

print(apidesc['imports'])
# Deterministic argument resolution keeps harness indices stable across runs,
# otherwise a killed correctness pass can never resume from its checkpoint.
random.seed(0)
full_chains = buildChains(apidesc)
args = findEmtpyArgs(full_chains) 
write_harnesses(full_chains, Path(filePath).stem)

# A checkpoint refers to chain indices, so it is only valid for the exact
# generated harness. Random argument resolution can change those indices'
# code between builds.
checkpoint_hash = hashlib.sha256(Path("harness.py").read_bytes()).hexdigest()
checkpoint_meta = Path("valid_harness.sha256")
if not checkpoint_meta.exists() or checkpoint_meta.read_text().strip() != checkpoint_hash:
    Path("valid_harness.jsonl").write_text("")
    checkpoint_meta.write_text(checkpoint_hash)


# Get the longest chains ? 

if full_chains:
    max_index = max(
        range(len(full_chains)),
        key=lambda i: len(full_chains[i].get("steps", []))
    )
    print("Max index:", max_index)
    print("Max steps:", len(full_chains[max_index].get("steps", [])))
    print(f"testing chain : " , pickle.dumps(full_chains[max_index]))
else:
    print("No chains generated")


# ---- 4.3.3 correctness analysis + fuzz.py generation ----
observed_pool = []
for api in all_apis:
    for values in api.get("input_values", {}).values():
        observed_pool.extend(v for v in values if is_literal_value(v))


def reroll_args(src, attempt, idx):
    random.seed(idx * 10 + attempt)
    out = []
    for line in src.splitlines(keepends=True):
        if not line.startswith("arg"):
            out.append(line)
            continue
        head, sep, tail = line.partition("=")
        if not sep:
            out.append(line)
            continue
        try:
            old = ast.literal_eval(tail.strip())
        except (ValueError, SyntaxError):
            out.append(line)
            continue
        pool = [v for v in observed_pool if type(v) is type(old)]
        if pool and random.random() < 0.5:
            new = random.choice(pool)
        elif isinstance(old, str):
            new = "".join(random.choices(string.printable,
                                         k=random.randint(0, 32)))
        elif isinstance(old, bool):
            new = random.choice([True, False])
        elif isinstance(old, int):
            new = random.randint(-5, 1000)
        elif isinstance(old, float):
            new = random.uniform(-1000, 1000)
        else:
            out.append(line)
            continue
        out.append(f"{head}= {new!r}\n")
    return "".join(out)


target_name = Path(filePath).name
static_raised = set(findall(r"raise\s+(\w+)", Path(filePath).read_text()))
covered = set()
expected_exceptions = set()
api_index = {api["api_id"]: api for api in all_apis}


def make_seeds(chain):
    fp = chain["fuzz_point"]
    api = api_index[tuple(fp["api_id"])]
    out = [(v, True) for v in
           api.get("input_values", {}).get(fp["arg_name"], [])[:8]]
    t = fp["input_type"]
    if t in ("int", "float"):
        out += [(0, True), (1, True), (-1, False)]
    elif t == "str":
        # A numeric width is a well-formed format specifier for both strings
        # and numbers; this also exercises capwords -> format_field.
        if any(case == 2 and
               api_index[link["target"]]["params"][link["target_arg"]]
               == "format_spec" for case, link in chain["steps"]):
            out += [("3", True), ("", False)]
        else:
            out += [("a", True), ("", False)]
    elif t == "bool":
        out += [(True, True), (False, True)]
    elif t == "bytes":
        out += [(b"a", True), (b"", False)]
    return out or [("x", False)]


def is_library_error(e):
    cls = type(e)
    return cls.__module__ != "builtins" or cls.__name__ in static_raised


import subprocess


def run_chain(code, seed, targets, timeout=3):
    with tempfile.TemporaryDirectory(prefix="tinyfuzz_chain_") as tmp:
        base = Path(tmp)
        (base / "code.py").write_text(code)
        (base / "seed.pkl").write_bytes(pickle.dumps(seed))
        (base / "targets.pkl").write_bytes(pickle.dumps(tuple(targets)))
        out = base / "out.pkl"
        try:
            subprocess.run(
                [sys.executable, str(Path("exec_chain.py").resolve()),
                 str(out), str(base / "code.py"),
                 str(base / "seed.pkl"), str(base / "targets.pkl")],
                timeout=timeout, stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL, cwd=base,
            )
        except subprocess.TimeoutExpired:
            return set(), None, None
        if out.exists():
            return pickle.loads(out.read_bytes())
        return set(), None, None


CHECKPOINT = Path("valid_harness.jsonl")
valid_chains = []
seen = set()
start_idx = 0
if CHECKPOINT.exists():
    for line in CHECKPOINT.read_text().splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        valid_chains.append((obj["idx"], obj["code"]))
        seen.add(obj["code"])
        start_idx = max(start_idx, obj["idx"] + 1)
    print(f"[resume] from {start_idx}, kept={len(valid_chains)}", flush=True)


def write_valid_harness():
    Path("valid_harness.py").write_text("\n\n===\n\n".join(
        f"# Chain {i}\n{code}" for i, code in valid_chains))


# Keep the file usable even if the long correctness pass is interrupted.
write_valid_harness()

for idx in range(start_idx, len(full_chains)):
    chain = full_chains[idx]
    if idx % 100 == 0:
        print(f"[correctness] {idx}/{len(full_chains)} kept={len(valid_chains)}",
              flush=True)
    try:
        src = chain_to_source(chain, Path(filePath).stem)
    except Exception:
        continue
    best = None
    targets = {Path(api[0]).name for api in chain["apis"]}
    format_spec_chain = any(
        case == 2 and
        api_index[link["target"]]["params"][link["target_arg"]]
        == "format_spec"
        for case, link in chain["steps"]
    )
    for attempt in range(3):
        cand = src if attempt == 0 else reroll_args(src, attempt, idx)
        dropped = False
        covs = []
        markers = []
        for seed, well_formed in make_seeds(chain):
            lines_hit, err, marker = run_chain(cand, seed, targets)
            if err:
                mod, name = err
            else:
                mod = name = None
            if name:
                cls = type(name, (), {})
                if name in static_raised or mod != "builtins":
                    pass
                elif well_formed:
                    dropped = True
                else:
                    expected_exceptions.add(name)
            covs.append(lines_hit)
            markers.append(marker)
            if dropped:
                break
        if dropped:
            continue
        coverage_varies = (
            len(covs) >= 2 and any(c != covs[0] for c in covs[1:])
        )
        # A numeric format spec can go down the same source line while
        # producing a different value (e.g. "3" vs ""). Keep such value-flow
        # chains even when line coverage alone cannot tell the seeds apart.
        marker_varies = (
            len(markers) >= 2 and any(m != markers[0] for m in markers[1:])
        )
        keep_by_marker = format_spec_chain and marker_varies
        if not coverage_varies and not keep_by_marker:
            continue
        chain_cov = set().union(*covs)
        if not chain_cov - covered and not keep_by_marker:
            continue
        covered.update(chain_cov)
        best = cand
        break
    if best is None:
        continue
    code = best.strip()
    if code in seen:
        continue
    seen.add(code)
    valid_chains.append((idx, code))
    with CHECKPOINT.open("a") as f:
        f.write(json.dumps({"idx": idx, "code": code}) + "\n")
    print(f"Chain {idx}: KEEP", flush=True)
    write_valid_harness()

modules = sorted({line.split()[1].split(".")[0].strip(",")
                  for _, code in valid_chains
                  for line in code.splitlines()
                  if line.startswith("import ")})

fuzz = '''"""Atheris harness: L1 driver + L2 worker."""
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


'''
ignore_names = set(expected_exceptions)
for api in all_apis:
    for exc in api.get("exceptions", []):
        name = findall(r"^[A-Za-z_][\w.]*", exc)
        if name:
            ignore_names.add(name[0])

# A MemoryError is a real finding (it is exactly the PyRTFuzz bug this chain
# targets), not a routine library exception. Do not let the harness swallow it.
ignore_names.discard("MemoryError")
ignore_names.discard("builtins.MemoryError")

fuzz += f"IGNORE_NAMES = {ignore_names!r}\n\n\n"
fuzz += '''def ignored(e):
    cls = type(e)
    return (cls.__name__ in IGNORE_NAMES or
            f"{cls.__module__}.{cls.__name__}" in IGNORE_NAMES)


'''
fuzz += f"MODULE_NAMES = {modules!r}\n\n"
for idx, code in valid_chains:
    fuzz_type = full_chains[idx]["fuzz_point"]["input_type"]
    fuzz += f"def chain_{idx}(data):\n"
    fuzz += f"    fuzz_input = decode({fuzz_type!r}, data)\n"
    fuzz += "    try:\n"
    for line in code.splitlines():
        fuzz += "        " + line + "\n"
    fuzz += "    except Exception as e:\n"
    fuzz += "        if not ignored(e):\n            raise\n\n"

fuzz += "CHAINS = {" + ", ".join(f"{i}: chain_{i}" for i, _ in valid_chains) + "}\n\n"
fuzz += '''if any(a.startswith("--chain=") for a in sys.argv):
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
        covs = [int(n) for n in re.findall(rb"cov:\\s*(\\d+)", proc.stderr)]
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
'''
Path("fuzz.py").write_text(fuzz)
