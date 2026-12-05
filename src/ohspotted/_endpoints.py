"""Generated from the OhSpotted OpenAPI document. Do not edit by hand."""

from __future__ import annotations

from .models import EndpointDefinition

ENDPOINTS: dict[str, EndpointDefinition] = {
    "add_target": EndpointDefinition(
        path="/targets",
        methods=("POST",),
        response="json",
        required=("url",),
    ),
    "get_target": EndpointDefinition(
        path="/targets/{id}",
        methods=("GET",),
        response="json",
        required=("id",),
    ),
    "get_usage": EndpointDefinition(
        path="/usage",
        methods=("GET",),
        response="json",
        required=(),
    ),
    "list_signals": EndpointDefinition(
        path="/signals",
        methods=("GET",),
        response="json",
        required=(),
    ),
    "list_target_signals": EndpointDefinition(
        path="/targets/{id}/signals",
        methods=("GET",),
        response="json",
        required=("id",),
    ),
    "list_targets": EndpointDefinition(
        path="/targets",
        methods=("GET",),
        response="json",
        required=(),
    ),
    "mark_signals_seen": EndpointDefinition(
        path="/signals/seen",
        methods=("POST",),
        response="json",
        required=(),
    ),
    "remove_target": EndpointDefinition(
        path="/targets/{id}",
        methods=("DELETE",),
        response="json",
        required=("id",),
    ),
    "update_target": EndpointDefinition(
        path="/targets/{id}",
        methods=("PATCH",),
        response="json",
        required=("id",),
    ),
}
