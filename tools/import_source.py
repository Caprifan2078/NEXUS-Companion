"""Extract the reviewed source-only snapshot into a new directory."""
import hashlib
import pathlib
import stat
import shutil
import sys
import zipfile

APPROVED = {
    'Nexus_Companion_0.13_source.zip': ('cb3549e1e90592f47a1dd7841bab8da96851baac930fc98cf02593274c8d29e8', 64),
    'Nexus_Companion_0.14_source.zip': ('46f18285ef1d8675f88e15ac41ca5937e3f6a1334193b247aad4ae7ef58b52d8', 68),
    'Nexus_Companion_0.15_source.zip': ('0dd969fd08206fa568bbfe17fdbf6f3bfcbd98666afae6ac3ce5a2878454a08b', 71),
    'Nexus_Companion_0.16_source.zip': ('aaa1737af7beb3225ce2ac746aa638935fe7c1eb4d2d8dd9d83a07211623755a', 75),
    'Nexus_Companion_0.17_source.zip': ('a65261ce17599bcdbc5f536736cb105fd055297fd39c568d126f401f1d1d7578', 78),
    'Nexus_Companion_0.18_source.zip': ('002c8fdddf568f12496cf4a553045441da4fc90124f1fd3f0b216e3edece49f3', 81),
    'Nexus_Companion_0.19_source.zip': ('a79f05a31a342ed5f79216ec6e726c7685edd4b30b348b99c1ca7d677faa89bc', 85),
    'Nexus_Companion_0.20_source.zip': ('71c96fbea45e544b383b93f6b09ab85cb5cdfbd3ff29b3163cf549864446f293', 89),
    'Nexus_Companion_0.21_source.zip': ('b48b61fa596e0372094ab5350ac31b7cc868b2b51c2ecaf8aa8dd5117cbfb499', 93),
    'Nexus_Companion_0.22_source.zip': ('2304515b05d966bb20ba92e2dc92367a6a9144017b4b4edea665a612fd174ce2', 96),
    'Nexus_Companion_0.23_source.zip': ('2d4a1c39d6f51fb11cd7c1e4af7d2ad98466102086968baedbe5d8d814662b8d', 98),
    'Nexus_Companion_0.24_source.zip': ('b0b1286d512a0afaf20d92d9fcc3fff07bdb508792ca47f570e6abd6c17c62c5', 101),
    'Nexus_Companion_0.25_source.zip': ('1e4e5cfc0822052023d7a973e3ddff11df85a62678cf64b677ed17e477b49ef7', 103),
    'Nexus_Companion_0.26_source.zip': ('0fe9d035edafb19ea553e34d6db6b1fff8f64f2e5f4371402feac1526be3c776', 107),
    'Nexus_Companion_0.27_source.zip': ('9fa9dcc8257459971142b7c32731d8042f894231f620c85649895902a0791468', 108),
    'Nexus_Companion_0.28_source.zip': ('61d4c53f6b3d7ae600c37d76406abbfad4f110848c102fca002d97d5f778cf5a', 111),
    'Nexus_Companion_0.29_source.zip': ('075c72abccaf35863c4e8ce2ce2132903d83beeeb538c671bd34e16383cda9b9', 116),
    'Nexus_Companion_0.30_source.zip': ('ee3b096ebc1e54953fd2548b4e817da8dfc1e9afb52506c4e98df5bc04b7b75a', 120),
    'Nexus_Companion_0.31_source.zip': ('ed1855b509aa7d858988ac14f3c5956d7e7aabeae80522a6e2a3cf5c7e5005bc', 123),
    'Nexus_Companion_0.32_source.zip': ('a847cf4dca98229baecb856bc1add2dc8b8f8c05f10a611bab93cca6672ab1a8', 126),
    'Nexus_Companion_0.33_source.zip': ('02ebff4e30f0b96afe008750bdd352376b712dc88a2f6083f0f13a336c68acb5', 130),
    'Nexus_Companion_0.34_source.zip': ('ab024feb9525d7709665f49031fce2ff500069f3db2f39e6ad9fafe72c420cb8', 132),
    'Nexus_Companion_0.35_source.zip': ('1078c4b17bcd7190a5bbe761e3edb91b89828d075f8ab5754af04fd2aa658e48', 134),
    'Nexus_Companion_0.36_source.zip': ('cf6f9024813917ee42184311679989438c9a32560ab59c0e3dab02ff66b2484d', 138),
    'Nexus_Companion_0.37_source.zip': ('8f78aed4100d2c4f2e3c8fcc976ca1edc9fd22a97bde7d938f731df053b2c861', 143),
    'Nexus_Companion_0.38_source.zip': ('bdb31ee70c3ec6412eeaeb8f57356cca478a8d9403bd336159a1a83766da245a', 145),
    'Nexus_Companion_0.39_source.zip': ('19767f693131a3f57c1a1e669a09a546d050612d620d0e8595a0c2ac7185e247', 146),
    'Nexus_Companion_0.40_source.zip': ('c8cf54f81f7db1bbeb2ea8cfea05ed3b755e170946a1e8d3f519cd1245dbc595', 150),
    'Nexus_Companion_0.41_source.zip': ('cfcd017a4255fb46d0525285ce605bc8add63c7442501b5d603b527f9ae0abb1', 151),
    'Nexus_Companion_0.42_source.zip': ('7562042d06c18b22e27b5d3b23aefe3b45cdd86151519f4b13dc427c40c5aec3', 155),
    'Nexus_Companion_0.43_source.zip': ('ef3066d7487a484ce747446608ada4a81fef5885180a46bb6eea350d8cdd618c', 159),
    'Nexus_Companion_0.44_source.zip': ('1ba7dcab8aee8e4b5eb471e2b8cb91305830a1a8fa67e302062bdd5a5c066dab', 163),
    'Nexus_Companion_0.45_source.zip': ('a96b60f84fd00c7106cbce5114779c334a6aa5c68fd4cb80151a4c27293aa454', 165),
    'Nexus_Companion_0.46_source.zip': ('a6831efb773656b3ebab80b16513a669578474e65c8249b7860e978a67575217', 170),
    'Nexus_Companion_0.47_source.zip': ('0160f68f272706cc1ddae7c16ce4b468a7db203a651713a734ecbaa19fbc6aa0', 171),
    'Nexus_Companion_0.48_source.zip': ('614881377d85b785c561d6c648d30f4a64a902a24253e5eafe939e1f088265bb', 174),
}


def extract(archive: pathlib.Path, destination: pathlib.Path) -> None:
    if destination.exists() or destination.is_symlink():
        raise ValueError('destination already exists')
    with archive.open('rb') as source:
        data = source.read(1_000_001)
    if len(data) > 1_000_000:
        raise ValueError('archive too large')
    approved = APPROVED.get(archive.name)
    if approved is None or hashlib.sha256(data).hexdigest() != approved[0]:
        raise ValueError('unapproved source archive SHA-256')
    import io
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        entries = z.infolist()
        if len(entries) != approved[1] or sum(i.file_size for i in entries) > 1_000_000:
            raise ValueError('unexpected source manifest size')
        names = set()
        exact_names = set()
        for entry in entries:
            name = entry.filename
            path = pathlib.PurePosixPath(name)
            # Keep the accepted manifest portable across Windows and POSIX.
            reserved = {'CON', 'PRN', 'AUX', 'NUL', 'CONIN != name or path.is_absolute() or '..' in path.parts
                    or '\\' in name or ':' in name or name.casefold() in names
                    or entry.is_dir() or stat.S_ISLNK(entry.external_attr >> 16)):
                raise ValueError('unsafe archive entry: ' + name)
            if not (name == '.github/workflows/ci.yml' or (len(path.parts) == 1 and
                    (name in {'.gitignore', 'go.mod', 'index.html', 'README.md', 'TEST_RESULTS.txt'}
                     or path.suffix in {'.go', '.py'} or (name.startswith('CHANGELOG_') and path.suffix == '.md')))):
                raise ValueError('unexpected path: ' + name)
            names.add(name.casefold())
            exact_names.add(name)
        if not {'go.mod', 'main.go', 'index.html', '.github/workflows/ci.yml'} <= exact_names:
            raise ValueError('required source missing')
        destination.mkdir()
        try:
            for entry in entries:
                target = destination.joinpath(*pathlib.PurePosixPath(entry.filename).parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open('xb') as f:
                    f.write(z.read(entry))
        except BaseException:
            # Only clean up a destination created by this invocation.
            shutil.rmtree(destination)
            raise
    print(f'Verified and extracted {approved[1]} source files')


def selected_archive() -> str:
    present = [name for name in APPROVED if pathlib.Path(name).is_file()]
    if not present:
        raise SystemExit('Upload an approved source archive first')
    return max(present, key=lambda name: tuple(map(int, name.split('_')[2].split('.'))))


if __name__ == '__main__':
    if sys.argv[1:] == ['--select']:
        print(selected_archive())
        raise SystemExit(0)
    if len(sys.argv) != 3:
        raise SystemExit('usage: import_source.py ARCHIVE NEW_DIRECTORY')
    name = sys.argv[1]
    if name == '--auto':
        name = selected_archive()
    extract(pathlib.Path(name), pathlib.Path(sys.argv[2]))
, 'CONOUT != name or path.is_absolute() or '..' in path.parts
                    or '\\' in name or ':' in name or name.casefold() in names
                    or entry.is_dir() or stat.S_ISLNK(entry.external_attr >> 16)):
                raise ValueError('unsafe archive entry: ' + name)
            if not (name == '.github/workflows/ci.yml' or (len(path.parts) == 1 and
                    (name in {'.gitignore', 'go.mod', 'index.html', 'README.md', 'TEST_RESULTS.txt'}
                     or path.suffix in {'.go', '.py'} or (name.startswith('CHANGELOG_') and path.suffix == '.md')))):
                raise ValueError('unexpected path: ' + name)
            names.add(name.casefold())
        if not {'go.mod', 'main.go', 'index.html', '.github/workflows/ci.yml'} <= names:
            raise ValueError('required source missing')
        destination.mkdir()
        try:
            for entry in entries:
                target = destination.joinpath(*pathlib.PurePosixPath(entry.filename).parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open('xb') as f:
                    f.write(z.read(entry))
        except BaseException:
            # Only clean up a destination created by this invocation.
            shutil.rmtree(destination)
            raise
    print(f'Verified and extracted {approved[1]} source files')


def selected_archive() -> str:
    present = [name for name in APPROVED if pathlib.Path(name).is_file()]
    if not present:
        raise SystemExit('Upload an approved source archive first')
    return max(present, key=lambda name: tuple(map(int, name.split('_')[2].split('.'))))


if __name__ == '__main__':
    if sys.argv[1:] == ['--select']:
        print(selected_archive())
        raise SystemExit(0)
    if len(sys.argv) != 3:
        raise SystemExit('usage: import_source.py ARCHIVE NEW_DIRECTORY')
    name = sys.argv[1]
    if name == '--auto':
        name = selected_archive()
    extract(pathlib.Path(name), pathlib.Path(sys.argv[2]))
} | {
                prefix + digit for prefix in ('COM', 'LPT') for digit in '123456789¹²³'
            }
            if (any(part.endswith((' ', '.')) or part.split('.')[0].rstrip(' ').upper() in reserved
                    or any(ord(char) < 32 or char in '<>"|?*' for char in part)
                    for part in path.parts) or entry.orig_filename != name):
                raise ValueError('unsafe archive entry: ' + name)
            if (path.as_posix() != name or path.is_absolute() or '..' in path.parts
                    or '\\' in name or ':' in name or name.casefold() in names
                    or entry.is_dir() or stat.S_ISLNK(entry.external_attr >> 16)):
                raise ValueError('unsafe archive entry: ' + name)
            if not (name == '.github/workflows/ci.yml' or (len(path.parts) == 1 and
                    (name in {'.gitignore', 'go.mod', 'index.html', 'README.md', 'TEST_RESULTS.txt'}
                     or path.suffix in {'.go', '.py'} or (name.startswith('CHANGELOG_') and path.suffix == '.md')))):
                raise ValueError('unexpected path: ' + name)
            names.add(name.casefold())
        if not {'go.mod', 'main.go', 'index.html', '.github/workflows/ci.yml'} <= names:
            raise ValueError('required source missing')
        destination.mkdir()
        try:
            for entry in entries:
                target = destination.joinpath(*pathlib.PurePosixPath(entry.filename).parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open('xb') as f:
                    f.write(z.read(entry))
        except BaseException:
            # Only clean up a destination created by this invocation.
            shutil.rmtree(destination)
            raise
    print(f'Verified and extracted {approved[1]} source files')


def selected_archive() -> str:
    present = [name for name in APPROVED if pathlib.Path(name).is_file()]
    if not present:
        raise SystemExit('Upload an approved source archive first')
    return max(present, key=lambda name: tuple(map(int, name.split('_')[2].split('.'))))


if __name__ == '__main__':
    if sys.argv[1:] == ['--select']:
        print(selected_archive())
        raise SystemExit(0)
    if len(sys.argv) != 3:
        raise SystemExit('usage: import_source.py ARCHIVE NEW_DIRECTORY')
    name = sys.argv[1]
    if name == '--auto':
        name = selected_archive()
    extract(pathlib.Path(name), pathlib.Path(sys.argv[2]))
