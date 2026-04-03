import psutil
import platform
import wmi
from datetime import datetime

class SystemInfo:
    def __init__(self):
        self.battery = psutil.sensors_battery()
        
    def get_cpu(self):
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        cpu_freq = psutil.cpu_freq()
        return {
            'usage': f"{cpu_percent}%",
            'cores': cpu_count,
            'frequency': f"{cpu_freq.current:.0f} MHz" if cpu_freq else "N/A"
        }
    
    def get_memory(self):
        mem = psutil.virtual_memory()
        return {
            'total': self.format_bytes(mem.total),
            'available': self.format_bytes(mem.available),
            'used': self.format_bytes(mem.used),
            'percent': f"{mem.percent}%"
        }
    
    def get_disk(self):
        disks = []
        for partition in psutil.disk_partitions():
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                disks.append({
                    'device': partition.device,
                    'mountpoint': partition.mountpoint,
                    'total': self.format_bytes(usage.total),
                    'used': self.format_bytes(usage.used),
                    'free': self.format_bytes(usage.free),
                    'percent': f"{usage.percent}%"
                })
            except:
                pass
        return disks
    
    def get_battery(self):
        if self.battery:
            return {
                'percent': f"{self.battery.percent}%",
                'charging': self.battery.power_plugged,
                'time_left': self.battery.secsleft if self.battery.secsleft != psutil.POWER_TIME_UNLIMITED else "Ilimitado"
            }
        return {'error': 'No battery detected'}
    
    def get_network(self):
        net_io = psutil.net_io_counters()
        return {
            'bytes_sent': self.format_bytes(net_io.bytes_sent),
            'bytes_recv': self.format_bytes(net_io.bytes_recv),
            'packets_sent': net_io.packets_sent,
            'packets_recv': net_io.packets_recv
        }
    
    def get_system(self):
        uname = platform.uname()
        return {
            'system': uname.system,
            'release': uname.release,
            'version': uname.version,
            'machine': uname.machine,
            'processor': uname.processor
        }
    
    def get_uptime(self):
        boot_time = datetime.fromtimestamp(psutil.boot_time())
        uptime = datetime.now() - boot_time
        days = uptime.days
        hours, remainder = divmod(uptime.seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        return f"{days}d {hours}h {minutes}m"
    
    def get_processes(self):
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                processes.append({
                    'pid': proc.info['pid'],
                    'name': proc.info['name'],
                    'cpu': f"{proc.info['cpu_percent'] or 0:.1f}%",
                    'memory': f"{proc.info['memory_percent'] or 0:.1f}%"
                })
            except:
                pass
        return sorted(processes, key=lambda x: x['cpu'], reverse=True)[:10]
    
    def format_bytes(self, bytes_value):
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if bytes_value < 1024.0:
                return f"{bytes_value:.1f} {unit}"
            bytes_value /= 1024.0
        return f"{bytes_value:.1f} PB"
    
    def get_all_info(self):
        info = {
            'system': self.get_system(),
            'cpu': self.get_cpu(),
            'memory': self.get_memory(),
            'disks': self.get_disk(),
            'network': self.get_network(),
            'uptime': self.get_uptime()
        }
        battery_info = self.get_battery()
        if 'error' not in battery_info:
            info['battery'] = battery_info
        
        return info
    
    def format_all_info(self):
        info = self.get_all_info()
        sys = info['system']
        cpu = info['cpu']
        mem = info['memory']
        net = info['network']
        
        output = f"""
═══════════════════════════════════════
          JARVIS - System Info
═══════════════════════════════════════
SISTEMA: {sys['system']} {sys['release']}
MÁQUINA: {sys['machine']}

CPU:
  • Uso: {cpu['usage']}
  • Núcleos: {cpu['cores']}
  • Frecuencia: {cpu['frequency']}

MEMORIA:
  • Total: {mem['total']}
  • Disponible: {mem['available']}
  • Usada: {mem['used']} ({mem['percent']})

RED:
  • Enviados: {net['bytes_sent']}
  • Recibidos: {net['bytes_recv']}

TIEMPO ACTIVO: {info['uptime']}
═══════════════════════════════════════"""
        
        return output

system_info = SystemInfo()
