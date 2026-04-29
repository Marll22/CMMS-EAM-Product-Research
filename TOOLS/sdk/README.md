# SDK Directory

This directory contains the IBM Maximo SDK (Software Development Kit) for Java development.

## Contents

- `manage-sdk/`: IBM Maximo Manage SDK
  - `businessobjects/`: Business object class libraries
  - `lib/`: Additional library JARs

## Purpose

The SDK provides the required Java libraries for:
- Compiling Java customization code
- Understanding MBO (Managed Business Object) interfaces
- Running unit tests against Maximo APIs

## Usage

Add the JAR files from `manage-sdk/` to your classpath when compiling Maximo Java code.

## Note

Large binary files (JAR, WAR, EAR) are excluded from git tracking per `.gitignore` settings.
See `REFERENCE/Archive/manage-sdk/` for the actual SDK binary files.
