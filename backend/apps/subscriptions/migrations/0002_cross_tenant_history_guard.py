from django.db import migrations


CREATE_FUNCTION = """
CREATE OR REPLACE FUNCTION esix_validate_subscription_history_tenant()
RETURNS trigger AS $$
DECLARE
    subscription_business uuid;
BEGIN
    SELECT business_id INTO subscription_business
    FROM subscriptions_subscription
    WHERE id = NEW.subscription_id;
    IF subscription_business <> NEW.business_id THEN
        RAISE EXCEPTION 'subscription belongs to another business' USING ERRCODE = '23514';
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;
"""

CREATE_TRIGGER = """
CREATE TRIGGER subscription_history_tenant_guard
BEFORE INSERT OR UPDATE OF business_id, subscription_id ON subscriptions_subscriptionhistory
FOR EACH ROW EXECUTE FUNCTION esix_validate_subscription_history_tenant();
"""


class Migration(migrations.Migration):
    dependencies = [("subscriptions", "0001_initial")]

    operations = [
        migrations.RunSQL(
            CREATE_FUNCTION,
            reverse_sql="DROP FUNCTION IF EXISTS esix_validate_subscription_history_tenant() CASCADE;",
        ),
        migrations.RunSQL(
            CREATE_TRIGGER,
            reverse_sql=(
                "DROP TRIGGER IF EXISTS subscription_history_tenant_guard "
                "ON subscriptions_subscriptionhistory;"
            ),
        ),
    ]
