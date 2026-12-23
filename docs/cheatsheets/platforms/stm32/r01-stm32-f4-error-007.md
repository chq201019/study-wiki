---
title: "STM32F4 错误码速查表：st-flash: Unknown memory region / …（STM32F411CEU6 (BlackPill)）"
description: "STM32F4 错误码速查表：st-flash: Unknown memory region / …；适用 STM32F411CEU6 (BlackPill) 与 STM32CubeF4 v1.28.0 / HAL v1.28.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F411CEU6 (BlackPill) / STM32CubeF4 v1.28.0 / HAL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19"
  - "ST DS8626 STM32F405xx/407xx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeF4 v1.28.0 HAL/LL Drivers Documentation"
  - "STM32F4 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# STM32F4 错误码速查表：st-flash: Unknown memory region / …（STM32F411CEU6 (BlackPill)）

> **适用型号/版本**：STM32F4（代表型号：STM32F411CEU6 (BlackPill)）｜ **SDK/工具链**：STM32CubeF4 v1.28.0 / HAL v1.28.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F411CEU6 (BlackPill)（STM32F4）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储/SDK 版本：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.0 / HAL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19
- 表型/平台组：错误码（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **st-flash: Unknown memory region / failed to write**：可能原因：烧录地址/文件格式/芯片容量不匹配；排查与修复：确认 .bin 偏移与链接脚本；使用 .hex/.elf 带地址或 STM32_Programmer_CLI 自动地址；检查 Flash 大小；边界/易误判：`st-flash write app.bin 0x08000000` 需知道 Flash 起始地址；不同系列可能不同（MP1 从 0x0 启动）。
2. **No ST-LINK detected / ST-LINK connection lost** — 触发条件：USB 驱动/线材/ST-LINK 固件/目标板供电问题；处理步骤：换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD；注意：部分克隆 ST-LINK 驱动兼容性差；Windows 需 ST-LINK USB 驱动；先保留原始日志/错误码再修改。
3. **PWM 无输出 / 占空比不对**：原因定时器时钟未使能/AF 映射错/高级定时器 MOE 未开/CCR>ARR/极性/引脚复用；修复使能 TIM 与 GPIO 时钟；核对 AFR 复用号；高级定时器 TIM1/TIM8 置 BDTR.MOE；ARR/PSC/CCR 计算；确认极性 CCER；用示波器测；边界条件/易错：APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **HAL_UART_Receive overrun / 串口乱码或丢失数据**：可能原因：波特率/时钟配置错/未清 ORE/中断优先级/接收未及时读取/电平不匹配；排查与修复：确认 HSE/PLL 与 UART 时钟源；重算 BRR；在错误回调中清 ORE（读 SR/DR）；使用 DMA+空闲中断；确认 TX/RX 交叉与 GND；3.3V TTL；边界/易误判：HAL_UART_Receive_IT 单字节/缓冲区长度管理易错；高速连续接收用 DMA+IDLE。
5. **Keil/IDE 找不到器件或下载算法** — 触发条件：器件支持包未安装/型号选错/下载算法 Flash 大小不匹配；处理步骤：安装对应 STM32 系列 Device Family Pack；选对具体型号；检查调试设置/Flash Download 算法；更新 CubeIDE/CubeProgrammer；注意：克隆芯片/不同容量 Flash 需确认 ID 与算法；不要用通用算法冒险；先保留原始日志/错误码再修改。
6. **LINK: multiple definition of `...`**：原因重复定义函数/全局变量/头文件里定义变量/多个 .c 都包含实现；修复头文件用 `extern` 声明、在单个 .c 定义；加 include guard；检查工程重复加入源文件/库；使用 static 限定文件内函数；边界条件/易错：不同库都提供同名弱/强符号冲突；检查启动文件与库版本；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **Flash 编程失败 / HAL_FLASH_Program 返回错误**：可能原因：Flash 未解锁/未擦除/地址非对齐/写保护/中断取指干扰/供电不稳；排查与修复：调用 HAL_FLASH_Unlock；按页/扇区擦除并检查错误标志；确保写入地址对齐与范围；清除错误标志；写期间关闭中断/关键代码放 RAM；边界/易误判：不同系列页/扇区大小不同；擦除时间较长注意看门狗。
8. **Error: Could not verify ST device! Abort connection / RDP level** — 触发条件：读保护 RDP Level 1/2、调试器连接异常、芯片已启用安全保护；处理步骤：用 STM32CubeProgrammer 查看 RDP 等级；Level 1 可解除但会全片擦除；Level 2 基本不可逆（需换芯片）；确认供电与连接；注意：不要在量产芯片上误设 RDP Level 2；解除 RDP1 会导致 Flash 清空，先备份可保留数据；先保留原始日志/错误码再修改。
9. **ADC 读数跳动/始终为 0 或满量程**：原因 ADC 引脚未配模拟模式/通道号错/参考电压/采样时间/时钟超限/校准未做/VREF+ 悬空；修复配置 GPIO 为模拟模式（MODER=11）；核对通道与引脚；ADCCLK 不超 datasheet 上限；足够采样时间；执行校准；VREF+/VDDA 加去耦与正确电压；边界条件/易错：高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **独立看门狗 IWDG 反复复位**：可能原因：IWDG 启动后无法关闭/喂狗超时/时钟 LSI 频率偏差/低功耗模式仍计数；排查与修复：启动时配置合适预分频/重载值；在主循环/任务中定期喂狗；确认 LSI 频率范围；调试断点时看门狗仍运行需配置 DBGMCU 冻结；边界/易误判：IWDG 启动后不可关闭；HAL_IWDG_Refresh 需在合理周期内调用；不要只在中断里喂狗掩盖卡死。
11. **HSE not ready / RCC 时钟初始化超时** — 触发条件：外部晶振未起振：晶振/负载电容/焊接/引脚配置/HSE 旁路模式；处理步骤：用示波器看 OSC_IN/OUT；核对晶振频率与 CL、负载电容；尝试 HSE bypass（外部有源时钟）；检查 OSC 引脚被 GPIO 占用；调整超时/启动时间；注意：晶振负载电容不匹配/走线过长会不起振；用 HSI 可先验证程序，但 USB/CAN 精度不够；先保留原始日志/错误码再修改。
12. **HAL_I2C_Master_Transmit returns HAL_BUSY / HAL_ERROR / HAL_TIMEOUT**：原因 I2C 从机无应答/地址错/上拉缺失/引脚复用错/外设时钟未开/总线挂死；修复检查 I2C 引脚 AF 配置与 GPIO 时钟、I2C 时钟使能；确认 4.7kΩ 上拉到 3.3V；用地址扫描；降低速率；恢复总线（GPIO 模拟 9 时钟后重新初始化）；检查勘误；边界条件/易错：STM32F1/F4 旧 I2C 外设有已知 busy/勘误，可用软件 I2C/新系列或按 ES 应用笔记规避；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| st-flash: Unknown memory region / failed to write | 烧录地址/文件格式/芯片容量不匹配 | 确认 .bin 偏移与链接脚本；使用 .hex/.elf 带地址或 STM32_Programmer_CLI 自动地址；检查 Flash 大小 | 'st-flash write app.bin 0x08000000' 需知道 Flash 起始地址；不同系列可能不同（MP1 从 0x0 启动） |
| No ST-LINK detected / ST-LINK connection lost | USB 驱动/线材/ST-LINK 固件/目标板供电问题 | 换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD | 部分克隆 ST-LINK 驱动兼容性差；Windows 需 ST-LINK USB 驱动 |
| PWM 无输出 / 占空比不对 | 定时器时钟未使能/AF 映射错/高级定时器 MOE 未开/CCR>ARR/极性/引脚复用 | 使能 TIM 与 GPIO 时钟；核对 AFR 复用号；高级定时器 TIM1/TIM8 置 BDTR.MOE；ARR/PSC/CCR 计算；确认极性 CCER；用示波器测 | APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同 |
| HAL_UART_Receive overrun / 串口乱码或丢失数据 | 波特率/时钟配置错/未清 ORE/中断优先级/接收未及时读取/电平不匹配 | 确认 HSE/PLL 与 UART 时钟源；重算 BRR；在错误回调中清 ORE（读 SR/DR）；使用 DMA+空闲中断；确认 TX/RX 交叉与 GND；3.3V TTL | HAL_UART_Receive_IT 单字节/缓冲区长度管理易错；高速连续接收用 DMA+IDLE |
| Keil/IDE 找不到器件或下载算法 | 器件支持包未安装/型号选错/下载算法 Flash 大小不匹配 | 安装对应 STM32 系列 Device Family Pack；选对具体型号；检查调试设置/Flash Download 算法；更新 CubeIDE/CubeProgrammer | 克隆芯片/不同容量 Flash 需确认 ID 与算法；不要用通用算法冒险 |
| LINK: multiple definition of '...' | 重复定义函数/全局变量/头文件里定义变量/多个 .c 都包含实现 | 头文件用 'extern' 声明、在单个 .c 定义；加 include guard；检查工程重复加入源文件/库；使用 static 限定文件内函数 | 不同库都提供同名弱/强符号冲突；检查启动文件与库版本 |

## 命令 / 代码片段

```c
/* STM32F4 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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

把本表当作 STM32F4 的「st-flash: Unknown memory region / …」检查单：硬件上先查 STM32F411CEU6 (BlackPill) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易误判：`st-flash write app.bin 0x08000000` 需知道 Flash 起始地址；不同系列可能不同（MP1 从 0x0 启动）。
- 边界条件：换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「st-flash: Unknown memory region / …」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「st-flash: Unknown memory region / …」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19
- ST DS8626 STM32F405xx/407xx Datasheet Rev 9, Pin Definitions
- ST STM32CubeF4 v1.28.0 HAL/LL Drivers Documentation
- STM32F4 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-stm32-f4-error-004](./r01-stm32-f4-error-004.md)

---

**上一篇**：[STM32F4 错误码速查表：Keil/IDE 找不到器件或下载算法（STM32F407VGT6](./r01-stm32-f4-error-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 外设/寄存器速查表：比较器 / 运放 / CORDIC / FMAC（STM32](./r01-stm32-f4-periph-001.md)
