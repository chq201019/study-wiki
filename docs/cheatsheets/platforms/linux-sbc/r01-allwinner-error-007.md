---
title: "全志 H3/H6/A64/D1 错误码速查表：Device or resource busy (GPIO/pinm…（Orange Pi 3 LTS (H6)）"
description: "全志 H3/H6/A64/D1 错误码速查表：Device or resource busy (GPIO/pinm…；适用 Orange Pi 3 LTS (H6) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Orange Pi 3 LTS (H6) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 错误码速查表：Device or resource busy (GPIO/pinm…（Orange Pi 3 LTS (H6)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi 3 LTS (H6)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3 LTS (H6)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Device or resource busy (GPIO/pinmux)**：可能原因：引脚已被内核驱动/其他进程/overlay 占用，或 pinctrl 复用给外设；排查与修复：`gpioinfo` 看 line used-by；`lsof /dev/gpiochip*`；检查设备树/overlay 是否启用冲突外设；关闭占用进程；修改 dts 释放引脚；边界/易误判：同一物理引脚只能一个功能；GPIO 与 I2C/SPI/UART/PWM 复用不能同时启用。
2. **i2cdetect: command not found / gpioinfo: command not found** — 触发条件：未安装 i2c-tools/libgpiod 工具包；处理步骤：`sudo apt install i2c-tools gpiod`（或系统对应包）；`gpiodetect`/`gpioinfo` 版本确认；使用 Python 库时也要安装依赖；注意：Debian/Ubuntu 包名 gpiod 含 v1/v2 工具，`gpioset --version` 确认语法；Yocto/Buildroot 可能精简；先保留原始日志/错误码再修改。
3. **Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0**：原因用户不在相应组/无 udev 规则/以非 root 运行；修复 `sudo usermod -aG i2c,spi,gpio,dialout $USER` 后重新登录；或写 udev 规则；检查设备权限 `ls -l`；不要在脚本中长期 sudo；边界条件/易错：组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **minicom: cannot open /dev/ttyS0: Permission denied / Device or resource busy**：可能原因：权限/控制台占用/getty 占用/设备名错/驱动未加载；排查与修复：加入 dialout 组重新登录；移除 console=serial0/ttyS0 启动参数并重启（释放串口）；停用 serial-getty@ttyS0；确认 /dev/ttyAMA0 vs ttyS0 vs ttyUSB0；边界/易误判：树莓派默认串口用于 console；启用 UART 需 `enable_uart=1` 并释放 console 才能给应用；3.3V TTL。
5. **SD 卡损坏/EXT4-fs error/只读根文件系统** — 触发条件：异常断电/劣质卡/供电不足/写入过多卡寿命到；处理步骤：备份数据；`fsck`（需卸载/只读）；重新烧录镜像或换卡；使用高质量 endurance SD/SSD/USB 启动；确保电源稳定；避免强制断电；注意：树莓派/单板机 SD 卡易损，日志/swap 可关闭或外置；只读根文件系统可提高可靠性；先保留原始日志/错误码再修改。
6. **Unable to open /dev/spidev0.0: No such file or directory**：原因 SPI 未启用/设备树 overlay 未加载/CS 未配置/内核模块缺失；修复树莓派在 config.txt 加 `dtparam=spi=on` 并重启；其他板卡确认设备树 spidev/status；`dmesg | grep spi`；查看 `/dev/spidev*`；确认 spidev 驱动编译；边界条件/易错：Pi 5 SPI 由 RP1 管理，overlay 名称/参数可能不同；多 CS 需 spi0-1cs/2cs 等 overlay；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **系统随机重启/掉盘/USB 设备掉线**：可能原因：供电不足/电源线压降/过热/存储卡损坏/内核驱动；排查与修复：换足额电源/短线；查 `dmesg` 欠压/过流/thermal；`vcgencmd get_throttled`；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热；边界/易误判：外接 USB 硬盘/摄像头/屏幕耗电大；使用带供电 USB HUB；dmesg 是首要诊断点。
8. **sunxi-fel 无设备/烧录失败** — 触发条件：未进入 FEL/USB OTG 线/驱动/权限/工具版本；处理步骤：按住 FEL/UBOOT 键上电；换 OTG 线/口；`lsusb` 查设备；sudo/udev 权限；确认镜像/工具（D1 可能用不同工具）；注意：FEL 模式需要 USB0 OTG；部分板卡 OTG 口与供电口不同；刷错 SPL/u-boot 可救砖；先保留原始日志/错误码再修改。
9. **rkdeveloptool / sunxi-fel 检测不到设备**：原因未进入 Maskrom/FEL 模式/USB 驱动/权限/线缆/OTG 口；修复按板卡说明进入 Maskrom（按键+上电）或 FEL；换 USB 数据线/OTG 口；Linux udev 权限/驱动；`lsusb` 查设备；D1/全志工具不同；核对板卡烧录文档；边界条件/易错：RK 板卡 Maskrom 按键位置/上电时序不同；Loader/镜像必须匹配板卡 DDR/存储；FEL 模式与正常启动不同；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **i2cdetect 显示大量 UU / 扫描变慢或总线挂死**：可能原因：地址被内核驱动占用（UU）/总线电容过大/某从机拉死 SDA/上拉缺失/时钟拉伸；排查与修复：看 dmesg 驱动占用；用逻辑分析仪查 SDA/SCL；断开怀疑从机；降低速率/上拉；恢复总线发 9 时钟；只扫描需要的地址；边界/易误判：UU 表示地址已被内核驱动使用，不是坏设备；有些设备/地址扫描会影响系统（如 PMIC/EEPROM）。
11. **内核模块 insmod 报 invalid module format / vermagic** — 触发条件：模块针对的内核版本与运行内核不一致/配置/SMP/预抢占签名差异/安全启动；处理步骤：使用目标机 `/lib/modules/$(uname -r)/build` 头文件重新编译；核对 `uname -r` 与 Makefile；确保 ARCH/CROSS_COMPILE 正确；检查内核配置签名/模块签名要求；注意：升级内核后必须重编外部模块；容器/chroot 内核与宿主不同；`modinfo` 查看 vermagic；先保留原始日志/错误码再修改。
12. **Kernel panic - not syncing / 启动卡住**：原因内核/设备树/initramfs/引导配置不匹配或镜像损坏；修复接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC；边界条件/易错：刷错架构（arm64/armhf/riscv）或不匹配的 dtb 会启动失败；串口是救砖关键；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| Device or resource busy (GPIO/pinmux) | 引脚已被内核驱动/其他进程/overlay 占用，或 pinctrl 复用给外设 | 'gpioinfo' 看 line used-by；'lsof /dev/gpiochip*'；检查设备树/overlay 是否启用冲突外设；关闭占用进程；修改 dts 释放引脚 | 同一物理引脚只能一个功能；GPIO 与 I2C/SPI/UART/PWM 复用不能同时启用 |
| i2cdetect: command not found / gpioinfo: command not found | 未安装 i2c-tools/libgpiod 工具包 | 'sudo apt install i2c-tools gpiod'（或系统对应包）；'gpiodetect'/'gpioinfo' 版本确认；使用 Python 库时也要安装依赖 | Debian/Ubuntu 包名 gpiod 含 v1/v2 工具，'gpioset --version' 确认语法；Yocto/Buildroot 可能精简 |
| Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0 | 用户不在相应组/无 udev 规则/以非 root 运行 | 'sudo usermod -aG i2c,spi,gpio,dialout \$USER' 后重新登录；或写 udev 规则；检查设备权限 'ls -l'；不要在脚本中长期 sudo | 组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同 |
| minicom: cannot open /dev/ttyS0: Permission denied / Device or resource busy | 权限/控制台占用/getty 占用/设备名错/驱动未加载 | 加入 dialout 组重新登录；移除 console=serial0/ttyS0 启动参数并重启（释放串口）；停用 serial-getty@ttyS0；确认 /dev/ttyAMA0 vs ttyS0 vs ttyUSB0 | 树莓派默认串口用于 console；启用 UART 需 'enable_uart=1' 并释放 console 才能给应用；3.3V TTL |
| SD 卡损坏/EXT4-fs error/只读根文件系统 | 异常断电/劣质卡/供电不足/写入过多卡寿命到 | 备份数据；'fsck'（需卸载/只读）；重新烧录镜像或换卡；使用高质量 endurance SD/SSD/USB 启动；确保电源稳定；避免强制断电 | 树莓派/单板机 SD 卡易损，日志/swap 可关闭或外置；只读根文件系统可提高可靠性 |
| Unable to open /dev/spidev0.0: No such file or directory | SPI 未启用/设备树 overlay 未加载/CS 未配置/内核模块缺失 | 树莓派在 config.txt 加 'dtparam=spi=on' 并重启；其他板卡确认设备树 spidev/status；'dmesg \| grep spi'；查看 '/dev/spidev*'；确认 spidev 驱动编译 | Pi 5 SPI 由 RP1 管理，overlay 名称/参数可能不同；多 CS 需 spi0-1cs/2cs 等 overlay |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：Device or resource busy (GPIO/pinm…；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查全志 H3/H6/A64/D1 的「Device or resource busy (GPIO/pinm…」问题时，先对照本表确认 Orange Pi 3 LTS (H6) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易误判：同一物理引脚只能一个功能；GPIO 与 I2C/SPI/UART/PWM 复用不能同时启用。
- 边界条件：`sudo apt install i2c-tools gpiod`（或系统对应包）；`gpiodetect`/`gpioinfo` 版本确认；使用 Python 库时也要安装依赖。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「Device or resource busy (GPIO/pinm…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Device or resource busy (GPIO/pinm…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-allwinner-error-006](./r01-allwinner-error-006.md)

---

**上一篇**：[全志 H3/H6/A64/D1 错误码速查表：can0: error -ENODEV / ip](./r01-allwinner-error-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 错误码速查表：Permission denied: /dev/i](./r01-allwinner-error-008.md)
