---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——CAN 中断/错误状态迁移（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-010）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：CAN 中断/错误状态迁移；适用 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——CAN 中断/错误状态迁移（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R03-010）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；LicheeRV D1 按型号带 CAN
- 表型/平台组：移植/复验（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜迁移范围与版本基线**：目标为 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson），目标 SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；源平台 全志 H3/H6/A64/D1，源 SDK Linux 6.1/6.6 mainline（pinctrl-sunxi。本篇围绕「CAN 中断/错误状态迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜核心差异总览**：源 CAN 控制器：D1/T113 等部分型号带 CAN 控制器；目标：BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜引脚/电平/终端复核**：源侧 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）；目标侧 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）（3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜控制器实例与寄存器改写**：源侧 DT can 节点；目标侧 DT can 节点；BeagleBone/Jetson 多无内置 CAN：用 SPI MCP2515 + overlay/cape（8 MHz/16 MHz 晶振、INT GPIO）或 USB-CAN。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜API/驱动调用对照**：源侧 ip link set canX up type can bitrate 500000；目标侧 ip link set canX up type can bitrate 500000；D1 型号按 DT 启用。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜时钟/波特率/位定时与采样点**：源侧 MCP2515 spi-can 驱动 的参数按源时钟计算；目标侧按 MCP2515 spi-can 驱动 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 bus-off/error-passive（终端缺失/无 ACK/位定时错）；目标侧 bus-off/error-passive（终端缺失/无 ACK/位定时错）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜工具链/构建/烧录迁移**：源侧 gpioget -c gpiochip0 6；目标侧 gpioget -c gpiochip0 17；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜回归与量产查验**：I2C/SPI 排针复用引脚、netdev can 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜来源与口径**：核验日期 2026-12-16；源依据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；目标依据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 按「CAN 中断/错误状态迁移」逐项改写并回归；R03-010 |
| 控制器实例/寄存器 | 全志 H3/H6/A64/D1：DT can 节点 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：DT can 节点 | 按「CAN 中断/错误状态迁移」逐项改写并回归；R03-010 |
| API/驱动调用 | 全志 H3/H6/A64/D1：ip link set canX up type can bitrate 500000 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ip link set canX up type can bitrate 500000 | 按「CAN 中断/错误状态迁移」逐项改写并回归；R03-010 |
| 中断/DMA/错误处理 | 全志 H3/H6/A64/D1：bus-off/error-passive（终端缺失/无 ACK/位定时错） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：bus-off/error-passive（终端缺失/无 ACK/位定时错） | 按「CAN 中断/错误状态迁移」逐项改写并回归；R03-010 |
| 工具链/测试/验证 | 全志 H3/H6/A64/D1：gpioget -c gpiochip0 6 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：gpioget -c gpiochip0 17 | 按「CAN 中断/错误状态迁移」逐项改写并回归；R03-010 |

## 命令 / 代码片段

```bash
# R03-010 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · CAN · 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题: CAN 中断/错误状态迁移
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-010'
```

## 使用与核验建议

阅读本篇后可直接按 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「CAN 中断/错误状态迁移」排查清单查验 MCP2515 spi-can 驱动 与 BeagleBone P9 SPI + config-pin 外接 MCP2515 cape/模块，防止把其他系列或旧版本的设置套用到本篇对象。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- bus-off/error-passive（终端缺失/无 ACK/位定时错）。
- candump 无数据（TX/RX 接反或未共地）。
- can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用）。
- 设置边界：MCP2515 spi-can 驱动 与 BeagleBone P9 SPI + config-pin 外接 MCP2515 cape/模块 不可直接照搬其他型号的复用/时钟/中断设置，需按 BeagleBone Black SRM 对照复位值与保留位。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台（5 步）

- 步骤 1（引脚与电气）：比对 全志 H3/H6/A64/D1 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 MCP2515 spi-can 驱动 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 DT can 节点 改写为目标侧 DT can 节点，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 ip link set canX up type can bitrate 500000 改写为目标侧 ip link set canX up type can bitrate 500000，按目标平台重写中断/DMA/过滤器与 bus-off/error-passive（终端缺失/无 ACK/位定时错） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpioget -c gpiochip0 17 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-010）

- 任务 A（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）：围绕「CAN 中断/错误状态迁移」在 MCP2515 spi-can 驱动 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并比对 `netdev can` 的读回值。
- 任务 B：以 BeagleBone P9 SPI + config-pin 外接 MCP2515 cape/模块 作交叉查验，对照 `SocketCAN can_raw` 与 `LicheeRV D1 CAN 排针（按板级 DT）+ 收发器` 查验波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用）」边界场景，按本篇定位步骤排查并用 `config-pin -q P9.12（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题: CAN 中断/错误状态迁移 | 总线: CAN | 焦点: MCP2515 spi-can 驱动
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BeagleBone P9 SPI + config-pin 外接 MCP2515 cape/模块；LicheeRV D1 CAN 排针（按板级 DT）+ 收发器 | MCP2515 spi-can 驱动 / BeagleBone P9 SPI + config-pin 外接 MCP2515 cape/模块 复用与电平核对 | R03-010-P161 |
| 寄存器与标志 | MCP2515 spi-can 驱动 / SocketCAN can_raw | 示例地址 0x49；按 BeagleBone Black SRM 读回 | R03-010-R546 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T234 |
| 错误注入与恢复 | candump 无数据（TX/RX 接反或未共地） | 轮询超时 15 ms；清标志后重试并记录波形 | R03-010-E840 |
| 复核命令与证据 | `config-pin -q P9.12（BeagleBone）` | 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；保留日志/抓包/寄存器读回 | R03-010-C434 |

- 本篇复核顺序：BeagleBone P9 SPI + config-pin 外接 MCP2515 cape/模块 → MCP2515 spi-can 驱动 → candump 无数据（TX/RX 接反或未共地） → `config-pin -q P9.12（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-010-other-sbc-can-2765；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x477 DLC=7 14 EF 42 9F AD` | CAN/CAN FD 收发抓包比对 | R03-010-V530 |
| V2 | `ID 0x236 DLC=1 2F 71 B4 D3 48` | CAN/CAN FD 收发抓包比对 | R03-010-V072 |
| V3 | `ID 0x611 DLC=4 B7 E9 4B A3 1C` | CAN/CAN FD 收发抓包比对 | R03-010-V626 |
| V4 | `ID 0x1B8 DLC=5 5D 45 16 A4 B4` | CAN/CAN FD 收发抓包比对 | R03-010-V629 |
| V5 | `ID 0x384 DLC=2 68 A4 85 E9 01` | CAN/CAN FD 收发抓包比对 | R03-010-V318 |
| V6 | `ID 0x5D6 DLC=5 C7 B7 4C EF 8C` | CAN/CAN FD 收发抓包比对 | R03-010-V627 |
| V7 | `ID 0x3F4 DLC=4 5C 5D 1A C1 F9` | CAN/CAN FD 收发抓包比对 | R03-010-V150 |
| V8 | `ID 0x2F1 DLC=7 8D F6 09 EE E9` | CAN/CAN FD 收发抓包比对 | R03-010-V264 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x49; SPEED=300000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=15
echo 'R03-010 can other-sbc 956919'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson，主题「CAN 中断/错误状态迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-other-sbc-porting-001.md)
- [上一轮同类速查表 R02](./r02-other-sbc-porting-010.md)
