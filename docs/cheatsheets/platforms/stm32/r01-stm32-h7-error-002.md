---
title: "STM32H7 错误码速查表：独立看门狗 IWDG 反复复位（STM32H750VBT6）"
description: "STM32H7 错误码速查表：独立看门狗 IWDG 反复复位；适用 STM32H750VBT6 与 STM32CubeH7 v1.12.1 / HAL v1.12.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H750VBT6 / STM32CubeH7 v1.12.1 / HAL v1.12.x"
sources:
  - "ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9"
  - "ST DS12110 STM32H742xI/G & H743xI/G Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeH7 v1.12.1 HAL/LL Drivers Documentation"
  - "STM32H7 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# STM32H7 错误码速查表：独立看门狗 IWDG 反复复位（STM32H750VBT6）

> **适用型号/版本**：STM32H7（代表型号：STM32H750VBT6）｜ **SDK/工具链**：STM32CubeH7 v1.12.1 / HAL v1.12.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H750VBT6（STM32H7）
- 芯片/内核：Cortex-M7 480–550 MHz（ITCM/DTCM、L1 Cache）
- 存储/SDK 版本：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域）；STM32CubeH7 v1.12.1 / HAL v1.12.x
- 文档版本：ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9
- 表型/平台组：错误码（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **独立看门狗 IWDG 反复复位**：可能原因：IWDG 启动后无法关闭/喂狗超时/时钟 LSI 频率偏差/低功耗模式仍计数；排查与修复：启动时配置合适预分频/重载值；在主循环/任务中定期喂狗；确认 LSI 频率范围；调试断点时看门狗仍运行需配置 DBGMCU 冻结；边界/易误判：IWDG 启动后不可关闭；HAL_IWDG_Refresh 需在合理周期内调用；不要只在中断里喂狗掩盖卡死。
2. **region 'FLASH' overflowed by N bytes / No space in execution regions** — 触发条件：代码/常量/库超出 Flash 容量或链接脚本区域设置错；处理步骤：查看 .map/.size；裁剪日志/浮点 printf/优化 -Os；启用 LTO/删除未用 HAL 模块；确认链接脚本 Flash 大小与型号一致（如 F103C8 标称 64KB，具体容量以型号数据手册为准）；注意：某些型号 Flash 实际大于标称但不可依赖；不要随意改链接脚本超出物理容量；先保留原始日志/错误码再修改。
3. **Error: Could not verify ST device! Abort connection / RDP level**：原因读保护 RDP Level 1/2、调试器连接异常、芯片已启用安全保护；修复用 STM32CubeProgrammer 查看 RDP 等级；Level 1 可解除但会全片擦除；Level 2 基本不可逆（需换芯片）；确认供电与连接；边界条件/易错：不要在量产芯片上误设 RDP Level 2；解除 RDP1 会导致 Flash 清空，先备份可保留数据；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **No ST-LINK detected / ST-LINK connection lost**：可能原因：USB 驱动/线材/ST-LINK 固件/目标板供电问题；排查与修复：换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD；边界/易误判：部分克隆 ST-LINK 驱动兼容性差；Windows 需 ST-LINK USB 驱动。
5. **LINK: multiple definition of `...`** — 触发条件：重复定义函数/全局变量/头文件里定义变量/多个 .c 都包含实现；处理步骤：头文件用 `extern` 声明、在单个 .c 定义；加 include guard；检查工程重复加入源文件/库；使用 static 限定文件内函数；注意：不同库都提供同名弱/强符号冲突；检查启动文件与库版本；先保留原始日志/错误码再修改。
6. **HardFault_Handler 死循环 / HardFault**：原因非法内存访问/未对齐/栈溢出/未使能时钟/Flash latency 错/中断向量表位置错/函数指针非法；修复查 SCB->CFSR/HFSR/MMFAR/BFAR；检查栈大小与 MSP/PSP；确认向量表偏移（VTOR/SCB->VTOR）与链接脚本；Flash latency/时钟配置；用 GDB 回溯；边界条件/易错：Cortex-M0/M0+ 无 FSR 详细信息较少；F7/H7 注意 D-Cache 与 MPU/内存区域属性；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **st-flash: Unknown memory region / failed to write**：可能原因：烧录地址/文件格式/芯片容量不匹配；排查与修复：确认 .bin 偏移与链接脚本；使用 .hex/.elf 带地址或 STM32_Programmer_CLI 自动地址；检查 Flash 大小；边界/易误判：`st-flash write app.bin 0x08000000` 需知道 Flash 起始地址；不同系列可能不同（MP1 从 0x0 启动）。
8. **USB 设备无法枚举 / Unknown device** — 触发条件：D+/D- 接反/无 1.5k 上拉/VBUS 检测/时钟精度/驱动/描述符错误；处理步骤：检查 USB DP/DM 走线与 90Ω 差分；确认 48MHz USB 时钟源精度（HSE/PLL）；VBUS 检测/上拉；用 USB 分析仪/抓包；核对描述符与 PID/VID；注意：部分 STM32 系列 USB 时钟只能来自 PLL/PLLSAI；F1 USB 与 CAN 共用 SRAM/中断；先保留原始日志/错误码再修改。
9. **Error: Flash Download failed - Target DLL has been cancelled / Cannot access target**：原因调试器无法连接目标：SWD 线序/目标未供电/复位/BOOT0/低速/芯片被读保护；修复检查 SWDIO/SWCLK/GND/VCC；目标独立供电；连接时复位/Connect under reset；降低 SWD 速度；测 SWD 引脚电压；检查 RDP/APPROTECT；边界条件/易错：STM32 复位后 SWD 引脚默认可调试；若固件把 PA13/PA14 配成 GPIO 或进入低功耗，需复位连接/BOOT0 拉高擦除；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **OpenOCD: init mode failed / target not halted**：可能原因：目标未上电/复位/低功耗/调试引脚被复用/速度过高；排查与修复：检查供电与共地；`reset_config srst_only`/connect under reset；降低 adapter speed；释放 PA13/PA14；检查 BOOT0；边界/易误判：固件进入 Stop/Standby 会关闭调试；用复位连接或 BOOT0 拉高。
11. **HAL_UART_Receive overrun / 串口乱码或丢失数据** — 触发条件：波特率/时钟配置错/未清 ORE/中断优先级/接收未及时读取/电平不匹配；处理步骤：确认 HSE/PLL 与 UART 时钟源；重算 BRR；在错误回调中清 ORE（读 SR/DR）；使用 DMA+空闲中断；确认 TX/RX 交叉与 GND；3.3V TTL；注意：HAL_UART_Receive_IT 单字节/缓冲区长度管理易错；高速连续接收用 DMA+IDLE；先保留原始日志/错误码再修改。
12. **H7 Cache/MPU 导致 DMA/外设数据不一致**：原因 D-Cache 未 clean/invalidate；MPU 区域属性/共享内存配置错；DMA 缓冲在不可缓存/缓存区；修复对 DMA 缓冲做 SCB_CleanDCache/InvalidateDCache 或放 DTCM/不可缓存区；配置 MPU；检查链接脚本/内存区域；先用轮询对比；边界条件/易错：F7/H7 的 Cache 与多域 SRAM/TCM 复杂；不同系列文档/勘误；DMA 访问 DTCM 受限；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| 独立看门狗 IWDG 反复复位 | IWDG 启动后无法关闭/喂狗超时/时钟 LSI 频率偏差/低功耗模式仍计数 | 启动时配置合适预分频/重载值；在主循环/任务中定期喂狗；确认 LSI 频率范围；调试断点时看门狗仍运行需配置 DBGMCU 冻结 | IWDG 启动后不可关闭；HAL_IWDG_Refresh 需在合理周期内调用；不要只在中断里喂狗掩盖卡死 |
| region 'FLASH' overflowed by N bytes / No space in execution regions | 代码/常量/库超出 Flash 容量或链接脚本区域设置错 | 查看 .map/.size；裁剪日志/浮点 printf/优化 -Os；启用 LTO/删除未用 HAL 模块；确认链接脚本 Flash 大小与型号一致（如 F103C8 标称 64KB，具体容量以型号数据手册为准） | 某些型号 Flash 实际大于标称但不可依赖；不要随意改链接脚本超出物理容量 |
| Error: Could not verify ST device! Abort connection / RDP level | 读保护 RDP Level 1/2、调试器连接异常、芯片已启用安全保护 | 用 STM32CubeProgrammer 查看 RDP 等级；Level 1 可解除但会全片擦除；Level 2 基本不可逆（需换芯片）；确认供电与连接 | 不要在量产芯片上误设 RDP Level 2；解除 RDP1 会导致 Flash 清空，先备份可保留数据 |
| No ST-LINK detected / ST-LINK connection lost | USB 驱动/线材/ST-LINK 固件/目标板供电问题 | 换 USB 口/线；升级 ST-LINK 固件；Linux 检查 udev 规则与权限；确认调试器 VCC 检测与 GND；重启 CubeIDE/OpenOCD | 部分克隆 ST-LINK 驱动兼容性差；Windows 需 ST-LINK USB 驱动 |
| LINK: multiple definition of '...' | 重复定义函数/全局变量/头文件里定义变量/多个 .c 都包含实现 | 头文件用 'extern' 声明、在单个 .c 定义；加 include guard；检查工程重复加入源文件/库；使用 static 限定文件内函数 | 不同库都提供同名弱/强符号冲突；检查启动文件与库版本 |
| HardFault_Handler 死循环 / HardFault | 非法内存访问/未对齐/栈溢出/未使能时钟/Flash latency 错/中断向量表位置错/函数指针非法 | 查 SCB->CFSR/HFSR/MMFAR/BFAR；检查栈大小与 MSP/PSP；确认向量表偏移（VTOR/SCB->VTOR）与链接脚本；Flash latency/时钟配置；用 GDB 回溯 | Cortex-M0/M0+ 无 FSR 详细信息较少；F7/H7 注意 D-Cache 与 MPU/内存区域属性 |

## 命令 / 代码片段

```c
/* STM32H7 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：独立看门狗 IWDG 反复复位；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

把本表当作 STM32H7 的「独立看门狗 IWDG 反复复位」检查单：硬件上先查 STM32H750VBT6 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易误判：IWDG 启动后不可关闭；HAL_IWDG_Refresh 需在合理周期内调用；不要只在中断里喂狗掩盖卡死。
- 边界条件：查看 .map/.size；裁剪日志/浮点 printf/优化 -Os；启用 LTO/删除未用 HAL 模块；确认链接脚本 Flash 大小与型号一致（如 F103C8 标称 64KB，具体容量以型号数据手册为准）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32H7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「独立看门狗 IWDG 反复复位」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「独立看门狗 IWDG 反复复位」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9
- ST DS12110 STM32H742xI/G & H743xI/G Datasheet Rev 6, Pin Definitions
- ST STM32CubeH7 v1.12.1 HAL/LL Drivers Documentation
- STM32H7 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-stm32-h7-error-001](./r01-stm32-h7-error-001.md)

---

**上一篇**：[STM32H7 错误码速查表：Error【Pe020】: identifier ... is u](./r01-stm32-h7-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 错误码速查表：Error【Pe020】: identifier ... is u](./r01-stm32-h7-error-003.md)
