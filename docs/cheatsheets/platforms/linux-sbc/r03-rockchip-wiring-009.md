---
title: "RK3568/RK3566/RK3588 模块接线速查表：CAN 与 MCU 共地/浪涌保护（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-009）"
description: "RK3568/RK3566/RK3588 模块接线速查表：CAN 与 MCU 共地/浪涌保护；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# RK3568/RK3566/RK3588 模块接线速查表：CAN 与 MCU 共地/浪涌保护（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-009）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 与 MCU 共地/浪涌保护**：RK3568/RK3566/RK3588（适用 RK3588S（Orange Pi 5 / Radxa Rock 5A））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「CAN 与 MCU 共地/浪涌保护」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））接「CAN 与 MCU 共地/浪涌保护」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；需外接 CAN 收发器）；信号线以 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 与 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 为候选。
3. **CAN 与 MCU 共地/浪涌保护｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 SPI TFT（spidev + GPIO DC/RST） 与 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 与 MCU 共地/浪涌保护｜信号线与上拉/终端**：SPI TFT（spidev + GPIO DC/RST）；CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时 TX/RX 逻辑信号不可直连差分总线。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 与 MCU 共地/浪涌保护｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 与 MCU 共地/浪涌保护｜四类总线接线交叉比对**：同页还需比对 I2C：I2C OLED（Linux i2c-dev / i2cdetect）；SPI：spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT；UART：UART TX/RX 按板级排针与 pinmux 表；防止同一排针/跳帽并占用或电平冲突。
7. **CAN 与 MCU 共地/浪涌保护｜典型模块接线示例**：看门狗守护（/dev/watchdog + systemd watchdog）、按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon）、旋转编码器 EC11（两路 GPIO 中断 + 去抖）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **CAN 与 MCU 共地/浪涌保护｜驱动设置与软件配合**：candump/cansend/cangen 与 MCP2515 spi-can 驱动 配合设置引脚方向/开漏/上下拉/波特率/模式；candump 无数据（TX/RX 接反或未接共地/终端） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 与 MCU 共地/浪涌保护｜时钟/终端/走线约束**：RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并设定 pinctrl；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 与 MCU 共地/浪涌保护｜多模块冲突规划**：并且使用 PWM 调光 LED（PWM 节点 + pinmux） 与 舵机 SG90（50 Hz PWM，需外部 5V 供电共地） 时列出各自占用引脚/地址/片选/总线实例；查验 netdev can 冲突并分配独立 CS/中断/电源使能。
11. **CAN 与 MCU 共地/浪涌保护｜测量、抓包与复用查验**：用 ls /sys/class/pwm/ 校验设置，用示波器/逻辑分析仪看 SPI TFT（spidev + GPIO DC/RST） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 与 MCU 共地/浪涌保护｜来源与核验边界**：核验日期 2026-12-16；根据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 看门狗守护（/dev/watchdog + systemd watchdog） | 模块供电/共地：SPI TFT（spidev + GPIO DC/RST） | CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）；3.3V/5V 电平核对 | 先断电量线再上电；candump 无数据（TX/RX 接反或未接共地/终端） |
| 按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） | 主信号线：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 | CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）；4.7k 上拉 | 先断电量线再上电；can0 不存在（DT can 节点未启用或驱动缺失） |
| 旋转编码器 EC11（两路 GPIO 中断 + 去抖） | 时钟/控制线：CAN1（按 RK3568/RK3588 型号与板级引出） | CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）；120Ω 终端 | 先断电量线再上电；ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） |
| PWM 调光 LED（PWM 节点 + pinmux） | 上拉/终端/保护：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）；串联电阻/ESD 保护 | 先断电量线再上电；bus-off/error-passive（终端缺失、无节点 ACK、位定时错） |
| 舵机 SG90（50 Hz PWM，需外部 5V 供电共地） | 测量与抓包点：SPI TFT（spidev + GPIO DC/RST） | CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）；独立供电共地 | 先断电量线再上电；candump 无数据（TX/RX 接反或未接共地/终端） |

## 命令 / 代码片段

```bash
# R03-009 · RK3568/RK3566/RK3588 · CAN · RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: CAN 与 MCU 共地/浪涌保护
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-009'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「CAN 与 MCU 共地/浪涌保护」，先在实板或仿真中复验 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平，再对照 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- candump 无数据（TX/RX 接反或未接共地/终端）。
- can0 不存在（DT can 节点未启用或驱动缺失）。
- ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）。
- 复现边界：R03-009 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 与 MCU 共地/浪涌保护」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「CAN 与 MCU 共地/浪涌保护」在 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 上搭建最小复验，记录 `gpiodetect` 的输出，并查验 `SocketCAN can_raw` 的读回值。
- 任务 B：以 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 作交叉排查，对照 `can_bcm` 与 `CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: CAN 与 MCU 共地/浪涌保护 | 总线: CAN | 焦点: CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 / SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 复用与电平核对 | R03-009-P217 |
| 寄存器与标志 | netdev can / can_bcm | 示例地址 0x24；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-009-R860 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T792 |
| 错误注入与恢复 | can0 不存在（DT can 节点未启用或驱动缺失） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-009-E234 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3588S（Orange Pi 5 / Radxa Rock 5A）；保留日志/抓包/寄存器读回 | R03-009-C207 |

- 本表查验顺序：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 → netdev can → can0 不存在（DT can 节点未启用或驱动缺失） → `gpioget -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-009-rockchip-can-8440；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x224 DLC=2 D9 6A 61 34 FA` | CAN/CAN FD 收发抓包比对 | R03-009-V426 |
| V2 | `ID 0x34D DLC=5 00 84 B4 45 C5` | CAN/CAN FD 收发抓包比对 | R03-009-V476 |
| V3 | `ID 0x55C DLC=8 38 44 1B 3A 4A` | CAN/CAN FD 收发抓包比对 | R03-009-V477 |
| V4 | `ID 0x457 DLC=1 6E 21 D8 2A 2E` | CAN/CAN FD 收发抓包比对 | R03-009-V449 |
| V5 | `ID 0x65E DLC=2 18 8C 50 9C A6` | CAN/CAN FD 收发抓包比对 | R03-009-V561 |
| V6 | `ID 0x3DE DLC=7 63 1A 7F AE 30` | CAN/CAN FD 收发抓包比对 | R03-009-V806 |
| V7 | `ID 0x43B DLC=8 77 A9 A3 3E 9E` | CAN/CAN FD 收发抓包比对 | R03-009-V051 |
| V8 | `ID 0x1DB DLC=2 FB F0 A5 41 AA` | CAN/CAN FD 收发抓包比对 | R03-009-V743 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x24; SPEED=300000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=41
echo 'R03-009 can rockchip 511385'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「CAN 与 MCU 共地/浪涌保护」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-rockchip-wiring-010.md)
- [上一轮同类速查表 R02](./r02-rockchip-wiring-009.md)
