"""Grade a DS-07 candidate without trusting its test runner or executing the candidate."""
import difflib
from pathlib import Path
import sys

def validate(candidate):
    base=Path(__file__).resolve().parents[1]/'shared/applications/orders'
    for f in ['test.sh','OrderTest.java','Preview.java']:
        if (candidate/f).is_symlink() or (candidate/f).read_bytes()!=(base/f).read_bytes():
            print('REJECT changed protected exercise file:',f)
            return False
    before=(base/'Order.java').read_text()
    proposed=candidate/'Order.java'
    if proposed.is_symlink() or proposed.read_text()!=before.replace('RoundingMode.DOWN','RoundingMode.HALF_UP'):
        print('REVIEW changes outside the one-line tutorial repair')
        return False
    print(''.join(difflib.unified_diff(before.splitlines(True), proposed.read_text().splitlines(True),
                                      fromfile='a/Order.java',tofile='b/Order.java')))
    print('PASS exercise diff; human and CI decisions remain separate')
    return True

if __name__=='__main__':
    sys.exit(0 if validate(Path(sys.argv[1])) else 1)
