---
title: "ATmega328P 错误码速查表：Arduino: avrdude: stk500_program_e…（ATmega328PB）"
description: "ATmega328P 错误码速查表：Arduino: avrdude: stk500_program_e…；适用 ATmega328PB 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328PB / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# ATmega328P 错误码速查表：Arduino: avrdude: stk500_program_e…（ATmega328PB）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328PB）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328PB（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：错误码（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Arduino: avrdude: stk500_program_enable: protocol error**：可能原因：ISP/串口编程模式错误/目标复位/供电/波特率；排查与修复：检查板卡/编程器选项；降低波特率/ISP 时钟；检查复位电路与供电；目标芯片可能需要先擦除/解锁；边界/易误判：用 Arduino as ISP 时需先把 ArduinoISP 烧到编程器板；10uF 电容防自动复位。
2. **avrdude: stk500_recv: programmer is not responding** — 触发条件：串口/编程器未响应：端口错/波特率/自动复位失败/线缆/目标未供电；处理步骤：确认端口（ls /dev/ttyUSB*）；UNO 选 arduino programmer；Nano 波特率 57600/115200 按 bootloader；按一下 RESET 重试；检查 TX/RX/GND；CH340 驱动；注意：Nano/Pro Mini 的 bootloader 波特率与 UNO 不同；旧 bootloader 可能需要 57600；先保留原始日志/错误码再修改。
3. **SPI 通信无响应/数据错位**：原因片选/模式/时钟/电平/引脚映射（Mega 与 UNO 不同）；修复确认 CS 拉低且未冲突；核对 CPOL/CPHA；降低 SPI 时钟；UNO SPI D11-13，Mega D50-53；3.3V 从机需电平转换/分压；边界条件/易错：编程器 ISP 与 SPI 外设共用引脚，烧录时可能受影响；Mega 引脚映射不同；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **multiple definition of `...` / undefined reference to `...`**：可能原因：源文件/库重复包含或链接顺序/缺少实现；排查与修复：头文件只声明并加 include guard；函数实现放 .c 只编译一次；检查库链接顺序与重复库；Arduino 项目避免同名 .ino/.cpp 重复定义；边界/易误判：Arduino IDE 会自动拼接 .ino；多文件项目注意函数原型/全局变量定义位置。
5. **region 'text' overflowed by N bytes / section .text will not fit** — 触发条件：Flash 超限：库/字符串/float printf/优化不足；处理步骤：使用 `-Os`；删除未用库/日志；减少字符串/浮点格式化（用整数或精简 printf）；查看 `avr-size`/`.map`；换更大 Flash 型号；注意：Arduino 的 Serial.print(float) 很占 Flash；ATmega328P 只有 32KB，bootloader 占约 0.5KB；先保留原始日志/错误码再修改。
6. **ADC 读数不准/跳动**：原因参考电压 AVCC/AREF 不稳/VREF 设置错/采样时间不够/高阻信号源/数字噪声；修复 AVCC 加 LC/去耦；AREF 加 100nF；选择合适参考（AVCC/内部 1.1V）；先空读丢弃一次；高阻抗信号加运放缓冲/延长采样时间；远离数字线；边界条件/易错：ATmega328P ADC 时钟建议 50–200kHz；25 周期首转换；DIDR0 关闭数字输入；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **I2C 设备扫描不到/通信失败**：可能原因：SDA/SCL 接反/无上拉/电平不匹配/地址错/线太长；排查与修复：确认 A4=SDA/A5=SCL（UNO）；4.7kΩ 上拉到正确逻辑电平；5V 主控接 3.3V 从机需电平转换；用 I2C 扫描；缩短线/降速；边界/易误判：很多 3.3V 模块的 I2C 上拉到模块 VCC，5V 主控可能拉高到 5V 损坏从机；先测量。
8. **avrdude: device signature = 0x000000** — 触发条件：ISP 通信完全失败：接线错/目标未供电/复位脚被拉低/时钟太慢/SPI 引脚被占；处理步骤：检查 ISP 6 针 MOSI/MISO/SCK/RESET/VCC/GND；目标供电；降低 ISP 时钟 `-B 32`；确认目标未在复位/被外设占用；检查熔丝；注意：USBasp 3.3V/5V 跳线/供电；目标板外接电路可能干扰 ISP 信号；先保留原始日志/错误码再修改。
9. **串口乱码/无输出**：原因波特率不匹配/时钟错误（CKDIV8 8 分频）/晶振频率/代码未初始化 Serial/TX/RX 接反；修复确认 `Serial.begin` 与监视器波特率一致；检查 `F_CPU` 与熔丝 CKDIV8；外部晶振是否起振；检查 TX/RX 交叉与 GND，Leonardo 需等待 Serial 枚举；边界条件/易错：新片默认 CKDIV8 可能导致 16MHz 晶振被 8 分频成 2MHz，波特率差 8 倍；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **看门狗/WDT 反复复位或无法下载**：可能原因：WDTON fuse 启用或代码未停狗/看门狗周期太短/下载器复位时序；排查与修复：检查 WDTON fuse；代码正确初始化/喂狗；下载时用 ISP 并确保复位时序；降低熔丝改动风险；边界/易误判：ATmega328P WDT 可产生中断或系统复位，配置错误会循环复位。
11. **avr-gcc: error: unrecognized command-line option / unknown MCU** — 触发条件：工具链版本/芯片名称拼写/多架构冲突；处理步骤：确认 `-mmcu` 名称（atmega328p/atmega2560/attiny85）；使用正确 avr-gcc（非系统 gcc）；Microchip packs/Arduino 工具链路径；注意：`avr-gcc --version` 与 `-mmcu` 支持列表可查；不要用 host gcc 编译 AVR；先保留原始日志/错误码再修改。
12. **avrdude: expected signature for ATmega328P is 1E 95 0F**：原因所选 MCU 型号与实际芯片不符/芯片被锁/通信受干扰；修复读取实际 signature 判断芯片（如 ATmega328 vs 328P）；核对板卡/芯片选项；检查供电与线材；确认是否是克隆/兼容芯片；边界条件/易错：不要用 -F 强制忽略签名；先确认真实芯片与熔丝/锁定位；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| Arduino: avrdude: stk500_program_enable: protocol error | ISP/串口编程模式错误/目标复位/供电/波特率 | 检查板卡/编程器选项；降低波特率/ISP 时钟；检查复位电路与供电；目标芯片可能需要先擦除/解锁 | 用 Arduino as ISP 时需先把 ArduinoISP 烧到编程器板；10uF 电容防自动复位 |
| avrdude: stk500_recv: programmer is not responding | 串口/编程器未响应：端口错/波特率/自动复位失败/线缆/目标未供电 | 确认端口（ls /dev/ttyUSB*）；UNO 选 arduino programmer；Nano 波特率 57600/115200 按 bootloader；按一下 RESET 重试；检查 TX/RX/GND；CH340 驱动 | Nano/Pro Mini 的 bootloader 波特率与 UNO 不同；旧 bootloader 可能需要 57600 |
| SPI 通信无响应/数据错位 | 片选/模式/时钟/电平/引脚映射（Mega 与 UNO 不同） | 确认 CS 拉低且未冲突；核对 CPOL/CPHA；降低 SPI 时钟；UNO SPI D11-13，Mega D50-53；3.3V 从机需电平转换/分压 | 编程器 ISP 与 SPI 外设共用引脚，烧录时可能受影响；Mega 引脚映射不同 |
| multiple definition of '...' / undefined reference to '...' | 源文件/库重复包含或链接顺序/缺少实现 | 头文件只声明并加 include guard；函数实现放 .c 只编译一次；检查库链接顺序与重复库；Arduino 项目避免同名 .ino/.cpp 重复定义 | Arduino IDE 会自动拼接 .ino；多文件项目注意函数原型/全局变量定义位置 |
| region 'text' overflowed by N bytes / section .text will not fit | Flash 超限：库/字符串/float printf/优化不足 | 使用 '-Os'；删除未用库/日志；减少字符串/浮点格式化（用整数或精简 printf）；查看 'avr-size'/'.map'；换更大 Flash 型号 | Arduino 的 Serial.print(float) 很占 Flash；ATmega328P 只有 32KB，bootloader 占约 0.5KB |
| ADC 读数不准/跳动 | 参考电压 AVCC/AREF 不稳/VREF 设置错/采样时间不够/高阻信号源/数字噪声 | AVCC 加 LC/去耦；AREF 加 100nF；选择合适参考（AVCC/内部 1.1V）；先空读丢弃一次；高阻抗信号加运放缓冲/延长采样时间；远离数字线 | ATmega328P ADC 时钟建议 50–200kHz；25 周期首转换；DIDR0 关闭数字输入 |

## 命令 / 代码片段

```c
/* ATmega328P 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：Arduino: avrdude: stk500_program_e…；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

在 ATmega328PB 上落实「Arduino: avrdude: stk500_program_e…」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易误判：用 Arduino as ISP 时需先把 ArduinoISP 烧到编程器板；10uF 电容防自动复位。
- 边界条件：确认端口（ls /dev/ttyUSB*）；UNO 选 arduino programmer；Nano 波特率 57600/115200 按 bootloader；按一下 RESET 重试；检查 TX/RX/GND；CH340 驱动。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「Arduino: avrdude: stk500_program_e…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Arduino: avrdude: stk500_program_e…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega328P 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-atmega328p-error-007](./r01-atmega328p-error-007.md)

---

**上一篇**：[ATmega328P 错误码速查表：avrdude: stk500_recv: progra](./r01-atmega328p-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 错误码速查表：multiple definition of ... / u](./r01-atmega328p-error-005.md)
