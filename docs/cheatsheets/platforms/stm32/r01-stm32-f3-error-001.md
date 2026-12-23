---
title: "STM32F3 错误码速查表：PWM 无输出 / 占空比不对（STM32F303CCT6）"
description: "STM32F3 错误码速查表：PWM 无输出 / 占空比不对；适用 STM32F303CCT6 与 STM32CubeF3 v1.11.5 / HAL v1.11.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F303CCT6 / STM32CubeF3 v1.11.5 / HAL v1.11.x"
sources:
  - "ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10"
  - "ST DS9118 STM32F303Cx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeF3 v1.11.5 HAL/LL Drivers Documentation"
  - "STM32F3 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# STM32F3 错误码速查表：PWM 无输出 / 占空比不对（STM32F303CCT6）

> **适用型号/版本**：STM32F3（代表型号：STM32F303CCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.5 / HAL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F303CCT6（STM32F3）
- 芯片/内核：Cortex-M4F 72 MHz
- 存储/SDK 版本：32–512 KB Flash，8–80 KB SRAM；STM32CubeF3 v1.11.5 / HAL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10
- 表型/平台组：错误码（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM 无输出 / 占空比不对**：可能原因：定时器时钟未使能/AF 映射错/高级定时器 MOE 未开/CCR>ARR/极性/引脚复用；排查与修复：使能 TIM 与 GPIO 时钟；核对 AFR 复用号；高级定时器 TIM1/TIM8 置 BDTR.MOE；ARR/PSC/CCR 计算；确认极性 CCER；用示波器测；边界/易误判：APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同。
2. **Error: Could not verify ST device! Abort connection / RDP level** — 触发条件：读保护 RDP Level 1/2、调试器连接异常、芯片已启用安全保护；处理步骤：用 STM32CubeProgrammer 查看 RDP 等级；Level 1 可解除但会全片擦除；Level 2 基本不可逆（需换芯片）；确认供电与连接；注意：不要在量产芯片上误设 RDP Level 2；解除 RDP1 会导致 Flash 清空，先备份可保留数据；先保留原始日志/错误码再修改。
3. **HSE not ready / RCC 时钟初始化超时**：原因外部晶振未起振：晶振/负载电容/焊接/引脚配置/HSE 旁路模式；修复用示波器看 OSC_IN/OUT；核对晶振频率与 CL、负载电容；尝试 HSE bypass（外部有源时钟）；检查 OSC 引脚被 GPIO 占用；调整超时/启动时间；边界条件/易错：晶振负载电容不匹配/走线过长会不起振；用 HSI 可先验证程序，但 USB/CAN 精度不够；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **LINK: multiple definition of `...`**：可能原因：重复定义函数/全局变量/头文件里定义变量/多个 .c 都包含实现；排查与修复：头文件用 `extern` 声明、在单个 .c 定义；加 include guard；检查工程重复加入源文件/库；使用 static 限定文件内函数；边界/易误判：不同库都提供同名弱/强符号冲突；检查启动文件与库版本。
5. **独立看门狗 IWDG 反复复位** — 触发条件：IWDG 启动后无法关闭/喂狗超时/时钟 LSI 频率偏差/低功耗模式仍计数；处理步骤：启动时配置合适预分频/重载值；在主循环/任务中定期喂狗；确认 LSI 频率范围；调试断点时看门狗仍运行需配置 DBGMCU 冻结；注意：IWDG 启动后不可关闭；HAL_IWDG_Refresh 需在合理周期内调用；不要只在中断里喂狗掩盖卡死；先保留原始日志/错误码再修改。
6. **Error: Flash Download failed - Target DLL has been cancelled / Cannot access target**：原因调试器无法连接目标：SWD 线序/目标未供电/复位/BOOT0/低速/芯片被读保护；修复检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT；边界条件/易错：STM32 复位后 SWD 引脚默认可调试；若固件把 PA13/PA14 配成 GPIO 或进入低功耗，需复位连接/BOOT0 拉高擦除；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **st-flash: Unknown memory region / failed to write**：可能原因：烧录地址/文件格式/芯片容量不匹配；排查与修复：确认 .bin 偏移与链接脚本；使用 .hex/.elf 带地址或 STM32_Programmer_CLI 自动地址；检查 Flash 大小；边界/易误判：`st-flash write app.bin 0x08000000` 需知道 Flash 起始地址；不同系列可能不同（MP1 从 0x0 启动）。
8. **ADC 读数跳动/始终为 0 或满量程** — 触发条件：ADC 引脚未配模拟模式/通道号错/参考电压/采样时间/时钟超限/校准未做/VREF+ 悬空；处理步骤：配置 GPIO 为模拟模式（MODER=11）；核对通道与引脚；ADCCLK 不超 datasheet 上限；足够采样时间；执行校准；VREF+/VDDA 加去耦与正确电压；注意：高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序；先保留原始日志/错误码再修改。
9. **region 'FLASH' overflowed by N bytes / No space in execution regions**：原因代码/常量/库超出 Flash 容量或链接脚本区域设置错；修复查看 .map/.size；裁剪日志/浮点 printf/优化 -Os；启用 LTO/删除未用 HAL 模块；确认链接脚本 Flash 大小与型号一致（如 F103C8 标称 64KB，具体容量以型号数据手册为准）；边界条件/易错：某些型号 Flash 实际大于标称但不可依赖；不要随意改链接脚本超出物理容量；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **Flash 编程失败 / HAL_FLASH_Program 返回错误**：可能原因：Flash 未解锁/未擦除/地址非对齐/写保护/中断取指干扰/供电不稳；排查与修复：调用 HAL_FLASH_Unlock；按页/扇区擦除并检查错误标志；确保写入地址对齐与范围；清除错误标志；写期间关闭中断/关键代码放 RAM；边界/易误判：不同系列页/扇区大小不同；擦除时间较长注意看门狗。
11. **HAL_I2C_Master_Transmit returns HAL_BUSY / HAL_ERROR / HAL_TIMEOUT** — 触发条件：I2C 从机无应答/地址错/上拉缺失/引脚复用错/外设时钟未开/总线挂死；处理步骤：检查 I2C 引脚 AF 配置与 GPIO 时钟、I2C 时钟使能；确认 4.7kΩ 上拉到 3.3V；用地址扫描；降低速率；恢复总线（GPIO 模拟 9 时钟后重新初始化）；检查勘误；注意：STM32F1/F4 旧 I2C 外设有已知 busy/勘误，可用软件 I2C/新系列或按 ES 应用笔记规避；先保留原始日志/错误码再修改。
12. **HardFault_Handler 死循环 / HardFault**：原因非法内存访问/未对齐/栈溢出/未使能时钟/Flash latency 错/中断向量表位置错/函数指针非法；修复查 SCB->CFSR/HFSR/MMFAR/BFAR；检查栈大小与 MSP/PSP；确认向量表偏移（VTOR/SCB->VTOR）与链接脚本；Flash latency/时钟配置；用 GDB 回溯；边界条件/易错：Cortex-M0/M0+ 无 FSR 详细信息较少；F7/H7 注意 D-Cache 与 MPU/内存区域属性；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| PWM 无输出 / 占空比不对 | 定时器时钟未使能/AF 映射错/高级定时器 MOE 未开/CCR>ARR/极性/引脚复用 | 使能 TIM 与 GPIO 时钟；核对 AFR 复用号；高级定时器 TIM1/TIM8 置 BDTR.MOE；ARR/PSC/CCR 计算；确认极性 CCER；用示波器测 | APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同 |
| Error: Could not verify ST device! Abort connection / RDP level | 读保护 RDP Level 1/2、调试器连接异常、芯片已启用安全保护 | 用 STM32CubeProgrammer 查看 RDP 等级；Level 1 可解除但会全片擦除；Level 2 基本不可逆（需换芯片）；确认供电与连接 | 不要在量产芯片上误设 RDP Level 2；解除 RDP1 会导致 Flash 清空，先备份可保留数据 |
| HSE not ready / RCC 时钟初始化超时 | 外部晶振未起振：晶振/负载电容/焊接/引脚配置/HSE 旁路模式 | 用示波器看 OSC_IN/OUT；核对晶振频率与 CL、负载电容；尝试 HSE bypass（外部有源时钟）；检查 OSC 引脚被 GPIO 占用；调整超时/启动时间 | 晶振负载电容不匹配/走线过长会不起振；用 HSI 可先验证程序，但 USB/CAN 精度不够 |
| LINK: multiple definition of '...' | 重复定义函数/全局变量/头文件里定义变量/多个 .c 都包含实现 | 头文件用 'extern' 声明、在单个 .c 定义；加 include guard；检查工程重复加入源文件/库；使用 static 限定文件内函数 | 不同库都提供同名弱/强符号冲突；检查启动文件与库版本 |
| 独立看门狗 IWDG 反复复位 | IWDG 启动后无法关闭/喂狗超时/时钟 LSI 频率偏差/低功耗模式仍计数 | 启动时配置合适预分频/重载值；在主循环/任务中定期喂狗；确认 LSI 频率范围；调试断点时看门狗仍运行需配置 DBGMCU 冻结 | IWDG 启动后不可关闭；HAL_IWDG_Refresh 需在合理周期内调用；不要只在中断里喂狗掩盖卡死 |
| Error: Flash Download failed - Target DLL has been cancelled / Cannot access target | 调试器无法连接目标：SWD 线序/目标未供电/复位/BOOT0/低速/芯片被读保护 | 检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT | STM32 复位后 SWD 引脚默认可调试；若固件把 PA13/PA14 配成 GPIO 或进入低功耗，需复位连接/BOOT0 拉高擦除 |

## 命令 / 代码片段

```c
/* STM32F3 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
#include "stm32xx_hal.h"   // 按系列替换为 stm32f4xx_hal.h 等
void board_pin_init(void) {
    __HAL_RCC_GPIOC_CLK_ENABLE();
    GPIO_InitTypeDef io = {0};
    io.Pin  = GPIO_PIN_13;
    io.Mode = GPIO_MODE_OUTPUT_PP;
    io.Pull = GPIO_NOPULL;
    io.Speed = GPIO_SPEED_FREQ_LOW;
    HAL_GPIO_Init(GPIOC, &io);
    HAL_GPIO_WritePin(GPIOC, GPIO_PIN_13, GPIO_PIN_SET);
    // 备注：PWM 无输出 / 占空比不对；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

在 STM32F303CCT6 上落实「PWM 无输出 / 占空比不对」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易误判：APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同。
- 边界条件：用 STM32CubeProgrammer 查看 RDP 等级；Level 1 可解除但会全片擦除；Level 2 基本不可逆（需换芯片）；确认供电与连接。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「PWM 无输出 / 占空比不对」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM 无输出 / 占空比不对」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10
- ST DS9118 STM32F303Cx Datasheet Rev 9, Pin Definitions
- ST STM32CubeF3 v1.11.5 HAL/LL Drivers Documentation
- STM32F3 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-stm32-f3-error-004](./r01-stm32-f3-error-004.md)

---

**上一篇**：[STM32F3 API 对照速查表：FreeRTOS/RTOS 集成（Nucleo-F303RE](./r01-stm32-f3-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 错误码速查表：No ST-LINK detected / ST-LINK con](./r01-stm32-f3-error-002.md)
