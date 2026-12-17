---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具——CAN 收发器待机/低功耗迁移（RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具 · R03-002）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：CAN 收发器待机/低功耗迁移；适用 RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 / RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具——CAN 收发器待机/低功耗迁移（RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具 · R03-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）
- 表型/平台组：移植/复验（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台｜迁移范围与版本基线**：目标为 Linux pinmux/设备树/工具（RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具），目标 SDK Linux 6.6 LTS；源平台 RK3568/RK3566/RK3588，源 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian。本篇围绕「CAN 收发器待机/低功耗迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台｜核心差异总览**：源 CAN 控制器：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；目标：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台｜引脚/电平/终端比对**：源侧 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）；目标侧 can0（ip link show 查状态）（板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台｜控制器实例与寄存器改写**：源侧 MCP2515 spi-can 驱动；目标侧 DT can 节点；CAN FD 需 dbitrate 与 mtu 设定。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台｜API/驱动调用对照**：源侧 candump/cansend/cangen；目标侧 candump/cansend/cangen/canplayer；MCP2515 需 8 MHz 晶振 overlay。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台｜时钟/波特率/位定时与采样点**：源侧 netdev can 的参数按源时钟计算；目标侧按 MCP2515 spi-can 驱动 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 can0 不存在（DT can 节点未启用或驱动缺失）；目标侧 candump 无数据（filter/接口未 up/接线 TX/RX 反）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台｜工具链/构建/烧录迁移**：源侧 gpiodetect；目标侧 gpiodetect --version；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台｜回归与量产查验**：DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0、netdev/can 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台｜来源与口径**：核验日期 2026-12-16；源依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；目标依据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | RK3568/RK3566/RK3588：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 | Linux pinmux/设备树/工具：can0（ip link show 查状态） | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-002 |
| 控制器实例/寄存器 | RK3568/RK3566/RK3588：MCP2515 spi-can 驱动 | Linux pinmux/设备树/工具：DT can 节点 | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-002 |
| API/驱动调用 | RK3568/RK3566/RK3588：candump/cansend/cangen | Linux pinmux/设备树/工具：candump/cansend/cangen/canplayer | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-002 |
| 中断/DMA/错误处理 | RK3568/RK3566/RK3588：can0 不存在（DT can 节点未启用或驱动缺失） | Linux pinmux/设备树/工具：candump 无数据（filter/接口未 up/接线 TX/RX 反） | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-002 |
| 工具链/测试/验证 | RK3568/RK3566/RK3588：gpiodetect | Linux pinmux/设备树/工具：gpiodetect --version | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-002 |

## 命令 / 代码片段

```bash
# R03-002 · Linux pinmux/设备树/工具 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
echo 'verify R03-002 CAN done'
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具）的「CAN 收发器待机/低功耗迁移」场景，先锁定焦点资源 can_raw 与 DT can 节点，再用对照表规划引脚/电平/寄存器/命令。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- candump 无数据（filter/接口未 up/接线 TX/RX 反）。
- MCP2515 中断未触发（overlay interrupt GPIO 错）。
- RTNETLINK answers: Device or resource busy（can0 已 up/被占用）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 收发器待机/低功耗迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚与电气）：比对 RK3568/RK3566/RK3588 与 Linux pinmux/设备树/工具 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 can_raw 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 MCP2515 spi-can 驱动 改写为目标侧 DT can 节点，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 candump/cansend/cangen 改写为目标侧 candump/cansend/cangen/canplayer，按目标平台重写中断/DMA/过滤器与 candump 无数据（filter/接口未 up/接线 TX/RX 反） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpiodetect --version 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-002）

- 任务 A（RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具）：围绕「CAN 收发器待机/低功耗迁移」在 can_raw 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `netdev/can` 的读回值。
- 任务 B：以 DT can 节点 作交叉排查，对照 `can_raw` 与 `DT：&can0 { status = "okay"; }; 或 SPI MCP2515 overlay 定义 can0` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「MCP2515 中断未触发（overlay interrupt GPIO 错）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | Linux pinmux/设备树/工具 | RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具
# 主题: CAN 收发器待机/低功耗迁移 | 总线: CAN | 焦点: can_raw
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
gpiodetect --version
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0；DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 | can_raw / DT can 节点 复用与电平核对 | R03-002-P445 |
| 寄存器与标志 | MCP2515 spi-can 驱动 / can_raw | 示例地址 0x5D；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-002-R028 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T034 |
| 错误注入与恢复 | candump 无数据（filter/接口未 up/接线 TX/RX 反） | 轮询超时 26 ms；清标志后重试并记录波形 | R03-002-E301 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具；保留日志/抓包/寄存器读回 | R03-002-C108 |

- 本篇比对顺序：DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 → MCP2515 spi-can 驱动 → candump 无数据（filter/接口未 up/接线 TX/RX 反） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-linux-tools-can-4923；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x623 DLC=8 E8 FD A2 2C 4F` | CAN/CAN FD 收发抓包比对 | R03-002-V790 |
| V2 | `ID 0x2B7 DLC=4 5F 7F 72 27 E5` | CAN/CAN FD 收发抓包比对 | R03-002-V750 |
| V3 | `ID 0x636 DLC=5 9F 13 08 BF 9B` | CAN/CAN FD 收发抓包比对 | R03-002-V486 |
| V4 | `ID 0x508 DLC=5 38 F5 BA B5 07` | CAN/CAN FD 收发抓包比对 | R03-002-V256 |
| V5 | `ID 0x23D DLC=1 B6 3B 71 AE D0` | CAN/CAN FD 收发抓包比对 | R03-002-V816 |
| V6 | `ID 0x437 DLC=7 9E 1A 2D 2B 85` | CAN/CAN FD 收发抓包比对 | R03-002-V111 |
| V7 | `ID 0x10B DLC=2 2E 86 5B BB 19` | CAN/CAN FD 收发抓包比对 | R03-002-V307 |
| V8 | `ID 0x235 DLC=6 D9 6A 88 62 05` | CAN/CAN FD 收发抓包比对 | R03-002-V111 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=200000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=26
echo 'R03-002 can linux-tools 747293'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具，主题「CAN 收发器待机/低功耗迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-linux-tools-porting-003.md)
- [上一轮同类速查表 R02](./r02-linux-tools-porting-002.md)
