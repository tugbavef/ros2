from setuptools import find_packages, setup

package_name = 'simple_py_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='tuba',
    maintainer_email='tuba@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'py_node = simple_py_pkg.simple_py_node:main',
            'counter_node = simple_py_pkg.counter_node:main',
            'first_test_node = simple_py_pkg.first_test_node:main',
            'television_node = simple_py_pkg.television:main',
            'channel_node = simple_py_pkg.channel_node:main',
            'remote_controller_node = simple_py_pkg.remote_controller:main',
            'test_channel_node = simple_py_pkg.test_channel:main',
            'test_controller_node = simple_py_pkg.test_controller:main',
        ],
    },
)