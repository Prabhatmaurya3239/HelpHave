from django.core.management.base import BaseCommand
import subprocess
import signal
import sys
import time
import os

class Command(BaseCommand):
    help = 'Start both Tailwind and Django development servers'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('🚀 Starting Community Help Board...'))
        
        processes = []
        
        def signal_handler(sig, frame):
            self.stdout.write('\n🛑 Shutting down servers...')
            for p in processes:
                try:
                    p.terminate()
                except:
                    pass
            sys.exit(0)
        
        signal.signal(signal.SIGINT, signal_handler)
        
        try:
            # Start Tailwind
            self.stdout.write('🎨 Starting Tailwind CSS...')
            tailwind_process = subprocess.Popen([
                sys.executable, 'manage.py', 'tailwind', 'start'
            ])
            processes.append(tailwind_process)
            
            # Wait for Tailwind to start
            time.sleep(2)
            
            # Start Django server
            self.stdout.write('🌐 Starting Django server...')
            django_process = subprocess.Popen([
                sys.executable, 'manage.py', 'runserver'
            ])
            processes.append(django_process)
            
            self.stdout.write('')
            self.stdout.write(self.style.SUCCESS('✅ Application is running!'))
            self.stdout.write('🌐 Open http://127.0.0.1:8000 in your browser')
            self.stdout.write('📝 Admin panel: http://127.0.0.1:8000/admin')
            self.stdout.write('')
            self.stdout.write('Press Ctrl+C to stop all servers')
            
            # Wait for processes
            for p in processes:
                p.wait()
                
        except KeyboardInterrupt:
            signal_handler(None, None)
