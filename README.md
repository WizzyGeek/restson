# Restson - v1

Expose useful json documents over an API with little to no code

## Why

The idea is very simple, you have some simple data, which is short
enough to be hardcoded but due to various reasons
 - it has no place in a db
 - it has no place in a file

the data has to be served

Restson gives you that, with pagination, OpenAPI docs, and JMESPath query

so that you fit it in places and forget for sometime

Code is small enough to be dived into and fixed yourself 10 years down the line.

## Config
Here is a self documenting JSON config file for restson

restson.json
```json
{
    "@title": "OpenAPI docs",
    "@summary": "OpenAPI docs",
    "@description": "OpenAPI docs",
    "def": [{
        "prefix": "/prefix/for/this/router",
        "tags": ["OpenAPI tags for all routes", "foobar"],
        "include_in_schema": false, // if you wish hide all routes from openAPI

        "routes": {
            "/": {
                "file": "./foobar.json", // relative path to json data source
                "tags": ["foo"],
                "summary": "OpenAPI docs",
                "description": "OpenAPI docs",
                "deprecated": false,
                "include_in_schema": true
            },
            "/bax": {
                "file": "./foobar.json",
                "tags": ["foo"]
            }

        },
    }]
}
```

`$.defs` is an array and you can add other objects
Can be useful if you have a lot of routes with same tags etc.

All paths in the config file are resolved relative to the config file.

## Environment Variables

`RESTSON_CONFIG` - The path to the restson json config
 - defaults to `./restson.json`
 - docker image defaults to `/etc/restson/restson.json`

`WEB_CONCURRENCY` - for docker image, handled by uvicorn to set workers.
 - defaults to `1` as of Dec 30, 2026.

## What you can do

Take your data, break it up, expose it on multiple routes
Host currency data, country data, lanaguage data, standards...

Data which doesn't move much, and which is public knowledge already.

Well, these are just possibilities you can do anything
including as a one way IPC server if you are smart about it (but why?)