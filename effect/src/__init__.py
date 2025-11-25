current_path = os.path.dirname(os.path.abspath(__file__))
logs_path = current_path[:current_path.index('training_test_engineer')]
LOG = logging.getLogger('')
LOG.setLevel(logging.DEBUG)
FILE_PATH_LOGS = logs_path + 'training_test_engineer\\logs\\logging_{}.log'.format(time.strftime('%Y%m%d_%H%M%S'))
fh = logging.FileHandler(FILE_PATH_LOGS)
sh = logging.StreamHandler(sys.stdout)
FORMAT_ = '[%(asctime)s] %(levelname)s [%(filename)s.%(funcName)s:%(lineno)d] %(message)s'
formatter = logging.Formatter(FORMAT_, datefmt='%a, %d %b %Y %H:%M:%S')
fh.setFormatter(formatter)
FORMAT = '%(log_color)s [%(asctime)s] %(levelname)s [%(filename)s.%(funcName)s:%(lineno)d] %(message)s'
sh.setFormatter(colorlog.ColoredFormatter(FORMAT, datefmt='%a, %d %b %Y %H:%M:%S'))
LOG.addHandler(fh)
LOG.addHandler(sh)