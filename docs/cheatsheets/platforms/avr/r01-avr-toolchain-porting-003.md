---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 ATmega328P：UART/I2C/SPI 外设（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 ATmega328P：UART/I2C/SPI 外设；适用 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 / avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x"
sources:
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）"
  - "Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 ATmega328P：UART/I2C/SPI 外设（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：移植/验证（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **串口与总线引脚**：源（ATtiny）ATtiny：I2C PB0 (SDA/MOSI)/PB2 (SCL/SCK)，SPI PB0/PB2，UART PB2（软件串口）/PB1（软件串口）；目标（ATmega328P）ATmega328P：I2C A4 (PC4)/A5 (PC5)，SPI D11 (PB3)/D13 (PB5)，UART D1 (PD1/TXD)/D0 (PD0/RXD)；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
2. **回归验证与验收** — ATtiny 侧：源平台基线：ATtiny；ATmega328P 侧：目标平台：ATmega328P；从 ATtiny 迁到 ATmega328P 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
3. **中断与定时器**：源（ATtiny）ATtiny：AVR 8-bit RISC 1–20 MHz 的中断/定时器体系；目标（ATmega328P）ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
4. **ADC/PWM/定时器精度** — ATtiny 侧：ATtiny：1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；ATmega328P 侧：ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；从 ATtiny 迁到 ATmega328P 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
5. **GPIO 与外设 API**：源（ATtiny）Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；目标（ATmega328P）Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；迁移动作/验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino AVR 实现；保留统一超时/错误码。
6. **错误码与诊断** — ATtiny 侧：ATtiny 示例：avrdude: stk500_recv: programmer is not responding；ATmega328P 侧：ATmega328P 示例：avrdude: stk500_recv: programmer is not responding；从 ATtiny 迁到 ATmega328P 时执行并验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
7. **中断优先级与实时性**：源（ATtiny）ATtiny 中断/RTOS：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x；目标（ATmega328P）ATmega328P 中断/RTOS：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
8. **DMA 通道与缓存一致性** — ATtiny 侧：ATtiny 存储/DMA：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；ATmega328P 侧：ATmega328P 存储/DMA：32 KB Flash，2 KB SRAM，1 KB EEPROM；从 ATtiny 迁到 ATmega328P 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
9. **GPIO 上电默认态与输出驱动**：源（ATtiny）ATtiny 上电默认：1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V）；输出能力见数据手册；目标（ATmega328P）ATmega328P 上电默认：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
10. **工具链构建** — ATtiny 侧：ATtiny：`arduino-cli compile --fqbn arduino:avr:uno .`；ATmega328P 侧：ATmega328P：`arduino-cli compile --fqbn arduino:avr:uno .`；从 ATtiny 迁到 ATmega328P 时执行并验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
11. **引脚复用表与原理图核对**：源（ATtiny）ATtiny 引脚示例：PB0 (ATtiny85)、PB1 (ATtiny85)、PB2 (ATtiny85)；目标（ATmega328P）ATmega328P 引脚示例：D0 (PD0)、D1 (PD1)、D2 (PD2)；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
12. **时钟与主频** — ATtiny 侧：ATtiny：AVR 8-bit RISC 1–20 MHz；ATmega328P 侧：ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）；从 ATtiny 迁到 ATmega328P 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。

## 对照表

| 迁移项 | 源平台：ATtiny | 目标平台：ATmega328P | 迁移动作/验收 |
| --- | --- | --- | --- |
| 串口与总线引脚 | ATtiny：I2C PB0 (SDA/MOSI)/PB2 (SCL/SCK)，SPI PB0/PB2，UART PB2（软件串口）/PB1（软件串口） | ATmega328P：I2C A4 (PC4)/A5 (PC5)，SPI D11 (PB3)/D13 (PB5)，UART D1 (PD1/TXD)/D0 (PD0/RXD) | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 回归验证与验收 | 源平台基线：ATtiny | 目标平台：ATmega328P | 按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号 |
| 中断与定时器 | ATtiny：AVR 8-bit RISC 1–20 MHz 的中断/定时器体系 | ATmega328P：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V） 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| ADC/PWM/定时器精度 | ATtiny：1.8–5.5V（频率随电压降额，ATtiny85 @20MHz 需 4.5–5.5V） | ATmega328P：5V（16 MHz）；3.3V 版本 8 MHz；GPIO 5V 逻辑非 1.8V 容忍 | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |
| GPIO 与外设 API | Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH) | Arduino AVR：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH) | 先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino AVR 实现；保留统一超时/错误码 |
| 错误码与诊断 | ATtiny 示例：avrdude: stk500_recv: programmer is not responding | ATmega328P 示例：avrdude: stk500_recv: programmer is not responding | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：ATmega328P
# 主题：从 ATtiny 迁到 ATmega328P：UART/I2C/SPI 外设
# Arduino CLI 编译（Arduino CLI 1.x / AVR Core 1.8.6）
arduino-cli compile --fqbn arduino:avr:uno .
# Arduino CLI 上传（Arduino CLI 1.x）
arduino-cli upload -p /dev/ttyUSB0 --fqbn arduino:avr:uno .
# 查看开发板/端口（Arduino CLI 1.x）
arduino-cli board list && arduino-cli board listall | grep -i avr
# PlatformIO 编译烧录（PlatformIO Core 6.x）
pio run -e uno -t upload && pio device monitor -b 115200
```

## 使用与核验建议

排查 AVR 工具链/熔丝/ISP 的「从 ATtiny 迁到 ATmega328P：UART/I2C/SPI 外设」问题时，先对照本表确认 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：**串口与总线引脚**：源（ATtiny）ATtiny：I2C PB0 (SDA/MOSI)/PB2 (SCL/SCK)，SPI PB0/PB2，UART PB2（软件串口）/PB1（软件串口）；目标（ATmega328P）ATmega328P：I2C A4 (PC4)/A5 (PC5)，SPI D11 (PB3)/D。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ATtiny 迁到 ATmega328P）

- 从 ATtiny 迁到 ATmega328P 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ATtiny 迁到 ATmega328P 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ATtiny 迁到 ATmega328P 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ATtiny 迁到 ATmega328P 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ATtiny 迁到 ATmega328P 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Microchip AVR Instruction Set Manual DS40002198
- avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）
- Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-avr-toolchain-porting-004](./r01-avr-toolchain-porting-004.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega32U4 迁到 ATmega32](./r01-avr-toolchain-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到其他 AVR：中](./r01-avr-toolchain-porting-004.md)
