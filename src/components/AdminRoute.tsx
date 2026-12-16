import { Navigate } from "react-router-dom";
import { ReactNode, useEffect, useState } from "react";
import { toast } from "sonner";
import { canAccess, getTeamPermissions, setAdminSession, setTeamAdminSession, type PermissionArea } from "@/utils/adminAuth";

interface AdminRouteProps {
  children: ReactNode;
  /** Restrict this page to a specific permission area - the owner always
   * passes; a team member needs that area granted in Admin -> Team. */
  requirePermission?: PermissionArea;
  /** Restrict this page to the main admin outright - no permission a team
   * member holds can open it (Dashboard, System Control, Team, etc). Only
   * needed when requirePermission isn't set; the two are never combined. */
  ownerOnly?: boolean;
}

const AdminRoute = ({ children, requirePermission, ownerOnly }: AdminRouteProps) => {
  // The session cookie is HttpOnly (the page can't see it). This tab's own memory of being
  // signed in lives in sessionStorage; in a NEW tab it's empty, so ask the server once.
  const remembered = sessionStorage.getItem('isAdmin') === 'true' || sessionStorage.getItem('isTeamAdmin') === 'true';
  const [verifying, setVerifying] = useState(!remembered);

  useEffect(() => {
    if (remembered) return;
    fetch('/api/admin/session', { credentials: 'include', cache: 'no-store' })
      .then(async (res) => {
        if (!res.ok) return;
        const data = await res.json();
        if (data.role === 'owner') setAdminSession();
        else if (data.role === 'team' && data.admin) setTeamAdminSession(data.admin);
      })
      .catch(() => {})
      .finally(() => setVerifying(false));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  if (verifying) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gray-100">
        <div className="animate-spin rounded-full h-10 w-10 border-b-2 border-blue-600" />
      </div>
    );
  }

  // Check if user is authenticated as admin.
  // Two identities: the owner (full access) or a team member restricted to
  // whichever permission areas they were granted - see src/utils/adminAuth.ts.
  const isOwner = sessionStorage.getItem('isAdmin') === 'true';
  const isTeam = sessionStorage.getItem('isTeamAdmin') === 'true';
  const isAdmin = isOwner || isTeam;

  if (!isAdmin) {
    // Redirect to admin login if not authenticated
    return <Navigate to="/admin/login" replace />;
  }

  const teamPermissions = getTeamPermissions();
  const denied = requirePermission ? !canAccess(requirePermission) : ownerOnly ? !isOwner : false;

  if (denied) {
    toast.error("You don't have access to that section");
    return <Navigate to={teamPermissions[0] ? `/admin/${teamPermissions[0]}` : "/admin/login"} replace />;
  }

  return <>{children}</>;
};

export default AdminRoute;
