---
title: "STM32U0/U5 错误码速查表：PWM 无输出 / 占空比不对（STM32U575ZIT6）"
description: "STM32U0/U5 错误码速查表：PWM 无输出 / 占空比不对；适用 STM32U575ZIT6 与 STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U575ZIT6 / STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0"
sources:
  - "ST RM0456 STM32U575/585 Reference Manual Rev 5"
  - "ST RM0503 STM32U031 Reference Manual Rev 1 / Datasheet"
  - "ST STM32CubeU5 v1.7.0 HAL/LL Drivers Documentation"
  - "STM32U0/U5 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# STM32U0/U5 错误码速查表：PWM 无输出 / 占空比不对（STM32U575ZIT6）

> **适用型号/版本**：STM32U0/U5（代表型号：STM32U575ZIT6）｜ **SDK/工具链**：STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32U575ZIT6（STM32U0/U5）
- 芯片/内核：Cortex-M0+（U0）/ Cortex-M33（U5）160 MHz
- 存储/SDK 版本：32 KB–4 MB Flash，8–2.5 MB SRAM（按型号）；STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0
- 文档版本：ST RM0456 STM32U575/585 Reference Manual Rev 5
- 表型/平台组：错误码（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM 无输出 / 占空比不对**：可能原因：定时器时钟未使能/AF 映射错/高级定时器 MOE 未开/CCR>ARR/极性/引脚复用；排查与修复：使能 TIM 与 GPIO 时钟；核对 AFR 复用号；高级定时器 TIM1/TIM8 置 BDTR.MOE；ARR/PSC/CCR 计算；确认极性 CCER；用示波器测；边界/易误判：APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同。
2. **undefined reference to `HAL_GPIO_Init` / `HAL_...`** — 触发条件：HAL 模块源文件未加入/未定义 USE_HAL_DRIVER/库版本不匹配；处理步骤：加入对应 stm32xx_hal_gpio.c 等源文件或链接 HAL 静态库；在编译选项定义 USE_HAL_DRIVER；确认 CubeMX 生成的外设模块都被编译；注意：只启用 HAL 某个模块时 CubeMX 生成配置可能变化；Makefile/CMake 源文件列表同步；先保留原始日志/错误码再修改。
3. **独立看门狗 IWDG 反复复位**：原因 IWDG 启动后无法关闭/喂狗超时/时钟 LSI 频率偏差/低功耗模式仍计数；修复启动时配置合适预分频/重载值；在主循环/任务中定期喂狗；确认 LSI 频率范围；调试断点时看门狗仍运行需配置 DBGMCU 冻结；边界条件/易错：IWDG 启动后不可关闭；HAL_IWDG_Refresh 需在合理周期内调用；不要只在中断里喂狗掩盖卡死；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **Error: Flash Download failed - Target DLL has been cancelled / Cannot access target**：可能原因：调试器无法连接目标：SWD 线序/目标未供电/复位/BOOT0/低速/芯片被读保护；排查与修复：检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT；边界/易误判：STM32 复位后 SWD 引脚默认可调试；若固件把 PA13/PA14 配成 GPIO 或进入低功耗，需复位连接/BOOT0 拉高擦除。
5. **Keil/IDE 找不到器件或下载算法** — 触发条件：器件支持包未安装/型号选错/下载算法 Flash 大小不匹配；处理步骤：安装对应 STM32 系列 Device Family Pack；选对具体型号；检查调试设置/Flash Download 算法；更新 CubeIDE/CubeProgrammer；注意：克隆芯片/不同容量 Flash 需确认 ID 与算法；不要用通用算法冒险；先保留原始日志/错误码再修改。
6. **OpenOCD: init mode failed / target not halted**：原因目标未上电/复位/低功耗/调试引脚被复用/速度过高；修复检查供电与共地；`reset_config srst_only`/connect under reset；降低 adapter speed；释放 PA13/PA14；检查 BOOT0；边界条件/易错：固件进入 Stop/Standby 会关闭调试；用复位连接或 BOOT0 拉高；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **HAL_UART_Receive overrun / 串口乱码或丢失数据**：可能原因：波特率/时钟配置错/未清 ORE/中断优先级/接收未及时读取/电平不匹配；排查与修复：确认 HSE/PLL 与 UART 时钟源；重算 BRR；在错误回调中清 ORE（读 SR/DR）；使用 DMA+空闲中断；确认 TX/RX 交叉与 GND；3.3V TTL；边界/易误判：HAL_UART_Receive_IT 单字节/缓冲区长度管理易错；高速连续接收用 DMA+IDLE。
8. **st-flash: Unknown memory region / failed to write** — 触发条件：烧录地址/文件格式/芯片容量不匹配；处理步骤：确认 .bin 偏移与链接脚本；使用 .hex/.elf 带地址或 STM32_Programmer_CLI 自动地址；检查 Flash 大小；注意：`st-flash write app.bin 0x08000000` 需知道 Flash 起始地址；不同系列可能不同（MP1 从 0x0 启动）；先保留原始日志/错误码再修改。
9. **No ST-LINK detected / ST-LINK connection lost**：原因 USB 驱动/线材/ST-LINK 固件/目标板供电问题；修复换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD；边界条件/易错：部分克隆 ST-LINK 驱动兼容性差；Windows 需 ST-LINK USB 驱动；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **HardFault_Handler 死循环 / HardFault**：可能原因：非法内存访问/未对齐/栈溢出/未使能时钟/Flash latency 错/中断向量表位置错/函数指针非法；排查与修复：查 SCB->CFSR/HFSR/MMFAR/BFAR；检查栈大小与 MSP/PSP；确认向量表偏移（VTOR/SCB->VTOR）与链接脚本；Flash latency/时钟配置；用 GDB 回溯；边界/易误判：Cortex-M0/M0+ 无 FSR 详细信息较少；F7/H7 注意 D-Cache 与 MPU/内存区域属性。
11. **HSE not ready / RCC 时钟初始化超时** — 触发条件：外部晶振未起振：晶振/负载电容/焊接/引脚配置/HSE 旁路模式；处理步骤：用示波器看 OSC_IN/OUT；核对晶振频率与 CL、负载电容；尝试 HSE bypass（外部有源时钟）；检查 OSC 引脚被 GPIO 占用；调整超时/启动时间；注意：晶振负载电容不匹配/走线过长会不起振；用 HSI 可先验证程序，但 USB/CAN 精度不够；先保留原始日志/错误码再修改。
12. **Error: Could not verify ST device! Abort connection / RDP level**：原因读保护 RDP Level 1/2、调试器连接异常、芯片已启用安全保护；修复用 STM32CubeProgrammer 查看 RDP 等级；Level 1 可解除但会全片擦除；Level 2 基本不可逆（需换芯片）；确认供电与连接；边界条件/易错：不要在量产芯片上误设 RDP Level 2；解除 RDP1 会导致 Flash 清空，先备份可保留数据；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| PWM 无输出 / 占空比不对 | 定时器时钟未使能/AF 映射错/高级定时器 MOE 未开/CCR>ARR/极性/引脚复用 | 使能 TIM 与 GPIO 时钟；核对 AFR 复用号；高级定时器 TIM1/TIM8 置 BDTR.MOE；ARR/PSC/CCR 计算；确认极性 CCER；用示波器测 | APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同 |
| undefined reference to 'HAL_GPIO_Init' / 'HAL_...' | HAL 模块源文件未加入/未定义 USE_HAL_DRIVER/库版本不匹配 | 加入对应 stm32xx_hal_gpio.c 等源文件或链接 HAL 静态库；在编译选项定义 USE_HAL_DRIVER；确认 CubeMX 生成的外设模块都被编译 | 只启用 HAL 某个模块时 CubeMX 生成配置可能变化；Makefile/CMake 源文件列表同步 |
| 独立看门狗 IWDG 反复复位 | IWDG 启动后无法关闭/喂狗超时/时钟 LSI 频率偏差/低功耗模式仍计数 | 启动时配置合适预分频/重载值；在主循环/任务中定期喂狗；确认 LSI 频率范围；调试断点时看门狗仍运行需配置 DBGMCU 冻结 | IWDG 启动后不可关闭；HAL_IWDG_Refresh 需在合理周期内调用；不要只在中断里喂狗掩盖卡死 |
| Error: Flash Download failed - Target DLL has been cancelled / Cannot access target | 调试器无法连接目标：SWD 线序/目标未供电/复位/BOOT0/低速/芯片被读保护 | 检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT | STM32 复位后 SWD 引脚默认可调试；若固件把 PA13/PA14 配成 GPIO 或进入低功耗，需复位连接/BOOT0 拉高擦除 |
| Keil/IDE 找不到器件或下载算法 | 器件支持包未安装/型号选错/下载算法 Flash 大小不匹配 | 安装对应 STM32 系列 Device Family Pack；选对具体型号；检查调试设置/Flash Download 算法；更新 CubeIDE/CubeProgrammer | 克隆芯片/不同容量 Flash 需确认 ID 与算法；不要用通用算法冒险 |
| OpenOCD: init mode failed / target not halted | 目标未上电/复位/低功耗/调试引脚被复用/速度过高 | 检查供电与共地；'reset_config srst_only'/connect under reset；降低 adapter speed；释放 PA13/PA14；检查 BOOT0 | 固件进入 Stop/Standby 会关闭调试；用复位连接或 BOOT0 拉高 |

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

把本表与相邻的引脚映射/外设/错误码表配合使用：STM32U0/U5 的「PWM 无输出 / 占空比不对」往往牵涉时钟、复用与电平三处约束，STM32U575ZIT6 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易误判：APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同。
- 边界条件：加入对应 stm32xx_hal_gpio.c 等源文件或链接 HAL 静态库；在编译选项定义 USE_HAL_DRIVER；确认 CubeMX 生成的外设模块都被编译。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32U0/U5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「PWM 无输出 / 占空比不对」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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

**上一篇**：[STM32U0/U5 错误码速查表：Error: Could not verify ST dev](./r01-stm32-u0-u5-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 错误码速查表：Error: Flash Download failed](./r01-stm32-u0-u5-error-004.md)
