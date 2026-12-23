---
title: "ATmega328P 错误码速查表：avrdude: stk500_getsync attempt …（ATmega328P-AU (Arduino Nano)）"
description: "ATmega328P 错误码速查表：avrdude: stk500_getsync attempt …；适用 ATmega328P-AU (Arduino Nano) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-AU (Arduino Nano) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# ATmega328P 错误码速查表：avrdude: stk500_getsync attempt …（ATmega328P-AU (Arduino Nano)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-AU (Arduino Nano)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-AU (Arduino Nano)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：错误码（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00**：可能原因：目标芯片未运行 bootloader/复位电容缺失或过大/芯片型号选错/时钟熔丝错；排查与修复：检查 DTR 到 RESET 的 0.1uF 电容；手动按 RESET 在下载瞬间；确认板卡选项（UNO/Nano/Mega/Leonardo）；检查目标晶振/熔丝/供电；边界/易误判：Leonardo/Micro 使用原生 USB CDC，上传端口在复位后会重新枚举，需选对端口。
2. **SPI 通信无响应/数据错位** — 触发条件：片选/模式/时钟/电平/引脚映射（Mega 与 UNO 不同）；处理步骤：确认 CS 拉低且未冲突；核对 CPOL/CPHA；降低 SPI 时钟；UNO SPI D11-13，Mega D50-53；3.3V 从机需电平转换/分压；注意：编程器 ISP 与 SPI 外设共用引脚，烧录时可能受影响；Mega 引脚映射不同；先保留原始日志/错误码再修改。
3. **multiple definition of `...` / undefined reference to `...`**：原因源文件/库重复包含或链接顺序/缺少实现；修复头文件只声明并加 include guard；函数实现放 .c 只编译一次；检查库链接顺序与重复库；Arduino 项目避免同名 .ino/.cpp 重复定义；边界条件/易错：Arduino IDE 会自动拼接 .ino；多文件项目注意函数原型/全局变量定义位置；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **megaAVR 0（ATmega4809）烧录失败**：可能原因：使用传统 ISP/工具不支持 UPDI/UPDI 接线/电阻/波特率；排查与修复：使用 UPDI 编程器/SerialUPDI（pymcuprog）；单线接 UPDI + GND/VCC（串口需串联电阻/二极管）；确认工具与器件支持；边界/易误判：ATmega4809 不兼容 USBasp 普通 ISP；开发板（Curiosity Nano）用板载 debugger。
5. **Arduino: avrdude: stk500_program_enable: protocol error** — 触发条件：ISP/串口编程模式错误/目标复位/供电/波特率；处理步骤：检查板卡/编程器选项；降低波特率/ISP 时钟；检查复位电路与供电；目标芯片可能需要先擦除/解锁；注意：用 Arduino as ISP 时需先把 ArduinoISP 烧到编程器板；10uF 电容防自动复位；先保留原始日志/错误码再修改。
6. **avrdude: ser_open: can't open device "/dev/ttyUSB0": No such file or directory / Permission denied**：原因设备未连接/驱动未装/设备名变化/权限不足；修复 `lsusb`/`dmesg` 查设备；安装 CH340/CP210x 驱动；将用户加入 dialout 组并重新登录；检查 ModemManager 是否占用（可禁用）；边界条件/易错：不同 USB-TTL 芯片驱动不同；克隆 CH340 可能需要特定驱动；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **avrdude: expected signature for ATmega328P is 1E 95 0F**：可能原因：所选 MCU 型号与实际芯片不符/芯片被锁/通信受干扰；排查与修复：读取实际 signature 判断芯片（如 ATmega328 vs 328P）；核对板卡/芯片选项；检查供电与线材；确认是否是克隆/兼容芯片；边界/易误判：不要用 -F 强制忽略签名；先确认真实芯片与熔丝/锁定位。
8. **Bootloader 损坏/无法通过 USB 上传（Leonardo/Micro）** — 触发条件：Caterina bootloader 缺失/损坏/USB 描述符/时钟/复位时序；处理步骤：用 ISP 重新烧录 Caterina bootloader 并配置正确 fuse/锁定位；按复位键 8 秒进入 bootloader 模式；换 USB 线/口；注意：Leonardo 复位后 bootloader 只运行约 8 秒；Win 驱动/端口变化；Pro Micro 时钟/电压版本选错；先保留原始日志/错误码再修改。
9. **avrdude: device signature = 0x000000**：原因 ISP 通信完全失败：接线错/目标未供电/复位脚被拉低/时钟太慢/SPI 引脚被占；修复检查 ISP 6 针 MOSI/MISO/SCK/RESET/VCC/GND；目标供电；降低 ISP 时钟 `-B 32`；确认目标未在复位/被外设占用；检查熔丝；边界条件/易错：USBasp 3.3V/5V 跳线/供电；目标板外接电路可能干扰 ISP 信号；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **region 'text' overflowed by N bytes / section .text will not fit**：可能原因：Flash 超限：库/字符串/float printf/优化不足；排查与修复：使用 `-Os`；删除未用库/日志；减少字符串/浮点格式化（用整数或精简 printf）；查看 `avr-size`/`.map`；换更大 Flash 型号；边界/易误判：Arduino 的 Serial.print(float) 很占 Flash；ATmega328P 只有 32KB，bootloader 占约 0.5KB。
11. **I2C 设备扫描不到/通信失败** — 触发条件：SDA/SCL 接反/无上拉/电平不匹配/地址错/线太长；处理步骤：确认 A4=SDA/A5=SCL（UNO）；4.7kΩ 上拉到正确逻辑电平；5V 主控接 3.3V 从机需电平转换；用 I2C 扫描；缩短线/降速；注意：很多 3.3V 模块的 I2C 上拉到模块 VCC，5V 主控可能拉高到 5V 损坏从机；先测量；先保留原始日志/错误码再修改。
12. **串口乱码/无输出**：原因波特率不匹配/时钟错误（CKDIV8 8 分频）/晶振频率/代码未初始化 Serial/TX/RX 接反；修复确认 `Serial.begin` 与监视器波特率一致；检查 `F_CPU` 与熔丝 CKDIV8；外部晶振是否起振；检查 TX/RX 交叉与 GND，Leonardo 需等待 Serial 枚举；边界条件/易错：新片默认 CKDIV8 可能导致 16MHz 晶振被 8 分频成 2MHz，波特率差 8 倍；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00 | 目标芯片未运行 bootloader/复位电容缺失或过大/芯片型号选错/时钟熔丝错 | 检查 DTR 到 RESET 的 0.1uF 电容；手动按 RESET 在下载瞬间；确认板卡选项（UNO/Nano/Mega/Leonardo）；检查目标晶振/熔丝/供电 | Leonardo/Micro 使用原生 USB CDC，上传端口在复位后会重新枚举，需选对端口 |
| SPI 通信无响应/数据错位 | 片选/模式/时钟/电平/引脚映射（Mega 与 UNO 不同） | 确认 CS 拉低且未冲突；核对 CPOL/CPHA；降低 SPI 时钟；UNO SPI D11-13，Mega D50-53；3.3V 从机需电平转换/分压 | 编程器 ISP 与 SPI 外设共用引脚，烧录时可能受影响；Mega 引脚映射不同 |
| multiple definition of '...' / undefined reference to '...' | 源文件/库重复包含或链接顺序/缺少实现 | 头文件只声明并加 include guard；函数实现放 .c 只编译一次；检查库链接顺序与重复库；Arduino 项目避免同名 .ino/.cpp 重复定义 | Arduino IDE 会自动拼接 .ino；多文件项目注意函数原型/全局变量定义位置 |
| megaAVR 0（ATmega4809）烧录失败 | 使用传统 ISP/工具不支持 UPDI/UPDI 接线/电阻/波特率 | 使用 UPDI 编程器/SerialUPDI（pymcuprog）；单线接 UPDI + GND/VCC（串口需串联电阻/二极管）；确认工具与器件支持 | ATmega4809 不兼容 USBasp 普通 ISP；开发板（Curiosity Nano）用板载 debugger |
| Arduino: avrdude: stk500_program_enable: protocol error | ISP/串口编程模式错误/目标复位/供电/波特率 | 检查板卡/编程器选项；降低波特率/ISP 时钟；检查复位电路与供电；目标芯片可能需要先擦除/解锁 | 用 Arduino as ISP 时需先把 ArduinoISP 烧到编程器板；10uF 电容防自动复位 |
| avrdude: ser_open: can't open device "/dev/ttyUSB0": No such file or directory / Permission denied | 设备未连接/驱动未装/设备名变化/权限不足 | 'lsusb'/'dmesg' 查设备；安装 CH340/CP210x 驱动；将用户加入 dialout 组并重新登录；检查 ModemManager 是否占用（可禁用） | 不同 USB-TTL 芯片驱动不同；克隆 CH340 可能需要特定驱动 |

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
    // 备注：avrdude: stk500_getsync() attempt …；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

用于 ATmega328P 项目评审时，可按「avrdude: stk500_getsync attempt …」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATmega328P-AU (Arduino Nano) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易误判：Leonardo/Micro 使用原生 USB CDC，上传端口在复位后会重新枚举，需选对端口。
- 边界条件：确认 CS 拉低且未冲突；核对 CPOL/CPHA；降低 SPI 时钟；UNO SPI D11-13，Mega D50-53；3.3V 从机需电平转换/分压。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「avrdude: stk500_getsync attempt …」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「avrdude: stk500_getsync attempt …」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-atmega328p-error-004](./r01-atmega328p-error-004.md)

---

**上一篇**：[ATmega328P 错误码速查表：multiple definition of ... / u](./r01-atmega328p-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 错误码速查表：avrdude: stk500_getsync atte](./r01-atmega328p-error-007.md)
