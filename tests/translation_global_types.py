#!/usr/bin/env python3
"""Check reviewed global widths without widening adjacent byte fields.

Pooka's Free Software License.
"""
import json
from pathlib import Path
import subprocess
import sys
import tempfile


def main():
    with tempfile.TemporaryDirectory(prefix='permafrost-global-types-') as temporary:
        root=Path(temporary)
        notes=root/'notes';notes.mkdir()
        (notes/'1000.c').write_text('uint FUN_1000(void)\n{\n  return DAT_2000 + DAT_2004;\n}\n')
        (notes/'1000.tsv').write_text('G\tDAT_2000\t2000\tbyte:1\nG\tDAT_2004\t2004\tbyte:1\n')
        layout={'translation':{'pointer_bytes':8,'global_types':{'DAT_2000':'uint:4'}}}
        (root/'layout.json').write_text(json.dumps(layout))
        subprocess.run([sys.executable,'tools/ghidra/translate.py','--layout',str(root/'layout.json'),
                        '--notes',str(notes),'--out',str(root/'out'),'--manual',str(root/'none')],check=True)
        source=(root/'out/1000.c').read_text()
        assert '#define DAT_2000 (*(uint *)(0x2000U))' in source,source
        assert '#define DAT_2004 (*(byte *)(0x2004U))' in source,source
    print('Reviewed dword global view retained; adjacent byte view unchanged.')


if __name__=='__main__':main()
