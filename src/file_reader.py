def read_file(file_name):
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "Error: File not found"
    except Exception as e:
        return f"error: {str(e)}"
