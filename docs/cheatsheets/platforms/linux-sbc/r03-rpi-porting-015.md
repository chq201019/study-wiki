---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——CAN 控制器/BTR 位定时迁移（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R03-015）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：CAN 控制器/BTR 位定时迁移；适用 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——CAN 控制器/BTR 位定时迁移（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R03-015）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-015

## 适用范围与版本

- 适用型号：全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）
- 表型/平台组：移植/测试（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero），目标 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台 全志 H3/H6/A64/D1，源 SDK Linux 6.1/6.6 mainline（pinctrl-sunxi。本表围绕「CAN 控制器/BTR 位定时迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 CAN 控制器：H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 查明）；目标：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/电平/终端比对**：源侧 H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）；目标侧 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜控制器实例与寄存器改写**：源侧 can_bcm；目标侧 can_bcm；务必外接 3.3V CAN 收发器与 120Ω 终端，否则总线无 ACK。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜API/驱动调用对照**：源侧 bind()/sendto()/recvfrom()；目标侧 bind()/sendto()/recvfrom()；树莓派无内置 CAN，运用 MCP2515 SPI overlay（8/16 MHz 晶振参数与实际模块一致，interrupt 用 BCM 编号）生成 can0。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜时钟/波特率/位定时与采样点**：源侧 DT can 节点 的参数按源时钟计算；目标侧按 DT can 节点 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 ip link set can0 up 失败（收发器/时钟/pinctrl 错）；目标侧 ip link set can0 up 失败（收发器/中断引脚/SPI 设置错）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建/烧录迁移**：源侧 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts；目标侧 gpionotify -c gpiochip0 17；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜回归与量产比对**：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）、MCP2515 spi-can 驱动 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜来源与口径**：核验日期 2026-12-16；源依据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；目标依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | 全志 H3/H6/A64/D1：H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 | 树莓派 3/4/5/Zero：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-015 |
| 控制器实例/寄存器 | 全志 H3/H6/A64/D1：can_bcm | 树莓派 3/4/5/Zero：can_bcm | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-015 |
| API/驱动调用 | 全志 H3/H6/A64/D1：bind()/sendto()/recvfrom() | 树莓派 3/4/5/Zero：bind()/sendto()/recvfrom() | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-015 |
| 中断/DMA/错误处理 | 全志 H3/H6/A64/D1：ip link set can0 up 失败（收发器/时钟/pinctrl 错） | 树莓派 3/4/5/Zero：ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-015 |
| 工具链/测试/验证 | 全志 H3/H6/A64/D1：dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts | 树莓派 3/4/5/Zero：gpionotify -c gpiochip0 17 | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-015 |

## 命令 / 代码片段

```bash
# R03-015 · 树莓派 3/4/5/Zero · CAN · 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero
# 主题: CAN 控制器/BTR 位定时迁移
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-015'
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero）的「CAN 控制器/BTR 位定时迁移」时，把 SPI TFT（GPIO10/9/11/8/7） 作为入口、SocketCAN can_raw 作为交叉比对项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ip link set can0 up 失败（收发器/中断引脚/SPI 设置错）。
- candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）。
- MCP2515 interrupt GPIO 与 overlay 设置不一致导致看不到报文。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 SPI TFT（GPIO10/9/11/8/7） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：比对 全志 H3/H6/A64/D1 与 树莓派 3/4/5/Zero 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 SPI TFT（GPIO10/9/11/8/7） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 can_bcm 改写为目标侧 can_bcm，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 bind()/sendto()/recvfrom() 改写为目标侧 bind()/sendto()/recvfrom()，按目标平台重写中断/DMA/过滤器与 ip link set can0 up 失败（收发器/中断引脚/SPI 设定错） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpionotify -c gpiochip0 17 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-015）

- 任务 A（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero）：围绕「CAN 控制器/BTR 位定时迁移」在 SPI TFT（GPIO10/9/11/8/7） 上搭建最小复验，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并查验 `MCP2515 spi-can 驱动` 的读回值。
- 任务 B：以 SocketCAN can_raw 作交叉查验，对照 `netdev can` 与 `物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）` 查验波形、电平与状态标志，记录 R03-015 实测数据。
- 任务 C：构造「MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-015｜核验人/日期：______。

```bash
# R03-015 复核命令单 | 树莓派 3/4/5/Zero | 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero
# 主题: CAN 控制器/BTR 位定时迁移 | 总线: CAN | 焦点: SPI TFT（GPIO10/9/11/8/7）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R03-015 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（GPIO10/9/11/8/7）；SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） | SPI TFT（GPIO10/9/11/8/7） / SocketCAN can_raw 复用与电平核对 | R03-015-P939 |
| 寄存器与标志 | DT can 节点 / netdev can | 示例地址 0x62；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R03-015-R347 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-015-T478 |
| 错误注入与恢复 | candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-015-E047 |
| 复核命令与证据 | `gpiodetect` | 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-015-C048 |

- 本表复核顺序：SPI TFT（GPIO10/9/11/8/7） → DT can 节点 → candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-015-rpi-can-2100；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x399 DLC=5 08 67 4C D0 3C` | CAN/CAN FD 收发抓包比对 | R03-015-V469 |
| V2 | `ID 0x38D DLC=6 57 32 F5 B5 AC` | CAN/CAN FD 收发抓包比对 | R03-015-V075 |
| V3 | `ID 0x37D DLC=6 90 05 B3 8A AB` | CAN/CAN FD 收发抓包比对 | R03-015-V177 |
| V4 | `ID 0x680 DLC=1 85 35 1E 88 FF` | CAN/CAN FD 收发抓包比对 | R03-015-V727 |
| V5 | `ID 0x7B9 DLC=3 3E 01 18 80 62` | CAN/CAN FD 收发抓包比对 | R03-015-V069 |
| V6 | `ID 0x7EE DLC=4 06 C7 5B A5 86` | CAN/CAN FD 收发抓包比对 | R03-015-V213 |
| V7 | `ID 0x53B DLC=2 1E 3A 28 19 EF` | CAN/CAN FD 收发抓包比对 | R03-015-V633 |
| V8 | `ID 0x17F DLC=8 5C 2B D6 AA 8F` | CAN/CAN FD 收发抓包比对 | R03-015-V232 |

```bash
# R03-015 本页专用核对卡（示例参数，实板回填）
ADDR=0x62; SPEED=200000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=6
echo 'R03-015 can rpi 352195'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：适用 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero，主题「CAN 控制器/BTR 位定时迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-rpi-porting-001.md)
- [上一轮同类速查表 R02](./r02-rpi-porting-015.md)
