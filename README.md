# 嘉豪终端 · Jiahao Terminal

我想拍段视频逗逗朋友，假装自己是个命令行高手。

拍这种视频，最怕键盘敲得噼里啪啦，屏幕上也跟着出来一串 `asdf1234`。所以做了个嘉豪终端。**你随便敲，屏幕上的命令跟着你的手速往外冒。**

上半屏是会扫光的系统图标和你这台电脑的配置。下半屏偶尔慢悠悠地滚几行日志。键盘敲得快，命令就出得快。手一停，命令也停在半截。

这时候皱一下眉，按两下退格，再敲个回车，命令自动补齐，模拟结果就一行行出来了。

皱眉这一步得自己来。

[下载最新版](https://github.com/crimson-gzx/jiahao-terminal/releases/latest) · [反馈问题](https://github.com/crimson-gzx/jiahao-terminal/issues) · [MIT 许可](LICENSE)

![嘉豪终端在 macOS 默认隐私模式下的画面，按实际 ANSI 输出重建](assets/preview.png)

> 想拍出图里的三栏，把终端拉到至少 **156 列 × 33 行**。预览图按实际输出重建，字体和颜色随终端而变。

## 到底要按什么键？

**没有固定键位。** 字母、数字、标点、空格都可以，输入中文也行。程序选命令，你控制打字的节奏。

这是在 Mac 上实际敲的一轮。换一轮，同样的按键也会打出不同的内容。

| 键盘上敲的 | 屏幕上显示的命令开头 |
| --- | --- |
| `1234` | `git veri` |
| 接着敲 `aB!` | `git verify-co` |
| 再敲一个空格和一个「好」 | `git verify-commit` |

嘉豪终端会把 **50 组预设命令**打乱顺序，一轮内不重复。每次输入一个普通字符，当前命令就往前显示一两个字符。

- **退格**删掉一个显示出来的字符。想演个手滑，随时可以改。
- **回车**补齐当前命令，逐行播放配套的模拟结果。播放期间再敲字或按回车，都会被忽略。
- **Ctrl+C** 或快速连按两次 **Esc** 退出。

画面里的命令只做演示，**不会交给 Shell 执行**。你也不用真的装 Docker、连服务器，或者给它一个数据库。

## 选个包，解压就能试

| 你的电脑 | 下载 v1.0.0 | 解压后 |
| --- | --- | --- |
| Windows 10 / 11 x64 | [Windows x64](https://github.com/crimson-gzx/jiahao-terminal/releases/download/v1.0.0/Jiahao-1.0.0-windows-x64.zip) | 运行 `Jiahao.exe`，推荐用 Windows Terminal |
| Apple 芯片 Mac | [Mac arm64](https://github.com/crimson-gzx/jiahao-terminal/releases/download/v1.0.0/Jiahao-1.0.0-macos-arm64.zip) | 在终端进入解压目录，运行 `./Jiahao` |
| Intel Mac，或装有 Python 的 Mac / Windows | [Python 源码](https://github.com/crimson-gzx/jiahao-terminal/releases/download/v1.0.0/Jiahao-1.0.0-python.zip) | 需要 Python 3.9+，无需第三方库。命令见下方 |

前两个包不用另装 Python。独立程序没有开发者证书签名，Mac 版也没有经过 Apple 公证。如果系统拦截，可以改用 Python 包，先看源码再运行。校验值见 [SHA256SUMS.txt](https://github.com/crimson-gzx/jiahao-terminal/releases/download/v1.0.0/SHA256SUMS.txt)。当前不支持 Linux。

**用 Python 包？** 在解压目录打开终端，按系统选一条命令。

macOS

```sh
python3 sysmon
```

Windows PowerShell

```powershell
py -3 .\sysmon
```

## 录屏前，看看哪些信息会上镜

默认用虚构的用户名、主机名和预设节点，不读取当前 TCP 连接。**硬件型号、屏幕分辨率和系统版本仍然可见。**

| 画面 | 数据来自哪里 |
| --- | --- |
| 设备信息、开机时长、CPU 总占用、内存和磁盘 | 通过系统接口和固定的只读工具在本机采集。内存是估算值，和任务管理器或活动监视器可能有出入。 |
| 逐核跳动条、网络曲线、收发速率、延迟、安全状态、登录记录和命令输出 | 都是演示效果。右边的网速再快，也别拿它当测速结果。 |

加上 `--real` 会显示本机用户名和主机名，并用 `netstat` 读取已建立的公网 TCP 连接，列出对方的地址和端口。录屏时建议保留默认设置。

<details>
<summary>双击脚本、命令行参数与测试打包</summary>

### 快捷启动脚本

如果本机已安装 Python 3.9 或更高版本，可以在 Mac 上双击 `Jiahao.command`，在 Windows 上双击 `sysmon_win.bat`。macOS 里的 `launch.sh` 可另开一个 Terminal 窗口运行，首次使用可能请求控制 Terminal 和 Finder 的权限。

### 命令行参数

- `--private` 隐藏本机身份和真实连接，默认开启
- `--real` 显示本机身份和公网 TCP 连接信息
- `--mac` 和 `--win` 只切换界面图标
- `--help` 查看全部参数
- `--version` 查看版本号

### 测试与打包

使用标准库运行测试。

```sh
python3 -B test_sysmon.py
```

Windows 下把 `python3` 换成 `py -3`。独立程序在对应平台通过 PyInstaller 构建，完整步骤见 [构建工作流](.github/workflows/verify.yml)。

</details>

## 画面没对齐？

欢迎提个 [Issue](https://github.com/crimson-gzx/jiahao-terminal/issues)，带上系统、终端名称和窗口行列数。贴图前记得检查一下有没有露出私人信息。

友情链接 · [LINUX DO](https://linux.do/)
