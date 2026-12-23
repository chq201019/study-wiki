---
title: "STM32U0/U5 错误码速查表：PWM 无输出 / 占空比不对（STM32U031C8T6）"
description: "STM32U0/U5 错误码速查表：PWM 无输出 / 占空比不对；适用 STM32U031C8T6 与 STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U031C8T6 / STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0"
sources:
  - "ST RM0456 STM32U575/585 Reference Manual Rev 5"
  - "ST RM0503 STM32U031 Reference Manual Rev 1 / Datasheet"
  - "ST STM32CubeU5 v1.7.0 HAL/LL Drivers Documentation"
  - "STM32U0/U5 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# STM32U0/U5 错误码速查表：PWM 无输出 / 占空比不对（STM32U031C8T6）

> **适用型号/版本**：STM32U0/U5（代表型号：STM32U031C8T6）｜ **SDK/工具链**：STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32U031C8T6（STM32U0/U5）
- 芯片/内核：Cortex-M0+（U0）/ Cortex-M33（U5）160 MHz
- 存储/SDK 版本：32 KB–4 MB Flash，8–2.5 MB SRAM（按型号）；STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0
- 文档版本：ST RM0456 STM32U575/585 Reference Manual Rev 5
- 表型/平台组：错误码（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM 无输出 / 占空比不对**：可能原因：定时器时钟未使能/AF 映射错/高级定时器 MOE 未开/CCR>ARR/极性/引脚复用；排查与修复：使能 TIM 与 GPIO 时钟；核对 AFR 复用号；高级定时器 TIM1/TIM8 置 BDTR.MOE；ARR/PSC/CCR 计算；确认极性 CCER；用示波器测；边界/易误判：APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同。
2. **ADC 读数跳动/始终为 0 或满量程** — 触发条件：ADC 引脚未配模拟模式/通道号错/参考电压/采样时间/时钟超限/校准未做/VREF+ 悬空；处理步骤：配置 GPIO 为模拟模式（MODER=11）；核对通道与引脚；ADCCLK 不超 datasheet 上限；足够采样时间；执行校准；VREF+/VDDA 加去耦与正确电压；注意：高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序；先保留原始日志/错误码再修改。
3. **HSE not ready / RCC 时钟初始化超时**：原因外部晶振未起振：晶振/负载电容/焊接/引脚配置/HSE 旁路模式；修复用示波器看 OSC_IN/OUT；核对晶振频率与 CL、负载电容；尝试 HSE bypass（外部有源时钟）；检查 OSC 引脚被 GPIO 占用；调整超时/启动时间；边界条件/易错：晶振负载电容不匹配/走线过长会不起振；用 HSI 可先验证程序，但 USB/CAN 精度不够；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **OpenOCD: init mode failed / target not halted**：可能原因：目标未上电/复位/低功耗/调试引脚被复用/速度过高；排查与修复：检查供电与共地；`reset_config srst_only`/connect under reset；降低 adapter speed；释放 PA13/PA14；检查 BOOT0；边界/易误判：固件进入 Stop/Standby 会关闭调试；用复位连接或 BOOT0 拉高。
5. **HardFault_Handler 死循环 / HardFault** — 触发条件：非法内存访问/未对齐/栈溢出/未使能时钟/Flash latency 错/中断向量表位置错/函数指针非法；处理步骤：查 SCB->CFSR/HFSR/MMFAR/BFAR；检查栈大小与 MSP/PSP；确认向量表偏移（VTOR/SCB->VTOR）与链接脚本；Flash latency/时钟配置；用 GDB 回溯；注意：Cortex-M0/M0+ 无 FSR 详细信息较少；F7/H7 注意 D-Cache 与 MPU/内存区域属性；先保留原始日志/错误码再修改。
6. **LINK: multiple definition of `...`**：原因重复定义函数/全局变量/头文件里定义变量/多个 .c 都包含实现；修复头文件用 `extern` 声明、在单个 .c 定义；加 include guard；检查工程重复加入源文件/库；使用 static 限定文件内函数；边界条件/易错：不同库都提供同名弱/强符号冲突；检查启动文件与库版本；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **Keil/IDE 找不到器件或下载算法**：可能原因：器件支持包未安装/型号选错/下载算法 Flash 大小不匹配；排查与修复：安装对应 STM32 系列 Device Family Pack；选对具体型号；检查调试设置/Flash Download 算法；更新 CubeIDE/CubeProgrammer；边界/易误判：克隆芯片/不同容量 Flash 需确认 ID 与算法；不要用通用算法冒险。
8. **HAL_I2C_Master_Transmit returns HAL_BUSY / HAL_ERROR / HAL_TIMEOUT** — 触发条件：I2C 从机无应答/地址错/上拉缺失/引脚复用错/外设时钟未开/总线挂死；处理步骤：检查 I2C 引脚 AF 配置与 GPIO 时钟、I2C 时钟使能；确认 4.7kΩ 上拉到 3.3V；用地址扫描；降低速率；恢复总线（GPIO 模拟 9 时钟后重新初始化）；检查勘误；注意：STM32F1/F4 旧 I2C 外设有已知 busy/勘误，可用软件 I2C/新系列或按 ES 应用笔记规避；先保留原始日志/错误码再修改。
9. **undefined reference to `HAL_GPIO_Init` / `HAL_...`**：原因 HAL 模块源文件未加入/未定义 USE_HAL_DRIVER/库版本不匹配；修复加入对应 stm32xx_hal_gpio.c 等源文件或链接 HAL 静态库；在编译选项定义 USE_HAL_DRIVER；确认 CubeMX 生成的外设模块都被编译；边界条件/易错：只启用 HAL 某个模块时 CubeMX 生成配置可能变化；Makefile/CMake 源文件列表同步；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **st-flash: Unknown memory region / failed to write**：可能原因：烧录地址/文件格式/芯片容量不匹配；排查与修复：确认 .bin 偏移与链接脚本；使用 .hex/.elf 带地址或 STM32_Programmer_CLI 自动地址；检查 Flash 大小；边界/易误判：`st-flash write app.bin 0x08000000` 需知道 Flash 起始地址；不同系列可能不同（MP1 从 0x0 启动）。
11. **USB 设备无法枚举 / Unknown device** — 触发条件：D+/D- 接反/无 1.5k 上拉/VBUS 检测/时钟精度/驱动/描述符错误；处理步骤：检查 USB DP/DM 走线与 90Ω 差分；确认 48MHz USB 时钟源精度（HSE/PLL）；VBUS 检测/上拉；用 USB 分析仪/抓包；核对描述符与 PID/VID；注意：部分 STM32 系列 USB 时钟只能来自 PLL/PLLSAI；F1 USB 与 CAN 共用 SRAM/中断；先保留原始日志/错误码再修改。
12. **独立看门狗 IWDG 反复复位**：原因 IWDG 启动后无法关闭/喂狗超时/时钟 LSI 频率偏差/低功耗模式仍计数；修复启动时配置合适预分频/重载值；在主循环/任务中定期喂狗；确认 LSI 频率范围；调试断点时看门狗仍运行需配置 DBGMCU 冻结；边界条件/易错：IWDG 启动后不可关闭；HAL_IWDG_Refresh 需在合理周期内调用；不要只在中断里喂狗掩盖卡死；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| PWM 无输出 / 占空比不对 | 定时器时钟未使能/AF 映射错/高级定时器 MOE 未开/CCR>ARR/极性/引脚复用 | 使能 TIM 与 GPIO 时钟；核对 AFR 复用号；高级定时器 TIM1/TIM8 置 BDTR.MOE；ARR/PSC/CCR 计算；确认极性 CCER；用示波器测 | APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同 |
| ADC 读数跳动/始终为 0 或满量程 | ADC 引脚未配模拟模式/通道号错/参考电压/采样时间/时钟超限/校准未做/VREF+ 悬空 | 配置 GPIO 为模拟模式（MODER=11）；核对通道与引脚；ADCCLK 不超 datasheet 上限；足够采样时间；执行校准；VREF+/VDDA 加去耦与正确电压 | 高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序 |
| HSE not ready / RCC 时钟初始化超时 | 外部晶振未起振：晶振/负载电容/焊接/引脚配置/HSE 旁路模式 | 用示波器看 OSC_IN/OUT；核对晶振频率与 CL、负载电容；尝试 HSE bypass（外部有源时钟）；检查 OSC 引脚被 GPIO 占用；调整超时/启动时间 | 晶振负载电容不匹配/走线过长会不起振；用 HSI 可先验证程序，但 USB/CAN 精度不够 |
| OpenOCD: init mode failed / target not halted | 目标未上电/复位/低功耗/调试引脚被复用/速度过高 | 检查供电与共地；'reset_config srst_only'/connect under reset；降低 adapter speed；释放 PA13/PA14；检查 BOOT0 | 固件进入 Stop/Standby 会关闭调试；用复位连接或 BOOT0 拉高 |
| HardFault_Handler 死循环 / HardFault | 非法内存访问/未对齐/栈溢出/未使能时钟/Flash latency 错/中断向量表位置错/函数指针非法 | 查 SCB->CFSR/HFSR/MMFAR/BFAR；检查栈大小与 MSP/PSP；确认向量表偏移（VTOR/SCB->VTOR）与链接脚本；Flash latency/时钟配置；用 GDB 回溯 | Cortex-M0/M0+ 无 FSR 详细信息较少；F7/H7 注意 D-Cache 与 MPU/内存区域属性 |
| LINK: multiple definition of '...' | 重复定义函数/全局变量/头文件里定义变量/多个 .c 都包含实现 | 头文件用 'extern' 声明、在单个 .c 定义；加 include guard；检查工程重复加入源文件/库；使用 static 限定文件内函数 | 不同库都提供同名弱/强符号冲突；检查启动文件与库版本 |

## 命令 / 代码片段

```c
/* STM32U0/U5 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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

排查 STM32U0/U5 的「PWM 无输出 / 占空比不对」问题时，先对照本表确认 STM32U031C8T6 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易误判：APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同。
- 边界条件：配置 GPIO 为模拟模式（MODER=11）；核对通道与引脚；ADCCLK 不超 datasheet 上限；足够采样时间；执行校准；VREF+/VDDA 加去耦与正确电压。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32U0/U5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「PWM 无输出 / 占空比不对」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM 无输出 / 占空比不对」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0456 STM32U575/585 Reference Manual Rev 5
- ST RM0503 STM32U031 Reference Manual Rev 1 / Datasheet
- ST STM32CubeU5 v1.7.0 HAL/LL Drivers Documentation
- STM32U0/U5 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-stm32-u0-u5-error-002](./r01-stm32-u0-u5-error-002.md)

---

**上一篇**：[STM32U0/U5 API 对照速查表：USB CDC/设备（STM32U031C8T6](./r01-stm32-u0-u5-api-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 错误码速查表：Error: Could not verify ST dev](./r01-stm32-u0-u5-error-002.md)
