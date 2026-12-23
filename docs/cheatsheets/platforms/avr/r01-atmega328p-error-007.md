---
title: "ATmega328P 错误码速查表：avrdude: stk500_getsync attempt …（Pro Mini 3.3V/5V）"
description: "ATmega328P 错误码速查表：avrdude: stk500_getsync attempt …；适用 Pro Mini 3.3V/5V 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# ATmega328P 错误码速查表：avrdude: stk500_getsync attempt …（Pro Mini 3.3V/5V）

> **适用型号/版本**：ATmega328P（代表型号：Pro Mini 3.3V/5V）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：错误码（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00**：可能原因：目标芯片未运行 bootloader/复位电容缺失或过大/芯片型号选错/时钟熔丝错；排查与修复：检查 DTR 到 RESET 的 0.1uF 电容；手动按 RESET 在下载瞬间；确认板卡选项（UNO/Nano/Mega/Leonardo）；检查目标晶振/熔丝/供电；边界/易误判：Leonardo/Micro 使用原生 USB CDC，上传端口在复位后会重新枚举，需选对端口。
2. **编译时变量/数组导致 SRAM 溢出（运行异常/栈损坏）** — 触发条件：SRAM 仅 2KB（328P）/8KB（2560），全局变量/字符串/递归占满；处理步骤：使用 `avr-size`/`.map` 查看 RAM；string 放 PROGMEM/F；避免动态分配/深递归；改用更大 SRAM 型号（2560/1284P/4809）；注意：SRAM 溢出往往不报编译错，运行时随机改改变量/复位；栈从 RAM 顶端向下增长；先保留原始日志/错误码再修改。
3. **multiple definition of `...` / undefined reference to `...`**：原因源文件/库重复包含或链接顺序/缺少实现；修复头文件只声明并加 include guard；函数实现放 .c 只编译一次；检查库链接顺序与重复库；Arduino 项目避免同名 .ino/.cpp 重复定义；边界条件/易错：Arduino IDE 会自动拼接 .ino；多文件项目注意函数原型/全局变量定义位置；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **avrdude: device signature = 0x000000**：可能原因：ISP 通信完全失败：接线错/目标未供电/复位脚被拉低/时钟太慢/SPI 引脚被占；排查与修复：检查 ISP 6 针 MOSI/MISO/SCK/RESET/VCC/GND；目标供电；降低 ISP 时钟 `-B 32`；确认目标未在复位/被外设占用；检查熔丝；边界/易误判：USBasp 3.3V/5V 跳线/供电；目标板外接电路可能干扰 ISP 信号。
5. **avrdude: ser_open: can't open device "/dev/ttyUSB0": No such file or directory / Permission denied** — 触发条件：设备未连接/驱动未装/设备名变化/权限不足；处理步骤：`lsusb`/`dmesg` 查设备；安装 CH340/CP210x 驱动；将用户加入 dialout 组并重新登录；检查 ModemManager 是否占用（可禁用）；注意：不同 USB-TTL 芯片驱动不同；克隆 CH340 可能需要特定驱动；先保留原始日志/错误码再修改。
6. **I2C 设备扫描不到/通信失败**：原因 SDA/SCL 接反/无上拉/电平不匹配/地址错/线太长；修复确认 A4=SDA/A5=SCL（UNO）；4.7kΩ 上拉到正确逻辑电平；5V 主控接 3.3V 从机需电平转换；用 I2C 扫描；缩短线/降速；边界条件/易错：很多 3.3V 模块的 I2C 上拉到模块 VCC，5V 主控可能拉高到 5V 损坏从机；先测量；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **芯片被锁无法 ISP 下载（RSTDISBL/DWEN/SPIEN 误烧）**：可能原因：熔丝位禁用复位/ISP 或调试接口；排查与修复：用高压并/串行编程器恢复；或按具体芯片用 HVPP/HVSP；提前备份 fuse 并用 fuse 计算器核对；边界/易误判：RSTDISBL（复位作 GPIO）与 DWEN（debugWIRE）会导致普通 USBasp 无法 ISP；不要盲目写 fuse。
8. **I2C/SPI 与外部模块冲突导致程序跑飞/复位** — 触发条件：电源不足/电机噪声/地回流/5V 倒灌/看门狗/中断优先级；处理步骤：大电流外设独立供电共地；电源加去耦/磁珠；信号线串阻/电平转换；尽量缩短地回路；检查复位原因（MCUSR）；注意：电机/继电器动作瞬间电压跌落会导致 Brown-out/复位；软件看门狗/硬件复位源可诊断；先保留原始日志/错误码再修改。
9. **region 'text' overflowed by N bytes / section .text will not fit**：原因 Flash 超限：库/字符串/float printf/优化不足；修复使用 `-Os`；删除未用库/日志；减少字符串/浮点格式化（用整数或精简 printf）；查看 `avr-size`/`.map`；换更大 Flash 型号；边界条件/易错：Arduino 的 Serial.print(float) 很占 Flash；ATmega328P 只有 32KB，bootloader 占约 0.5KB；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **Arduino 库占用 Timer 导致 PWM/Servo 冲突**：可能原因：Servo/Tone/SoftwareSerial 等库占用 Timer0/1/2；analogWrite 依赖定时器；排查与修复：查库使用定时器；改用其他 Timer/引脚或软件方案；避免同时用冲突库；看引脚 PWM 映射；边界/易误判：Timer0 用于 millis/delay/Serial；Servo 占 Timer1 影响 D9/D10 PWM；Tone 占 Timer2。
11. **megaAVR 0（ATmega4809）烧录失败** — 触发条件：使用传统 ISP/工具不支持 UPDI/UPDI 接线/电阻/波特率；处理步骤：使用 UPDI 编程器/SerialUPDI（pymcuprog）；单线接 UPDI + GND/VCC（串口需串联电阻/二极管）；确认工具与器件支持；注意：ATmega4809 不兼容 USBasp 普通 ISP；开发板（Curiosity Nano）用板载 debugger；先保留原始日志/错误码再修改。
12. **avrdude: expected signature for ATmega328P is 1E 95 0F**：原因所选 MCU 型号与实际芯片不符/芯片被锁/通信受干扰；修复读取实际 signature 判断芯片（如 ATmega328 vs 328P）；核对板卡/芯片选项；检查供电与线材；确认是否是克隆/兼容芯片；边界条件/易错：不要用 -F 强制忽略签名；先确认真实芯片与熔丝/锁定位；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00 | 目标芯片未运行 bootloader/复位电容缺失或过大/芯片型号选错/时钟熔丝错 | 检查 DTR 到 RESET 的 0.1uF 电容；手动按 RESET 在下载瞬间；确认板卡选项（UNO/Nano/Mega/Leonardo）；检查目标晶振/熔丝/供电 | Leonardo/Micro 使用原生 USB CDC，上传端口在复位后会重新枚举，需选对端口 |
| 编译时变量/数组导致 SRAM 溢出（运行异常/栈损坏） | SRAM 仅 2KB（328P）/8KB（2560），全局变量/字符串/递归占满 | 使用 'avr-size'/'.map' 查看 RAM；string 放 PROGMEM/F；避免动态分配/深递归；改用更大 SRAM 型号（2560/1284P/4809） | SRAM 溢出往往不报编译错，运行时随机改改变量/复位；栈从 RAM 顶端向下增长 |
| multiple definition of '...' / undefined reference to '...' | 源文件/库重复包含或链接顺序/缺少实现 | 头文件只声明并加 include guard；函数实现放 .c 只编译一次；检查库链接顺序与重复库；Arduino 项目避免同名 .ino/.cpp 重复定义 | Arduino IDE 会自动拼接 .ino；多文件项目注意函数原型/全局变量定义位置 |
| avrdude: device signature = 0x000000 | ISP 通信完全失败：接线错/目标未供电/复位脚被拉低/时钟太慢/SPI 引脚被占 | 检查 ISP 6 针 MOSI/MISO/SCK/RESET/VCC/GND；目标供电；降低 ISP 时钟 '-B 32'；确认目标未在复位/被外设占用；检查熔丝 | USBasp 3.3V/5V 跳线/供电；目标板外接电路可能干扰 ISP 信号 |
| avrdude: ser_open: can't open device "/dev/ttyUSB0": No such file or directory / Permission denied | 设备未连接/驱动未装/设备名变化/权限不足 | 'lsusb'/'dmesg' 查设备；安装 CH340/CP210x 驱动；将用户加入 dialout 组并重新登录；检查 ModemManager 是否占用（可禁用） | 不同 USB-TTL 芯片驱动不同；克隆 CH340 可能需要特定驱动 |
| I2C 设备扫描不到/通信失败 | SDA/SCL 接反/无上拉/电平不匹配/地址错/线太长 | 确认 A4=SDA/A5=SCL（UNO）；4.7kΩ 上拉到正确逻辑电平；5V 主控接 3.3V 从机需电平转换；用 I2C 扫描；缩短线/降速 | 很多 3.3V 模块的 I2C 上拉到模块 VCC，5V 主控可能拉高到 5V 损坏从机；先测量 |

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

排查 ATmega328P 的「avrdude: stk500_getsync attempt …」问题时，先对照本表确认 Pro Mini 3.3V/5V 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易误判：Leonardo/Micro 使用原生 USB CDC，上传端口在复位后会重新枚举，需选对端口。
- 边界条件：使用 `avr-size`/`.map` 查看 RAM；string 放 PROGMEM/F；避免动态分配/深递归；改用更大 SRAM 型号（2560/1284P/4809）。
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
- [相关速查表：错误码 / r01-atmega328p-error-006](./r01-atmega328p-error-006.md)

---

**上一篇**：[ATmega328P 错误码速查表：avrdude: stk500_getsync atte](./r01-atmega328p-error-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 外设/寄存器速查表：模拟比较器 / 基准（ATmega328P-PU (A](./r01-atmega328p-periph-001.md)
