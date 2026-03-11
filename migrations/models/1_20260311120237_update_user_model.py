from tortoise import BaseDBAsyncClient


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "users" ADD "last_name" VARCHAR(100);
        ALTER TABLE "users" ADD "location" VARCHAR(255);
        ALTER TABLE "users" ADD "avatar_url" VARCHAR(255);
        ALTER TABLE "users" ADD "first_name" VARCHAR(100);
        ALTER TABLE "users" ADD "bio" TEXT;
        ALTER TABLE "users" ADD "website_url" VARCHAR(255);"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "users" DROP COLUMN "last_name";
        ALTER TABLE "users" DROP COLUMN "location";
        ALTER TABLE "users" DROP COLUMN "avatar_url";
        ALTER TABLE "users" DROP COLUMN "first_name";
        ALTER TABLE "users" DROP COLUMN "bio";
        ALTER TABLE "users" DROP COLUMN "website_url";"""
