# modernbusiness-build.sh
#!/bin/bash

# Build the modernbusiness frontend

parcel build ./src/modernbusiness/css/*.scss --dist-dir dist/modernbusiness/css --no-cache
parcel build ./src/modernbusiness/js/*.ts --dist-dir dist/modernbusiness/js --no-cache
parcel build ./src/modernbusiness/js/*.js --dist-dir dist/modernbusiness/js --no-cache
