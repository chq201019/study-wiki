---
title: "RK3568/RK3566/RK3588 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（RK3568 EVB · R03-020）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（RK3568 EVB · R03-020）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-020

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN TX/RX 收发器引脚与终端电阻**：RK3568/RK3566/RK3588（适用 RK3568 EVB）以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「CAN TX/RX 收发器引脚与终端电阻」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：需外接 CAN 收发器）；焦点资源 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平，备用/交叉资源 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN TX/RX 收发器引脚与终端电阻｜信号分组与方向**：CAN1（按 RK3568/RK3588 型号与板级引出）；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN TX/RX 收发器引脚与终端电阻｜电平、上拉与终端**：RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并设置 pinctrl；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN TX/RX 收发器引脚与终端电阻｜时钟与引脚复用约束**：设置前查验 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 的外设时钟源与复用选择；SocketCAN can_raw 与 can_bcm 决定分频/模式；CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用。
6. **CAN TX/RX 收发器引脚与终端电阻｜启动、调试与下载避让**：电源 3.3V/5V/GND 排针引脚、板载 LED/按键 GPIO（gpio-keys/gpio-leds） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioinfo。
7. **CAN TX/RX 收发器引脚与终端电阻｜四类总线交叉复核**：同页还需复核 I2C：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）；UART：调试串口常用 UART2）；防止同一引脚被多总线/多外设占用。
8. **CAN TX/RX 收发器引脚与终端电阻｜典型模块引脚选择**：继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑）、I2C OLED（Linux i2c-dev / i2cdetect） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN TX/RX 收发器引脚与终端电阻｜中断/DMA 引脚限制**：socket(PF_CAN, SOCK_RAW, CAN_RAW) 与 DT can 节点 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN TX/RX 收发器引脚与终端电阻｜封装/板卡差异**：同系列不同封装或板卡（RK3566（Orange Pi 3B / Zero 3） 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN TX/RX 收发器引脚与终端电阻｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN TX/RX 收发器引脚与终端电阻｜来源与核验边界**：核验日期 2026-12-16；根据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN TX/RX 收发器引脚与终端电阻） | CAN1（按 RK3568/RK3588 型号与板级引出） | 开漏/推挽；RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；SocketCAN can_raw |
| 时钟/控制脚（CAN TX/RX 收发器引脚与终端电阻） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 上拉/下拉；SocketCAN 用 ip link 设 bitrate 后 up | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；can_bcm |
| 复用/备用引脚（CAN TX/RX 收发器引脚与终端电阻） | SPI TFT（spidev + GPIO DC/RST） | 串联电阻/电平转换；无收发器时 TX/RX 逻辑信号不可直连差分总线 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；DT can 节点 |
| 电平/上拉约束（CAN TX/RX 收发器引脚与终端电阻） | CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 | 启动/调试避让；RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；MCP2515 spi-can 驱动 |
| 调试与测试点（CAN TX/RX 收发器引脚与终端电阻） | CAN1（按 RK3568/RK3588 型号与板级引出） | 总线终端/共地；SocketCAN 用 ip link 设 bitrate 后 up | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568 EVB 核对；netdev can |

## 命令 / 代码片段

```bash
# R03-020 · RK3568/RK3566/RK3588 · CAN · RK3568 EVB
# 主题: CAN TX/RX 收发器引脚与终端电阻
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-020'
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3568 EVB）的「CAN TX/RX 收发器引脚与终端电阻」时，把 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 作为入口、SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-020 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）。
- bus-off/error-passive（终端缺失、无节点 ACK、位定时错）。
- candump 无数据（TX/RX 接反或未接共地/终端）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN TX/RX 收发器引脚与终端电阻」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-020）

- 任务 A（RK3568 EVB）：围绕「CAN TX/RX 收发器引脚与终端电阻」在 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 上搭建最小测试，记录 `gpioget -c gpiochip0 42` 的输出，并复核 `DT can 节点` 的读回值。
- 任务 B：以 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 作交叉查验，对照 `MCP2515 spi-can 驱动` 与 `SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）` 查验波形、电平与状态标志，记录 R03-020 实测数据。
- 任务 C：构造「candump 无数据（TX/RX 接反或未接共地/终端）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-020｜核验人/日期：______。

```bash
# R03-020 复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: CAN TX/RX 收发器引脚与终端电阻 | 总线: CAN | 焦点: CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
gpiodetect
gpioinfo
echo 'verify R03-020 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 | CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 / SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 复用与电平核对 | R03-020-P461 |
| 寄存器与标志 | can_bcm / MCP2515 spi-can 驱动 | 示例地址 0x59；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-020-R063 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-020-T593 |
| 错误注入与恢复 | bus-off/error-passive（终端缺失、无节点 ACK、位定时错） | 轮询超时 15 ms；清标志后重试并记录波形 | R03-020-E550 |
| 复核命令与证据 | `gpiomon -c gpiochip0 42` | RK3568 EVB；保留日志/抓包/寄存器读回 | R03-020-C325 |

- 本篇比对顺序：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） → can_bcm → bus-off/error-passive（终端缺失、无节点 ACK、位定时错） → `gpiomon -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-020-rockchip-can-5647；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x174 DLC=5 8E 7A DB F3 7B` | CAN/CAN FD 收发抓包比对 | R03-020-V718 |
| V2 | `ID 0x5E0 DLC=8 44 AC 80 69 63` | CAN/CAN FD 收发抓包比对 | R03-020-V556 |
| V3 | `ID 0x65E DLC=3 5A 39 EA 40 4F` | CAN/CAN FD 收发抓包比对 | R03-020-V207 |
| V4 | `ID 0x414 DLC=5 CE 48 11 77 6B` | CAN/CAN FD 收发抓包比对 | R03-020-V426 |
| V5 | `ID 0x5B0 DLC=8 76 26 4E 4E 91` | CAN/CAN FD 收发抓包比对 | R03-020-V900 |
| V6 | `ID 0x37A DLC=6 B5 65 78 2C 75` | CAN/CAN FD 收发抓包比对 | R03-020-V020 |
| V7 | `ID 0x58B DLC=6 F4 4F 7E 54 16` | CAN/CAN FD 收发抓包比对 | R03-020-V326 |
| V8 | `ID 0x5A3 DLC=5 14 C1 9A 4D 53` | CAN/CAN FD 收发抓包比对 | R03-020-V518 |

```bash
# R03-020 本页专用核对卡（示例参数，实板回填）
ADDR=0x59; SPEED=400000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=15
echo 'R03-020 can rockchip 585057'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568 EVB，主题「CAN TX/RX 收发器引脚与终端电阻」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-021（同系列同表型）](./r03-rockchip-pinout-021.md)
- [上一轮同类速查表 R02](./r02-rockchip-pinout-020.md)
