# Publishing checklist

1. Repository: https://github.com/eduardocspm/ha-qobuz-connect.
2. Review the upstream source and license at the exact v1.8.0 tag. The upstream main branch currently advertises MIT; confirm the tagged license and preserve it in distributed images. The packaging uses MIT (see LICENSE).
3. Create a repository, upload all files (including .github) on branch main. Optionally add its URL and maintainer to repository.yaml, and its URL to qobuz_pulse/config.yaml.
4. GitHub Actions will build Linux amd64 and arm64 images, publishing the version from config.yaml to ghcr.io/eduardocspm/ha-qobuz-connect. For a manually uploaded initial revision use workflow_dispatch if needed. Pull requests build but do not publish.
5. Confirm both platforms built successfully. Make the GHCR package public (GitHub repository visibility does not necessarily make the package public). Confirm that an unauthenticated pull succeeds.
6. Only then add the following line to qobuz_pulse/config.yaml, using the published package image:
   ```yaml
   image: "ghcr.io/eduardocspm/ha-qobuz-connect"
   ```
   Until then, the app installs via local Docker build rather than relying on an unavailable registry.
7. Test a fresh installation on amd64 and aarch64, authentication, playback, volume, reboot/persistence, DAC selection, web UI, and recovery. Do not claim ARM64 support is validated until tested. Publish as a preview until verified.
8. For releases, bump config.yaml version before modifying app behavior or dependencies; build and validate new images before distributing. Do not republish a version with different application code. Consider pinning base image and actions by verified digests/commits for production releases.

This package does not include credentials, Qobuz content, or a compiled image. The Dockerfile fetches upstream code at build time.
