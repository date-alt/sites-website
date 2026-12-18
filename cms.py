#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Thin microCMS Content API client used at build time.

Reads MICROCMS_SERVICE_DOMAIN and MICROCMS_API_KEY from the environment
(set as Netlify build-time env vars). Every gen_*.py / build_site.py import
goes through here instead of hardcoded Python literals.
"""
import json
import os
import urllib.request
import urllib.error

SERVICE_DOMAIN = os.environ.get("MICROCMS_SERVICE_DOMAIN", "")
API_KEY = os.environ.get("MICROCMS_API_KEY", "")
BASE = f"https://{SERVICE_DOMAIN}.microcms.io/api/v1"


def _get(path):
    req = urllib.request.Request(f"{BASE}/{path}", headers={"X-MICROCMS-API-KEY": API_KEY})
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"microCMS GET {path} failed: {e.code} {e.read().decode('utf-8', 'replace')}")
    except urllib.error.URLError as e:
        raise RuntimeError(f"microCMS GET {path} unreachable: {e}")


def fetch_people():
    """All people, sorted by sort_order ascending."""
    data = _get("people?limit=100")
    people = data.get("contents", [])
    people.sort(key=lambda p: p.get("sort_order") or 0)
    return people


def fetch_projects():
    """All projects, sorted by sort_order ascending."""
    data = _get("projects?limit=100")
    projects = data.get("contents", [])
    projects.sort(key=lambda p: p.get("sort_order") or 0)
    return projects


def fetch_site():
    """The singleton 'site' object content."""
    return _get("site")


def media_url(field):
    """A media/mediaList item as microCMS returns it: {"url", "height", "width"}
    or a plain URL string. Normalizes to just the URL string."""
    if isinstance(field, dict):
        return field.get("url", "")
    return field or ""
