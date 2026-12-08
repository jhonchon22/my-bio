import airdrop_tracker as at

def test_add_and_stats():
    tasks = []
    at.add_task(tasks, "Rialo", "Rialo Testnet", "Claim bonus", "20 RP")
    at.add_task(tasks, "Giwa", "Giwa Testnet", "Claim VerifiedToken")
    assert [t["id"] for t in tasks] == [1, 2]
    result = at.stats(tasks)
    assert result["total"] == 2 and result["todo"] == 2

def test_set_status():
    tasks = []
    at.add_task(tasks, "Rialo", "Rialo Testnet", "Claim bonus")
    at.set_status(tasks, 1, "done")
    assert tasks[0]["status"] == "done"

if __name__ == "__main__":
    test_add_and_stats()
    test_set_status()
    print("all tests passed")
