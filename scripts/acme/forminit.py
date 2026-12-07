"""Send a prepared public contribution and decode authorized Forminit reads."""

import io
import json
import re
from http.client import HTTPException
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
from uuid import uuid4
from zipfile import is_zipfile

from .core.repository import require


_ENDPOINT = 'https://forminit.com/f/'
MAX_ZIP_BYTES = 25 * 1024 * 1024
_REJECTIONS = {400, 401, 403, 404, 405, 410, 413, 415, 422, 429}


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _reference(value):
    return _text(value) or (type(value) is int and value > 0)


def _check_form_id(form_id):
    require(_text(form_id) and re.fullmatch(r'[A-Za-z0-9_-]+', form_id),
            'Supply the selected Forminit form ID.')


def _check_send_package(package):
    require(isinstance(package, dict), 'An ACME package must be a JSON object.')
    for field in ('invitation', 'result', 'self_check'):
        require(_text(package.get(field)), 'An ACME package needs text for ' + field + '.')
    if 'input_revision' in package:
        require(_text(package['input_revision']), 'The public input revision must be nonempty text.')


def _observe_response(outcome, response):
    status = response.getcode()
    outcome['http_status'] = status
    if status not in _REJECTIONS and not 200 <= status < 300:
        return
    headers = getattr(response, 'headers', None) or {}
    if headers.get('CF-Mitigated', '').lower() == 'challenge':
        return
    try:
        reply = json.load(response)
    except (ValueError, RecursionError):
        reply = None
    if isinstance(reply, dict) and any(reply.get(field) for field in
                                       ('challenge', 'captcha', 'captcha_required', 'requiresCaptcha')):
        return
    if status in _REJECTIONS:
        if isinstance(reply, dict) or 'text/html' not in headers.get('Content-Type', '').lower():
            outcome['status'] = 'rejected'
        return
    if not isinstance(reply, dict):
        return
    if reply.get('success') is False or reply.get('ok') is False:
        outcome['status'] = 'rejected'
        return
    if status == 200 and reply.get('success') is True and not reply.get('error') and not reply.get('errors'):
        submission = reply.get('submission')
        if isinstance(submission, dict) and _text(submission.get('hashId')):
            outcome.update(status='confirmed', receipt=submission['hashId'])


def _check_zip_name(name):
    require(_text(name) and name.lower().endswith('.zip') and len(name) > 4
            and not re.search(r'[/\\"\x00-\x1f\x7f]', name),
            'Supply a ZIP filename without a directory or header delimiters.')


def _read_zip(path, limit):
    require(path.is_file(), 'Supply a local ZIP attachment file.')
    with path.open('rb') as stream:
        data = stream.read(limit + 1)
    require(len(data) <= limit, f'The ZIP exceeds the selected {limit}-byte limit.')
    require(is_zipfile(io.BytesIO(data)), 'The attachment must be a ZIP archive.')
    return data


def _multipart(original, name, archive):
    boundary = uuid4().hex
    body = (f'--{boundary}\r\n'
            'Content-Disposition: form-data; name="fi-text-acme"\r\n'
            'Content-Type: text/plain; charset=utf-8\r\n\r\n'
            f'{original}\r\n'
            f'--{boundary}\r\n'
            f'Content-Disposition: form-data; name="fi-file-materials"; filename="{name}"\r\n'
            'Content-Type: application/zip\r\n\r\n').encode('utf-8')
    return body + archive + f'\r\n--{boundary}--\r\n'.encode('ascii'), f'multipart/form-data; boundary={boundary}'


def prepare_send(form_id, invitation, package, *, zip_file=None, max_zip_bytes=MAX_ZIP_BYTES):
    """Validate local inputs and build the request without opening a connection."""
    _check_form_id(form_id)
    _check_send_package(package)
    require(package['invitation'] == invitation,
            'The package invitation must match the selected fixed invitation.')
    payload = package.copy()
    payload.pop('request_id', None)
    if zip_file is None:
        require(payload.get('attachment') is None, 'Supply the ZIP declared in the ACME package.')
        original = json.dumps(payload, ensure_ascii=False, allow_nan=False)
        data = {'blocks': [{'type': 'text', 'name': 'acme', 'value': original}]}
        body = json.dumps(data, ensure_ascii=False).encode('utf-8')
        content_type = 'application/json'
    else:
        path = Path(zip_file)
        _check_zip_name(path.name)
        require(type(max_zip_bytes) is int and 0 < max_zip_bytes <= MAX_ZIP_BYTES,
                f'The Forminit ZIP limit must be between 1 and {MAX_ZIP_BYTES} bytes.')
        declared = payload.get('attachment')
        require(declared is None or declared == path.name,
                'The ZIP filename must match the package attachment name.')
        payload['attachment'] = path.name
        archive = _read_zip(path, max_zip_bytes)
        original = json.dumps(payload, ensure_ascii=False, allow_nan=False)
        body, content_type = _multipart(original, path.name, archive)
    return Request(_ENDPOINT + form_id, data=body, method='POST',
                   headers={'Content-Type': content_type, 'Accept': 'application/json'})


def send_prepared(request, form_id, invitation):
    """Make one public POST and report what its response establishes."""
    outcome = {'provider': 'forminit', 'form_id': form_id, 'invitation': invitation, 'status': 'unconfirmed'}
    try:
        try:
            response = build_opener(_NoRedirect()).open(request, timeout=15)
        except HTTPError as error:
            response = error
        with response:
            _observe_response(outcome, response)
    except (OSError, HTTPException):
        # A lost response can follow a successful write.
        pass
    return outcome


def send(form_id, invitation, package, *, zip_file=None, max_zip_bytes=MAX_ZIP_BYTES):
    request = prepare_send(form_id, invitation, package, zip_file=zip_file, max_zip_bytes=max_zip_bytes)
    return send_prepared(request, form_id, invitation)


def _check_read_form(form_id, document):
    for field in ('formId', 'form_id'):
        if field in document:
            value = document[field]
            require(_reference(value) and str(value) == form_id,
                    'The supplied read names a different form.')


def _references(item):
    references = {}
    if not isinstance(item, dict):
        return references
    for field in ('_id', 'id', 'hashId', 'submission_id'):
        value = item.get(field)
        if _reference(value):
            references['submission_id'] = value
            break
    if _reference(item.get('message_id')):
        references['message_id'] = item['message_id']

    has_notification = 'message_id' in references or _reference(item.get('notification_date'))
    service_fields = (('submissionDate', 'received_at') if has_notification
                      else ('submissionDate', 'date', 'received_at'))
    service_times = {field: item[field] for field in service_fields if _reference(item.get(field))}
    notification_times = {field: item[field] for field in ('notification_date', 'date')
                          if has_notification and _reference(item.get(field))}
    if service_times:
        references['received_at'] = next(iter(service_times.values()))
    if notification_times:
        references['notification_date'] = next(iter(notification_times.values()))
    if len(set(service_times.values())) > 1 or len(set(notification_times.values())) > 1:
        references['timing_evidence'] = {'service': service_times, 'notification': notification_times}
    return references


def _decode_attachment(package, fields, zip_file):
    declared = package.get('attachment')
    if declared is not None:
        _check_zip_name(declared)
    materials = fields.get('materials')
    if isinstance(materials, list) and len(materials) == 1:
        materials = materials[0]
    if not materials and declared is None and zip_file is None:
        return None
    require(not materials or isinstance(materials, dict), 'The materials block must identify one ZIP archive.')
    materials = materials or {}
    actual = materials.get('name') or materials.get('filename')
    name = declared if actual is None else actual
    _check_zip_name(name)
    require(declared is None or name == declared,
            'The materials filename differs from the declared ZIP attachment.')
    attachment = {'name': name}
    size = materials.get('size')
    if type(size) is int and size >= 0:
        attachment['size'] = size

    url = materials.get('url') or materials.get('file')
    if _text(url):
        parsed = urlsplit(url)
        if parsed.scheme == 'https' and parsed.hostname and parsed.username is None and parsed.password is None:
            attachment['url'] = url
    if zip_file is not None:
        path = Path(zip_file)
        require(path.name == name, 'The local ZIP filename differs from the selected submission.')
        downloaded_size = len(_read_zip(path, MAX_ZIP_BYTES))
        require('size' not in attachment or downloaded_size == size,
                'The local ZIP size differs from the selected submission.')
        attachment.update(local_file=str(path), size=downloaded_size)
    require('url' in attachment or 'local_file' in attachment,
            f'The ZIP attachment {name!r} is unavailable in this read. Retrieve it from the same authorized submission.')
    return attachment


def _decode_item(form_id, item, references, zip_file=None):
    require(isinstance(item, dict), 'A Forminit submission must be a JSON object.')
    _check_read_form(form_id, item)
    # Legacy REST responses carried submitted fields on the item itself.
    fields = item.get('blocks', item)
    original = fields.get('acme') if isinstance(fields, dict) else None
    require(_text(original), 'The selected submission must contain the original acme text.')
    try:
        package = json.loads(original)
    except (ValueError, RecursionError) as error:
        raise ValueError('The acme text must contain a JSON package.') from error
    require(isinstance(package, dict), 'An ACME package must be a JSON object.')
    result = {'provider': 'forminit', 'form_id': form_id, **references,
              'original_acme': original, 'package': package}
    try:
        # Check the CLI's indented serializer at page depth while failures are still item-local.
        json.dumps({'returns': [result]}, ensure_ascii=False, indent=2, allow_nan=False)
    except RecursionError as error:
        raise ValueError("The acme package exceeds the decoder's supported serialization nesting.") from error
    except ValueError as error:
        raise ValueError("The acme package exceeds the decoder's supported finite numeric representation.") from error
    try:
        attachment = _decode_attachment(package, fields, zip_file)
    except (ValueError, OSError) as error:
        return result, str(error)
    if attachment is not None:
        result['attachment'] = attachment
    return result, None


def _decode_page(form_id, document):
    data = document.get('data')
    require(document.get('success') is True and isinstance(data, dict),
            'The supplied Forminit read did not return a successful page.')
    require(data.get('formId', data.get('id')) == form_id, 'The Forminit page names a different form.')
    _check_read_form(form_id, data)
    items = data.get('submissions')
    pagination = data.get('pagination')
    require(isinstance(items, list) and isinstance(pagination, dict),
            'A Forminit page needs its submissions and pagination.')
    current = pagination.get('currentPage')
    last = pagination.get('lastPage')
    require(type(current) is int and current >= 1 and type(last) is int and last >= 0
            and (current <= last or not items), 'The Forminit page has invalid page numbers.')

    returns = []
    errors = []
    for position, item in enumerate(items, start=1):
        references = _references(item)
        try:
            decoded, problem = _decode_item(form_id, item, references)
            returns.append(decoded)
        except ValueError as error:
            problem = str(error)
        if problem:
            errors.append({'page': current, 'position': position, **references, 'error': problem})
    result = {'provider': 'forminit', 'form_id': form_id, 'returns': returns,
              'next_page': current + 1 if current < last else None}
    if errors:
        result['errors'] = errors
    return result


def decode(form_id, document, *, zip_file=None):
    """Decode a selected item or one page from the receiver's authorized read."""
    _check_form_id(form_id)
    require(isinstance(document, dict), 'Supply a Forminit record or page from an authorized read.')
    _check_read_form(form_id, document)
    require(document.get('success') is not False and not document.get('error') and not document.get('errors'),
            'The supplied read reports a retrieval error.')
    if 'success' in document or 'data' in document:
        require(zip_file is None, 'Supply a local ZIP with one selected submission, not a page.')
        return _decode_page(form_id, document)

    references = _references(document)
    try:
        result, problem = _decode_item(form_id, document, references, zip_file)
    except ValueError as error:
        reference = references.get('submission_id', references.get('message_id'))
        if reference is None:
            raise
        raise ValueError(f'Forminit submission {reference!r} could not be decoded. {error}') from error
    if problem:
        result['errors'] = [{**references, 'error': problem}]
    return result
