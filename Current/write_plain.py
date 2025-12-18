
from Util.common_util import *

FROM = "10a"

text = read_plain(f"{FROM}.txt")

write(f"{FROM}_plain", text)
