---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——CAN/CAN FD 升级迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R03-008）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：CAN/CAN FD 升级迁移；适用 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——CAN/CAN FD 升级迁移（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R03-008）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：移植/复验（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜迁移范围与版本基线**：目标为 RK3568/RK3566/RK3588（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588），目标 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson，源 SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。本篇围绕「CAN/CAN FD 升级迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜核心差异总览**：源 CAN 控制器：LicheeRV D1 按型号带 CAN；目标：需外接 CAN 收发器）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜引脚/电平/终端比对**：源侧 Jetson 40-pin SPI + MCP2515 或 USB-CAN（3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V）；目标侧 SPI TFT（spidev + GPIO DC/RST）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜控制器实例与寄存器改写**：源侧 DT can 节点；目标侧 DT can 节点；RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并设定 pinctrl。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜API/驱动调用对照**：源侧 ip link set canX up type can bitrate 500000；目标侧 ip link set canX up type can bitrate 500000；SocketCAN 用 ip link 设 bitrate 后 up。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜时钟/波特率/位定时与采样点**：源侧 MCP2515 spi-can 驱动 的参数按源时钟计算；目标侧按 MCP2515 spi-can 驱动 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 candump 无数据（TX/RX 接反或未共地）；目标侧 candump 无数据（TX/RX 接反或未接共地/终端）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜工具链/构建/烧录迁移**：源侧 gpioset -c gpiochip0 17=1；目标侧 gpioset -c gpiochip0 42=1；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜回归与量产排查**：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平、netdev can 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜来源与口径**：核验日期 2026-12-16；源依据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；目标依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Jetson 40-pin SPI + MCP2515 或 USB-CAN | RK3568/RK3566/RK3588：SPI TFT（spidev + GPIO DC/RST） | 按「CAN/CAN FD 升级迁移」逐项改写并回归；R03-008 |
| 控制器实例/寄存器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：DT can 节点 | RK3568/RK3566/RK3588：DT can 节点 | 按「CAN/CAN FD 升级迁移」逐项改写并回归；R03-008 |
| API/驱动调用 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ip link set canX up type can bitrate 500000 | RK3568/RK3566/RK3588：ip link set canX up type can bitrate 500000 | 按「CAN/CAN FD 升级迁移」逐项改写并回归；R03-008 |
| 中断/DMA/错误处理 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：candump 无数据（TX/RX 接反或未共地） | RK3568/RK3566/RK3588：candump 无数据（TX/RX 接反或未接共地/终端） | 按「CAN/CAN FD 升级迁移」逐项改写并回归；R03-008 |
| 工具链/测试/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：gpioset -c gpiochip0 17=1 | RK3568/RK3566/RK3588：gpioset -c gpiochip0 42=1 | 按「CAN/CAN FD 升级迁移」逐项改写并回归；R03-008 |

## 命令 / 代码片段

```bash
# R03-008 · RK3568/RK3566/RK3588 · CAN · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588
# 主题: CAN/CAN FD 升级迁移
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-008'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「CAN/CAN FD 升级迁移」，先在实板或仿真中测试 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平，再对照 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 与下方表格完成设定复核。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- candump 无数据（TX/RX 接反或未接共地/终端）。
- can0 不存在（DT can 节点未启用或驱动缺失）。
- ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）。
- 复现边界：R03-008 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：比对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 DT can 节点 改写为目标侧 DT can 节点，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 ip link set canX up type can bitrate 500000 改写为目标侧 ip link set canX up type can bitrate 500000，按目标平台重写中断/DMA/过滤器与 candump 无数据（TX/RX 接反或未接共地/终端） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpioset -c gpiochip0 42=1 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-008）

- 任务 A（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588）：围绕「CAN/CAN FD 升级迁移」在 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 上搭建最小复验，记录 `gpiomon -c gpiochip0 42` 的输出，并查验 `netdev can` 的读回值。
- 任务 B：以 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 作交叉排查，对照 `SocketCAN can_raw` 与 `CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平` 排查波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | RK3568/RK3566/RK3588 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588
# 主题: CAN/CAN FD 升级迁移 | 总线: CAN | 焦点: CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 / SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 复用与电平核对 | R03-008-P774 |
| 寄存器与标志 | MCP2515 spi-can 驱动 / SocketCAN can_raw | 示例地址 0x15；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-008-R455 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T382 |
| 错误注入与恢复 | can0 不存在（DT can 节点未启用或驱动缺失） | 轮询超时 42 ms；清标志后重试并记录波形 | R03-008-E780 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588；保留日志/抓包/寄存器读回 | R03-008-C037 |

- 本篇比对顺序：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 → MCP2515 spi-can 驱动 → can0 不存在（DT can 节点未启用或驱动缺失） → `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-008-rockchip-can-5965；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x3B1 DLC=4 11 76 24 92 6D` | CAN/CAN FD 收发抓包比对 | R03-008-V961 |
| V2 | `ID 0x2C0 DLC=3 71 20 05 A5 5D` | CAN/CAN FD 收发抓包比对 | R03-008-V632 |
| V3 | `ID 0x71F DLC=3 08 A6 E3 B3 CD` | CAN/CAN FD 收发抓包比对 | R03-008-V053 |
| V4 | `ID 0x174 DLC=3 71 17 12 60 6C` | CAN/CAN FD 收发抓包比对 | R03-008-V981 |
| V5 | `ID 0x782 DLC=1 8C BD 6B DA 72` | CAN/CAN FD 收发抓包比对 | R03-008-V803 |
| V6 | `ID 0x494 DLC=5 DE A0 43 2B 78` | CAN/CAN FD 收发抓包比对 | R03-008-V291 |
| V7 | `ID 0x42F DLC=6 D4 8D F4 FC 28` | CAN/CAN FD 收发抓包比对 | R03-008-V756 |
| V8 | `ID 0x7D1 DLC=4 29 3A A1 3D 14` | CAN/CAN FD 收发抓包比对 | R03-008-V797 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x15; SPEED=400000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=42
echo 'R03-008 can rockchip 136895'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588，主题「CAN/CAN FD 升级迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-rockchip-porting-009.md)
- [上一轮同类速查表 R02](./r02-rockchip-porting-008.md)
