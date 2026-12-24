---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：内核模块 insmod 报 invalid module forma…（BeagleBone Black）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：内核模块 insmod 报 invalid module forma…；适用 BeagleBone Black 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：内核模块 insmod 报 invalid module forma…（BeagleBone Black）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：BeagleBone Black）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **内核模块 insmod 报 invalid module format / vermagic**：可能原因：模块针对的内核版本与运行内核不一致/配置/SMP/预抢占签名差异/安全启动；排查与修复：使用目标机 `/lib/modules/$(uname -r)/build` 头文件重新编译；核对 `uname -r` 与 Makefile；确保 ARCH/CROSS_COMPILE 正确；检查内核配置签名/模块签名要求；边界/易误判：升级内核后必须重编外部模块；容器/chroot 内核与宿主不同；`modinfo` 查看 vermagic。
2. **系统随机重启/掉盘/USB 设备掉线** — 触发条件：供电不足/电源线压降/过热/存储卡损坏/内核驱动；处理步骤：换足额电源/短线；查 `dmesg` 欠压/过流/thermal；`vcgencmd get_throttled`；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热；注意：外接 USB 硬盘/摄像头/屏幕耗电大；使用带供电 USB HUB；dmesg 是首要诊断点；先保留原始日志/错误码再修改。
3. **ssh: connect to host ... port 22: Connection refused / No route to host**：原因系统未启动完/网络未配置/IP 变化/SSH 未安装/防火墙/主机名解析；修复串口 console/HDMI 查看启动与 IP（`ip a`）；确认 Wi-Fi/以太网配置；`ping`/`arp`；路由器查看客户端；检查 ssh 服务与防火墙；使用 mDNS `hostname.local`；边界条件/易错：首次启动可能需在 HDMI/串口配置 Wi-Fi/用户；不同系统默认无 SSH/默认密码策略；电源不足也会导致网络异常；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **交叉编译/运行报 Exec format error / GLIBC 不匹配**：可能原因：架构不匹配（arm64 vs armhf vs riscv64）/libc 版本不兼容/动态库缺失；排查与修复：`uname -m`/`file` 确认目标架构；使用对应交叉编译器（aarch64/armhf/riscv64）；在目标或匹配 sysroot/容器中编译/链接；静态链接或用较旧 GLIBC 构建；边界/易误判：树莓派 64-bit 系统需 aarch64；32-bit 需 armhf；Python 扩展/C++ 库需在目标环境验证。
5. **gpioset: error: gpiochip 'gpiochip0' not found / line busy** — 触发条件：chip 名随内核/板卡变化（如 Pi 5 的 RP1）/引脚被驱动占用/权限；处理步骤：`gpiodetect` 查实际 chip 名；`gpioinfo` 查 line 名称与占用；释放冲突 overlay/驱动；换 GPIO；检查设备树 pinctrl 是否把引脚给了其他外设；注意：不要跨板硬编码 gpiochip0/17；Pi 5 等新平台芯片命名/编号不同；设备树占用先释放；先保留原始日志/错误码再修改。
6. **i2c-tools 操作后设备异常/总线卡死**：原因从机不支持该操作/寄存器写错/地址冲突/上拉/热插拔/速率过高；修复断电重启/隔离从机；用逻辑分析仪检查波形与 ACK；核对芯片手册寄存器/时序；降低速率；避免带电插拔；恢复总线后重新扫描；边界条件/易错：某些传感器写配置寄存器会改变地址/进入 bootloader；EEPROM 页写边界/写周期需等待；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **i2cdetect 显示大量 UU / 扫描变慢或总线挂死**：可能原因：地址被内核驱动占用（UU）/总线电容过大/某从机拉死 SDA/上拉缺失/时钟拉伸；排查与修复：看 dmesg 驱动占用；用逻辑分析仪查 SDA/SCL；断开怀疑从机；降低速率/上拉；恢复总线发 9 时钟；只扫描需要的地址；边界/易误判：UU 表示地址已被内核驱动使用，不是坏设备；有些设备/地址扫描会影响系统（如 PMIC/EEPROM）。
8. **minicom: cannot open /dev/ttyS0: Permission denied / Device or resource busy** — 触发条件：权限/控制台占用/getty 占用/设备名错/驱动未加载；处理步骤：加入 dialout 组重新登录；移除 console=serial0/ttyS0 启动参数并重启（释放串口）；停用 serial-getty@ttyS0；确认 /dev/ttyAMA0 vs ttyS0 vs ttyUSB0；注意：树莓派默认串口用于 console；启用 UART 需 `enable_uart=1` 并释放 console 才能给应用；3.3V TTL；先保留原始日志/错误码再修改。
9. **串口乱码/无输出**：原因波特率/RX-TX 交叉/GND/电平（3.3V vs 5V/RS232）/console；修复确认波特率 115200/9600；TX↔RX 交叉且共地；USB-TTL 电平 3.3V；检查是否为 console 输出；示波器看 TX 波形；不要接 RS232 ±12V；边界条件/易错：USB-TTL 的 VCC 不要直接给目标板供电导致倒灌；地线未接是常见原因；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **BeagleBone config-pin 报错/引脚不可用**：可能原因：universal-io 未安装/引脚被 capemgr/设备树占用/HDMI 冲突；排查与修复：安装 beaglebone-universal-io；查看 `config-pin -q`/`config-pin -l`；禁用冲突 overlay/HDMI（nopending）；重启后查 dmesg；边界/易误判：BBB 部分引脚默认用于 HDMI/eMMC/ADC；P8/P9 排针复用需按 SRM 核对。
11. **gpioset/gpioget: unknown option / invalid argument** — 触发条件：libgpiod v1 与 v2 命令行语法不同（-c/--chip、line=value 等）；处理步骤：`gpioset --version`/`gpioinfo --version` 确认版本；v2 使用新语法/上下文；参考 `--help`；脚本兼容两种版本或固定依赖；注意：Debian 12 与 Ubuntu 24 的 libgpiod 版本/工具包可能不同；v2 API 也变化大；先保留原始日志/错误码再修改。
12. **Kernel panic - not syncing / 启动卡住**：原因内核/设备树/initramfs/引导配置不匹配或镜像损坏；修复接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC；边界条件/易错：刷错架构（arm64/armhf/riscv）或不匹配的 dtb 会启动失败；串口是救砖关键；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| 内核模块 insmod 报 invalid module format / vermagic | 模块针对的内核版本与运行内核不一致/配置/SMP/预抢占签名差异/安全启动 | 使用目标机 '/lib/modules/\$(uname -r)/build' 头文件重新编译；核对 'uname -r' 与 Makefile；确保 ARCH/CROSS_COMPILE 正确；检查内核配置签名/模块签名要求 | 升级内核后必须重编外部模块；容器/chroot 内核与宿主不同；'modinfo' 查看 vermagic |
| 系统随机重启/掉盘/USB 设备掉线 | 供电不足/电源线压降/过热/存储卡损坏/内核驱动 | 换足额电源/短线；查 'dmesg' 欠压/过流/thermal；'vcgencmd get_throttled'；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热 | 外接 USB 硬盘/摄像头/屏幕耗电大；使用带供电 USB HUB；dmesg 是首要诊断点 |
| ssh: connect to host ... port 22: Connection refused / No route to host | 系统未启动完/网络未配置/IP 变化/SSH 未安装/防火墙/主机名解析 | 串口 console/HDMI 查看启动与 IP（'ip a'）；确认 Wi-Fi/以太网配置；'ping'/'arp'；路由器查看客户端；检查 ssh 服务与防火墙；使用 mDNS 'hostname.local' | 首次启动可能需在 HDMI/串口配置 Wi-Fi/用户；不同系统默认无 SSH/默认密码策略；电源不足也会导致网络异常 |
| 交叉编译/运行报 Exec format error / GLIBC 不匹配 | 架构不匹配（arm64 vs armhf vs riscv64）/libc 版本不兼容/动态库缺失 | 'uname -m'/'file' 确认目标架构；使用对应交叉编译器（aarch64/armhf/riscv64）；在目标或匹配 sysroot/容器中编译/链接；静态链接或用较旧 GLIBC 构建 | 树莓派 64-bit 系统需 aarch64；32-bit 需 armhf；Python 扩展/C++ 库需在目标环境验证 |
| gpioset: error: gpiochip 'gpiochip0' not found / line busy | chip 名随内核/板卡变化（如 Pi 5 的 RP1）/引脚被驱动占用/权限 | 'gpiodetect' 查实际 chip 名；'gpioinfo' 查 line 名称与占用；释放冲突 overlay/驱动；换 GPIO；检查设备树 pinctrl 是否把引脚给了其他外设 | 不要跨板硬编码 gpiochip0/17；Pi 5 等新平台芯片命名/编号不同；设备树占用先释放 |
| i2c-tools 操作后设备异常/总线卡死 | 从机不支持该操作/寄存器写错/地址冲突/上拉/热插拔/速率过高 | 断电重启/隔离从机；用逻辑分析仪检查波形与 ACK；核对芯片手册寄存器/时序；降低速率；避免带电插拔；恢复总线后重新扫描 | 某些传感器写配置寄存器会改变地址/进入 bootloader；EEPROM 页写边界/写周期需等待 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：内核模块 insmod 报 invalid module forma…；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 BeagleBone Black 上落实「内核模块 insmod 报 invalid module forma…」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易误判：升级内核后必须重编外部模块；容器/chroot 内核与宿主不同；`modinfo` 查看 vermagic。
- 边界条件：换足额电源/短线；查 `dmesg` 欠压/过流/thermal；`vcgencmd get_throttled`；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「内核模块 insmod 报 invalid module forma…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「内核模块 insmod 报 invalid module forma…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）
- LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）
- BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-other-sbc-error-002](./r01-other-sbc-error-002.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对](./r01-other-sbc-api-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r01-other-sbc-error-002.md)
