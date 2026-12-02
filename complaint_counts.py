tickets = [
    {"id": "T001", "channel": "email", "product": "investment_app", "issue": "withdrawal_delay", "created_at": "2026-11-18T08:14:22Z", "priority": "high"},
    {"id": "T002", "channel": "phone", "product": "client_portal", "issue": "login_failure", "created_at": "2026-11-18T08:47:05Z", "priority": "urgent"},
    {"id": "T003", "channel": "email", "product": "investment_app", "issue": "withdrawal_delay", "created_at": "2026-11-18T09:12:49Z", "priority": "high"},
    {"id": "T004", "channel": "chat", "product": "client_portal", "issue": "two_fa_reset", "created_at": "2026-11-18T09:38:11Z", "priority": "urgent"},
    {"id": "T005", "channel": "phone", "product": "retirement_planner", "issue": "statement_mismatch", "created_at": "2026-11-18T10:05:33Z", "priority": "medium"},
    {"id": "T006", "channel": "email", "product": "tax_center", "issue": "transfer_pending", "created_at": "2026-11-18T10:29:54Z", "priority": "medium"},
    {"id": "T007", "channel": "social", "product": "investment_app", "issue": "login_failure", "created_at": "2026-11-18T11:04:17Z", "priority": "high"},
    {"id": "T008", "channel": "chat", "product": "retirement_planner", "issue": "withdrawal_delay", "created_at": "2026-11-18T11:42:09Z", "priority": "high"},
    {"id": "T009", "channel": "phone", "product": "tax_center", "issue": "two_fa_reset", "created_at": "2026-11-18T12:19:40Z", "priority": "urgent"},
    {"id": "T010", "channel": "email", "product": "client_portal", "issue": "statement_mismatch", "created_at": "2026-11-18T13:02:18Z", "priority": "low"},
    {"id": "T011", "channel": "chat", "product": "investment_app", "issue": "transfer_pending", "created_at": "2026-11-18T13:35:27Z", "priority": "medium"},
    {"id": "T012", "channel": "social", "product": "client_portal", "issue": "withdrawal_delay", "created_at": "2026-11-18T14:11:52Z", "priority": "high"},
    {"id": "T013", "channel": "phone", "product": "investment_app", "issue": "two_fa_reset", "created_at": "2026-11-18T14:50:06Z", "priority": "urgent"},
    {"id": "T014", "channel": "email", "product": "retirement_planner", "issue": "login_failure", "created_at": "2026-11-18T15:23:44Z", "priority": "medium"},
    {"id": "T015", "channel": "chat", "product": "tax_center", "issue": "statement_mismatch", "created_at": "2026-11-18T16:08:19Z", "priority": "low"},
    {"id": "T016", "channel": "social", "product": "retirement_planner", "issue": "transfer_pending", "created_at": "2026-11-18T16:47:31Z", "priority": "low"},
    {"id": "T017", "channel": "phone", "product": "client_portal", "issue": "withdrawal_delay", "created_at": "2026-11-18T17:19:03Z", "priority": "high"},
    {"id": "T018", "channel": "email", "product": "tax_center", "issue": "login_failure", "created_at": "2026-11-18T18:04:58Z", "priority": "medium"},
    {"id": "T019", "channel": "chat", "product": "client_portal", "issue": "transfer_pending", "created_at": "2026-11-19T08:09:12Z", "priority": "medium"},
    {"id": "T020", "channel": "social", "product": "tax_center", "issue": "two_fa_reset", "created_at": "2026-11-19T08:52:41Z", "priority": "urgent"},
    {"id": "T021", "channel": "email", "product": "investment_app", "issue": "statement_mismatch", "created_at": "2026-11-19T09:31:08Z", "priority": "low"},
    {"id": "T022", "channel": "phone", "product": "retirement_planner", "issue": "two_fa_reset", "created_at": "2026-11-19T10:15:29Z", "priority": "high"},
    {"id": "T023", "channel": "chat", "product": "investment_app", "issue": "login_failure", "created_at": "2026-11-19T11:03:55Z", "priority": "urgent"},
    {"id": "T024", "channel": "social", "product": "client_portal", "issue": "statement_mismatch", "created_at": "2026-11-19T11:48:16Z", "priority": "low"},
    {"id": "T025", "channel": "phone", "product": "tax_center", "issue": "withdrawal_delay", "created_at": "2026-11-19T12:26:37Z", "priority": "high"},
    {"id": "T026", "channel": "email", "product": "client_portal", "issue": "transfer_pending", "created_at": "2026-11-19T13:10:04Z", "priority": "medium"},
    {"id": "T027", "channel": "chat", "product": "retirement_planner", "issue": "login_failure", "created_at": "2026-11-19T13:54:21Z", "priority": "medium"},
    {"id": "T028", "channel": "social", "product": "investment_app", "issue": "transfer_pending", "created_at": "2026-11-19T14:37:48Z", "priority": "low"},
    {"id": "T029", "channel": "phone", "product": "client_portal", "issue": "two_fa_reset", "created_at": "2026-11-19T15:19:13Z", "priority": "urgent"},
    {"id": "T030", "channel": "email", "product": "retirement_planner", "issue": "statement_mismatch", "created_at": "2026-11-19T16:02:50Z", "priority": "low"},
]

def count_by_field(tickets, field):
    counts = {}
    
    for ticket in tickets:
        value = ticket[field]

        if value in counts:
            counts[value] += 1

        else:
            counts[value] = 1
     
    return counts



for field in ("channel", "product", "issue"):
    counts = count_by_field(tickets, field)
    print(field, counts)
    assert sum(counts.values()) == len(tickets)

