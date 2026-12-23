---
title: "STM32G0 错误码速查表：HAL_UART_Receive overrun / 串口乱码或…（Nucleo-G071RB）"
description: "STM32G0 错误码速查表：HAL_UART_Receive overrun / 串口乱码或…；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.1 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / Nucleo-G071RB / STM32CubeG0 v1.6.1 / HAL v1.6.x"
sources:
  - "ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6"
  - "ST DS12288 STM32G030x6/x8 Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeG0 v1.6.1 HAL/LL Drivers Documentation"
  - "STM32G0 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# STM32G0 错误码速查表：HAL_UART_Receive overrun / 串口乱码或…（Nucleo-G071RB）

> **适用型号/版本**：STM32G0（代表型号：Nucleo-G071RB）｜ **SDK/工具链**：STM32CubeG0 v1.6.1 / HAL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-G071RB（STM32G0）
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储/SDK 版本：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.1 / HAL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6
- 表型/平台组：错误码（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **HAL_UART_Receive overrun / 串口乱码或丢失数据**：可能原因：波特率/时钟配置错/未清 ORE/中断优先级/接收未及时读取/电平不匹配；排查与修复：确认 HSE/PLL 与 UART 时钟源；重算 BRR；在错误回调中清 ORE（读 SR/DR）；使用 DMA+空闲中断；确认 TX/RX 交叉与 GND；3.3V TTL；边界/易误判：HAL_UART_Receive_IT 单字节/缓冲区长度管理易错；高速连续接收用 DMA+IDLE。
2. **No ST-LINK detected / ST-LINK connection lost** — 触发条件：USB 驱动/线材/ST-LINK 固件/目标板供电问题；处理步骤：换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD；注意：部分克隆 ST-LINK 驱动兼容性差；Windows 需 ST-LINK USB 驱动；先保留原始日志/错误码再修改。
3. **PWM 无输出 / 占空比不对**：原因定时器时钟未使能/AF 映射错/高级定时器 MOE 未开/CCR>ARR/极性/引脚复用；修复使能 TIM 与 GPIO 时钟；核对 AFR 复用号；高级定时器 TIM1/TIM8 置 BDTR.MOE；ARR/PSC/CCR 计算；确认极性 CCER；用示波器测；边界条件/易错：APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **Error: Flash Download failed - Target DLL has been cancelled / Cannot access target**：可能原因：调试器无法连接目标：SWD 线序/目标未供电/复位/BOOT0/低速/芯片被读保护；排查与修复：检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT；边界/易误判：STM32 复位后 SWD 引脚默认可调试；若固件把 PA13/PA14 配成 GPIO 或进入低功耗，需复位连接/BOOT0 拉高擦除。
5. **Keil/IDE 找不到器件或下载算法** — 触发条件：器件支持包未安装/型号选错/下载算法 Flash 大小不匹配；处理步骤：安装对应 STM32 系列 Device Family Pack；选对具体型号；检查调试设置/Flash Download 算法；更新 CubeIDE/CubeProgrammer；注意：克隆芯片/不同容量 Flash 需确认 ID 与算法；不要用通用算法冒险；先保留原始日志/错误码再修改。
6. **HAL_I2C_Master_Transmit returns HAL_BUSY / HAL_ERROR / HAL_TIMEOUT**：原因 I2C 从机无应答/地址错/上拉缺失/引脚复用错/外设时钟未开/总线挂死；修复检查 I2C 引脚 AF 配置与 GPIO 时钟、I2C 时钟使能；确认 4.7kΩ 上拉到 3.3V；用地址扫描；降低速率；恢复总线（GPIO 模拟 9 时钟后重新初始化）；检查勘误；边界条件/易错：STM32F1/F4 旧 I2C 外设有已知 busy/勘误，可用软件 I2C/新系列或按 ES 应用笔记规避；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **USB 设备无法枚举 / Unknown device**：可能原因：D+/D- 接反/无 1.5k 上拉/VBUS 检测/时钟精度/驱动/描述符错误；排查与修复：检查 USB DP/DM 走线与 90Ω 差分；确认 48MHz USB 时钟源精度（HSE/PLL）；VBUS 检测/上拉；用 USB 分析仪/抓包；核对描述符与 PID/VID；边界/易误判：部分 STM32 系列 USB 时钟只能来自 PLL/PLLSAI；F1 USB 与 CAN 共用 SRAM/中断。
8. **ADC 读数跳动/始终为 0 或满量程** — 触发条件：ADC 引脚未配模拟模式/通道号错/参考电压/采样时间/时钟超限/校准未做/VREF+ 悬空；处理步骤：配置 GPIO 为模拟模式（MODER=11）；核对通道与引脚；ADCCLK 不超 datasheet 上限；足够采样时间；执行校准；VREF+/VDDA 加去耦与正确电压；注意：高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序；先保留原始日志/错误码再修改。
9. **独立看门狗 IWDG 反复复位**：原因 IWDG 启动后无法关闭/喂狗超时/时钟 LSI 频率偏差/低功耗模式仍计数；修复启动时配置合适预分频/重载值；在主循环/任务中定期喂狗；确认 LSI 频率范围；调试断点时看门狗仍运行需配置 DBGMCU 冻结；边界条件/易错：IWDG 启动后不可关闭；HAL_IWDG_Refresh 需在合理周期内调用；不要只在中断里喂狗掩盖卡死；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **CAN 无法收发 / bus-off**：可能原因：CAN 收发器接线/终端电阻/波特率/时钟/CAN_TX/RX 复用/过滤器配置；排查与修复：确认 CANH/CANL 双绞线、两端 120Ω、共地；核对波特率与 APB 时钟分频；检查 TX/RX 引脚 AF；配置过滤器/邮箱；监听模式测试；看错误状态寄存器；边界/易误判：CAN 与 USB 在 F1 上共用中断/内存；FDCAN 配置方式不同。
11. **Error[Pe020]: identifier ... is undefined** — 触发条件：Keil 头文件/器件宏/源文件未加入工程/C 标准配置；处理步骤：在工程选项中定义器件宏（如 STM32F103xB 按系列/HAL 需要）；检查 Include Paths；添加缺失 .c 文件；确认头文件匹配系列；注意：HAL 工程必须定义对应 STM32xxx 宏与 USE_HAL_DRIVER；不同系列宏不同；先保留原始日志/错误码再修改。
12. **Error: Could not verify ST device! Abort connection / RDP level**：原因读保护 RDP Level 1/2、调试器连接异常、芯片已启用安全保护；修复用 STM32CubeProgrammer 查看 RDP 等级；Level 1 可解除但会全片擦除；Level 2 基本不可逆（需换芯片）；确认供电与连接；边界条件/易错：不要在量产芯片上误设 RDP Level 2；解除 RDP1 会导致 Flash 清空，先备份可保留数据；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| HAL_UART_Receive overrun / 串口乱码或丢失数据 | 波特率/时钟配置错/未清 ORE/中断优先级/接收未及时读取/电平不匹配 | 确认 HSE/PLL 与 UART 时钟源；重算 BRR；在错误回调中清 ORE（读 SR/DR）；使用 DMA+空闲中断；确认 TX/RX 交叉与 GND；3.3V TTL | HAL_UART_Receive_IT 单字节/缓冲区长度管理易错；高速连续接收用 DMA+IDLE |
| No ST-LINK detected / ST-LINK connection lost | USB 驱动/线材/ST-LINK 固件/目标板供电问题 | 换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD | 部分克隆 ST-LINK 驱动兼容性差；Windows 需 ST-LINK USB 驱动 |
| PWM 无输出 / 占空比不对 | 定时器时钟未使能/AF 映射错/高级定时器 MOE 未开/CCR>ARR/极性/引脚复用 | 使能 TIM 与 GPIO 时钟；核对 AFR 复用号；高级定时器 TIM1/TIM8 置 BDTR.MOE；ARR/PSC/CCR 计算；确认极性 CCER；用示波器测 | APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同 |
| Error: Flash Download failed - Target DLL has been cancelled / Cannot access target | 调试器无法连接目标：SWD 线序/目标未供电/复位/BOOT0/低速/芯片被读保护 | 检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT | STM32 复位后 SWD 引脚默认可调试；若固件把 PA13/PA14 配成 GPIO 或进入低功耗，需复位连接/BOOT0 拉高擦除 |
| Keil/IDE 找不到器件或下载算法 | 器件支持包未安装/型号选错/下载算法 Flash 大小不匹配 | 安装对应 STM32 系列 Device Family Pack；选对具体型号；检查调试设置/Flash Download 算法；更新 CubeIDE/CubeProgrammer | 克隆芯片/不同容量 Flash 需确认 ID 与算法；不要用通用算法冒险 |
| HAL_I2C_Master_Transmit returns HAL_BUSY / HAL_ERROR / HAL_TIMEOUT | I2C 从机无应答/地址错/上拉缺失/引脚复用错/外设时钟未开/总线挂死 | 检查 I2C 引脚 AF 配置与 GPIO 时钟、I2C 时钟使能；确认 4.7kΩ 上拉到 3.3V；用地址扫描；降低速率；恢复总线（GPIO 模拟 9 时钟后重新初始化）；检查勘误 | STM32F1/F4 旧 I2C 外设有已知 busy/勘误，可用软件 I2C/新系列或按 ES 应用笔记规避 |

## 命令 / 代码片段

```c
/* STM32G0 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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

本页聚焦 STM32G0 的「HAL_UART_Receive overrun / 串口乱码或…」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Nucleo-G071RB 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易误判：HAL_UART_Receive_IT 单字节/缓冲区长度管理易错；高速连续接收用 DMA+IDLE。
- 边界条件：换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32G0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「HAL_UART_Receive overrun / 串口乱码或…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「HAL_UART_Receive overrun / 串口乱码或…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6
- ST DS12288 STM32G030x6/x8 Datasheet Rev 5, Pin Definitions
- ST STM32CubeG0 v1.6.1 HAL/LL Drivers Documentation
- STM32G0 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-stm32-g0-error-002](./r01-stm32-g0-error-002.md)

---

**上一篇**：[STM32G0 错误码速查表：USB 设备无法枚举 / Unknown device（STM32](./r01-stm32-g0-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G0 错误码速查表：Flash 编程失败 / HAL_FLASH_Program 返回](./r01-stm32-g0-error-005.md)
