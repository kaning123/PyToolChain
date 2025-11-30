# ENV_VAR file description

This file contains the environment variables that are required for the toolchain to work properly.

## Setting up the environment variables

To set up the environment variables, follow grammar below:
This will set an environment filelink for the variable "varname" with the value "value":
```ENV_VAR 
$<varname>=<value>
# No space between $ and varname, no space between varname and =, no space between = and value, no space between value and #
```
This will set an environment variable "varname" with the value "value":
```
@<varname>=<value> 
# No space between @ and varname, no space between varname and =, no space between = and value, no space between value and #
```

## Example

```ENV_VAR 
$A=ANY #FILELINK
@B=ANY #VAR
```

In this example, the environment variable "A" is set to "ANY" using a filelink. The environment variable "B" is set to "ANY" using a variable.