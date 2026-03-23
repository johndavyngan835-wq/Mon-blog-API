from app import app

if __name__ == '__main__':
    PORT = 5000
    print()
    print('=' * 42)
    print('  Blog API Python démarrée !')
    print('=' * 42)
    print(f'  Interface web  : http://localhost:{PORT}')
    print(f'  API billets    : http://localhost:{PORT}/api/billets')
    print(f'  Swagger docs   : http://localhost:{PORT}/api/docs')
    print(f'  Health check   : http://localhost:{PORT}/api/health')
    print('=' * 42)
    print()
    app.run(host='0.0.0.0', port=PORT, debug=True)
