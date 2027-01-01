// Resolve when querySelector matches; reject after timeout ms (0: never). By LaserFlash and Shadow (Millennium).
function waitForElement(querySelector, timeout) {
    return new Promise((resolve, reject) => {
        const matchedElements = document.querySelectorAll(querySelector);
        if (matchedElements.length) {
            resolve({
                querySelector,
                matchedElements
            });
        }

        let timer = null;

        const observer = new MutationObserver(() => {
            const matchedElements = document.querySelectorAll(querySelector);
            if (matchedElements.length) {
                if (timer) clearTimeout(timer);
                observer.disconnect();
                resolve({
                    querySelector,
                    matchedElements
                });
            }
        });

        observer.observe(document.body, {
            childList: true,
            subtree: true
        });

        if (timeout) {
            timer = setTimeout(() => {
                observer.disconnect();
                reject(querySelector);
            }, timeout);
        }
    });
}

// Millennium changes the animation name that closes the "Copied!" popup: resend it with Steam's name.
document.addEventListener('animationend', (e) => {
    if (!e.isTrusted || !e.target.classList?.contains('FloatingConfirmation')) return;
    e.target.dispatchEvent(
        new AnimationEvent('animationend', {
            animationName: e.animationName + ' FloatingConfirmationAnimation',
            bubbles: true
        })
    );
});

// Millennium stays attached to a tab after it leaves Steam's sites: detach it there.
const steamPage =
    /^https?:\/\/(([^\/]*\.)?(steampowered|steamcommunity|steamgames|steam-chat|steamstatic)\.com|steamloopback\.host)(\/|$)/;

function releaseForeignTabs() {
    const host = window.opener;
    const cdp = host?.MILLENNIUM_API?.ChromeDevToolsProtocol;
    if (!cdp?.on || !cdp?.send) return;
    if (!host.__vguiSweepForeignTabs) {
        // built once in the shared context, so it keeps running when the main window closes to the tray
        host.__vguiSweepForeignTabs = new host.Function(
            'cdp',
            'steamPage',
            `
            const sessions = new Map() // target id -> session ids
            cdp.on("Target.attachedToTarget", (e) => {
                const id = e.targetInfo && e.targetInfo.targetId
                if (!id || !e.sessionId) return
                if (!sessions.has(id)) sessions.set(id, new Set())
                sessions.get(id).add(e.sessionId)
            })
            cdp.on("Target.detachedFromTarget", (e) => sessions.forEach((s) => s.delete(e.sessionId)))
            cdp.on("Target.targetDestroyed", (e) => sessions.delete(e.targetId))
            const release = (t) => {
                if (!t || t.type !== "page" || !t.attached || !/^https?:/.test(t.url) || steamPage.test(t.url)) return
                const known = [...(sessions.get(t.targetId) || [])]
                // with two sessions on a tab, Chromium needs the session id
                if (known.length) known.forEach((sessionId) => cdp.send("Target.detachFromTarget", { sessionId }).catch(() => {}))
                else cdp.send("Target.detachFromTarget", { targetId: t.targetId }).catch(() => {})
            }
            cdp.on("Target.targetInfoChanged", (e) => release(e.targetInfo))
            return () => cdp.send("Target.getTargets").then((r) => r.targetInfos.forEach(release)).catch(() => {})
        `
        )(cdp, new host.RegExp(steamPage.source));
    }
    // Millennium attaches again when a window loads: check now and after it settles
    host.__vguiSweepForeignTabs();
    host.setTimeout(host.__vguiSweepForeignTabs, 4000);
}

// Overlay browser: a page with no background shows the dark theme panel. Mark pages outside Steam for a white canvas.
function whiteCanvasForForeignPages() {
    let queued = false;
    const sync = () => {
        queued = false;
        const address = document.querySelector('[class~="OverlayBrowser_Browser"] input')?.value || '';
        document.documentElement.classList.toggle(
            'vgui-foreign-page',
            /^https?:/.test(address) && !steamPage.test(address)
        );
    };
    // input.value changes are not mutations: check again on any DOM change
    new MutationObserver(() => {
        if (queued) return;
        queued = true;
        requestAnimationFrame(sync);
    }).observe(document.documentElement, { subtree: true, childList: true, characterData: true, attributes: true });
}

// Write :is(.a, .b) out as .a, .b from the right, until a class at the end of the selector can index the rule.
function writeOutLists(selectorText) {
    // :is(:is(.a, .b), .c) is :is(.a, .b, .c)
    let text = selectorText;
    for (let before = ''; before !== text;) {
        before = text;
        text = text.replace(/(?<=[(,]\s*):is\(([^()]*)\)(?=\s*[,)])/g, '$1');
    }
    if (/\([^()]*\(/.test(text)) return selectorText;
    const indexed = (selector) => {
        const plain = selector.replace(/\([^()]*\)/g, '').trim();
        return /[.#]/.test(plain.split(/[ >+~]+/).pop());
    };
    return text
        .split(/,(?![^()]*\))/)
        .flatMap((selector) => {
            let out = [selector];
            while (!indexed(out[0])) {
                const start = out[0].lastIndexOf(':is(');
                if (start < 0) break;
                const end = out[0].indexOf(')', start);
                const list = out[0].slice(start + 4, end).split(',');
                const names = [...new Set(list.map((name) => name.trim()))];
                // another kind of selector in the list would change the specificity
                if (!names.every((name) => /^\.([\w-]|\\[\da-f]+ )+$/i.test(name))) break;
                if (names.length * out.length > 64) break;
                out = out.flatMap((s) => names.map((name) => s.slice(0, start) + name + s.slice(end + 1)));
            }
            return out;
        })
        .join(',');
}

// Millennium serves .Name as :is(.Name, .hash). Chromium cannot index a rule that ends in such a list and tries it on
// every element, so long lists stutter under the mouse wheel.
function indexStylesheet() {
    const link = document.querySelector('link[href*="/libraryroot.custom.css"]');
    if (!link) return;
    // only a sheet loaded with CORS can be edited
    const copy = link.cloneNode();
    copy.crossOrigin = 'anonymous';
    copy.onerror = () => copy.remove();
    copy.onload = () => {
        const walk = (rules) => {
            for (const rule of rules) {
                if (rule.selectorText?.includes(':is(')) rule.selectorText = writeOutLists(rule.selectorText);
                else if (rule.cssRules) walk(rule.cssRules);
            }
        };
        try {
            walk(copy.sheet.cssRules);
            link.remove();
        } catch (e) {
            console.error(e);
            copy.remove();
        }
    };
    link.after(copy);
}

// every window runs this script; only the overlay browser has this element
waitForElement('[class~="OverlayBrowser_Browser"]', 15000).then(whiteCanvasForForeignPages, () => {});

releaseForeignTabs();

// the main window, in large and small mode: a slow start can take longer than any fixed delay
waitForElement("[class*='_3mz8wQ6Q44B8P7pzPP4Iyw']", 60000).then(
    () => setTimeout(indexStylesheet, 1000),
    () => {}
);
