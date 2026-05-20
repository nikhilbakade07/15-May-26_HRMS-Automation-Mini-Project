import os
import pytest
from playwright.sync_api import sync_playwright
from config.config import Config


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
        "ignore_https_errors": True
    }


@pytest.fixture(scope="function")
def context(browser, request):
    # Context settings per test to record assets on failure execution
    context = browser.new_context(record_video_dir="results/videos/")
    context.tracing.start(screenshots=True, snapshots=True, sources=True)

    yield context

    # Check if test failed to preserve Traces/Screenshots
    failed = hasattr(request.node, "rep_call") and request.node.rep_call.failed
    if failed:
        test_name = request.node.name
        context.tracing.stop(path=f"results/traces/{test_name}_trace.zip")
        page = context.pages[0] if context.pages else None
        if page:
            page.screenshot(path=f"results/screenshots/{test_name}_failed.png")
    else:
        context.tracing.stop()
    context.close()


@pytest.fixture(scope="function")
def page(context):
    return context.new_page()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_make_report(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
