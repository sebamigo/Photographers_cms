# gallerydrop-build.sh
#!/bin/bash

# Build the gallerydrop frontend

parcel build ./src/gallerydrop/css/*.scss --dist-dir dist/gallerydrop/css --no-cache
parcel build ./src/gallerydrop/js/*.ts --dist-dir dist/gallerydrop/js --no-cache
parcel build ./src/gallerydrop/admin/js/*.ts --dist-dir dist/gallerydrop/admin/js --no-cache
parcel build ./src/gallerydrop/js/*.js --dist-dir dist/gallerydrop/js --no-cache
