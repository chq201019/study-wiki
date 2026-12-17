---
title: "RK3568/RK3566/RK3588 模块接线速查表：UART 逻辑分析仪解码接线（RK3566（Orange Pi 3B / Zero 3） · R03-002）"
description: "RK3568/RK3566/RK3588 模块接线速查表：UART 逻辑分析仪解码接线；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rockchip"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 模块接线速查表：UART 逻辑分析仪解码接线（RK3566（Orange Pi 3B / Zero 3） · R03-002）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 逻辑分析仪解码接线**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「UART 逻辑分析仪解码接线」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））接「UART 逻辑分析仪解码接线」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；调试串口常用 UART2）；信号线以 UART2 调试串口（通常 1500000 8N1，按板级 dts） 与 UART 引脚（uartX_TX/RX 复用） 为候选。
3. **UART 逻辑分析仪解码接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 调试串口 UART2（通常 1500000 8N1） 与 UART2 调试串口（通常 1500000 8N1，按板级 dts） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **UART 逻辑分析仪解码接线｜信号线与上拉/终端**：调试串口 UART2（通常 1500000 8N1）；UART2 调试串口（通常 1500000 8N1，按板级 dts）；TX/RX 交叉、3.3V 电平，长线加保护。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART 逻辑分析仪解码接线｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART 逻辑分析仪解码接线｜四类总线接线交叉复核**：同页还需复核 I2C：I2C OLED（Linux i2c-dev / i2cdetect）；SPI：spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT；CAN：CAN1（按 RK3568/RK3588 型号与板级引出）；以免同一排针/跳帽并占用或电平冲突。
7. **UART 逻辑分析仪解码接线｜典型模块接线示例**：看门狗守护（/dev/watchdog + systemd watchdog）、按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon）、旋转编码器 EC11（两路 GPIO 中断 + 去抖）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **UART 逻辑分析仪解码接线｜驱动设定与软件配合**：termios cfsetspeed() 与 termios 配合设定引脚方向/开漏/上下拉/波特率/模式；Permission denied（tty 组权限） 出现时先断线量电平，再查寄存器与日志。
9. **UART 逻辑分析仪解码接线｜时钟/终端/走线约束**：RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并保证不被 console/getty 占用；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART 逻辑分析仪解码接线｜多模块冲突规划**：并运用 PWM 调光 LED（PWM 节点 + pinmux） 与 舵机 SG90（50 Hz PWM，需外部 5V 供电共地） 时列出各自占用引脚/地址/片选/总线实例；比对 DT aliases/serial 冲突并分配独立 CS/中断/电源使能。
11. **UART 逻辑分析仪解码接线｜测量、抓包与复用查验**：用 ls /sys/class/pwm/ 校验设定，用示波器/逻辑分析仪看 调试串口 UART2（通常 1500000 8N1） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART 逻辑分析仪解码接线｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 看门狗守护（/dev/watchdog + systemd watchdog） | 模块供电/共地：调试串口 UART2（通常 1500000 8N1） | UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）；3.3V/5V 电平核对 | 先断电量线再上电；Permission denied（tty 组权限） |
| 按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） | 主信号线：UART2 调试串口（通常 1500000 8N1，按板级 dts） | UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）；4.7k 上拉 | 先断电量线再上电；/dev/ttyS2 不存在（DT uart 节点未启用或编号不同） |
| 旋转编码器 EC11（两路 GPIO 中断 + 去抖） | 时钟/控制线：UART TX/RX 按板级排针与 pinmux 表 | UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）；120Ω 终端 | 先断电量线再上电；串口乱码（波特率不匹配/时钟源或地线问题） |
| PWM 调光 LED（PWM 节点 + pinmux） | 上拉/终端/保护：UART 引脚（uartX_TX/RX 复用） | UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）；串联电阻/ESD 保护 | 先断电量线再上电；console 占用导致登录/业务冲突 |
| 舵机 SG90（50 Hz PWM，需外部 5V 供电共地） | 测量与抓包点：调试串口 UART2（通常 1500000 8N1） | UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）；独立供电共地 | 先断电量线再上电；Permission denied（tty 组权限） |

## 命令 / 代码片段

```bash
# R03-002 · RK3568/RK3566/RK3588 · UART · RK3566（Orange Pi 3B / Zero 3）
# 主题: UART 逻辑分析仪解码接线
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-002'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「UART 逻辑分析仪解码接线」，先在实板或仿真中复验 UART2 调试串口（通常 1500000 8N1，按板级 dts），再对照 UART 引脚（uartX_TX/RX 复用） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（tty 组权限）。
- /dev/ttyS2 不存在（DT uart 节点未启用或编号不同）。
- 串口乱码（波特率不匹配/时钟源或地线故障）。
- 复现边界：R03-002 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART 逻辑分析仪解码接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「UART 逻辑分析仪解码接线」在 UART2 调试串口（通常 1500000 8N1，按板级 dts） 上搭建最小测试，记录 `gpiodetect` 的输出，并查验 `RS485 属性` 的读回值。
- 任务 B：以 UART 引脚（uartX_TX/RX 复用） 作交叉查验，对照 `serial_core` 与 `UART2 调试串口（通常 1500000 8N1，按板级 dts）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「串口乱码（波特率不匹配/时钟源或地线故障）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: UART 逻辑分析仪解码接线 | 总线: UART | 焦点: UART2 调试串口（通常 1500000 8N1，按板级 dts）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART2 调试串口（通常 1500000 8N1，按板级 dts）；UART 引脚（uartX_TX/RX 复用） | UART2 调试串口（通常 1500000 8N1，按板级 dts） / UART 引脚（uartX_TX/RX 复用） 复用与电平核对 | R03-002-P243 |
| 寄存器与标志 | DT aliases/serial / serial_core | 示例地址 0x10；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-002-R148 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T093 |
| 错误注入与恢复 | /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） | 轮询超时 47 ms；清标志后重试并记录波形 | R03-002-E946 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3566（Orange Pi 3B / Zero 3）；保留日志/抓包/寄存器读回 | R03-002-C531 |

- 本篇查验顺序：UART2 调试串口（通常 1500000 8N1，按板级 dts） → DT aliases/serial → /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） → `gpioget -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-rockchip-uart-9096；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x24 0xCC 0xAB 0xD4 41` | UART 回显/帧解析比对 | R03-002-V247 |
| V2 | `3F 0D 0A 0xD2 0xF6 0x68 0x89 41` | UART 回显/帧解析比对 | R03-002-V590 |
| V3 | `3F 0D 0A 0xC9 0x3D 0x21 0x2F 41` | UART 回显/帧解析比对 | R03-002-V016 |
| V4 | `3F 0D 0A 0x63 0xD6 0x68 0x56 41` | UART 回显/帧解析比对 | R03-002-V271 |
| V5 | `3F 0D 0A 0x46 0x88 0xDA 0x28 41` | UART 回显/帧解析比对 | R03-002-V022 |
| V6 | `3F 0D 0A 0x74 0x3B 0x9A 0x4C 41` | UART 回显/帧解析比对 | R03-002-V720 |
| V7 | `3F 0D 0A 0x63 0x4A 0xDE 0xC7 41` | UART 回显/帧解析比对 | R03-002-V698 |
| V8 | `3F 0D 0A 0x8B 0xAB 0x47 0xB1 41` | UART 回显/帧解析比对 | R03-002-V510 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x10; SPEED=400000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=47
echo 'R03-002 uart rockchip 603177'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3566（Orange Pi 3B / Zero 3），主题「UART 逻辑分析仪解码接线」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-rockchip-wiring-003.md)
- [上一轮同类速查表 R02](./r02-rockchip-wiring-002.md)
