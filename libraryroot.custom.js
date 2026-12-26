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

// Move the menu, top bar and bottom bar into the old layout.
async function runStyling() {
    if (document.title !== 'Steam') {
        return;
    }
    try {
        await waitForElement('[class*="_1rDh5rXSFZJOqCa4UpnI4z"]', 10000);
    } catch (e) {
        return;
    }

    const rootMenuNav = document.querySelector("[class*='_39oUCO1OuizVPwcnnv88no']");
    const accountNewsMore = document.querySelector("[class*='_1-9sir4j_KQiMqdkZjQN0u']");

    const topBar = document.querySelector("[class*='_3Z7VQ1IMk4E3HsHvrkLNgo']");
    const bottomBar = document.querySelector("[class*='_1_yS5UP7el0aN4vntx3dx']");
    const outerFrame = document.querySelector("[class*='_3mz8wQ6Q44B8P7pzPP4Iyw']");
    const contentFrame = document.querySelector("[class*='_1rDh5rXSFZJOqCa4UpnI4z']");

    var vrMode = document.querySelector("[class*='_3lRfTo8Wo3phXfE1DvK6QW']");

    const steamLogoContainer = document.querySelector("[class*='bSKGlAJG2UVWTsntEJY2v']");
    const newLogo = document.createElement('img');
    newLogo.src =
        'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAABhWlDQ1BJQ0MgcHJvZmlsZQAAKJF9kT1Iw1AUhU9TpaIVBwsVcQhSnSyIijhKFYtgobQVWnUweemP0KQhSXFxFFwLDv4sVh1cnHV1cBUEwR8QJ0cnRRcp8b6k0CLGB5f3cd47h/vuA4R6malmxzigapaRisfEbG5FDLyiB2GqYYQlZuqJ9EIGnuvrHj6+30V5lve9P1evkjcZ4BOJZ5luWMTrxNObls55nzjESpJCfE48ZlCDxI9cl11+41x0WOCZISOTmiMOEYvFNpbbmJUMlXiKOKKoGuULWZcVzluc1XKVNfvkLwzmteU016mGEMciEkhChIwqNlCGhSjtGikmUnQe8/APOv4kuWRybYCRYx4VqJAcP/gf/J6tWZiccJOCMaDzxbY/RoDALtCo2fb3sW03TgD/M3CltfyVOjDzSXqtpUWOgL5t4OK6pcl7wOUOMPCkS4bkSH4qoVAA3s/om3JA/y3QverOrXmO0wcgQ7NaugEODoHRImWveby7q31u/95pzu8HiVBysCZNXyYAAAAGYktHRAD/AP8A/6C9p5MAAAAJcEhZcwAACxMAAAsTAQCanBgAAAAHdElNRQfkCxcLIiaC9YE/AAABgElEQVQ4y41Tv0sCYRh+9NoMp2ioqSWxhpb+gYKCnEToCOGCtkNojUYnJRSHPOqWc+imCIIgFDzQORXUUgxFHKKhwR/gXWNvi9/hjzv1gY/v5f3xvN/7fN/HAUAw5Oc+ip8EGwgi79nb3107C55ebWytf72X6l0zGAz5OcxBJBG+aTTrNI5Gs04BwefGIggi72XFAcHnZouRLEXAirO5NBERZXNpYn4AcM4j8G7vnDP76ODE3A1D/zZ+dSiqrDmndRi3xYvL65Hp0PIZAICWz8DlWt0c+VdsxXx+ffphohXLbxMa3KduX9gIiCTCUbvZp6EbQ9KNIRERxZKRJACABRRV1hRV1qq1splkRcBENLtZJQoi76nWyhM+RZU1y3dDNhBE3tvrd6ndaZEg8h5WPEPA7teKwBRqDpzHhz5HXIpK/UEPcSkqlSoFlCoFAPjrD3oTN2T77IMhPxdLRu5YZ3Z8RZXzdvmWzofHVLHdaVG70yJFlfNM7UUfboZ56QIA//3tbq2ow2VbAAAAAElFTkSuQmCC';

    // a partial move breaks the window: move all parts or none
    if (
        ![rootMenuNav, accountNewsMore, topBar, bottomBar, outerFrame, contentFrame, steamLogoContainer].every(Boolean)
    ) {
        console.warn('Classic VGUI: title bar parts not found, layout left as Steam built it');
        return;
    }

    outerFrame.insertBefore(rootMenuNav, outerFrame.firstChild);
    contentFrame.insertBefore(topBar, contentFrame.firstChild);
    topBar.appendChild(accountNewsMore);
    contentFrame.appendChild(bottomBar);

    // old logo
    steamLogoContainer.firstChild.remove();
    steamLogoContainer.insertBefore(newLogo, steamLogoContainer.firstChild);

    // Big Picture and VR buttons go left of the account button
    try {
        const bigPicture = document.querySelector("[class*='_3LKQ3S_yqrebeNLF6aeiog']").parentNode;
        accountNewsMore.insertBefore(bigPicture, accountNewsMore.firstChild);
        if (vrMode != undefined) {
            vrMode = vrMode.parentNode;
            accountNewsMore.insertBefore(vrMode, accountNewsMore.firstChild);
        }
    } catch (e) {
        console.error(e);
    }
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

if (document.title.toLowerCase() === 'steam') {
    setTimeout(() => {
        runStyling();
        indexStylesheet();
    }, 2500);
}
