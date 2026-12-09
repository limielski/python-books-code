import unicodedata

def same_text(left, right):
    left_nfc = unicodedata.normalize("NFC", left)
    right_nfc = unicodedata.normalize("NFC", right)
    return left_nfc == right_nfc

saved = "\u0141\u00f3d\u017a"
entered = "\u0141o\u0301dz\u0301"

print(saved == entered)
print(same_text(saved, entered))
