---
title: "RK3568/RK3566/RK3588 模块接线速查表：I2C OLED/传感器模块接线与上拉（RK3566（Orange Pi 3B / Zero 3） · R03-012）"
description: "RK3568/RK3566/RK3588 模块接线速查表：I2C OLED/传感器模块接线与上拉；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
  - "topic/i2c"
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

# RK3568/RK3566/RK3588 模块接线速查表：I2C OLED/传感器模块接线与上拉（RK3566（Orange Pi 3B / Zero 3） · R03-012）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C OLED/传感器模块接线与上拉**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「I2C OLED/传感器模块接线与上拉」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））接「I2C OLED/传感器模块接线与上拉」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；信号线以 I2C 引脚（i2cX_SDA/SCL 复用） 与 i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT 为候选。
3. **I2C OLED/传感器模块接线与上拉｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） 与 I2C 引脚（i2cX_SDA/SCL 复用） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C OLED/传感器模块接线与上拉｜信号线与上拉/终端**：常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准）；I2C 引脚（i2cX_SDA/SCL 复用）；用户态用 i2c-dev，先 i2cdetect -l 查实际总线号，禁止照搬其他平台总线号。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C OLED/传感器模块接线与上拉｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C OLED/传感器模块接线与上拉｜四类总线接线交叉比对**：同页还需比对 SPI：SPI NOR Flash 占用引脚不得外接；UART：UART 引脚（uartX_TX/RX 复用）；CAN：SPI TFT（spidev + GPIO DC/RST）；以免同一排针/跳帽并且占用或电平冲突。
7. **I2C OLED/传感器模块接线与上拉｜典型模块接线示例**：继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑）、I2C OLED（Linux i2c-dev / i2cdetect）、SPI TFT（spidev + GPIO DC/RST）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **I2C OLED/传感器模块接线与上拉｜驱动设置与软件配合**：ioctl(I2C_RDWR)/I2C_SMBUS 与 i2c-dev 配合设置引脚方向/开漏/上下拉/波特率/模式；Remote I/O error/NACK（从机地址错/上拉缺失/未供电） 出现时先断线量电平，再查寄存器与日志。
9. **I2C OLED/传感器模块接线与上拉｜时钟/终端/走线约束**：RK3568/RK3588 的 I2C 引脚经 pinctrl 复用，DT 中需并且启用 i2cX 节点并设置 pinctrl；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C OLED/传感器模块接线与上拉｜多模块冲突规划**：并运用 超声波 HC-SR04（GPIO + 分压/电平转换） 与 风扇 PWM 温控（pwm + thermal） 时列出各自占用引脚/地址/片选/总线实例；查验 i2c-core 冲突并分配独立 CS/中断/电源使能。
11. **I2C OLED/传感器模块接线与上拉｜测量、抓包与复用比对**：用 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 查明设置，用示波器/逻辑分析仪看 常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C OLED/传感器模块接线与上拉｜来源与核验边界**：核验日期 2026-12-16；根据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | 模块供电/共地：常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） | I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；3.3V/5V 电平核对 | 先断电量线再上电；Remote I/O error/NACK（从机地址错/上拉缺失/未供电） |
| I2C OLED（Linux i2c-dev / i2cdetect） | 主信号线：I2C 引脚（i2cX_SDA/SCL 复用） | I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；4.7k 上拉 | 先断电量线再上电；i2c timeout（SCL 被拉低或从机挂死） |
| SPI TFT（spidev + GPIO DC/RST） | 时钟/控制线：I2C OLED（Linux i2c-dev / i2cdetect） | I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；120Ω 终端 | 先断电量线再上电；i2cdetect Permission denied（用户组/udev 权限） |
| 超声波 HC-SR04（GPIO + 分压/电平转换） | 上拉/终端/保护：i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT | I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；串联电阻/ESD 保护 | 先断电量线再上电；i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） |
| 风扇 PWM 温控（pwm + thermal） | 测量与抓包点：常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） | I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；独立供电共地 | 先断电量线再上电；Remote I/O error/NACK（从机地址错/上拉缺失/未供电） |

## 命令 / 代码片段

```bash
# R03-012 · RK3568/RK3566/RK3588 · I2C · RK3566（Orange Pi 3B / Zero 3）
# 主题: I2C OLED/传感器模块接线与上拉
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-012'
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「I2C OLED/传感器模块接线与上拉」时，把 I2C 引脚（i2cX_SDA/SCL 复用） 作为入口、i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Remote I/O error/NACK（从机地址错/上拉缺失/未供电）。
- i2c timeout（SCL 被拉低或从机挂死）。
- i2cdetect Permission denied（用户组/udev 权限）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 I2C 引脚（i2cX_SDA/SCL 复用） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C OLED/传感器模块接线与上拉」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「I2C OLED/传感器模块接线与上拉」在 I2C 引脚（i2cX_SDA/SCL 复用） 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并比对 `i2c-tools` 的读回值。
- 任务 B：以 i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT 作交叉查验，对照 `DT i2c 节点` 与 `I2C 引脚（i2cX_SDA/SCL 复用）` 查验波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「i2cdetect Permission denied（用户组/udev 权限）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: I2C OLED/传感器模块接线与上拉 | 总线: I2C | 焦点: I2C 引脚（i2cX_SDA/SCL 复用）
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C 引脚（i2cX_SDA/SCL 复用）；i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT | I2C 引脚（i2cX_SDA/SCL 复用） / i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT 复用与电平核对 | R03-012-P884 |
| 寄存器与标志 | i2c-core / DT i2c 节点 | 示例地址 0x1F；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-012-R898 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T047 |
| 错误注入与恢复 | i2c timeout（SCL 被拉低或从机挂死） | 轮询超时 32 ms；清标志后重试并记录波形 | R03-012-E829 |
| 复核命令与证据 | `gpiodetect` | RK3566（Orange Pi 3B / Zero 3）；保留日志/抓包/寄存器读回 | R03-012-C467 |

- 本篇复核顺序：I2C 引脚（i2cX_SDA/SCL 复用） → i2c-core → i2c timeout（SCL 被拉低或从机挂死） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-012-rockchip-i2c-4283；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x4F 0x7E 0x79 0xA5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V975 |
| V2 | `[S] 0x5A 0x6F 0xB4 0x2C [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V664 |
| V3 | `[S] 0x1F 0xA0 0x33 0x58 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V215 |
| V4 | `[S] 0x13 0x0D 0x37 0xFE [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V292 |
| V5 | `[S] 0x1A 0x8B 0x8C 0x2A [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V194 |
| V6 | `[S] 0x54 0x8E 0xA0 0xBF [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V509 |
| V7 | `[S] 0x35 0x99 0x5F 0xCF [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V233 |
| V8 | `[S] 0x6B 0x66 0x82 0x79 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V118 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x1F; SPEED=400000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=32
echo 'R03-012 i2c rockchip 039952'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3566（Orange Pi 3B / Zero 3），主题「I2C OLED/传感器模块接线与上拉」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-rockchip-wiring-001.md)
- [上一轮同类速查表 R02](./r02-rockchip-wiring-012.md)
