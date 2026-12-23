---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C/SPI 外设驱动 probe 失败（LicheeRV Dock (D1)）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C/SPI 外设驱动 probe 失败；适用 LicheeRV Dock (D1) 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / LicheeRV Dock (D1) / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：I2C/SPI 外设驱动 probe 失败（LicheeRV Dock (D1)）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：LicheeRV Dock (D1)）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：LicheeRV Dock (D1)（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C/SPI 外设驱动 probe 失败**：可能原因：设备树 clock/reset/中断/供电/pinctrl 缺失或错误/驱动未编入内核；排查与修复：`dmesg | grep -i <driver>` 查 probe 错误；核对 dts 节点 compatible/reg/interrupts/clocks/pinctrl/status；确认驱动=`y`/模块；检查硬件供电与复位脚；边界/易误判：设备树节点虽写但时钟/复位未使能会 probe 失败；厂商内核与主线驱动绑定/属性名可能不同。
2. **i2c transfer failed: Remote I/O error (EIO) / NACK** — 触发条件：地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持；处理步骤：确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸；注意：5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见；先保留原始日志/错误码再修改。
3. **gpioset: error: gpiochip 'gpiochip0' not found / line busy**：原因 chip 名随内核/板卡变化（如 Pi 5 的 RP1）/引脚被驱动占用/权限；修复 `gpiodetect` 查实际 chip 名；`gpioinfo` 查 line 名称与占用；释放冲突 overlay/驱动；换 GPIO；检查设备树 pinctrl 是否把引脚给了其他外设；边界条件/易错：不要跨板硬编码 gpiochip0/17；Pi 5 等新平台芯片命名/编号不同；设备树占用先释放；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **dtc: command not found / dtoverlay: Error applying overlay**：可能原因：未安装 device-tree-compiler/overlay 名称路径错误/内核版本不匹配/参数错误；排查与修复：安装 `device-tree-compiler`；`dtoverlay -h <name>` 查参数；确认 `/boot/firmware/overlays` 存在对应 dtbo；检查 config.txt 语法；升级系统/固件；dmesg 看错误；边界/易误判：Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定。
5. **can0: error -ENODEV / ip link set can0 报错** — 触发条件：CAN 控制器驱动未加载/overlay 未配置/SPI CAN HAT 未识别/内核模块缺失；处理步骤：确认设备树 overlay（如 mcp2515-can0）与中断/振荡器频率；`dmesg | grep -i can/mcp2515`；`lsmod` 查驱动；加载模块；检查 SPI 接线/供电；核对总线设备；注意：MCP2515 需要正确晶振频率配置（8/16MHz），overlay 参数错会 probe 失败；CAN 收发器供电；先保留原始日志/错误码再修改。
6. **Unable to open /dev/spidev0.0: No such file or directory**：原因 SPI 未启用/设备树 overlay 未加载/CS 未配置/内核模块缺失；修复树莓派在 config.txt 加 `dtparam=spi=on` 并重启；其他板卡确认设备树 spidev/status；`dmesg | grep spi`；查看 `/dev/spidev*`；确认 spidev 驱动编译；边界条件/易错：Pi 5 SPI 由 RP1 管理，overlay 名称/参数可能不同；多 CS 需 spi0-1cs/2cs 等 overlay；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **i2cdetect 显示大量 UU / 扫描变慢或总线挂死**：可能原因：地址被内核驱动占用（UU）/总线电容过大/某从机拉死 SDA/上拉缺失/时钟拉伸；排查与修复：看 dmesg 驱动占用；用逻辑分析仪查 SDA/SCL；断开怀疑从机；降低速率/上拉；恢复总线发 9 时钟；只扫描需要的地址；边界/易误判：UU 表示地址已被内核驱动使用，不是坏设备；有些设备/地址扫描会影响系统（如 PMIC/EEPROM）。
8. **rkdeveloptool / sunxi-fel 检测不到设备** — 触发条件：未进入 Maskrom/FEL 模式/USB 驱动/权限/线缆/OTG 口；处理步骤：按板卡说明进入 Maskrom（按键+上电）或 FEL；换 USB 数据线/OTG 口；Linux udev 权限/驱动；`lsusb` 查设备；D1/全志工具不同；核对板卡烧录文档；注意：RK 板卡 Maskrom 按键位置/上电时序不同；Loader/镜像必须匹配板卡 DDR/存储；FEL 模式与正常启动不同；先保留原始日志/错误码再修改。
9. **Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0**：原因用户不在相应组/无 udev 规则/以非 root 运行；修复 `sudo usermod -aG i2c,spi,gpio,dialout $USER` 后重新登录；或写 udev 规则；检查设备权限 `ls -l`；不要在脚本中长期 sudo；边界条件/易错：组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **CAN bus-off / 收不到帧**：可能原因：终端电阻缺失/波特率不匹配/收发器/CANH/CANL 接线/共地；排查与修复：总线两端各 120Ω；双绞线；确认所有节点波特率一致；共地/隔离；用 CAN 分析仪/`candump -L`；检查 bus-off 计数与重启用 `ip link set can0 type can restart-ms 100`；边界/易误判：CAN 不是点对点直接杜邦线；无终端/反射会 bus-off；5V 收发器与 3.3V 逻辑电平注意。
11. **串口乱码/无输出** — 触发条件：波特率/RX-TX 交叉/GND/电平（3.3V vs 5V/RS232）/console；处理步骤：确认波特率 115200/9600；TX↔RX 交叉且共地；USB-TTL 电平 3.3V；检查是否为 console 输出；示波器看 TX 波形；不要接 RS232 ±12V；注意：USB-TTL 的 VCC 不要直接给目标板供电导致倒灌；地线未接是常见原因；先保留原始日志/错误码再修改。
12. **内核模块 insmod 报 invalid module format / vermagic**：原因模块针对的内核版本与运行内核不一致/配置/SMP/预抢占签名差异/安全启动；修复使用目标机 `/lib/modules/$(uname -r)/build` 头文件重新编译；核对 `uname -r` 与 Makefile；确保 ARCH/CROSS_COMPILE 正确；检查内核配置签名/模块签名要求；边界条件/易错：升级内核后必须重编外部模块；容器/chroot 内核与宿主不同；`modinfo` 查看 vermagic；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| I2C/SPI 外设驱动 probe 失败 | 设备树 clock/reset/中断/供电/pinctrl 缺失或错误/驱动未编入内核 | 'dmesg \| grep -i <driver>' 查 probe 错误；核对 dts 节点 compatible/reg/interrupts/clocks/pinctrl/status；确认驱动='y'/模块；检查硬件供电与复位脚 | 设备树节点虽写但时钟/复位未使能会 probe 失败；厂商内核与主线驱动绑定/属性名可能不同 |
| i2c transfer failed: Remote I/O error (EIO) / NACK | 地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持 | 确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸 | 5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见 |
| gpioset: error: gpiochip 'gpiochip0' not found / line busy | chip 名随内核/板卡变化（如 Pi 5 的 RP1）/引脚被驱动占用/权限 | 'gpiodetect' 查实际 chip 名；'gpioinfo' 查 line 名称与占用；释放冲突 overlay/驱动；换 GPIO；检查设备树 pinctrl 是否把引脚给了其他外设 | 不要跨板硬编码 gpiochip0/17；Pi 5 等新平台芯片命名/编号不同；设备树占用先释放 |
| dtc: command not found / dtoverlay: Error applying overlay | 未安装 device-tree-compiler/overlay 名称路径错误/内核版本不匹配/参数错误 | 安装 'device-tree-compiler'；'dtoverlay -h <name>' 查参数；确认 '/boot/firmware/overlays' 存在对应 dtbo；检查 config.txt 语法；升级系统/固件；dmesg 看错误 | Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定 |
| can0: error -ENODEV / ip link set can0 报错 | CAN 控制器驱动未加载/overlay 未配置/SPI CAN HAT 未识别/内核模块缺失 | 确认设备树 overlay（如 mcp2515-can0）与中断/振荡器频率；'dmesg \| grep -i can/mcp2515'；'lsmod' 查驱动；加载模块；检查 SPI 接线/供电；核对总线设备 | MCP2515 需要正确晶振频率配置（8/16MHz），overlay 参数错会 probe 失败；CAN 收发器供电 |
| Unable to open /dev/spidev0.0: No such file or directory | SPI 未启用/设备树 overlay 未加载/CS 未配置/内核模块缺失 | 树莓派在 config.txt 加 'dtparam=spi=on' 并重启；其他板卡确认设备树 spidev/status；'dmesg \| grep spi'；查看 '/dev/spidev*'；确认 spidev 驱动编译 | Pi 5 SPI 由 RP1 管理，overlay 名称/参数可能不同；多 CS 需 spi0-1cs/2cs 等 overlay |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：I2C/SPI 外设驱动 probe 失败；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 LicheeRV Dock (D1) 上落实「I2C/SPI 外设驱动 probe 失败」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易误判：设备树节点虽写但时钟/复位未使能会 probe 失败；厂商内核与主线驱动绑定/属性名可能不同。
- 边界条件：确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「I2C/SPI 外设驱动 probe 失败」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C/SPI 外设驱动 probe 失败」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-other-sbc-error-006](./r01-other-sbc-error-006.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r01-other-sbc-error-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r01-other-sbc-error-010.md)
