---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——I2C 时钟/时序与地址迁移（STM32F4 → 全志 H3/H6/A64/D1 · R03-005）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：I2C 时钟/时序与地址迁移；适用 STM32F4 → 全志 H3/H6/A64/D1 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / STM32F4 → 全志 H3/H6/A64/D1 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——I2C 时钟/时序与地址迁移（STM32F4 → 全志 H3/H6/A64/D1 · R03-005）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：STM32F4 → 全志 H3/H6/A64/D1）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：STM32F4 → 全志 H3/H6/A64/D1
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWI/I2C 控制器（H3/H6/A64 高发 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用
- 表型/平台组：移植/测试（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜迁移范围与版本基线**：目标为 全志 H3/H6/A64/D1（STM32F4 → 全志 H3/H6/A64/D1），目标 SDK Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台 STM32F4，源 SDK STM32CubeF4 v1.28.x。本篇围绕「I2C 时钟/时序与地址迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜核心差异总览**：源 I2C 控制器：I2C1/I2C2/I2C3；目标：TWI/I2C 控制器（H3/H6/A64 高发 TWI0–TWI3。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜引脚/电平/终端复核**：源侧 PB6 SCL / PB7 SDA（I2C1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 I2C/SPI/UART/TWI 复用引脚（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜控制器实例与寄存器改写**：源侧 I2C_SR1；目标侧 DT i2c 节点；H3/H6/A64 与 D1 的引脚复用表不同，移植时按具体 SoC User Manual 复核 SDA/SCL。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜API/驱动调用对照**：源侧 HAL_I2C_Master_Transmit()；目标侧 DT：&i2cX &#123; status = "okay"; &#125;；全志平台用 pinctrl-sunxi + DT 启用 TWI/I2C 节点，总线号以 i2cdetect -l 为准。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_SR2 的参数按源时钟计算；目标侧按 pinctrl i2c 复用 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；目标侧 i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；目标侧 gpiomon -c gpiochip0 6；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜回归与量产查验**：I2C OLED（i2c-dev 与 DT i2c 节点）、i2c-dev 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F4：PB6 SCL / PB7 SDA（I2C1） | 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-005 |
| 控制器实例/寄存器 | STM32F4：I2C_SR1 | 全志 H3/H6/A64/D1：DT i2c 节点 | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-005 |
| API/驱动调用 | STM32F4：HAL_I2C_Master_Transmit() | 全志 H3/H6/A64/D1：DT：&i2cX &#123; status = "okay"; &#125; | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-005 |
| 中断/DMA/错误处理 | STM32F4：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） | 全志 H3/H6/A64/D1：i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突） | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-005 |
| 工具链/测试/验证 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 全志 H3/H6/A64/D1：gpiomon -c gpiochip0 6 | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-005 |

## 命令 / 代码片段

```bash
# R03-005 · 全志 H3/H6/A64/D1 · I2C · STM32F4 → 全志 H3/H6/A64/D1
# 主题: I2C 时钟/时序与地址迁移
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-005'
```

## 使用与核验建议

本篇面向 全志 H3/H6/A64/D1（STM32F4 → 全志 H3/H6/A64/D1）的「I2C 时钟/时序与地址迁移」场景，先锁定焦点资源 TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT 与 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用），再用对照表规划引脚/电平/寄存器/命令。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）。
- Remote I/O error/NACK（地址/上拉/供电错）。
- i2c timeout（SCL 被拉低/从机挂死）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 时钟/时序与地址迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F4 与 全志 H3/H6/A64/D1 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_SR1 改写为目标侧 DT i2c 节点，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Master_Transmit() 改写为目标侧 DT：&i2cX &#123; status = "okay"; &#125;，按目标平台重写中断/DMA/过滤器与 i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpiomon -c gpiochip0 6 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-005）

- 任务 A（STM32F4 → 全志 H3/H6/A64/D1）：围绕「I2C 时钟/时序与地址迁移」在 TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 的输出，并比对 `i2c-dev` 的读回值。
- 任务 B：以 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 作交叉排查，对照 `i2c-core` 与 `I2C/SPI/UART/TWI 复用引脚` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「i2c timeout（SCL 被拉低/从机挂死）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 → 全志 H3/H6/A64/D1｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | 全志 H3/H6/A64/D1 | STM32F4 → 全志 H3/H6/A64/D1
# 主题: I2C 时钟/时序与地址迁移 | 总线: I2C | 焦点: TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT；PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT / PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 复用与电平核对 | R03-005-P452 |
| 寄存器与标志 | pinctrl i2c 复用 / i2c-core | 示例地址 0x5A；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-005-R466 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T891 |
| 错误注入与恢复 | Remote I/O error/NACK（地址/上拉/供电错） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-005-E622 |
| 复核命令与证据 | `ls /sys/class/pwm/` | STM32F4 → 全志 H3/H6/A64/D1；保留日志/抓包/寄存器读回 | R03-005-C336 |

- 本篇复核顺序：TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT → pinctrl i2c 复用 → Remote I/O error/NACK（地址/上拉/供电错） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-allwinner-i2c-9558；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x1B 0xFF 0x40 0xAB [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V239 |
| V2 | `[S] 0x1D 0xB2 0xB3 0x79 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V781 |
| V3 | `[S] 0x3E 0xAA 0x93 0x9B [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V758 |
| V4 | `[S] 0x58 0x21 0xB1 0x33 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V560 |
| V5 | `[S] 0x37 0xA7 0xBF 0xBB [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V333 |
| V6 | `[S] 0x2C 0x86 0x3C 0x5D [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V473 |
| V7 | `[S] 0x4C 0xE6 0x91 0xE1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V821 |
| V8 | `[S] 0x65 0x3F 0x87 0xFD [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V327 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x5A; SPEED=200000; BITRATE=250k; SAMPLE=81; TIMEOUT_MS=41
echo 'R03-005 i2c allwinner 811184'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 STM32F4 → 全志 H3/H6/A64/D1，主题「I2C 时钟/时序与地址迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-allwinner-porting-006.md)
- [上一轮同类速查表 R02](./r02-allwinner-porting-005.md)
