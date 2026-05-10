# Project Renaming Guide

## Summary

✅ **Good News!** Your project configuration is already correctly named `enterprise-insurance-platform` internally.

The Maven artifactId, parent references, and all module configurations already use the correct name. The only remaining step is to rename the root directory.

## Current Status

### ✅ Already Correct (No Changes Needed)

1. **Root POM Configuration**
   - `<artifactId>enterprise-insurance-platform</artifactId>` ✅
   - `<name>Enterprise Insurance Platform</name>` ✅

2. **All Module POMs**
   - api-gateway ✅
   - employee-service ✅
   - employer-service ✅
   - contribution-service ✅
   - batch-service ✅
   - notification-service ✅
   - identity-service ✅
   - integration-service ✅
   - common-lib ✅
   - config-server ✅

3. **Documentation**
   - README.md uses "Enterprise Insurance Platform" ✅

4. **Docker & Kubernetes**
   - All configurations use logical service names ✅
   - No references to the old directory name ✅

### 📁 What Needs to Change

**Only the root directory name:**
- From: `EnterpriseGradeInsuranceProject`
- To: `enterprise-insurance-platform`

## How to Rename the Directory

### Option 1: Using File Explorer (Recommended for Windows/WSL)

1. **Close your IDE** (IntelliJ IDEA)
2. **Navigate to the parent directory:**
   ```
   \\wsl.localhost\Ubuntu-24.04\home\prafulsonawane400\Applications\
   ```
3. **Right-click** on `EnterpriseGradeInsuranceProject`
4. **Select "Rename"**
5. **Type the new name:** `enterprise-insurance-platform`
6. **Press Enter**
7. **Reopen the project** in IntelliJ IDEA from the new location

### Option 2: Using WSL Terminal

```bash
cd /home/prafulsonawane400/Applications
mv EnterpriseGradeInsuranceProject enterprise-insurance-platform
```

### Option 3: Using Git (If you want to preserve Git history)

```bash
cd /home/prafulsonawane400/Applications
git mv EnterpriseGradeInsuranceProject enterprise-insurance-platform
cd enterprise-insurance-platform
git commit -m "Rename project directory to enterprise-insurance-platform"
```

## Post-Rename Steps

### 1. Update Your IDE

- **Close IntelliJ IDEA**
- **Rename the directory** (using one of the options above)
- **Reopen IntelliJ IDEA**
- **Open the project** from the new location:
  ```
  \\wsl.localhost\Ubuntu-24.04\home\prafulsonawane400\Applications\enterprise-insurance-platform
  ```

### 2. Update Git Remote (If applicable)

If you have a Git repository, you may want to update the repository name on GitHub/GitLab:

1. **On GitHub/GitLab:**
   - Go to repository Settings
   - Rename repository to `enterprise-insurance-platform`

2. **Update local remote URL:**
   ```bash
   git remote set-url origin <new-repository-url>
   ```

### 3. Update Any External References

Check and update:
- ✅ IDE workspace files (will auto-update)
- ✅ Bookmarks or shortcuts
- ✅ CI/CD pipeline configurations (if any)
- ✅ Documentation that references the directory path

### 4. Verify Everything Works

```bash
cd /home/prafulsonawane400/Applications/enterprise-insurance-platform
mvn clean verify
```

## Why This Renaming Is Safe

1. **Maven doesn't care about directory names** - it uses `<artifactId>` which is already correct
2. **No hardcoded paths** - all module references use relative paths
3. **Docker/Kubernetes configs** - use service names, not directory names
4. **Git history** - will be preserved if you use `git mv`

## Verification Checklist

After renaming, verify:

- [ ] Project opens in IntelliJ IDEA without errors
- [ ] `mvn clean verify` completes successfully
- [ ] All services start correctly
- [ ] Docker Compose works: `cd docker && docker compose up -d`
- [ ] Git status shows correct repository (if using Git)

## Naming Convention Benefits

✅ **`enterprise-insurance-platform`** follows best practices:
- Lowercase (standard for directories)
- Hyphen-separated (kebab-case)
- Descriptive and professional
- Matches the Maven artifactId
- Easy to type and remember
- Consistent with modern project naming

## Need Help?

If you encounter any issues during renaming:
1. Make sure all IDE windows are closed
2. Ensure no processes are using files in the directory
3. Check file permissions
4. Verify the new name doesn't conflict with existing directories

---

**Created:** 2026-05-10  
**Purpose:** Guide for safely renaming project directory from `EnterpriseGradeInsuranceProject` to `enterprise-insurance-platform`