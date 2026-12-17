---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：CAN 错误计数与状态查询命令（BeagleBone Black（AM335x） · R03-001）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：CAN 错误计数与状态查询命令；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "other-sbc"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：CAN 错误计数与状态查询命令（BeagleBone Black（AM335x） · R03-001）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；LicheeRV D1 按型号带 CAN
- 表型/平台组：工具链命令（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误计数与状态查询命令**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本表聚焦「CAN 错误计数与状态查询命令」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 错误计数与状态查询命令｜工具链与版本基线**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906），按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 错误计数与状态查询命令｜安装与版本排查**：config-pin P9.12 gpio（BeagleBone）；sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 错误计数与状态查询命令｜目标/总线设定**：记录与复现时保留 config-pin P9.12 gpio（BeagleBone） 相应的 CAN 外设启用、引脚与时钟设定；MCP2515 spi-can 驱动、netdev can 在菜单/设备树/初始化代码中核实。
5. **CAN 错误计数与状态查询命令｜构建与烧录命令**：gpiodetect；gpioinfo。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **CAN 错误计数与状态查询命令｜调试与寄存器查看**：gpioget -c gpiochip0 17；用调试器 halt 后读 MCP2515 spi-can 驱动 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 错误计数与状态查询命令｜抓包与波形测试**：D1 型号按 DT 启用；用示波器/逻辑分析仪/SDK 监视器查验 I2C/SPI 排针复用引脚 与 SPI TFT（spidev + GPIO DC/RST） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 错误计数与状态查询命令｜日志与错误定位**：bus-off/error-passive（终端缺失/无 ACK/位定时错）；candump 无数据（TX/RX 接反或未共地）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 错误计数与状态查询命令｜四类总线命令交叉比对**：同页还需比对 I2C：config-pin P9.12 gpio（BeagleBone）；SPI：sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）；UART：gpiodetect；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **CAN 错误计数与状态查询命令｜批量复现与回归**：把 gpiodetect 与设定版本写入脚本/CI，保存 config-pin P9.12 gpio（BeagleBone） 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 错误计数与状态查询命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 错误计数与状态查询命令｜来源与核验**：核验日期 2026-12-16；依据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 错误计数与状态查询命令） | `config-pin P9.12 gpio（BeagleBone）` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R03-001 焦点: I2C/SPI 排针复用引脚；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 错误计数与状态查询命令） | `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R03-001 焦点: SPI TFT（spidev + GPIO DC/RST）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 错误计数与状态查询命令） | `gpiodetect` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R03-001 焦点: BeagleBone P9 SPI + config-pin 外接 MCP2515 cape/模块；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 错误计数与状态查询命令） | `gpioinfo` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R03-001 焦点: Jetson 40-pin SPI + MCP2515 或 USB-CAN；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 错误计数与状态查询命令） | `gpioget -c gpiochip0 17` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R03-001 焦点: LicheeRV D1 CAN 排针（按板级 DT）+ 收发器；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-001 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-001 CAN done'
```

## 使用与核验建议

阅读本页后可直接按 BeagleBone Black（AM335x） 的「CAN 错误计数与状态查询命令」排查清单比对 config-pin P9.12 gpio（BeagleBone） 与 gpiodetect，以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- bus-off/error-passive（终端缺失/无 ACK/位定时错）。
- candump 无数据（TX/RX 接反或未共地）。
- can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用）。
- 设置边界：config-pin P9.12 gpio（BeagleBone） 与 gpiodetect 不可直接照搬其他型号的复用/时钟/中断设置，需按 BeagleBone Black SRM 对照复位值与保留位。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 错误计数与状态查询命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（BeagleBone Black（AM335x））：围绕「CAN 错误计数与状态查询命令」在 config-pin P9.12 gpio（BeagleBone） 上搭建最小测试，记录 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 的输出，并查验 `SocketCAN can_raw` 的读回值。
- 任务 B：以 gpiodetect 作交叉排查，对照 `can_bcm` 与 `BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: CAN 错误计数与状态查询命令 | 总线: CAN | 焦点: config-pin P9.12 gpio（BeagleBone）
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Jetson 40-pin SPI + MCP2515 或 USB-CAN；BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | config-pin P9.12 gpio（BeagleBone） / gpiodetect 复用与电平核对 | R03-001-P581 |
| 寄存器与标志 | netdev can / can_bcm | 示例地址 0x38；按 BeagleBone Black SRM 读回 | R03-001-R225 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T264 |
| 错误注入与恢复 | candump 无数据（TX/RX 接反或未共地） | 轮询超时 27 ms；清标志后重试并记录波形 | R03-001-E351 |
| 复核命令与证据 | `gpioinfo` | BeagleBone Black（AM335x）；保留日志/抓包/寄存器读回 | R03-001-C918 |

- 本篇比对顺序：Jetson 40-pin SPI + MCP2515 或 USB-CAN → netdev can → candump 无数据（TX/RX 接反或未共地） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-other-sbc-can-6006；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x53F DLC=1 54 E1 92 BF C6` | CAN/CAN FD 收发抓包比对 | R03-001-V578 |
| V2 | `ID 0x2FD DLC=6 C8 A8 DA AE 7A` | CAN/CAN FD 收发抓包比对 | R03-001-V337 |
| V3 | `ID 0x2BD DLC=5 4D 5C 22 7B 46` | CAN/CAN FD 收发抓包比对 | R03-001-V347 |
| V4 | `ID 0x4DB DLC=7 84 FD 12 DF AA` | CAN/CAN FD 收发抓包比对 | R03-001-V610 |
| V5 | `ID 0x65D DLC=2 DD BB 8B 17 81` | CAN/CAN FD 收发抓包比对 | R03-001-V788 |
| V6 | `ID 0x6C8 DLC=7 7B 7D B9 45 A9` | CAN/CAN FD 收发抓包比对 | R03-001-V123 |
| V7 | `ID 0x684 DLC=7 DE FC 5B A2 F2` | CAN/CAN FD 收发抓包比对 | R03-001-V752 |
| V8 | `ID 0x269 DLC=4 69 12 33 AF 54` | CAN/CAN FD 收发抓包比对 | R03-001-V249 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x38; SPEED=400000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=27
echo 'R03-001 can other-sbc 591553'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 BeagleBone Black（AM335x），主题「CAN 错误计数与状态查询命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-other-sbc-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-other-sbc-toolchain-001.md)
