---
title: "其他 AVR 错误码速查表：region 'text' overflowed by N byte…（AT90USB1286）"
description: "其他 AVR 错误码速查表：region 'text' overflowed by N byte…；适用 AT90USB1286 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / AT90USB1286 / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# 其他 AVR 错误码速查表：region 'text' overflowed by N byte…（AT90USB1286）

> **适用型号/版本**：其他 AVR（代表型号：AT90USB1286）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：AT90USB1286（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：错误码（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **region 'text' overflowed by N bytes / section .text will not fit**：可能原因：Flash 超限：库/字符串/float printf/优化不足；排查与修复：使用 `-Os`；删除未用库/日志；减少字符串/浮点格式化（用整数或精简 printf）；查看 `avr-size`/`.map`；换更大 Flash 型号；边界/易误判：Arduino 的 Serial.print(float) 很占 Flash；ATmega328P 只有 32KB，bootloader 占约 0.5KB。
2. **看门狗/WDT 反复复位或无法下载** — 触发条件：WDTON fuse 启用或代码未停狗/看门狗周期太短/下载器复位时序；处理步骤：检查 WDTON fuse；代码正确初始化/喂狗；下载时用 ISP 并确保复位时序；降低熔丝改动风险；注意：ATmega328P WDT 可产生中断或系统复位，配置错误会循环复位；先保留原始日志/错误码再修改。
3. **ADC 读数不准/跳动**：原因参考电压 AVCC/AREF 不稳/VREF 设置错/采样时间不够/高阻信号源/数字噪声；修复 AVCC 加 LC/去耦；AREF 加 100nF；选择合适参考（AVCC/内部 1.1V）；先空读丢弃一次；高阻抗信号加运放缓冲/延长采样时间；远离数字线；边界条件/易错：ATmega328P ADC 时钟建议 50–200kHz；25 周期首转换；DIDR0 关闭数字输入；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **串口乱码/无输出**：可能原因：波特率不匹配/时钟错误（CKDIV8 8 分频）/晶振频率/代码未初始化 Serial/TX/RX 接反；排查与修复：确认 `Serial.begin` 与监视器波特率一致；检查 `F_CPU` 与熔丝 CKDIV8；外部晶振是否起振；检查 TX/RX 交叉与 GND，Leonardo 需等待 Serial 枚举；边界/易误判：新片默认 CKDIV8 可能导致 16MHz 晶振被 8 分频成 2MHz，波特率差 8 倍。
5. **megaAVR 0（ATmega4809）烧录失败** — 触发条件：使用传统 ISP/工具不支持 UPDI/UPDI 接线/电阻/波特率；处理步骤：使用 UPDI 编程器/SerialUPDI（pymcuprog）；单线接 UPDI + GND/VCC（串口需串联电阻/二极管）；确认工具与器件支持；注意：ATmega4809 不兼容 USBasp 普通 ISP；开发板（Curiosity Nano）用板载 debugger；先保留原始日志/错误码再修改。
6. **avrdude: ser_open: can't open device "/dev/ttyUSB0": No such file or directory / Permission denied**：原因设备未连接/驱动未装/设备名变化/权限不足；修复 `lsusb`/`dmesg` 查设备；安装 CH340/CP210x 驱动；将用户加入 dialout 组并重新登录；检查 ModemManager 是否占用（可禁用）；边界条件/易错：不同 USB-TTL 芯片驱动不同；克隆 CH340 可能需要特定驱动；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **I2C/SPI 与外部模块冲突导致程序跑飞/复位**：可能原因：电源不足/电机噪声/地回流/5V 倒灌/看门狗/中断优先级；排查与修复：大电流外设独立供电共地；电源加去耦/磁珠；信号线串阻/电平转换；尽量缩短地回路；检查复位原因（MCUSR）；边界/易误判：电机/继电器动作瞬间电压跌落会导致 Brown-out/复位；软件看门狗/硬件复位源可诊断。
8. **avrdude: expected signature for ATmega328P is 1E 95 0F** — 触发条件：所选 MCU 型号与实际芯片不符/芯片被锁/通信受干扰；处理步骤：读取实际 signature 判断芯片（如 ATmega328 vs 328P）；核对板卡/芯片选项；检查供电与线材；确认是否是克隆/兼容芯片；注意：不要用 -F 强制忽略签名；先确认真实芯片与熔丝/锁定位；先保留原始日志/错误码再修改。
9. **I2C 设备扫描不到/通信失败**：原因 SDA/SCL 接反/无上拉/电平不匹配/地址错/线太长；修复确认 A4=SDA/A5=SCL（UNO）；4.7kΩ 上拉到正确逻辑电平；5V 主控接 3.3V 从机需电平转换；用 I2C 扫描；缩短线/降速；边界条件/易错：很多 3.3V 模块的 I2C 上拉到模块 VCC，5V 主控可能拉高到 5V 损坏从机；先测量；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00**：可能原因：目标芯片未运行 bootloader/复位电容缺失或过大/芯片型号选错/时钟熔丝错；排查与修复：检查 DTR 到 RESET 的 0.1uF 电容；手动按 RESET 在下载瞬间；确认板卡选项（UNO/Nano/Mega/Leonardo）；检查目标晶振/熔丝/供电；边界/易误判：Leonardo/Micro 使用原生 USB CDC，上传端口在复位后会重新枚举，需选对端口。
11. **芯片被锁无法 ISP 下载（RSTDISBL/DWEN/SPIEN 误烧）** — 触发条件：熔丝位禁用复位/ISP 或调试接口；处理步骤：用高压并/串行编程器恢复；或按具体芯片用 HVPP/HVSP；提前备份 fuse 并用 fuse 计算器核对；注意：RSTDISBL（复位作 GPIO）与 DWEN（debugWIRE）会导致普通 USBasp 无法 ISP；不要盲目写 fuse；先保留原始日志/错误码再修改。
12. **avrdude: stk500_recv: programmer is not responding**：原因串口/编程器未响应：端口错/波特率/自动复位失败/线缆/目标未供电；修复确认端口（ls /dev/ttyUSB*）；UNO 选 arduino programmer；Nano 波特率 57600/115200 按 bootloader；按一下 RESET 重试；检查 TX/RX/GND；CH340 驱动；边界条件/易错：Nano/Pro Mini 的 bootloader 波特率与 UNO 不同；旧 bootloader 可能需要 57600；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| region 'text' overflowed by N bytes / section .text will not fit | Flash 超限：库/字符串/float printf/优化不足 | 使用 '-Os'；删除未用库/日志；减少字符串/浮点格式化（用整数或精简 printf）；查看 'avr-size'/'.map'；换更大 Flash 型号 | Arduino 的 Serial.print(float) 很占 Flash；ATmega328P 只有 32KB，bootloader 占约 0.5KB |
| 看门狗/WDT 反复复位或无法下载 | WDTON fuse 启用或代码未停狗/看门狗周期太短/下载器复位时序 | 检查 WDTON fuse；代码正确初始化/喂狗；下载时用 ISP 并确保复位时序；降低熔丝改动风险 | ATmega328P WDT 可产生中断或系统复位，配置错误会循环复位 |
| ADC 读数不准/跳动 | 参考电压 AVCC/AREF 不稳/VREF 设置错/采样时间不够/高阻信号源/数字噪声 | AVCC 加 LC/去耦；AREF 加 100nF；选择合适参考（AVCC/内部 1.1V）；先空读丢弃一次；高阻抗信号加运放缓冲/延长采样时间；远离数字线 | ATmega328P ADC 时钟建议 50–200kHz；25 周期首转换；DIDR0 关闭数字输入 |
| 串口乱码/无输出 | 波特率不匹配/时钟错误（CKDIV8 8 分频）/晶振频率/代码未初始化 Serial/TX/RX 接反 | 确认 'Serial.begin' 与监视器波特率一致；检查 'F_CPU' 与熔丝 CKDIV8；外部晶振是否起振；检查 TX/RX 交叉与 GND，Leonardo 需等待 Serial 枚举 | 新片默认 CKDIV8 可能导致 16MHz 晶振被 8 分频成 2MHz，波特率差 8 倍 |
| megaAVR 0（ATmega4809）烧录失败 | 使用传统 ISP/工具不支持 UPDI/UPDI 接线/电阻/波特率 | 使用 UPDI 编程器/SerialUPDI（pymcuprog）；单线接 UPDI + GND/VCC（串口需串联电阻/二极管）；确认工具与器件支持 | ATmega4809 不兼容 USBasp 普通 ISP；开发板（Curiosity Nano）用板载 debugger |
| avrdude: ser_open: can't open device "/dev/ttyUSB0": No such file or directory / Permission denied | 设备未连接/驱动未装/设备名变化/权限不足 | 'lsusb'/'dmesg' 查设备；安装 CH340/CP210x 驱动；将用户加入 dialout 组并重新登录；检查 ModemManager 是否占用（可禁用） | 不同 USB-TTL 芯片驱动不同；克隆 CH340 可能需要特定驱动 |

## 命令 / 代码片段

```c
/* 其他 AVR 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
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

把本表与相邻的引脚映射/外设/错误码表配合使用：其他 AVR 的「region 'text' overflowed by N byte…」往往牵涉时钟、复用与电平三处约束，AT90USB1286 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易误判：Arduino 的 Serial.print(float) 很占 Flash；ATmega328P 只有 32KB，bootloader 占约 0.5KB。
- 边界条件：检查 WDTON fuse；代码正确初始化/喂狗；下载时用 ISP 并确保复位时序；降低熔丝改动风险。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「region 'text' overflowed by N byte…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「region 'text' overflowed by N byte…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)
- Microchip AVR Instruction Set Manual DS40002198
- 其他 AVR 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-avr-other-error-001](./r01-avr-other-error-001.md)

---

**上一篇**：[其他 AVR 错误码速查表：megaAVR 0（ATmega4809）烧录失败（ATmega32](./r01-avr-other-error-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 错误码速查表：I2C 设备扫描不到/通信失败（ATmega16/32 ·](./r01-avr-other-error-006.md)
