import pandas as pd

def parse_salary_excel(filepath):
    df = pd.read_excel(filepath, engine='openpyxl')
    expected_columns = ['Mã nhân viên', 'Họ tên', 'Tháng', 'Năm', 'Lương cơ bản', 'Phụ cấp', 'Khấu trừ', 'Lương thực nhận']
    for col in expected_columns:
        if col not in df.columns:
            raise ValueError(f"File Excel thiếu cột bắt buộc: {col}")

    records = []
    for idx, row in df.iterrows():
        records.append({
            'username': str(row['Mã nhân viên']).strip(),
            'full_name': str(row['Họ tên']).strip(),
            'month': int(row['Tháng']),
            'year': int(row['Năm']),
            'basic_salary': float(row['Lương cơ bản']),
            'allowance': float(row['Phụ cấp']),
            'deduction': float(row['Khấu trừ']),
            'net_salary': float(row['Lương thực nhận'])
        })
    return records