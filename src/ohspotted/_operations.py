"""Generated from the OhSpotted OpenAPI document. Do not edit by hand."""

from __future__ import annotations

from typing import Any, Literal, cast

from .models import APIResponse, JsonResponse, RequestOptions


class _SyncOperations:
    """Generated OhSpotted endpoint methods."""

    __slots__ = ()

    def _call(
        self, name: str, params: dict[str, Any], options: RequestOptions | None
    ) -> APIResponse:
        raise NotImplementedError

    def add_target(
        self,
        *,
        url: str,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Follow a page. Adds a LinkedIn profile, company page or job to the list. The first read happens shortly after, usually within minutes, and only takes the starting picture: signals are what changes after it, once a day. Needs the credits of one read (2 fo…

        ``POST /targets``

        Args:
            url: The page's LinkedIn address, as copied from a browser (with or without https and www)
        """
        return cast(JsonResponse, self._call("add_target", {"url": url}, request_options))

    def get_target(
        self,
        *,
        id: str,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Get a page you follow. One target, with its latest signal.

        ``GET /targets/{id}``

        Args:
            id: id returned when the page was added
        """
        return cast(JsonResponse, self._call("get_target", {"id": id}, request_options))

    def get_usage(
        self,
        *,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Get your plan and credits. The plan, the credits left, how many pages are followed and how many the plan allows, and the credits the active pages use in 30 days. Everything here uses the account's own list and credits, like the app: each page followed is read once a…

        ``GET /usage``
        """
        return cast(JsonResponse, self._call("get_usage", {}, request_options))

    def list_signals(
        self,
        *,
        limit: int | None = None,
        unread: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Read what changed on all your pages. The signals found on every page of the list since each was added, newest first: the same as The Tea in the app.

        ``GET /signals``

        Args:
            limit: Signals returned, newest first
            unread: 1 (or true) for the signals not seen yet only; 0 (the default) for all of them
        """
        return cast(
            JsonResponse,
            self._call("list_signals", {"limit": limit, "unread": unread}, request_options),
        )

    def list_target_signals(
        self,
        *,
        id: str,
        limit: int | None = None,
        unread: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Read what changed on a page. The signals found on one page since the account added it, newest first. A signal is a change between two daily reads: nothing is found between them, and a change made and undone between two reads is never seen.

        ``GET /targets/{id}/signals``

        Args:
            id: id returned when the page was added
            limit: Signals returned, newest first
            unread: 1 (or true) for the signals not seen yet only; 0 (the default) for all of them
        """
        return cast(
            JsonResponse,
            self._call(
                "list_target_signals", {"id": id, "limit": limit, "unread": unread}, request_options
            ),
        )

    def list_targets(
        self,
        *,
        url: str | None = None,
        kind: Literal["profile", "company", "job"] | str | None = None,
        page: int | None = None,
        limit: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """List the pages you follow. The account's list, newest first, with each page's state and its latest signal. A target is a LinkedIn profile, company page or job followed by the account. Send url to find out whether one LinkedIn page is on the list.

        ``GET /targets``

        Args:
            url: Only the target that follows this LinkedIn address (with or without https, www or tracking parameters): one item, or none when the page isn't on the list
            kind: Only this kind of page
            page: Page number
            limit: Targets per page
        """
        return cast(
            JsonResponse,
            self._call(
                "list_targets",
                {"url": url, "kind": kind, "page": page, "limit": limit},
                request_options,
            ),
        )

    def mark_signals_seen(
        self,
        *,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Mark everything as seen. Marks every signal found so far as seen, on every page of the list. No body is needed. For one page, send seen: true to PATCH /targets/{id}.

        ``POST /signals/seen``
        """
        return cast(JsonResponse, self._call("mark_signals_seen", {}, request_options))

    def remove_target(
        self,
        *,
        id: str,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Stop following a page. Takes the page off the list. Its signals are no longer shown to the account; nothing else changes for the people who follow it too.

        ``DELETE /targets/{id}``

        Args:
            id: id returned when the page was added
        """
        return cast(JsonResponse, self._call("remove_target", {"id": id}, request_options))

    def update_target(
        self,
        *,
        id: str,
        paused: bool | None = None,
        muted: bool | None = None,
        seen: bool | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Pause, resume, mute or mark a page as seen. Send paused, muted and/or seen. A paused page isn't read and costs nothing; a muted page is still read and its signals are kept, but it isn't in the daily email. seen: true marks every signal found on the page so far as seen. A page paused…

        ``PATCH /targets/{id}``

        Args:
            id: id returned when the page was added
            paused: true to pause, false to resume
            muted: true to leave it out of the email
            seen: true to mark its signals as seen; false is refused
        """
        return cast(
            JsonResponse,
            self._call(
                "update_target",
                {"id": id, "paused": paused, "muted": muted, "seen": seen},
                request_options,
            ),
        )


class _AsyncOperations:
    """Generated OhSpotted endpoint methods."""

    __slots__ = ()

    async def _call(
        self, name: str, params: dict[str, Any], options: RequestOptions | None
    ) -> APIResponse:
        raise NotImplementedError

    async def add_target(
        self,
        *,
        url: str,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Follow a page. Adds a LinkedIn profile, company page or job to the list. The first read happens shortly after, usually within minutes, and only takes the starting picture: signals are what changes after it, once a day. Needs the credits of one read (2 fo…

        ``POST /targets``

        Args:
            url: The page's LinkedIn address, as copied from a browser (with or without https and www)
        """
        return cast(JsonResponse, await self._call("add_target", {"url": url}, request_options))

    async def get_target(
        self,
        *,
        id: str,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Get a page you follow. One target, with its latest signal.

        ``GET /targets/{id}``

        Args:
            id: id returned when the page was added
        """
        return cast(JsonResponse, await self._call("get_target", {"id": id}, request_options))

    async def get_usage(
        self,
        *,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Get your plan and credits. The plan, the credits left, how many pages are followed and how many the plan allows, and the credits the active pages use in 30 days. Everything here uses the account's own list and credits, like the app: each page followed is read once a…

        ``GET /usage``
        """
        return cast(JsonResponse, await self._call("get_usage", {}, request_options))

    async def list_signals(
        self,
        *,
        limit: int | None = None,
        unread: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Read what changed on all your pages. The signals found on every page of the list since each was added, newest first: the same as The Tea in the app.

        ``GET /signals``

        Args:
            limit: Signals returned, newest first
            unread: 1 (or true) for the signals not seen yet only; 0 (the default) for all of them
        """
        return cast(
            JsonResponse,
            await self._call("list_signals", {"limit": limit, "unread": unread}, request_options),
        )

    async def list_target_signals(
        self,
        *,
        id: str,
        limit: int | None = None,
        unread: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Read what changed on a page. The signals found on one page since the account added it, newest first. A signal is a change between two daily reads: nothing is found between them, and a change made and undone between two reads is never seen.

        ``GET /targets/{id}/signals``

        Args:
            id: id returned when the page was added
            limit: Signals returned, newest first
            unread: 1 (or true) for the signals not seen yet only; 0 (the default) for all of them
        """
        return cast(
            JsonResponse,
            await self._call(
                "list_target_signals", {"id": id, "limit": limit, "unread": unread}, request_options
            ),
        )

    async def list_targets(
        self,
        *,
        url: str | None = None,
        kind: Literal["profile", "company", "job"] | str | None = None,
        page: int | None = None,
        limit: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """List the pages you follow. The account's list, newest first, with each page's state and its latest signal. A target is a LinkedIn profile, company page or job followed by the account. Send url to find out whether one LinkedIn page is on the list.

        ``GET /targets``

        Args:
            url: Only the target that follows this LinkedIn address (with or without https, www or tracking parameters): one item, or none when the page isn't on the list
            kind: Only this kind of page
            page: Page number
            limit: Targets per page
        """
        return cast(
            JsonResponse,
            await self._call(
                "list_targets",
                {"url": url, "kind": kind, "page": page, "limit": limit},
                request_options,
            ),
        )

    async def mark_signals_seen(
        self,
        *,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Mark everything as seen. Marks every signal found so far as seen, on every page of the list. No body is needed. For one page, send seen: true to PATCH /targets/{id}.

        ``POST /signals/seen``
        """
        return cast(JsonResponse, await self._call("mark_signals_seen", {}, request_options))

    async def remove_target(
        self,
        *,
        id: str,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Stop following a page. Takes the page off the list. Its signals are no longer shown to the account; nothing else changes for the people who follow it too.

        ``DELETE /targets/{id}``

        Args:
            id: id returned when the page was added
        """
        return cast(JsonResponse, await self._call("remove_target", {"id": id}, request_options))

    async def update_target(
        self,
        *,
        id: str,
        paused: bool | None = None,
        muted: bool | None = None,
        seen: bool | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Pause, resume, mute or mark a page as seen. Send paused, muted and/or seen. A paused page isn't read and costs nothing; a muted page is still read and its signals are kept, but it isn't in the daily email. seen: true marks every signal found on the page so far as seen. A page paused…

        ``PATCH /targets/{id}``

        Args:
            id: id returned when the page was added
            paused: true to pause, false to resume
            muted: true to leave it out of the email
            seen: true to mark its signals as seen; false is refused
        """
        return cast(
            JsonResponse,
            await self._call(
                "update_target",
                {"id": id, "paused": paused, "muted": muted, "seen": seen},
                request_options,
            ),
        )
