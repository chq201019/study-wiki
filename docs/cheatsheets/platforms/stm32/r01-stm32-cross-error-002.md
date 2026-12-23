---
title: "STM32 跨系列错误码速查表：PWM 无输出 / 占空比不对（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）"
description: "STM32 跨系列错误码速查表：PWM 无输出 / 占空比不对；适用 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 与 STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32 跨系列 / STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 / STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL"
sources:
  - "ST STM32CubeMX v6.14.x User Manual UM1718"
  - "ST STM32CubeIDE v1.19.x User Guide UM2609"
  - "ST AN5093 / AN5396 跨系列迁移应用笔记（2026-12 核验）"
  - "STM32 跨系列 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# STM32 跨系列错误码速查表：PWM 无输出 / 占空比不对（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）

> **适用型号/版本**：STM32 跨系列（代表型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）｜ **SDK/工具链**：STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1（STM32 跨系列）
- 芯片/内核：Cortex-M0/M0+/M3/M4F/M7/M33 + Cortex-A7（MP1）
- 存储/SDK 版本：Flash 16 KB–4 MB，SRAM 2 KB–2.5 MB（按系列）；STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL
- 文档版本：ST STM32CubeMX v6.14.x User Manual UM1718
- 表型/平台组：错误码（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM 无输出 / 占空比不对**：可能原因：定时器时钟未使能/AF 映射错/高级定时器 MOE 未开/CCR>ARR/极性/引脚复用；排查与修复：使能 TIM 与 GPIO 时钟；核对 AFR 复用号；高级定时器 TIM1/TIM8 置 BDTR.MOE；ARR/PSC/CCR 计算；确认极性 CCER；用示波器测；边界/易误判：APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同。
2. **undefined reference to `HAL_GPIO_Init` / `HAL_...`** — 触发条件：HAL 模块源文件未加入/未定义 USE_HAL_DRIVER/库版本不匹配；处理步骤：加入对应 stm32xx_hal_gpio.c 等源文件或链接 HAL 静态库；在编译选项定义 USE_HAL_DRIVER；确认 CubeMX 生成的外设模块都被编译；注意：只启用 HAL 某个模块时 CubeMX 生成配置可能变化；Makefile/CMake 源文件列表同步；先保留原始日志/错误码再修改。
3. **Error: Flash Download failed - Target DLL has been cancelled / Cannot access target**：原因调试器无法连接目标：SWD 线序/目标未供电/复位/BOOT0/低速/芯片被读保护；修复检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT；边界条件/易错：STM32 复位后 SWD 引脚默认可调试；若固件把 PA13/PA14 配成 GPIO 或进入低功耗，需复位连接/BOOT0 拉高擦除；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **HAL_UART_Receive overrun / 串口乱码或丢失数据**：可能原因：波特率/时钟配置错/未清 ORE/中断优先级/接收未及时读取/电平不匹配；排查与修复：确认 HSE/PLL 与 UART 时钟源；重算 BRR；在错误回调中清 ORE（读 SR/DR）；使用 DMA+空闲中断；确认 TX/RX 交叉与 GND；3.3V TTL；边界/易误判：HAL_UART_Receive_IT 单字节/缓冲区长度管理易错；高速连续接收用 DMA+IDLE。
5. **CAN 无法收发 / bus-off** — 触发条件：CAN 收发器接线/终端电阻/波特率/时钟/CAN_TX/RX 复用/过滤器配置；处理步骤：确认 CANH/CANL 双绞线、两端 120Ω、共地；核对波特率与 APB 时钟分频；检查 TX/RX 引脚 AF；配置过滤器/邮箱；监听模式测试；看错误状态寄存器；注意：CAN 与 USB 在 F1 上共用中断/内存；FDCAN 配置方式不同；先保留原始日志/错误码再修改。
6. **region 'FLASH' overflowed by N bytes / No space in execution regions**：原因代码/常量/库超出 Flash 容量或链接脚本区域设置错；修复查看 .map/.size；裁剪日志/浮点 printf/优化 -Os；启用 LTO/删除未用 HAL 模块；确认链接脚本 Flash 大小与型号一致（如 F103C8 标称 64KB，具体容量以型号数据手册为准）；边界条件/易错：某些型号 Flash 实际大于标称但不可依赖；不要随意改链接脚本超出物理容量；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **STM32 HAL_Delay 卡死 / SysTick 不工作**：可能原因：SysTick 中断优先级/中断未使能/HAL_InitTick 未调用/时钟配置错/在中断里调用 HAL_Delay；排查与修复：确保 HAL_Init 与 SystemClock_Config 调用顺序；检查 SysTick_Handler 与优先级；中断中不要用阻塞 HAL_Delay；核对 HSE/HSI 与 tick 频率；边界/易误判：FreeRTOS 接管 SysTick 后 HAL_Delay 行为不同；需使用 osDelay/vTaskDelay。
8. **USB 设备无法枚举 / Unknown device** — 触发条件：D+/D- 接反/无 1.5k 上拉/VBUS 检测/时钟精度/驱动/描述符错误；处理步骤：检查 USB DP/DM 走线与 90Ω 差分；确认 48MHz USB 时钟源精度（HSE/PLL）；VBUS 检测/上拉；用 USB 分析仪/抓包；核对描述符与 PID/VID；注意：部分 STM32 系列 USB 时钟只能来自 PLL/PLLSAI；F1 USB 与 CAN 共用 SRAM/中断；先保留原始日志/错误码再修改。
9. **ADC 读数跳动/始终为 0 或满量程**：原因 ADC 引脚未配模拟模式/通道号错/参考电压/采样时间/时钟超限/校准未做/VREF+ 悬空；修复配置 GPIO 为模拟模式（MODER=11）；核对通道与引脚；ADCCLK 不超 datasheet 上限；足够采样时间；执行校准；VREF+/VDDA 加去耦与正确电压；边界条件/易错：高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **No ST-LINK detected / ST-LINK connection lost**：可能原因：USB 驱动/线材/ST-LINK 固件/目标板供电问题；排查与修复：换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD；边界/易误判：部分克隆 ST-LINK 驱动兼容性差；Windows 需 ST-LINK USB 驱动。
11. **独立看门狗 IWDG 反复复位** — 触发条件：IWDG 启动后无法关闭/喂狗超时/时钟 LSI 频率偏差/低功耗模式仍计数；处理步骤：启动时配置合适预分频/重载值；在主循环/任务中定期喂狗；确认 LSI 频率范围；调试断点时看门狗仍运行需配置 DBGMCU 冻结；注意：IWDG 启动后不可关闭；HAL_IWDG_Refresh 需在合理周期内调用；不要只在中断里喂狗掩盖卡死；先保留原始日志/错误码再修改。
12. **Keil/IDE 找不到器件或下载算法**：原因器件支持包未安装/型号选错/下载算法 Flash 大小不匹配；修复安装对应 STM32 系列 Device Family Pack；选对具体型号；检查调试设置/Flash Download 算法；更新 CubeIDE/CubeProgrammer；边界条件/易错：克隆芯片/不同容量 Flash 需确认 ID 与算法；不要用通用算法冒险；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| PWM 无输出 / 占空比不对 | 定时器时钟未使能/AF 映射错/高级定时器 MOE 未开/CCR>ARR/极性/引脚复用 | 使能 TIM 与 GPIO 时钟；核对 AFR 复用号；高级定时器 TIM1/TIM8 置 BDTR.MOE；ARR/PSC/CCR 计算；确认极性 CCER；用示波器测 | APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同 |
| undefined reference to 'HAL_GPIO_Init' / 'HAL_...' | HAL 模块源文件未加入/未定义 USE_HAL_DRIVER/库版本不匹配 | 加入对应 stm32xx_hal_gpio.c 等源文件或链接 HAL 静态库；在编译选项定义 USE_HAL_DRIVER；确认 CubeMX 生成的外设模块都被编译 | 只启用 HAL 某个模块时 CubeMX 生成配置可能变化；Makefile/CMake 源文件列表同步 |
| Error: Flash Download failed - Target DLL has been cancelled / Cannot access target | 调试器无法连接目标：SWD 线序/目标未供电/复位/BOOT0/低速/芯片被读保护 | 检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT | STM32 复位后 SWD 引脚默认可调试；若固件把 PA13/PA14 配成 GPIO 或进入低功耗，需复位连接/BOOT0 拉高擦除 |
| HAL_UART_Receive overrun / 串口乱码或丢失数据 | 波特率/时钟配置错/未清 ORE/中断优先级/接收未及时读取/电平不匹配 | 确认 HSE/PLL 与 UART 时钟源；重算 BRR；在错误回调中清 ORE（读 SR/DR）；使用 DMA+空闲中断；确认 TX/RX 交叉与 GND；3.3V TTL | HAL_UART_Receive_IT 单字节/缓冲区长度管理易错；高速连续接收用 DMA+IDLE |
| CAN 无法收发 / bus-off | CAN 收发器接线/终端电阻/波特率/时钟/CAN_TX/RX 复用/过滤器配置 | 确认 CANH/CANL 双绞线、两端 120Ω、共地；核对波特率与 APB 时钟分频；检查 TX/RX 引脚 AF；配置过滤器/邮箱；监听模式测试；看错误状态寄存器 | CAN 与 USB 在 F1 上共用中断/内存；FDCAN 配置方式不同 |
| region 'FLASH' overflowed by N bytes / No space in execution regions | 代码/常量/库超出 Flash 容量或链接脚本区域设置错 | 查看 .map/.size；裁剪日志/浮点 printf/优化 -Os；启用 LTO/删除未用 HAL 模块；确认链接脚本 Flash 大小与型号一致（如 F103C8 标称 64KB，具体容量以型号数据手册为准） | 某些型号 Flash 实际大于标称但不可依赖；不要随意改链接脚本超出物理容量 |

## 命令 / 代码片段

```c
/* STM32 跨系列 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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

用于 STM32 跨系列项目评审时，可按「PWM 无输出 / 占空比不对」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易误判：APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同。
- 边界条件：加入对应 stm32xx_hal_gpio.c 等源文件或链接 HAL 静态库；在编译选项定义 USE_HAL_DRIVER；确认 CubeMX 生成的外设模块都被编译。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「PWM 无输出 / 占空比不对」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM 无输出 / 占空比不对」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST STM32CubeMX v6.14.x User Manual UM1718
- ST STM32CubeIDE v1.19.x User Guide UM2609
- ST AN5093 / AN5396 跨系列迁移应用笔记（2026-12 核验）
- STM32 跨系列官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-stm32-cross-error-003](./r01-stm32-cross-error-003.md)

---

**上一篇**：[STM32 跨系列错误码速查表：USB 设备无法枚举 / Unknown device（STM](./r01-stm32-cross-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列错误码速查表：region 'FLASH' overflowed by N](./r01-stm32-cross-error-003.md)
