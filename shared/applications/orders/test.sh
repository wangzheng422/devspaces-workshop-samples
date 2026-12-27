#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
classes=$(mktemp -d)
trap 'rm -f "$classes/Order.class" "$classes/OrderTest.class" "$classes/Preview.class"; rmdir "$classes"' EXIT
java -m jdk.compiler/com.sun.tools.javac.Main -encoding UTF-8 -d "$classes" Order.java OrderTest.java Preview.java
java -cp "$classes" OrderTest
if [ "${1:-}" = preview ]; then
    java -cp "$classes" Preview
fi
