---
title: "STM32G4 错误码速查表：ADC 读数跳动/始终为 0 或满量程（STM32G491RE）"
description: "STM32G4 错误码速查表：ADC 读数跳动/始终为 0 或满量程；适用 STM32G491RE 与 STM32CubeG4 v1.6.0 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G491RE / STM32CubeG4 v1.6.0 / HAL v1.6.x"
sources:
  - "ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7"
  - "ST DS12295 STM32G431x6/x8/xB Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeG4 v1.6.0 HAL/LL Drivers Documentation"
  - "STM32G4 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# STM32G4 错误码速查表：ADC 读数跳动/始终为 0 或满量程（STM32G491RE）

> **适用型号/版本**：STM32G4（代表型号：STM32G491RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.0 / HAL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G491RE（STM32G4）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/HRTIM）
- 存储/SDK 版本：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.0 / HAL v1.6.x
- 文档版本：ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7
- 表型/平台组：错误码（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC 读数跳动/始终为 0 或满量程**：可能原因：ADC 引脚未配模拟模式/通道号错/参考电压/采样时间/时钟超限/校准未做/VREF+ 悬空；排查与修复：配置 GPIO 为模拟模式（MODER=11）；核对通道与引脚；ADCCLK 不超 datasheet 上限；足够采样时间；执行校准；VREF+/VDDA 加去耦与正确电压；边界/易误判：高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序。
2. **undefined reference to `HAL_GPIO_Init` / `HAL_...`** — 触发条件：HAL 模块源文件未加入/未定义 USE_HAL_DRIVER/库版本不匹配；处理步骤：加入对应 stm32xx_hal_gpio.c 等源文件或链接 HAL 静态库；在编译选项定义 USE_HAL_DRIVER；确认 CubeMX 生成的外设模块都被编译；注意：只启用 HAL 某个模块时 CubeMX 生成配置可能变化；Makefile/CMake 源文件列表同步；先保留原始日志/错误码再修改。
3. **Error[Pe020]: identifier ... is undefined**：原因 Keil 头文件/器件宏/源文件未加入工程/C 标准配置；修复在工程选项中定义器件宏（如 STM32F103xB 按系列/HAL 需要）；检查 Include Paths；添加缺失 .c 文件；确认头文件匹配系列；边界条件/易错：HAL 工程必须定义对应 STM32xxx 宏与 USE_HAL_DRIVER；不同系列宏不同；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **HSE not ready / RCC 时钟初始化超时**：可能原因：外部晶振未起振：晶振/负载电容/焊接/引脚配置/HSE 旁路模式；排查与修复：用示波器看 OSC_IN/OUT；核对晶振频率与 CL、负载电容；尝试 HSE bypass（外部有源时钟）；检查 OSC 引脚被 GPIO 占用；调整超时/启动时间；边界/易误判：晶振负载电容不匹配/走线过长会不起振；用 HSI 可先验证程序，但 USB/CAN 精度不够。
5. **STM32 HAL_Delay 卡死 / SysTick 不工作** — 触发条件：SysTick 中断优先级/中断未使能/HAL_InitTick 未调用/时钟配置错/在中断里调用 HAL_Delay；处理步骤：确保 HAL_Init 与 SystemClock_Config 调用顺序；检查 SysTick_Handler 与优先级；中断中不要用阻塞 HAL_Delay；核对 HSE/HSI 与 tick 频率；注意：FreeRTOS 接管 SysTick 后 HAL_Delay 行为不同；需使用 osDelay/vTaskDelay；先保留原始日志/错误码再修改。
6. **No ST-LINK detected / ST-LINK connection lost**：原因 USB 驱动/线材/ST-LINK 固件/目标板供电问题；修复换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD；边界条件/易错：部分克隆 ST-LINK 驱动兼容性差；Windows 需 ST-LINK USB 驱动；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **HardFault_Handler 死循环 / HardFault**：可能原因：非法内存访问/未对齐/栈溢出/未使能时钟/Flash latency 错/中断向量表位置错/函数指针非法；排查与修复：查 SCB->CFSR/HFSR/MMFAR/BFAR；检查栈大小与 MSP/PSP；确认向量表偏移（VTOR/SCB->VTOR）与链接脚本；Flash latency/时钟配置；用 GDB 回溯；边界/易误判：Cortex-M0/M0+ 无 FSR 详细信息较少；F7/H7 注意 D-Cache 与 MPU/内存区域属性。
8. **CAN 无法收发 / bus-off** — 触发条件：CAN 收发器接线/终端电阻/波特率/时钟/CAN_TX/RX 复用/过滤器配置；处理步骤：确认 CANH/CANL 双绞线、两端 120Ω、共地；核对波特率与 APB 时钟分频；检查 TX/RX 引脚 AF；配置过滤器/邮箱；监听模式测试；看错误状态寄存器；注意：CAN 与 USB 在 F1 上共用中断/内存；FDCAN 配置方式不同；先保留原始日志/错误码再修改。
9. **OpenOCD: init mode failed / target not halted**：原因目标未上电/复位/低功耗/调试引脚被复用/速度过高；修复检查供电与共地；`reset_config srst_only`/connect under reset；降低 adapter speed；释放 PA13/PA14；检查 BOOT0；边界条件/易错：固件进入 Stop/Standby 会关闭调试；用复位连接或 BOOT0 拉高；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **PWM 无输出 / 占空比不对**：可能原因：定时器时钟未使能/AF 映射错/高级定时器 MOE 未开/CCR>ARR/极性/引脚复用；排查与修复：使能 TIM 与 GPIO 时钟；核对 AFR 复用号；高级定时器 TIM1/TIM8 置 BDTR.MOE；ARR/PSC/CCR 计算；确认极性 CCER；用示波器测；边界/易误判：APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同。
11. **Error: Flash Download failed - Target DLL has been cancelled / Cannot access target** — 触发条件：调试器无法连接目标：SWD 线序/目标未供电/复位/BOOT0/低速/芯片被读保护；处理步骤：检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT；注意：STM32 复位后 SWD 引脚默认可调试；若固件把 PA13/PA14 配成 GPIO 或进入低功耗，需复位连接/BOOT0 拉高擦除；先保留原始日志/错误码再修改。
12. **USB 设备无法枚举 / Unknown device**：原因 D+/D- 接反/无 1.5k 上拉/VBUS 检测/时钟精度/驱动/描述符错误；修复检查 USB DP/DM 走线与 90Ω 差分；确认 48MHz USB 时钟源精度（HSE/PLL）；VBUS 检测/上拉；用 USB 分析仪/抓包；核对描述符与 PID/VID；边界条件/易错：部分 STM32 系列 USB 时钟只能来自 PLL/PLLSAI；F1 USB 与 CAN 共用 SRAM/中断；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| ADC 读数跳动/始终为 0 或满量程 | ADC 引脚未配模拟模式/通道号错/参考电压/采样时间/时钟超限/校准未做/VREF+ 悬空 | 配置 GPIO 为模拟模式（MODER=11）；核对通道与引脚；ADCCLK 不超 datasheet 上限；足够采样时间；执行校准；VREF+/VDDA 加去耦与正确电压 | 高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序 |
| undefined reference to 'HAL_GPIO_Init' / 'HAL_...' | HAL 模块源文件未加入/未定义 USE_HAL_DRIVER/库版本不匹配 | 加入对应 stm32xx_hal_gpio.c 等源文件或链接 HAL 静态库；在编译选项定义 USE_HAL_DRIVER；确认 CubeMX 生成的外设模块都被编译 | 只启用 HAL 某个模块时 CubeMX 生成配置可能变化；Makefile/CMake 源文件列表同步 |
| Error[Pe020]: identifier ... is undefined | Keil 头文件/器件宏/源文件未加入工程/C 标准配置 | 在工程选项中定义器件宏（如 STM32F103xB 按系列/HAL 需要）；检查 Include Paths；添加缺失 .c 文件；确认头文件匹配系列 | HAL 工程必须定义对应 STM32xxx 宏与 USE_HAL_DRIVER；不同系列宏不同 |
| HSE not ready / RCC 时钟初始化超时 | 外部晶振未起振：晶振/负载电容/焊接/引脚配置/HSE 旁路模式 | 用示波器看 OSC_IN/OUT；核对晶振频率与 CL、负载电容；尝试 HSE bypass（外部有源时钟）；检查 OSC 引脚被 GPIO 占用；调整超时/启动时间 | 晶振负载电容不匹配/走线过长会不起振；用 HSI 可先验证程序，但 USB/CAN 精度不够 |
| STM32 HAL_Delay 卡死 / SysTick 不工作 | SysTick 中断优先级/中断未使能/HAL_InitTick 未调用/时钟配置错/在中断里调用 HAL_Delay | 确保 HAL_Init 与 SystemClock_Config 调用顺序；检查 SysTick_Handler 与优先级；中断中不要用阻塞 HAL_Delay；核对 HSE/HSI 与 tick 频率 | FreeRTOS 接管 SysTick 后 HAL_Delay 行为不同；需使用 osDelay/vTaskDelay |
| No ST-LINK detected / ST-LINK connection lost | USB 驱动/线材/ST-LINK 固件/目标板供电问题 | 换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD | 部分克隆 ST-LINK 驱动兼容性差；Windows 需 ST-LINK USB 驱动 |

## 命令 / 代码片段

```c
/* STM32G4 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：ADC 读数跳动/始终为 0 或满量程；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

在 STM32G491RE 上落实「ADC 读数跳动/始终为 0 或满量程」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易误判：高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序。
- 边界条件：加入对应 stm32xx_hal_gpio.c 等源文件或链接 HAL 静态库；在编译选项定义 USE_HAL_DRIVER；确认 CubeMX 生成的外设模块都被编译。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32G4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「ADC 读数跳动/始终为 0 或满量程」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC 读数跳动/始终为 0 或满量程」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7
- ST DS12295 STM32G431x6/x8/xB Datasheet Rev 5, Pin Definitions
- ST STM32CubeG4 v1.6.0 HAL/LL Drivers Documentation
- STM32G4 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-stm32-g4-error-003](./r01-stm32-g4-error-003.md)

---

**上一篇**：[STM32G4 错误码速查表：LINK: multiple definition of ...（](./r01-stm32-g4-error-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 外设/寄存器速查表：系列专属外设/特性（STM32G431CBU6 ·](./r01-stm32-g4-periph-001.md)
