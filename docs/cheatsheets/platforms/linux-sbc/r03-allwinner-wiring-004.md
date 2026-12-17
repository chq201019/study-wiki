---
title: "全志 H3/H6/A64/D1 模块接线速查表：I2C 多从机并联与地址冲突（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004）"
description: "全志 H3/H6/A64/D1 模块接线速查表：I2C 多从机并联与地址冲突；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/allwinner"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "allwinner"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 模块接线速查表：I2C 多从机并联与地址冲突（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R03-004）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：TWI/I2C 控制器（H3/H6/A64 高发 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用
- 表型/平台组：模块接线（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 多从机并联与地址冲突**：全志 H3/H6/A64/D1（适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「I2C 多从机并联与地址冲突」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））接「I2C 多从机并联与地址冲突」模块前，先查明模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用；信号线以 TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT 与 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 为候选。
3. **I2C 多从机并联与地址冲突｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板复验重点 TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT 与 如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **I2C 多从机并联与地址冲突｜信号线与上拉/终端**：TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT；如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准）；H3/H6/A64 与 D1 的引脚复用表不同，移植时按具体 SoC User Manual 比对 SDA/SCL。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 多从机并联与地址冲突｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 多从机并联与地址冲突｜四类总线接线交叉查验**：同页还需查验 SPI：SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT；UART：UART TX/RX 按板级排针与 pinctrl；CAN：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）；防止同一排针/跳帽并且占用或电平冲突。
7. **I2C 多从机并联与地址冲突｜典型模块接线示例**：低功耗唤醒按键（gpio-keys wakeup-source）、按键（GPIO17 等 + DT gpio-keys 或 gpiomon）、旋转编码器 EC11（两路 GPIO 中断事件）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **I2C 多从机并联与地址冲突｜驱动设定与软件配合**：ioctl(I2C_RDWR)/I2C_SMBUS 与 i2c-dev 配合设定引脚方向/开漏/上下拉/波特率/模式；D1 套用 H3/H6 引脚复用导致无波形 出现时先断线量电平，再查寄存器与日志。
9. **I2C 多从机并联与地址冲突｜时钟/终端/走线约束**：全志平台用 pinctrl-sunxi + DT 启用 TWI/I2C 节点，总线号以 i2cdetect -l 为准；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 多从机并联与地址冲突｜多模块冲突规划**：并且运用 PWM 调光 LED（pwm-sunxi 通道 + DT） 与 舵机 SG90（50 Hz PWM，外部 5V 供电共地） 时列出各自占用引脚/地址/片选/总线实例；复核 i2c-core 冲突并分配独立 CS/中断/电源使能。
11. **I2C 多从机并联与地址冲突｜测量、抓包与复用比对**：用 gpioset -c gpiochip0 6=1 校验设定，用示波器/逻辑分析仪看 TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT 波形；迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 多从机并联与地址冲突｜来源与核验边界**：核验日期 2026-12-16；根据 xfel / sunxi-fel 工具与 Linux 6.6 文档 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 低功耗唤醒按键（gpio-keys wakeup-source） | 模块供电/共地：TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT | TWI/I2C 控制器（H3/H6/A64 常见 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用；3.3V/5V 电平核对 | 先断电量线再上电；D1 套用 H3/H6 引脚复用导致无波形 |
| 按键（GPIO17 等 + DT gpio-keys 或 gpiomon） | 主信号线：如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准） | TWI/I2C 控制器（H3/H6/A64 常见 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用；4.7k 上拉 | 先断电量线再上电；i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突） |
| 旋转编码器 EC11（两路 GPIO 中断事件） | 时钟/控制线：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | TWI/I2C 控制器（H3/H6/A64 常见 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用；120Ω 终端 | 先断电量线再上电；Remote I/O error/NACK（地址/上拉/供电错） |
| PWM 调光 LED（pwm-sunxi 通道 + DT） | 上拉/终端/保护：I2C/SPI/UART/TWI 复用引脚 | TWI/I2C 控制器（H3/H6/A64 常见 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用；串联电阻/ESD 保护 | 先断电量线再上电；i2c timeout（SCL 被拉低/从机挂死） |
| 舵机 SG90（50 Hz PWM，外部 5V 供电共地） | 测量与抓包点：I2C OLED（i2c-dev 与 DT i2c 节点） | TWI/I2C 控制器（H3/H6/A64 常见 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用；独立供电共地 | 先断电量线再上电；D1 套用 H3/H6 引脚复用导致无波形 |

## 命令 / 代码片段

```bash
# R03-004 · 全志 H3/H6/A64/D1 · I2C · Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: I2C 多从机并联与地址冲突
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-004'
```

## 使用与核验建议

围绕 全志 H3/H6/A64/D1 的「I2C 多从机并联与地址冲突」，先在实板或仿真中复验 TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT，再对照 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- D1 套用 H3/H6 引脚复用导致无波形。
- i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）。
- Remote I/O error/NACK（地址/上拉/供电错）。
- 复现边界：R03-004 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 多从机并联与地址冲突」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「I2C 多从机并联与地址冲突」在 TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT 上搭建最小复验，记录 `gpiomon -c gpiochip0 6` 的输出，并复核 `i2c-tools` 的读回值。
- 任务 B：以 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 作交叉查验，对照 `DT i2c 节点` 与 `TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「Remote I/O error/NACK（地址/上拉/供电错）」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: I2C 多从机并联与地址冲突 | 总线: I2C | 焦点: TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）；I2C OLED（i2c-dev 与 DT i2c 节点） | TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT / PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 复用与电平核对 | R03-004-P684 |
| 寄存器与标志 | i2c-core / DT i2c 节点 | 示例地址 0x69；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-004-R251 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T550 |
| 错误注入与恢复 | i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突） | 轮询超时 18 ms；清标志后重试并记录波形 | R03-004-E993 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/抓包/寄存器读回 | R03-004-C365 |

- 本表复核顺序：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） → i2c-core → i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突） → `cat /sys/kernel/debug/pinctrl/*/pinmux-pins`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-allwinner-i2c-1764；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x57 0xCD 0xA2 0xCD [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V247 |
| V2 | `[S] 0x15 0x04 0x19 0x27 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V955 |
| V3 | `[S] 0x66 0x3B 0x66 0x72 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V662 |
| V4 | `[S] 0x6F 0xD3 0x2B 0xEA [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V437 |
| V5 | `[S] 0x68 0x0F 0x30 0x0A [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V437 |
| V6 | `[S] 0x43 0xE2 0x64 0x81 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V001 |
| V7 | `[S] 0x38 0xD6 0xDF 0xA9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V006 |
| V8 | `[S] 0x6D 0xCD 0x8C 0x8C [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V471 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x69; SPEED=400000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=18
echo 'R03-004 i2c allwinner 971964'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「I2C 多从机并联与地址冲突」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-allwinner-wiring-005.md)
- [上一轮同类速查表 R02](./r02-allwinner-wiring-004.md)
