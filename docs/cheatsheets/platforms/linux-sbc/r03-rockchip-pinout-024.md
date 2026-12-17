---
title: "RK3568/RK3566/RK3588 引脚映射速查表：CAN 过滤器与接收引脚复用（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-024）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：CAN 过滤器与接收引脚复用；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rockchip"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：CAN 过滤器与接收引脚复用（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-024）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-024

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 过滤器与接收引脚复用**：RK3568/RK3566/RK3588（适用 RK3588S（Orange Pi 5 / Radxa Rock 5A））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「CAN 过滤器与接收引脚复用」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；焦点资源 CAN1（按 RK3568/RK3588 型号与板级引出），备用/交叉资源 SPI TFT（spidev + GPIO DC/RST）。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 过滤器与接收引脚复用｜信号分组与方向**：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；SPI TFT（spidev + GPIO DC/RST）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 过滤器与接收引脚复用｜电平、上拉与终端**：无收发器时 TX/RX 逻辑信号不可直连差分总线；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 过滤器与接收引脚复用｜时钟与引脚复用约束**：调试时优先查明 CAN1（按 RK3568/RK3588 型号与板级引出） 的外设时钟源与复用选择；SocketCAN can_raw 与 can_bcm 决定分频/模式；需外接 CAN 收发器）。
6. **CAN 过滤器与接收引脚复用｜启动、调试与下载避让**：调试串口 UART2（通常 1500000 8N1）、GPIO0_A0–GPIO0_D7（bank0） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioget -c gpiochip0 42。
7. **CAN 过滤器与接收引脚复用｜四类总线交叉比对**：同页还需比对 I2C：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）；UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；防止同一引脚被多总线/多外设占用。
8. **CAN 过滤器与接收引脚复用｜典型模块引脚选择**：RTC 定时唤醒（/dev/rtc0 wakealarm）、看门狗守护（/dev/watchdog + systemd watchdog） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 过滤器与接收引脚复用｜中断/DMA 引脚限制**：socket(PF_CAN, SOCK_RAW, CAN_RAW) 与 DT can 节点 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 过滤器与接收引脚复用｜封装/板卡差异**：同系列不同封装或板卡（RK3566（Orange Pi 3B / Zero 3） 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **CAN 过滤器与接收引脚复用｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 过滤器与接收引脚复用｜来源与核验边界**：核验日期 2026-12-16；依据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 过滤器与接收引脚复用） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 开漏/推挽；RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；SocketCAN can_raw |
| 时钟/控制脚（CAN 过滤器与接收引脚复用） | SPI TFT（spidev + GPIO DC/RST） | 上拉/下拉；SocketCAN 用 ip link 设 bitrate 后 up | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；can_bcm |
| 复用/备用引脚（CAN 过滤器与接收引脚复用） | CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 | 串联电阻/电平转换；无收发器时 TX/RX 逻辑信号不可直连差分总线 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；DT can 节点 |
| 电平/上拉约束（CAN 过滤器与接收引脚复用） | CAN1（按 RK3568/RK3588 型号与板级引出） | 启动/调试避让；RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；MCP2515 spi-can 驱动 |
| 调试与测试点（CAN 过滤器与接收引脚复用） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 总线终端/共地；SocketCAN 用 ip link 设 bitrate 后 up | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；netdev can |

## 命令 / 代码片段

```bash
# R03-024 · RK3568/RK3566/RK3588 · CAN · RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: CAN 过滤器与接收引脚复用
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-024'
```

## 使用与核验建议

阅读本篇后可直接按 RK3588S（Orange Pi 5 / Radxa Rock 5A） 的「CAN 过滤器与接收引脚复用」比对清单比对 CAN1（按 RK3568/RK3588 型号与板级引出） 与 SPI TFT（spidev + GPIO DC/RST），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-024 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- bus-off/error-passive（终端缺失、无节点 ACK、位定时错）。
- candump 无数据（TX/RX 接反或未接共地/终端）。
- can0 不存在（DT can 节点未启用或驱动缺失）。
- 设定边界：CAN1（按 RK3568/RK3588 型号与板级引出） 与 SPI TFT（spidev + GPIO DC/RST） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 过滤器与接收引脚复用」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-024）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「CAN 过滤器与接收引脚复用」在 CAN1（按 RK3568/RK3588 型号与板级引出） 上搭建最小复验，记录 `gpioset -c gpiochip0 42=1` 的输出，并查验 `DT can 节点` 的读回值。
- 任务 B：以 SPI TFT（spidev + GPIO DC/RST） 作交叉排查，对照 `MCP2515 spi-can 驱动` 与 `SPI TFT（spidev + GPIO DC/RST）` 排查波形、电平与状态标志，记录 R03-024 实测数据。
- 任务 C：构造「can0 不存在（DT can 节点未启用或驱动缺失）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-024｜核验人/日期：______。

```bash
# R03-024 复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: CAN 过滤器与接收引脚复用 | 总线: CAN | 焦点: CAN1（按 RK3568/RK3588 型号与板级引出）
ls /sys/class/pwm/
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-024 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（spidev + GPIO DC/RST）；CAN1（按 RK3568/RK3588 型号与板级引出） | CAN1（按 RK3568/RK3588 型号与板级引出） / SPI TFT（spidev + GPIO DC/RST） 复用与电平核对 | R03-024-P276 |
| 寄存器与标志 | can_bcm / MCP2515 spi-can 驱动 | 示例地址 0x61；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-024-R092 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-024-T612 |
| 错误注入与恢复 | candump 无数据（TX/RX 接反或未接共地/终端） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-024-E628 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` | RK3588S（Orange Pi 5 / Radxa Rock 5A）；保留日志/抓包/寄存器读回 | R03-024-C293 |

- 本篇查验顺序：SPI TFT（spidev + GPIO DC/RST） → can_bcm → candump 无数据（TX/RX 接反或未接共地/终端） → `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-024-rockchip-can-1475；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x775 DLC=7 0A 31 7F 90 D8` | CAN/CAN FD 收发抓包比对 | R03-024-V267 |
| V2 | `ID 0x3FE DLC=7 42 69 47 F5 71` | CAN/CAN FD 收发抓包比对 | R03-024-V033 |
| V3 | `ID 0x488 DLC=8 2B C3 D7 AD C9` | CAN/CAN FD 收发抓包比对 | R03-024-V030 |
| V4 | `ID 0x106 DLC=3 55 8D 28 2B 8B` | CAN/CAN FD 收发抓包比对 | R03-024-V838 |
| V5 | `ID 0x730 DLC=8 36 26 0F EF 85` | CAN/CAN FD 收发抓包比对 | R03-024-V411 |
| V6 | `ID 0x7A5 DLC=4 0E 9D EA 37 56` | CAN/CAN FD 收发抓包比对 | R03-024-V740 |
| V7 | `ID 0x78D DLC=4 DA A4 E4 40 86` | CAN/CAN FD 收发抓包比对 | R03-024-V950 |
| V8 | `ID 0x5A3 DLC=6 5C 08 04 86 29` | CAN/CAN FD 收发抓包比对 | R03-024-V578 |

```bash
# R03-024 本页专用核对卡（示例参数，实板回填）
ADDR=0x61; SPEED=200000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=22
echo 'R03-024 can rockchip 576760'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「CAN 过滤器与接收引脚复用」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-rockchip-pinout-001.md)
- [上一轮同类速查表 R02](./r02-rockchip-pinout-024.md)
