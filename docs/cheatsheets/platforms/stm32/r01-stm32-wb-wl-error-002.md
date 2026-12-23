---
title: "STM32WB/WL 错误码速查表：Error[Pe020]: identifier ... is un…（STM32WB5MMG）"
description: "STM32WB/WL 错误码速查表：Error[Pe020]: identifier ... is un…；适用 STM32WB5MMG 与 STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB5MMG / STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0"
sources:
  - "ST RM0434 STM32WB55xx Reference Manual Rev 9"
  - "ST RM0461 STM32WL55xx Reference Manual Rev 6"
  - "ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL"
  - "STM32WB/WL 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# STM32WB/WL 错误码速查表：Error[Pe020]: identifier ... is un…（STM32WB5MMG）

> **适用型号/版本**：STM32WB/WL（代表型号：STM32WB5MMG）｜ **SDK/工具链**：STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WB5MMG（STM32WB/WL）
- 芯片/内核：Cortex-M4F（应用）+ Cortex-M0+/M0（无线协议核）
- 存储/SDK 版本：256 KB–1 MB Flash，64–256 KB SRAM（双核共享）；STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0
- 文档版本：ST RM0434 STM32WB55xx Reference Manual Rev 9
- 表型/平台组：错误码（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Error[Pe020]: identifier ... is undefined**：可能原因：Keil 头文件/器件宏/源文件未加入工程/C 标准配置；排查与修复：在工程选项中定义器件宏（如 STM32F103xB 按系列/HAL 需要）；检查 Include Paths；添加缺失 .c 文件；确认头文件匹配系列；边界/易误判：HAL 工程必须定义对应 STM32xxx 宏与 USE_HAL_DRIVER；不同系列宏不同。
2. **OpenOCD: init mode failed / target not halted** — 触发条件：目标未上电/复位/低功耗/调试引脚被复用/速度过高；处理步骤：检查供电与共地；`reset_config srst_only`/connect under reset；降低 adapter speed；释放 PA13/PA14；检查 BOOT0；注意：固件进入 Stop/Standby 会关闭调试；用复位连接或 BOOT0 拉高；先保留原始日志/错误码再修改。
3. **Keil/IDE 找不到器件或下载算法**：原因器件支持包未安装/型号选错/下载算法 Flash 大小不匹配；修复安装对应 STM32 系列 Device Family Pack；选对具体型号；检查调试设置/Flash Download 算法；更新 CubeIDE/CubeProgrammer；边界条件/易错：克隆芯片/不同容量 Flash 需确认 ID 与算法；不要用通用算法冒险；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **region 'FLASH' overflowed by N bytes / No space in execution regions**：可能原因：代码/常量/库超出 Flash 容量或链接脚本区域设置错；排查与修复：查看 .map/.size；裁剪日志/浮点 printf/优化 -Os；启用 LTO/删除未用 HAL 模块；确认链接脚本 Flash 大小与型号一致（如 F103C8 标称 64KB，具体容量以型号数据手册为准）；边界/易误判：某些型号 Flash 实际大于标称但不可依赖；不要随意改链接脚本超出物理容量。
5. **PWM 无输出 / 占空比不对** — 触发条件：定时器时钟未使能/AF 映射错/高级定时器 MOE 未开/CCR>ARR/极性/引脚复用；处理步骤：使能 TIM 与 GPIO 时钟；核对 AFR 复用号；高级定时器 TIM1/TIM8 置 BDTR.MOE；ARR/PSC/CCR 计算；确认极性 CCER；用示波器测；注意：APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同；先保留原始日志/错误码再修改。
6. **CAN 无法收发 / bus-off**：原因 CAN 收发器接线/终端电阻/波特率/时钟/CAN_TX/RX 复用/过滤器配置；修复确认 CANH/CANL 双绞线、两端 120Ω、共地；核对波特率与 APB 时钟分频；检查 TX/RX 引脚 AF；配置过滤器/邮箱；监听模式测试；看错误状态寄存器；边界条件/易错：CAN 与 USB 在 F1 上共用中断/内存；FDCAN 配置方式不同；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **undefined reference to `HAL_GPIO_Init` / `HAL_...`**：可能原因：HAL 模块源文件未加入/未定义 USE_HAL_DRIVER/库版本不匹配；排查与修复：加入对应 stm32xx_hal_gpio.c 等源文件或链接 HAL 静态库；在编译选项定义 USE_HAL_DRIVER；确认 CubeMX 生成的外设模块都被编译；边界/易误判：只启用 HAL 某个模块时 CubeMX 生成配置可能变化；Makefile/CMake 源文件列表同步。
8. **独立看门狗 IWDG 反复复位** — 触发条件：IWDG 启动后无法关闭/喂狗超时/时钟 LSI 频率偏差/低功耗模式仍计数；处理步骤：启动时配置合适预分频/重载值；在主循环/任务中定期喂狗；确认 LSI 频率范围；调试断点时看门狗仍运行需配置 DBGMCU 冻结；注意：IWDG 启动后不可关闭；HAL_IWDG_Refresh 需在合理周期内调用；不要只在中断里喂狗掩盖卡死；先保留原始日志/错误码再修改。
9. **Flash 编程失败 / HAL_FLASH_Program 返回错误**：原因 Flash 未解锁/未擦除/地址非对齐/写保护/中断取指干扰/供电不稳；修复调用 HAL_FLASH_Unlock；按页/扇区擦除并检查错误标志；确保写入地址对齐与范围；清除错误标志；写期间关闭中断/关键代码放 RAM；边界条件/易错：不同系列页/扇区大小不同；擦除时间较长注意看门狗；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **ADC 读数跳动/始终为 0 或满量程**：可能原因：ADC 引脚未配模拟模式/通道号错/参考电压/采样时间/时钟超限/校准未做/VREF+ 悬空；排查与修复：配置 GPIO 为模拟模式（MODER=11）；核对通道与引脚；ADCCLK 不超 datasheet 上限；足够采样时间；执行校准；VREF+/VDDA 加去耦与正确电压；边界/易误判：高阻抗信号源需缓冲/加长采样；DMA 模式下注意缓冲与扫描顺序。
11. **Error: Could not verify ST device! Abort connection / RDP level** — 触发条件：读保护 RDP Level 1/2、调试器连接异常、芯片已启用安全保护；处理步骤：用 STM32CubeProgrammer 查看 RDP 等级；Level 1 可解除但会全片擦除；Level 2 基本不可逆（需换芯片）；确认供电与连接；注意：不要在量产芯片上误设 RDP Level 2；解除 RDP1 会导致 Flash 清空，先备份可保留数据；先保留原始日志/错误码再修改。
12. **st-flash: Unknown memory region / failed to write**：原因烧录地址/文件格式/芯片容量不匹配；修复确认 .bin 偏移与链接脚本；使用 .hex/.elf 带地址或 STM32_Programmer_CLI 自动地址；检查 Flash 大小；边界条件/易错：`st-flash write app.bin 0x08000000` 需知道 Flash 起始地址；不同系列可能不同（MP1 从 0x0 启动）；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| Error[Pe020]: identifier ... is undefined | Keil 头文件/器件宏/源文件未加入工程/C 标准配置 | 在工程选项中定义器件宏（如 STM32F103xB 按系列/HAL 需要）；检查 Include Paths；添加缺失 .c 文件；确认头文件匹配系列 | HAL 工程必须定义对应 STM32xxx 宏与 USE_HAL_DRIVER；不同系列宏不同 |
| OpenOCD: init mode failed / target not halted | 目标未上电/复位/低功耗/调试引脚被复用/速度过高 | 检查供电与共地；'reset_config srst_only'/connect under reset；降低 adapter speed；释放 PA13/PA14；检查 BOOT0 | 固件进入 Stop/Standby 会关闭调试；用复位连接或 BOOT0 拉高 |
| Keil/IDE 找不到器件或下载算法 | 器件支持包未安装/型号选错/下载算法 Flash 大小不匹配 | 安装对应 STM32 系列 Device Family Pack；选对具体型号；检查调试设置/Flash Download 算法；更新 CubeIDE/CubeProgrammer | 克隆芯片/不同容量 Flash 需确认 ID 与算法；不要用通用算法冒险 |
| region 'FLASH' overflowed by N bytes / No space in execution regions | 代码/常量/库超出 Flash 容量或链接脚本区域设置错 | 查看 .map/.size；裁剪日志/浮点 printf/优化 -Os；启用 LTO/删除未用 HAL 模块；确认链接脚本 Flash 大小与型号一致（如 F103C8 标称 64KB，具体容量以型号数据手册为准） | 某些型号 Flash 实际大于标称但不可依赖；不要随意改链接脚本超出物理容量 |
| PWM 无输出 / 占空比不对 | 定时器时钟未使能/AF 映射错/高级定时器 MOE 未开/CCR>ARR/极性/引脚复用 | 使能 TIM 与 GPIO 时钟；核对 AFR 复用号；高级定时器 TIM1/TIM8 置 BDTR.MOE；ARR/PSC/CCR 计算；确认极性 CCER；用示波器测 | APB 定时器时钟可能是 PCLK 的 2 倍；不同系列 AF 编号不同 |
| CAN 无法收发 / bus-off | CAN 收发器接线/终端电阻/波特率/时钟/CAN_TX/RX 复用/过滤器配置 | 确认 CANH/CANL 双绞线、两端 120Ω、共地；核对波特率与 APB 时钟分频；检查 TX/RX 引脚 AF；配置过滤器/邮箱；监听模式测试；看错误状态寄存器 | CAN 与 USB 在 F1 上共用中断/内存；FDCAN 配置方式不同 |

## 命令 / 代码片段

```c
/* STM32WB/WL GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：Error[Pe020]: identifier ... is un…；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本页聚焦 STM32WB/WL 的「Error[Pe020]: identifier ... is un…」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STM32WB5MMG 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易误判：HAL 工程必须定义对应 STM32xxx 宏与 USE_HAL_DRIVER；不同系列宏不同。
- 边界条件：检查供电与共地；`reset_config srst_only`/connect under reset；降低 adapter speed；释放 PA13/PA14；检查 BOOT0。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32WB/WL 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「Error[Pe020]: identifier ... is un…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Error[Pe020]: identifier ... is un…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0434 STM32WB55xx Reference Manual Rev 9
- ST RM0461 STM32WL55xx Reference Manual Rev 6
- ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL
- STM32WB/WL 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-stm32-wb-wl-error-001](./r01-stm32-wb-wl-error-001.md)

---

**上一篇**：[STM32WB/WL 错误码速查表：Keil/IDE 找不到器件或下载算法（STM32WB55C](./r01-stm32-wb-wl-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 错误码速查表：No ST-LINK detected / ST-LINK](./r01-stm32-wb-wl-error-003.md)
