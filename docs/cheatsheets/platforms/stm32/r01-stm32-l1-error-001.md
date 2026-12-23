---
title: "STM32L1 错误码速查表：st-flash: Unknown memory region / …（STM32L151CBT6）"
description: "STM32L1 错误码速查表：st-flash: Unknown memory region / …；适用 STM32L151CBT6 与 STM32CubeL1 v1.10.4 / HAL v1.10.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L151CBT6 / STM32CubeL1 v1.10.4 / HAL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual Rev 16"
  - "ST DS8927 STM32L151xx/152xx Datasheet Rev 12, Pin Definitions"
  - "ST STM32CubeL1 v1.10.4 HAL/LL Drivers Documentation"
  - "STM32L1 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# STM32L1 错误码速查表：st-flash: Unknown memory region / …（STM32L151CBT6）

> **适用型号/版本**：STM32L1（代表型号：STM32L151CBT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.4 / HAL v1.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L151CBT6（STM32L1）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储/SDK 版本：64–512 KB Flash，16–80 KB SRAM；STM32CubeL1 v1.10.4 / HAL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual Rev 16
- 表型/平台组：错误码（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **st-flash: Unknown memory region / failed to write**：可能原因：烧录地址/文件格式/芯片容量不匹配；排查与修复：确认 .bin 偏移与链接脚本；使用 .hex/.elf 带地址或 STM32_Programmer_CLI 自动地址；检查 Flash 大小；边界/易误判：`st-flash write app.bin 0x08000000` 需知道 Flash 起始地址；不同系列可能不同（MP1 从 0x0 启动）。
2. **Error: Flash Download failed - Target DLL has been cancelled / Cannot access target** — 触发条件：调试器无法连接目标：SWD 线序/目标未供电/复位/BOOT0/低速/芯片被读保护；处理步骤：检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT；注意：STM32 复位后 SWD 引脚默认可调试；若固件把 PA13/PA14 配成 GPIO 或进入低功耗，需复位连接/BOOT0 拉高擦除；先保留原始日志/错误码再修改。
3. **CAN 无法收发 / bus-off**：原因 CAN 收发器接线/终端电阻/波特率/时钟/CAN_TX/RX 复用/过滤器配置；修复确认 CANH/CANL 双绞线、两端 120Ω、共地；核对波特率与 APB 时钟分频；检查 TX/RX 引脚 AF；配置过滤器/邮箱；监听模式测试；看错误状态寄存器；边界条件/易错：CAN 与 USB 在 F1 上共用中断/内存；FDCAN 配置方式不同；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **ADC 读数跳动/始终为 0 或满量程**：可能原因：ADC 引脚未配模拟模式/通道号错/参考电压/采样时间/时钟超限/校准未做/VREF+ 悬空；排查与修复：配置 GPIO 为模拟模式（MODER=11）；核对通道与引脚；ADCCLK 不超 datasheet 上限；足够采样时间；执行校准；VREF+/VDDA 加去耦与正确电压；边界/易误判：高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序。
5. **HSE not ready / RCC 时钟初始化超时** — 触发条件：外部晶振未起振：晶振/负载电容/焊接/引脚配置/HSE 旁路模式；处理步骤：用示波器看 OSC_IN/OUT；核对晶振频率与 CL、负载电容；尝试 HSE bypass（外部有源时钟）；检查 OSC 引脚被 GPIO 占用；调整超时/启动时间；注意：晶振负载电容不匹配/走线过长会不起振；用 HSI 可先验证程序，但 USB/CAN 精度不够；先保留原始日志/错误码再修改。
6. **OpenOCD: init mode failed / target not halted**：原因目标未上电/复位/低功耗/调试引脚被复用/速度过高；修复检查供电与共地；`reset_config srst_only`/connect under reset；降低 adapter speed；释放 PA13/PA14；检查 BOOT0；边界条件/易错：固件进入 Stop/Standby 会关闭调试；用复位连接或 BOOT0 拉高；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **STM32 HAL_Delay 卡死 / SysTick 不工作**：可能原因：SysTick 中断优先级/中断未使能/HAL_InitTick 未调用/时钟配置错/在中断里调用 HAL_Delay；排查与修复：确保 HAL_Init 与 SystemClock_Config 调用顺序；检查 SysTick_Handler 与优先级；中断中不要用阻塞 HAL_Delay；核对 HSE/HSI 与 tick 频率；边界/易误判：FreeRTOS 接管 SysTick 后 HAL_Delay 行为不同；需使用 osDelay/vTaskDelay。
8. **Flash 编程失败 / HAL_FLASH_Program 返回错误** — 触发条件：Flash 未解锁/未擦除/地址非对齐/写保护/中断取指干扰/供电不稳；处理步骤：调用 HAL_FLASH_Unlock；按页/扇区擦除并检查错误标志；确保写入地址对齐与范围；清除错误标志；写期间关闭中断/关键代码放 RAM；注意：不同系列页/扇区大小不同；擦除时间较长注意看门狗；先保留原始日志/错误码再修改。
9. **undefined reference to `HAL_GPIO_Init` / `HAL_...`**：原因 HAL 模块源文件未加入/未定义 USE_HAL_DRIVER/库版本不匹配；修复加入对应 stm32xx_hal_gpio.c 等源文件或链接 HAL 静态库；在编译选项定义 USE_HAL_DRIVER；确认 CubeMX 生成的外设模块都被编译；边界条件/易错：只启用 HAL 某个模块时 CubeMX 生成配置可能变化；Makefile/CMake 源文件列表同步；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **region 'FLASH' overflowed by N bytes / No space in execution regions**：可能原因：代码/常量/库超出 Flash 容量或链接脚本区域设置错；排查与修复：查看 .map/.size；裁剪日志/浮点 printf/优化 -Os；启用 LTO/删除未用 HAL 模块；确认链接脚本 Flash 大小与型号一致（如 F103C8 标称 64KB，具体容量以型号数据手册为准）；边界/易误判：某些型号 Flash 实际大于标称但不可依赖；不要随意改链接脚本超出物理容量。
11. **No ST-LINK detected / ST-LINK connection lost** — 触发条件：USB 驱动/线材/ST-LINK 固件/目标板供电问题；处理步骤：换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD；注意：部分克隆 ST-LINK 驱动兼容性差；Windows 需 ST-LINK USB 驱动；先保留原始日志/错误码再修改。
12. **USB 设备无法枚举 / Unknown device**：原因 D+/D- 接反/无 1.5k 上拉/VBUS 检测/时钟精度/驱动/描述符错误；修复检查 USB DP/DM 走线与 90Ω 差分；确认 48MHz USB 时钟源精度（HSE/PLL）；VBUS 检测/上拉；用 USB 分析仪/抓包；核对描述符与 PID/VID；边界条件/易错：部分 STM32 系列 USB 时钟只能来自 PLL/PLLSAI；F1 USB 与 CAN 共用 SRAM/中断；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| st-flash: Unknown memory region / failed to write | 烧录地址/文件格式/芯片容量不匹配 | 确认 .bin 偏移与链接脚本；使用 .hex/.elf 带地址或 STM32_Programmer_CLI 自动地址；检查 Flash 大小 | 'st-flash write app.bin 0x08000000' 需知道 Flash 起始地址；不同系列可能不同（MP1 从 0x0 启动） |
| Error: Flash Download failed - Target DLL has been cancelled / Cannot access target | 调试器无法连接目标：SWD 线序/目标未供电/复位/BOOT0/低速/芯片被读保护 | 检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT | STM32 复位后 SWD 引脚默认可调试；若固件把 PA13/PA14 配成 GPIO 或进入低功耗，需复位连接/BOOT0 拉高擦除 |
| CAN 无法收发 / bus-off | CAN 收发器接线/终端电阻/波特率/时钟/CAN_TX/RX 复用/过滤器配置 | 确认 CANH/CANL 双绞线、两端 120Ω、共地；核对波特率与 APB 时钟分频；检查 TX/RX 引脚 AF；配置过滤器/邮箱；监听模式测试；看错误状态寄存器 | CAN 与 USB 在 F1 上共用中断/内存；FDCAN 配置方式不同 |
| ADC 读数跳动/始终为 0 或满量程 | ADC 引脚未配模拟模式/通道号错/参考电压/采样时间/时钟超限/校准未做/VREF+ 悬空 | 配置 GPIO 为模拟模式（MODER=11）；核对通道与引脚；ADCCLK 不超 datasheet 上限；足够采样时间；执行校准；VREF+/VDDA 加去耦与正确电压 | 高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序 |
| HSE not ready / RCC 时钟初始化超时 | 外部晶振未起振：晶振/负载电容/焊接/引脚配置/HSE 旁路模式 | 用示波器看 OSC_IN/OUT；核对晶振频率与 CL、负载电容；尝试 HSE bypass（外部有源时钟）；检查 OSC 引脚被 GPIO 占用；调整超时/启动时间 | 晶振负载电容不匹配/走线过长会不起振；用 HSI 可先验证程序，但 USB/CAN 精度不够 |
| OpenOCD: init mode failed / target not halted | 目标未上电/复位/低功耗/调试引脚被复用/速度过高 | 检查供电与共地；'reset_config srst_only'/connect under reset；降低 adapter speed；释放 PA13/PA14；检查 BOOT0 | 固件进入 Stop/Standby 会关闭调试；用复位连接或 BOOT0 拉高 |

## 命令 / 代码片段

```c
/* STM32L1 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：st-flash: Unknown memory region / …；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STM32L1「st-flash: Unknown memory region / …」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STM32L151CBT6 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易误判：`st-flash write app.bin 0x08000000` 需知道 Flash 起始地址；不同系列可能不同（MP1 从 0x0 启动）。
- 边界条件：检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「st-flash: Unknown memory region / …」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「st-flash: Unknown memory region / …」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual Rev 16
- ST DS8927 STM32L151xx/152xx Datasheet Rev 12, Pin Definitions
- ST STM32CubeL1 v1.10.4 HAL/LL Drivers Documentation
- STM32L1 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-stm32-l1-error-002](./r01-stm32-l1-error-002.md)

---

**上一篇**：[STM32L1 API 对照速查表：IWDG 看门狗（Nucleo-L152RE](./r01-stm32-l1-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L1 错误码速查表：USB 设备无法枚举 / Unknown device（STM32](./r01-stm32-l1-error-002.md)
