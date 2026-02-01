from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def health_check(request):
    return Response({
        "status": "Backend is running",
        "module": "Equipment API"
    })

import pandas as pd
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Dataset

REQUIRED_COLUMNS = [
    "Equipment Name",
    "Type",
    "Flowrate",
    "Pressure",
    "Temperature"
]

@api_view(['POST'])
def upload_csv(request):
    if 'file' not in request.FILES:
        return Response(
            {"error": "No file uploaded"},
            status=status.HTTP_400_BAD_REQUEST
        )

    file = request.FILES['file']

    try:
        df = pd.read_csv(file)
    except Exception:
        return Response(
            {"error": "Invalid CSV file"},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Validate columns
    if not all(col in df.columns for col in REQUIRED_COLUMNS):
        return Response(
            {"error": "CSV does not contain required columns"},
            status=status.HTTP_400_BAD_REQUEST
        )

    summary = {
        "total_equipment": int(len(df)),
        "average_flowrate": float(df["Flowrate"].mean()),
        "average_pressure": float(df["Pressure"].mean()),
        "average_temperature": float(df["Temperature"].mean()),
        "type_distribution": df["Type"].value_counts().to_dict()
    }

    dataset = Dataset.objects.create(
        file_name=file.name,
        summary=summary
    )

    # Keep only last 5 uploads
    datasets = Dataset.objects.order_by('-uploaded_at')
    if datasets.count() > 5:
        for old in datasets[5:]:
            old.delete()

    return Response(summary, status=status.HTTP_201_CREATED)

from .models import Dataset

@api_view(['GET'])
def upload_history(request):
    datasets = Dataset.objects.order_by('-uploaded_at')[:5]

    history = []
    for data in datasets:
        history.append({
            "file_name": data.file_name,
            "uploaded_at": data.uploaded_at,
            "summary": data.summary
        })

    return Response(history)
