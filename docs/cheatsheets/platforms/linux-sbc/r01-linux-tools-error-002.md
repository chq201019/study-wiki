---
title: "Linux pinmux/设备树/工具错误码速查表：gpioset/gpioget: unknown option / …（Radxa Rock 3A (RK3568)）"
description: "Linux pinmux/设备树/工具错误码速查表：gpioset/gpioget: unknown option / …；适用 Radxa Rock 3A (RK3568) 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Radxa Rock 3A (RK3568) / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具错误码速查表：gpioset/gpioget: unknown option / …（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **gpioset/gpioget: unknown option / invalid argument**：可能原因：libgpiod v1 与 v2 命令行语法不同（-c/--chip、line=value 等）；排查与修复：`gpioset --version`/`gpioinfo --version` 确认版本；v2 使用新语法/上下文；参考 `--help`；脚本兼容两种版本或固定依赖；边界/易误判：Debian 12 与 Ubuntu 24 的 libgpiod 版本/工具包可能不同；v2 API 也变化大。
2. **i2cdetect: command not found / gpioinfo: command not found** — 触发条件：未安装 i2c-tools/libgpiod 工具包；处理步骤：`sudo apt install i2c-tools gpiod`（或系统对应包）；`gpiodetect`/`gpioinfo` 版本确认；使用 Python 库时也要安装依赖；注意：Debian/Ubuntu 包名 gpiod 含 v1/v2 工具，`gpioset --version` 确认语法；Yocto/Buildroot 可能精简；先保留原始日志/错误码再修改。
3. **SPI 传输返回 -1 / 数据全 0xFF 或全 0**：原因模式/速率/CS/引脚复用/回环/电平/电源；修复确认 CPOL/CPHA/位宽与 max_speed_hz；CS 拉低有效并上拉；降低速率；短接 MOSI-MISO 回环测试；检查 3.3V 电平与从机供电；逻辑分析仪抓波形；边界条件/易错：Linux spidev 默认 max_speed_hz 可能很高；部分从机不支持高速；CS 数量配置错会导致无片选；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **CAN bus-off / 收不到帧**：可能原因：终端电阻缺失/波特率不匹配/收发器/CANH/CANL 接线/共地；排查与修复：总线两端各 120Ω；双绞线；确认所有节点波特率一致；共地/隔离；用 CAN 分析仪/`candump -L`；检查 bus-off 计数与重启用 `ip link set can0 type can restart-ms 100`；边界/易误判：CAN 不是点对点直接杜邦线；无终端/反射会 bus-off；5V 收发器与 3.3V 逻辑电平注意。
5. **SD 卡损坏/EXT4-fs error/只读根文件系统** — 触发条件：异常断电/劣质卡/供电不足/写入过多卡寿命到；处理步骤：备份数据；`fsck`（需卸载/只读）；重新烧录镜像或换卡；使用高质量 endurance SD/SSD/USB 启动；确保电源稳定；避免强制断电；注意：树莓派/单板机 SD 卡易损，日志/swap 可关闭或外置；只读根文件系统可提高可靠性；先保留原始日志/错误码再修改。
6. **i2cdetect 显示大量 UU / 扫描变慢或总线挂死**：原因地址被内核驱动占用（UU）/总线电容过大/某从机拉死 SDA/上拉缺失/时钟拉伸；修复看 dmesg 驱动占用；用逻辑分析仪查 SDA/SCL；断开怀疑从机；降低速率/上拉；恢复总线发 9 时钟；只扫描需要的地址；边界条件/易错：UU 表示地址已被内核驱动使用，不是坏设备；有些设备/地址扫描会影响系统（如 PMIC/EEPROM）；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **内核模块 insmod 报 invalid module format / vermagic**：可能原因：模块针对的内核版本与运行内核不一致/配置/SMP/预抢占签名差异/安全启动；排查与修复：使用目标机 `/lib/modules/$(uname -r)/build` 头文件重新编译；核对 `uname -r` 与 Makefile；确保 ARCH/CROSS_COMPILE 正确；检查内核配置签名/模块签名要求；边界/易误判：升级内核后必须重编外部模块；容器/chroot 内核与宿主不同；`modinfo` 查看 vermagic。
8. **交叉编译/运行报 Exec format error / GLIBC 不匹配** — 触发条件：架构不匹配（arm64 vs armhf vs riscv64）/libc 版本不兼容/动态库缺失；处理步骤：`uname -m`/`file` 确认目标架构；使用对应交叉编译器（aarch64/armhf/riscv64）；在目标或匹配 sysroot/容器中编译/链接；静态链接或用较旧 GLIBC 构建；注意：树莓派 64-bit 系统需 aarch64；32-bit 需 armhf；Python 扩展/C++ 库需在目标环境验证；先保留原始日志/错误码再修改。
9. **i2c transfer failed: Remote I/O error (EIO) / NACK**：原因地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持；修复确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸；边界条件/易错：5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **串口乱码/无输出**：可能原因：波特率/RX-TX 交叉/GND/电平（3.3V vs 5V/RS232）/console；排查与修复：确认波特率 115200/9600；TX↔RX 交叉且共地；USB-TTL 电平 3.3V；检查是否为 console 输出；示波器看 TX 波形；不要接 RS232 ±12V；边界/易误判：USB-TTL 的 VCC 不要直接给目标板供电导致倒灌；地线未接是常见原因。
11. **ssh: connect to host ... port 22: Connection refused / No route to host** — 触发条件：系统未启动完/网络未配置/IP 变化/SSH 未安装/防火墙/主机名解析；处理步骤：串口 console/HDMI 查看启动与 IP（`ip a`）；确认 Wi-Fi/以太网配置；`ping`/`arp`；路由器查看客户端；检查 ssh 服务与防火墙；使用 mDNS `hostname.local`；注意：首次启动可能需在 HDMI/串口配置 Wi-Fi/用户；不同系统默认无 SSH/默认密码策略；电源不足也会导致网络异常；先保留原始日志/错误码再修改。
12. **系统随机重启/掉盘/USB 设备掉线**：原因供电不足/电源线压降/过热/存储卡损坏/内核驱动；修复换足额电源/短线；查 `dmesg` 欠压/过流/thermal；`vcgencmd get_throttled`；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热；边界条件/易错：外接 USB 硬盘/摄像头/屏幕耗电大；使用带供电 USB HUB；dmesg 是首要诊断点；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| gpioset/gpioget: unknown option / invalid argument | libgpiod v1 与 v2 命令行语法不同（-c/--chip、line=value 等） | 'gpioset --version'/'gpioinfo --version' 确认版本；v2 使用新语法/上下文；参考 '--help'；脚本兼容两种版本或固定依赖 | Debian 12 与 Ubuntu 24 的 libgpiod 版本/工具包可能不同；v2 API 也变化大 |
| i2cdetect: command not found / gpioinfo: command not found | 未安装 i2c-tools/libgpiod 工具包 | 'sudo apt install i2c-tools gpiod'（或系统对应包）；'gpiodetect'/'gpioinfo' 版本确认；使用 Python 库时也要安装依赖 | Debian/Ubuntu 包名 gpiod 含 v1/v2 工具，'gpioset --version' 确认语法；Yocto/Buildroot 可能精简 |
| SPI 传输返回 -1 / 数据全 0xFF 或全 0 | 模式/速率/CS/引脚复用/回环/电平/电源 | 确认 CPOL/CPHA/位宽与 max_speed_hz；CS 拉低有效并上拉；降低速率；短接 MOSI-MISO 回环测试；检查 3.3V 电平与从机供电；逻辑分析仪抓波形 | Linux spidev 默认 max_speed_hz 可能很高；部分从机不支持高速；CS 数量配置错会导致无片选 |
| CAN bus-off / 收不到帧 | 终端电阻缺失/波特率不匹配/收发器/CANH/CANL 接线/共地 | 总线两端各 120Ω；双绞线；确认所有节点波特率一致；共地/隔离；用 CAN 分析仪/'candump -L'；检查 bus-off 计数与重启用 'ip link set can0 type can restart-ms 100' | CAN 不是点对点直接杜邦线；无终端/反射会 bus-off；5V 收发器与 3.3V 逻辑电平注意 |
| SD 卡损坏/EXT4-fs error/只读根文件系统 | 异常断电/劣质卡/供电不足/写入过多卡寿命到 | 备份数据；'fsck'（需卸载/只读）；重新烧录镜像或换卡；使用高质量 endurance SD/SSD/USB 启动；确保电源稳定；避免强制断电 | 树莓派/单板机 SD 卡易损，日志/swap 可关闭或外置；只读根文件系统可提高可靠性 |
| i2cdetect 显示大量 UU / 扫描变慢或总线挂死 | 地址被内核驱动占用（UU）/总线电容过大/某从机拉死 SDA/上拉缺失/时钟拉伸 | 看 dmesg 驱动占用；用逻辑分析仪查 SDA/SCL；断开怀疑从机；降低速率/上拉；恢复总线发 9 时钟；只扫描需要的地址 | UU 表示地址已被内核驱动使用，不是坏设备；有些设备/地址扫描会影响系统（如 PMIC/EEPROM） |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：gpioset/gpioget: unknown option / …；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 Radxa Rock 3A (RK3568) 上落实「gpioset/gpioget: unknown option / …」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易误判：Debian 12 与 Ubuntu 24 的 libgpiod 版本/工具包可能不同；v2 API 也变化大。
- 边界条件：`sudo apt install i2c-tools gpiod`（或系统对应包）；`gpiodetect`/`gpioinfo` 版本确认；使用 Python 库时也要安装依赖。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「gpioset/gpioget: unknown option / …」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「gpioset/gpioget: unknown option / …」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）
- libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)
- Linux pinmux/设备树/工具官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-linux-tools-error-006](./r01-linux-tools-error-006.md)

---

**上一篇**：[Linux pinmux/设备树/工具错误码速查表：SD 卡损坏/EXT4-fs error/](./r01-linux-tools-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具错误码速查表：Permission denied: /d](./r01-linux-tools-error-003.md)
