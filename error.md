1. Lỗi khi mà active virtual env trên powersheel
![alt text](Assets\images_for_error_md\image.png)

    - Cách fix: 
        - Mở PowerShell tại project rồi chạy lệnh này:
        
            Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned

            Nó hỏi xác nhận thì nhập: v
        - Sau đó thì chạy lại: .venv\Scripts\activate