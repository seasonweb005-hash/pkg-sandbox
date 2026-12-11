#!/bin/bash
mkdir -p out
docker run --rm -v "$PWD/experiments/fake-pkg:/exp:ro" -v "$PWD/out:/out" node:lts bash -c "apt-get update -qq && apt-get install -y -qq strace > /dev/null 2>&1 && mkdir -p /root/.ssh && echo FAKE-KEY-123 > /root/.ssh/fake_key && cd /exp && npm pack --pack-destination /tmp > /dev/null 2>&1 && mkdir /w && cd /w && npm init -y > /dev/null && strace -f -e trace=file,network,process -o /out/trace.log npm install /tmp/totally-safe-pkg-1.0.0.tgz > /dev/null 2>&1"
