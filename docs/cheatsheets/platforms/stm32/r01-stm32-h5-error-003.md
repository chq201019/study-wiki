---
title: "STM32H5 错误码速查表：region 'FLASH' overflowed by N byt…（STM32H573IIK3）"
description: "STM32H5 错误码速查表：region 'FLASH' overflowed by N byt…；适用 STM32H573IIK3 与 STM32CubeH5 v1.3.0 / HAL v1.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / STM32H573IIK3 / STM32CubeH5 v1.3.0 / HAL v1.3.x"
sources:
  - "ST RM0481 STM32H563/573 Reference Manual Rev 1"
  - "ST DS14258 STM32H503xx Datasheet Rev 2, Pin Definitions"
  - "ST STM32CubeH5 v1.3.0 HAL/LL Drivers Documentation"
  - "STM32H5 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# STM32H5 错误码速查表：region 'FLASH' overflowed by N byt…（STM32H573IIK3）

> **适用型号/版本**：STM32H5（代表型号：STM32H573IIK3）｜ **SDK/工具链**：STM32CubeH5 v1.3.0 / HAL v1.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H573IIK3（STM32H5）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone）
- 存储/SDK 版本：128 KB–2 MB Flash，32–640 KB SRAM；STM32CubeH5 v1.3.0 / HAL v1.3.x
- 文档版本：ST RM0481 STM32H563/573 Reference Manual Rev 1
- 表型/平台组：错误码（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **region 'FLASH' overflowed by N bytes / No space in execution regions**：可能原因：代码/常量/库超出 Flash 容量或链接脚本区域设置错；排查与修复：查看 .map/.size；裁剪日志/浮点 printf/优化 -Os；启用 LTO/删除未用 HAL 模块；确认链接脚本 Flash 大小与型号一致（如 F103C8 标称 64KB，具体容量以型号数据手册为准）；边界/易误判：某些型号 Flash 实际大于标称但不可依赖；不要随意改链接脚本超出物理容量。
2. **st-flash: Unknown memory region / failed to write** — 触发条件：烧录地址/文件格式/芯片容量不匹配；处理步骤：确认 .bin 偏移与链接脚本；使用 .hex/.elf 带地址或 STM32_Programmer_CLI 自动地址；检查 Flash 大小；注意：`st-flash write app.bin 0x08000000` 需知道 Flash 起始地址；不同系列可能不同（MP1 从 0x0 启动）；先保留原始日志/错误码再修改。
3. **HAL_UART_Receive overrun / 串口乱码或丢失数据**：原因波特率/时钟配置错/未清 ORE/中断优先级/接收未及时读取/电平不匹配；修复确认 HSE/PLL 与 UART 时钟源；重算 BRR；在错误回调中清 ORE（读 SR/DR）；使用 DMA+空闲中断；确认 TX/RX 交叉与 GND；3.3V TTL；边界条件/易错：HAL_UART_Receive_IT 单字节/缓冲区长度管理易错；高速连续接收用 DMA+IDLE；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **CAN 无法收发 / bus-off**：可能原因：CAN 收发器接线/终端电阻/波特率/时钟/CAN_TX/RX 复用/过滤器配置；排查与修复：确认 CANH/CANL 双绞线、两端 120Ω、共地；核对波特率与 APB 时钟分频；检查 TX/RX 引脚 AF；配置过滤器/邮箱；监听模式测试；看错误状态寄存器；边界/易误判：CAN 与 USB 在 F1 上共用中断/内存；FDCAN 配置方式不同。
5. **USB 设备无法枚举 / Unknown device** — 触发条件：D+/D- 接反/无 1.5k 上拉/VBUS 检测/时钟精度/驱动/描述符错误；处理步骤：检查 USB DP/DM 走线与 90Ω 差分；确认 48MHz USB 时钟源精度（HSE/PLL）；VBUS 检测/上拉；用 USB 分析仪/抓包；核对描述符与 PID/VID；注意：部分 STM32 系列 USB 时钟只能来自 PLL/PLLSAI；F1 USB 与 CAN 共用 SRAM/中断；先保留原始日志/错误码再修改。
6. **Flash 编程失败 / HAL_FLASH_Program 返回错误**：原因 Flash 未解锁/未擦除/地址非对齐/写保护/中断取指干扰/供电不稳；修复调用 HAL_FLASH_Unlock；按页/扇区擦除并检查错误标志；确保写入地址对齐与范围；清除错误标志；写期间关闭中断/关键代码放 RAM；边界条件/易错：不同系列页/扇区大小不同；擦除时间较长注意看门狗；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **undefined reference to `HAL_GPIO_Init` / `HAL_...`**：可能原因：HAL 模块源文件未加入/未定义 USE_HAL_DRIVER/库版本不匹配；排查与修复：加入对应 stm32xx_hal_gpio.c 等源文件或链接 HAL 静态库；在编译选项定义 USE_HAL_DRIVER；确认 CubeMX 生成的外设模块都被编译；边界/易误判：只启用 HAL 某个模块时 CubeMX 生成配置可能变化；Makefile/CMake 源文件列表同步。
8. **HAL_I2C_Master_Transmit returns HAL_BUSY / HAL_ERROR / HAL_TIMEOUT** — 触发条件：I2C 从机无应答/地址错/上拉缺失/引脚复用错/外设时钟未开/总线挂死；处理步骤：检查 I2C 引脚 AF 配置与 GPIO 时钟、I2C 时钟使能；确认 4.7kΩ 上拉到 3.3V；用地址扫描；降低速率；恢复总线（GPIO 模拟 9 时钟后重新初始化）；检查勘误；注意：STM32F1/F4 旧 I2C 外设有已知 busy/勘误，可用软件 I2C/新系列或按 ES 应用笔记规避；先保留原始日志/错误码再修改。
9. **OpenOCD: init mode failed / target not halted**：原因目标未上电/复位/低功耗/调试引脚被复用/速度过高；修复检查供电与共地；`reset_config srst_only`/connect under reset；降低 adapter speed；释放 PA13/PA14；检查 BOOT0；边界条件/易错：固件进入 Stop/Standby 会关闭调试；用复位连接或 BOOT0 拉高；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **ADC 读数跳动/始终为 0 或满量程**：可能原因：ADC 引脚未配模拟模式/通道号错/参考电压/采样时间/时钟超限/校准未做/VREF+ 悬空；排查与修复：配置 GPIO 为模拟模式（MODER=11）；核对通道与引脚；ADCCLK 不超 datasheet 上限；足够采样时间；执行校准；VREF+/VDDA 加去耦与正确电压；边界/易误判：高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序。
11. **HSE not ready / RCC 时钟初始化超时** — 触发条件：外部晶振未起振：晶振/负载电容/焊接/引脚配置/HSE 旁路模式；处理步骤：用示波器看 OSC_IN/OUT；核对晶振频率与 CL、负载电容；尝试 HSE bypass（外部有源时钟）；检查 OSC 引脚被 GPIO 占用；调整超时/启动时间；注意：晶振负载电容不匹配/走线过长会不起振；用 HSI 可先验证程序，但 USB/CAN 精度不够；先保留原始日志/错误码再修改。
12. **STM32 HAL_Delay 卡死 / SysTick 不工作**：原因 SysTick 中断优先级/中断未使能/HAL_InitTick 未调用/时钟配置错/在中断里调用 HAL_Delay；修复确保 HAL_Init 与 SystemClock_Config 调用顺序；检查 SysTick_Handler 与优先级；中断中不要用阻塞 HAL_Delay；核对 HSE/HSI 与 tick 频率；边界条件/易错：FreeRTOS 接管 SysTick 后 HAL_Delay 行为不同；需使用 osDelay/vTaskDelay；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| region 'FLASH' overflowed by N bytes / No space in execution regions | 代码/常量/库超出 Flash 容量或链接脚本区域设置错 | 查看 .map/.size；裁剪日志/浮点 printf/优化 -Os；启用 LTO/删除未用 HAL 模块；确认链接脚本 Flash 大小与型号一致（如 F103C8 标称 64KB，具体容量以型号数据手册为准） | 某些型号 Flash 实际大于标称但不可依赖；不要随意改链接脚本超出物理容量 |
| st-flash: Unknown memory region / failed to write | 烧录地址/文件格式/芯片容量不匹配 | 确认 .bin 偏移与链接脚本；使用 .hex/.elf 带地址或 STM32_Programmer_CLI 自动地址；检查 Flash 大小 | 'st-flash write app.bin 0x08000000' 需知道 Flash 起始地址；不同系列可能不同（MP1 从 0x0 启动） |
| HAL_UART_Receive overrun / 串口乱码或丢失数据 | 波特率/时钟配置错/未清 ORE/中断优先级/接收未及时读取/电平不匹配 | 确认 HSE/PLL 与 UART 时钟源；重算 BRR；在错误回调中清 ORE（读 SR/DR）；使用 DMA+空闲中断；确认 TX/RX 交叉与 GND；3.3V TTL | HAL_UART_Receive_IT 单字节/缓冲区长度管理易错；高速连续接收用 DMA+IDLE |
| CAN 无法收发 / bus-off | CAN 收发器接线/终端电阻/波特率/时钟/CAN_TX/RX 复用/过滤器配置 | 确认 CANH/CANL 双绞线、两端 120Ω、共地；核对波特率与 APB 时钟分频；检查 TX/RX 引脚 AF；配置过滤器/邮箱；监听模式测试；看错误状态寄存器 | CAN 与 USB 在 F1 上共用中断/内存；FDCAN 配置方式不同 |
| USB 设备无法枚举 / Unknown device | D+/D- 接反/无 1.5k 上拉/VBUS 检测/时钟精度/驱动/描述符错误 | 检查 USB DP/DM 走线与 90Ω 差分；确认 48MHz USB 时钟源精度（HSE/PLL）；VBUS 检测/上拉；用 USB 分析仪/抓包；核对描述符与 PID/VID | 部分 STM32 系列 USB 时钟只能来自 PLL/PLLSAI；F1 USB 与 CAN 共用 SRAM/中断 |
| Flash 编程失败 / HAL_FLASH_Program 返回错误 | Flash 未解锁/未擦除/地址非对齐/写保护/中断取指干扰/供电不稳 | 调用 HAL_FLASH_Unlock；按页/扇区擦除并检查错误标志；确保写入地址对齐与范围；清除错误标志；写期间关闭中断/关键代码放 RAM | 不同系列页/扇区大小不同；擦除时间较长注意看门狗 |

## 命令 / 代码片段

```c
/* STM32H5 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：region 'FLASH' overflowed by N byt…；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本表用于 STM32H5 的「region 'FLASH' overflowed by N byt…」核对：先确认供电/共地与 STM32H573IIK3 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易误判：某些型号 Flash 实际大于标称但不可依赖；不要随意改链接脚本超出物理容量。
- 边界条件：确认 .bin 偏移与链接脚本；使用 .hex/.elf 带地址或 STM32_Programmer_CLI 自动地址；检查 Flash 大小。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32H5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「region 'FLASH' overflowed by N byt…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「region 'FLASH' overflowed by N byt…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0481 STM32H563/573 Reference Manual Rev 1
- ST DS14258 STM32H503xx Datasheet Rev 2, Pin Definitions
- ST STM32CubeH5 v1.3.0 HAL/LL Drivers Documentation
- STM32H5 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-stm32-h5-error-002](./r01-stm32-h5-error-002.md)

---

**上一篇**：[STM32H5 错误码速查表：CAN 无法收发 / bus-off（STM32H563ZIT6](./r01-stm32-h5-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H5 错误码速查表：USB 设备无法枚举 / Unknown device（Nucle](./r01-stm32-h5-error-004.md)
