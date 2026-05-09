#!/bin/bash
# 魔塔游戏启动脚本
# 支持 macOS 和 Linux，Windows 请使用 start.bat

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 打印带颜色的信息
print_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

print_info "魔塔游戏启动脚本"
print_info "=================="

# 检测操作系统
OS="unknown"
if [[ "$OSTYPE" == "darwin"* ]]; then
    OS="macos"
    print_info "检测到操作系统: macOS"
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    OS="linux"
    print_info "检测到操作系统: Linux"
elif [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "cygwin" ]]; then
    print_error "Windows 系统请使用 start.bat 启动"
    exit 1
else
    print_warning "未知操作系统，尝试继续..."
fi

# 检查 Python 版本是否满足要求 (>= 3.8)
check_python_version() {
    local cmd="$1"
    local version
    version=$($cmd --version 2>&1 | awk '{print $2}')
    local major=$(echo "$version" | cut -d. -f1)
    local minor=$(echo "$version" | cut -d. -f2)
    
    if [ "$major" -gt 3 ] || ([ "$major" -eq 3 ] && [ "$minor" -ge 8 ]); then
        return 0
    fi
    return 1
}

# 检查 Python 是否安装并满足版本要求
check_python() {
    PYTHON_CMD=""
    
    # 优先检查 python
    if command -v python &> /dev/null; then
        if check_python_version "python"; then
            PYTHON_CMD="python"
            return 0
        fi
    fi
    
    # 检查 python3
    if command -v python3 &> /dev/null; then
        if check_python_version "python3"; then
            PYTHON_CMD="python3"
            return 0
        fi
    fi
    
    # 检查其他可能的Python命令
    for cmd in python3.12 python3.11 python3.10 python3.9 python3.8; do
        if command -v "$cmd" &> /dev/null; then
            if check_python_version "$cmd"; then
                PYTHON_CMD="$cmd"
                return 0
            fi
        fi
    done
    
    return 1
}

# 安装 Python (macOS)
install_python_macos() {
    print_info "尝试安装 Python..."
    
    if command -v brew &> /dev/null; then
        print_info "使用 Homebrew 安装 Python..."
        brew install python
    else
        print_info "安装 Homebrew..."
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
        brew install python
    fi
}

# 安装 Python (Linux)
install_python_linux() {
    print_info "尝试安装 Python..."
    
    if command -v apt-get &> /dev/null; then
        print_info "使用 apt 安装 Python..."
        sudo apt-get update
        sudo apt-get install -y python3 python3-pip python3-tk
    elif command -v yum &> /dev/null; then
        print_info "使用 yum 安装 Python..."
        sudo yum install -y python3 python3-pip python3-tkinter
    elif command -v dnf &> /dev/null; then
        print_info "使用 dnf 安装 Python..."
        sudo dnf install -y python3 python3-pip python3-tkinter
    elif command -v pacman &> /dev/null; then
        print_info "使用 pacman 安装 Python..."
        sudo pacman -S --noconfirm python python-pip tk
    else
        print_error "无法自动安装 Python，请手动安装"
        exit 1
    fi
}

# 检查并安装 Python
if ! check_python; then
    print_warning "未检测到满足要求的 Python (需要 >= 3.8)"
    
    if [ "$OS" == "macos" ]; then
        install_python_macos
    elif [ "$OS" == "linux" ]; then
        install_python_linux
    fi
    
    # 再次检查
    if ! check_python; then
        print_error "Python 安装失败，请手动安装 Python 3.8 或更高版本"
        exit 1
    fi
fi

print_success "Python 已安装: $PYTHON_CMD"

# 显示 Python 版本
PYTHON_VERSION=$($PYTHON_CMD --version 2>&1 | awk '{print $2}')
print_info "Python 版本: $PYTHON_VERSION"

# 检查 Tkinter
print_info "检查 Tkinter..."
if ! $PYTHON_CMD -c "import tkinter" 2>/dev/null; then
    print_warning "未检测到 Tkinter"
    
    if [ "$OS" == "macos" ]; then
        print_info "尝试安装 Tkinter..."
        brew install python-tk
    elif [ "$OS" == "linux" ]; then
        print_info "尝试安装 Tkinter..."
        if command -v apt-get &> /dev/null; then
            sudo apt-get install -y python3-tk
        elif command -v yum &> /dev/null; then
            sudo yum install -y python3-tkinter
        elif command -v dnf &> /dev/null; then
            sudo dnf install -y python3-tkinter
        elif command -v pacman &> /dev/null; then
            sudo pacman -S --noconfirm tk
        fi
    fi
    
    # 再次检查
    if ! $PYTHON_CMD -c "import tkinter" 2>/dev/null; then
        print_error "Tkinter 安装失败，请手动安装"
        exit 1
    fi
fi

print_success "Tkinter 已安装"

# 检查并安装依赖
print_info "检查依赖..."
if [ -f "Backend/requirements.txt" ]; then
    pip_cmd=""
    if command -v pip3 &> /dev/null; then
        pip_cmd="pip3"
    elif command -v pip &> /dev/null; then
        pip_cmd="pip"
    else
        print_warning "未检测到 pip，跳过依赖安装"
    fi
    
    if [ -n "$pip_cmd" ]; then
        print_info "安装依赖..."
        $pip_cmd install -r Backend/requirements.txt
        print_success "依赖安装完成"
    fi
else
    print_warning "未找到 requirements.txt，跳过依赖安装"
fi

# 启动游戏
print_info "启动魔塔游戏..."
print_info "=================="
echo ""

# 设置环境变量解决macOS版本兼容性问题
export TK_SILENCE_DEPRECATION=1

# 尝试启动游戏
$PYTHON_CMD Frontend/main.py

# 检查退出状态
if [ $? -ne 0 ]; then
    print_error "游戏启动失败"
    print_info "可能的解决方案："
    print_info "1. 升级macOS到最新版本"
    print_info "2. 尝试使用其他Python版本"
    print_info "3. 检查系统日志获取详细信息"
fi

print_info "游戏已退出"
