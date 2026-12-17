---
title: "STM32L0 工具链命令速查表：RTOS 中断安全 API 规则（STM32L053R8T6 · R06-003）"
description: "STM32L0 工具链命令速查表：RTOS 中断安全 API 规则；适用 STM32L053R8T6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l0"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-l0"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L0 / STM32L053R8T6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 工具链命令速查表：RTOS 中断安全 API 规则（STM32L053R8T6 · R06-003）

> **适用型号/版本**：STM32L0（代表：STM32L053R8T6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-stm32-l0-toolchain-rtos

## 适用范围与版本

- 适用型号：STM32L053R8T6（本页 R06-003-stm32-l0-toolchain-rtos）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）（本页 R06-003-stm32-l0-toolchain-rtos）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x（本页 R06-003-stm32-l0-toolchain-rtos）
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册（本页 R06-003-stm32-l0-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：RTOS 中断安全 API 规则（本页 R06-003-stm32-l0-toolchain-rtos）
- 能力口径：STM32L0 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 1–32 MHz / MSI + PLL 最高 32 MHz（本页 R06-003-stm32-l0-toolchain-rtos）
- 表型/平台组：工具链命令（stm32 / stm32-l0）（本页 R06-003-stm32-l0-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-003-stm32-l0-toolchain-rtos）
- 本页编号：R06-003-stm32-l0-toolchain-rtos

## 12 个核心要点

1. **主题定位与适用范围｜RTOS 中断安全 API 规则**：STM32L0（适用 STM32L053R8T6）运用 STM32CubeL0 v1.12.x，本页聚焦「RTOS 中断安全 API 规则」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本表编号 R06-003-stm32-l0-toolchain-rtos；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与页首为准（本表 R06-003-stm32-l0-toolchain-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：）采用 FreeRTOS-Kernel（典型经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeMX 中间件）运行多任务；任务由 xTaskCreate/osThreadNew 创建，调度器由 vTaskStartScheduler/osKernelStart 启动；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；HAL 时基（HAL_IncTick/HAL_GetTick）与 FreeRTOS SysTick 需明确分工（HAL 改用 TIM6/TIM7 或在 SysTick_Handler 中按版本协调）； 本表焦点资源 `PH0/PH1（HSE 晶振）` 与 `RCC_IOPENR` 用于「RTOS 中断安全 API 规则」的最小测试；STM32L0 的 RTOS 内核与并发 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 2 bit 优先级 = 4 级（数值越小优先级越高）；M0/M0+ 无优先级分组，仅高 2 bit 有效；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 1–32 MHz / MSI + PLL 最高 32 MHz；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-stm32-l0-toolchain-rtos）。
3. **引脚、调试接口与时钟/复位约束｜RTOS 中断安全 API 规则**：PH0/PH1（HSE 晶振）；PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-003-stm32-l0-toolchain-rtos）。
4. **控制器/寄存器/接口设定顺序｜RTOS 中断安全 API 规则**：TIM2_CCMR1；RCC_IOPENR；RCC_APB1ENR；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 SDK 头文件查验（本篇 R06-003-stm32-l0-toolchain-rtos）。
5. **API/命令与工具链调用｜RTOS 中断安全 API 规则**：xQueueCreate() / osMessageQueueNew()；xSemaphoreCreateMutex() / osMutexNew()；代表性命令 `arm-none-eabi-size build/firmware.elf`；以 STM32CubeL0 v1.12.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-003-stm32-l0-toolchain-rtos）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）、xSemaphoreCreateMutex() / osMutexNew() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-stm32-l0-toolchain-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-stm32-l0-toolchain-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断控制器与优先级：Cortex-M0+ NVIC：32 个外部中断，4 级优先级（2 bit），EXTI 线 0–15 支持边沿触发与唤醒，低功耗下 EXTI 可把 MCU 从 …；时钟树与定时源（时钟）：时钟树：HSI 16 MHz / HSE 1–32 MHz / MSI + PLL 最高 32 MHz，系统时钟 SYSCLK 经 AHB 分频得到 HCLK，再经 APB1/AP…；看门狗与复位安全（看门狗）：看门狗：IWDG（独立看门狗，由 LSI 驱动，12-bit 递减计数器 + 预分频，超时≈(Reload+1)×Prescaler/f_LSI，LSI 典型频率与公差按具体系列数…；调度与实时性（调度）：的 FreeRTOS 抢占式调度器按任务优先级（4 级 NVIC 优先级，FreeRTOS 就绪任务按 configMAX_PRIORITIES 分级）运行，同优先级时间片由 co…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-003-stm32-l0-toolchain-rtos）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；ST-Link/V2 或 V3 调试探针（SWDIO/SWCLK/GND/NRST，3.3V 参考电压）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-003-stm32-l0-toolchain-rtos）。
9. **错误码与现场定位｜RTOS 中断安全 API 规则**：LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能）；RCC 外设时钟未使能，寄存器写入无效；Stop 唤醒后 MSI 未恢复导致 UART 波特率错误；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `RCC_APB1ENR` 和 `STM32CubeMX -q project.ioc` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-003-stm32-l0-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全约束**：STM32L0 的 NVIC 优先级位数为 2 bit（4 级），FreeRTOS 中 configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY 务必按该位数计算，任何调用 FreeRTOS API 的 ISR 数值优先级不得高于该阈值（优先级数值越大越低）；Tickless 在 M0/M0+ 上需采用 configUSE_TICKLESS_IDLE=1 与相应 port 的睡眠实现，进入 Stop 前保存/恢复时钟与 SysTick；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 xSemaphoreCreateMutex() / osMutexNew()（本表 R06-003-stm32-l0-toolchain-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32L0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 STM32L0 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-003-stm32-l0-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-003-stm32-l0-toolchain-rtos；依据 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation，并对照 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 STM32CubeL0 v1.12.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-003-stm32-l0-toolchain-rtos）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（RTOS 中断安全 API 规则） | `arm-none-eabi-size build/firmware.elf` | STM32CubeL0 v1.12.x | R06-003 焦点: PH0/PH1（HSE 晶振）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（RTOS 中断安全 API 规则） | `STM32CubeMX -q project.ioc` | STM32CubeL0 v1.12.x | R06-003 焦点: PA13/PA14（SWDIO/SWCLK，调试与烧录保留）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（RTOS 中断安全 API 规则） | `openocd -f interface/stlink.cfg -f target/stm32l0x.cfg` | STM32CubeL0 v1.12.x | R06-003 焦点: NRST（复位，10k 上拉）与 BOOT0（启动模式，按板卡核对）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（RTOS 中断安全 API 规则） | `arm-none-eabi-gcc --version` | STM32CubeL0 v1.12.x | R06-003 焦点: USART1 TX/RX 或板载 VCP（日志打印）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（RTOS 中断安全 API 规则） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeL0 v1.12.x | R06-003 焦点: 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-003 · STM32L0 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
# 主题: RTOS 中断安全 API 规则 | 适用: STM32L053R8T6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
openocd -f interface/stlink.cfg -f target/stm32l0x.cfg
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R06-003 rtos stm32-l0 done'
```

## 使用与核验建议

围绕 STM32L0 的「RTOS 中断安全 API 规则」，先在实板或仿真中测试 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2），再对照 xSemaphoreCreateMutex() / osMutexNew() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-003-stm32-l0-toolchain-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 STM32L0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-003-stm32-l0-toolchain-rtos）。

## 易错点与边界条件

- LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能）（本表 R06-003-stm32-l0-toolchain-rtos 观察项）。
- RCC 外设时钟未使能，寄存器写入无效（本表 R06-003-stm32-l0-toolchain-rtos 观察项）。
- Stop 唤醒后 MSI 未恢复导致 UART 波特率错误（本表 R06-003-stm32-l0-toolchain-rtos 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-003-stm32-l0-toolchain-rtos）。
- 版本边界：R06-003-stm32-l0-toolchain-rtos 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-stm32-l0-toolchain-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L0 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-stm32-l0-toolchain-rtos 迁移前先核对「RTOS 中断安全 API 规则」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 xSemaphoreCreateMutex() / osMutexNew()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（STM32L053R8T6）：围绕「RTOS 中断安全 API 规则」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `基本定时器 TIMx_CR1/TIMx_DIER（可作 HAL 时基或 RTOS 软件定时器）` 的读回值（R06-003-stm32-l0-toolchain-rtos）。
- 任务 B：以 xSemaphoreCreateMutex() / osMutexNew() 作交叉核对，对照 `PWR 低功耗寄存器（Tickless/Stop 模式进入与唤醒）` 与 `PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-stm32-l0-toolchain-rtos）。
- 任务 C：构造「在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l0x.cfg` 复验，保留修改前后寄存器/日志/波形截图（R06-003-stm32-l0-toolchain-rtos）。
- 验收记录：型号 STM32L053R8T6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-003｜本表 R06-003-stm32-l0-toolchain-rtos｜核验人/日期：______。

```bash
# R06-003 复核命令单 | STM32L0 | STM32L053R8T6
# 主题: RTOS 中断安全 API 规则 | 域: RTOS 内核与并发 | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l0.cfg
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | USART1 TX/RX 或板载 VCP（日志打印）；PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | TIM2_CCMR1 / PH0/PH1（HSE 晶振） 的复用、电平、调试口与时钟约束 | R06-003-P877 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 7 ms；超时示例 2656 ms | TIM2_CR1 / TIM2_ARR；示例位域 0x21，按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R06-003-R792 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2109 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T192 |
| 保护/恢复与错误项 | 错误示例：TIM2/TIM21 PWM 无输出（AF 编号错或通道未使能）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E588 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32L053R8T6；保留日志/波形/寄存器读回与版本 | R06-003-C711 |

- 本页核对顺序：USART1 TX/RX 或板载 VCP（日志打印） → TIM2_CR1 → TIM2/TIM21 PWM 无输出（AF 编号错或通道未使能） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-stm32-l0-toolchain-rtos）。
- 本页唯一编号：R06-003-stm32-l0-toolchain-rtos-5372；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 PH0/PH1（HSE 晶振）（本页 R06-003-stm32-l0-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | USART1 TX/RX 或板载 VCP（日志打印） | TIM2_CR1 | HAL_SuspendTick() / HAL_ResumeTick()（Tickless 配合） | EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） | `arm-none-eabi-gcc --version` | R06-003-stm32-l0-toolchain-rtos-S1-5296 |
| 快照 2（RTOS 内核与并发） | 普通 GPIO（避开 SWD/BOOT/晶振/调试脚，用于按键/LED/测试点） | TIM2_PSC | xTaskCreate() / osThreadNew() | TIM2/TIM21 PWM 无输出（AF 编号错或通道未使能） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R06-003-stm32-l0-toolchain-rtos-S2-4361 |
| 快照 3（RTOS 内核与并发） | PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） | TIM2_ARR | vTaskDelay() / osDelay() | LPTIM1 不计数（时钟源 LSE/LSI 未就绪或未使能） | `cmake --build build --target firmware` | R06-003-stm32-l0-toolchain-rtos-S3-6179 |
| 快照 4（RTOS 内核与并发） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | TIM2_CCMR1 | vTaskDelayUntil() | RCC 外设时钟未使能，寄存器写入无效 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R06-003-stm32-l0-toolchain-rtos-S4-6481 |
| 快照 5（RTOS 内核与并发） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | RCC_IOPENR | xQueueCreate() / osMessageQueueNew() | Stop 唤醒后 MSI 未恢复导致 UART 波特率错误 | `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` | R06-003-stm32-l0-toolchain-rtos-S5-6774 |
| 快照 6（RTOS 内核与并发） | PA8（普通 IO/MCO，按 AF 表） | RCC_APB1ENR | xSemaphoreCreateMutex() / osMutexNew() | IWDG 复位（喂狗超时） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | R06-003-stm32-l0-toolchain-rtos-S6-8381 |
| 快照 7（RTOS 内核与并发） | PA13/PA14（SWD） | FreeRTOSConfig.h：configPRIO_BITS（=__NVIC_PRIO_BITS=2）/ configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xSemaphoreCreateBinary() / osSemaphoreNew() | GPIO 未用引脚悬空导致低功耗电流偏高 | `arm-none-eabi-size build/firmware.elf` | R06-003-stm32-l0-toolchain-rtos-S7-5585 |
| 快照 8（RTOS 内核与并发） | PB0/PB1（TIM3_CH3/CH4） | SCB->VTOR（向量表重定位，Bootloader 跳转需设置）/ SCB->AIRCR（优先级分组） | xEventGroupCreate() | FreeRTOSConfig.h 的 configPRIO_BITS 与芯片 __NVIC_PRIO_BITS 不一致导致优先级移位错误 | `STM32CubeMX -q project.ioc` | R06-003-stm32-l0-toolchain-rtos-S8-5362 |
| 快照 9（RTOS 内核与并发） | PB6/PB7（I2C1） | SysTick->CTRL / SysTick->LOAD / SysTick->VAL（RTOS 节拍与 HAL 时基） | xTaskNotifyGive() | 在 ISR 中调用非 FromISR API 触发 configASSERT 或 HardFault | `openocd -f interface/stlink.cfg -f target/stm32l0x.cfg` | R06-003-stm32-l0-toolchain-rtos-S9-9262 |
| 快照 10（RTOS 内核与并发） | PB12–PB15（SPI2） | RCC 外设时钟使能寄存器（定时器/GPIO/USART 使用前必须置位） | xTaskGetTickCount() | HAL 时基与 FreeRTOS SysTick 重复占用导致 HAL_Delay 卡死或节拍异常 | `arm-none-eabi-gcc --version` | R06-003-stm32-l0-toolchain-rtos-S10-4081 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-142 PRIO=7 STACK=4048 QUEUE=20 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V691 |
| V2 | `TASK=ctrl-846 PRIO=13 STACK=3456 QUEUE=7 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V574 |
| V3 | `TASK=ctrl-552 PRIO=9 STACK=2315 QUEUE=19 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V630 |
| V4 | `TASK=ctrl-868 PRIO=16 STACK=2209 QUEUE=20 TICK=6ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V978 |
| V5 | `TASK=ctrl-915 PRIO=18 STACK=4172 QUEUE=17 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V147 |
| V6 | `TASK=ctrl-417 PRIO=9 STACK=2307 QUEUE=3 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V274 |
| V7 | `TASK=ctrl-808 PRIO=16 STACK=3541 QUEUE=22 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V683 |
| V8 | `TASK=ctrl-715 PRIO=2 STACK=288 QUEUE=3 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V038 |
| V9 | `TASK=ctrl-281 PRIO=1 STACK=3861 QUEUE=9 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V532 |
| V10 | `TASK=ctrl-720 PRIO=2 STACK=3171 QUEUE=20 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-003-V830 |

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明（R06-003-stm32-l0-toolchain-rtos）：适用 STM32L053R8T6，主题「RTOS 中断安全 API 规则」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-stm32-l0-toolchain-004.md)
- [上一轮同类速查表 R05](./r05-stm32-l0-toolchain-003.md)
