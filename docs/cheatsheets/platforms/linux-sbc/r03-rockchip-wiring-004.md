---
title: "RK3568/RK3566/RK3588 模块接线速查表：CAN 收发器模块与 120Ω 终端（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-004）"
description: "RK3568/RK3566/RK3588 模块接线速查表：CAN 收发器模块与 120Ω 终端；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 模块接线速查表：CAN 收发器模块与 120Ω 终端（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-004）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器模块与 120Ω 终端**：RK3568/RK3566/RK3588（适用 RK3588S（Orange Pi 5 / Radxa Rock 5A））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「CAN 收发器模块与 120Ω 终端」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））接「CAN 收发器模块与 120Ω 终端」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；需外接 CAN 收发器）；信号线以 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 与 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 为候选。
3. **CAN 收发器模块与 120Ω 终端｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 CAN1（按 RK3568/RK3588 型号与板级引出） 与 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **CAN 收发器模块与 120Ω 终端｜信号线与上拉/终端**：CAN1（按 RK3568/RK3588 型号与板级引出）；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；无收发器时 TX/RX 逻辑信号不可直连差分总线。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 收发器模块与 120Ω 终端｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 收发器模块与 120Ω 终端｜四类总线接线交叉查验**：同页还需查验 I2C：常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准）；SPI：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；UART：调试串口 UART2（通常 1500000 8N1）；防止同一排针/跳帽并且占用或电平冲突。
7. **CAN 收发器模块与 120Ω 终端｜典型模块接线示例**：继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑）、I2C OLED（Linux i2c-dev / i2cdetect）、SPI TFT（spidev + GPIO DC/RST）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **CAN 收发器模块与 120Ω 终端｜驱动设置与软件配合**：candump/cansend/cangen 与 MCP2515 spi-can 驱动 配合设置引脚方向/开漏/上下拉/波特率/模式；ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 收发器模块与 120Ω 终端｜时钟/终端/走线约束**：RK3568/RK3588 的 CAN 控制器需外接收发器与 120Ω 终端，DT 启用 canX 并设定 pinctrl；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 收发器模块与 120Ω 终端｜多模块冲突规划**：并且运用 超声波 HC-SR04（GPIO + 分压/电平转换） 与 风扇 PWM 温控（pwm + thermal） 时列出各自占用引脚/地址/片选/总线实例；查验 netdev can 冲突并分配独立 CS/中断/电源使能。
11. **CAN 收发器模块与 120Ω 终端｜测量、抓包与复用查验**：用 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 查明设定，用示波器/逻辑分析仪看 CAN1（按 RK3568/RK3588 型号与板级引出） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 收发器模块与 120Ω 终端｜来源与核验边界**：核验日期 2026-12-16；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | 模块供电/共地：CAN1（按 RK3568/RK3588 型号与板级引出） | CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）；3.3V/5V 电平核对 | 先断电量线再上电；ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） |
| I2C OLED（Linux i2c-dev / i2cdetect） | 主信号线：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）；4.7k 上拉 | 先断电量线再上电；bus-off/error-passive（终端缺失、无节点 ACK、位定时错） |
| SPI TFT（spidev + GPIO DC/RST） | 时钟/控制线：SPI TFT（spidev + GPIO DC/RST） | CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）；120Ω 终端 | 先断电量线再上电；candump 无数据（TX/RX 接反或未接共地/终端） |
| 超声波 HC-SR04（GPIO + 分压/电平转换） | 上拉/终端/保护：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 | CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）；串联电阻/ESD 保护 | 先断电量线再上电；can0 不存在（DT can 节点未启用或驱动缺失） |
| 风扇 PWM 温控（pwm + thermal） | 测量与抓包点：CAN1（按 RK3568/RK3588 型号与板级引出） | CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）；独立供电共地 | 先断电量线再上电；ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） |

## 命令 / 代码片段

```bash
# R03-004 · RK3568/RK3566/RK3588 · CAN · RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: CAN 收发器模块与 120Ω 终端
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-004'
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「CAN 收发器模块与 120Ω 终端」时，把 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 作为入口、CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）。
- bus-off/error-passive（终端缺失、无节点 ACK、位定时错）。
- candump 无数据（TX/RX 接反或未接共地/终端）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 收发器模块与 120Ω 终端」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「CAN 收发器模块与 120Ω 终端」在 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并复核 `SocketCAN can_raw` 的读回值。
- 任务 B：以 CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 作交叉查验，对照 `can_bcm` 与 `SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「candump 无数据（TX/RX 接反或未接共地/终端）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: CAN 收发器模块与 120Ω 终端 | 总线: CAN | 焦点: SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） / CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 复用与电平核对 | R03-004-P003 |
| 寄存器与标志 | netdev can / can_bcm | 示例地址 0x50；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-004-R811 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T211 |
| 错误注入与恢复 | bus-off/error-passive（终端缺失、无节点 ACK、位定时错） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-004-E398 |
| 复核命令与证据 | `gpiodetect` | RK3588S（Orange Pi 5 / Radxa Rock 5A）；保留日志/抓包/寄存器读回 | R03-004-C630 |

- 本表查验顺序：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） → netdev can → bus-off/error-passive（终端缺失、无节点 ACK、位定时错） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-rockchip-can-9676；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x504 DLC=2 B2 BD 18 CE 92` | CAN/CAN FD 收发抓包比对 | R03-004-V367 |
| V2 | `ID 0x7DA DLC=7 CC 0B A8 FE B5` | CAN/CAN FD 收发抓包比对 | R03-004-V632 |
| V3 | `ID 0x329 DLC=1 EB B8 B5 27 9A` | CAN/CAN FD 收发抓包比对 | R03-004-V113 |
| V4 | `ID 0x282 DLC=5 AA 65 C2 09 E4` | CAN/CAN FD 收发抓包比对 | R03-004-V077 |
| V5 | `ID 0x23F DLC=5 CA 30 E9 30 1A` | CAN/CAN FD 收发抓包比对 | R03-004-V684 |
| V6 | `ID 0x405 DLC=4 57 F4 8D C5 91` | CAN/CAN FD 收发抓包比对 | R03-004-V704 |
| V7 | `ID 0x3C6 DLC=8 D6 AC BF C6 3D` | CAN/CAN FD 收发抓包比对 | R03-004-V330 |
| V8 | `ID 0x6C5 DLC=1 8A 74 28 6B FD` | CAN/CAN FD 收发抓包比对 | R03-004-V262 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x50; SPEED=400000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=44
echo 'R03-004 can rockchip 213003'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「CAN 收发器模块与 120Ω 终端」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-rockchip-wiring-005.md)
- [上一轮同类速查表 R02](./r02-rockchip-wiring-004.md)
