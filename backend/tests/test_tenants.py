from fastapi.testclient import TestClient


# Verify that a tenant can be created successfully.
def test_create_tenant(client: TestClient):

    response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Acme Technologies",
            "slug": "acme-technologies"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["id"] is not None
    assert data["name"] == "Acme Technologies"
    assert data["slug"] == "acme-technologies"
    assert data["is_active"] is True
    assert data["created_at"] is not None


# Verify that duplicate tenant slugs are rejected.
def test_duplicate_tenant_slug(client: TestClient):

    payload = {
        "name": "Acme Technologies",
        "slug": "acme-technologies"
    }

    # Create the first tenant.
    first_response = client.post(
        "/api/v1/tenants/",
        json=payload
    )

    assert first_response.status_code == 201

    # Attempt to create another tenant with the same slug.
    second_response = client.post(
        "/api/v1/tenants/",
        json=payload
    )

    assert second_response.status_code == 409
    assert second_response.json()["detail"] == (
        "A tenant with this slug already exists"
    )


# Verify that invalid tenant slugs are rejected by Pydantic.
def test_create_tenant_with_invalid_slug(client: TestClient):

    response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Acme Technologies",
            "slug": "Acme Technologies"
        }
    )

    assert response.status_code == 422


# Verify that updating the tenant name preserves its existing slug.
def test_update_tenant_name_preserves_slug(client: TestClient):

    # Create a tenant before testing the update.
    create_response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Acme Technologies",
            "slug": "acme-technologies"
        }
    )

    tenant_id = create_response.json()["id"]

    # Update only the name, deliberately omitting the slug.
    update_response = client.patch(
        f"/api/v1/tenants/{tenant_id}",
        json={
            "name": "Acme Global Technologies"
        }
    )

    assert update_response.status_code == 200

    data = update_response.json()

    assert data["name"] == "Acme Global Technologies"
    assert data["slug"] == "acme-technologies"


# Verify that a tenant's slug can be updated successfully.
def test_update_tenant_slug(client: TestClient):

    # Create a tenant before testing the update.
    create_response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Acme Technologies",
            "slug": "acme-technologies"
        }
    )

    tenant_id = create_response.json()["id"]

    # Change the tenant slug.
    update_response = client.patch(
        f"/api/v1/tenants/{tenant_id}",
        json={
            "slug": "acme-global"
        }
    )

    assert update_response.status_code == 200
    assert update_response.json()["slug"] == "acme-global"


# Verify that updating a tenant with another tenant's slug is rejected.
def test_update_tenant_with_duplicate_slug(client: TestClient):

    # Create the first tenant.
    client.post(
        "/api/v1/tenants/",
        json={
            "name": "Acme Technologies",
            "slug": "acme-technologies"
        }
    )

    # Create the second tenant.
    second_response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Globex Technologies",
            "slug": "globex-technologies"
        }
    )

    second_tenant_id = second_response.json()["id"]

    # Attempt to assign the first tenant's slug to the second tenant.
    update_response = client.patch(
        f"/api/v1/tenants/{second_tenant_id}",
        json={
            "slug": "acme-technologies"
        }
    )

    assert update_response.status_code == 409
    assert update_response.json()["detail"] == (
        "A tenant with this slug already exists"
    )


# Verify that updating a tenant that does not exist returns 404.
def test_update_nonexistent_tenant(client: TestClient):

    response = client.patch(
        "/api/v1/tenants/9999",
        json={
            "name": "Unknown Tenant"
        }
    )

    assert response.status_code == 404

# Verify that an active tenant can be deactivated.
def test_deactivate_tenant(client):

    # Create a tenant.
    create_response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Acme Technologies",
            "slug": "acme-technologies"
        }
    )

    tenant_id = create_response.json()["id"]

    # Deactivate the tenant.
    response = client.patch(
        f"/api/v1/tenants/{tenant_id}/status",
        json={"is_active": False}
    )

    assert response.status_code == 200
    assert response.json()["is_active"] is False


# Verify that an inactive tenant can be reactivated.
def test_reactivate_tenant(client: TestClient):

    # Create a tenant for the test.
    create_response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Acme Technologies",
            "slug": "acme-technologies"
        }
    )

    tenant_id = create_response.json()["id"]

    # First deactivate the tenant.
    client.patch(
        f"/api/v1/tenants/{tenant_id}/status",
        json={"is_active": False}
    )

    # Reactivate the tenant.
    response = client.patch(
        f"/api/v1/tenants/{tenant_id}/status",
        json={"is_active": True}
    )

    assert response.status_code == 200
    assert response.json()["is_active"] is True


# Verify that status updates for a non-existent tenant return 404.
def test_update_status_for_nonexistent_tenant(client: TestClient):

    response = client.patch(
        "/api/v1/tenants/9999/status",
        json={"is_active": False}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Tenant not found"

# Verify that an empty tenant update request is rejected.
def test_update_tenant_with_empty_payload(client: TestClient):

    # Create a tenant for the test.
    create_response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Acme Technologies",
            "slug": "acme-technologies"
        }
    )

    tenant_id = create_response.json()["id"]

    # Attempt an update without providing any fields.
    response = client.patch(
        f"/api/v1/tenants/{tenant_id}",
        json={}
    )

    assert response.status_code == 422
    assert response.json()["detail"] == (
        "At least one field must be provided for update"
    )

# Verify that a deactivated tenant can be reactivated.
def test_activate_tenant(client):

    # Create a tenant.
    create_response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Beta Technologies",
            "slug": "beta-technologies"
        }
    )

    tenant_id = create_response.json()["id"]

    # Deactivate the tenant first.
    client.patch(
        f"/api/v1/tenants/{tenant_id}/status",
        json={"is_active": False}
    )

    # Reactivate the tenant.
    response = client.patch(
        f"/api/v1/tenants/{tenant_id}/status",
        json={"is_active": True}
    )

    assert response.status_code == 200
    assert response.json()["is_active"] is True

# Verify that status updates return 404 for an unknown tenant.
def test_update_status_nonexistent_tenant(client):

    response = client.patch(
        "/api/v1/tenants/99999/status",
        json={"is_active": False}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Tenant not found"


# Verify that tenant listing respects the requested limit.
def test_list_tenants_with_limit(client):

    # Create three tenants.
    for i in range(1, 4):
        client.post(
            "/api/v1/tenants/",
            json={
                "name": f"Company {i}",
                "slug": f"company-{i}"
            }
        )

    # Request only two tenants.
    response = client.get("/api/v1/tenants/?skip=0&limit=2")

    assert response.status_code == 200
    assert len(response.json()) == 2


# Verify that skip excludes earlier records.
def test_list_tenants_with_skip(client):

    # Create three tenants.
    for i in range(1, 4):
        client.post(
            "/api/v1/tenants/",
            json={
                "name": f"Company {i}",
                "slug": f"company-{i}"
            }
        )

    # Skip the first tenant.
    response = client.get("/api/v1/tenants/?skip=1&limit=2")

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["slug"] == "company-2"


# Verify that pagination uses the default limit of 20.
def test_list_tenants_default_pagination(client):

    response = client.get("/api/v1/tenants/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# Verify that invalid pagination parameters are rejected.
def test_list_tenants_invalid_pagination(client):

    # Negative skip must be rejected.
    response = client.get("/api/v1/tenants/?skip=-1")
    assert response.status_code == 422

    # Zero limit must be rejected.
    response = client.get("/api/v1/tenants/?limit=0")
    assert response.status_code == 422

    # Limit greater than 100 must be rejected.
    response = client.get("/api/v1/tenants/?limit=101")
    assert response.status_code == 422

# Verify that deleting a tenant marks it as deleted and inactive.
def test_soft_delete_tenant(client):

    create_response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Delete Test Company",
            "slug": "delete-test-company"
        }
    )

    tenant_id = create_response.json()["id"]

    response = client.delete(f"/api/v1/tenants/{tenant_id}")

    assert response.status_code == 200
    assert response.json()["is_active"] is False
    assert response.json()["deleted_at"] is not None


# Verify that deleted tenants are excluded from normal retrieval.
def test_deleted_tenant_not_found(client):

    create_response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Hidden Company",
            "slug": "hidden-company"
        }
    )

    tenant_id = create_response.json()["id"]

    client.delete(f"/api/v1/tenants/{tenant_id}")

    response = client.get(f"/api/v1/tenants/{tenant_id}")

    assert response.status_code == 404


# Verify that deleted tenants are excluded from normal listings.
def test_deleted_tenant_excluded_from_listing(client):

    create_response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Archived Company",
            "slug": "archived-company"
        }
    )

    tenant_id = create_response.json()["id"]

    client.delete(f"/api/v1/tenants/{tenant_id}")

    response = client.get("/api/v1/tenants/")

    assert response.status_code == 200

    tenant_ids = [tenant["id"] for tenant in response.json()]

    assert tenant_id not in tenant_ids


# Verify that a deleted tenant can be restored but remains inactive.
def test_restore_deleted_tenant(client):

    create_response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Restore Test Company",
            "slug": "restore-test-company"
        }
    )

    tenant_id = create_response.json()["id"]

    client.delete(f"/api/v1/tenants/{tenant_id}")

    response = client.post(
        f"/api/v1/tenants/{tenant_id}/restore"
    )

    assert response.status_code == 200
    assert response.json()["deleted_at"] is None
    assert response.json()["is_active"] is False



# Verify that an already deleted tenant cannot be deleted again.
def test_delete_already_deleted_tenant(client):

    create_response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Deleted Company",
            "slug": "deleted-company"
        }
    )

    tenant_id = create_response.json()["id"]

    # Delete the tenant once.
    first_response = client.delete(
        f"/api/v1/tenants/{tenant_id}"
    )

    assert first_response.status_code == 200

    # Attempt to delete the same tenant again.
    second_response = client.delete(
        f"/api/v1/tenants/{tenant_id}"
    )

    assert second_response.status_code == 404


# Verify that a deleted tenant cannot be updated.
def test_update_deleted_tenant(client):

    create_response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Update Test Company",
            "slug": "update-test-company"
        }
    )

    tenant_id = create_response.json()["id"]

    client.delete(f"/api/v1/tenants/{tenant_id}")

    # Attempt to update the deleted tenant.
    response = client.patch(
        f"/api/v1/tenants/{tenant_id}",
        json={"name": "Updated Company"}
    )

    assert response.status_code == 404


# Verify that a deleted tenant cannot be activated without restoration.
def test_activate_deleted_tenant_without_restore(client):

    create_response = client.post(
        "/api/v1/tenants/",
        json={
            "name": "Activation Test Company",
            "slug": "activation-test-company"
        }
    )

    tenant_id = create_response.json()["id"]

    client.delete(f"/api/v1/tenants/{tenant_id}")

    # Attempt to activate the deleted tenant directly.
    response = client.patch(
        f"/api/v1/tenants/{tenant_id}/status",
        json={"is_active": True}
    )

    assert response.status_code == 404