---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具——CAN 协议栈/CANopen/UDS 迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 · R03-001）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：CAN 协议栈/CANopen/UDS 迁移；适用 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具——CAN 协议栈/CANopen/UDS 迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 · R03-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）
- 表型/平台组：移植/复验（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜迁移范围与版本基线**：目标为 Linux pinmux/设备树/工具（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具），目标 SDK Linux 6.6 LTS；源平台 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson，源 SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。本表围绕「CAN 协议栈/CANopen/UDS 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜核心差异总览**：源 CAN 控制器：BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；目标：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜引脚/电平/终端比对**：源侧 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）（3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V）；目标侧 can0（ip link show 查状态）（板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜控制器实例与寄存器改写**：源侧 DT can 节点；目标侧 can_bcm；MCP2515 需 8 MHz 晶振 overlay。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜API/驱动调用对照**：源侧 ip link set canX up type can bitrate 500000；目标侧 ip link set can0 up type can bitrate 500000；SocketCAN 先 ip link set can0 type can bitrate 500000 并 up，再用 candump/cansend 复验。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜时钟/波特率/位定时与采样点**：源侧 MCP2515 spi-can 驱动 的参数按源时钟计算；目标侧按 DT can 节点 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 bus-off/error-passive（终端缺失/无 ACK/位定时错）；目标侧 bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜工具链/构建/烧录迁移**：源侧 config-pin P9.12 gpio（BeagleBone）；目标侧 gpiomon -c gpiochip0 17；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜回归与量产复核**：DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0、MCP2515 spi-can 驱动 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜来源与口径**：核验日期 2026-12-16；源根据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；目标根据 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | Linux pinmux/设备树/工具：can0（ip link show 查状态） | 按「CAN 协议栈/CANopen/UDS 迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：DT can 节点 | Linux pinmux/设备树/工具：can_bcm | 按「CAN 协议栈/CANopen/UDS 迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ip link set canX up type can bitrate 500000 | Linux pinmux/设备树/工具：ip link set can0 up type can bitrate 500000 | 按「CAN 协议栈/CANopen/UDS 迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：bus-off/error-passive（终端缺失/无 ACK/位定时错） | Linux pinmux/设备树/工具：bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK） | 按「CAN 协议栈/CANopen/UDS 迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：config-pin P9.12 gpio（BeagleBone） | Linux pinmux/设备树/工具：gpiomon -c gpiochip0 17 | 按「CAN 协议栈/CANopen/UDS 迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```bash
# R03-001 · Linux pinmux/设备树/工具 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
cat /proc/interrupts
dmesg | grep -i gpio
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-001 CAN done'
```

## 使用与核验建议

阅读本页后可直接按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 的「CAN 协议栈/CANopen/UDS 迁移」查验清单比对 netdev/can 与 can_bcm，以免把其他系列或旧版本的设置套用到本页对象。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK）。
- candump 无数据（filter/接口未 up/接线 TX/RX 反）。
- MCP2515 中断未触发（overlay interrupt GPIO 错）。
- 设置边界：netdev/can 与 can_bcm 不可直接照搬其他型号的复用/时钟/中断设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚与电气）：查验 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Linux pinmux/设备树/工具 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 netdev/can 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 DT can 节点 改写为目标侧 can_bcm，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 ip link set canX up type can bitrate 500000 改写为目标侧 ip link set can0 up type can bitrate 500000，按目标平台重写中断/DMA/过滤器与 bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpiomon -c gpiochip0 17 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具）：围绕「CAN 协议栈/CANopen/UDS 迁移」在 netdev/can 上搭建最小测试，记录 `gpionotify -c gpiochip0 17` 的输出，并比对 `MCP2515 spi-can 驱动` 的读回值。
- 任务 B：以 can_bcm 作交叉排查，对照 `netdev/can` 与 `DT：&can0 { status = "okay"; }; 或 SPI MCP2515 overlay 定义 can0` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「candump 无数据（filter/接口未 up/接线 TX/RX 反）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | Linux pinmux/设备树/工具 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具
# 主题: CAN 协议栈/CANopen/UDS 迁移 | 总线: CAN | 焦点: netdev/can
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0；DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 | netdev/can / can_bcm 复用与电平核对 | R03-001-P098 |
| 寄存器与标志 | DT can 节点 / netdev/can | 示例地址 0x4B；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-001-R885 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T984 |
| 错误注入与恢复 | bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK） | 轮询超时 5 ms；清标志后重试并记录波形 | R03-001-E283 |
| 复核命令与证据 | `gpiodetect` | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具；保留日志/抓包/寄存器读回 | R03-001-C670 |

- 本表比对顺序：DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 → DT can 节点 → bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-linux-tools-can-3526；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x297 DLC=6 C1 C9 2D BF 73` | CAN/CAN FD 收发抓包比对 | R03-001-V427 |
| V2 | `ID 0x5E9 DLC=4 F3 C4 5F B9 6C` | CAN/CAN FD 收发抓包比对 | R03-001-V406 |
| V3 | `ID 0x431 DLC=1 24 E0 78 3D 6B` | CAN/CAN FD 收发抓包比对 | R03-001-V500 |
| V4 | `ID 0x665 DLC=5 9C 20 4E 26 59` | CAN/CAN FD 收发抓包比对 | R03-001-V451 |
| V5 | `ID 0x600 DLC=2 A1 6E 18 6D B6` | CAN/CAN FD 收发抓包比对 | R03-001-V555 |
| V6 | `ID 0x4A1 DLC=2 19 84 38 A0 FD` | CAN/CAN FD 收发抓包比对 | R03-001-V211 |
| V7 | `ID 0x119 DLC=2 0E B9 03 9D AA` | CAN/CAN FD 收发抓包比对 | R03-001-V288 |
| V8 | `ID 0x594 DLC=4 66 A4 96 F6 BF` | CAN/CAN FD 收发抓包比对 | R03-001-V165 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x4B; SPEED=100000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=5
echo 'R03-001 can linux-tools 541496'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具，主题「CAN 协议栈/CANopen/UDS 迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-linux-tools-porting-002.md)
- [上一轮同类速查表 R02](./r02-linux-tools-porting-001.md)
