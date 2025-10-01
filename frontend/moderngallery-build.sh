# moderngallery-build.sh
#!/bin/bash

# Build the moderngallery frontend

parcel build ./src/moderngallery/css/*.scss --dist-dir dist/moderngallery/css --no-cache
parcel build ./src/moderngallery/js/*.ts --dist-dir dist/moderngallery/js --no-cache
parcel build ./src/moderngallery/js/*.js --dist-dir dist/moderngallery/js --no-cache
