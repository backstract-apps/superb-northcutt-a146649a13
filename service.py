from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_books(request: Request, db: Session):

    query = db.query(models.Books)

    books_all = query.all()
    books_all = (
        [new_data.to_dict() for new_data in books_all] if books_all else books_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_all": books_all},
    }
    return res


async def get_books_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.id == id))

    books_one = query.first()

    books_one = (
        (books_one.to_dict() if hasattr(books_one, "to_dict") else vars(books_one))
        if books_one
        else books_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_one": books_one},
    }
    return res


async def post_books(
    request: Request,
    db: Session,
    raw_data: schemas.PostBooks,
):
    title: str = raw_data.title
    author: str = raw_data.author
    isbn: str = raw_data.isbn
    available_quantity: Union[int, float] = raw_data.available_quantity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "isbn": isbn,
        "title": title,
        "author": author,
        "created_at_dt": created_at_dt,
        "available_quantity": available_quantity,
    }
    new_books = models.Books(**record_to_be_added)
    db.add(new_books)
    db.commit()
    db.refresh(new_books)
    books_inserted_record = new_books.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_inserted_record": books_inserted_record},
    }
    return res


async def put_books_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBooksId,
):
    id: Union[int, float] = raw_data.id
    title: str = raw_data.title
    author: str = raw_data.author
    isbn: str = raw_data.isbn
    available_quantity: Union[int, float] = raw_data.available_quantity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.id == id))
    books_edited_record = query.first()

    if books_edited_record:
        for key, value in {
            "id": id,
            "isbn": isbn,
            "title": title,
            "author": author,
            "created_at_dt": created_at_dt,
            "available_quantity": available_quantity,
        }.items():
            setattr(books_edited_record, key, value)

        db.commit()

        db.refresh(books_edited_record)

        books_edited_record = (
            books_edited_record.to_dict()
            if hasattr(books_edited_record, "to_dict")
            else vars(books_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_edited_record": books_edited_record},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    name: str = raw_data.name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    name: str = raw_data.name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_books_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Books)
    query = query.filter(and_(models.Books.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        books_deleted = record_to_delete.to_dict()
    else:
        books_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"books_deleted": books_deleted},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """TKxpdxciJsxRKEcflxOTX4x4e2w5256zGQWbdn562xk=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def get_fines(request: Request, db: Session):

    query = db.query(models.Fines)

    fines_all = query.all()
    fines_all = (
        [new_data.to_dict() for new_data in fines_all] if fines_all else fines_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fines_all": fines_all},
    }
    return res


async def get_fines_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Fines)
    query = query.filter(and_(models.Fines.id == id))

    fines_one = query.first()

    fines_one = (
        (fines_one.to_dict() if hasattr(fines_one, "to_dict") else vars(fines_one))
        if fines_one
        else fines_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fines_one": fines_one},
    }
    return res


async def post_fines(
    request: Request,
    db: Session,
    raw_data: schemas.PostFines,
):
    issuance_id: Union[int, float] = raw_data.issuance_id
    amount: float = raw_data.amount
    is_paid: Union[int, float] = raw_data.is_paid
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "amount": amount,
        "is_paid": is_paid,
        "issuance_id": issuance_id,
        "created_at_dt": created_at_dt,
    }
    new_fines = models.Fines(**record_to_be_added)
    db.add(new_fines)
    db.commit()
    db.refresh(new_fines)
    fines_inserted_record = new_fines.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fines_inserted_record": fines_inserted_record},
    }
    return res


async def put_fines_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFinesId,
):
    id: Union[int, float] = raw_data.id
    issuance_id: Union[int, float] = raw_data.issuance_id
    amount: float = raw_data.amount
    is_paid: Union[int, float] = raw_data.is_paid
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Fines)
    query = query.filter(and_(models.Fines.id == id))
    fines_edited_record = query.first()

    if fines_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "is_paid": is_paid,
            "issuance_id": issuance_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(fines_edited_record, key, value)

        db.commit()

        db.refresh(fines_edited_record)

        fines_edited_record = (
            fines_edited_record.to_dict()
            if hasattr(fines_edited_record, "to_dict")
            else vars(fines_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fines_edited_record": fines_edited_record},
    }
    return res


async def delete_fines_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Fines)
    query = query.filter(and_(models.Fines.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        fines_deleted = record_to_delete.to_dict()
    else:
        fines_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fines_deleted": fines_deleted},
    }
    return res


async def get_issuances(request: Request, db: Session):

    query = db.query(models.Issuances)

    issuances_all = query.all()
    issuances_all = (
        [new_data.to_dict() for new_data in issuances_all]
        if issuances_all
        else issuances_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"issuances_all": issuances_all},
    }
    return res


async def get_issuances_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Issuances)
    query = query.filter(and_(models.Issuances.id == id))

    issuances_one = query.first()

    issuances_one = (
        (
            issuances_one.to_dict()
            if hasattr(issuances_one, "to_dict")
            else vars(issuances_one)
        )
        if issuances_one
        else issuances_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"issuances_one": issuances_one},
    }
    return res


async def post_issuances(
    request: Request,
    db: Session,
    raw_data: schemas.PostIssuances,
):
    user_id: Union[int, float] = raw_data.user_id
    book_id: Union[int, float] = raw_data.book_id
    status: str = raw_data.status
    due_date_dt: str = convert_to_datetime(raw_data.due_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "book_id": book_id,
        "user_id": user_id,
        "due_date_dt": due_date_dt,
        "created_at_dt": created_at_dt,
    }
    new_issuances = models.Issuances(**record_to_be_added)
    db.add(new_issuances)
    db.commit()
    db.refresh(new_issuances)
    issuances_inserted_record = new_issuances.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"issuances_inserted_record": issuances_inserted_record},
    }
    return res


async def put_issuances_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutIssuancesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    book_id: Union[int, float] = raw_data.book_id
    status: str = raw_data.status
    due_date_dt: str = convert_to_datetime(raw_data.due_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Issuances)
    query = query.filter(and_(models.Issuances.id == id))
    issuances_edited_record = query.first()

    if issuances_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "book_id": book_id,
            "user_id": user_id,
            "due_date_dt": due_date_dt,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(issuances_edited_record, key, value)

        db.commit()

        db.refresh(issuances_edited_record)

        issuances_edited_record = (
            issuances_edited_record.to_dict()
            if hasattr(issuances_edited_record, "to_dict")
            else vars(issuances_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"issuances_edited_record": issuances_edited_record},
    }
    return res


async def delete_issuances_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Issuances)
    query = query.filter(and_(models.Issuances.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        issuances_deleted = record_to_delete.to_dict()
    else:
        issuances_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"issuances_deleted": issuances_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJhZnNoYWh1c3NhaW44NkBnbWFpbC5jb20iLCAidXNlcl9pZCI6ICJjZjFiNWQyOGFiM2U0ZDUwODcyZjVlNTY4NmI4OWYyMyIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTEyIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJBZnNoYSIsICJzaWdudXBfcXVlc3Rpb24iOiAwLCAidG9rZW5fbGltaXQiOiBudWxsLCAidG9rZW5fdHlwZSI6ICJhY2Nlc3MiLCAiZXhwIjogMTc3ODI3NDQ2MCwgImV4cGlyeV90aW1lIjogMTc3ODI3NDQ2MH3VowGvOqhx0S7cwK3QW0u7FM-23phbrkKncAGdMo_QEoTWhLELSt0Rnp809swhH-s95pORV1cS9GXvhe2sa5gM",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_006bd97fea624f32a20bcdceb7ec46bf",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    name: str = raw_data.name
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"name": name, "email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """TKxpdxciJsxRKEcflxOTX4x4e2w5256zGQWbdn562xk="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """TKxpdxciJsxRKEcflxOTX4x4e2w5256zGQWbdn562xk="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res
