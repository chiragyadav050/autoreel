import os

from google.cloud import storage

_client: storage.Client | None = None


def _get_bucket_name() -> str:
    name = os.getenv("GCS_BUCKET_NAME", "")
    if not name:
        raise EnvironmentError("GCS_BUCKET_NAME env var is not set")
    return name


def _get_client() -> storage.Client:
    global _client
    if _client is None:
        _client = storage.Client()
    return _client


def _get_bucket() -> storage.Bucket:
    return _get_client().bucket(_get_bucket_name())


def upload_to_gcs(local_path: str, destination_blob: str) -> str:
    """Upload file to GCS. Returns gs:// URI."""
    bucket_name = _get_bucket_name()
    blob = _get_bucket().blob(destination_blob)
    blob.upload_from_filename(local_path)
    return f"gs://{bucket_name}/{destination_blob}"


def download_from_gcs(gcs_uri: str, local_path: str) -> str:
    """Download from gs:// URI to local path. Returns local_path."""
    bucket_name, blob_name = _parse_gcs_uri(gcs_uri)
    expected = _get_bucket_name()
    if bucket_name != expected:
        raise ValueError(f"Unexpected bucket in GCS URI: {bucket_name!r} (expected {expected!r})")
    _get_client().bucket(bucket_name).blob(blob_name).download_to_filename(local_path)
    return local_path


def get_public_url(gcs_uri: str) -> str:
    """Convert gs:// URI to public HTTPS URL (bucket must have allUsers:objectViewer)."""
    bucket_name, blob_name = _parse_gcs_uri(gcs_uri)
    return f"https://storage.googleapis.com/{bucket_name}/{blob_name}"


def upload_and_get_public_url(local_path: str, destination_blob: str) -> str:
    """Upload file and return its public HTTPS URL."""
    upload_to_gcs(local_path, destination_blob)
    return f"https://storage.googleapis.com/{_get_bucket_name()}/{destination_blob}"


def _parse_gcs_uri(gcs_uri: str) -> tuple[str, str]:
    """Parse gs://bucket/blob into (bucket, blob)."""
    if not gcs_uri.startswith("gs://"):
        raise ValueError(f"Invalid GCS URI: {gcs_uri}")
    path = gcs_uri[5:]
    bucket_name, _, blob_name = path.partition("/")
    return bucket_name, blob_name
