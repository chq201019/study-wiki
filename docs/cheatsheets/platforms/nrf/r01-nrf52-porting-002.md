---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF54：时钟与延时（nRF52840 Dongle (PCA10059)）"
description: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF54：时钟与延时；适用 nRF52840 Dongle (PCA10059) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840 Dongle (PCA10059) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF54：时钟与延时（nRF52840 Dongle (PCA10059)）

> **适用型号/版本**：nRF52（代表型号：nRF52840 Dongle (PCA10059)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle (PCA10059)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：移植/验证（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 与外设 API**：源（nRF5340）nRF5 SDK：nRF5 SDK: nrf_gpio_cfg_output(pin); nrf_gpio_pin_set/clear/toggle(pin)；目标（nRF54）nRF5 SDK：nRF5 SDK: nrf_gpio_cfg_output(pin); nrf_gpio_pin_set/clear/toggle(pin)；迁移动作/验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 nRF5 SDK 实现；保留统一超时/错误码。
2. **存储与配置迁移** — nRF5340 侧：nRF5340：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF54 侧：nRF54：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；从 nRF5340 迁到 nRF54 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
3. **量产与恢复路径**：源（nRF5340）源平台：nRF5340；目标（nRF54）目标平台：nRF54；迁移动作/验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
4. **电气与逻辑电平** — nRF5340 侧：nRF5340：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；nRF54 侧：nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；从 nRF5340 迁到 nRF54 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
5. **串口日志与可观测性**：源（nRF5340）nRF5340：nRF Connect SDK v3.0.x / Zephyr 4.x；目标（nRF54）nRF54：nRF Connect SDK v3.0.x / Zephyr 4.x；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
6. **ADC/PWM/定时器精度** — nRF5340 侧：nRF5340：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；nRF54 侧：nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；从 nRF5340 迁到 nRF54 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
7. **UART/I2C/SPI 外设参数**：源（nRF5340）nRF5340 外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；目标（nRF54）nRF54 外设示例：GPIO（OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH）；UARTE（EasyDMA）（ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
8. **烧录与调试** — nRF5340 侧：nRF5340：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；nRF54 侧：nRF54：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；从 nRF5340 迁到 nRF54 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
9. **引脚/排针映射**：源（nRF5340）源 nRF5340 代表引脚：P0.00–P0.07、P0.06、P0.08；目标（nRF54）目标 nRF54 代表引脚：P1.00–P1.07、P1.04 / P1.05、P1.06 / P1.07；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO 复核。
10. **时钟与主频** — nRF5340 侧：nRF5340：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz；nRF54 侧：nRF54：Cortex-M33 128 MHz（nRF54H20 多核）；从 nRF5340 迁到 nRF54 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
11. **错误码与诊断**：源（nRF5340）nRF5340 示例：west: error: board 'nrf52840dk' not found / board target 错误；目标（nRF54）nRF54 示例：west: error: board 'nrf52840dk' not found / board target 错误；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
12. **启动配置与下载** — nRF5340 侧：nRF5340 启动/调试：RESET、SWDIO/SWCLK；nRF54 侧：nRF54 启动/调试：RESET、SWDIO/SWCLK；从 nRF5340 迁到 nRF54 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。

## 对照表

| 迁移项 | 源平台：nRF5340 | 目标平台：nRF54 | 迁移动作/验收 |
| --- | --- | --- | --- |
| GPIO 与外设 API | nRF5 SDK：nRF5 SDK: nrf_gpio_cfg_output(pin); nrf_gpio_pin_set/clear/toggle(pin) | nRF5 SDK：nRF5 SDK: nrf_gpio_cfg_output(pin); nrf_gpio_pin_set/clear/toggle(pin) | 先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 nRF5 SDK 实现；保留统一超时/错误码 |
| 存储与配置迁移 | nRF5340：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM | nRF54：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 量产与恢复路径 | 源平台：nRF5340 | 目标平台：nRF54 | 锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具 |
| 电气与逻辑电平 | nRF5340：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍 | nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍 | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |
| 串口日志与可观测性 | nRF5340：nRF Connect SDK v3.0.x / Zephyr 4.x | nRF54：nRF Connect SDK v3.0.x / Zephyr 4.x | 统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因 |
| ADC/PWM/定时器精度 | nRF5340：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍 | nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍 | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：nRF54
# 主题：从 nRF5340 迁到 nRF54：时钟与延时
# 环境检查（nRF Connect SDK v3.0.x / nRF Util 8.x）
west --version && nrfutil version && arm-none-eabi-gcc --version
# 初始化 NCS 工作区（nRF Connect SDK v3.0.x）
west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update
# 构建（board target）（nRF Connect SDK v3.0.x / Zephyr 4.x）
west build -b nrf54l15dk/nrf54l15/cpuapp --pristine app
# 网络核构建（nRF5340）（nRF Connect SDK v3.0.x）
west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf
```

## 使用与核验建议

在 nRF52840 Dongle (PCA10059) 上落实「从 nRF5340 迁到 nRF54：时钟与延时」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：**GPIO 与外设 API**：源（nRF5340）nRF5 SDK：nRF5 SDK: nrf_gpio_cfg_output(pin); nrf_gpio_pin_set/clear/toggle(pin)；目标（nRF54）nRF5 SDK：nRF5 SDK: nrf_gpio_cfg_output(pin);。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 nRF5340 迁到 nRF54）

- 从 nRF5340 迁到 nRF54 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 nRF5340 迁到 nRF54 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 nRF5340 迁到 nRF54 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 nRF5340 迁到 nRF54 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 nRF5340 迁到 nRF54 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x
- Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-nrf52-porting-010](./r01-nrf52-porting-010.md)

---

**上一篇**：[nRF52 移植/验证速查表：从 nRF52 迁到 nRF54：GPIO 与引脚映射（nRF52](./r01-nrf52-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 移植/验证速查表：从 nRF52 迁到 STM32F4：UART/I2C/SPI 外](./r01-nrf52-porting-003.md)
