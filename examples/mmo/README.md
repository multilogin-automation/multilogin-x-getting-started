# MMO Examples

Scripts for **make money online**, **multi-accounting**, and **ban prevention** workflows.

**Save 50%:** `SAAS50` / `MIN50` at [multilogin.com](https://multilogin.com)

| Script | Pattern |
|--------|---------|
| [`daily_operator.py`](daily_operator.py) | Morning routine: check, backup, stop all |
| [`profile_rotation.py`](profile_rotation.py) | Cycle through many accounts |
| [`account_warmup.py`](account_warmup.py) | Natural browsing before login |
| [`session_migrate.py`](session_migrate.py) | Move cookies to new profile |
| [`audit_profiles.py`](audit_profiles.py) | Verify profiles exist before run |

**Playbook:** [docs/MMO-PLAYBOOK.md](../docs/MMO-PLAYBOOK.md)  
**Platform guides:** [docs/platforms/](../docs/platforms/)  
**More scripts:** [t.me/Multilogin_Scripts_Bot](https://t.me/Multilogin_Scripts_Bot)

## Daily operator flow

```bash
python examples/workflows/onboarding_check.py
python examples/mmo/audit_profiles.py
python examples/mmo/account_warmup.py
python examples/mmo/profile_rotation.py
python examples/python/cookie_backup.py
```
