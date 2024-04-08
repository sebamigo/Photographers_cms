# bastipano-build.sh
#!/bin/bash

# Build the bastipano frontend

parcel build ./src/bastipano/css/*.scss --dist-dir dist/bastipano/css --no-cache
parcel build ./src/bastipano/js/*.ts --dist-dir dist/bastipano/js --no-cache
parcel build ./src/bastipano/admin/js/*.ts --dist-dir dist/bastipano/admin/js --no-cache
parcel build ./src/bastipano/js/*.js --dist-dir dist/bastipano/js --no-cache
