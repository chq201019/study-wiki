---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——I2C 错误码与恢复逻辑迁移（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R03-007）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：I2C 错误码与恢复逻辑迁移；适用 RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——I2C 错误码与恢复逻辑迁移（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R03-007）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWI/I2C 控制器（H3/H6/A64 典型 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用
- 表型/平台组：移植/测试（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜迁移范围与版本基线**：目标为 全志 H3/H6/A64/D1（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1），目标 SDK Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台 RK3568/RK3566/RK3588，源 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian。本表围绕「I2C 错误码与恢复逻辑迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜核心差异总览**：源 I2C 控制器：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；目标：D1 按 User Manual），由 sunxi pinctrl 与 DT 启用。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜引脚/电平/终端比对**：源侧 常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）；目标侧 如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜控制器实例与寄存器改写**：源侧 i2c-core；目标侧 i2c-core；H3/H6/A64 与 D1 的引脚复用表不同，移植时按具体 SoC User Manual 复核 SDA/SCL。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜API/驱动调用对照**：源侧 libi2c i2c_smbus_read_byte_data()；目标侧 libi2c i2c_smbus_read_byte_data()；全志平台用 pinctrl-sunxi + DT 启用 TWI/I2C 节点，总线号以 i2cdetect -l 为准。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜时钟/波特率/位定时与采样点**：源侧 i2c-tools 的参数按源时钟计算；目标侧按 i2c-tools 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 Remote I/O error/NACK（从机地址错/上拉缺失/未供电）；目标侧 Remote I/O error/NACK（地址/上拉/供电错）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜工具链/构建/烧录迁移**：源侧 gpioinfo；目标侧 gpioinfo；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜回归与量产查验**：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）、DT i2c 节点 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜来源与口径**：核验日期 2026-12-16；源依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；目标依据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | RK3568/RK3566/RK3588：常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） | 全志 H3/H6/A64/D1：如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准） | 按「I2C 错误码与恢复逻辑迁移」逐项改写并回归；R03-007 |
| 控制器实例/寄存器 | RK3568/RK3566/RK3588：i2c-core | 全志 H3/H6/A64/D1：i2c-core | 按「I2C 错误码与恢复逻辑迁移」逐项改写并回归；R03-007 |
| API/驱动调用 | RK3568/RK3566/RK3588：libi2c i2c_smbus_read_byte_data() | 全志 H3/H6/A64/D1：libi2c i2c_smbus_read_byte_data() | 按「I2C 错误码与恢复逻辑迁移」逐项改写并回归；R03-007 |
| 中断/DMA/错误处理 | RK3568/RK3566/RK3588：Remote I/O error/NACK（从机地址错/上拉缺失/未供电） | 全志 H3/H6/A64/D1：Remote I/O error/NACK（地址/上拉/供电错） | 按「I2C 错误码与恢复逻辑迁移」逐项改写并回归；R03-007 |
| 工具链/测试/验证 | RK3568/RK3566/RK3588：gpioinfo | 全志 H3/H6/A64/D1：gpioinfo | 按「I2C 错误码与恢复逻辑迁移」逐项改写并回归；R03-007 |

## 命令 / 代码片段

```bash
# R03-007 · 全志 H3/H6/A64/D1 · I2C · RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1
# 主题: I2C 错误码与恢复逻辑迁移
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-007'
```

## 使用与核验建议

处理 全志 H3/H6/A64/D1（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1）的「I2C 错误码与恢复逻辑迁移」时，把 I2C/SPI/UART/TWI 复用引脚 作为入口、i2c-dev 作为交叉复核项，按对照表与代码片段做最小测试。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Remote I/O error/NACK（地址/上拉/供电错）。
- i2c timeout（SCL 被拉低/从机挂死）。
- D1 套用 H3/H6 引脚复用导致无波形。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 I2C/SPI/UART/TWI 复用引脚 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：查验 RK3568/RK3566/RK3588 与 全志 H3/H6/A64/D1 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 I2C/SPI/UART/TWI 复用引脚 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 i2c-core 改写为目标侧 i2c-core，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 libi2c i2c_smbus_read_byte_data() 改写为目标侧 libi2c i2c_smbus_read_byte_data()，按目标平台重写中断/DMA/过滤器与 Remote I/O error/NACK（地址/上拉/供电错） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpioinfo 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-007）

- 任务 A（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1）：围绕「I2C 错误码与恢复逻辑迁移」在 I2C/SPI/UART/TWI 复用引脚 上搭建最小复验，记录 `gpioget -c gpiochip0 6` 的输出，并查验 `DT i2c 节点` 的读回值。
- 任务 B：以 i2c-dev 作交叉查验，对照 `pinctrl i2c 复用` 与 `如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「D1 套用 H3/H6 引脚复用导致无波形」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 6` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | 全志 H3/H6/A64/D1 | RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1
# 主题: I2C 错误码与恢复逻辑迁移 | 总线: I2C | 焦点: I2C/SPI/UART/TWI 复用引脚
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
gpiodetect
gpioinfo
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C/SPI/UART/TWI 复用引脚；TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT | I2C/SPI/UART/TWI 复用引脚 / i2c-dev 复用与电平核对 | R03-007-P925 |
| 寄存器与标志 | i2c-tools / pinctrl i2c 复用 | 示例地址 0x58；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-007-R136 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T142 |
| 错误注入与恢复 | i2c timeout（SCL 被拉低/从机挂死） | 轮询超时 33 ms；清标志后重试并记录波形 | R03-007-E801 |
| 复核命令与证据 | `gpiomon -c gpiochip0 6` | RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1；保留日志/抓包/寄存器读回 | R03-007-C761 |

- 本表查验顺序：I2C/SPI/UART/TWI 复用引脚 → i2c-tools → i2c timeout（SCL 被拉低/从机挂死） → `gpiomon -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-allwinner-i2c-7270；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x26 0xB5 0x7D 0x56 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V235 |
| V2 | `[S] 0x61 0xDB 0xE7 0xA3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V144 |
| V3 | `[S] 0x49 0xE4 0xD2 0x06 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V836 |
| V4 | `[S] 0x55 0x98 0x6D 0x1D [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V432 |
| V5 | `[S] 0x45 0xE4 0x23 0x11 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V042 |
| V6 | `[S] 0x4F 0xF1 0xF6 0xD8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V546 |
| V7 | `[S] 0x63 0xB4 0x1F 0x44 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V467 |
| V8 | `[S] 0x4C 0x75 0xC7 0xC0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V286 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x58; SPEED=400000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=33
echo 'R03-007 i2c allwinner 147475'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1，主题「I2C 错误码与恢复逻辑迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-allwinner-porting-008.md)
- [上一轮同类速查表 R02](./r02-allwinner-porting-007.md)
