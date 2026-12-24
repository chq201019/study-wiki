---
title: "全志 H3/H6/A64/D1 错误码速查表：Permission denied: /dev/i2c-1 / d…（Pine64 A64-LTS）"
description: "全志 H3/H6/A64/D1 错误码速查表：Permission denied: /dev/i2c-1 / d…；适用 Pine64 A64-LTS 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Pine64 A64-LTS / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 错误码速查表：Permission denied: /dev/i2c-1 / d…（Pine64 A64-LTS）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Pine64 A64-LTS）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pine64 A64-LTS（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0**：可能原因：用户不在相应组/无 udev 规则/以非 root 运行；排查与修复：`sudo usermod -aG i2c,spi,gpio,dialout $USER` 后重新登录；或写 udev 规则；检查设备权限 `ls -l`；不要在脚本中长期 sudo；边界/易误判：组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同。
2. **CAN bus-off / 收不到帧** — 触发条件：终端电阻缺失/波特率不匹配/收发器/CANH/CANL 接线/共地；处理步骤：总线两端各 120Ω；双绞线；确认所有节点波特率一致；共地/隔离；用 CAN 分析仪/`candump -L`；检查 bus-off 计数与重启用 `ip link set can0 type can restart-ms 100`；注意：CAN 不是点对点直接杜邦线；无终端/反射会 bus-off；5V 收发器与 3.3V 逻辑电平注意；先保留原始日志/错误码再修改。
3. **系统随机重启/掉盘/USB 设备掉线**：原因供电不足/电源线压降/过热/存储卡损坏/内核驱动；修复换足额电源/短线；查 `dmesg` 欠压/过流/thermal；`vcgencmd get_throttled`；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热；边界条件/易错：外接 USB 硬盘/摄像头/屏幕耗电大；使用带供电 USB HUB；dmesg 是首要诊断点；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **minicom: cannot open /dev/ttyS0: Permission denied / Device or resource busy**：可能原因：权限/控制台占用/getty 占用/设备名错/驱动未加载；排查与修复：加入 dialout 组重新登录；移除 console=serial0/ttyS0 启动参数并重启（释放串口）；停用 serial-getty@ttyS0；确认 /dev/ttyAMA0 vs ttyS0 vs ttyUSB0；边界/易误判：树莓派默认串口用于 console；启用 UART 需 `enable_uart=1` 并释放 console 才能给应用；3.3V TTL。
5. **sunxi-fel 无设备/烧录失败** — 触发条件：未进入 FEL/USB OTG 线/驱动/权限/工具版本；处理步骤：按住 FEL/UBOOT 键上电；换 OTG 线/口；`lsusb` 查设备；sudo/udev 权限；确认镜像/工具（D1 可能用不同工具）；注意：FEL 模式需要 USB0 OTG；部分板卡 OTG 口与供电口不同；刷错 SPL/u-boot 可救砖；先保留原始日志/错误码再修改。
6. **dtc: command not found / dtoverlay: Error applying overlay**：原因未安装 device-tree-compiler/overlay 名称路径错误/内核版本不匹配/参数错误；修复安装 `device-tree-compiler`；`dtoverlay -h <name>` 查参数；确认 `/boot/firmware/overlays` 存在对应 dtbo；检查 config.txt 语法；升级系统/固件；dmesg 看错误；边界条件/易错：Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **i2c-tools 操作后设备异常/总线卡死**：可能原因：从机不支持该操作/寄存器写错/地址冲突/上拉/热插拔/速率过高；排查与修复：断电重启/隔离从机；用逻辑分析仪检查波形与 ACK；核对芯片手册寄存器/时序；降低速率；避免带电插拔；恢复总线后重新扫描；边界/易误判：某些传感器写配置寄存器会改变地址/进入 bootloader；EEPROM 页写边界/写周期需等待。
8. **I2C/SPI 外设驱动 probe 失败** — 触发条件：设备树 clock/reset/中断/供电/pinctrl 缺失或错误/驱动未编入内核；处理步骤：`dmesg | grep -i <driver>` 查 probe 错误；核对 dts 节点 compatible/reg/interrupts/clocks/pinctrl/status；确认驱动=`y`/模块；检查硬件供电与复位脚；注意：设备树节点虽写但时钟/复位未使能会 probe 失败；厂商内核与主线驱动绑定/属性名可能不同；先保留原始日志/错误码再修改。
9. **Unable to open /dev/spidev0.0: No such file or directory**：原因 SPI 未启用/设备树 overlay 未加载/CS 未配置/内核模块缺失；修复树莓派在 config.txt 加 `dtparam=spi=on` 并重启；其他板卡确认设备树 spidev/status；`dmesg | grep spi`；查看 `/dev/spidev*`；确认 spidev 驱动编译；边界条件/易错：Pi 5 SPI 由 RP1 管理，overlay 名称/参数可能不同；多 CS 需 spi0-1cs/2cs 等 overlay；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **内核模块 insmod 报 invalid module format / vermagic**：可能原因：模块针对的内核版本与运行内核不一致/配置/SMP/预抢占签名差异/安全启动；排查与修复：使用目标机 `/lib/modules/$(uname -r)/build` 头文件重新编译；核对 `uname -r` 与 Makefile；确保 ARCH/CROSS_COMPILE 正确；检查内核配置签名/模块签名要求；边界/易误判：升级内核后必须重编外部模块；容器/chroot 内核与宿主不同；`modinfo` 查看 vermagic。
11. **Device or resource busy (GPIO/pinmux)** — 触发条件：引脚已被内核驱动/其他进程/overlay 占用，或 pinctrl 复用给外设；处理步骤：`gpioinfo` 看 line used-by；`lsof /dev/gpiochip*`；检查设备树/overlay 是否启用冲突外设；关闭占用进程；修改 dts 释放引脚；注意：同一物理引脚只能一个功能；GPIO 与 I2C/SPI/UART/PWM 复用不能同时启用；先保留原始日志/错误码再修改。
12. **设备树修改后外设仍不可用 / 引脚未复用**：原因实际加载的 dtb 不对/overlay 未生效/status=disabled/驱动缺失/pinctrl 冲突；修复确认 `/proc/device-tree/model` 与启动配置；`dmesg | grep pinctrl/overlay`；查看 `/sys/kernel/debug/pinctrl` 与 `gpioinfo`；核对 dts pinctrl 节点；重新编译 dtb 并部署到正确分区；边界条件/易错：Rockchip/Allwinner 启动配置在 extlinux.conf/uEnv/SPL，改错 dtb 不生效；overlay 路径/名称必须匹配；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0 | 用户不在相应组/无 udev 规则/以非 root 运行 | 'sudo usermod -aG i2c,spi,gpio,dialout \$USER' 后重新登录；或写 udev 规则；检查设备权限 'ls -l'；不要在脚本中长期 sudo | 组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同 |
| CAN bus-off / 收不到帧 | 终端电阻缺失/波特率不匹配/收发器/CANH/CANL 接线/共地 | 总线两端各 120Ω；双绞线；确认所有节点波特率一致；共地/隔离；用 CAN 分析仪/'candump -L'；检查 bus-off 计数与重启用 'ip link set can0 type can restart-ms 100' | CAN 不是点对点直接杜邦线；无终端/反射会 bus-off；5V 收发器与 3.3V 逻辑电平注意 |
| 系统随机重启/掉盘/USB 设备掉线 | 供电不足/电源线压降/过热/存储卡损坏/内核驱动 | 换足额电源/短线；查 'dmesg' 欠压/过流/thermal；'vcgencmd get_throttled'；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热 | 外接 USB 硬盘/摄像头/屏幕耗电大；使用带供电 USB HUB；dmesg 是首要诊断点 |
| minicom: cannot open /dev/ttyS0: Permission denied / Device or resource busy | 权限/控制台占用/getty 占用/设备名错/驱动未加载 | 加入 dialout 组重新登录；移除 console=serial0/ttyS0 启动参数并重启（释放串口）；停用 serial-getty@ttyS0；确认 /dev/ttyAMA0 vs ttyS0 vs ttyUSB0 | 树莓派默认串口用于 console；启用 UART 需 'enable_uart=1' 并释放 console 才能给应用；3.3V TTL |
| sunxi-fel 无设备/烧录失败 | 未进入 FEL/USB OTG 线/驱动/权限/工具版本 | 按住 FEL/UBOOT 键上电；换 OTG 线/口；'lsusb' 查设备；sudo/udev 权限；确认镜像/工具（D1 可能用不同工具） | FEL 模式需要 USB0 OTG；部分板卡 OTG 口与供电口不同；刷错 SPL/u-boot 可救砖 |
| dtc: command not found / dtoverlay: Error applying overlay | 未安装 device-tree-compiler/overlay 名称路径错误/内核版本不匹配/参数错误 | 安装 'device-tree-compiler'；'dtoverlay -h <name>' 查参数；确认 '/boot/firmware/overlays' 存在对应 dtbo；检查 config.txt 语法；升级系统/固件；dmesg 看错误 | Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：Permission denied: /dev/i2c-1 / /d…；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立全志 H3/H6/A64/D1「Permission denied: /dev/i2c-1 / d…」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Pine64 A64-LTS 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易误判：组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同。
- 边界条件：总线两端各 120Ω；双绞线；确认所有节点波特率一致；共地/隔离；用 CAN 分析仪/`candump -L`；检查 bus-off 计数与重启用 `ip link set can0 type can restart-ms 100`。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「Permission denied: /dev/i2c-1 / d…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Permission denied: /dev/i2c-1 / d…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）
- Linux kernel sunxi-pinctrl & Allwinner devicetree bindings
- 全志 H3/H6/A64/D1 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-allwinner-error-009](./r01-allwinner-error-009.md)

---

**上一篇**：[全志 H3/H6/A64/D1 错误码速查表：Device or resource busy (](./r01-allwinner-error-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 错误码速查表：内核模块 insmod 报 invalid mod](./r01-allwinner-error-009.md)
