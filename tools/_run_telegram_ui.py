import os
os.environ['PYTHONPATH']='E:\\jarvis-main\\jarvis-main'
from engine.features import execute_complex_command
print('Executing real UI action: open telegram search praveen and send hi')
res = execute_complex_command('open telegram search praveen and send hi')
print('Result:', res)
