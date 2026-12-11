#!/bin/bash
mkdir -p out
docker run --rm -v "$PWD/out:/out" node:lts bash -c "apt-get update -qq && apt-get install -y -qq strace > /dev/null 2>&1 && mkdir /w && cd /w && npm init -y > /dev/null && strace -f -e trace=file,network,process -o /out/clean.log npm install left-pad > /dev/null 2>&1"
