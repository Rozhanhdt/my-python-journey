# 8-16. Imports - main program testing all import styles

# 1. import module_name
import module_name
module_name.make_shirt()

# 2. from module_name import function_name
from module_name import make_shirt
make_shirt(size='medium')

# 3. from module_name import function_name as fn
from module_name import make_shirt as fn
fn(size='small')

# 4. import module_name as mn
import module_name as mn
mn.make_shirt(size='x-large', message='Custom message')

# 5. from module_name import *
from module_name import *
make_shirt()
