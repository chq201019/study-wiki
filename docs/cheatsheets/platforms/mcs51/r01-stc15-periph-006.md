---
title: "STC15 外设/寄存器速查表：中断系统（STC15F2K60S2）"
description: "STC15 外设/寄存器速查表：中断系统；适用 STC15F2K60S2 与 Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15F2K60S2 / Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件"
sources:
  - "STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口"
  - "STC15 用户手册与 STC-ISP v6.92（2026-12 核验）"
  - "Keil C51 v9.61 User's Guide（STC15 器件支持包）"
  - "STC15 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STC15 外设/寄存器速查表：中断系统（STC15F2K60S2）

> **适用型号/版本**：STC15（代表型号：STC15F2K60S2）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15F2K60S2（STC15）
- 芯片/内核：8051 1T 架构，最高 35 MHz（内部 IRC，可省晶振）
- 存储/SDK 版本：2–60 KB Flash，256 B–4 KB SRAM，1–4 KB EEPROM；Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件
- 文档版本：STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口
- 表型/平台组：外设/寄存器（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断系统**：关键寄存器/接口 IE / IP / IPH（STC15/8）/ TCON / SCON；中断向量 0x0003/0x000B/0x0013/0x001B/0x0023/0x002B；配置与用法：中断号：INT0=0、T0=1、INT1=2、T1=3、UART1=4、T2=5；STC15/8 扩展更多向量；易错/边界：中断函数需清除标志；EA 总中断；高优先级/中断嵌套注意栈深度（RAM 很小）。
2. **PWM / PCA** 寄存器组：CCON / CMOD / CCAPM0/1 / CL / CH / CCAP0H/L（STC15）；PWMCFG/PWMCR/PWMCKS/PWMxT1/T2/PWMxCR（STC8）；使用要点：PCA 8/10-bit PWM/捕获/高速输出；STC8H 增强 15-bit PWM 多通道、死区、刹车；限制条件：PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册；初始化前先确认外设时钟/引脚复用与复位值。
3. **电源管理 / 时钟** — 配置入口 PCON（IDL/PD/GF0-2）；STC8 PCON2；IRC_TRIM/CLKDIV（STC15/8）；空闲/掉电模式；STC15/8 内部 IRC 可配频率并省晶振；低电压复位 LVD；边界条件：掉电唤醒仅特定中断/复位；内部 IRC 精度影响串口/定时；STC-ISP 选项设置 IRC 频率；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **EEPROM / IAP**：关键寄存器/接口 IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；配置与用法：STC 内部 EEPROM 按扇区擦写；IAP 操作期间关中断/清狗；部分 STC89 RD+ 支持；易错/边界：不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞。
5. **硬件乘除法 MDU（STC8 等）** 寄存器组：MD0–MD5 / MDU 控制寄存器；使用要点：16/32-bit 乘除法硬件加速；用于计量/控制算法；限制条件：仅部分型号支持；寄存器读写顺序与符号扩展需按手册；初始化前先确认外设时钟/引脚复用与复位值。
6. **GPIO 端口 P0–P3** — 配置入口 P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器）；经典 8051 准双向口；P0 开漏；STC15/8 可配推挽/开漏/高阻/准双向；边界条件：复位后 P0–P3 为高电平；读引脚前需先写 1；P0 输出高必须外接上拉；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **比较器 / LVD / 复位**：关键寄存器/接口比较器控制寄存器（按型号）；RST 高有效；LVD 寄存器；配置与用法：STC 部分型号有比较器/低压检测；复位脚可配置为 IO（慎用）；易错/边界：复位脚作 GPIO 后无法常规下载；LVD 阈值/中断需配置。
8. **SFR 寻址与位操作** 寄存器组：SFR 0x80–0xFF、sfr/sbit、直接/间接寻址；使用要点：Keil C51 用 sfr/sbit 定义；SDCC 用 __sfr/__sbit；位寻址寄存器（P0–P3、TCON、SCON 等）；限制条件：访问 P0 前需先写 1 到锁存器；不同头文件寄存器名/位定义不同；初始化前先确认外设时钟/引脚复用与复位值。
9. **PCA/PWM** — 配置入口 CCON / CMOD / CCAPMx / CL / CH / CCAPxL/H；STC8 增强 PWM 寄存器组；PCA 可作 PWM/捕获/高速输出；STC8H PWM 支持多通道死区/刹车；边界条件：PWM 引脚映射与时钟源需查型号；改变系统时钟会影响 PWM 频率；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **STC 下载与选项**：关键寄存器/接口 STC-ISP 选项：IRC 频率、复位脚作 IO、看门狗、EEPROM、低压检测；配置与用法：STC 下载需冷启动（先点下载再上电）；选项/熔丝在下载时设置；易错/边界：误把复位脚设成 GPIO 或开启看门狗/低压复位可能导致无法再次下载；保留 P3.0/P3.1。
11. **定时器/串口扩展（STC15/8）** 寄存器组：AUXR / T4T3M / S2CON / S3CON / S4CON / 定时器 3/4；使用要点：STC15/8 有 Timer3/4 与多路 UART；STC8 中断源更多；限制条件：寄存器名/位定义随型号不同；需用对应型号头文件与手册；初始化前先确认外设时钟/引脚复用与复位值。
12. **EEPROM/IAP** — 配置入口 IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等）；STC 内部 EEPROM 按扇区擦写；IAP 过程关中断/清看门狗；边界条件：型号不同 EEPROM 大小与寄存器有差异；STC89 基础型号不一定有内部 EEPROM；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 中断系统 | IE / IP / IPH（STC15/8）/ TCON / SCON；中断向量 0x0003/0x000B/0x0013/0x001B/0x0023/0x002B | 中断号：INT0=0、T0=1、INT1=2、T1=3、UART1=4、T2=5；STC15/8 扩展更多向量 | 中断函数需清除标志；EA 总中断；高优先级/中断嵌套注意栈深度（RAM 很小） |
| PWM / PCA | CCON / CMOD / CCAPM0/1 / CL / CH / CCAP0H/L（STC15）；PWMCFG/PWMCR/PWMCKS/PWMxT1/T2/PWMxCR（STC8） | PCA 8/10-bit PWM/捕获/高速输出；STC8H 增强 15-bit PWM 多通道、死区、刹车 | PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册 |
| 电源管理 / 时钟 | PCON（IDL/PD/GF0-2）；STC8 PCON2；IRC_TRIM/CLKDIV（STC15/8） | 空闲/掉电模式；STC15/8 内部 IRC 可配频率并省晶振；低电压复位 LVD | 掉电唤醒仅特定中断/复位；内部 IRC 精度影响串口/定时；STC-ISP 选项设置 IRC 频率 |
| EEPROM / IAP | IAP_DATA / IAP_ADDRH/L / IAP_CMD / IAP_TRIG / IAP_CONTR（STC8 等） | STC 内部 EEPROM 按扇区擦写；IAP 操作期间关中断/清狗；部分 STC89 RD+ 支持 | 不同型号 EEPROM 大小/寄存器不同；IAP 触发序列错误会失败或跑飞 |
| 硬件乘除法 MDU（STC8 等） | MD0–MD5 / MDU 控制寄存器 | 16/32-bit 乘除法硬件加速；用于计量/控制算法 | 仅部分型号支持；寄存器读写顺序与符号扩展需按手册 |
| GPIO 端口 P0–P3 | P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器） | 经典 8051 准双向口；P0 开漏；STC15/8 可配推挽/开漏/高阻/准双向 | 复位后 P0–P3 为高电平；读引脚前需先写 1；P0 输出高必须外接上拉 |

## 命令 / 代码片段

```c
/* STC15 8051 C 片段（Keil C51 v9.61 风格，SDCC 需替换关键字，） */
#include <reg51.h>
sbit LED = P1^0;
void timer0_init(void) {
    TMOD = 0x01;               // Timer0 模式 1：16-bit
    TH0 = 0xFC; TL0 = 0x18;    // 12T @11.0592MHz 约 1ms，STC15/8 1T 需重算
    ET0 = 1; EA = 1; TR0 = 1;
}
void main(void) {
    LED = 0;                   // 灌电流点亮（按板卡接法）
    timer0_init();
    while (1) { }
}
void timer0_isr(void) interrupt 1 {
    TH0 = 0xFC; TL0 = 0x18;
    LED = ~LED;
    // 备注：中断系统
}
```

## 使用与核验建议

在 STC15F2K60S2 上落实「中断系统」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：中断函数需清除标志；EA 总中断；高优先级/中断嵌套注意栈深度（RAM 很小）。
- 边界条件：PWM 引脚与通道映射按型号；系统时钟决定 PWM 频率；STC8 PWM 寄存器多需查手册。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC15 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC15 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「中断系统」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「中断系统」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口
- STC15 用户手册与 STC-ISP v6.92（2026-12 核验）
- Keil C51 v9.61 User's Guide（STC15 器件支持包）
- STC15 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stc15-periph-012](./r01-stc15-periph-012.md)

---

**上一篇**：[STC15 外设/寄存器速查表：UART 串口（STC15W408AS）](./r01-stc15-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC15 外设/寄存器速查表：PCA/PWM（STC15W4K56S4）](./r01-stc15-periph-007.md)
