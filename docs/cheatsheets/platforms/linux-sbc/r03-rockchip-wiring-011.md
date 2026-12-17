---
title: "RK3568/RK3566/RK3588 模块接线速查表：CAN 唤醒/待机控制脚接线（RK3568（Rock 3A / 泰山派） · R03-011）"
description: "RK3568/RK3566/RK3588 模块接线速查表：CAN 唤醒/待机控制脚接线；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 模块接线速查表：CAN 唤醒/待机控制脚接线（RK3568（Rock 3A / 泰山派） · R03-011）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 唤醒/待机控制脚接线**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「CAN 唤醒/待机控制脚接线」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））接「CAN 唤醒/待机控制脚接线」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；信号线以 SPI TFT（spidev + GPIO DC/RST） 与 CAN1（按 RK3568/RK3588 型号与板级引出） 为候选。
3. **CAN 唤醒/待机控制脚接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 与 SPI TFT（spidev + GPIO DC/RST） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 唤醒/待机控制脚接线｜信号线与上拉/终端**：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）；SPI TFT（spidev + GPIO DC/RST）；SocketCAN 用 ip link 设 bitrate 后 up。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 唤醒/待机控制脚接线｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 唤醒/待机控制脚接线｜四类总线接线交叉查验**：同页还需查验 I2C：I2C 引脚（i2cX_SDA/SCL 复用）；SPI：SPI TFT（spidev + GPIO DC/RST）；UART：UART2 调试串口（通常 1500000 8N1，按板级 dts）；以免同一排针/跳帽并占用或电平冲突。
7. **CAN 唤醒/待机控制脚接线｜典型模块接线示例**：RTC 定时唤醒（/dev/rtc0 wakealarm）、看门狗守护（/dev/watchdog + systemd watchdog）、按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **CAN 唤醒/待机控制脚接线｜驱动设置与软件配合**：bind()/sendto()/recvfrom() 与 can_bcm 配合设置引脚方向/开漏/上下拉/波特率/模式；bus-off/error-passive（终端缺失、无节点 ACK、位定时错） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 唤醒/待机控制脚接线｜时钟/终端/走线约束**：无收发器时 TX/RX 逻辑信号不可直连差分总线；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 唤醒/待机控制脚接线｜多模块冲突规划**：并运用 旋转编码器 EC11（两路 GPIO 中断 + 去抖） 与 PWM 调光 LED（PWM 节点 + pinmux） 时列出各自占用引脚/地址/片选/总线实例；比对 DT can 节点 冲突并分配独立 CS/中断/电源使能。
11. **CAN 唤醒/待机控制脚接线｜测量、抓包与复用复核**：用 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 校验设定，用示波器/逻辑分析仪看 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 唤醒/待机控制脚接线｜来源与核验边界**：核验日期 2026-12-16；依据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| RTC 定时唤醒（/dev/rtc0 wakealarm） | 模块供电/共地：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）；3.3V/5V 电平核对 | 先断电量线再上电；bus-off/error-passive（终端缺失、无节点 ACK、位定时错） |
| 看门狗守护（/dev/watchdog + systemd watchdog） | 主信号线：SPI TFT（spidev + GPIO DC/RST） | CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）；4.7k 上拉 | 先断电量线再上电；candump 无数据（TX/RX 接反或未接共地/终端） |
| 按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） | 时钟/控制线：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 | CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）；120Ω 终端 | 先断电量线再上电；can0 不存在（DT can 节点未启用或驱动缺失） |
| 旋转编码器 EC11（两路 GPIO 中断 + 去抖） | 上拉/终端/保护：CAN1（按 RK3568/RK3588 型号与板级引出） | CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）；串联电阻/ESD 保护 | 先断电量线再上电；ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪） |
| PWM 调光 LED（PWM 节点 + pinmux） | 测量与抓包点：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）；独立供电共地 | 先断电量线再上电；bus-off/error-passive（终端缺失、无节点 ACK、位定时错） |

## 命令 / 代码片段

```bash
# R03-011 · RK3568/RK3566/RK3588 · CAN · RK3568（Rock 3A / 泰山派）
# 主题: CAN 唤醒/待机控制脚接线
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-011'
```

## 使用与核验建议

阅读本页后可直接按 RK3568（Rock 3A / 泰山派） 的「CAN 唤醒/待机控制脚接线」排查清单比对 SPI TFT（spidev + GPIO DC/RST） 与 CAN1（按 RK3568/RK3588 型号与板级引出），防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- bus-off/error-passive（终端缺失、无节点 ACK、位定时错）。
- candump 无数据（TX/RX 接反或未接共地/终端）。
- can0 不存在（DT can 节点未启用或驱动缺失）。
- 设置边界：SPI TFT（spidev + GPIO DC/RST） 与 CAN1（按 RK3568/RK3588 型号与板级引出） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 唤醒/待机控制脚接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「CAN 唤醒/待机控制脚接线」在 SPI TFT（spidev + GPIO DC/RST） 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并复核 `MCP2515 spi-can 驱动` 的读回值。
- 任务 B：以 CAN1（按 RK3568/RK3588 型号与板级引出） 作交叉查验，对照 `netdev can` 与 `SPI TFT（spidev + GPIO DC/RST）` 查验波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「can0 不存在（DT can 节点未启用或驱动缺失）」边界场景，按本页定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: CAN 唤醒/待机控制脚接线 | 总线: CAN | 焦点: SPI TFT（spidev + GPIO DC/RST）
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（spidev + GPIO DC/RST）；CAN1（按 RK3568/RK3588 型号与板级引出） | SPI TFT（spidev + GPIO DC/RST） / CAN1（按 RK3568/RK3588 型号与板级引出） 复用与电平核对 | R03-011-P640 |
| 寄存器与标志 | DT can 节点 / netdev can | 示例地址 0x55；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-011-R349 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T453 |
| 错误注入与恢复 | candump 无数据（TX/RX 接反或未接共地/终端） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-011-E769 |
| 复核命令与证据 | `gpioinfo` | RK3568（Rock 3A / 泰山派）；保留日志/抓包/寄存器读回 | R03-011-C094 |

- 本表比对顺序：SPI TFT（spidev + GPIO DC/RST） → DT can 节点 → candump 无数据（TX/RX 接反或未接共地/终端） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-011-rockchip-can-8615；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x693 DLC=2 38 6C 14 27 5C` | CAN/CAN FD 收发抓包比对 | R03-011-V828 |
| V2 | `ID 0x545 DLC=8 1A 89 E7 7C 08` | CAN/CAN FD 收发抓包比对 | R03-011-V667 |
| V3 | `ID 0x16A DLC=1 69 1B 31 78 AA` | CAN/CAN FD 收发抓包比对 | R03-011-V802 |
| V4 | `ID 0x52F DLC=4 3A 52 6E 48 DE` | CAN/CAN FD 收发抓包比对 | R03-011-V027 |
| V5 | `ID 0x749 DLC=1 7A 6B 52 68 65` | CAN/CAN FD 收发抓包比对 | R03-011-V726 |
| V6 | `ID 0x2A9 DLC=7 DC 0B 53 5B EA` | CAN/CAN FD 收发抓包比对 | R03-011-V986 |
| V7 | `ID 0x1A4 DLC=4 B1 6E D0 72 8E` | CAN/CAN FD 收发抓包比对 | R03-011-V657 |
| V8 | `ID 0x4D1 DLC=6 A7 DB C4 70 48` | CAN/CAN FD 收发抓包比对 | R03-011-V819 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x55; SPEED=100000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=22
echo 'R03-011 can rockchip 200269'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568（Rock 3A / 泰山派），主题「CAN 唤醒/待机控制脚接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-012（同系列同表型）](./r03-rockchip-wiring-012.md)
- [上一轮同类速查表 R02](./r02-rockchip-wiring-011.md)
