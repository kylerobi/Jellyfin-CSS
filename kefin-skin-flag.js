// Helper for custom.css. Marks <html> so the theme does not need slow html:has(...) checks:
//   data-kt-skinned   a KefinTweaks skin is active
//   data-kt-skins     names of the loaded skins, e.g. "|NetFin|"
//   data-kt-je-tab    the open Jellyfin Enhanced tab (calendar, requests, recommendations)
//   data-kt-admin     the signed-in user is an administrator
(function () {
  'use strict';
  if (window.__ktSkinFlag) return;
  window.__ktSkinFlag = true;

  const root = document.documentElement;
  const tabs = ['calendar', 'requests', 'recommendations'];

  function set(name, value) {
    if (value === null) {
      if (root.hasAttribute(name)) root.removeAttribute(name);
    } else if (root.getAttribute(name) !== value) {
      root.setAttribute(name, value);
    }
  }

  function updateSkin() {
    set('data-kt-skinned', document.querySelector('[data-kefin-skin]') ? '' : null);
    const names = [...document.querySelectorAll('link[data-skin]')].map((l) => l.getAttribute('data-skin'));
    set('data-kt-skins', names.length ? '|' + names.join('|') + '|' : null);
  }

  function updateTab() {
    const open = tabs.filter((t) => {
      const panel = document.getElementById('je-native-tab-panel-' + t);
      return panel && panel.classList.contains('is-active') && panel.closest('.page:not(.hide)');
    });
    set('data-kt-je-tab', open.length ? open.join(' ') : null);
  }

  // Asked once per signed-in user, and again only when the user changes
  let adminFor = null;
  function updateAdmin() {
    let id = null;
    try {
      id = window.ApiClient && window.ApiClient.getCurrentUserId ? window.ApiClient.getCurrentUserId() : null;
    } catch (e) {
      id = null;
    }
    if (!id) {
      set('data-kt-admin', null);
      adminFor = null;
      return;
    }
    if (id === adminFor) return;
    adminFor = id;
    window.ApiClient.getCurrentUser().then((user) => {
      if (adminFor === id) set('data-kt-admin', user && user.Policy && user.Policy.IsAdministrator ? '' : null);
    }).catch(() => {
      adminFor = null;
    });
  }

  function start() {
    updateSkin();
    updateTab();
    updateAdmin();
    new MutationObserver(updateSkin).observe(document.head, {
      childList: true, subtree: true, attributes: true, attributeFilter: ['data-kefin-skin', 'data-skin'],
    });
    new MutationObserver(() => {
      updateTab();
      updateAdmin();
    }).observe(document.body, {
      childList: true, subtree: true, attributes: true, attributeFilter: ['class'],
    });
  }

  if (document.body) start();
  else document.addEventListener('DOMContentLoaded', start);
})();
