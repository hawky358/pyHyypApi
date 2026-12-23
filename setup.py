import setuptools

with open("README.md", "r") as fh:
    long_description = fh.read()

setuptools.setup(
    name='pyhyypapihawkmod',
    version="1.6.1",
    license='Apache Software License 2.0',
    author='hawky358',
    author_email='hawky358@users.github.com',
    description='IDS Hyyp/ADT Secure Home API',
    long_description="API for accessing IDS Hyyp. This is used by ADT Home Connect and possibly others.",
    url='https://github.com/hawky358/pyHyypApi',
    packages=setuptools.find_packages(),
    setup_requires=[
        'requests>=2.27.1',
        'setuptools'
    ],
    install_requires=[
        'requests>=2.27.1',     
        'http-ece>=1.1.0',
        'cryptography>=2.5',
        'aiohttp>=3.9.3',
        'protobuf>=6.30.2',
    ],
    python_requires = '>=3.6'
)
