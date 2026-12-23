---
title: "AVR 工具链/熔丝/ISP 错误码速查表：region 'text' overflowed by N byte…（Arduino UNO / Nano / Mega / Pro Micro）"
description: "AVR 工具链/熔丝/ISP 错误码速查表：region 'text' overflowed by N byte…；适用 Arduino UNO / Nano / Mega / Pro Micro 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / Arduino UNO / Nano / Mega / Pro Micro / avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x"
sources:
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）"
  - "Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation"
  - "AVR 工具链/熔丝/ISP 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 错误码速查表：region 'text' overflowed by N byte…（Arduino UNO / Nano / Mega / Pro Micro）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：Arduino UNO / Nano / Mega / Pro Micro）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino UNO / Nano / Mega / Pro Micro（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：错误码（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **region 'text' overflowed by N bytes / section .text will not fit**：可能原因：Flash 超限：库/字符串/float printf/优化不足；排查与修复：使用 `-Os`；删除未用库/日志；减少字符串/浮点格式化（用整数或精简 printf）；查看 `avr-size`/`.map`；换更大 Flash 型号；边界/易误判：Arduino 的 Serial.print(float) 很占 Flash；ATmega328P 只有 32KB，bootloader 占约 0.5KB。
2. **avrdude: ser_open: can't open device "/dev/ttyUSB0": No such file or directory / Permission denied** — 触发条件：设备未连接/驱动未装/设备名变化/权限不足；处理步骤：`lsusb`/`dmesg` 查设备；安装 CH340/CP210x 驱动；将用户加入 dialout 组并重新登录；检查 ModemManager 是否占用（可禁用）；注意：不同 USB-TTL 芯片驱动不同；克隆 CH340 可能需要特定驱动；先保留原始日志/错误码再修改。
3. **avrdude: stk500_recv: programmer is not responding**：原因串口/编程器未响应：端口错/波特率/自动复位失败/线缆/目标未供电；修复确认端口（ls /dev/ttyUSB*）；UNO 选 arduino programmer；Nano 波特率 57600/115200 按 bootloader；按一下 RESET 重试；检查 TX/RX/GND；CH340 驱动；边界条件/易错：Nano/Pro Mini 的 bootloader 波特率与 UNO 不同；旧 bootloader 可能需要 57600；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **芯片被锁无法 ISP 下载（RSTDISBL/DWEN/SPIEN 误烧）**：可能原因：熔丝位禁用复位/ISP 或调试接口；排查与修复：用高压并/串行编程器恢复；或按具体芯片用 HVPP/HVSP；提前备份 fuse 并用 fuse 计算器核对；边界/易误判：RSTDISBL（复位作 GPIO）与 DWEN（debugWIRE）会导致普通 USBasp 无法 ISP；不要盲目写 fuse。
5. **avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00** — 触发条件：目标芯片未运行 bootloader/复位电容缺失或过大/芯片型号选错/时钟熔丝错；处理步骤：检查 DTR 到 RESET 的 0.1uF 电容；手动按 RESET 在下载瞬间；确认板卡选项（UNO/Nano/Mega/Leonardo）；检查目标晶振/熔丝/供电；注意：Leonardo/Micro 使用原生 USB CDC，上传端口在复位后会重新枚举，需选对端口；先保留原始日志/错误码再修改。
6. **avrdude: expected signature for ATmega328P is 1E 95 0F**：原因所选 MCU 型号与实际芯片不符/芯片被锁/通信受干扰；修复读取实际 signature 判断芯片（如 ATmega328 vs 328P）；核对板卡/芯片选项；检查供电与线材；确认是否是克隆/兼容芯片；边界条件/易错：不要用 -F 强制忽略签名；先确认真实芯片与熔丝/锁定位；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **PWM 频率不对/analogWrite 无输出**：可能原因：Timer0 被 millis 占用/引脚不支持 PWM/定时器预分频与模式；排查与修复：查 Arduino 引脚 PWM 对应定时器（UNO D3/D5/D6/D9/D10/D11）；改变频率会影响 millis/Serial；使用正确 Timer 模式与 OCR 寄存器；边界/易误判：D9/D10 Timer1 16-bit 适合舵机；D5/D6 Timer0 修改会破坏 delay/millis。
8. **看门狗/WDT 反复复位或无法下载** — 触发条件：WDTON fuse 启用或代码未停狗/看门狗周期太短/下载器复位时序；处理步骤：检查 WDTON fuse；代码正确初始化/喂狗；下载时用 ISP 并确保复位时序；降低熔丝改动风险；注意：ATmega328P WDT 可产生中断或系统复位，配置错误会循环复位；先保留原始日志/错误码再修改。
9. **ADC 读数不准/跳动**：原因参考电压 AVCC/AREF 不稳/VREF 设置错/采样时间不够/高阻信号源/数字噪声；修复 AVCC 加 LC/去耦；AREF 加 100nF；选择合适参考（AVCC/内部 1.1V）；先空读丢弃一次；高阻抗信号加运放缓冲/延长采样时间；远离数字线；边界条件/易错：ATmega328P ADC 时钟建议 50–200kHz；25 周期首转换；DIDR0 关闭数字输入；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **Arduino: avrdude: stk500_program_enable: protocol error**：可能原因：ISP/串口编程模式错误/目标复位/供电/波特率；排查与修复：检查板卡/编程器选项；降低波特率/ISP 时钟；检查复位电路与供电；目标芯片可能需要先擦除/解锁；边界/易误判：用 Arduino as ISP 时需先把 ArduinoISP 烧到编程器板；10uF 电容防自动复位。
11. **megaAVR 0（ATmega4809）烧录失败** — 触发条件：使用传统 ISP/工具不支持 UPDI/UPDI 接线/电阻/波特率；处理步骤：使用 UPDI 编程器/SerialUPDI（pymcuprog）；单线接 UPDI + GND/VCC（串口需串联电阻/二极管）；确认工具与器件支持；注意：ATmega4809 不兼容 USBasp 普通 ISP；开发板（Curiosity Nano）用板载 debugger；先保留原始日志/错误码再修改。
12. **编译时变量/数组导致 SRAM 溢出（运行异常/栈损坏）**：原因 SRAM 仅 2KB（328P）/8KB（2560），全局变量/字符串/递归占满；修复使用 `avr-size`/`.map` 查看 RAM；string 放 PROGMEM/F；避免动态分配/深递归；改用更大 SRAM 型号（2560/1284P/4809）；边界条件/易错：SRAM 溢出往往不报编译错，运行时随机改改变量/复位；栈从 RAM 顶端向下增长；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| region 'text' overflowed by N bytes / section .text will not fit | Flash 超限：库/字符串/float printf/优化不足 | 使用 '-Os'；删除未用库/日志；减少字符串/浮点格式化（用整数或精简 printf）；查看 'avr-size'/'.map'；换更大 Flash 型号 | Arduino 的 Serial.print(float) 很占 Flash；ATmega328P 只有 32KB，bootloader 占约 0.5KB |
| avrdude: ser_open: can't open device "/dev/ttyUSB0": No such file or directory / Permission denied | 设备未连接/驱动未装/设备名变化/权限不足 | 'lsusb'/'dmesg' 查设备；安装 CH340/CP210x 驱动；将用户加入 dialout 组并重新登录；检查 ModemManager 是否占用（可禁用） | 不同 USB-TTL 芯片驱动不同；克隆 CH340 可能需要特定驱动 |
| avrdude: stk500_recv: programmer is not responding | 串口/编程器未响应：端口错/波特率/自动复位失败/线缆/目标未供电 | 确认端口（ls /dev/ttyUSB*）；UNO 选 arduino programmer；Nano 波特率 57600/115200 按 bootloader；按一下 RESET 重试；检查 TX/RX/GND；CH340 驱动 | Nano/Pro Mini 的 bootloader 波特率与 UNO 不同；旧 bootloader 可能需要 57600 |
| 芯片被锁无法 ISP 下载（RSTDISBL/DWEN/SPIEN 误烧） | 熔丝位禁用复位/ISP 或调试接口 | 用高压并/串行编程器恢复；或按具体芯片用 HVPP/HVSP；提前备份 fuse 并用 fuse 计算器核对 | RSTDISBL（复位作 GPIO）与 DWEN（debugWIRE）会导致普通 USBasp 无法 ISP；不要盲目写 fuse |
| avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00 | 目标芯片未运行 bootloader/复位电容缺失或过大/芯片型号选错/时钟熔丝错 | 检查 DTR 到 RESET 的 0.1uF 电容；手动按 RESET 在下载瞬间；确认板卡选项（UNO/Nano/Mega/Leonardo）；检查目标晶振/熔丝/供电 | Leonardo/Micro 使用原生 USB CDC，上传端口在复位后会重新枚举，需选对端口 |
| avrdude: expected signature for ATmega328P is 1E 95 0F | 所选 MCU 型号与实际芯片不符/芯片被锁/通信受干扰 | 读取实际 signature 判断芯片（如 ATmega328 vs 328P）；核对板卡/芯片选项；检查供电与线材；确认是否是克隆/兼容芯片 | 不要用 -F 强制忽略签名；先确认真实芯片与熔丝/锁定位 |

## 命令 / 代码片段

```c
/* AVR 工具链/熔丝/ISP 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：region 'text' overflowed by N byte…；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦 AVR 工具链/熔丝/ISP 的「region 'text' overflowed by N byte…」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Arduino UNO / Nano / Mega / Pro Micro 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易误判：Arduino 的 Serial.print(float) 很占 Flash；ATmega328P 只有 32KB，bootloader 占约 0.5KB。
- 边界条件：`lsusb`/`dmesg` 查设备；安装 CH340/CP210x 驱动；将用户加入 dialout 组并重新登录；检查 ModemManager 是否占用（可禁用）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 ATmega2560 时：先核对目标平台 Pin Definitions/设备树中与「region 'text' overflowed by N byte…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「region 'text' overflowed by N byte…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip AVR Instruction Set Manual DS40002198
- avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）
- Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation
- AVR 工具链/熔丝/ISP 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-avr-toolchain-error-001](./r01-avr-toolchain-error-001.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 错误码速查表：avrdude: stk500_getsync](./r01-avr-toolchain-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 错误码速查表：PWM 频率不对/analogWrite 无输出（A](./r01-avr-toolchain-error-003.md)
