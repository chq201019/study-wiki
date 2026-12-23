---
title: "STM32F1 错误码速查表：HAL_UART_Receive overrun / 串口乱码或…（STM32F103C8T6 (BluePill)）"
description: "STM32F1 错误码速查表：HAL_UART_Receive overrun / 串口乱码或…；适用 STM32F103C8T6 (BluePill) 与 STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103C8T6 (BluePill) / STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容"
sources:
  - "ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO"
  - "ST DS5319 STM32F103x8/xB Datasheet Rev 17, Pin Definitions"
  - "ST STM32CubeF1 v1.8.6 HAL/LL Drivers Documentation"
  - "STM32F1 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# STM32F1 错误码速查表：HAL_UART_Receive overrun / 串口乱码或…（STM32F103C8T6 (BluePill)）

> **适用型号/版本**：STM32F1（代表型号：STM32F103C8T6 (BluePill)）｜ **SDK/工具链**：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F103C8T6 (BluePill)（STM32F1）
- 芯片/内核：Cortex-M3 72 MHz
- 存储/SDK 版本：64–512 KB Flash，20–64 KB SRAM（按型号）；STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO
- 表型/平台组：错误码（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **HAL_UART_Receive overrun / 串口乱码或丢失数据**：可能原因：波特率/时钟配置错/未清 ORE/中断优先级/接收未及时读取/电平不匹配；排查与修复：确认 HSE/PLL 与 UART 时钟源；重算 BRR；在错误回调中清 ORE（读 SR/DR）；使用 DMA+空闲中断；确认 TX/RX 交叉与 GND；3.3V TTL；边界/易误判：HAL_UART_Receive_IT 单字节/缓冲区长度管理易错；高速连续接收用 DMA+IDLE。
2. **No ST-LINK detected / ST-LINK connection lost** — 触发条件：USB 驱动/线材/ST-LINK 固件/目标板供电问题；处理步骤：换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD；注意：部分克隆 ST-LINK 驱动兼容性差；Windows 需 ST-LINK USB 驱动；先保留原始日志/错误码再修改。
3. **STM32 HAL_Delay 卡死 / SysTick 不工作**：原因 SysTick 中断优先级/中断未使能/HAL_InitTick 未调用/时钟配置错/在中断里调用 HAL_Delay；修复确保 HAL_Init 与 SystemClock_Config 调用顺序；检查 SysTick_Handler 与优先级；中断中不要用阻塞 HAL_Delay；核对 HSE/HSI 与 tick 频率；边界条件/易错：FreeRTOS 接管 SysTick 后 HAL_Delay 行为不同；需使用 osDelay/vTaskDelay；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **HardFault_Handler 死循环 / HardFault**：可能原因：非法内存访问/未对齐/栈溢出/未使能时钟/Flash latency 错/中断向量表位置错/函数指针非法；排查与修复：查 SCB->CFSR/HFSR/MMFAR/BFAR；检查栈大小与 MSP/PSP；确认向量表偏移（VTOR/SCB->VTOR）与链接脚本；Flash latency/时钟配置；用 GDB 回溯；边界/易误判：Cortex-M0/M0+ 无 FSR 详细信息较少；F7/H7 注意 D-Cache 与 MPU/内存区域属性。
5. **Error: Flash Download failed - Target DLL has been cancelled / Cannot access target** — 触发条件：调试器无法连接目标：SWD 线序/目标未供电/复位/BOOT0/低速/芯片被读保护；处理步骤：检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT；注意：STM32 复位后 SWD 引脚默认可调试；若固件把 PA13/PA14 配成 GPIO 或进入低功耗，需复位连接/BOOT0 拉高擦除；先保留原始日志/错误码再修改。
6. **OpenOCD: init mode failed / target not halted**：原因目标未上电/复位/低功耗/调试引脚被复用/速度过高；修复检查供电与共地；`reset_config srst_only`/connect under reset；降低 adapter speed；释放 PA13/PA14；检查 BOOT0；边界条件/易错：固件进入 Stop/Standby 会关闭调试；用复位连接或 BOOT0 拉高；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **Error: Could not verify ST device! Abort connection / RDP level**：可能原因：读保护 RDP Level 1/2、调试器连接异常、芯片已启用安全保护；排查与修复：用 STM32CubeProgrammer 查看 RDP 等级；Level 1 可解除但会全片擦除；Level 2 基本不可逆（需换芯片）；确认供电与连接；边界/易误判：不要在量产芯片上误设 RDP Level 2；解除 RDP1 会导致 Flash 清空，先备份可保留数据。
8. **HSE not ready / RCC 时钟初始化超时** — 触发条件：外部晶振未起振：晶振/负载电容/焊接/引脚配置/HSE 旁路模式；处理步骤：用示波器看 OSC_IN/OUT；核对晶振频率与 CL、负载电容；尝试 HSE bypass（外部有源时钟）；检查 OSC 引脚被 GPIO 占用；调整超时/启动时间；注意：晶振负载电容不匹配/走线过长会不起振；用 HSI 可先验证程序，但 USB/CAN 精度不够；先保留原始日志/错误码再修改。
9. **独立看门狗 IWDG 反复复位**：原因 IWDG 启动后无法关闭/喂狗超时/时钟 LSI 频率偏差/低功耗模式仍计数；修复启动时配置合适预分频/重载值；在主循环/任务中定期喂狗；确认 LSI 频率范围；调试断点时看门狗仍运行需配置 DBGMCU 冻结；边界条件/易错：IWDG 启动后不可关闭；HAL_IWDG_Refresh 需在合理周期内调用；不要只在中断里喂狗掩盖卡死；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **USB 设备无法枚举 / Unknown device**：可能原因：D+/D- 接反/无 1.5k 上拉/VBUS 检测/时钟精度/驱动/描述符错误；排查与修复：检查 USB DP/DM 走线与 90Ω 差分；确认 48MHz USB 时钟源精度（HSE/PLL）；VBUS 检测/上拉；用 USB 分析仪/抓包；核对描述符与 PID/VID；边界/易误判：部分 STM32 系列 USB 时钟只能来自 PLL/PLLSAI；F1 USB 与 CAN 共用 SRAM/中断。
11. **Flash 编程失败 / HAL_FLASH_Program 返回错误** — 触发条件：Flash 未解锁/未擦除/地址非对齐/写保护/中断取指干扰/供电不稳；处理步骤：调用 HAL_FLASH_Unlock；按页/扇区擦除并检查错误标志；确保写入地址对齐与范围；清除错误标志；写期间关闭中断/关键代码放 RAM；注意：不同系列页/扇区大小不同；擦除时间较长注意看门狗；先保留原始日志/错误码再修改。
12. **LINK: multiple definition of `...`**：原因重复定义函数/全局变量/头文件里定义变量/多个 .c 都包含实现；修复头文件用 `extern` 声明、在单个 .c 定义；加 include guard；检查工程重复加入源文件/库；使用 static 限定文件内函数；边界条件/易错：不同库都提供同名弱/强符号冲突；检查启动文件与库版本；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| HAL_UART_Receive overrun / 串口乱码或丢失数据 | 波特率/时钟配置错/未清 ORE/中断优先级/接收未及时读取/电平不匹配 | 确认 HSE/PLL 与 UART 时钟源；重算 BRR；在错误回调中清 ORE（读 SR/DR）；使用 DMA+空闲中断；确认 TX/RX 交叉与 GND；3.3V TTL | HAL_UART_Receive_IT 单字节/缓冲区长度管理易错；高速连续接收用 DMA+IDLE |
| No ST-LINK detected / ST-LINK connection lost | USB 驱动/线材/ST-LINK 固件/目标板供电问题 | 换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD | 部分克隆 ST-LINK 驱动兼容性差；Windows 需 ST-LINK USB 驱动 |
| STM32 HAL_Delay 卡死 / SysTick 不工作 | SysTick 中断优先级/中断未使能/HAL_InitTick 未调用/时钟配置错/在中断里调用 HAL_Delay | 确保 HAL_Init 与 SystemClock_Config 调用顺序；检查 SysTick_Handler 与优先级；中断中不要用阻塞 HAL_Delay；核对 HSE/HSI 与 tick 频率 | FreeRTOS 接管 SysTick 后 HAL_Delay 行为不同；需使用 osDelay/vTaskDelay |
| HardFault_Handler 死循环 / HardFault | 非法内存访问/未对齐/栈溢出/未使能时钟/Flash latency 错/中断向量表位置错/函数指针非法 | 查 SCB->CFSR/HFSR/MMFAR/BFAR；检查栈大小与 MSP/PSP；确认向量表偏移（VTOR/SCB->VTOR）与链接脚本；Flash latency/时钟配置；用 GDB 回溯 | Cortex-M0/M0+ 无 FSR 详细信息较少；F7/H7 注意 D-Cache 与 MPU/内存区域属性 |
| Error: Flash Download failed - Target DLL has been cancelled / Cannot access target | 调试器无法连接目标：SWD 线序/目标未供电/复位/BOOT0/低速/芯片被读保护 | 检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT | STM32 复位后 SWD 引脚默认可调试；若固件把 PA13/PA14 配成 GPIO 或进入低功耗，需复位连接/BOOT0 拉高擦除 |
| OpenOCD: init mode failed / target not halted | 目标未上电/复位/低功耗/调试引脚被复用/速度过高 | 检查供电与共地；'reset_config srst_only'/connect under reset；降低 adapter speed；释放 PA13/PA14；检查 BOOT0 | 固件进入 Stop/Standby 会关闭调试；用复位连接或 BOOT0 拉高 |

## 命令 / 代码片段

```c
/* STM32F1 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：HAL_UART_Receive() overrun / 串口乱码或…；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本表用于 STM32F1 的「HAL_UART_Receive overrun / 串口乱码或…」核对：先确认供电/共地与 STM32F103C8T6 (BluePill) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易误判：HAL_UART_Receive_IT 单字节/缓冲区长度管理易错；高速连续接收用 DMA+IDLE。
- 边界条件：换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「HAL_UART_Receive overrun / 串口乱码或…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「HAL_UART_Receive overrun / 串口乱码或…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0008 STM32F101/102/103/105/107 Reference Manual Rev 21, RCC/GPIO/AFIO
- ST DS5319 STM32F103x8/xB Datasheet Rev 17, Pin Definitions
- ST STM32CubeF1 v1.8.6 HAL/LL Drivers Documentation
- STM32F1 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-stm32-f1-error-005](./r01-stm32-f1-error-005.md)

---

**上一篇**：[STM32F1 API 对照速查表：STM32duino/Arduino 兼容（STM32F10](./r01-stm32-f1-api-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 错误码速查表：Keil/IDE 找不到器件或下载算法（STM32F103RCT6](./r01-stm32-f1-error-002.md)
