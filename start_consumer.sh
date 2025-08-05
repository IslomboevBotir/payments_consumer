#!/bin/sh

echo "Start payment consumer app"

exec faststream run src.infra.faststream_app:app

