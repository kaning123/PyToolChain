# CFG_EXAMPLE

## cfg for layer - cfg.json
```JSON
    {
        "name": "Layer",
        "version": "1.0",
        "description": "This is a layer for testing",
        "author": "MadBox",
        "type" : "layer",
        "reg_blocks": [
            {
                "path": null
            }
        ],
        "structures": [
            {
                "name": "block1",
                "bind" : {
                    "slots": ["slot1","slot2"],
                    "singals": ["signal1","signal2"],
                    "internal_" : {
                        "query": ["query1","query2"],
                        "pipeline" : ["pipeline1","pipeline2"]
                    }
                }
            }
        ]
    }
```
## cfg for layer - _internal.json
```JSON
    {
        "pipelines": ["pipeline1"],
        "queues" : ["queue1"]
    }
```
## cfg for layer - recv.json
```JSON
    {
        "slots" : [
            {
                "name" : "slot1",
                "type" : "file",
                "path" : null
            },
            {
                "name" : "slot2",
                "type" : "pipline"
            },
            {
                "name" : "slot3",
                "type" : "query"
            },
            {
                "name" : "slot4",
                "type" : "cmdvar",
                "header": "-"
            }
        ]
    }
```
## cfg for layer - send.json
```JSON
    {
        "singals" : [
            {
                "name" : "send1",
                "type" : "file",
                "path" : null
            },
            {
                "name" : "send2",
                "type" : "pipeline"
            },
            {
                "name" : "send3",
                "type" : "query"
            },
            {
                "name" : "send4",
                "type" : "cmdvar",
                "header" : "-"
            }
        ]
    }
```
---

## cfg for god_block - cfg.json
```JSON
    {
        "name": "BLOCK",
        "version": "1.0.0",
        "description": "",
        "type" : ["python","god_block"]
    }
```
## cfg for god_block - recv.json
```JSON
    {
        "slots" : [
            {
                "name" : "slot1",
                "type" : "file",
                "path" : null
            },
            {
                "name" : "slot2",
                "type" : "pipline"
            },
            {
                "name" : "slot3",
                "type" : "query"
            }
        ]
    }
```
## cfg for god_block - send.json
```JSON
    {
        "singals" : [
            {
                "name" : "send1",
                "type" : "file",
                "path" : null
            },
            {
                "name" : "send2",
                "type" : "pipeline"
            },
            {
                "name" : "send3",
                "type" : "query"
            }
        ]
    }
```
---

## cfg for block - cfg.json
```JSON
    {
        "name": "BLOCK",
        "version": "1.0.0",
        "description": "",
        "type" : ["python","block"],
        "DetailCfg" : {
            "pythonfile" : "block.py",
            "consoleinputdefault" : []
            },
        "executable": "block.py"
    }
```
## cfg for block - recv.json
```JSON
    {
        "slots" : [
            {
                "name" : "slot1",
                "type" : "file",
                "path" : null
            },
            {
                "name" : "slot2",
                "type" : "pipline"
            },
            {
                "name" : "slot3",
                "type" : "query"
            }
        ]
    }
```
## cfg for block - send.json
```JSON
    {
        "singals" : [
            {
                "name" : "send1",
                "type" : "file",
                "path" : null
            },
            {
                "name" : "send2",
                "type" : "pipeline"
            },
            {
                "name" : "send3",
                "type" : "query"
            }
        ]
    }
```