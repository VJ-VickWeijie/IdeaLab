# ENG-06｜虚拟环境与依赖

状态：Draft（独立审查、修订与复验已完成，待项目所有者验收）。适用于常见 CPython 3.x；具体命令按系统选择。示例未在目标项目环境执行。

## 学习目标与前置知识

前置：ENG-01～05 的 Python 基础、模块、异常和类型概念。读完应能创建隔离环境，安装并确认依赖，理解 requirements 文件与项目元数据的不同用途，并说明环境复现的边界。

本文聚焦 venv 与 pip 基础，不全面介绍 pyproject.toml、构建后端、uv/Poetry/Conda、容器或企业制品库。项目已有管理工具时，应沿用仓库约定。

## 1. 环境与依赖是什么

Python 运行环境涉及解释器版本、标准库、第三方发行包、操作系统、CPU 架构、环境变量和系统动态库。第三方发行包通常由 pip 安装，但安装名与代码导入名可能不同。

直接依赖由项目代码使用；传递依赖由直接依赖带入。解析器需要找到兼容的版本集合。Python 版本、操作系统、平台架构或本地编译条件不同，安装结果也可能不同。

项目依赖若装进全局 Python，多个项目可能争用不同版本；某些操作系统还由包管理器维护系统 Python。为项目建立独立环境可减少这类冲突。

## 2. 创建和使用虚拟环境

标准库 venv 创建一个项目级环境目录，隔离该项目的 Python 包安装位置。它不是虚拟机、容器或安全沙箱；不会隔离系统库、网络、文件权限或密钥。

项目根目录通常用 .venv 保存本地环境。创建命令：

```bash
# Windows
py -m venv .venv

# macOS / Linux
python3 -m venv .venv
```

环境使用创建它的 Python 解释器版本。若 py 或 python3 命令不可用，应先确认已安装目标版本，并使用该系统提供的启动器或解释器路径。

激活环境会调整当前 shell 的 PATH，让 python 与 pip 指向环境目录：

```bash
# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# Windows cmd.exe
.venv\Scripts\activate.bat

# macOS / Linux
source .venv/bin/activate
```

可以用 deactivate 退出，或关闭终端。激活不是必需条件：自动化流程可直接调用虚拟环境内的解释器，减少对 shell 状态的依赖。

验证解释器和 pip 路径：

```bash
python -c "import sys; print(sys.executable)"
python -m pip --version
```

输出路径应指向项目 .venv。IDE 也要选择同一个解释器；只看终端提示符前的环境名称不足以确认路径正确。

## 3. 安装与调用 pip

使用 python -m pip 比单独运行 pip 更明确，因为它会调用当前 python 对应的 pip，降低包装到另一个解释器环境的风险。

```bash
python -m pip install requests
python -m pip show requests
python -m pip list
```

安装前确认 python -m pip --version 输出路径属于目标环境。Windows 启动器也支持 py -m pip，但要确认选择的版本与创建环境时一致。

发行包名不一定等于 import 名。遇到 ModuleNotFoundError 时，检查当前解释器、安装环境、包的官方导入名和版本；不要盲目重复安装近似名称的包。权限错误也不应直接用 sudo 安装全局包，应先确认 venv、包源和公司 IT 策略。

## 4. 依赖声明与快照

### requirements 文件

requirements.txt 可用于通过 pip install -r requirements.txt 批量安装，也常用于保存一组明确版本。它不是 pip 自动发现项目依赖的文件。现代项目常在 pyproject.toml 等项目元数据中声明构建和运行依赖。

```text
# 示例版本截至 2026-12-03 用于说明格式；目标项目须按组织批准版本和最新安全公告选择
requests==2.34.2
pydantic>=2.7,<3
```

固定版本有助于复现已知包集合，但不能保证所有操作系统完全一致，也不代表依赖已通过安全或兼容性审核。范围约束则给解析器留下更新空间，仍须在目标环境验证。

### pip freeze

python -m pip freeze 输出当前环境已安装的包及版本，可作为环境快照的起点。以下文件名只是快照示例，不是解析器生成的 lockfile；实际依赖须按组织批准版本和安全公告核对：

```bash
python -m pip freeze
python -m pip freeze > requirements-snapshot.txt
python -m pip install -r requirements-snapshot.txt
```

快照可能包含开发工具、传递依赖及手动安装但项目不用的包。它不是安全审计，也不包括 Python 版本、操作系统依赖、私有包源凭据或完整构建说明。不要不经审阅就把 freeze 输出当成精简直接依赖清单。

### 项目元数据与锁文件

pyproject.toml 常用于项目元数据、构建配置和依赖声明；锁文件通常固定解析后的依赖集合，具体格式由项目工具或标准决定。它们与任意 requirements 文件用途不同。不要在已有项目中无理由叠加另一套依赖管理工具。

## 5. 重建与检查

新成员应按项目说明，在干净环境建立 venv 并安装声明的依赖。pip check 可检查已安装包之间声明的依赖冲突：

```bash
python -m pip check
```

该命令不检查业务逻辑、漏洞状态、应用运行路径或所有操作系统兼容性。升级重要依赖时，应查看迁移说明，在隔离分支或测试环境验证，再更新依赖声明和锁定结果。不要在生产机器试探性升级。

安装失败时依次核对：
1. 实际 python 与 pip 路径。
2. Python 版本、操作系统、CPU 架构和 wheel 支持。
3. 网络、代理、批准的包源与证书。
4. 版本约束是否冲突。
5. 错误发生在下载、构建、安装还是导入阶段。
6. 是否需要系统库或编译工具。

不要通过关闭 TLS 校验、使用陌生镜像或执行来源不明的安装脚本绕过企业控制。

## 6. Git 与环境文件

虚拟环境通常包含机器相关路径且体积较大，不应提交到 Git。把 .venv 和缓存目录加入 .gitignore：

```gitignore
.venv/
__pycache__/
*.py[cod]
```

应提交依赖声明、团队要求的锁文件、安装说明和 Python 版本要求；不要提交虚拟环境目录、访问令牌、私有源密码、用户目录路径或机器特有配置。

项目 README 应说明支持的 Python 版本、环境创建方式、安装命令、如何运行静态检查和验证、需要由开发者本机设置的变量。不要把密钥写入示例文件。

## 7. 企业场景：本地采购助手

团队为模拟 SAP 数据接口开发采购助手。开发者应在项目 .venv 安装项目声明的 FastAPI、Pydantic 等依赖，而不是改动全局 Python。IDE 选择同一个虚拟环境；依赖变更需要审查并遵照项目验证流程。

生产构建应由受控包源、固定依赖和可审计流水线生成，不能把个人电脑环境直接当部署来源。新增依赖前，应确认功能必要性、许可证、维护状态、安全审核和替代方案。私有包和公司代码不得上传公共仓库。

## 8. 常见问题

| 现象 | 常见原因 | 处理 |
|---|---|---|
| 安装成功但 import 失败 | pip 和应用使用不同解释器，或安装名与导入名不同 | 检查 sys.executable、pip 路径与官方导入名 |
| 全局环境出现项目依赖 | 未激活环境或命令指向系统 Python | 核对路径后在 venv 安装 |
| 同事安装出不同版本 | 只写宽泛范围或 Python 版本不一致 | 沿用团队锁定方案并从干净环境重建 |
| freeze 清单很长 | 把整环境快照当作直接依赖 | 审查项目真正使用的依赖 |
| PowerShell 不允许激活脚本 | 执行策略或组织策略限制 | 遵循 IT 政策，或直接调用 venv 内 python.exe |
| 编译包安装失败 | 无匹配 wheel、版本或系统依赖不符 | 核对平台支持和受控构建要求 |
| pip check 通过但程序失败 | 依赖兼容不等于业务正确 | 运行项目自己的验证流程 |

## 9. 实操练习

为一个空项目设计开发环境：
1. 分别写出 Windows 与 macOS/Linux 创建 venv 的命令。
2. 写出验证解释器和 pip 路径的命令。
3. 区分精简直接依赖清单与完整环境快照。
4. 列出应提交和应加入 .gitignore 的文件。
5. 对“依赖安装成功却无法导入”给出三项排查。
6. 说明为什么 requirements 文件和锁文件不等于完整构建环境或安全审核。

## 10. 参考答案

Windows 可使用 py -m venv .venv；POSIX 系统通常使用 python3 -m venv .venv。按组织策略激活相应脚本，或直接使用环境内解释器。用 python -c "import sys; print(sys.executable)" 与 python -m pip --version 确认路径。

直接依赖文件应列项目实际使用且经批准的包及版本规则；python -m pip freeze 可记录当前环境快照，但应审阅其中的传递依赖和开发工具。Git 中提交元数据、必要锁文件和安装说明，忽略 .venv 并避免提交密钥。导入失败时检查当前解释器、pip 安装位置、包名与导入名、版本和平台兼容性。

## 11. 验收标准

学习者能够：
1. 说明创建、激活和路径验证 venv 的操作。
2. 使用 python -m pip 定位到当前解释器。
3. 区分直接依赖、传递依赖、requirements 文件、项目元数据和锁定结果。
4. 说明 pip freeze 与 pip check 的能力边界。
5. 规划应提交和忽略的环境文件。
6. 按解释器、包源、平台、版本约束和导入名排查安装问题。
7. 明确示例命令未在目标项目环境执行。

## 12. 面试问题

**问：为什么项目要单独使用 venv？**  
答：隔离项目的 Python 包，避免不同项目的版本冲突；但 venv 不是容器或安全沙箱，不隔离系统依赖和权限。

**问：requirements.txt 与 pyproject.toml 一样吗？**  
答：不一样。requirements 文件常用于 pip 安装一组需求或快照；pyproject.toml 常承载项目元数据、构建配置与依赖声明。具体用途还要看项目工具。

**问：pip freeze 能保证部署可复现吗？**  
答：它记录当前环境已安装包的版本，可帮助重建包集合；不覆盖解释器、操作系统、系统库、包源、构建过程或安全状态，仍需干净环境验证。

## 13. 参考资料

- Python 官方教程：虚拟环境与包：https://docs.python.org/3/tutorial/venv.html
- Python 标准库 venv：https://docs.python.org/3/library/venv.html
- Python Packaging User Guide：pip 与 venv：https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/
- pip User Guide：Requirements 文件与 freeze：https://pip.pypa.io/en/stable/user_guide/

参考资料用于确认 venv、pip 和 requirements 的用途；具体命令及可复现程度依 Python 版本、操作系统、包源与项目工具而异。
