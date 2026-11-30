# Tinyfuzz - full CPython Lib scan

- files: **715**
- co type: **81**
- khong co type / khong load duoc: **634**
- timeout: **39**
- NOTEST: **505**
- tong chain: **498**

| module | status | typed APIs | valid chains |
|---|---|---|---|
| __future__.py | no type | 0 | 0 |
| __phello__.foo.py | no test file | -2 | 0 |
| _aix_support.py | no test file | -2 | 0 |
| _bootlocale.py | no test file | -2 | 0 |
| _bootsubprocess.py | no test file | -2 | 0 |
| _collections_abc.py | no test file | -2 | 0 |
| _compat_pickle.py | no test file | -2 | 0 |
| _compression.py | no test file | -2 | 0 |
| _markupbase.py | no test file | -2 | 0 |
| _osx_support.py | no type | 0 | 0 |
| _py_abc.py | no test file | -2 | 0 |
| _pydecimal.py | no test file | -2 | 0 |
| _pyio.py | no test file | -2 | 0 |
| _sitebuiltins.py | no test file | -2 | 0 |
| _strptime.py | no test file | -2 | 0 |
| _threading_local.py | no test file | -2 | 0 |
| _weakrefset.py | no test file | -2 | 0 |
| abc.py | no type | 0 | 0 |
| aifc.py | no type | 0 | 0 |
| antigravity.py | no test file | -2 | 0 |
| argparse.py | error rc=1 | 19 | 0 |
| ast.py | error rc=1 | 19 | 0 |
| asynchat.py | no type | -1 | 16 |
| asyncio/__init__.py | no test file | -2 | 0 |
| asyncio/__main__.py | error rc=1 | -1 | 0 |
| asyncio/base_events.py | error rc=1 | -1 | 0 |
| asyncio/base_futures.py | no test file | -2 | 0 |
| asyncio/base_subprocess.py | no test file | -2 | 0 |
| asyncio/base_tasks.py | no test file | -2 | 0 |
| asyncio/constants.py | no test file | -2 | 0 |
| asyncio/coroutines.py | error rc=1 | -1 | 0 |
| asyncio/events.py | error rc=1 | -1 | 0 |
| asyncio/exceptions.py | no type | 0 | 0 |
| asyncio/format_helpers.py | no test file | -2 | 0 |
| asyncio/futures.py | error rc=1 | -1 | 0 |
| asyncio/locks.py | error rc=1 | -1 | 0 |
| asyncio/log.py | no test file | -2 | 0 |
| asyncio/proactor_events.py | error rc=1 | -1 | 0 |
| asyncio/protocols.py | no type | 0 | 0 |
| asyncio/queues.py | error rc=1 | -1 | 0 |
| asyncio/runners.py | error rc=1 | -1 | 0 |
| asyncio/selector_events.py | error rc=1 | -1 | 0 |
| asyncio/sslproto.py | error rc=1 | -1 | 0 |
| asyncio/staggered.py | no test file | -2 | 0 |
| asyncio/streams.py | error rc=1 | -1 | 0 |
| asyncio/subprocess.py | error rc=1 | -1 | 0 |
| asyncio/tasks.py | error rc=1 | -1 | 0 |
| asyncio/threads.py | error rc=1 | -1 | 0 |
| asyncio/transports.py | no type | 0 | 0 |
| asyncio/trsock.py | no test file | -2 | 0 |
| asyncio/unix_events.py | error rc=1 | -1 | 0 |
| asyncio/windows_events.py | error rc=1 | -1 | 0 |
| asyncio/windows_utils.py | error rc=1 | -1 | 0 |
| asyncore.py | timeout | 26 | 0 |
| base64.py | ok | 21 | 22 |
| bdb.py | error rc=1 | 6 | 0 |
| binhex.py | no type | 0 | 0 |
| bisect.py | no type | 0 | 0 |
| bz2.py | timeout | 13 | 0 |
| cProfile.py | no test file | -2 | 0 |
| calendar.py | error rc=1 | 52 | 0 |
| cgi.py | ok | 15 | 21 |
| cgitb.py | ok | 6 | 3 |
| chunk.py | no test file | -2 | 0 |
| cmd.py | timeout | 11 | 0 |
| code.py | no type | 0 | 0 |
| codecs.py | timeout | -1 | 0 |
| codeop.py | ok | 3 | 1 |
| collections/__init__.py | no test file | -2 | 0 |
| collections/abc.py | no type | 0 | 0 |
| colorsys.py | ok | 7 | 16 |
| compileall.py | no type | 0 | 0 |
| concurrent/__init__.py | no test file | -2 | 0 |
| concurrent/futures/__init__.py | no test file | -2 | 0 |
| concurrent/futures/_base.py | no test file | -2 | 0 |
| concurrent/futures/process.py | no test file | -2 | 0 |
| concurrent/futures/thread.py | no type | 0 | 0 |
| configparser.py | timeout | -1 | 0 |
| contextlib.py | ok | 17 | 0 |
| contextvars.py | no test file | -2 | 0 |
| copy.py | ok | 10 | 0 |
| copyreg.py | ok | 4 | 3 |
| crypt.py | error rc=1 | -1 | 0 |
| csv.py | error rc=1 | -1 | 0 |
| ctypes/__init__.py | no test file | -2 | 0 |
| ctypes/_aix.py | no test file | -2 | 0 |
| ctypes/_endian.py | no test file | -2 | 0 |
| ctypes/macholib/__init__.py | no test file | -2 | 0 |
| ctypes/macholib/dyld.py | no test file | -2 | 0 |
| ctypes/macholib/dylib.py | no test file | -2 | 0 |
| ctypes/macholib/framework.py | no test file | -2 | 0 |
| ctypes/test/__init__.py | no test file | -2 | 0 |
| ctypes/test/__main__.py | error rc=1 | -1 | 0 |
| ctypes/test/test_anon.py | no test file | -2 | 0 |
| ctypes/test/test_array_in_pointer.py | no test file | -2 | 0 |
| ctypes/test/test_arrays.py | no test file | -2 | 0 |
| ctypes/test/test_as_parameter.py | no test file | -2 | 0 |
| ctypes/test/test_bitfields.py | no test file | -2 | 0 |
| ctypes/test/test_buffers.py | no test file | -2 | 0 |
| ctypes/test/test_bytes.py | no test file | -2 | 0 |
| ctypes/test/test_byteswap.py | no test file | -2 | 0 |
| ctypes/test/test_callbacks.py | no test file | -2 | 0 |
| ctypes/test/test_cast.py | no test file | -2 | 0 |
| ctypes/test/test_cfuncs.py | no test file | -2 | 0 |
| ctypes/test/test_checkretval.py | no test file | -2 | 0 |
| ctypes/test/test_delattr.py | no test file | -2 | 0 |
| ctypes/test/test_errno.py | no test file | -2 | 0 |
| ctypes/test/test_find.py | no test file | -2 | 0 |
| ctypes/test/test_frombuffer.py | no test file | -2 | 0 |
| ctypes/test/test_funcptr.py | no test file | -2 | 0 |
| ctypes/test/test_functions.py | no test file | -2 | 0 |
| ctypes/test/test_incomplete.py | no test file | -2 | 0 |
| ctypes/test/test_init.py | no test file | -2 | 0 |
| ctypes/test/test_internals.py | no test file | -2 | 0 |
| ctypes/test/test_keeprefs.py | no test file | -2 | 0 |
| ctypes/test/test_libc.py | no test file | -2 | 0 |
| ctypes/test/test_loading.py | no test file | -2 | 0 |
| ctypes/test/test_macholib.py | no test file | -2 | 0 |
| ctypes/test/test_memfunctions.py | no test file | -2 | 0 |
| ctypes/test/test_numbers.py | no test file | -2 | 0 |
| ctypes/test/test_objects.py | no test file | -2 | 0 |
| ctypes/test/test_parameters.py | no test file | -2 | 0 |
| ctypes/test/test_pep3118.py | no test file | -2 | 0 |
| ctypes/test/test_pickling.py | no test file | -2 | 0 |
| ctypes/test/test_pointers.py | no test file | -2 | 0 |
| ctypes/test/test_prototypes.py | no test file | -2 | 0 |
| ctypes/test/test_python_api.py | no test file | -2 | 0 |
| ctypes/test/test_random_things.py | no test file | -2 | 0 |
| ctypes/test/test_refcounts.py | no test file | -2 | 0 |
| ctypes/test/test_repr.py | no test file | -2 | 0 |
| ctypes/test/test_returnfuncptrs.py | no test file | -2 | 0 |
| ctypes/test/test_simplesubclasses.py | no test file | -2 | 0 |
| ctypes/test/test_sizes.py | no test file | -2 | 0 |
| ctypes/test/test_slicing.py | no test file | -2 | 0 |
| ctypes/test/test_stringptr.py | no test file | -2 | 0 |
| ctypes/test/test_strings.py | no test file | -2 | 0 |
| ctypes/test/test_struct_fields.py | no test file | -2 | 0 |
| ctypes/test/test_structures.py | no test file | -2 | 0 |
| ctypes/test/test_unaligned_structures.py | no test file | -2 | 0 |
| ctypes/test/test_unicode.py | no test file | -2 | 0 |
| ctypes/test/test_values.py | no test file | -2 | 0 |
| ctypes/test/test_varsize_struct.py | no test file | -2 | 0 |
| ctypes/test/test_win32.py | no test file | -2 | 0 |
| ctypes/test/test_wintypes.py | no test file | -2 | 0 |
| ctypes/util.py | no type | 0 | 0 |
| ctypes/wintypes.py | no test file | -2 | 0 |
| curses/__init__.py | no test file | -2 | 0 |
| curses/ascii.py | no test file | -2 | 0 |
| curses/has_key.py | no test file | -2 | 0 |
| curses/panel.py | no test file | -2 | 0 |
| curses/textpad.py | no test file | -2 | 0 |
| dataclasses.py | no type | 0 | 0 |
| datetime.py | no type | 0 | 0 |
| dbm/__init__.py | no test file | -2 | 0 |
| dbm/dumb.py | no test file | -2 | 0 |
| dbm/gnu.py | no test file | -2 | 0 |
| dbm/ndbm.py | no test file | -2 | 0 |
| decimal.py | no type | 0 | 0 |
| difflib.py | timeout | -1 | 0 |
| dis.py | error rc=1 | -1 | 0 |
| distutils/__init__.py | no test file | -2 | 0 |
| distutils/_msvccompiler.py | no test file | -2 | 0 |
| distutils/archive_util.py | no test file | -2 | 0 |
| distutils/bcppcompiler.py | no test file | -2 | 0 |
| distutils/ccompiler.py | no test file | -2 | 0 |
| distutils/cmd.py | no type | 0 | 0 |
| distutils/command/__init__.py | no test file | -2 | 0 |
| distutils/command/bdist.py | no test file | -2 | 0 |
| distutils/command/bdist_dumb.py | no test file | -2 | 0 |
| distutils/command/bdist_msi.py | no test file | -2 | 0 |
| distutils/command/bdist_rpm.py | no test file | -2 | 0 |
| distutils/command/bdist_wininst.py | no test file | -2 | 0 |
| distutils/command/build.py | no test file | -2 | 0 |
| distutils/command/build_clib.py | no test file | -2 | 0 |
| distutils/command/build_ext.py | no test file | -2 | 0 |
| distutils/command/build_py.py | no test file | -2 | 0 |
| distutils/command/build_scripts.py | no test file | -2 | 0 |
| distutils/command/check.py | no test file | -2 | 0 |
| distutils/command/clean.py | no test file | -2 | 0 |
| distutils/command/config.py | no test file | -2 | 0 |
| distutils/command/install.py | no test file | -2 | 0 |
| distutils/command/install_data.py | no test file | -2 | 0 |
| distutils/command/install_egg_info.py | no test file | -2 | 0 |
| distutils/command/install_headers.py | no test file | -2 | 0 |
| distutils/command/install_lib.py | no test file | -2 | 0 |
| distutils/command/install_scripts.py | no test file | -2 | 0 |
| distutils/command/register.py | no test file | -2 | 0 |
| distutils/command/sdist.py | no test file | -2 | 0 |
| distutils/command/upload.py | no test file | -2 | 0 |
| distutils/config.py | no test file | -2 | 0 |
| distutils/core.py | no test file | -2 | 0 |
| distutils/cygwinccompiler.py | no test file | -2 | 0 |
| distutils/debug.py | no test file | -2 | 0 |
| distutils/dep_util.py | no test file | -2 | 0 |
| distutils/dir_util.py | no test file | -2 | 0 |
| distutils/dist.py | no test file | -2 | 0 |
| distutils/errors.py | no test file | -2 | 0 |
| distutils/extension.py | no test file | -2 | 0 |
| distutils/fancy_getopt.py | no test file | -2 | 0 |
| distutils/file_util.py | no test file | -2 | 0 |
| distutils/filelist.py | no test file | -2 | 0 |
| distutils/log.py | no test file | -2 | 0 |
| distutils/msvc9compiler.py | no test file | -2 | 0 |
| distutils/msvccompiler.py | no test file | -2 | 0 |
| distutils/spawn.py | no test file | -2 | 0 |
| distutils/sysconfig.py | error rc=1 | -1 | 0 |
| distutils/tests/__init__.py | no test file | -2 | 0 |
| distutils/tests/support.py | no type | 0 | 0 |
| distutils/tests/test_archive_util.py | no test file | -2 | 0 |
| distutils/tests/test_bdist.py | no test file | -2 | 0 |
| distutils/tests/test_bdist_dumb.py | no test file | -2 | 0 |
| distutils/tests/test_bdist_msi.py | no test file | -2 | 0 |
| distutils/tests/test_bdist_rpm.py | no test file | -2 | 0 |
| distutils/tests/test_bdist_wininst.py | no test file | -2 | 0 |
| distutils/tests/test_build.py | no test file | -2 | 0 |
| distutils/tests/test_build_clib.py | no test file | -2 | 0 |
| distutils/tests/test_build_ext.py | no test file | -2 | 0 |
| distutils/tests/test_build_py.py | no test file | -2 | 0 |
| distutils/tests/test_build_scripts.py | no test file | -2 | 0 |
| distutils/tests/test_check.py | no test file | -2 | 0 |
| distutils/tests/test_clean.py | no test file | -2 | 0 |
| distutils/tests/test_cmd.py | no test file | -2 | 0 |
| distutils/tests/test_config.py | no test file | -2 | 0 |
| distutils/tests/test_config_cmd.py | no test file | -2 | 0 |
| distutils/tests/test_core.py | no test file | -2 | 0 |
| distutils/tests/test_cygwinccompiler.py | no test file | -2 | 0 |
| distutils/tests/test_dep_util.py | no test file | -2 | 0 |
| distutils/tests/test_dir_util.py | no test file | -2 | 0 |
| distutils/tests/test_dist.py | no test file | -2 | 0 |
| distutils/tests/test_extension.py | no test file | -2 | 0 |
| distutils/tests/test_file_util.py | no test file | -2 | 0 |
| distutils/tests/test_filelist.py | no test file | -2 | 0 |
| distutils/tests/test_install.py | no test file | -2 | 0 |
| distutils/tests/test_install_data.py | no test file | -2 | 0 |
| distutils/tests/test_install_headers.py | no test file | -2 | 0 |
| distutils/tests/test_install_lib.py | no test file | -2 | 0 |
| distutils/tests/test_install_scripts.py | no test file | -2 | 0 |
| distutils/tests/test_log.py | no test file | -2 | 0 |
| distutils/tests/test_msvc9compiler.py | no test file | -2 | 0 |
| distutils/tests/test_msvccompiler.py | no test file | -2 | 0 |
| distutils/tests/test_register.py | no test file | -2 | 0 |
| distutils/tests/test_sdist.py | no test file | -2 | 0 |
| distutils/tests/test_spawn.py | no test file | -2 | 0 |
| distutils/tests/test_sysconfig.py | no test file | -2 | 0 |
| distutils/tests/test_text_file.py | no test file | -2 | 0 |
| distutils/tests/test_unixccompiler.py | no test file | -2 | 0 |
| distutils/tests/test_upload.py | no test file | -2 | 0 |
| distutils/tests/test_util.py | no test file | -2 | 0 |
| distutils/tests/test_version.py | no test file | -2 | 0 |
| distutils/tests/test_versionpredicate.py | no test file | -2 | 0 |
| distutils/text_file.py | no test file | -2 | 0 |
| distutils/unixccompiler.py | no test file | -2 | 0 |
| distutils/util.py | no type | 0 | 0 |
| distutils/version.py | no test file | -2 | 0 |
| distutils/versionpredicate.py | no test file | -2 | 0 |
| doctest.py | timeout | -1 | 0 |
| email/__init__.py | no test file | -2 | 0 |
| email/_encoded_words.py | no type | 0 | 0 |
| email/_header_value_parser.py | no type | 0 | 0 |
| email/_parseaddr.py | no test file | -2 | 0 |
| email/_policybase.py | no test file | -2 | 0 |
| email/base64mime.py | no test file | -2 | 0 |
| email/charset.py | no test file | -2 | 0 |
| email/contentmanager.py | no type | 0 | 0 |
| email/encoders.py | no test file | -2 | 0 |
| email/errors.py | no test file | -2 | 0 |
| email/feedparser.py | no test file | -2 | 0 |
| email/generator.py | no type | 0 | 0 |
| email/header.py | no test file | -2 | 0 |
| email/headerregistry.py | no type | 0 | 0 |
| email/iterators.py | no test file | -2 | 0 |
| email/message.py | error rc=1 | -1 | 0 |
| email/mime/__init__.py | no test file | -2 | 0 |
| email/mime/application.py | no test file | -2 | 0 |
| email/mime/audio.py | no test file | -2 | 0 |
| email/mime/base.py | no test file | -2 | 0 |
| email/mime/image.py | no test file | -2 | 0 |
| email/mime/message.py | no type | 0 | 0 |
| email/mime/multipart.py | no test file | -2 | 0 |
| email/mime/nonmultipart.py | no test file | -2 | 0 |
| email/mime/text.py | no test file | -2 | 0 |
| email/parser.py | no type | 0 | 0 |
| email/policy.py | no type | 0 | 0 |
| email/quoprimime.py | no test file | -2 | 0 |
| email/utils.py | no type | 0 | 0 |
| encodings/__init__.py | no test file | -2 | 0 |
| encodings/aliases.py | no test file | -2 | 0 |
| encodings/ascii.py | no test file | -2 | 0 |
| encodings/base64_codec.py | no test file | -2 | 0 |
| encodings/big5.py | no test file | -2 | 0 |
| encodings/big5hkscs.py | no test file | -2 | 0 |
| encodings/bz2_codec.py | no test file | -2 | 0 |
| encodings/charmap.py | no test file | -2 | 0 |
| encodings/cp037.py | no test file | -2 | 0 |
| encodings/cp1006.py | no test file | -2 | 0 |
| encodings/cp1026.py | no test file | -2 | 0 |
| encodings/cp1125.py | no test file | -2 | 0 |
| encodings/cp1140.py | no test file | -2 | 0 |
| encodings/cp1250.py | no test file | -2 | 0 |
| encodings/cp1251.py | no test file | -2 | 0 |
| encodings/cp1252.py | no test file | -2 | 0 |
| encodings/cp1253.py | no test file | -2 | 0 |
| encodings/cp1254.py | no test file | -2 | 0 |
| encodings/cp1255.py | no test file | -2 | 0 |
| encodings/cp1256.py | no test file | -2 | 0 |
| encodings/cp1257.py | no test file | -2 | 0 |
| encodings/cp1258.py | no test file | -2 | 0 |
| encodings/cp273.py | no test file | -2 | 0 |
| encodings/cp424.py | no test file | -2 | 0 |
| encodings/cp437.py | no test file | -2 | 0 |
| encodings/cp500.py | no test file | -2 | 0 |
| encodings/cp720.py | no test file | -2 | 0 |
| encodings/cp737.py | no test file | -2 | 0 |
| encodings/cp775.py | no test file | -2 | 0 |
| encodings/cp850.py | no test file | -2 | 0 |
| encodings/cp852.py | no test file | -2 | 0 |
| encodings/cp855.py | no test file | -2 | 0 |
| encodings/cp856.py | no test file | -2 | 0 |
| encodings/cp857.py | no test file | -2 | 0 |
| encodings/cp858.py | no test file | -2 | 0 |
| encodings/cp860.py | no test file | -2 | 0 |
| encodings/cp861.py | no test file | -2 | 0 |
| encodings/cp862.py | no test file | -2 | 0 |
| encodings/cp863.py | no test file | -2 | 0 |
| encodings/cp864.py | no test file | -2 | 0 |
| encodings/cp865.py | no test file | -2 | 0 |
| encodings/cp866.py | no test file | -2 | 0 |
| encodings/cp869.py | no test file | -2 | 0 |
| encodings/cp874.py | no test file | -2 | 0 |
| encodings/cp875.py | no test file | -2 | 0 |
| encodings/cp932.py | no test file | -2 | 0 |
| encodings/cp949.py | no test file | -2 | 0 |
| encodings/cp950.py | no test file | -2 | 0 |
| encodings/euc_jis_2004.py | no test file | -2 | 0 |
| encodings/euc_jisx0213.py | no test file | -2 | 0 |
| encodings/euc_jp.py | no test file | -2 | 0 |
| encodings/euc_kr.py | no test file | -2 | 0 |
| encodings/gb18030.py | no test file | -2 | 0 |
| encodings/gb2312.py | no test file | -2 | 0 |
| encodings/gbk.py | no test file | -2 | 0 |
| encodings/hex_codec.py | no test file | -2 | 0 |
| encodings/hp_roman8.py | no test file | -2 | 0 |
| encodings/hz.py | no test file | -2 | 0 |
| encodings/idna.py | no test file | -2 | 0 |
| encodings/iso2022_jp.py | no test file | -2 | 0 |
| encodings/iso2022_jp_1.py | no test file | -2 | 0 |
| encodings/iso2022_jp_2.py | no test file | -2 | 0 |
| encodings/iso2022_jp_2004.py | no test file | -2 | 0 |
| encodings/iso2022_jp_3.py | no test file | -2 | 0 |
| encodings/iso2022_jp_ext.py | no test file | -2 | 0 |
| encodings/iso2022_kr.py | no test file | -2 | 0 |
| encodings/iso8859_1.py | no test file | -2 | 0 |
| encodings/iso8859_10.py | no test file | -2 | 0 |
| encodings/iso8859_11.py | no test file | -2 | 0 |
| encodings/iso8859_13.py | no test file | -2 | 0 |
| encodings/iso8859_14.py | no test file | -2 | 0 |
| encodings/iso8859_15.py | no test file | -2 | 0 |
| encodings/iso8859_16.py | no test file | -2 | 0 |
| encodings/iso8859_2.py | no test file | -2 | 0 |
| encodings/iso8859_3.py | no test file | -2 | 0 |
| encodings/iso8859_4.py | no test file | -2 | 0 |
| encodings/iso8859_5.py | no test file | -2 | 0 |
| encodings/iso8859_6.py | no test file | -2 | 0 |
| encodings/iso8859_7.py | no test file | -2 | 0 |
| encodings/iso8859_8.py | no test file | -2 | 0 |
| encodings/iso8859_9.py | no test file | -2 | 0 |
| encodings/johab.py | no test file | -2 | 0 |
| encodings/koi8_r.py | no test file | -2 | 0 |
| encodings/koi8_t.py | no test file | -2 | 0 |
| encodings/koi8_u.py | no test file | -2 | 0 |
| encodings/kz1048.py | no test file | -2 | 0 |
| encodings/latin_1.py | no test file | -2 | 0 |
| encodings/mac_arabic.py | no test file | -2 | 0 |
| encodings/mac_croatian.py | no test file | -2 | 0 |
| encodings/mac_cyrillic.py | no test file | -2 | 0 |
| encodings/mac_farsi.py | no test file | -2 | 0 |
| encodings/mac_greek.py | no test file | -2 | 0 |
| encodings/mac_iceland.py | no test file | -2 | 0 |
| encodings/mac_latin2.py | no test file | -2 | 0 |
| encodings/mac_roman.py | no test file | -2 | 0 |
| encodings/mac_romanian.py | no test file | -2 | 0 |
| encodings/mac_turkish.py | no test file | -2 | 0 |
| encodings/mbcs.py | no test file | -2 | 0 |
| encodings/oem.py | no test file | -2 | 0 |
| encodings/palmos.py | no test file | -2 | 0 |
| encodings/ptcp154.py | no test file | -2 | 0 |
| encodings/punycode.py | no test file | -2 | 0 |
| encodings/quopri_codec.py | no test file | -2 | 0 |
| encodings/raw_unicode_escape.py | no test file | -2 | 0 |
| encodings/rot_13.py | no test file | -2 | 0 |
| encodings/shift_jis.py | no test file | -2 | 0 |
| encodings/shift_jis_2004.py | no test file | -2 | 0 |
| encodings/shift_jisx0213.py | no test file | -2 | 0 |
| encodings/tis_620.py | no test file | -2 | 0 |
| encodings/undefined.py | no test file | -2 | 0 |
| encodings/unicode_escape.py | no test file | -2 | 0 |
| encodings/utf_16.py | no test file | -2 | 0 |
| encodings/utf_16_be.py | no test file | -2 | 0 |
| encodings/utf_16_le.py | no test file | -2 | 0 |
| encodings/utf_32.py | no test file | -2 | 0 |
| encodings/utf_32_be.py | no test file | -2 | 0 |
| encodings/utf_32_le.py | no test file | -2 | 0 |
| encodings/utf_7.py | no test file | -2 | 0 |
| encodings/utf_8.py | no test file | -2 | 0 |
| encodings/utf_8_sig.py | no test file | -2 | 0 |
| encodings/uu_codec.py | no test file | -2 | 0 |
| encodings/zlib_codec.py | no test file | -2 | 0 |
| ensurepip/__init__.py | no test file | -2 | 0 |
| ensurepip/__main__.py | no type | -1 | 0 |
| ensurepip/_bundled/__init__.py | no test file | -2 | 0 |
| ensurepip/_uninstall.py | no test file | -2 | 0 |
| enum.py | timeout | -1 | 0 |
| filecmp.py | ok | 8 | 0 |
| fileinput.py | ok | 6 | 13 |
| fnmatch.py | ok | 5 | 4 |
| formatter.py | no test file | -2 | 0 |
| fractions.py | ok | 30 | 0 |
| ftplib.py | timeout | -1 | 0 |
| functools.py | error rc=1 | 7 | 0 |
| genericpath.py | ok | 11 | 1 |
| getopt.py | ok | 7 | 7 |
| getpass.py | ok | 3 | 3 |
| gettext.py | ok | 35 | 28 |
| glob.py | timeout | -1 | 0 |
| graphlib.py | ok | 4 | 0 |
| gzip.py | error rc=120 | 22 | 10 |
| hashlib.py | ok | 2 | 1 |
| heapq.py | timeout | -1 | 0 |
| hmac.py | ok | 4 | 1 |
| html/__init__.py | no test file | -2 | 0 |
| html/entities.py | no test file | -2 | 0 |
| html/parser.py | no type | 0 | 0 |
| http/__init__.py | no test file | -2 | 0 |
| http/client.py | no test file | -2 | 0 |
| http/cookiejar.py | no test file | -2 | 0 |
| http/cookies.py | no test file | -2 | 0 |
| http/server.py | no type | 0 | 0 |
| imaplib.py | error rc=1 | 34 | 0 |
| imghdr.py | ok | 14 | 13 |
| imp.py | error rc=1 | -1 | 0 |
| importlib/__init__.py | no test file | -2 | 0 |
| importlib/_bootstrap.py | no test file | -2 | 0 |
| importlib/_bootstrap_external.py | no test file | -2 | 0 |
| importlib/_common.py | no test file | -2 | 0 |
| importlib/abc.py | error rc=1 | -1 | 0 |
| importlib/machinery.py | no test file | -2 | 0 |
| importlib/metadata.py | no test file | -2 | 0 |
| importlib/resources.py | no test file | -2 | 0 |
| importlib/util.py | error rc=1 | -1 | 0 |
| inspect.py | error rc=1 | 12 | 0 |
| io.py | no type | 0 | 0 |
| ipaddress.py | timeout | -1 | 0 |
| json/__init__.py | no test file | -2 | 0 |
| json/decoder.py | no test file | -2 | 0 |
| json/encoder.py | no test file | -2 | 0 |
| json/scanner.py | no test file | -2 | 0 |
| json/tool.py | no type | 0 | 0 |
| keyword.py | no type | 0 | 0 |
| linecache.py | ok | 5 | 6 |
| locale.py | ok | 23 | 35 |
| logging/__init__.py | no test file | -2 | 0 |
| logging/config.py | no test file | -2 | 0 |
| logging/handlers.py | no test file | -2 | 0 |
| lzma.py | timeout | 10 | 0 |
| mailbox.py | timeout | -1 | 0 |
| mailcap.py | ok | 9 | 8 |
| mimetypes.py | timeout | 12 | 0 |
| modulefinder.py | ok | 15 | 7 |
| msilib/__init__.py | no test file | -2 | 0 |
| msilib/schema.py | no test file | -2 | 0 |
| msilib/sequence.py | no test file | -2 | 0 |
| msilib/text.py | no test file | -2 | 0 |
| multiprocessing/__init__.py | no test file | -2 | 0 |
| multiprocessing/connection.py | no test file | -2 | 0 |
| multiprocessing/context.py | error rc=1 | -1 | 0 |
| multiprocessing/dummy/__init__.py | no test file | -2 | 0 |
| multiprocessing/dummy/connection.py | no test file | -2 | 0 |
| multiprocessing/forkserver.py | no test file | -2 | 0 |
| multiprocessing/heap.py | no test file | -2 | 0 |
| multiprocessing/managers.py | no test file | -2 | 0 |
| multiprocessing/pool.py | no test file | -2 | 0 |
| multiprocessing/popen_fork.py | no test file | -2 | 0 |
| multiprocessing/popen_forkserver.py | no test file | -2 | 0 |
| multiprocessing/popen_spawn_posix.py | no test file | -2 | 0 |
| multiprocessing/popen_spawn_win32.py | no test file | -2 | 0 |
| multiprocessing/process.py | no test file | -2 | 0 |
| multiprocessing/queues.py | error rc=1 | -1 | 0 |
| multiprocessing/reduction.py | no test file | -2 | 0 |
| multiprocessing/resource_sharer.py | no test file | -2 | 0 |
| multiprocessing/resource_tracker.py | no test file | -2 | 0 |
| multiprocessing/shared_memory.py | no test file | -2 | 0 |
| multiprocessing/sharedctypes.py | no test file | -2 | 0 |
| multiprocessing/spawn.py | no test file | -2 | 0 |
| multiprocessing/synchronize.py | no test file | -2 | 0 |
| multiprocessing/util.py | error rc=1 | -1 | 0 |
| netrc.py | ok | 4 | 0 |
| nntplib.py | timeout | 42 | 0 |
| ntpath.py | ok | 18 | 20 |
| nturl2path.py | no test file | -2 | 0 |
| numbers.py | no test file | -2 | 0 |
| opcode.py | no test file | -2 | 0 |
| operator.py | no type | 0 | 0 |
| optparse.py | no type | -1 | 23 |
| os.py | timeout | -1 | 0 |
| pathlib.py | timeout | -1 | 0 |
| pdb.py | no type | 0 | 0 |
| pickle.py | timeout | -1 | 0 |
| pickletools.py | timeout | -1 | 0 |
| pipes.py | ok | 9 | 20 |
| pkgutil.py | ok | 14 | 3 |
| platform.py | timeout | 14 | 0 |
| plistlib.py | ok | 19 | 1 |
| poplib.py | timeout | 19 | 0 |
| posixpath.py | ok | 20 | 26 |
| pprint.py | ok | 36 | 19 |
| profile.py | error rc=1 | 15 | 0 |
| pstats.py | error rc=1 | 9 | 0 |
| pty.py | timeout | 4 | 0 |
| py_compile.py | ok | 1 | 0 |
| pyclbr.py | no type | 0 | 0 |
| pydoc.py | timeout | -1 | 0 |
| pydoc_data/__init__.py | no test file | -2 | 0 |
| pydoc_data/topics.py | no test file | -2 | 0 |
| queue.py | no type | 0 | 0 |
| quopri.py | ok | 8 | 6 |
| random.py | timeout | -1 | 0 |
| re.py | error rc=1 | -1 | 0 |
| reprlib.py | ok | 15 | 10 |
| rlcompleter.py | ok | 6 | 10 |
| runpy.py | ok | 9 | 1 |
| sched.py | timeout | 7 | 0 |
| secrets.py | ok | 4 | 3 |
| selectors.py | timeout | -1 | 0 |
| shelve.py | ok | 9 | 10 |
| shlex.py | ok | 4 | 23 |
| shutil.py | timeout | 41 | 0 |
| signal.py | timeout | -1 | 0 |
| site.py | ok | 5 | 4 |
| smtpd.py | no type | -1 | 0 |
| smtplib.py | timeout | 33 | 0 |
| sndhdr.py | ok | 12 | 8 |
| socket.py | timeout | -1 | 0 |
| socketserver.py | timeout | 14 | 0 |
| sqlite3/__init__.py | no test file | -2 | 0 |
| sqlite3/dbapi2.py | no test file | -2 | 0 |
| sqlite3/dump.py | no type | 0 | 0 |
| sqlite3/test/__init__.py | no test file | -2 | 0 |
| sqlite3/test/backup.py | no test file | -2 | 0 |
| sqlite3/test/dbapi.py | no test file | -2 | 0 |
| sqlite3/test/dump.py | no type | 0 | 0 |
| sqlite3/test/factory.py | no test file | -2 | 0 |
| sqlite3/test/hooks.py | no test file | -2 | 0 |
| sqlite3/test/regression.py | no test file | -2 | 0 |
| sqlite3/test/transactions.py | no test file | -2 | 0 |
| sqlite3/test/types.py | error rc=1 | -1 | 0 |
| sqlite3/test/userfunctions.py | no test file | -2 | 0 |
| sre_compile.py | no test file | -2 | 0 |
| sre_constants.py | no test file | -2 | 0 |
| sre_parse.py | no test file | -2 | 0 |
| ssl.py | error rc=1 | -1 | 0 |
| stat.py | no type | 0 | 0 |
| statistics.py | timeout | -1 | 0 |
| string.py | ok | 14 | 13 |
| stringprep.py | ok | 18 | 18 |
| struct.py | timeout | -1 | 0 |
| subprocess.py | no type | 0 | 0 |
| sunau.py | no type | 0 | 0 |
| symbol.py | no type | 0 | 0 |
| symtable.py | ok | 8 | 2 |
| sysconfig.py | ok | 9 | 0 |
| tabnanny.py | no type | 0 | 0 |
| tarfile.py | timeout | -1 | 0 |
| telnetlib.py | timeout | 9 | 0 |
| tempfile.py | ok | 24 | 18 |
| textwrap.py | timeout | 14 | 0 |
| this.py | no test file | -2 | 0 |
| threading.py | error rc=1 | -1 | 0 |
| timeit.py | timeout | 9 | 0 |
| tkinter/__init__.py | no test file | -2 | 0 |
| tkinter/__main__.py | error rc=1 | -1 | 0 |
| tkinter/colorchooser.py | no test file | -2 | 0 |
| tkinter/commondialog.py | no test file | -2 | 0 |
| tkinter/constants.py | no test file | -2 | 0 |
| tkinter/dialog.py | no test file | -2 | 0 |
| tkinter/dnd.py | no test file | -2 | 0 |
| tkinter/filedialog.py | no test file | -2 | 0 |
| tkinter/font.py | no test file | -2 | 0 |
| tkinter/messagebox.py | no test file | -2 | 0 |
| tkinter/scrolledtext.py | no test file | -2 | 0 |
| tkinter/simpledialog.py | no test file | -2 | 0 |
| tkinter/test/__init__.py | no test file | -2 | 0 |
| tkinter/test/support.py | error rc=1 | -1 | 0 |
| tkinter/test/test_tkinter/__init__.py | no test file | -2 | 0 |
| tkinter/test/test_tkinter/test_colorchooser.py | no test file | -2 | 0 |
| tkinter/test/test_tkinter/test_font.py | no test file | -2 | 0 |
| tkinter/test/test_tkinter/test_geometry_managers.py | no test file | -2 | 0 |
| tkinter/test/test_tkinter/test_images.py | no test file | -2 | 0 |
| tkinter/test/test_tkinter/test_loadtk.py | no test file | -2 | 0 |
| tkinter/test/test_tkinter/test_misc.py | no test file | -2 | 0 |
| tkinter/test/test_tkinter/test_simpledialog.py | no test file | -2 | 0 |
| tkinter/test/test_tkinter/test_text.py | no test file | -2 | 0 |
| tkinter/test/test_tkinter/test_variables.py | no test file | -2 | 0 |
| tkinter/test/test_tkinter/test_widgets.py | no test file | -2 | 0 |
| tkinter/test/test_ttk/__init__.py | no test file | -2 | 0 |
| tkinter/test/test_ttk/test_extensions.py | no test file | -2 | 0 |
| tkinter/test/test_ttk/test_style.py | no test file | -2 | 0 |
| tkinter/test/test_ttk/test_widgets.py | no test file | -2 | 0 |
| tkinter/test/widget_tests.py | no test file | -2 | 0 |
| tkinter/tix.py | error rc=1 | -1 | 0 |
| tkinter/ttk.py | no test file | -2 | 0 |
| token.py | no test file | -2 | 0 |
| tokenize.py | ok | 4 | 0 |
| trace.py | ok | 6 | 9 |
| traceback.py | no type | 0 | 0 |
| tracemalloc.py | error rc=1 | 35 | 0 |
| tty.py | no test file | -2 | 0 |
| turtle.py | error rc=1 | -1 | 0 |
| types.py | error rc=1 | -1 | 0 |
| typing.py | error rc=1 | 27 | 0 |
| unittest/__init__.py | no test file | -2 | 0 |
| unittest/__main__.py | error rc=1 | -1 | 0 |
| unittest/_log.py | no test file | -2 | 0 |
| unittest/async_case.py | no test file | -2 | 0 |
| unittest/case.py | no test file | -2 | 0 |
| unittest/loader.py | error rc=1 | -1 | 0 |
| unittest/main.py | error rc=1 | -1 | 0 |
| unittest/mock.py | no test file | -2 | 0 |
| unittest/result.py | no test file | -2 | 0 |
| unittest/runner.py | no test file | -2 | 0 |
| unittest/signals.py | no test file | -2 | 0 |
| unittest/suite.py | no test file | -2 | 0 |
| unittest/test/__init__.py | no test file | -2 | 0 |
| unittest/test/__main__.py | error rc=1 | -1 | 0 |
| unittest/test/_test_warnings.py | no test file | -2 | 0 |
| unittest/test/dummy.py | no test file | -2 | 0 |
| unittest/test/support.py | no type | 0 | 0 |
| unittest/test/test_assertions.py | no test file | -2 | 0 |
| unittest/test/test_async_case.py | no test file | -2 | 0 |
| unittest/test/test_break.py | no test file | -2 | 0 |
| unittest/test/test_case.py | no test file | -2 | 0 |
| unittest/test/test_discovery.py | no test file | -2 | 0 |
| unittest/test/test_functiontestcase.py | no test file | -2 | 0 |
| unittest/test/test_loader.py | no test file | -2 | 0 |
| unittest/test/test_program.py | no test file | -2 | 0 |
| unittest/test/test_result.py | no test file | -2 | 0 |
| unittest/test/test_runner.py | no test file | -2 | 0 |
| unittest/test/test_setups.py | no test file | -2 | 0 |
| unittest/test/test_skipping.py | no test file | -2 | 0 |
| unittest/test/test_suite.py | no test file | -2 | 0 |
| unittest/test/testmock/__init__.py | no test file | -2 | 0 |
| unittest/test/testmock/__main__.py | error rc=1 | -1 | 0 |
| unittest/test/testmock/support.py | no type | 0 | 0 |
| unittest/test/testmock/testasync.py | no test file | -2 | 0 |
| unittest/test/testmock/testcallable.py | no test file | -2 | 0 |
| unittest/test/testmock/testhelpers.py | no test file | -2 | 0 |
| unittest/test/testmock/testmagicmethods.py | no test file | -2 | 0 |
| unittest/test/testmock/testmock.py | no test file | -2 | 0 |
| unittest/test/testmock/testpatch.py | no test file | -2 | 0 |
| unittest/test/testmock/testsealable.py | no test file | -2 | 0 |
| unittest/test/testmock/testsentinel.py | no test file | -2 | 0 |
| unittest/test/testmock/testwith.py | no test file | -2 | 0 |
| unittest/util.py | no type | 0 | 0 |
| urllib/__init__.py | no test file | -2 | 0 |
| urllib/error.py | no test file | -2 | 0 |
| urllib/parse.py | no test file | -2 | 0 |
| urllib/request.py | no test file | -2 | 0 |
| urllib/response.py | no test file | -2 | 0 |
| urllib/robotparser.py | no type | 0 | 0 |
| uu.py | ok | 2 | 5 |
| uuid.py | no type | 0 | 0 |
| venv/__init__.py | no test file | -2 | 0 |
| venv/__main__.py | error rc=1 | -1 | 0 |
| warnings.py | no test file | -2 | 0 |
| wave.py | error rc=1 | -1 | 0 |
| weakref.py | error rc=1 | -1 | 0 |
| webbrowser.py | error rc=1 | 9 | 0 |
| wsgiref/__init__.py | no test file | -2 | 0 |
| wsgiref/handlers.py | no test file | -2 | 0 |
| wsgiref/headers.py | no test file | -2 | 0 |
| wsgiref/simple_server.py | no test file | -2 | 0 |
| wsgiref/util.py | no type | 0 | 0 |
| wsgiref/validate.py | no test file | -2 | 0 |
| xdrlib.py | ok | 19 | 26 |
| xml/__init__.py | no test file | -2 | 0 |
| xml/dom/NodeFilter.py | no test file | -2 | 0 |
| xml/dom/__init__.py | no test file | -2 | 0 |
| xml/dom/domreg.py | no test file | -2 | 0 |
| xml/dom/expatbuilder.py | no test file | -2 | 0 |
| xml/dom/minicompat.py | no test file | -2 | 0 |
| xml/dom/minidom.py | no type | 0 | 0 |
| xml/dom/pulldom.py | no type | 0 | 0 |
| xml/dom/xmlbuilder.py | no test file | -2 | 0 |
| xml/etree/ElementInclude.py | no test file | -2 | 0 |
| xml/etree/ElementPath.py | no test file | -2 | 0 |
| xml/etree/ElementTree.py | no test file | -2 | 0 |
| xml/etree/__init__.py | no test file | -2 | 0 |
| xml/etree/cElementTree.py | no test file | -2 | 0 |
| xml/parsers/__init__.py | no test file | -2 | 0 |
| xml/parsers/expat.py | no test file | -2 | 0 |
| xml/sax/__init__.py | no test file | -2 | 0 |
| xml/sax/_exceptions.py | no test file | -2 | 0 |
| xml/sax/expatreader.py | no test file | -2 | 0 |
| xml/sax/handler.py | no test file | -2 | 0 |
| xml/sax/saxutils.py | no test file | -2 | 0 |
| xml/sax/xmlreader.py | no test file | -2 | 0 |
| xmlrpc/__init__.py | no test file | -2 | 0 |
| xmlrpc/client.py | no test file | -2 | 0 |
| xmlrpc/server.py | no type | 0 | 0 |
| zipapp.py | ok | 6 | 1 |
| zipfile.py | timeout | -1 | 0 |
| zipimport.py | error rc=1 | 16 | 0 |
| zoneinfo/__init__.py | no test file | -2 | 0 |
| zoneinfo/_common.py | no test file | -2 | 0 |
| zoneinfo/_tzpath.py | no test file | -2 | 0 |
| zoneinfo/_zoneinfo.py | no test file | -2 | 0 |
