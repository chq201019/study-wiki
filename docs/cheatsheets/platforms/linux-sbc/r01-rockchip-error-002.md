---
title: "RK3568/RK3566/RK3588 错误码速查表：dtc: command not found / dtoverlay…（Orange Pi 3B (RK3566)）"
description: "RK3568/RK3566/RK3588 错误码速查表：dtc: command not found / dtoverlay…；适用 Orange Pi 3B (RK3566) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Orange Pi 3B (RK3566) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# RK3568/RK3566/RK3588 错误码速查表：dtc: command not found / dtoverlay…（Orange Pi 3B (RK3566)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Orange Pi 3B (RK3566)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3B (RK3566)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **dtc: command not found / dtoverlay: Error applying overlay**：可能原因：未安装 device-tree-compiler/overlay 名称路径错误/内核版本不匹配/参数错误；排查与修复：安装 `device-tree-compiler`；`dtoverlay -h <name>` 查参数；确认 `/boot/firmware/overlays` 存在对应 dtbo；检查 config.txt 语法；升级系统/固件；dmesg 看错误；边界/易误判：Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定。
2. **can0: error -ENODEV / ip link set can0 报错** — 触发条件：CAN 控制器驱动未加载/overlay 未配置/SPI CAN HAT 未识别/内核模块缺失；处理步骤：确认设备树 overlay（如 mcp2515-can0）与中断/振荡器频率；`dmesg | grep -i can/mcp2515`；`lsmod` 查驱动；加载模块；检查 SPI 接线/供电；核对总线设备；注意：MCP2515 需要正确晶振频率配置（8/16MHz），overlay 参数错会 probe 失败；CAN 收发器供电；先保留原始日志/错误码再修改。
3. **系统随机重启/掉盘/USB 设备掉线**：原因供电不足/电源线压降/过热/存储卡损坏/内核驱动；修复换足额电源/短线；查 `dmesg` 欠压/过流/thermal；`vcgencmd get_throttled`；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热；边界条件/易错：外接 USB 硬盘/摄像头/屏幕耗电大；使用带供电 USB HUB；dmesg 是首要诊断点；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **rkdeveloptool / sunxi-fel 检测不到设备**：可能原因：未进入 Maskrom/FEL 模式/USB 驱动/权限/线缆/OTG 口；排查与修复：按板卡说明进入 Maskrom（按键+上电）或 FEL；换 USB 数据线/OTG 口；Linux udev 权限/驱动；`lsusb` 查设备；D1/全志工具不同；核对板卡烧录文档；边界/易误判：RK 板卡 Maskrom 按键位置/上电时序不同；Loader/镜像必须匹配板卡 DDR/存储；FEL 模式与正常启动不同。
5. **I2C/SPI 外设驱动 probe 失败** — 触发条件：设备树 clock/reset/中断/供电/pinctrl 缺失或错误/驱动未编入内核；处理步骤：`dmesg | grep -i <driver>` 查 probe 错误；核对 dts 节点 compatible/reg/interrupts/clocks/pinctrl/status；确认驱动=`y`/模块；检查硬件供电与复位脚；注意：设备树节点虽写但时钟/复位未使能会 probe 失败；厂商内核与主线驱动绑定/属性名可能不同；先保留原始日志/错误码再修改。
6. **ssh: connect to host ... port 22: Connection refused / No route to host**：原因系统未启动完/网络未配置/IP 变化/SSH 未安装/防火墙/主机名解析；修复串口 console/HDMI 查看启动与 IP（`ip a`）；确认 Wi-Fi/以太网配置；`ping`/`arp`；路由器查看客户端；检查 ssh 服务与防火墙；使用 mDNS `hostname.local`；边界条件/易错：首次启动可能需在 HDMI/串口配置 Wi-Fi/用户；不同系统默认无 SSH/默认密码策略；电源不足也会导致网络异常；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **i2c transfer failed: Remote I/O error (EIO) / NACK**：可能原因：地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持；排查与修复：确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸；边界/易误判：5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见。
8. **gpioset/gpioget: unknown option / invalid argument** — 触发条件：libgpiod v1 与 v2 命令行语法不同（-c/--chip、line=value 等）；处理步骤：`gpioset --version`/`gpioinfo --version` 确认版本；v2 使用新语法/上下文；参考 `--help`；脚本兼容两种版本或固定依赖；注意：Debian 12 与 Ubuntu 24 的 libgpiod 版本/工具包可能不同；v2 API 也变化大；先保留原始日志/错误码再修改。
9. **设备树修改后外设仍不可用 / 引脚未复用**：原因实际加载的 dtb 不对/overlay 未生效/status=disabled/驱动缺失/pinctrl 冲突；修复确认 `/proc/device-tree/model` 与启动配置；`dmesg | grep pinctrl/overlay`；查看 `/sys/kernel/debug/pinctrl` 与 `gpioinfo`；核对 dts pinctrl 节点；重新编译 dtb 并部署到正确分区；边界条件/易错：Rockchip/Allwinner 启动配置在 extlinux.conf/uEnv/SPL，改错 dtb 不生效；overlay 路径/名称必须匹配；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **Unable to open /dev/spidev0.0: No such file or directory**：可能原因：SPI 未启用/设备树 overlay 未加载/CS 未配置/内核模块缺失；排查与修复：树莓派在 config.txt 加 `dtparam=spi=on` 并重启；其他板卡确认设备树 spidev/status；`dmesg | grep spi`；查看 `/dev/spidev*`；确认 spidev 驱动编译；边界/易误判：Pi 5 SPI 由 RP1 管理，overlay 名称/参数可能不同；多 CS 需 spi0-1cs/2cs 等 overlay。
11. **CAN bus-off / 收不到帧** — 触发条件：终端电阻缺失/波特率不匹配/收发器/CANH/CANL 接线/共地；处理步骤：总线两端各 120Ω；双绞线；确认所有节点波特率一致；共地/隔离；用 CAN 分析仪/`candump -L`；检查 bus-off 计数与重启用 `ip link set can0 type can restart-ms 100`；注意：CAN 不是点对点直接杜邦线；无终端/反射会 bus-off；5V 收发器与 3.3V 逻辑电平注意；先保留原始日志/错误码再修改。
12. **SPI 传输返回 -1 / 数据全 0xFF 或全 0**：原因模式/速率/CS/引脚复用/回环/电平/电源；修复确认 CPOL/CPHA/位宽与 max_speed_hz；CS 拉低有效并上拉；降低速率；短接 MOSI-MISO 回环测试；检查 3.3V 电平与从机供电；逻辑分析仪抓波形；边界条件/易错：Linux spidev 默认 max_speed_hz 可能很高；部分从机不支持高速；CS 数量配置错会导致无片选；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| dtc: command not found / dtoverlay: Error applying overlay | 未安装 device-tree-compiler/overlay 名称路径错误/内核版本不匹配/参数错误 | 安装 'device-tree-compiler'；'dtoverlay -h <name>' 查参数；确认 '/boot/firmware/overlays' 存在对应 dtbo；检查 config.txt 语法；升级系统/固件；dmesg 看错误 | Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定 |
| can0: error -ENODEV / ip link set can0 报错 | CAN 控制器驱动未加载/overlay 未配置/SPI CAN HAT 未识别/内核模块缺失 | 确认设备树 overlay（如 mcp2515-can0）与中断/振荡器频率；'dmesg \| grep -i can/mcp2515'；'lsmod' 查驱动；加载模块；检查 SPI 接线/供电；核对总线设备 | MCP2515 需要正确晶振频率配置（8/16MHz），overlay 参数错会 probe 失败；CAN 收发器供电 |
| 系统随机重启/掉盘/USB 设备掉线 | 供电不足/电源线压降/过热/存储卡损坏/内核驱动 | 换足额电源/短线；查 'dmesg' 欠压/过流/thermal；'vcgencmd get_throttled'；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热 | 外接 USB 硬盘/摄像头/屏幕耗电大；使用带供电 USB HUB；dmesg 是首要诊断点 |
| rkdeveloptool / sunxi-fel 检测不到设备 | 未进入 Maskrom/FEL 模式/USB 驱动/权限/线缆/OTG 口 | 按板卡说明进入 Maskrom（按键+上电）或 FEL；换 USB 数据线/OTG 口；Linux udev 权限/驱动；'lsusb' 查设备；D1/全志工具不同；核对板卡烧录文档 | RK 板卡 Maskrom 按键位置/上电时序不同；Loader/镜像必须匹配板卡 DDR/存储；FEL 模式与正常启动不同 |
| I2C/SPI 外设驱动 probe 失败 | 设备树 clock/reset/中断/供电/pinctrl 缺失或错误/驱动未编入内核 | 'dmesg \| grep -i <driver>' 查 probe 错误；核对 dts 节点 compatible/reg/interrupts/clocks/pinctrl/status；确认驱动='y'/模块；检查硬件供电与复位脚 | 设备树节点虽写但时钟/复位未使能会 probe 失败；厂商内核与主线驱动绑定/属性名可能不同 |
| ssh: connect to host ... port 22: Connection refused / No route to host | 系统未启动完/网络未配置/IP 变化/SSH 未安装/防火墙/主机名解析 | 串口 console/HDMI 查看启动与 IP（'ip a'）；确认 Wi-Fi/以太网配置；'ping'/'arp'；路由器查看客户端；检查 ssh 服务与防火墙；使用 mDNS 'hostname.local' | 首次启动可能需在 HDMI/串口配置 Wi-Fi/用户；不同系统默认无 SSH/默认密码策略；电源不足也会导致网络异常 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：dtc: command not found / dtoverlay…；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：RK3568/RK3566/RK3588 的「dtc: command not found / dtoverlay…」往往牵涉时钟、复用与电平三处约束，Orange Pi 3B (RK3566) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易误判：Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定。
- 边界条件：确认设备树 overlay（如 mcp2515-can0）与中断/振荡器频率；`dmesg | grep -i can/mcp2515`；`lsmod` 查驱动；加载模块；检查 SPI 接线/供电；核对总线设备。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「dtc: command not found / dtoverlay…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「dtc: command not found / dtoverlay…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-rockchip-error-007](./r01-rockchip-error-007.md)

---

**上一篇**：[RK3568/RK3566/RK3588 错误码速查表：SPI 传输返回 -1 / 数据全 0x](./r01-rockchip-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 错误码速查表：i2cdetect: command n](./r01-rockchip-error-003.md)
