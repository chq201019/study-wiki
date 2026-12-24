---
title: "RK3568/RK3566/RK3588 错误码速查表：i2cdetect: command not found / gpi…（Rock 5B (RK3588)）"
description: "RK3568/RK3566/RK3588 错误码速查表：i2cdetect: command not found / gpi…；适用 Rock 5B (RK3588) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Rock 5B (RK3588) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# RK3568/RK3566/RK3588 错误码速查表：i2cdetect: command not found / gpi…（Rock 5B (RK3588)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Rock 5B (RK3588)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Rock 5B (RK3588)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **i2cdetect: command not found / gpioinfo: command not found**：可能原因：未安装 i2c-tools/libgpiod 工具包；排查与修复：`sudo apt install i2c-tools gpiod`（或系统对应包）；`gpiodetect`/`gpioinfo` 版本确认；使用 Python 库时也要安装依赖；边界/易误判：Debian/Ubuntu 包名 gpiod 含 v1/v2 工具，`gpioset --version` 确认语法；Yocto/Buildroot 可能精简。
2. **CAN bus-off / 收不到帧** — 触发条件：终端电阻缺失/波特率不匹配/收发器/CANH/CANL 接线/共地；处理步骤：总线两端各 120Ω；双绞线；确认所有节点波特率一致；共地/隔离；用 CAN 分析仪/`candump -L`；检查 bus-off 计数与重启用 `ip link set can0 type can restart-ms 100`；注意：CAN 不是点对点直接杜邦线；无终端/反射会 bus-off；5V 收发器与 3.3V 逻辑电平注意；先保留原始日志/错误码再修改。
3. **minicom: cannot open /dev/ttyS0: Permission denied / Device or resource busy**：原因权限/控制台占用/getty 占用/设备名错/驱动未加载；修复加入 dialout 组重新登录；移除 console=serial0/ttyS0 启动参数并重启（释放串口）；停用 serial-getty@ttyS0；确认 /dev/ttyAMA0 vs ttyS0 vs ttyUSB0；边界条件/易错：树莓派默认串口用于 console；启用 UART 需 `enable_uart=1` 并释放 console 才能给应用；3.3V TTL；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0**：可能原因：用户不在相应组/无 udev 规则/以非 root 运行；排查与修复：`sudo usermod -aG i2c,spi,gpio,dialout $USER` 后重新登录；或写 udev 规则；检查设备权限 `ls -l`；不要在脚本中长期 sudo；边界/易误判：组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同。
5. **rkdeveloptool 无法进入 Maskrom** — 触发条件：Maskrom 按键/上电时序/USB OTG 口/驱动/权限/Loader；处理步骤：确认板卡 Maskrom 进入方式（按键/短路）；换 USB 数据线/OTG 口；Linux udev 权限；`rkdeveloptool ld` 查设备；核对 Loader/镜像与 DDR；注意：不同板卡 Recovery/Maskrom 按键不同；Loader 与板卡 DDR/存储必须匹配；刷错可能需短接救砖；先保留原始日志/错误码再修改。
6. **SPI 传输返回 -1 / 数据全 0xFF 或全 0**：原因模式/速率/CS/引脚复用/回环/电平/电源；修复确认 CPOL/CPHA/位宽与 max_speed_hz；CS 拉低有效并上拉；降低速率；短接 MOSI-MISO 回环测试；检查 3.3V 电平与从机供电；逻辑分析仪抓波形；边界条件/易错：Linux spidev 默认 max_speed_hz 可能很高；部分从机不支持高速；CS 数量配置错会导致无片选；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **vcgencmd: command not found / get_throttled 显示欠压**：可能原因：非树莓派系统无 vcgencmd / 供电不足/线缆压降/过热；排查与修复：仅 Pi 可用 vcgencmd；`get_throttled` 非 0 查 bit 含义（欠压/过热/降频）；更换 5V/3A+（Pi 5 5V/5A 或 PD）电源与短线；改善散热；读 thermal sysfs；边界/易误判：树莓派 4/5 对电源要求高；普通手机充电线/小电流适配器会导致掉 USB/重启/降频；其他板卡用 thermal sysfs/厂商工具。
8. **i2c transfer failed: Remote I/O error (EIO) / NACK** — 触发条件：地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持；处理步骤：确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸；注意：5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见；先保留原始日志/错误码再修改。
9. **Device or resource busy (GPIO/pinmux)**：原因引脚已被内核驱动/其他进程/overlay 占用，或 pinctrl 复用给外设；修复 `gpioinfo` 看 line used-by；`lsof /dev/gpiochip*`；检查设备树/overlay 是否启用冲突外设；关闭占用进程；修改 dts 释放引脚；边界条件/易错：同一物理引脚只能一个功能；GPIO 与 I2C/SPI/UART/PWM 复用不能同时启用；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **串口乱码/无输出**：可能原因：波特率/RX-TX 交叉/GND/电平（3.3V vs 5V/RS232）/console；排查与修复：确认波特率 115200/9600；TX↔RX 交叉且共地；USB-TTL 电平 3.3V；检查是否为 console 输出；示波器看 TX 波形；不要接 RS232 ±12V；边界/易误判：USB-TTL 的 VCC 不要直接给目标板供电导致倒灌；地线未接是常见原因。
11. **rkdeveloptool / sunxi-fel 检测不到设备** — 触发条件：未进入 Maskrom/FEL 模式/USB 驱动/权限/线缆/OTG 口；处理步骤：按板卡说明进入 Maskrom（按键+上电）或 FEL；换 USB 数据线/OTG 口；Linux udev 权限/驱动；`lsusb` 查设备；D1/全志工具不同；核对板卡烧录文档；注意：RK 板卡 Maskrom 按键位置/上电时序不同；Loader/镜像必须匹配板卡 DDR/存储；FEL 模式与正常启动不同；先保留原始日志/错误码再修改。
12. **I2C/SPI 外设驱动 probe 失败**：原因设备树 clock/reset/中断/供电/pinctrl 缺失或错误/驱动未编入内核；修复 `dmesg | grep -i <driver>` 查 probe 错误；核对 dts 节点 compatible/reg/interrupts/clocks/pinctrl/status；确认驱动=`y`/模块；检查硬件供电与复位脚；边界条件/易错：设备树节点虽写但时钟/复位未使能会 probe 失败；厂商内核与主线驱动绑定/属性名可能不同；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| i2cdetect: command not found / gpioinfo: command not found | 未安装 i2c-tools/libgpiod 工具包 | 'sudo apt install i2c-tools gpiod'（或系统对应包）；'gpiodetect'/'gpioinfo' 版本确认；使用 Python 库时也要安装依赖 | Debian/Ubuntu 包名 gpiod 含 v1/v2 工具，'gpioset --version' 确认语法；Yocto/Buildroot 可能精简 |
| CAN bus-off / 收不到帧 | 终端电阻缺失/波特率不匹配/收发器/CANH/CANL 接线/共地 | 总线两端各 120Ω；双绞线；确认所有节点波特率一致；共地/隔离；用 CAN 分析仪/'candump -L'；检查 bus-off 计数与重启用 'ip link set can0 type can restart-ms 100' | CAN 不是点对点直接杜邦线；无终端/反射会 bus-off；5V 收发器与 3.3V 逻辑电平注意 |
| minicom: cannot open /dev/ttyS0: Permission denied / Device or resource busy | 权限/控制台占用/getty 占用/设备名错/驱动未加载 | 加入 dialout 组重新登录；移除 console=serial0/ttyS0 启动参数并重启（释放串口）；停用 serial-getty@ttyS0；确认 /dev/ttyAMA0 vs ttyS0 vs ttyUSB0 | 树莓派默认串口用于 console；启用 UART 需 'enable_uart=1' 并释放 console 才能给应用；3.3V TTL |
| Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0 | 用户不在相应组/无 udev 规则/以非 root 运行 | 'sudo usermod -aG i2c,spi,gpio,dialout \$USER' 后重新登录；或写 udev 规则；检查设备权限 'ls -l'；不要在脚本中长期 sudo | 组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同 |
| rkdeveloptool 无法进入 Maskrom | Maskrom 按键/上电时序/USB OTG 口/驱动/权限/Loader | 确认板卡 Maskrom 进入方式（按键/短路）；换 USB 数据线/OTG 口；Linux udev 权限；'rkdeveloptool ld' 查设备；核对 Loader/镜像与 DDR | 不同板卡 Recovery/Maskrom 按键不同；Loader 与板卡 DDR/存储必须匹配；刷错可能需短接救砖 |
| SPI 传输返回 -1 / 数据全 0xFF 或全 0 | 模式/速率/CS/引脚复用/回环/电平/电源 | 确认 CPOL/CPHA/位宽与 max_speed_hz；CS 拉低有效并上拉；降低速率；短接 MOSI-MISO 回环测试；检查 3.3V 电平与从机供电；逻辑分析仪抓波形 | Linux spidev 默认 max_speed_hz 可能很高；部分从机不支持高速；CS 数量配置错会导致无片选 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：i2cdetect: command not found / gpi…；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于 RK3568/RK3566/RK3588 的「i2cdetect: command not found / gpi…」核对：先确认供电/共地与 Rock 5B (RK3588) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易误判：Debian/Ubuntu 包名 gpiod 含 v1/v2 工具，`gpioset --version` 确认语法；Yocto/Buildroot 可能精简。
- 边界条件：总线两端各 120Ω；双绞线；确认所有节点波特率一致；共地/隔离；用 CAN 分析仪/`candump -L`；检查 bus-off 计数与重启用 `ip link set can0 type can restart-ms 100`。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「i2cdetect: command not found / gpi…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「i2cdetect: command not found / gpi…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- Rockchip RK3588 Technical Reference Manual（2026-12 核验版）
- Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool
- RK3568/RK3566/RK3588 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-rockchip-error-013](./r01-rockchip-error-013.md)

---

**上一篇**：[RK3568/RK3566/RK3588 错误码速查表：Permission denied: /](./r01-rockchip-error-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 错误码速查表：SD 卡损坏/EXT4-fs error](./r01-rockchip-error-012.md)
