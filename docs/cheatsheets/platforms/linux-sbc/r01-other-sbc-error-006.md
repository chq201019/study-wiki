---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：dtc: command not found / dtoverlay…（BeagleBone Black）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：dtc: command not found / dtoverlay…；适用 BeagleBone Black 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：dtc: command not found / dtoverlay…（BeagleBone Black）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：BeagleBone Black）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **dtc: command not found / dtoverlay: Error applying overlay**：可能原因：未安装 device-tree-compiler/overlay 名称路径错误/内核版本不匹配/参数错误；排查与修复：安装 `device-tree-compiler`；`dtoverlay -h <name>` 查参数；确认 `/boot/firmware/overlays` 存在对应 dtbo；检查 config.txt 语法；升级系统/固件；dmesg 看错误；边界/易误判：Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定。
2. **交叉编译/运行报 Exec format error / GLIBC 不匹配** — 触发条件：架构不匹配（arm64 vs armhf vs riscv64）/libc 版本不兼容/动态库缺失；处理步骤：`uname -m`/`file` 确认目标架构；使用对应交叉编译器（aarch64/armhf/riscv64）；在目标或匹配 sysroot/容器中编译/链接；静态链接或用较旧 GLIBC 构建；注意：树莓派 64-bit 系统需 aarch64；32-bit 需 armhf；Python 扩展/C++ 库需在目标环境验证；先保留原始日志/错误码再修改。
3. **CAN bus-off / 收不到帧**：原因终端电阻缺失/波特率不匹配/收发器/CANH/CANL 接线/共地；修复总线两端各 120Ω；双绞线；确认所有节点波特率一致；共地/隔离；用 CAN 分析仪/`candump -L`；检查 bus-off 计数与重启用 `ip link set can0 type can restart-ms 100`；边界条件/易错：CAN 不是点对点直接杜邦线；无终端/反射会 bus-off；5V 收发器与 3.3V 逻辑电平注意；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **ssh: connect to host ... port 22: Connection refused / No route to host**：可能原因：系统未启动完/网络未配置/IP 变化/SSH 未安装/防火墙/主机名解析；排查与修复：串口 console/HDMI 查看启动与 IP（`ip a`）；确认 Wi-Fi/以太网配置；`ping`/`arp`；路由器查看客户端；检查 ssh 服务与防火墙；使用 mDNS `hostname.local`；边界/易误判：首次启动可能需在 HDMI/串口配置 Wi-Fi/用户；不同系统默认无 SSH/默认密码策略；电源不足也会导致网络异常。
5. **Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0** — 触发条件：用户不在相应组/无 udev 规则/以非 root 运行；处理步骤：`sudo usermod -aG i2c,spi,gpio,dialout $USER` 后重新登录；或写 udev 规则；检查设备权限 `ls -l`；不要在脚本中长期 sudo；注意：组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同；先保留原始日志/错误码再修改。
6. **vcgencmd: command not found / get_throttled 显示欠压**：原因非树莓派系统无 vcgencmd / 供电不足/线缆压降/过热；修复仅 Pi 可用 vcgencmd；`get_throttled` 非 0 查 bit 含义（欠压/过热/降频）；更换 5V/3A+（Pi 5 5V/5A 或 PD）电源与短线；改善散热；读 thermal sysfs；边界条件/易错：树莓派 4/5 对电源要求高；普通手机充电线/小电流适配器会导致掉 USB/重启/降频；其他板卡用 thermal sysfs/厂商工具；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **BeagleBone config-pin 报错/引脚不可用**：可能原因：universal-io 未安装/引脚被 capemgr/设备树占用/HDMI 冲突；排查与修复：安装 beaglebone-universal-io；查看 `config-pin -q`/`config-pin -l`；禁用冲突 overlay/HDMI（nopending）；重启后查 dmesg；边界/易误判：BBB 部分引脚默认用于 HDMI/eMMC/ADC；P8/P9 排针复用需按 SRM 核对。
8. **i2cdetect 显示大量 UU / 扫描变慢或总线挂死** — 触发条件：地址被内核驱动占用（UU）/总线电容过大/某从机拉死 SDA/上拉缺失/时钟拉伸；处理步骤：看 dmesg 驱动占用；用逻辑分析仪查 SDA/SCL；断开怀疑从机；降低速率/上拉；恢复总线发 9 时钟；只扫描需要的地址；注意：UU 表示地址已被内核驱动使用，不是坏设备；有些设备/地址扫描会影响系统（如 PMIC/EEPROM）；先保留原始日志/错误码再修改。
9. **系统随机重启/掉盘/USB 设备掉线**：原因供电不足/电源线压降/过热/存储卡损坏/内核驱动；修复换足额电源/短线；查 `dmesg` 欠压/过流/thermal；`vcgencmd get_throttled`；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热；边界条件/易错：外接 USB 硬盘/摄像头/屏幕耗电大；使用带供电 USB HUB；dmesg 是首要诊断点；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **I2C/SPI 外设驱动 probe 失败**：可能原因：设备树 clock/reset/中断/供电/pinctrl 缺失或错误/驱动未编入内核；排查与修复：`dmesg | grep -i <driver>` 查 probe 错误；核对 dts 节点 compatible/reg/interrupts/clocks/pinctrl/status；确认驱动=`y`/模块；检查硬件供电与复位脚；边界/易误判：设备树节点虽写但时钟/复位未使能会 probe 失败；厂商内核与主线驱动绑定/属性名可能不同。
11. **SPI 传输返回 -1 / 数据全 0xFF 或全 0** — 触发条件：模式/速率/CS/引脚复用/回环/电平/电源；处理步骤：确认 CPOL/CPHA/位宽与 max_speed_hz；CS 拉低有效并上拉；降低速率；短接 MOSI-MISO 回环测试；检查 3.3V 电平与从机供电；逻辑分析仪抓波形；注意：Linux spidev 默认 max_speed_hz 可能很高；部分从机不支持高速；CS 数量配置错会导致无片选；先保留原始日志/错误码再修改。
12. **i2c transfer failed: Remote I/O error (EIO) / NACK**：原因地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持；修复确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸；边界条件/易错：5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| dtc: command not found / dtoverlay: Error applying overlay | 未安装 device-tree-compiler/overlay 名称路径错误/内核版本不匹配/参数错误 | 安装 'device-tree-compiler'；'dtoverlay -h <name>' 查参数；确认 '/boot/firmware/overlays' 存在对应 dtbo；检查 config.txt 语法；升级系统/固件；dmesg 看错误 | Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定 |
| 交叉编译/运行报 Exec format error / GLIBC 不匹配 | 架构不匹配（arm64 vs armhf vs riscv64）/libc 版本不兼容/动态库缺失 | 'uname -m'/'file' 确认目标架构；使用对应交叉编译器（aarch64/armhf/riscv64）；在目标或匹配 sysroot/容器中编译/链接；静态链接或用较旧 GLIBC 构建 | 树莓派 64-bit 系统需 aarch64；32-bit 需 armhf；Python 扩展/C++ 库需在目标环境验证 |
| CAN bus-off / 收不到帧 | 终端电阻缺失/波特率不匹配/收发器/CANH/CANL 接线/共地 | 总线两端各 120Ω；双绞线；确认所有节点波特率一致；共地/隔离；用 CAN 分析仪/'candump -L'；检查 bus-off 计数与重启用 'ip link set can0 type can restart-ms 100' | CAN 不是点对点直接杜邦线；无终端/反射会 bus-off；5V 收发器与 3.3V 逻辑电平注意 |
| ssh: connect to host ... port 22: Connection refused / No route to host | 系统未启动完/网络未配置/IP 变化/SSH 未安装/防火墙/主机名解析 | 串口 console/HDMI 查看启动与 IP（'ip a'）；确认 Wi-Fi/以太网配置；'ping'/'arp'；路由器查看客户端；检查 ssh 服务与防火墙；使用 mDNS 'hostname.local' | 首次启动可能需在 HDMI/串口配置 Wi-Fi/用户；不同系统默认无 SSH/默认密码策略；电源不足也会导致网络异常 |
| Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0 | 用户不在相应组/无 udev 规则/以非 root 运行 | 'sudo usermod -aG i2c,spi,gpio,dialout \$USER' 后重新登录；或写 udev 规则；检查设备权限 'ls -l'；不要在脚本中长期 sudo | 组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同 |
| vcgencmd: command not found / get_throttled 显示欠压 | 非树莓派系统无 vcgencmd / 供电不足/线缆压降/过热 | 仅 Pi 可用 vcgencmd；'get_throttled' 非 0 查 bit 含义（欠压/过热/降频）；更换 5V/3A+（Pi 5 5V/5A 或 PD）电源与短线；改善散热；读 thermal sysfs | 树莓派 4/5 对电源要求高；普通手机充电线/小电流适配器会导致掉 USB/重启/降频；其他板卡用 thermal sysfs/厂商工具 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：dtc: command not found / dtoverlay…；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「dtc: command not found / dtoverlay…」往往牵涉时钟、复用与电平三处约束，BeagleBone Black 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易误判：Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定。
- 边界条件：`uname -m`/`file` 确认目标架构；使用对应交叉编译器（aarch64/armhf/riscv64）；在目标或匹配 sysroot/容器中编译/链接；静态链接或用较旧 GLIBC 构建。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「dtc: command not found / dtoverlay…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「dtc: command not found / dtoverlay…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-other-sbc-error-012](./r01-other-sbc-error-012.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r01-other-sbc-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r01-other-sbc-error-007.md)
