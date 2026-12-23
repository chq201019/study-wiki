---
title: "AVR 工具链/熔丝/ISP 错误码速查表：PWM 频率不对/analogWrite 无输出（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）"
description: "AVR 工具链/熔丝/ISP 错误码速查表：PWM 频率不对/analogWrite 无输出；适用 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 / avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x"
sources:
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）"
  - "Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation"
  - "AVR 工具链/熔丝/ISP 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 错误码速查表：PWM 频率不对/analogWrite 无输出（ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：错误码（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM 频率不对/analogWrite 无输出**：可能原因：Timer0 被 millis 占用/引脚不支持 PWM/定时器预分频与模式；排查与修复：查 Arduino 引脚 PWM 对应定时器（UNO D3/D5/D6/D9/D10/D11）；改变频率会影响 millis/Serial；使用正确 Timer 模式与 OCR 寄存器；边界/易误判：D9/D10 Timer1 16-bit 适合舵机；D5/D6 Timer0 修改会破坏 delay/millis。
2. **编译时变量/数组导致 SRAM 溢出（运行异常/栈损坏）** — 触发条件：SRAM 仅 2KB（328P）/8KB（2560），全局变量/字符串/递归占满；处理步骤：使用 `avr-size`/`.map` 查看 RAM；string 放 PROGMEM/F；避免动态分配/深递归；改用更大 SRAM 型号（2560/1284P/4809）；注意：SRAM 溢出往往不报编译错，运行时随机改改变量/复位；栈从 RAM 顶端向下增长；先保留原始日志/错误码再修改。
3. **avrdude: expected signature for ATmega328P is 1E 95 0F**：原因所选 MCU 型号与实际芯片不符/芯片被锁/通信受干扰；修复读取实际 signature 判断芯片（如 ATmega328 vs 328P）；核对板卡/芯片选项；检查供电与线材；确认是否是克隆/兼容芯片；边界条件/易错：不要用 -F 强制忽略签名；先确认真实芯片与熔丝/锁定位；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **avrdude: ser_open: can't open device "/dev/ttyUSB0": No such file or directory / Permission denied**：可能原因：设备未连接/驱动未装/设备名变化/权限不足；排查与修复：`lsusb`/`dmesg` 查设备；安装 CH340/CP210x 驱动；将用户加入 dialout 组并重新登录；检查 ModemManager 是否占用（可禁用）；边界/易误判：不同 USB-TTL 芯片驱动不同；克隆 CH340 可能需要特定驱动。
5. **I2C/SPI 与外部模块冲突导致程序跑飞/复位** — 触发条件：电源不足/电机噪声/地回流/5V 倒灌/看门狗/中断优先级；处理步骤：大电流外设独立供电共地；电源加去耦/磁珠；信号线串阻/电平转换；尽量缩短地回路；检查复位原因（MCUSR）；注意：电机/继电器动作瞬间电压跌落会导致 Brown-out/复位；软件看门狗/硬件复位源可诊断；先保留原始日志/错误码再修改。
6. **Bootloader 损坏/无法通过 USB 上传（Leonardo/Micro）**：原因 Caterina bootloader 缺失/损坏/USB 描述符/时钟/复位时序；修复用 ISP 重新烧录 Caterina bootloader 并配置正确 fuse/锁定位；按复位键 8 秒进入 bootloader 模式；换 USB 线/口；边界条件/易错：Leonardo 复位后 bootloader 只运行约 8 秒；Win 驱动/端口变化；Pro Micro 时钟/电压版本选错；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **串口乱码/无输出**：可能原因：波特率不匹配/时钟错误（CKDIV8 8 分频）/晶振频率/代码未初始化 Serial/TX/RX 接反；排查与修复：确认 `Serial.begin` 与监视器波特率一致；检查 `F_CPU` 与熔丝 CKDIV8；外部晶振是否起振；检查 TX/RX 交叉与 GND，Leonardo 需等待 Serial 枚举；边界/易误判：新片默认 CKDIV8 可能导致 16MHz 晶振被 8 分频成 2MHz，波特率差 8 倍。
8. **Arduino: avrdude: stk500_program_enable: protocol error** — 触发条件：ISP/串口编程模式错误/目标复位/供电/波特率；处理步骤：检查板卡/编程器选项；降低波特率/ISP 时钟；检查复位电路与供电；目标芯片可能需要先擦除/解锁；注意：用 Arduino as ISP 时需先把 ArduinoISP 烧到编程器板；10uF 电容防自动复位；先保留原始日志/错误码再修改。
9. **megaAVR 0（ATmega4809）烧录失败**：原因使用传统 ISP/工具不支持 UPDI/UPDI 接线/电阻/波特率；修复使用 UPDI 编程器/SerialUPDI（pymcuprog）；单线接 UPDI + GND/VCC（串口需串联电阻/二极管）；确认工具与器件支持；边界条件/易错：ATmega4809 不兼容 USBasp 普通 ISP；开发板（Curiosity Nano）用板载 debugger；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **region 'text' overflowed by N bytes / section .text will not fit**：可能原因：Flash 超限：库/字符串/float printf/优化不足；排查与修复：使用 `-Os`；删除未用库/日志；减少字符串/浮点格式化（用整数或精简 printf）；查看 `avr-size`/`.map`；换更大 Flash 型号；边界/易误判：Arduino 的 Serial.print(float) 很占 Flash；ATmega328P 只有 32KB，bootloader 占约 0.5KB。
11. **avrdude: stk500_recv: programmer is not responding** — 触发条件：串口/编程器未响应：端口错/波特率/自动复位失败/线缆/目标未供电；处理步骤：确认端口（ls /dev/ttyUSB*）；UNO 选 arduino programmer；Nano 波特率 57600/115200 按 bootloader；按一下 RESET 重试；检查 TX/RX/GND；CH340 驱动；注意：Nano/Pro Mini 的 bootloader 波特率与 UNO 不同；旧 bootloader 可能需要 57600；先保留原始日志/错误码再修改。
12. **I2C 设备扫描不到/通信失败**：原因 SDA/SCL 接反/无上拉/电平不匹配/地址错/线太长；修复确认 A4=SDA/A5=SCL（UNO）；4.7kΩ 上拉到正确逻辑电平；5V 主控接 3.3V 从机需电平转换；用 I2C 扫描；缩短线/降速；边界条件/易错：很多 3.3V 模块的 I2C 上拉到模块 VCC，5V 主控可能拉高到 5V 损坏从机；先测量；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| PWM 频率不对/analogWrite 无输出 | Timer0 被 millis 占用/引脚不支持 PWM/定时器预分频与模式 | 查 Arduino 引脚 PWM 对应定时器（UNO D3/D5/D6/D9/D10/D11）；改变频率会影响 millis/Serial；使用正确 Timer 模式与 OCR 寄存器 | D9/D10 Timer1 16-bit 适合舵机；D5/D6 Timer0 修改会破坏 delay/millis |
| 编译时变量/数组导致 SRAM 溢出（运行异常/栈损坏） | SRAM 仅 2KB（328P）/8KB（2560），全局变量/字符串/递归占满 | 使用 'avr-size'/'.map' 查看 RAM；string 放 PROGMEM/F；避免动态分配/深递归；改用更大 SRAM 型号（2560/1284P/4809） | SRAM 溢出往往不报编译错，运行时随机改改变量/复位；栈从 RAM 顶端向下增长 |
| avrdude: expected signature for ATmega328P is 1E 95 0F | 所选 MCU 型号与实际芯片不符/芯片被锁/通信受干扰 | 读取实际 signature 判断芯片（如 ATmega328 vs 328P）；核对板卡/芯片选项；检查供电与线材；确认是否是克隆/兼容芯片 | 不要用 -F 强制忽略签名；先确认真实芯片与熔丝/锁定位 |
| avrdude: ser_open: can't open device "/dev/ttyUSB0": No such file or directory / Permission denied | 设备未连接/驱动未装/设备名变化/权限不足 | 'lsusb'/'dmesg' 查设备；安装 CH340/CP210x 驱动；将用户加入 dialout 组并重新登录；检查 ModemManager 是否占用（可禁用） | 不同 USB-TTL 芯片驱动不同；克隆 CH340 可能需要特定驱动 |
| I2C/SPI 与外部模块冲突导致程序跑飞/复位 | 电源不足/电机噪声/地回流/5V 倒灌/看门狗/中断优先级 | 大电流外设独立供电共地；电源加去耦/磁珠；信号线串阻/电平转换；尽量缩短地回路；检查复位原因（MCUSR） | 电机/继电器动作瞬间电压跌落会导致 Brown-out/复位；软件看门狗/硬件复位源可诊断 |
| Bootloader 损坏/无法通过 USB 上传（Leonardo/Micro） | Caterina bootloader 缺失/损坏/USB 描述符/时钟/复位时序 | 用 ISP 重新烧录 Caterina bootloader 并配置正确 fuse/锁定位；按复位键 8 秒进入 bootloader 模式；换 USB 线/口 | Leonardo 复位后 bootloader 只运行约 8 秒；Win 驱动/端口变化；Pro Micro 时钟/电压版本选错 |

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
    // 备注：PWM 频率不对/analogWrite 无输出；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

用于 AVR 工具链/熔丝/ISP 项目评审时，可按「PWM 频率不对/analogWrite 无输出」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATmega328P / ATmega2560 / ATmega32U4 / ATtiny85 / ATmega4809 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易误判：D9/D10 Timer1 16-bit 适合舵机；D5/D6 Timer0 修改会破坏 delay/millis。
- 边界条件：使用 `avr-size`/`.map` 查看 RAM；string 放 PROGMEM/F；避免动态分配/深递归；改用更大 SRAM 型号（2560/1284P/4809）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「PWM 频率不对/analogWrite 无输出」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM 频率不对/analogWrite 无输出」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-avr-toolchain-error-004](./r01-avr-toolchain-error-004.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 错误码速查表：region 'text' overflowed b](./r01-avr-toolchain-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 错误码速查表：megaAVR 0（ATmega4809）烧录失败（](./r01-avr-toolchain-error-004.md)
