/* Ownership Cost TCO Calculator (VAL-04) & ROI Calculator (VAL-05) */
(function () {
  "use strict";

  /* ── TCO Calculator: 3 vs 5 Years (VAL-04) ────────────────────────────── */
  const tcoWrap = document.getElementById("tco-calculator");
  if (tcoWrap) {
    const yearsEl = document.getElementById("tco-years");
    const buildInit = document.getElementById("tco-build-init");
    const buildAnnual = document.getElementById("tco-build-annual");
    const subInit = document.getElementById("tco-sub-init");
    const subAnnual = document.getElementById("tco-sub-annual");
    const errEl = document.getElementById("tco-error");
    const outBuild = document.getElementById("tco-out-build");
    const outSub = document.getElementById("tco-out-sub");
    const outDiff = document.getElementById("tco-out-diff");
    const barBuild = document.getElementById("tco-bar-build");
    const barSub = document.getElementById("tco-bar-sub");

    function usd(n) {
      return "$" + Math.round(n).toLocaleString("en-US");
    }

    function calcTco() {
      const y = Number(yearsEl.value || 5);
      const bi = Number(buildInit.value);
      const ba = Number(buildAnnual.value);
      const si = Number(subInit.value);
      const sa = Number(subAnnual.value);

      if ([bi, ba, si, sa].some((v) => isNaN(v) || v < 0)) {
        errEl.textContent = "All cost inputs must be zero or positive numbers.";
        errEl.hidden = false;
        outBuild.textContent = "—";
        outSub.textContent = "—";
        outDiff.textContent = "—";
        return;
      }
      errEl.hidden = true;
      const totB = bi + ba * y;
      const totS = si + sa * y;
      const diff = totB - totS;

      outBuild.textContent = usd(totB) + " (" + usd(totB / y) + "/yr)";
      outSub.textContent = usd(totS) + " (" + usd(totS / y) + "/yr)";
      outDiff.textContent = diff === 0 ? "$0 difference" : (diff > 0 ? usd(diff) + " saved with SaaS" : usd(Math.abs(diff)) + " lower with Build");

      const maxV = Math.max(totB, totS, 1);
      if (barBuild) barBuild.style.width = Math.round((totB / maxV) * 100) + "%";
      if (barSub) barSub.style.width = Math.round((totS / maxV) * 100) + "%";
    }

    [yearsEl, buildInit, buildAnnual, subInit, subAnnual].forEach((el) => el && el.addEventListener("input", calcTco));
    calcTco();
  }

  /* ── ROI Calculator (VAL-05: 150 benefit / 100 cost = 50%, 0 = Unavailable) */
  const roiWrap = document.getElementById("roi-calculator");
  if (roiWrap) {
    const benEl = document.getElementById("roi-benefit");
    const costEl = document.getElementById("roi-cost");
    const outEl = document.getElementById("roi-result");

    function calcRoi() {
      const b = Number(benEl.value);
      const c = Number(costEl.value);
      if (isNaN(b) || isNaN(c) || c <= 0) {
        outEl.textContent = "Unavailable";
        return;
      }
      const roi = ((b - c) / c) * 100;
      outEl.textContent = (Math.round(roi * 10) / 10) + "%";
    }

    [benEl, costEl].forEach((el) => el && el.addEventListener("input", calcRoi));
    calcRoi();
  }
})();
