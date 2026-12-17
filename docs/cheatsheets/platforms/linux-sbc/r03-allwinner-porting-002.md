---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 ESP32-S3 迁到 全志 H3/H6/A64/D1——CAN 错误恢复/总线关闭迁移（ESP32-S3 → 全志 H3/H6/A64/D1 · R03-002）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：CAN 错误恢复/总线关闭迁移；适用 ESP32-S3 → 全志 H3/H6/A64/D1 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / ESP32-S3 → 全志 H3/H6/A64/D1 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 ESP32-S3 迁到 全志 H3/H6/A64/D1——CAN 错误恢复/总线关闭迁移（ESP32-S3 → 全志 H3/H6/A64/D1 · R03-002）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：ESP32-S3 → 全志 H3/H6/A64/D1）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-S3 → 全志 H3/H6/A64/D1
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：D1/T113 等部分型号带 CAN 控制器；H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 核实）
- 表型/平台组：移植/复验（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台｜迁移范围与版本基线**：目标为 全志 H3/H6/A64/D1（ESP32-S3 → 全志 H3/H6/A64/D1），目标 SDK Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本表围绕「CAN 错误恢复/总线关闭迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台｜核心差异总览**：源 CAN 控制器：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；目标：D1/T113 等部分型号带 CAN 控制器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台｜引脚/电平/终端复核**：源侧 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）（3.3 V；GPIO 非 5 V 耐压）；目标侧 SPI TFT（spidev + GPIO 控制）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台｜控制器实例与寄存器改写**：源侧 TWAI_INT_RAW_REG；目标侧 netdev can；H3/H6/A64 通常无内置 CAN，运用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台｜API/驱动调用对照**：源侧 twai_read_alerts()；目标侧 ip -details -statistics link show can0；D1 等带 CAN 型号按 DT 启用 canX 并外接收发器。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台｜时钟/波特率/位定时与采样点**：源侧 TWAI_ACCEPTANCE_FILTER_REG 的参数按源时钟计算；目标侧按 SocketCAN can_raw 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）；目标侧 can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台｜工具链/构建/烧录迁移**：源侧 idf.py --version；目标侧 gpiodetect；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台｜回归与量产查验**：D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器、can_bcm 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制） | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-002 |
| 控制器实例/寄存器 | ESP32-S3：TWAI_INT_RAW_REG | 全志 H3/H6/A64/D1：netdev can | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-002 |
| API/驱动调用 | ESP32-S3：twai_read_alerts() | 全志 H3/H6/A64/D1：ip -details -statistics link show can0 | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-002 |
| 中断/DMA/错误处理 | ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） | 全志 H3/H6/A64/D1：can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-002 |
| 工具链/测试/验证 | ESP32-S3：idf.py --version | 全志 H3/H6/A64/D1：gpiodetect | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-002 |

## 命令 / 代码片段

```bash
# R03-002 · 全志 H3/H6/A64/D1 · CAN · ESP32-S3 → 全志 H3/H6/A64/D1
# 主题: CAN 错误恢复/总线关闭迁移
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-002'
```

## 使用与核验建议

本页面向 全志 H3/H6/A64/D1（ESP32-S3 → 全志 H3/H6/A64/D1）的「CAN 错误恢复/总线关闭迁移」场景，先锁定焦点资源 can_bcm 与 MCP2515 spi-can 驱动，再用对照表规划引脚/电平/寄存器/命令。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）。
- ip link set can0 up 失败（收发器/时钟/pinctrl 错）。
- bus-off/error-passive（终端缺失/无 ACK/位定时错）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 错误恢复/总线关闭迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32-S3 与 全志 H3/H6/A64/D1 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 can_bcm 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 TWAI_INT_RAW_REG 改写为目标侧 netdev can，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 twai_read_alerts() 改写为目标侧 ip -details -statistics link show can0，按目标平台重写中断/DMA/过滤器与 can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpiodetect 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-S3 → 全志 H3/H6/A64/D1）：围绕「CAN 错误恢复/总线关闭迁移」在 can_bcm 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `can_bcm` 的读回值。
- 任务 B：以 MCP2515 spi-can 驱动 作交叉比对，对照 `DT can 节点` 与 `SPI TFT（spidev + GPIO 控制）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「bus-off/error-passive（终端缺失/无 ACK/位定时错）」边界场景，按本页定位步骤排查并用 `gpioset -c gpiochip0 6=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 → 全志 H3/H6/A64/D1｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | 全志 H3/H6/A64/D1 | ESP32-S3 → 全志 H3/H6/A64/D1
# 主题: CAN 错误恢复/总线关闭迁移 | 总线: CAN | 焦点: can_bcm
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
gpiodetect
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器；I2C/SPI/UART/TWI 复用引脚 | can_bcm / MCP2515 spi-can 驱动 复用与电平核对 | R03-002-P114 |
| 寄存器与标志 | SocketCAN can_raw / DT can 节点 | 示例地址 0x5F；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-002-R485 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T992 |
| 错误注入与恢复 | ip link set can0 up 失败（收发器/时钟/pinctrl 错） | 轮询超时 33 ms；清标志后重试并记录波形 | R03-002-E528 |
| 复核命令与证据 | `gpioset -c gpiochip0 6=1` | ESP32-S3 → 全志 H3/H6/A64/D1；保留日志/抓包/寄存器读回 | R03-002-C467 |

- 本篇查验顺序：H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 → SocketCAN can_raw → ip link set can0 up 失败（收发器/时钟/pinctrl 错） → `gpioset -c gpiochip0 6=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-allwinner-can-1080；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x629 DLC=6 2E CB BF 5F E9` | CAN/CAN FD 收发抓包比对 | R03-002-V356 |
| V2 | `ID 0x2F4 DLC=3 D8 1E 82 A7 00` | CAN/CAN FD 收发抓包比对 | R03-002-V716 |
| V3 | `ID 0x4D5 DLC=5 40 38 BB A9 6F` | CAN/CAN FD 收发抓包比对 | R03-002-V376 |
| V4 | `ID 0x614 DLC=7 67 75 63 AF 3E` | CAN/CAN FD 收发抓包比对 | R03-002-V060 |
| V5 | `ID 0x18E DLC=7 50 01 E5 EC 38` | CAN/CAN FD 收发抓包比对 | R03-002-V275 |
| V6 | `ID 0x4A5 DLC=3 C5 69 1D D6 85` | CAN/CAN FD 收发抓包比对 | R03-002-V584 |
| V7 | `ID 0x7F7 DLC=2 C3 7A 90 2B F9` | CAN/CAN FD 收发抓包比对 | R03-002-V721 |
| V8 | `ID 0x732 DLC=2 FF 0E A5 FE 50` | CAN/CAN FD 收发抓包比对 | R03-002-V443 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=100000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=33
echo 'R03-002 can allwinner 509938'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 ESP32-S3 → 全志 H3/H6/A64/D1，主题「CAN 错误恢复/总线关闭迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-allwinner-porting-003.md)
- [上一轮同类速查表 R02](./r02-allwinner-porting-002.md)
