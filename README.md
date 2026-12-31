# 嘉豪终端 · Jiahao Terminal

随手敲几下键盘，屏幕上就会逐字出现一条运维命令。按回车，看输出一行行滚出来。适合拍视频、录屏，或者给桌面添一点科幻电影里的气氛。

**这是终端演示器。** 你敲的字不会传给 Shell，画面里的 SSH、Docker、数据库命令也不会执行。程序只调用本机的系统接口和固定的只读工具采集设备信息。

[下载最新版](https://github.com/crimson-gzx/jiahao-terminal/releases/latest) · [反馈问题](https://github.com/crimson-gzx/jiahao-terminal/issues) · [MIT 许可](LICENSE)

![嘉豪终端在 macOS 默认隐私模式下的画面，按实际 ANSI 输出重建](assets/preview.png)

> 想看到完整的三栏布局，把窗口拉到至少 156 列、33 行。画面按实际终端输出重建，字体与配色随终端而异。

## 开始使用

| 环境 | 运行方式 |
| --- | --- |
| Windows 10 / 11 x64 | 下载 Windows x64 包，完整解压，运行 `Jiahao.exe`。推荐使用 Windows Terminal。 |
| Mac，Apple 芯片 | 下载 macOS arm64 包，解压，在终端进入该目录，运行 `./Jiahao`。 |
| 已安装 Python 3.9+ 的 Windows 或 Mac，含 Intel Mac | 下载 Python 通用包，解压后运行下方命令。无需安装第三方 Python 库。 |

独立程序随包包含 Python 运行时，未做开发者证书签名或 Apple 公证。如果系统拦截，可直接检查源码后用 Python 运行。当前不支持 Linux。

### 从源码运行

在解压后的文件夹里打开终端。macOS 运行

```sh
python3 sysmon
```

Windows 运行

```powershell
py -3 .\sysmon
```

也可以在 Mac 上双击 `Jiahao.command`，在 Windows 上双击 `sysmon_win.bat`。这两个脚本需要已安装 Python 3。macOS 的 `launch.sh` 可另开 Terminal 窗口，首次使用可能请求控制 Terminal 和 Finder 的权限。

## 怎么玩

| 按键 | 效果 |
| --- | --- |
| 任意普通字符 | 逐步显示一条预设命令，输入中文也可以 |
| 退格 | 撤回一个显示字符 |
| 回车 | 补完命令，播放预设输出。播放期间忽略重复提交 |
| Ctrl+C 或快速连按两次 Esc | 退出并恢复终端 |

内置 50 组命令，随机打乱后逐条播放，一轮内不重复。停止打字后会间歇显示模拟日志。

## 哪些数据是真的？

- **本机采样**　硬件、系统版本、运行时长、CPU 总占用、内存和磁盘读数来自本机。内存是估算值，可能与任务管理器或活动监视器有差异。
- **画面特效**　网络波形、收发速率、延迟、逐核跳动条、安全状态、登录记录和命令输出是演示效果。请勿用来判断网络质量或系统安全。
- **默认隐私模式**　使用虚构的用户名、主机名和预设节点，不读取当前 TCP 连接。硬件型号、屏幕分辨率和系统版本仍会显示。
- **可选真实身份**　传入 `--real` 会显示本机用户名、主机名，并通过 netstat 读取已建立的公网 TCP 对端。录屏或直播时请保持默认设置。

`--mac` 和 `--win` 只切换图标。运行 `--help` 查看全部参数，`--version` 查看版本。

## 测试与打包

用 `python3 -B test_sysmon.py` 运行标准库测试。Windows 可把 `python3` 换成 `py -3`。独立程序在对应平台用 PyInstaller 构建，完整命令见 [构建工作流](.github/workflows/verify.yml)。

## 社区

友情链接 · [LINUX DO](https://linux.do/)
欢迎在 [GitHub Issues](https://github.com/crimson-gzx/jiahao-terminal/issues) 反馈终端兼容问题。附上系统、终端名称和窗口行列数会更容易复现，截图前请先检查隐私信息。
