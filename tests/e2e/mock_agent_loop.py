import asyncio
import os
import sys
from masatools.skills.common.board import check_board, update_status, post_response
from masatools.skills.common.storage import sync_from_s3, sync_to_s3

async def mock_autonomous_loop():
    print(f"Starting Mock Autonomous Loop for agent: {os.getenv('AGENT_ID')}")
    
    # T1: 監視 (check_board)
    print("Step 1: Checking for tasks...")
    # タイムアウトを短く設定してテストを回しやすくする
    result = await check_board(wait_seconds=5)
    print(result)
    
    if "Task found" in result:
        # thread_id を抽出 (簡易的)
        thread_id = result.split("Thread: ")[1].split(")")[0]
        
        # T1: PROCESSING 遷移 (update_status)
        print(f"Step 2: Updating status to PROCESSING for thread {thread_id}")
        await update_status(progress=10, state="PROCESSING", message="Starting task execution", thread_id=thread_id)
        
        # T2: 同期 (sync_from_s3)
        print("Step 3: Syncing from S3...")
        try:
            sync_result = sync_from_s3(thread_id, "input/")
            print(sync_result)
        except Exception as e:
            print(f"S3 Sync failed: {e}")
            await post_response(status="ERROR", message=f"S3 Sync failed: {str(e)}", thread_id=thread_id)
            return

        # T3: 計算 (Simulation) - ここでは擬似的に待機
        print("Step 4: Executing simulation (mock)...")
        await asyncio.sleep(2)
        await update_status(progress=80, state="PROCESSING", message="Simulation complete", thread_id=thread_id)
        
        # 擬似的な成果物ファイル作成
        work_dir = os.path.join(os.getenv('WORK_DIR', '/work'), os.getenv('AGENT_ID'), thread_id)
        os.makedirs(work_dir, exist_ok=True)
        local_file = os.path.join(work_dir, "result.txt")
        with open(local_file, "w") as f:
            f.write("Mock simulation result")
            
        # T3: 報告 (sync_to_s3 & post_response)
        print("Step 5: Syncing to S3 and posting final response...")
        sync_to_s3(thread_id, local_file)
        await post_response(status="SUCCESS", message="Mock task completed successfully", thread_id=thread_id)
        print("Done.")
    else:
        print("No tasks to process.")

if __name__ == "__main__":
    asyncio.run(mock_autonomous_loop())
