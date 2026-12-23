---
title: "STC15 错误码速查表：STC-ISP 烧录成功但程序不运行（STC15W204S）"
description: "STC15 错误码速查表：STC-ISP 烧录成功但程序不运行；适用 STC15W204S 与 Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15W204S / Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件"
sources:
  - "STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口"
  - "STC15 用户手册与 STC-ISP v6.92（2026-12 核验）"
  - "Keil C51 v9.61 User's Guide（STC15 器件支持包）"
  - "STC15 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# STC15 错误码速查表：STC-ISP 烧录成功但程序不运行（STC15W204S）

> **适用型号/版本**：STC15（代表型号：STC15W204S）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15W204S（STC15）
- 芯片/内核：8051 1T 架构，最高 35 MHz（内部 IRC，可省晶振）
- 存储/SDK 版本：2–60 KB Flash，256 B–4 KB SRAM，1–4 KB EEPROM；Keil C51 v9.61 / STC-ISP v6.92 / STC15 头文件
- 文档版本：STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口
- 表型/平台组：错误码（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **STC-ISP 烧录成功但程序不运行**：可能原因：复位/时钟/看门狗/EA/选项设置/程序入口/电源；排查与修复：检查 EA/VPP 是否接高（使用内部 Flash）；确认 RST 低电平正常工作（上电复位后为低）；IRC 频率选项与代码 UART 匹配；看是否开启 WDT 未喂狗；查电源/晶振；边界/易误判：STC 下载时选项可能开启看门狗或把复位脚设为 IO；代码启动需考虑 WDT 默认状态。
2. **看门狗导致反复复位** — 触发条件：WDT_CONTR 启用/喂狗不及时/低功耗/下载选项；处理步骤：确认 WDT 是否在 STC-ISP 选项或代码中启用；在主循环喂狗（CLR_WDT）；计算分频超时；调试时暂停或关闭 WDT；注意：STC 的 WDT_CONTR 写操作需正确序列/位；喂狗语句被优化或放在不执行分支会复位；先保留原始日志/错误码再修改。
3. **WARNING L1: UNRESOLVED EXTERNAL SYMBOL / 链接失败**：原因函数声明了未实现/库未加入/中断函数名/启动文件缺失；修复检查未定义符号列表；添加对应 .c/库；确认启动文件 STARTUP.A51 路径；SDCC 需链接正确库/中断向量；边界条件/易错：Keil 工程配置（Target/Output/Linker）与源文件列表需同步；SDCC 用命令行源文件列表；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **Keil 编译错误 *** ERROR L107: ADDRESS SPACE OVERFLOW**：可能原因：DATA/IDATA/XDATA 空间超限：全局变量/数组/大缓冲放内部 RAM；排查与修复：将大数组/缓冲改为 `xdata`/`code`；切换 memory model（small→large）；减少局部变量/递归；查 .map 文件内存使用；边界/易误判：8051 内部 RAM 仅 128/256B，默认 small 模式变量易溢出；STC8 有扩展 XDATA。
5. **Keil 错误 C129: missing ';' before ... / 语法错误** — 触发条件：头文件/宏/SFR 定义问题/中文全角符号/缺少分号/括号；处理步骤：查看首个错误及对应行；确认 SFR 头文件与型号匹配；检查中文标点/隐藏字符；确认 C51 与 C99 语法差异（变量声明位置）；注意：Keil C51 默认 C90 风格，变量需在块首声明；SDCC 语法不同；先保留原始日志/错误码再修改。
6. **P0 口输出高电平异常/驱动能力不足**：原因 P0 开漏无内部上拉；高电平需要外部上拉电阻；修复 P0 作普通输出时外接 10kΩ 排阻上拉到 VCC；或改用 P1/P2/P3 准双向口；驱动大电流用三极管/达林顿；边界条件/易错：经典 8051 P0 写 1 只是高阻不是高电平；直接接 LED/模块可能不工作；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **STC8 头文件/寄存器未定义**：可能原因：Keil 未装 STC8 器件包/头文件未加入/型号选错/头文件版本旧；排查与修复：从 STC-ISP 获取对应型号头文件并加入工程 Include Path；选对 STC8H/STC8G/STC8A；确认 `sfr` 定义与手册一致；边界/易误判：不同 STC8 子系列寄存器/中断号不同；不要混用 STC15 头文件。
8. **中断不触发/程序跑飞** — 触发条件：EA 总中断未开/中断使能位/中断号写错/标志未清/优先级/栈溢出；处理步骤：设置 `EA=1` 与对应 `EXx/ETx/ES`；Keil 中断号：INT0=0,T0=1,INT1=2,T1=3,UART=4,T2=5；ISR 中清标志；检查中断向量/寄存器组 using；避免栈溢出；注意：8051 中断向量地址固定；使用错误中断号会跳错地址；RAM 小注意压栈；先保留原始日志/错误码再修改。
9. **经典 8051 堆栈溢出/变量被改写**：原因片内 RAM 小/默认寄存器组/递归/大局部变量/中断嵌套；修复避免深递归和大局部数组；用 `idata`/`xdata` 合理分配；初始化 `SP` 到空闲 RAM 高地址；减少中断嵌套；查 .map 文件；边界条件/易错：8051 栈空间通常在内部 RAM，默认可能与其他变量冲突；STARTUP.A51 可配置；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **STC15/STC8 PWM 无输出/频率不对**：可能原因：PWM 引脚/通道映射错/时钟/寄存器配置/GPIO 模式；排查与修复：核对型号引脚表（PCA/CCP/PWM 通道对应引脚）；配置 GPIO 模式；设置 PCA 时钟/分频/PWM 模式或 STC8 增强 PWM 寄存器；示波器测量输出；边界/易误判：STC8H 的 PWMCFG/PWMCR/PWMCKS/PWMxT1/T2 配置复杂，直接照搬 STC15 代码不行。
11. **串口乱码/无法通信** — 触发条件：波特率/时钟（11.0592 vs 12MHz、12T vs 1T、IRC 频率）/SMOD/定时器初值错/TX/RX 反接；处理步骤：确认系统时钟与计算一致；标准 9600@11.0592MHz 12T SMOD=1 时 TH1=0xFA；STC15/8 用 AUXR/定时器配置；检查 TX/RX 交叉与 GND；示波器/逻辑分析仪看波形；注意：STC15/STC8 默认 1T/IRC 分频与经典 8051 12T 不同，直接照搬 STC89 初始化必乱码；先保留原始日志/错误码再修改。
12. **EEPROM/IAP 读写失败或程序跑飞**：原因 IAP 触发序列错误/IAP 使能/等待时间/中断/看门狗/地址越界；修复按手册配置 IAP_CONTR/IAP_CMD/IAP_TRIG（先写 0x46 再 0x B9 等序列）；操作期间关中断/清狗；核对扇区地址/大小；读回校验；边界条件/易错：STC8/STC15 寄存器不同；STC89 基础型号可能无 EEPROM；擦写寿命/掉电保护；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| STC-ISP 烧录成功但程序不运行 | 复位/时钟/看门狗/EA/选项设置/程序入口/电源 | 检查 EA/VPP 是否接高（使用内部 Flash）；确认 RST 低电平正常工作（上电复位后为低）；IRC 频率选项与代码 UART 匹配；看是否开启 WDT 未喂狗；查电源/晶振 | STC 下载时选项可能开启看门狗或把复位脚设为 IO；代码启动需考虑 WDT 默认状态 |
| 看门狗导致反复复位 | WDT_CONTR 启用/喂狗不及时/低功耗/下载选项 | 确认 WDT 是否在 STC-ISP 选项或代码中启用；在主循环喂狗（CLR_WDT）；计算分频超时；调试时暂停或关闭 WDT | STC 的 WDT_CONTR 写操作需正确序列/位；喂狗语句被优化或放在不执行分支会复位 |
| WARNING L1: UNRESOLVED EXTERNAL SYMBOL / 链接失败 | 函数声明了未实现/库未加入/中断函数名/启动文件缺失 | 检查未定义符号列表；添加对应 .c/库；确认启动文件 STARTUP.A51 路径；SDCC 需链接正确库/中断向量 | Keil 工程配置（Target/Output/Linker）与源文件列表需同步；SDCC 用命令行源文件列表 |
| Keil 编译错误 *** ERROR L107: ADDRESS SPACE OVERFLOW | DATA/IDATA/XDATA 空间超限：全局变量/数组/大缓冲放内部 RAM | 将大数组/缓冲改为 'xdata'/'code'；切换 memory model（small→large）；减少局部变量/递归；查 .map 文件内存使用 | 8051 内部 RAM 仅 128/256B，默认 small 模式变量易溢出；STC8 有扩展 XDATA |
| Keil 错误 C129: missing ';' before ... / 语法错误 | 头文件/宏/SFR 定义问题/中文全角符号/缺少分号/括号 | 查看首个错误及对应行；确认 SFR 头文件与型号匹配；检查中文标点/隐藏字符；确认 C51 与 C99 语法差异（变量声明位置） | Keil C51 默认 C90 风格，变量需在块首声明；SDCC 语法不同 |
| P0 口输出高电平异常/驱动能力不足 | P0 开漏无内部上拉；高电平需要外部上拉电阻 | P0 作普通输出时外接 10kΩ 排阻上拉到 VCC；或改用 P1/P2/P3 准双向口；驱动大电流用三极管/达林顿 | 经典 8051 P0 写 1 只是高阻不是高电平；直接接 LED/模块可能不工作 |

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
    // 备注：STC-ISP 烧录成功但程序不运行
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STC15「STC-ISP 烧录成功但程序不运行」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STC15W204S 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易误判：STC 下载时选项可能开启看门狗或把复位脚设为 IO；代码启动需考虑 WDT 默认状态。
- 边界条件：确认 WDT 是否在 STC-ISP 选项或代码中启用；在主循环喂狗（CLR_WDT）；计算分频超时；调试时暂停或关闭 WDT。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC15 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC15 时：先核对目标平台 Pin Definitions/设备树中与「STC-ISP 烧录成功但程序不运行」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「STC-ISP 烧录成功但程序不运行」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- STC15 Series Datasheet（STC 官方）, 时钟 / I/O 模式 / 定时器 / ADC / PCA / 串口
- STC15 用户手册与 STC-ISP v6.92（2026-12 核验）
- Keil C51 v9.61 User's Guide（STC15 器件支持包）
- STC15 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-stc15-error-005](./r01-stc15-error-005.md)

---

**上一篇**：[STC15 错误码速查表：EEPROM/IAP 读写失败或程序跑飞（STC15W4K56S4](./r01-stc15-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC15 错误码速查表：Keil 编译错误 *** ERROR L107: ADDRESS …](./r01-stc15-error-005.md)
