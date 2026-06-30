import os
import base64
import pytest
from datetime import datetime
from utils.logger import get_logger

logger = get_logger(__name__)

@pytest.fixture(scope="session")
def base_url():
    return "https://www.atlassian.com"

@pytest.fixture(scope="session")
def browser_channel():
    return "chrome"

@pytest.fixture(autouse=True)
def log_test_lifecycle(request):
    logger.info(f"=== Starting Test: {request.node.name} ===")
    yield
    logger.info(f"=== Finished Test: {request.node.name} ===")

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    
    # Capture screenshot on test failure or success
    if rep.when == "call" and (rep.failed or rep.passed):
        page = item.funcargs.get("page")
        if page:
            try:
                # Ensure screenshots directory exists
                base_dir = os.path.dirname(os.path.abspath(__file__))
                screenshots_dir = os.path.join(base_dir, "screenshots")
                os.makedirs(screenshots_dir, exist_ok=True)
                
                # Ensure reports directory exists (just in case)
                reports_dir = os.path.join(base_dir, "reports")
                os.makedirs(reports_dir, exist_ok=True)
                
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                status_str = "failed" if rep.failed else "passed"
                filename = f"{item.name}_{status_str}_{timestamp}.png"
                filepath = os.path.join(screenshots_dir, filename)
                
                page.screenshot(path=filepath, full_page=True)
                if rep.failed:
                    logger.error(f"Test failed! Screenshot saved to: {filepath}")
                else:
                    logger.info(f"Test passed! Screenshot saved to: {filepath}")
                
                # Check for pytest_html report extras
                report_extras = getattr(rep, "extras", [])
                if not report_extras:
                    report_extras = getattr(rep, "extra", [])
                
                # Encode screenshot to Base64 to place directly in the HTML report
                try:
                    with open(filepath, "rb") as image_file:
                        encoded_string = base64.b64encode(image_file.read()).decode("utf-8")
                    
                    status_label = "Failure" if rep.failed else "Success"
                    border_color = "red" if rep.failed else "green"
                    
                    html_snippet = f'<div><p style="margin: 5px 0;"><strong>{status_label} Screenshot:</strong></p>' \
                                   f'<a href="data:image/png;base64,{encoded_string}" target="_blank">' \
                                   f'<img src="data:image/png;base64,{encoded_string}" alt="{status_label} Screenshot" ' \
                                   f'style="width:350px;height:auto;border:2px solid {border_color};margin:5px 0;"/></a></div>'
                except Exception as read_err:
                    logger.error(f"Failed to read/encode screenshot: {str(read_err)}")
                    # Fallback to relative path if Base64 encoding fails
                    relative_path = f"../screenshots/{filename}"
                    status_label = "Failure" if rep.failed else "Success"
                    border_color = "red" if rep.failed else "green"
                    html_snippet = f'<div><p style="margin: 5px 0;"><strong>{status_label} Screenshot:</strong></p>' \
                                   f'<a href="{relative_path}" target="_blank">' \
                                   f'<img src="{relative_path}" alt="{status_label} Screenshot" ' \
                                   f'style="width:350px;height:auto;border:2px solid {border_color};margin:5px 0;"/></a></div>'
                
                # Dynamically import html extras from pytest_html to avoid errors if not installed
                try:
                    from pytest_html import extras as pytest_html_extras
                    report_extras.append(pytest_html_extras.html(html_snippet))
                except ImportError:
                    # Fallback if pytest-html is not imported correctly or different version
                    pass
                rep.extras = report_extras
                rep.extra = report_extras
            except Exception as e:
                logger.error(f"Failed to capture screenshot: {str(e)}")

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_sessionfinish(session, exitstatus):
    outcome = yield
    
    html_path = getattr(session.config.option, "htmlpath", None)
    if html_path:
        import os
        html_path = os.path.abspath(str(html_path))
        logger.info(f"Post-processing HTML report at: {html_path}")
        if os.path.exists(html_path):
            try:
                with open(html_path, "r", encoding="utf-8") as f:
                    content = f.read()
                
                # Remove the "Report generated on..." subtitle
                import re
                content = re.sub(r"<p>\s*Report generated on.*?</p>", "", content, flags=re.DOTALL)
                
                if "initDashboard" not in content:
                    js_code = r"""
<script>
(function() {
  function initDashboard() {
    try {
      // Get main elements
      const h1 = document.querySelector("h1");
      const envHeader = document.getElementById("environment-header");
      const envTable = document.getElementById("environment");
      const resultsTable = document.getElementById("results-table");
      
      let summaryTitleNode = null;
      let resultsTitleNode = null;
      document.querySelectorAll("h2").forEach(h2 => {
        if (h2.textContent.toLowerCase().includes("summary")) {
          summaryTitleNode = h2;
        } else if (h2.textContent.toLowerCase().includes("results")) {
          resultsTitleNode = h2;
        }
      });
      
      let summaryDiv = document.querySelector("div.summary");

      // Create layout container
      const dbLayout = document.createElement("div");
      dbLayout.id = "dashboard-layout";
      
      const sidebar = document.createElement("div");
      sidebar.id = "sidebar-panel";
      
      const mainContent = document.createElement("div");
      mainContent.id = "main-content";
      
      // Populate Sidebar
      sidebar.innerHTML = `
        <div id="sidebar-header">
          <div id="sidebar-logo">
            <svg width="24" height="24" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
              <rect width="100" height="100" rx="16" fill="url(#sidebar-grad)"/>
              <path d="M25 25H75V75H25V25Z" fill="black"/>
              <path d="M35 35H65V45H35V35Z" fill="white"/>
              <path d="M35 55H55V65H35V55Z" fill="white"/>
              <defs>
                <linearGradient id="sidebar-grad" x1="0" y1="0" x2="100" y2="100" gradientUnits="userSpaceOnUse">
                  <stop stop-color="#F95A3B"/>
                  <stop offset="0.5" stop-color="#FF318C"/>
                  <stop offset="1" stop-color="#834CEF"/>
                </linearGradient>
              </defs>
            </svg>
            <span id="sidebar-logo-text">Reports Tracker</span>
          </div>
          <button class="toggle-btn" id="sidebar-toggle" title="Collapse Sidebar">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M15 18l-6-6 6-6"/>
            </svg>
          </button>
        </div>
        <ul id="sidebar-menu">
          <li class="menu-item active" data-target="summary-module">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M4 6h16M4 12h16M4 18h7"/>
            </svg>
            <span class="menu-text">Summary</span>
          </li>
          <li class="menu-item" data-target="env-module">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <rect x="2" y="2" width="20" height="8" rx="2" ry="2"/>
              <rect x="2" y="14" width="20" height="8" rx="2" ry="2"/>
            </svg>
            <span class="menu-text">Environment</span>
          </li>
          <li class="menu-item" data-target="results-module">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M9 11l3 3L22 4"/>
              <path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>
            </svg>
            <span class="menu-text">Results</span>
          </li>
        </ul>
      `;

      document.body.appendChild(dbLayout);
      dbLayout.appendChild(sidebar);
      dbLayout.appendChild(mainContent);
      
      if (h1) mainContent.appendChild(h1);
      
      // Wrap Summary
      const summaryModule = document.createElement("div");
      summaryModule.id = "summary-module";
      summaryModule.className = "report-module";
      summaryModule.innerHTML = `<h3 class="module-title">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="color:#FF318C;">
          <path d="M4 6h16M4 12h16M4 18h7"/>
        </svg>
        Summary Dashboard
      </h3>`;
      
      const summaryContainer = document.createElement("div");
      summaryContainer.className = "summary-container";
      summaryModule.appendChild(summaryContainer);
      
      if (summaryDiv) {
        summaryContainer.appendChild(summaryDiv);
      }
      mainContent.appendChild(summaryModule);
      
      // Wrap Environment
      const envModule = document.createElement("div");
      envModule.id = "env-module";
      envModule.className = "report-module";
      envModule.innerHTML = `<h3 class="module-title">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="color:#834CEF;">
          <rect x="2" y="2" width="20" height="8" rx="2" ry="2"/>
          <rect x="2" y="14" width="20" height="8" rx="2" ry="2"/>
        </svg>
        Environment Info
      </h3>`;
      if (envTable) envModule.appendChild(envTable);
      mainContent.appendChild(envModule);
      
      // Wrap Results
      const resultsModule = document.createElement("div");
      resultsModule.id = "results-module";
      resultsModule.className = "report-module";
      resultsModule.innerHTML = `<h3 class="module-title">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="color:#087CFA;">
          <path d="M9 11l3 3L22 4"/>
          <path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>
        </svg>
        Test Execution Results
      </h3>`;
      
      const controls = document.querySelector(".controls");
      const prefixSummary = document.querySelector(".additional-summary");
      const runCountP = document.querySelector("p.run-count");
      const filterP = document.querySelector("p.filter");
      const reloadDiv = document.querySelector(".summary__reload");
      
      if (prefixSummary) resultsModule.appendChild(prefixSummary);
      if (runCountP) resultsModule.appendChild(runCountP);
      if (filterP) resultsModule.appendChild(filterP);
      if (reloadDiv) resultsModule.appendChild(reloadDiv);
      if (controls) resultsModule.appendChild(controls);
      if (resultsTable) resultsModule.appendChild(resultsTable);
      mainContent.appendChild(resultsModule);
      
      if (envHeader) envHeader.remove();
      if (summaryTitleNode) summaryTitleNode.remove();
      if (resultsTitleNode) resultsTitleNode.remove();
      document.querySelectorAll("h2").forEach(h2 => h2.remove());

      // Handle Collapse Toggle
      const toggleBtn = document.getElementById("sidebar-toggle");
      toggleBtn.addEventListener("click", () => {
        sidebar.classList.toggle("collapsed");
        if (sidebar.classList.contains("collapsed")) {
          toggleBtn.innerHTML = `
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M9 5l7 7-7 7"/>
            </svg>
          `;
          toggleBtn.title = "Expand Sidebar";
        } else {
          toggleBtn.innerHTML = `
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M15 18l-6-6 6-6"/>
            </svg>
          `;
          toggleBtn.title = "Collapse Sidebar";
        }
      });
      
      // Navigation Scrolling
      const menuItems = document.querySelectorAll(".menu-item");
      menuItems.forEach(item => {
        item.addEventListener("click", () => {
          menuItems.forEach(i => i.classList.remove("active"));
          item.classList.add("active");
          const targetId = item.getAttribute("data-target");
          const targetEl = document.getElementById(targetId);
          if (targetEl) {
            window.scrollTo({
              top: targetEl.offsetTop - 20,
              behavior: "smooth"
            });
          }
        });
      });

      // Update active state on scroll
      window.addEventListener("scroll", () => {
        const scrollPos = window.scrollY + 100;
        const modules = ["summary-module", "env-module", "results-module"];
        modules.forEach(id => {
          const el = document.getElementById(id);
          if (el && scrollPos >= el.offsetTop && scrollPos < el.offsetTop + el.offsetHeight) {
            menuItems.forEach(i => {
              if (i.getAttribute("data-target") === id) {
                menuItems.forEach(mi => mi.classList.remove("active"));
                i.classList.add("active");
              }
            });
          }
        });
      });

      // Generate and Draw SVG Donut Chart
      const passedText = document.querySelector("span.passed")?.innerText || "0 Passed";
      const failedText = document.querySelector("span.failed")?.innerText || "0 Failed";
      const errorText = document.querySelector("span.error")?.innerText || "0 Error";
      const skippedText = document.querySelector("span.skipped")?.innerText || "0 Skipped";
      
      const passedVal = parseInt(passedText.match(/\d+/) || 0);
      const failedVal = parseInt(failedText.match(/\d+/) || 0) + parseInt(errorText.match(/\d+/) || 0);
      const skippedVal = parseInt(skippedText.match(/\d+/) || 0);
      
      const totalVal = passedVal + failedVal + skippedVal;
      
      if (totalVal > 0) {
        const chartBox = document.createElement("div");
        chartBox.className = "chart-box";
        chartBox.innerHTML = `
          <div class="chart-title">Test Results Distribution</div>
          <div class="chart-svg-container">
            <svg width="140" height="140" viewBox="0 0 36 36" class="donut-chart">
              <circle class="donut-ring" cx="18" cy="18" r="15.915" fill="transparent" stroke="#f1f3f5" stroke-width="3.5"></circle>
              <circle id="slice-passed" class="donut-segment" cx="18" cy="18" r="15.915" fill="transparent" stroke="#13aa6c" stroke-width="3.5" stroke-dasharray="0 100" stroke-dashoffset="25"></circle>
              <circle id="slice-failed" class="donut-segment" cx="18" cy="18" r="15.915" fill="transparent" stroke="#e52243" stroke-width="3.5" stroke-dasharray="0 100" stroke-dashoffset="0"></circle>
              <circle id="slice-skipped" class="donut-segment" cx="18" cy="18" r="15.915" fill="transparent" stroke="#d97706" stroke-width="3.5" stroke-dasharray="0 100" stroke-dashoffset="0"></circle>
            </svg>
            <div class="chart-label">
              <span class="chart-percentage" id="chart-pct">0%</span>
              <span class="chart-sublabel" id="chart-sub">Passed</span>
            </div>
          </div>
        `;
        
        summaryContainer.appendChild(chartBox);
        
        const passPct = (passedVal / totalVal) * 100;
        const failPct = (failedVal / totalVal) * 100;
        const skipPct = (skippedVal / totalVal) * 100;
        
        document.getElementById("chart-pct").innerText = `${Math.round(passPct)}%`;
        if (failPct > 0) {
          document.getElementById("chart-sub").innerText = "Success Rate";
        }
        
        const passedCircle = document.getElementById("slice-passed");
        const failedCircle = document.getElementById("slice-failed");
        const skippedCircle = document.getElementById("slice-skipped");
        
        let offset = 25;
        
        passedCircle.setAttribute("stroke-dasharray", `${passPct} 100`);
        passedCircle.setAttribute("stroke-dashoffset", offset);
        offset -= passPct;
        
        failedCircle.setAttribute("stroke-dasharray", `${failPct} 100`);
        failedCircle.setAttribute("stroke-dashoffset", offset);
        offset -= failPct;
        
        skippedCircle.setAttribute("stroke-dasharray", `${skipPct} 100`);
        skippedCircle.setAttribute("stroke-dashoffset", offset);
      }
    } catch (err) {
      console.error("Dashboard layout modification failed:", err);
    } finally {
      document.body.classList.add("loaded");
      document.body.style.opacity = "1";
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initDashboard);
  } else {
    initDashboard();
  }
})();
</script>
"""
                    content = content.replace("</body>", f"{js_code}</body>")
                
                with open(html_path, "w", encoding="utf-8") as f:
                    f.write(content)
            except Exception as post_err:
                logger.error(f"Failed to post-process HTML report layout: {str(post_err)}")
