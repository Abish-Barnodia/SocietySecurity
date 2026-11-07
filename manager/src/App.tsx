import React, { useState, useEffect } from 'react';
import './index.css';
import Dashboard from './Dashboard';
import GuardManagement from './GuardManagement';
import ResidentDirectory from './ResidentDirectory';
import EventTimeline from './EventTimeline';
import AlertsEscalation from './AlertsEscalation';
import ExpectedVisitors from './ExpectedVisitors';
import CommunityControl from './CommunityControl';
import ReportsCompliance from './ReportsCompliance';
import WorkforceMgmt from './WorkforceMgmt';
import ParkingVehicles from './ParkingVehicles';
import EventsManagement from './EventsManagement';
import MaintenanceManagement from './MaintenanceManagement';
import FundManagement from './FundManagement';
import Login from './Login';
import LandingPage from './LandingPage';
import ManagerProfile from './ManagerProfile';
import Settings, { applyManagerTheme } from './Settings';
import CCTVMonitoring from './CCTVMonitoring';
import { SuperAdminPortal } from './super-admin/App';
import { PassVerificationView } from './PassVerificationView';
import Icon from './Icon';
import { io as connectSocket } from 'socket.io-client';

import { API_BASE } from './config';

const SOCKET_URL = API_BASE.replace(/\/api\/v1\/?$/, '');

// Applied synchronously at module load (before first paint) from the locally
// cached theme choice, so there's no flash of the wrong theme on refresh.
// Settings.tsx reconciles this against the DB value once it loads.
const cachedTheme = localStorage.getItem('managerTheme');
if (cachedTheme) applyManagerTheme(cachedTheme);

// Every screen calls the API directly with its own fetch() rather than a
// shared client, so a session dying mid-use (idle timeout, or another
// manager's login taking over the single-active-session lock) previously
// went undetected everywhere except the one check on initial page load —
// every subsequent action just silently 401'd while the UI looked normal.
// Patching fetch once here, rather than every call site, catches it
// everywhere without touching the ~15 files that call the API directly.
const nativeFetch = window.fetch.bind(window);
window.fetch = async (...args: Parameters<typeof fetch>) => {
  const response = await nativeFetch(...args);
  const url = typeof args[0] === 'string' ? args[0] : (args[0] as Request).url;
  if (response.status === 401 && url.startsWith(API_BASE) && !url.endsWith('/auth/login')) {
    window.dispatchEvent(new Event('manager-session-expired'));
  }
  return response;
};

const VALID_TABS = new Set([
  'dashboard', 'guards', 'residents', 'timeline', 'alerts', 'expected',
  'parking', 'cctv', 'reports', 'community', 'workforce', 'events',
  'maintenance', 'funds', 'settings', 'profile'
]);

const App: React.FC = () => {
  const [currentPath, setCurrentPath] = useState(() => window.location.pathname.toLowerCase());
  const tabFromPath = (path = window.location.pathname) => {
    const p = path.replace(/^\//, '').toLowerCase();
    return VALID_TABS.has(p) ? p : 'dashboard';
  };
  const [activeTab, setActiveTab] = useState(() => tabFromPath());
  // Bumped on every sidebar click (even re-clicking the current tab) and
  // used as the page-content key, so re-clicking "Guard Management" while
  // deep in a guard's profile actually remounts it back to the roster -
  // activeTab alone wouldn't change in that case, so nothing would happen.
  const [navResetToken, setNavResetToken] = useState(0);

  // Synchronous session check:
  // If there is no token/user in localStorage, we know immediately that the visitor
  // is unauthenticated. Initializing authChecked to true on frame 1 prevents an interim
  // blank/loading screen from flashing before rendering the Landing Page on '/'.
  const hasInitialSession = typeof window !== 'undefined' &&
    !!(localStorage.getItem('accessToken') || localStorage.getItem('superadmin_token')) &&
    !!localStorage.getItem('user');

  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [authChecked, setAuthChecked] = useState(!hasInitialSession);
  const [fullProfile, setFullProfile] = useState<any>(null);
  const [isSidebarCollapsed, setIsSidebarCollapsed] = useState(false);
  // alertId -> status, kept live via socket so the sidebar badge moves the
  // instant an alert is raised or acknowledged, by this manager or another
  // one — not just on the next 15s poll some other page happens to run.
  const [alertStatuses, setAlertStatuses] = useState<Record<string, string>>({});
  const [showLogoutModal, setShowLogoutModal] = useState(false);
  const unreadAlertCount = Object.values(alertStatuses).filter((s) => s !== 'ACKNOWLEDGED').length;

  useEffect(() => {
    // ponytail: silent logout — no browser alert(). The login screen appearing is signal enough.
    const onSessionExpired = () => {
      localStorage.removeItem('accessToken');
      localStorage.removeItem('refreshToken');
      localStorage.removeItem('user');
      setIsAuthenticated(false);
    };
    window.addEventListener('manager-session-expired', onSessionExpired);
    return () => window.removeEventListener('manager-session-expired', onSessionExpired);
  }, []);

  // Sync URL when tab changes — only when authenticated so we don't clobber
  // '/' → '/dashboard' before the landing page check can run.
  useEffect(() => {
    if (!isAuthenticated) return;
    const path = `/${activeTab}`;
    if (window.location.pathname.toLowerCase() !== path) {
      history.pushState(null, '', path);
      setCurrentPath(path);
    }
  }, [activeTab, isAuthenticated]);

  useEffect(() => {
    const onPop = () => {
      const path = window.location.pathname.toLowerCase();
      setCurrentPath(path);
      setActiveTab(tabFromPath(path));
    };
    window.addEventListener('popstate', onPop);
    return () => window.removeEventListener('popstate', onPop);
  }, []);

  useEffect(() => {
    const token = localStorage.getItem('accessToken');
    const storedUser = localStorage.getItem('user');
    if (!token || !storedUser) { setAuthChecked(true); return; }

    // Fetch full profile for property details, and confirm the stored token
    // is actually still valid — a stale/expired/session-ended token (e.g.
    // a manager whose Manager Portal session ended) must bounce back to
    // Login instead of leaving the app stuck with no data ever loading.
    // isAuthenticated only flips to true on success, so a bad token never
    // renders the Dashboard shell first — that used to fire the shell's own
    // data requests, which then 401'd and surfaced a jarring "session
    // expired" alert on what looked like a fresh page load.
    fetch(`${API_BASE}/auth/me`, {
      headers: { 'Authorization': `Bearer ${token}` }
    })
      .then(async (res) => {
        const data = await res.json();
        // ponytail: Disallow non-manager accounts (like RESIDENT) from staying authenticated in manager portal
        const role = data.data?.role;
        if (res.ok && data.status === 'success' && (role === 'MANAGER' || role === 'SUPER_ADMIN')) {
          setFullProfile(data.data);
          setIsAuthenticated(true);
        } else {
          localStorage.removeItem('accessToken');
          localStorage.removeItem('refreshToken');
          localStorage.removeItem('user');
          localStorage.removeItem('superadmin_token');
          setIsAuthenticated(false);
        }
      })
      .catch(console.error)
      .finally(() => setAuthChecked(true));
  }, [isAuthenticated]);

  useEffect(() => {
    if (!isAuthenticated) { setAlertStatuses({}); return; }
    const token = localStorage.getItem('accessToken');
    if (!token) return;

    fetch(`${API_BASE}/alerts`, { headers: { 'Authorization': `Bearer ${token}` } })
      .then((res) => res.json())
      .then((data) => {
        if (data.status === 'success' && Array.isArray(data.data)) {
          const map: Record<string, string> = {};
          for (const a of data.data) map[a.id] = a.status;
          setAlertStatuses(map);
        }
      })
      .catch(() => {});

    const socket = connectSocket(SOCKET_URL, { auth: { token }, transports: ['websocket'] });
    const upsert = (alert: any) => setAlertStatuses((prev) => ({ ...prev, [alert.id]: alert.status }));
    socket.on('new_alert', upsert);
    socket.on('alert_updated', upsert);
    return () => { socket.disconnect(); };
  }, [isAuthenticated]);

  const handleLogin = (_token: string, loggedInUser: any) => {
    // ponytail: Guard against non-manager roles
    if (loggedInUser?.role && loggedInUser.role !== 'MANAGER' && loggedInUser.role !== 'SUPER_ADMIN') {
      handleLogout();
      return;
    }
    if (loggedInUser) {
      setFullProfile(loggedInUser);
    }
    setIsAuthenticated(true);
  };

  const handleLogout = async () => {
    // Must actually hit the backend — for a manager this is what releases
    // the single-active-session lock immediately instead of leaving the
    // portal blocked for everyone else until the idle timeout.
    const token = localStorage.getItem('accessToken') || localStorage.getItem('superadmin_token');
    const storedRefreshToken = localStorage.getItem('refreshToken');
    try {
      await fetch(`${API_BASE}/auth/logout`, {
        method: 'POST',
        headers: { 'Authorization': `Bearer ${token}`, 'Content-Type': 'application/json' },
        body: JSON.stringify({ refreshToken: storedRefreshToken }),
      });
    } catch {
      // Log out locally regardless of network/API failure.
    }
    localStorage.removeItem('accessToken');
    localStorage.removeItem('refreshToken');
    localStorage.removeItem('user');
    localStorage.removeItem('superadmin_token');
    localStorage.removeItem('superadmin_user');
    document.documentElement.removeAttribute('data-theme');
    setFullProfile(null);
    setIsAuthenticated(false);
    history.pushState(null, '', '/');
    setCurrentPath('/');
  };

  // Public pass verification route for QR scans from any phone / camera browser
  if (currentPath === '/verify-pass' || currentPath === '/pass-verify' || currentPath === '/verify') {
    return <PassVerificationView />;
  }

  if (!authChecked) {
    return (
      <div style={{
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        height: '100vh',
        background: '#060A09',
        color: '#ffffff',
        gap: 16,
      }}>
        <div style={{
          width: 50,
          height: 50,
          borderRadius: 14,
          background: 'linear-gradient(135deg, #00C896 0%, #00A67C 100%)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          boxShadow: '0 4px 20px rgba(0, 200, 150, 0.4)',
        }}>
          <Icon name="shield-check" size={26} color="#ffffff" />
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 8, color: '#94A3B8', fontSize: 13, fontWeight: 500 }}>
          <Icon name="loader-2" className="spin" size={16} color="#00C896" />
          <span>Verifying session…</span>
        </div>
      </div>
    );
  }

  const handleLoginWithReturn = (token: string, user: any) => {
    handleLogin(token, user);
    const params = new URLSearchParams(window.location.search);
    const redirectPath = params.get('redirect');
    if (redirectPath) {
      history.replaceState(null, '', redirectPath);
      setCurrentPath(redirectPath.toLowerCase());
    } else {
      setActiveTab('dashboard');
      history.replaceState(null, '', '/dashboard');
      setCurrentPath('/dashboard');
    }
  };

  if (!isAuthenticated) {
    // If on root path ('/' or ''), render the Landing Page
    if (currentPath === '/' || currentPath === '') {
      return (
        <LandingPage
          onGoToLogin={() => {
            history.pushState({ returnTo: '/dashboard' }, '', '/login');
            setCurrentPath('/login');
          }}
        />
      );
    }

    // Otherwise render the Login screen
    return <Login onLogin={handleLoginWithReturn} />;
  }

  // ─── RBAC: If authenticated as Super Admin, render the Super Admin Portal ───
  const userRole = fullProfile?.role || (() => {
    try {
      return JSON.parse(localStorage.getItem('user') || '{}')?.role;
    } catch {
      return null;
    }
  })();

  if (userRole === 'SUPER_ADMIN') {
    return <SuperAdminPortal onLogout={handleLogout} />;
  }

  // ponytail: ensure residents or any other non-manager roles cannot render manager portal
  if (userRole !== 'MANAGER') {
    return <Login onLogin={handleLoginWithReturn} />;
  }

  const operationsNav = [
    { id: 'dashboard', label: 'Dashboard', icon: <Icon name="layout-dashboard" size={18} /> },
    { id: 'guards', label: 'Guard Management', icon: <Icon name="shield-check" size={18} /> },
    { id: 'residents', label: 'Resident Directory', icon: <Icon name="users" size={18} /> },
    { id: 'timeline', label: 'Event Timeline', icon: <Icon name="clock" size={18} /> },
    { id: 'alerts', label: 'Alerts & Escalation', icon: <Icon name="alert-triangle" size={18} />, badge: unreadAlertCount > 0 ? String(unreadAlertCount) : undefined },
    { id: 'expected', label: 'Expected Visitors', icon: <Icon name="user-check" size={18} /> },
    { id: 'parking', label: 'Parking & Vehicles', icon: <Icon name="car" size={18} /> },
    { id: 'cctv', label: 'CCTV Monitoring', icon: <Icon name="video" size={18} /> }
  ];

  const adminNav = [
    { id: 'reports', label: 'Reports', icon: <Icon name="file-text" size={18} /> },
    { id: 'community', label: 'Community Control', icon: <Icon name="users-group" size={18} /> },
    { id: 'workforce', label: 'Workforce Mgmt', icon: <Icon name="calendar-week" size={18} /> },
    { id: 'events', label: 'Events', icon: <Icon name="calendar-event" size={18} /> },
    { id: 'maintenance', label: 'Maintenance', icon: <Icon name="receipt" size={18} /> },
    { id: 'funds', label: 'Fund Management', icon: <Icon name="wallet" size={18} /> },
    { id: 'settings', label: 'Settings', icon: <Icon name="settings" size={18} /> }
  ];

  return (
    <div className="app-container">
      {/* Sidebar */}
      <aside className="sidebar" style={{ width: isSidebarCollapsed ? 72 : 260, transition: 'width 0.22s cubic-bezier(0.4,0,0.2,1)' }}>
        {/* Logo / Brand */}
        <div className="sidebar-header" style={{ marginBottom: 0, justifyContent: isSidebarCollapsed ? 'center' : 'flex-start' }}>
          {!isSidebarCollapsed && (
            <div style={{
              background: 'linear-gradient(135deg, #00C896 0%, #00A67C 100%)',
              padding: '7px', borderRadius: '9px', color: 'white', display: 'flex',
              boxShadow: '0 2px 8px rgba(0,200,150,0.35)', flexShrink: 0
            }}>
              <Icon name="shield-check" size={20} />
            </div>
          )}
          {!isSidebarCollapsed && (
            <span style={{ fontWeight: 800, fontSize: 16, letterSpacing: '-0.5px', color: 'white' }}>SecureGate</span>
          )}
          <div
            style={{
              marginLeft: isSidebarCollapsed ? 0 : 'auto',
              color: '#94A3B8', cursor: 'pointer', padding: 6, borderRadius: 6,
              transition: 'color 0.15s, background 0.15s',
              display: 'flex', alignItems: 'center', justifyContent: 'center',
            }}
            onClick={() => setIsSidebarCollapsed(!isSidebarCollapsed)}
            onMouseEnter={e => { e.currentTarget.style.color = '#00C896'; e.currentTarget.style.background = 'rgba(0,200,150,0.1)'; }}
            onMouseLeave={e => { e.currentTarget.style.color = '#94A3B8'; e.currentTarget.style.background = 'transparent'; }}
          >
            <Icon name="menu-2" size={20} />
          </div>
        </div>
        
        <div style={{ flex: 1, overflowY: 'auto', overflowX: 'hidden' }}>
          {!isSidebarCollapsed && <div className="sidebar-section">Operations</div>}
          {isSidebarCollapsed && <div style={{ height: 16 }} />}
          <nav className="sidebar-nav">
            {operationsNav.map(item => (
              <a
                key={item.id}
                href="#"
                className={`nav-item ${activeTab === item.id ? 'active' : ''}`}
                title={isSidebarCollapsed ? item.label : undefined}
                onClick={(e) => { e.preventDefault(); setActiveTab(item.id); setNavResetToken(c => c + 1); }}
              >
                <span style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0 }}>{item.icon}</span>
                {!isSidebarCollapsed && <span style={{ flex: 1, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' }}>{item.label}</span>}
                {!isSidebarCollapsed && item.badge && (
                  <span style={{
                    marginLeft: 'auto', background: '#F59E0B', color: 'white',
                    borderRadius: '50%', width: 18, height: 18,
                    display: 'flex', alignItems: 'center', justifyContent: 'center',
                    fontSize: 10, fontWeight: 700, flexShrink: 0
                  }}>
                    {item.badge}
                  </span>
                )}
              </a>
            ))}
          </nav>

          {!isSidebarCollapsed && <div className="sidebar-section" style={{ marginTop: 4 }}>Administration</div>}
          {isSidebarCollapsed && <div style={{ height: 12 }} />}
          <nav className="sidebar-nav">
            {adminNav.map(item => (
              <a
                key={item.id}
                href="#"
                className={`nav-item ${activeTab === item.id ? 'active' : ''}`}
                title={isSidebarCollapsed ? item.label : undefined}
                onClick={(e) => { e.preventDefault(); setActiveTab(item.id); setNavResetToken(c => c + 1); }}
              >
                <span style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0 }}>{item.icon}</span>
                {!isSidebarCollapsed && <span style={{ flex: 1, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' }}>{item.label}</span>}
              </a>
            ))}
          </nav>
        </div>

        {/* User Footer */}
        <div
          style={{
            padding: isSidebarCollapsed ? '14px 0' : '14px 16px',
            borderTop: '1px solid rgba(255,255,255,0.06)',
            display: 'flex', alignItems: 'center',
            gap: 10,
            background: 'rgba(0,0,0,0.2)',
            justifyContent: isSidebarCollapsed ? 'center' : 'flex-start',
            cursor: 'pointer',
          }}
          onClick={() => !isSidebarCollapsed && setActiveTab('profile')}
        >
          <div style={{
            width: 34, height: 34, borderRadius: '50%', flexShrink: 0,
            background: 'linear-gradient(135deg, #00C896 0%, #00A67C 100%)',
            color: 'white', display: 'flex', alignItems: 'center', justifyContent: 'center',
            fontWeight: 700, fontSize: 13, letterSpacing: '0.5px',
            boxShadow: '0 0 0 2px rgba(0,200,150,0.3)',
          }}>
            {(fullProfile?.manager?.name?.substring(0, 2) || 'AM').toUpperCase()}
          </div>
          {!isSidebarCollapsed && (
            <>
              <div style={{ flex: 1, minWidth: 0 }}>
                <div style={{ fontSize: 13, fontWeight: 600, color: 'white', whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' }}>
                  {fullProfile?.manager?.name || 'Loading...'}
                </div>
                <div style={{ fontSize: 11, color: '#3D5450', marginTop: 1 }}>
                  {fullProfile?.role === 'MANAGER' ? 'Facility Manager' : 'Admin'}
                </div>
              </div>
              <button
                onClick={(e) => { e.stopPropagation(); setShowLogoutModal(true); }}
                title="Logout"
                style={{
                  flexShrink: 0, color: '#3D5450', background: 'transparent',
                  border: 'none', cursor: 'pointer', display: 'flex',
                  alignItems: 'center', padding: 6, borderRadius: 6, transition: 'color 0.15s'
                }}
                onMouseEnter={e => (e.currentTarget.style.color = '#EF4444')}
                onMouseLeave={e => (e.currentTarget.style.color = '#3D5450')}
              >
                <Icon name="logout" size={16} />
              </button>
            </>
          )}
        </div>
      </aside>

      {/* Main Content */}
      <main className="main-content">
        {/* Topbar */}
        <header className="topbar">
          <div className="topbar-left" style={{ fontSize: 13 }}>
            <span style={{ color: 'var(--primary)' }}>●</span> Live
            <span style={{ margin: '0 8px', color: 'var(--border-color)' }}>•</span>
            <span style={{ color: 'var(--text-muted)' }}>Last refresh: 30s ago</span>
          </div>
          <div className="topbar-right">
            <input type="text" className="search-bar" placeholder="Search units, guards, passes..." />
            
            <div className="topbar-icon" onClick={() => setActiveTab('alerts')} style={{ cursor: 'pointer' }}>
              <Icon name="bell" size={18} />
              <span style={{ 
                position: 'absolute', top: 6, right: 6, 
                background: 'var(--warning)', borderRadius: '50%', 
                width: 6, height: 6 
              }}></span>
            </div>
            
            <div className="topbar-icon" onClick={() => setActiveTab('profile')} style={{ background: 'var(--primary-bg)', color: 'var(--primary)', cursor: 'pointer' }}>
              <Icon name="user" size={18} />
            </div>

            <div className="property-selector">
              <Icon name="building" size={16} color="var(--text-muted)" />
              {fullProfile?.manager?.property?.name || 'Loading...'}
              <Icon name="chevron-down" size={16} color="var(--text-muted)" />
            </div>
          </div>
        </header>

        {/* Page Content */}
        <div className="page-content" key={`${activeTab}-${navResetToken}`}>
          {activeTab === 'dashboard' && <Dashboard onNavigate={setActiveTab} />}
          {activeTab === 'guards' && <GuardManagement />}
          {activeTab === 'residents' && <ResidentDirectory />}
          {activeTab === 'timeline' && <EventTimeline />}
          {activeTab === 'alerts' && <AlertsEscalation />}
          {activeTab === 'expected' && <ExpectedVisitors />}
          {activeTab === 'parking' && <ParkingVehicles />}
          {activeTab === 'community' && <CommunityControl />}
          {activeTab === 'reports' && <ReportsCompliance />}
          {activeTab === 'workforce' && <WorkforceMgmt />}
          {activeTab === 'events' && <EventsManagement />}
          {activeTab === 'maintenance' && <MaintenanceManagement />}
          {activeTab === 'funds' && <FundManagement />}
          {activeTab === 'profile' && <ManagerProfile />}
          {activeTab === 'settings' && <Settings />}
          {activeTab === 'cctv' && <CCTVMonitoring />}
          {!VALID_TABS.has(activeTab) && <Dashboard onNavigate={setActiveTab} />}
        </div>
      </main>

      {/* Logout Confirmation Modal Card */}
      {showLogoutModal && (
        <div
          style={{
            position: 'fixed',
            inset: 0,
            zIndex: 99999,
            background: 'rgba(15, 23, 42, 0.65)',
            backdropFilter: 'blur(5px)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            padding: '16px',
            animation: 'fadeIn 0.15s ease-out',
          }}
          onClick={() => setShowLogoutModal(false)}
        >
          <div
            style={{
              background: 'var(--bg-card, #FFFFFF)',
              color: 'var(--text-main, #1E293B)',
              borderRadius: '16px',
              maxWidth: '400px',
              width: '100%',
              boxShadow: '0 25px 50px -12px rgba(0, 0, 0, 0.25)',
              border: '1px solid var(--border-color, #E2E8F0)',
              overflow: 'hidden',
              animation: 'scaleIn 0.2s cubic-bezier(0.16, 1, 0.3, 1)',
            }}
            onClick={(e) => e.stopPropagation()}
          >
            <div style={{ padding: '24px 24px 16px 24px', textAlign: 'center' }}>
              <div
                style={{
                  width: '52px',
                  height: '52px',
                  borderRadius: '50%',
                  background: 'rgba(239, 68, 68, 0.12)',
                  color: '#EF4444',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  margin: '0 auto 16px auto',
                }}
              >
                <Icon name="logout" size={26} color="#EF4444" />
              </div>

              <h3 style={{ margin: '0 0 8px 0', fontSize: '18px', fontWeight: 700, color: 'var(--text-main, #0F172A)' }}>
                Sign Out Confirmation
              </h3>
              <p style={{ margin: 0, fontSize: '14px', color: 'var(--text-muted, #64748B)', lineHeight: 1.5 }}>
                Are you sure you want to logout? You will need to enter your credentials to access the manager dashboard again.
              </p>
            </div>

            <div
              style={{
                padding: '12px 24px 24px 24px',
                display: 'flex',
                gap: '12px',
                justifyContent: 'center',
              }}
            >
              <button
                type="button"
                onClick={() => setShowLogoutModal(false)}
                style={{
                  flex: 1,
                  padding: '10px 16px',
                  borderRadius: '10px',
                  border: '1px solid var(--border-color, #CBD5E1)',
                  background: 'var(--bg-app, #F8FAFC)',
                  color: 'var(--text-main, #334155)',
                  fontSize: '14px',
                  fontWeight: 600,
                  cursor: 'pointer',
                  transition: 'all 0.15s ease',
                }}
              >
                Cancel
              </button>

              <button
                type="button"
                onClick={() => {
                  setShowLogoutModal(false);
                  handleLogout();
                }}
                style={{
                  flex: 1,
                  padding: '10px 16px',
                  borderRadius: '10px',
                  border: 'none',
                  background: '#EF4444',
                  color: '#FFFFFF',
                  fontSize: '14px',
                  fontWeight: 600,
                  cursor: 'pointer',
                  boxShadow: '0 2px 8px rgba(239, 68, 68, 0.35)',
                  transition: 'all 0.15s ease',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  gap: '6px',
                }}
              >
                <Icon name="logout" size={16} color="#FFFFFF" />
                <span>Log Out</span>
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default App;
