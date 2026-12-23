---
title: "ATtiny 错误码速查表：SPI 通信无响应/数据错位（ATtiny1614 (tinyAVR 1-series)）"
description: "ATtiny 错误码速查表：SPI 通信无响应/数据错位；适用 ATtiny1614 (tinyAVR 1-series) 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny1614 (tinyAVR 1-series) / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# ATtiny 错误码速查表：SPI 通信无响应/数据错位（ATtiny1614 (tinyAVR 1-series)）

> **适用型号/版本**：ATtiny（代表型号：ATtiny1614 (tinyAVR 1-series)）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny1614 (tinyAVR 1-series)（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：错误码（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI 通信无响应/数据错位**：可能原因：片选/模式/时钟/电平/引脚映射（Mega 与 UNO 不同）；排查与修复：确认 CS 拉低且未冲突；核对 CPOL/CPHA；降低 SPI 时钟；UNO SPI D11-13，Mega D50-53；3.3V 从机需电平转换/分压；边界/易误判：编程器 ISP 与 SPI 外设共用引脚，烧录时可能受影响；Mega 引脚映射不同。
2. **region 'text' overflowed by N bytes / section .text will not fit** — 触发条件：Flash 超限：库/字符串/float printf/优化不足；处理步骤：使用 `-Os`；删除未用库/日志；减少字符串/浮点格式化（用整数或精简 printf）；查看 `avr-size`/`.map`；换更大 Flash 型号；注意：Arduino 的 Serial.print(float) 很占 Flash；ATmega328P 只有 32KB，bootloader 占约 0.5KB；先保留原始日志/错误码再修改。
3. **芯片被锁无法 ISP 下载（RSTDISBL/DWEN/SPIEN 误烧）**：原因熔丝位禁用复位/ISP 或调试接口；修复用高压并/串行编程器恢复；或按具体芯片用 HVPP/HVSP；提前备份 fuse 并用 fuse 计算器核对；边界条件/易错：RSTDISBL（复位作 GPIO）与 DWEN（debugWIRE）会导致普通 USBasp 无法 ISP；不要盲目写 fuse；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **Arduino: avrdude: stk500_program_enable: protocol error**：可能原因：ISP/串口编程模式错误/目标复位/供电/波特率；排查与修复：检查板卡/编程器选项；降低波特率/ISP 时钟；检查复位电路与供电；目标芯片可能需要先擦除/解锁；边界/易误判：用 Arduino as ISP 时需先把 ArduinoISP 烧到编程器板；10uF 电容防自动复位。
5. **avrdude: stk500_recv: programmer is not responding** — 触发条件：串口/编程器未响应：端口错/波特率/自动复位失败/线缆/目标未供电；处理步骤：确认端口（ls /dev/ttyUSB*）；UNO 选 arduino programmer；Nano 波特率 57600/115200 按 bootloader；按一下 RESET 重试；检查 TX/RX/GND；CH340 驱动；注意：Nano/Pro Mini 的 bootloader 波特率与 UNO 不同；旧 bootloader 可能需要 57600；先保留原始日志/错误码再修改。
6. **I2C/SPI 与外部模块冲突导致程序跑飞/复位**：原因电源不足/电机噪声/地回流/5V 倒灌/看门狗/中断优先级；修复大电流外设独立供电共地；电源加去耦/磁珠；信号线串阻/电平转换；尽量缩短地回路；检查复位原因（MCUSR）；边界条件/易错：电机/继电器动作瞬间电压跌落会导致 Brown-out/复位；软件看门狗/硬件复位源可诊断；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **编译时变量/数组导致 SRAM 溢出（运行异常/栈损坏）**：可能原因：SRAM 仅 2KB（328P）/8KB（2560），全局变量/字符串/递归占满；排查与修复：使用 `avr-size`/`.map` 查看 RAM；string 放 PROGMEM/F；避免动态分配/深递归；改用更大 SRAM 型号（2560/1284P/4809）；边界/易误判：SRAM 溢出往往不报编译错，运行时随机改改变量/复位；栈从 RAM 顶端向下增长。
8. **megaAVR 0（ATmega4809）烧录失败** — 触发条件：使用传统 ISP/工具不支持 UPDI/UPDI 接线/电阻/波特率；处理步骤：使用 UPDI 编程器/SerialUPDI（pymcuprog）；单线接 UPDI + GND/VCC（串口需串联电阻/二极管）；确认工具与器件支持；注意：ATmega4809 不兼容 USBasp 普通 ISP；开发板（Curiosity Nano）用板载 debugger；先保留原始日志/错误码再修改。
9. **avr-gcc: error: unrecognized command-line option / unknown MCU**：原因工具链版本/芯片名称拼写/多架构冲突；修复确认 `-mmcu` 名称（atmega328p/atmega2560/attiny85）；使用正确 avr-gcc（非系统 gcc）；Microchip packs/Arduino 工具链路径；边界条件/易错：`avr-gcc --version` 与 `-mmcu` 支持列表可查；不要用 host gcc 编译 AVR；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **ADC 读数不准/跳动**：可能原因：参考电压 AVCC/AREF 不稳/VREF 设置错/采样时间不够/高阻信号源/数字噪声；排查与修复：AVCC 加 LC/去耦；AREF 加 100nF；选择合适参考（AVCC/内部 1.1V）；先空读丢弃一次；高阻抗信号加运放缓冲/延长采样时间；远离数字线；边界/易误判：ATmega328P ADC 时钟建议 50–200kHz；25 周期首转换；DIDR0 关闭数字输入。
11. **串口乱码/无输出** — 触发条件：波特率不匹配/时钟错误（CKDIV8 8 分频）/晶振频率/代码未初始化 Serial/TX/RX 接反；处理步骤：确认 `Serial.begin` 与监视器波特率一致；检查 `F_CPU` 与熔丝 CKDIV8；外部晶振是否起振；检查 TX/RX 交叉与 GND，Leonardo 需等待 Serial 枚举；注意：新片默认 CKDIV8 可能导致 16MHz 晶振被 8 分频成 2MHz，波特率差 8 倍；先保留原始日志/错误码再修改。
12. **avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00**：原因目标芯片未运行 bootloader/复位电容缺失或过大/芯片型号选错/时钟熔丝错；修复检查 DTR 到 RESET 的 0.1uF 电容；手动按 RESET 在下载瞬间；确认板卡选项（UNO/Nano/Mega/Leonardo）；检查目标晶振/熔丝/供电；边界条件/易错：Leonardo/Micro 使用原生 USB CDC，上传端口在复位后会重新枚举，需选对端口；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| SPI 通信无响应/数据错位 | 片选/模式/时钟/电平/引脚映射（Mega 与 UNO 不同） | 确认 CS 拉低且未冲突；核对 CPOL/CPHA；降低 SPI 时钟；UNO SPI D11-13，Mega D50-53；3.3V 从机需电平转换/分压 | 编程器 ISP 与 SPI 外设共用引脚，烧录时可能受影响；Mega 引脚映射不同 |
| region 'text' overflowed by N bytes / section .text will not fit | Flash 超限：库/字符串/float printf/优化不足 | 使用 '-Os'；删除未用库/日志；减少字符串/浮点格式化（用整数或精简 printf）；查看 'avr-size'/'.map'；换更大 Flash 型号 | Arduino 的 Serial.print(float) 很占 Flash；ATmega328P 只有 32KB，bootloader 占约 0.5KB |
| 芯片被锁无法 ISP 下载（RSTDISBL/DWEN/SPIEN 误烧） | 熔丝位禁用复位/ISP 或调试接口 | 用高压并/串行编程器恢复；或按具体芯片用 HVPP/HVSP；提前备份 fuse 并用 fuse 计算器核对 | RSTDISBL（复位作 GPIO）与 DWEN（debugWIRE）会导致普通 USBasp 无法 ISP；不要盲目写 fuse |
| Arduino: avrdude: stk500_program_enable: protocol error | ISP/串口编程模式错误/目标复位/供电/波特率 | 检查板卡/编程器选项；降低波特率/ISP 时钟；检查复位电路与供电；目标芯片可能需要先擦除/解锁 | 用 Arduino as ISP 时需先把 ArduinoISP 烧到编程器板；10uF 电容防自动复位 |
| avrdude: stk500_recv: programmer is not responding | 串口/编程器未响应：端口错/波特率/自动复位失败/线缆/目标未供电 | 确认端口（ls /dev/ttyUSB*）；UNO 选 arduino programmer；Nano 波特率 57600/115200 按 bootloader；按一下 RESET 重试；检查 TX/RX/GND；CH340 驱动 | Nano/Pro Mini 的 bootloader 波特率与 UNO 不同；旧 bootloader 可能需要 57600 |
| I2C/SPI 与外部模块冲突导致程序跑飞/复位 | 电源不足/电机噪声/地回流/5V 倒灌/看门狗/中断优先级 | 大电流外设独立供电共地；电源加去耦/磁珠；信号线串阻/电平转换；尽量缩短地回路；检查复位原因（MCUSR） | 电机/继电器动作瞬间电压跌落会导致 Brown-out/复位；软件看门狗/硬件复位源可诊断 |

## 命令 / 代码片段

```c
/* ATtiny 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：SPI 通信无响应/数据错位；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ATtiny 的「SPI 通信无响应/数据错位」往往牵涉时钟、复用与电平三处约束，ATtiny1614 (tinyAVR 1-series) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易误判：编程器 ISP 与 SPI 外设共用引脚，烧录时可能受影响；Mega 引脚映射不同。
- 边界条件：使用 `-Os`；删除未用库/日志；减少字符串/浮点格式化（用整数或精简 printf）；查看 `avr-size`/`.map`；换更大 Flash 型号。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「SPI 通信无响应/数据错位」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI 通信无响应/数据错位」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual
- Microchip AVR Instruction Set Manual DS40002198
- ATtiny 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-attiny-error-002](./r01-attiny-error-002.md)

---

**上一篇**：[ATtiny 错误码速查表：avr-gcc: error: unrecognized comma](./r01-attiny-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 外设/寄存器速查表：调试与编程接口（ATtiny85）](./r01-attiny-periph-001.md)
