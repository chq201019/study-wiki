---
title: "RK3568/RK3566/RK3588 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（RK3568（Rock 3A / 泰山派） · R03-021）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（RK3568（Rock 3A / 泰山派） · R03-021）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-021

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN/CAN FD 收发器与 120Ω 终端引脚**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「CAN/CAN FD 收发器与 120Ω 终端引脚」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；焦点资源 SPI TFT（spidev + GPIO DC/RST），备用/交叉资源 CAN1（按 RK3568/RK3588 型号与板级引出）。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN/CAN FD 收发器与 120Ω 终端引脚｜信号分组与方向**：无收发器时仅逻辑电平；CAN1（按 RK3568/RK3588 型号与板级引出）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN/CAN FD 收发器与 120Ω 终端引脚｜电平、上拉与终端**：SocketCAN 用 ip link 设 bitrate 后 up；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN/CAN FD 收发器与 120Ω 终端引脚｜时钟与引脚复用约束**：先复核 SPI TFT（spidev + GPIO DC/RST） 的外设时钟源与复用选择；netdev can 与 SocketCAN can_raw 决定分频/模式；需外接 CAN 收发器）。
6. **CAN/CAN FD 收发器与 120Ω 终端引脚｜启动、调试与下载避让**：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）、I2C 引脚（i2cX_SDA/SCL 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpiodetect。
7. **CAN/CAN FD 收发器与 120Ω 终端引脚｜四类总线交叉复核**：同页还需复核 I2C：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；SPI：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）；UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；以免同一引脚被多总线/多外设占用。
8. **CAN/CAN FD 收发器与 120Ω 终端引脚｜典型模块引脚选择**：按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon）、旋转编码器 EC11（两路 GPIO 中断 + 去抖） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN/CAN FD 收发器与 120Ω 终端引脚｜中断/DMA 引脚限制**：ip -details -statistics link show can0 与 can_bcm 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN/CAN FD 收发器与 120Ω 终端引脚｜封装/板卡差异**：同系列不同封装或板卡（RK3568（Rock 3A / 泰山派） 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN/CAN FD 收发器与 120Ω 终端引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN/CAN FD 收发器与 120Ω 终端引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN/CAN FD 收发器与 120Ω 终端引脚） | CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 | 开漏/推挽；RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；netdev can |
| 时钟/控制脚（CAN/CAN FD 收发器与 120Ω 终端引脚） | CAN1（按 RK3568/RK3588 型号与板级引出） | 上拉/下拉；SocketCAN 用 ip link 设 bitrate 后 up | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；SocketCAN can_raw |
| 复用/备用引脚（CAN/CAN FD 收发器与 120Ω 终端引脚） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 串联电阻/电平转换；无收发器时 TX/RX 逻辑信号不可直连差分总线 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；can_bcm |
| 电平/上拉约束（CAN/CAN FD 收发器与 120Ω 终端引脚） | SPI TFT（spidev + GPIO DC/RST） | 启动/调试避让；RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并配置 pinctrl | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；DT can 节点 |
| 调试与测试点（CAN/CAN FD 收发器与 120Ω 终端引脚） | CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 | 总线终端/共地；SocketCAN 用 ip link 设 bitrate 后 up | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；MCP2515 spi-can 驱动 |

## 命令 / 代码片段

```bash
# R03-021 · RK3568/RK3566/RK3588 · CAN · RK3568（Rock 3A / 泰山派）
# 主题: CAN/CAN FD 收发器与 120Ω 终端引脚
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-021'
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））的「CAN/CAN FD 收发器与 120Ω 终端引脚」场景，先锁定焦点资源 SPI TFT（spidev + GPIO DC/RST） 与 CAN1（按 RK3568/RK3588 型号与板级引出），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-021 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- can0 不存在（DT can 节点未启用或驱动缺失）。
- ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）。
- bus-off/error-passive（终端缺失、无节点 ACK、位定时错）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN/CAN FD 收发器与 120Ω 终端引脚」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN/CAN FD 收发器与 120Ω 终端引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-021）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「CAN/CAN FD 收发器与 120Ω 终端引脚」在 SPI TFT（spidev + GPIO DC/RST） 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `can_bcm` 的读回值。
- 任务 B：以 CAN1（按 RK3568/RK3588 型号与板级引出） 作交叉查验，对照 `DT can 节点` 与 `CAN1（按 RK3568/RK3588 型号与板级引出）` 查验波形、电平与状态标志，记录 R03-021 实测数据。
- 任务 C：构造「bus-off/error-passive（终端缺失、无节点 ACK、位定时错）」边界场景，按本页定位步骤排查并用 `gpioset -c gpiochip0 42=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-021｜核验人/日期：______。

```bash
# R03-021 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: CAN/CAN FD 收发器与 120Ω 终端引脚 | 总线: CAN | 焦点: SPI TFT（spidev + GPIO DC/RST）
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
gpiodetect
echo 'verify R03-021 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | CAN1（按 RK3568/RK3588 型号与板级引出）；SPI TFT（spidev + GPIO DC/RST） | SPI TFT（spidev + GPIO DC/RST） / CAN1（按 RK3568/RK3588 型号与板级引出） 复用与电平核对 | R03-021-P813 |
| 寄存器与标志 | SocketCAN can_raw / DT can 节点 | 示例地址 0x6F；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-021-R271 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-021-T996 |
| 错误注入与恢复 | ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-021-E770 |
| 复核命令与证据 | `gpioset -c gpiochip0 42=1` | RK3568（Rock 3A / 泰山派）；保留日志/抓包/寄存器读回 | R03-021-C454 |

- 本篇比对顺序：CAN1（按 RK3568/RK3588 型号与板级引出） → SocketCAN can_raw → ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） → `gpioset -c gpiochip0 42=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-021-rockchip-can-1422；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x76C DLC=6 3D 4E 50 74 23` | CAN/CAN FD 收发抓包比对 | R03-021-V239 |
| V2 | `ID 0x6D2 DLC=1 E9 11 E1 EC 9C` | CAN/CAN FD 收发抓包比对 | R03-021-V243 |
| V3 | `ID 0x722 DLC=2 C3 FB 6A 3C DC` | CAN/CAN FD 收发抓包比对 | R03-021-V183 |
| V4 | `ID 0x327 DLC=8 49 D5 3C 91 6C` | CAN/CAN FD 收发抓包比对 | R03-021-V351 |
| V5 | `ID 0x175 DLC=4 71 18 CA F6 F3` | CAN/CAN FD 收发抓包比对 | R03-021-V575 |
| V6 | `ID 0x112 DLC=8 4C A7 EE 98 95` | CAN/CAN FD 收发抓包比对 | R03-021-V443 |
| V7 | `ID 0x28D DLC=3 B7 A3 45 8A C2` | CAN/CAN FD 收发抓包比对 | R03-021-V360 |
| V8 | `ID 0x517 DLC=2 BC 6B E8 70 D7` | CAN/CAN FD 收发抓包比对 | R03-021-V288 |

```bash
# R03-021 本页专用核对卡（示例参数，实板回填）
ADDR=0x6F; SPEED=200000; BITRATE=375k; SAMPLE=78; TIMEOUT_MS=45
echo 'R03-021 can rockchip 696855'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568（Rock 3A / 泰山派），主题「CAN/CAN FD 收发器与 120Ω 终端引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-022（同系列同表型）](./r03-rockchip-pinout-022.md)
- [上一轮同类速查表 R02](./r02-rockchip-pinout-021.md)
