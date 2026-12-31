# 嘉豪终端 · Jiahao Terminal

图里这行 `docker buildx imagetools inspect ghcr.io/core/engine:v4.8`，从头到尾只按 **J** 也能敲出来。

换成 K 也行。嘉豪终端管选命令，你管敲出节奏。敲到一半按回车，剩下的字自动补齐，结果一行行往外蹦。

拍视频要补一个敲命令的镜头，用它就行。**按键不会传给 Shell，画面里的命令也不会执行。**

[下载最新版](https://github.com/crimson-gzx/jiahao-terminal/releases/latest) · [反馈问题](https://github.com/crimson-gzx/jiahao-terminal/issues) · [MIT 许可](LICENSE)

![嘉豪终端在 macOS 默认隐私模式下的画面，按实际 ANSI 输出重建](assets/preview.png)

> 想拍出图里的三栏，把终端拉到至少 **156 列 × 33 行**。预览图按实际输出重建，字体和颜色随终端而变。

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

## 试拍十秒

随便敲几个字，停一下，按退格删掉最后一个字符，再接着敲。觉得这条命令够长了就按回车。等输出播完，手离开键盘几秒，模拟日志会自己滚出来。

- 50 组命令洗牌后轮流出现，一轮里不会撞上同一条。第一条不一定是图里的 Docker。
- 中文输入也能带动画面。播放结果时，多按几次回车不会排队。
- 拍完按 **Ctrl+C**，或者快速连按两次 **Esc** 退出。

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
