---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 全志 H3/H6/A64/D1——CAN 收发器待机/低功耗迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1 · R03-001）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：CAN 收发器待机/低功耗迁移；适用 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 全志 H3/H6/A64/D1——CAN 收发器待机/低功耗迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1 · R03-001）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：D1/T113 等部分型号带 CAN 控制器；H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 校验）
- 表型/平台组：移植/复验（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台｜迁移范围与版本基线**：目标为 全志 H3/H6/A64/D1（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1），目标 SDK Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson，源 SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。本篇围绕「CAN 收发器待机/低功耗迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台｜核心差异总览**：源 CAN 控制器：BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；目标：D1/T113 等部分型号带 CAN 控制器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台｜引脚/电平/终端比对**：源侧 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）（3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V）；目标侧 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台｜控制器实例与寄存器改写**：源侧 DT can 节点；目标侧 DT can 节点；H3/H6/A64 通常无内置 CAN，运用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台｜API/驱动调用对照**：源侧 ip link set canX up type can bitrate 500000；目标侧 ip link set canX up type can bitrate 500000；D1 等带 CAN 型号按 DT 启用 canX 并外接收发器。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台｜时钟/波特率/位定时与采样点**：源侧 MCP2515 spi-can 驱动 的参数按源时钟计算；目标侧按 MCP2515 spi-can 驱动 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用）；目标侧 can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台｜工具链/构建/烧录迁移**：源侧 gpiomon -c gpiochip0 17；目标侧 gpiomon -c gpiochip0 6；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台｜回归与量产比对**：I2C/SPI/UART/TWI 复用引脚、netdev can 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台｜来源与口径**：核验日期 2026-12-16；源根据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；目标根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：DT can 节点 | 全志 H3/H6/A64/D1：DT can 节点 | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ip link set canX up type can bitrate 500000 | 全志 H3/H6/A64/D1：ip link set canX up type can bitrate 500000 | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用） | 全志 H3/H6/A64/D1：can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：gpiomon -c gpiochip0 17 | 全志 H3/H6/A64/D1：gpiomon -c gpiochip0 6 | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```bash
# R03-001 · 全志 H3/H6/A64/D1 · CAN · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1
# 主题: CAN 收发器待机/低功耗迁移
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-001'
```

## 使用与核验建议

本页面向 全志 H3/H6/A64/D1（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1）的「CAN 收发器待机/低功耗迁移」场景，先锁定焦点资源 SPI TFT（spidev + GPIO 控制） 与 can_bcm，再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）。
- ip link set can0 up 失败（收发器/时钟/pinctrl 错）。
- bus-off/error-passive（终端缺失/无 ACK/位定时错）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 收发器待机/低功耗迁移」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：比对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 全志 H3/H6/A64/D1 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 SPI TFT（spidev + GPIO 控制） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 DT can 节点 改写为目标侧 DT can 节点，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 ip link set canX up type can bitrate 500000 改写为目标侧 ip link set canX up type can bitrate 500000，按目标平台重写中断/DMA/过滤器与 can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpiomon -c gpiochip0 6 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1）：围绕「CAN 收发器待机/低功耗迁移」在 SPI TFT（spidev + GPIO 控制） 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 的输出，并查验 `netdev can` 的读回值。
- 任务 B：以 can_bcm 作交叉排查，对照 `SocketCAN can_raw` 与 `PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「bus-off/error-passive（终端缺失/无 ACK/位定时错）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | 全志 H3/H6/A64/D1 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1
# 主题: CAN 收发器待机/低功耗迁移 | 总线: CAN | 焦点: SPI TFT（spidev + GPIO 控制）
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（spidev + GPIO 控制）；H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 | SPI TFT（spidev + GPIO 控制） / can_bcm 复用与电平核对 | R03-001-P724 |
| 寄存器与标志 | MCP2515 spi-can 驱动 / SocketCAN can_raw | 示例地址 0x51；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-001-R284 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T154 |
| 错误注入与恢复 | ip link set can0 up 失败（收发器/时钟/pinctrl 错） | 轮询超时 25 ms；清标志后重试并记录波形 | R03-001-E450 |
| 复核命令与证据 | `ls /sys/class/pwm/` | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1；保留日志/抓包/寄存器读回 | R03-001-C221 |

- 本篇查验顺序：SPI TFT（spidev + GPIO 控制） → MCP2515 spi-can 驱动 → ip link set can0 up 失败（收发器/时钟/pinctrl 错） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-allwinner-can-2811；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x58E DLC=3 D7 E3 B6 60 F7` | CAN/CAN FD 收发抓包比对 | R03-001-V913 |
| V2 | `ID 0x3A9 DLC=2 B3 3B 08 BE 29` | CAN/CAN FD 收发抓包比对 | R03-001-V952 |
| V3 | `ID 0x3A1 DLC=1 95 7F EA B7 63` | CAN/CAN FD 收发抓包比对 | R03-001-V226 |
| V4 | `ID 0x31E DLC=1 E0 4A 7E A4 B4` | CAN/CAN FD 收发抓包比对 | R03-001-V113 |
| V5 | `ID 0x521 DLC=8 0A CE 28 D6 42` | CAN/CAN FD 收发抓包比对 | R03-001-V744 |
| V6 | `ID 0x132 DLC=2 F3 BA 52 E5 95` | CAN/CAN FD 收发抓包比对 | R03-001-V569 |
| V7 | `ID 0x470 DLC=1 D0 EF C9 EC 3D` | CAN/CAN FD 收发抓包比对 | R03-001-V529 |
| V8 | `ID 0x2A7 DLC=1 2C 69 63 08 F5` | CAN/CAN FD 收发抓包比对 | R03-001-V298 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x51; SPEED=400000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=25
echo 'R03-001 can allwinner 783071'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 全志 H3/H6/A64/D1，主题「CAN 收发器待机/低功耗迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-allwinner-porting-002.md)
- [上一轮同类速查表 R02](./r02-allwinner-porting-001.md)
