from setuptools import setup

package_name = 'vision_py'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='haroon',
    maintainer_email='haroon@email.com',
    description='Vision package',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'camera_node = vision_py.camera_node:main',
        ],
    },
)

