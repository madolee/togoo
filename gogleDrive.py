
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
import io

# Replace with your own credentials and file ID
creds = None
file_id = '1-Nrmt54OcB_bObUUnspz07EvetAieeJatyh0FRQB6nk'

# Create a Drive API client
service = build('drive', 'v3', credentials=creds)

# Download the file as a txt file
request = service.files().export_media(fileId=file_id, mimeType='text/plain')
fh = io.FileIO('c:\soke\gdrive.txt', 'wb')
downloader = MediaIoBaseDownload(fh, request)
done = False
while done is False:
    status, done = downloader.next_chunk()
    print(f'Download {int(status.progress() * 100)}.')
