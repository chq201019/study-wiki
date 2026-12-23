---
title: "STM32L0 错误码速查表：ADC 读数跳动/始终为 0 或满量程（Nucleo-L031K6）"
description: "STM32L0 错误码速查表：ADC 读数跳动/始终为 0 或满量程；适用 Nucleo-L031K6 与 STM32CubeL0 v1.13.0 / HAL v1.13.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / Nucleo-L031K6 / STM32CubeL0 v1.13.0 / HAL v1.13.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6"
  - "ST DS10688 STM32L053x6/x8 Datasheet Rev 8, Pin Definitions"
  - "ST STM32CubeL0 v1.13.0 HAL/LL Drivers Documentation"
  - "STM32L0 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# STM32L0 错误码速查表：ADC 读数跳动/始终为 0 或满量程（Nucleo-L031K6）

> **适用型号/版本**：STM32L0（代表型号：Nucleo-L031K6）｜ **SDK/工具链**：STM32CubeL0 v1.13.0 / HAL v1.13.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-L031K6（STM32L0）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储/SDK 版本：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.13.0 / HAL v1.13.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6
- 表型/平台组：错误码（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC 读数跳动/始终为 0 或满量程**：可能原因：ADC 引脚未配模拟模式/通道号错/参考电压/采样时间/时钟超限/校准未做/VREF+ 悬空；排查与修复：配置 GPIO 为模拟模式（MODER=11）；核对通道与引脚；ADCCLK 不超 datasheet 上限；足够采样时间；执行校准；VREF+/VDDA 加去耦与正确电压；边界/易误判：高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序。
2. **Error[Pe020]: identifier ... is undefined** — 触发条件：Keil 头文件/器件宏/源文件未加入工程/C 标准配置；处理步骤：在工程选项中定义器件宏（如 STM32F103xB 按系列/HAL 需要）；检查 Include Paths；添加缺失 .c 文件；确认头文件匹配系列；注意：HAL 工程必须定义对应 STM32xxx 宏与 USE_HAL_DRIVER；不同系列宏不同；先保留原始日志/错误码再修改。
3. **HardFault_Handler 死循环 / HardFault**：原因非法内存访问/未对齐/栈溢出/未使能时钟/Flash latency 错/中断向量表位置错/函数指针非法；修复查 SCB->CFSR/HFSR/MMFAR/BFAR；检查栈大小与 MSP/PSP；确认向量表偏移（VTOR/SCB->VTOR）与链接脚本；Flash latency/时钟配置；用 GDB 回溯；边界条件/易错：Cortex-M0/M0+ 无 FSR 详细信息较少；F7/H7 注意 D-Cache 与 MPU/内存区域属性；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **region 'FLASH' overflowed by N bytes / No space in execution regions**：可能原因：代码/常量/库超出 Flash 容量或链接脚本区域设置错；排查与修复：查看 .map/.size；裁剪日志/浮点 printf/优化 -Os；启用 LTO/删除未用 HAL 模块；确认链接脚本 Flash 大小与型号一致（如 F103C8 标称 64KB，具体容量以型号数据手册为准）；边界/易误判：某些型号 Flash 实际大于标称但不可依赖；不要随意改链接脚本超出物理容量。
5. **No ST-LINK detected / ST-LINK connection lost** — 触发条件：USB 驱动/线材/ST-LINK 固件/目标板供电问题；处理步骤：换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD；注意：部分克隆 ST-LINK 驱动兼容性差；Windows 需 ST-LINK USB 驱动；先保留原始日志/错误码再修改。
6. **独立看门狗 IWDG 反复复位**：原因 IWDG 启动后无法关闭/喂狗超时/时钟 LSI 频率偏差/低功耗模式仍计数；修复启动时配置合适预分频/重载值；在主循环/任务中定期喂狗；确认 LSI 频率范围；调试断点时看门狗仍运行需配置 DBGMCU 冻结；边界条件/易错：IWDG 启动后不可关闭；HAL_IWDG_Refresh 需在合理周期内调用；不要只在中断里喂狗掩盖卡死；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **CAN 无法收发 / bus-off**：可能原因：CAN 收发器接线/终端电阻/波特率/时钟/CAN_TX/RX 复用/过滤器配置；排查与修复：确认 CANH/CANL 双绞线、两端 120Ω、共地；核对波特率与 APB 时钟分频；检查 TX/RX 引脚 AF；配置过滤器/邮箱；监听模式测试；看错误状态寄存器；边界/易误判：CAN 与 USB 在 F1 上共用中断/内存；FDCAN 配置方式不同。
8. **HSE not ready / RCC 时钟初始化超时** — 触发条件：外部晶振未起振：晶振/负载电容/焊接/引脚配置/HSE 旁路模式；处理步骤：用示波器看 OSC_IN/OUT；核对晶振频率与 CL、负载电容；尝试 HSE bypass（外部有源时钟）；检查 OSC 引脚被 GPIO 占用；调整超时/启动时间；注意：晶振负载电容不匹配/走线过长会不起振；用 HSI 可先验证程序，但 USB/CAN 精度不够；先保留原始日志/错误码再修改。
9. **Flash 编程失败 / HAL_FLASH_Program 返回错误**：原因 Flash 未解锁/未擦除/地址非对齐/写保护/中断取指干扰/供电不稳；修复调用 HAL_FLASH_Unlock；按页/扇区擦除并检查错误标志；确保写入地址对齐与范围；清除错误标志；写期间关闭中断/关键代码放 RAM；边界条件/易错：不同系列页/扇区大小不同；擦除时间较长注意看门狗；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **Keil/IDE 找不到器件或下载算法**：可能原因：器件支持包未安装/型号选错/下载算法 Flash 大小不匹配；排查与修复：安装对应 STM32 系列 Device Family Pack；选对具体型号；检查调试设置/Flash Download 算法；更新 CubeIDE/CubeProgrammer；边界/易误判：克隆芯片/不同容量 Flash 需确认 ID 与算法；不要用通用算法冒险。
11. **undefined reference to `HAL_GPIO_Init` / `HAL_...`** — 触发条件：HAL 模块源文件未加入/未定义 USE_HAL_DRIVER/库版本不匹配；处理步骤：加入对应 stm32xx_hal_gpio.c 等源文件或链接 HAL 静态库；在编译选项定义 USE_HAL_DRIVER；确认 CubeMX 生成的外设模块都被编译；注意：只启用 HAL 某个模块时 CubeMX 生成配置可能变化；Makefile/CMake 源文件列表同步；先保留原始日志/错误码再修改。
12. **Error: Flash Download failed - Target DLL has been cancelled / Cannot access target**：原因调试器无法连接目标：SWD 线序/目标未供电/复位/BOOT0/低速/芯片被读保护；修复检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT；边界条件/易错：STM32 复位后 SWD 引脚默认可调试；若固件把 PA13/PA14 配成 GPIO 或进入低功耗，需复位连接/BOOT0 拉高擦除；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| ADC 读数跳动/始终为 0 或满量程 | ADC 引脚未配模拟模式/通道号错/参考电压/采样时间/时钟超限/校准未做/VREF+ 悬空 | 配置 GPIO 为模拟模式（MODER=11）；核对通道与引脚；ADCCLK 不超 datasheet 上限；足够采样时间；执行校准；VREF+/VDDA 加去耦与正确电压 | 高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序 |
| Error[Pe020]: identifier ... is undefined | Keil 头文件/器件宏/源文件未加入工程/C 标准配置 | 在工程选项中定义器件宏（如 STM32F103xB 按系列/HAL 需要）；检查 Include Paths；添加缺失 .c 文件；确认头文件匹配系列 | HAL 工程必须定义对应 STM32xxx 宏与 USE_HAL_DRIVER；不同系列宏不同 |
| HardFault_Handler 死循环 / HardFault | 非法内存访问/未对齐/栈溢出/未使能时钟/Flash latency 错/中断向量表位置错/函数指针非法 | 查 SCB->CFSR/HFSR/MMFAR/BFAR；检查栈大小与 MSP/PSP；确认向量表偏移（VTOR/SCB->VTOR）与链接脚本；Flash latency/时钟配置；用 GDB 回溯 | Cortex-M0/M0+ 无 FSR 详细信息较少；F7/H7 注意 D-Cache 与 MPU/内存区域属性 |
| region 'FLASH' overflowed by N bytes / No space in execution regions | 代码/常量/库超出 Flash 容量或链接脚本区域设置错 | 查看 .map/.size；裁剪日志/浮点 printf/优化 -Os；启用 LTO/删除未用 HAL 模块；确认链接脚本 Flash 大小与型号一致（如 F103C8 标称 64KB，具体容量以型号数据手册为准） | 某些型号 Flash 实际大于标称但不可依赖；不要随意改链接脚本超出物理容量 |
| No ST-LINK detected / ST-LINK connection lost | USB 驱动/线材/ST-LINK 固件/目标板供电问题 | 换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD | 部分克隆 ST-LINK 驱动兼容性差；Windows 需 ST-LINK USB 驱动 |
| 独立看门狗 IWDG 反复复位 | IWDG 启动后无法关闭/喂狗超时/时钟 LSI 频率偏差/低功耗模式仍计数 | 启动时配置合适预分频/重载值；在主循环/任务中定期喂狗；确认 LSI 频率范围；调试断点时看门狗仍运行需配置 DBGMCU 冻结 | IWDG 启动后不可关闭；HAL_IWDG_Refresh 需在合理周期内调用；不要只在中断里喂狗掩盖卡死 |

## 命令 / 代码片段

```c
/* STM32L0 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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

本表用于 STM32L0 的「ADC 读数跳动/始终为 0 或满量程」核对：先确认供电/共地与 Nucleo-L031K6 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易误判：高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序。
- 边界条件：在工程选项中定义器件宏（如 STM32F103xB 按系列/HAL 需要）；检查 Include Paths；添加缺失 .c 文件；确认头文件匹配系列。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F1 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「ADC 读数跳动/始终为 0 或满量程」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC 读数跳动/始终为 0 或满量程」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6
- ST DS10688 STM32L053x6/x8 Datasheet Rev 8, Pin Definitions
- ST STM32CubeL0 v1.13.0 HAL/LL Drivers Documentation
- STM32L0 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-stm32-l0-error-003](./r01-stm32-l0-error-003.md)

---

**上一篇**：[STM32L0 错误码速查表：HardFault_Handler 死循环 / HardFault](./r01-stm32-l0-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L0 外设/寄存器速查表：比较器 / 运放 / CORDIC / FMAC（STM32](./r01-stm32-l0-periph-001.md)
