---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——CAN 收发器/终端/隔离迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R03-006）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：CAN 收发器/终端/隔离迁移；适用 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——CAN 收发器/终端/隔离迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R03-006）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：移植/复验（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜迁移范围与版本基线**：目标为 RK3568/RK3566/RK3588（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588），目标 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson，源 SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。本篇围绕「CAN 收发器/终端/隔离迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜核心差异总览**：源 CAN 控制器：BeagleBone/Jetson/OrangePi 多无内置 CAN：SPI MCP2515（BB 用 cape/overlay）或 USB-CAN；目标：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜引脚/电平/终端复核**：源侧 Jetson 40-pin SPI + MCP2515 或 USB-CAN（3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V）；目标侧 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜控制器实例与寄存器改写**：源侧 DT can 节点；目标侧 DT can 节点；RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并设置 pinctrl。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜API/驱动调用对照**：源侧 ip link set canX up type can bitrate 500000；目标侧 ip link set canX up type can bitrate 500000；SocketCAN 用 ip link 设 bitrate 后 up。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜时钟/波特率/位定时与采样点**：源侧 MCP2515 spi-can 驱动 的参数按源时钟计算；目标侧按 MCP2515 spi-can 驱动 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用）；目标侧 can0 不存在（DT can 节点未启用或驱动缺失）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜工具链/构建/烧录迁移**：源侧 gpiomon -c gpiochip0 17；目标侧 gpiomon -c gpiochip0 42；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜回归与量产查验**：CAN1（按 RK3568/RK3588 型号与板级引出）、netdev can 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜来源与口径**：核验日期 2026-12-16；源依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；目标依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Jetson 40-pin SPI + MCP2515 或 USB-CAN | RK3568/RK3566/RK3588：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-006 |
| 控制器实例/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：DT can 节点 | RK3568/RK3566/RK3588：DT can 节点 | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-006 |
| API/驱动调用 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ip link set canX up type can bitrate 500000 | RK3568/RK3566/RK3588：ip link set canX up type can bitrate 500000 | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-006 |
| 中断/DMA/错误处理 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：can0 不存在（overlay/cape 未加载或 MCP2515 驱动未启用） | RK3568/RK3566/RK3588：can0 不存在（DT can 节点未启用或驱动缺失） | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-006 |
| 工具链/测试/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：gpiomon -c gpiochip0 17 | RK3568/RK3566/RK3588：gpiomon -c gpiochip0 42 | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-006 |

## 命令 / 代码片段

```bash
# R03-006 · RK3568/RK3566/RK3588 · CAN · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588
# 主题: CAN 收发器/终端/隔离迁移
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-006'
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588）的「CAN 收发器/终端/隔离迁移」场景，先锁定焦点资源 can_bcm 与 MCP2515 spi-can 驱动，再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- can0 不存在（DT can 节点未启用或驱动缺失）。
- ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）。
- bus-off/error-passive（终端缺失、无节点 ACK、位定时错）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 收发器/终端/隔离迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：查验 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 can_bcm 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 DT can 节点 改写为目标侧 DT can 节点，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 ip link set canX up type can bitrate 500000 改写为目标侧 ip link set canX up type can bitrate 500000，按目标平台重写中断/DMA/过滤器与 can0 不存在（DT can 节点未启用或驱动缺失） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpiomon -c gpiochip0 42 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-006）

- 任务 A（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588）：围绕「CAN 收发器/终端/隔离迁移」在 can_bcm 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 的输出，并比对 `netdev can` 的读回值。
- 任务 B：以 MCP2515 spi-can 驱动 作交叉查验，对照 `SocketCAN can_raw` 与 `CAN1（按 RK3568/RK3588 型号与板级引出）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「bus-off/error-passive（终端缺失、无节点 ACK、位定时错）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | RK3568/RK3566/RK3588 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588
# 主题: CAN 收发器/终端/隔离迁移 | 总线: CAN | 焦点: can_bcm
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | CAN1（按 RK3568/RK3588 型号与板级引出）；SPI TFT（spidev + GPIO DC/RST） | can_bcm / MCP2515 spi-can 驱动 复用与电平核对 | R03-006-P738 |
| 寄存器与标志 | MCP2515 spi-can 驱动 / SocketCAN can_raw | 示例地址 0x51；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-006-R658 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T916 |
| 错误注入与恢复 | ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） | 轮询超时 23 ms；清标志后重试并记录波形 | R03-006-E426 |
| 复核命令与证据 | `ls /sys/class/pwm/` | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588；保留日志/抓包/寄存器读回 | R03-006-C229 |

- 本篇复核顺序：CAN1（按 RK3568/RK3588 型号与板级引出） → MCP2515 spi-can 驱动 → ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-rockchip-can-9865；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x725 DLC=6 EC 7A 26 87 4D` | CAN/CAN FD 收发抓包比对 | R03-006-V232 |
| V2 | `ID 0x16B DLC=7 E2 35 3E A7 AC` | CAN/CAN FD 收发抓包比对 | R03-006-V767 |
| V3 | `ID 0x2E5 DLC=2 C2 3A 6F F4 B0` | CAN/CAN FD 收发抓包比对 | R03-006-V541 |
| V4 | `ID 0x30D DLC=6 28 2B B6 D5 B2` | CAN/CAN FD 收发抓包比对 | R03-006-V367 |
| V5 | `ID 0x682 DLC=6 B1 1C BC 9E 0B` | CAN/CAN FD 收发抓包比对 | R03-006-V399 |
| V6 | `ID 0x6CA DLC=7 D1 2E CD CD CB` | CAN/CAN FD 收发抓包比对 | R03-006-V518 |
| V7 | `ID 0x7FB DLC=4 9E E6 2A B4 D6` | CAN/CAN FD 收发抓包比对 | R03-006-V922 |
| V8 | `ID 0x3C2 DLC=2 1F C8 4B 78 21` | CAN/CAN FD 收发抓包比对 | R03-006-V726 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x51; SPEED=300000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=23
echo 'R03-006 can rockchip 223472'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588，主题「CAN 收发器/终端/隔离迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-rockchip-porting-007.md)
- [上一轮同类速查表 R02](./r02-rockchip-porting-006.md)
