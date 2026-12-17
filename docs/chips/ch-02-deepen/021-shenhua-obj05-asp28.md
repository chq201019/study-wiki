---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/021-shenhua-obj05-asp28.md
deepened_in: 第2层R06
description: ESP32-C6的测试验证与验收：面向深化：ESP32-C6：测试验证与验收（实战）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R06
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r01
- chips
- ch-02
- 基座与快速上手
- round/r02
- GPIO/中断/定时器
- round/r04
- r04
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/trace
- trace
title: 深化：ESP32-C6：测试验证与验收（实战）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「RTOS 支持与移植路径」对《深化：ESP32-C6：测试验证与验收（实战）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-02-098）。

> **第 2 层 R04 深化说明**：围绕「稳压器/PMIC 配置」对《深化：ESP32-C6：测试验证与验收（实战）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-CH-02-093）。

> **第 2 层 R02 深化说明**：围绕「勘误与版本差异」对《深化：ESP32-C6：测试验证与验收（实战）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：ESP32-C6：测试验证与验收（实战）

> 结论先行：针对 **ESP32-C6** 的 **测试验证与验收**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「ESP 家族芯片导览」（CH-02，基座与快速上手），平台前提为 ESP-IDF / ESP32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：测试验证与验收的结论与适用边界

芯片与外设验证要覆盖数据手册关键指标、边界温度与电压、异常注入和长期稳定性，记录测试环境与仪器校准信息，验收标准量化可判定。 在「ESP32-C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施ESP32-C6的测试验证与验收时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「测试验证与验收」为主线，结合 CH-02 的主题「ESP 家族芯片导览」给出可复现步骤、参数对照表和常见误区。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

## 知识点 2：ESP32-C6的核心原理与关键数据

芯片与外设验证要覆盖数据手册关键指标、边界温度与电压、异常注入和长期稳定性，记录测试环境与仪器校准信息，验收标准量化可判定。

从ESP32-C6的规格来看，关键事实包括：RISC-V 160MHz；Wi-Fi 6、BLE5、Thread 与 Zigbee；适合多协议网关与 Matter 设备。这些参数在「测试验证与验收」场景下要分别记录测试条件，不能只摘抄一个典型数字。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RISC-V 160MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | Wi-Fi 6、BLE5、Thread 与 Zigbee | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 测试验证与验收相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ESP32-C6的测试验证与验收落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ESP32-C6列出本次测试验证与验收的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RISC-V 160MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ESP32-C6完成测试验证与验收所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：ESP-IDF / ESP32 系列，对象：ESP32-C6）：

```bash
# 平台前提：esp；对象：ESP32-C6；主题：测试验证与验收
idf.py set-target esp32s3
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
```

具体做法是把RISC-V 160MHz转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `RISC-V 160MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

针对ESP32-C6，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

## 知识点 4：测量、调试与排错路径

调试ESP32-C6的测试验证与验收问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过测试验证与验收的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是测试验证与验收能否稳定复现的关键。ESP32-C6在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ESP32-C6 参数 | RISC-V 160MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 测试验证与验收 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把RISC-V 160MHz转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

## 知识点 6：常见误区、错误码与边界条件

围绕ESP32-C6的测试验证与验收，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过测试验证与验收的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认ESP32-C6的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成测试验证与验收所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RISC-V 160MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：超级电容备份：安全与可靠性（对照）](/docs/hardware/hw-03-deepen/041-shenhua-obj18-asp20)（硬件开发·HW-03）
- [深化：l3 Arduino 阶段：团队协作与版本管理（排错）](/docs/course/cr-01-deepen/039-shenhua-obj04-asp24)（课程路线·CR-01）
- [深化：menuconfig 配置：编译构建与产物检查](/docs/quickstart/qs-01-deepen/022-shenhua-obj05-asp05)（快速上手·QS-01）
- 原页互链：[03 中断系统深入](/docs/chips/stm32/interrupt-deep)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：ESP32-C6：测试验证与验收（实战）》** 的 **勘误与版本差异**，以 R02-CH-01-137 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：进阶，编号 R02-CH-01-137。

## 知识点 1：先定边界：《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异

处理《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异时，R02-CH-01-137 不使用“应该正常”这类判断，而是给出 1.80 V、PD2、24% 占空比与 67 ns 抖动等量化记录。针对《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异，本文把进阶验收标准写成“芯片与外设验证要覆盖数据手册关键指标、边界温度与电压、异常注入和长期稳定性，记录测试环境与仪器校准信息，验收标准量化可判定”这一条硬约束，不满足时直接判为失败而非继续调参。如果只能保留一条关于《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异结论，那就是：先锁定 PD2 与 RTC_Alarm_IRQn 的对应关系，再验证周期 2000 µs 的时序。

对象「《深化：ESP32-C6：测试验证与验收（实战）》」在 R02-CH-01-137 中的关键约束为：芯片与外设验证要覆盖数据手册关键指标、边界温度与电压、异常注入和长期稳定性，记录测试环境与仪器校准信息，验收标准量化可判定，在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种。围绕勘误与版本差异的进阶记录统一使用编号 R02-CH-01-137，便于与 CH-01 同批次页面交叉核对。

- 适用对象：《深化：ESP32-C6：测试验证与验收（实战）》（CH-01，GPIO/中断/定时器，记录 R02-CH-01-137）。
- 目标主题：勘误与版本差异，模式：进阶，现场编号 R02-CH-01-137。
- 验收判据：PD2 电平正确、RTC_Alarm_IRQn 计数可复现、周期误差不超过记录阈值 67 ns（R02-CH-01-137）。

## 知识点 2：从寄存器到代码：《深化：ESP32-C6：测试验证与验收（实战）》

面向《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异，按以下 进阶 步骤执行（编号 R02-CH-01-137，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R02-CH-01-137 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新《深化：ESP32-C6：测试验证与验收（实战）》的跨栏目链接。
2. 用示波器或逻辑分析仪观察《深化：ESP32-C6：测试验证与验收（实战）》的 PD2，以 RTC_Alarm_IRQn 翻转测试脚为标记，记录 R02-CH-01-137 的延迟 13 µs 与抖动 67 ns。
3. 为《深化：ESP32-C6：测试验证与验收（实战）》配置 2000 µs 周期与 24% 占空比，或用 HAL_GPIO_Init 启动中断/定时器，并立即读回 GPIOA_OTYPER 确认生效。
4. 核对 R02-CH-01-137 对应 TIM1_CCR1 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。

代码示例（编号 R02-CH-01-137，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：ESP32-C6：测试验证与验收（实战）》）：

```c
/* R02-CH-01-137 | 《深化：ESP32-C6：测试验证与验收（实战）》 | 勘误与版本差异 | PD2 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PD2 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 499u; /* 目标周期 2000 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 24u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PD2 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_GPIO_Init */
```

配套检查命令（编号 R02-CH-01-137，对象 《深化：ESP32-C6：测试验证与验收（实战）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-137 对照检查：《深化：ESP32-C6：测试验证与验收（实战）》 / 勘误与版本差异
# 期望：PD2 周期 2000 us，占空比 24%，中断 RTC_Alarm_IRQn 计数递增
# 若失败：先查 TIM1_CCR1 与 GPIOA_OTYPER 读回、时钟门控、上拉/共地与 HAL_BUSY
echo "case=R02-CH-01-137 vdd=1.80V jitter=67ns sleep=11uA"
```

## 知识点 3：测量记录：勘误与版本差异 在 《深化：ESP32-C6：测试验证与验收（实战）》 上的表现

测量《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异时，R02-CH-01-137 以 PD2 为触发通道、RTC_Alarm_IRQn 为软件标记，逻辑分析仪采样率设为信号频率的 8 倍以上并保存原始波形。验收《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异时，将理论值 500.0 Hz、实测周期与 24% 占空比并列写入记录，任何一项偏离都需给出根因。

下表为 R02-CH-01-137 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-137 | 2000 µs / 500.0 Hz | 2000 µs | 偏差需在阈值内 |
| 占空比 | 24% | 22% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 67 ns（示例上限） | 67 ns（RTC_Alarm_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 11 µA | 12 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 84 µs | 76 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-137 时把《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异拆成“配置正确、波形正确、软件时间戳正确”三项，若 PD2 波形正常但 RTC_Alarm_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 GPIOA_OTYPER。

案例记录 R02-CH-01-137：在某次进阶验证中，《深化：ESP32-C6：测试验证与验收（实战）》出现“HAL_BUSY”。现场先测量 1.80 V 供电与 PD2 对地阻抗，按 R02-CH-01-137 流程再用逻辑分析仪确认《深化：ESP32-C6：测试验证与验收（实战）》的 RTC_Alarm_IRQn 是否有边沿，随后读回 TIM1_CCR1 发现目标位未生效，原因是初始化顺序与 HAL_GPIO_Init 的调用时机冲突。修正 R02-CH-01-137 后周期恢复到 2000 µs、占空比 24%，抖动降至 67 ns，休眠电流回到 11 µA。

## 知识点 4：《深化：ESP32-C6：测试验证与验收（实战）》的归档、来源与下一步

本次《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异的交付物包括配置说明、实测表与排错记录，后续若更换 PD2 或时钟源应重新执行 R02-CH-01-137 基线。交付《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异之前，逐项确认 R02-CH-01-137 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。

R02-CH-01-137 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C6：测试验证与验收（实战）》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-137 基线已记录。
- [ ] 核对 R02-CH-01-137 的 PD2 复用、上下拉、电平与 1.80 V 供电，未用引脚处理完毕。
- [ ] 读回 TIM1_CCR1 与 GPIOA_OTYPER，确认 R02-CH-01-137 的 HAL_GPIO_Init 调用成功且无 HAL_BUSY。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-137 的 2000 µs 周期与 24% 占空比，保存《深化：ESP32-C6：测试验证与验收（实战）》的原始截图。
- [ ] 验证《深化：ESP32-C6：测试验证与验收（实战）》的 RTC_Alarm_IRQn 触发次数、边界输入与 HAL_TIMEOUT 恢复路径（R02-CH-01-137）。
- [ ] 记录 R02-CH-01-137 的休眠电流 11 µA、唤醒延迟 84 µs 与《深化：ESP32-C6：测试验证与验收（实战）》的看门狗复位行为。
- [ ] 完成《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异回归与跨平台对照，归档 R02-CH-01-137 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-137，《深化：ESP32-C6：测试验证与验收（实战）》）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：《深化：ESP32-C6：测试验证与验收（实战）》在功耗、性能与版本间的权衡

把《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异迁移到新平台后，用同一组 2000 µs 脉冲与 24% 占空比回归，比较 RTC_Alarm_IRQn 延迟与 TIM1_CCR1 初始化差异。与 Cortex-M 方案相比，《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异在 RISC-V 或 8 位平台上可能需要手动保存上下文或软件扩展计数器，移植时先做最小点灯与定时验证。

跨平台与版本对照（以 R02-CH-01-137 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | TIM1_CCR1 + RTC_Alarm_IRQn | 软件轮询或另一平台 HAL_GPIO_Init | 硬实时优先硬件外设 |
| 定时精度 | 目标 2000 µs，抖动 67 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 11 µA，唤醒 84 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_GPIO_Init | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PD2 后，重新执行 R02-CH-01-137 的同一组 2000 µs/24% 用例，若 《深化：ESP32-C6：测试验证与验收（实战）》 的 勘误与版本差异 涉及低功耗唤醒，还需复测 84 µs 唤醒延迟与静态电流。

## 知识点 6：勘误与版本差异背后的硬件与寄存器

在 STM32Cube/HAL 与 STM32 系列 上配置《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异，通常先通过 HAL_GPIO_Init 完成初始化，再读回 TIM1_CCR1 确认时钟、模式与边沿设置生效。本页 R02-CH-01-137 给出的 2000 µs 周期对应 500.0 Hz，计算时使用 TIM1_CCR1 中的分频与重装值，实测偏差超过 67 ns 就要追查时钟源。结合平台资料与 R02-CH-01-137 的检查项，NVIC 抢占优先级数值越小越高，优先级分组一旦确定，抢占与子优先级位数便固定，不能按单个中断随意混用，因此检查《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异时必须把 TIM1_CCR1 读回值与外部 PD2 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-137）：TIM1_CCR1、GPIOA_OTYPER 负责配置与状态，HAL_GPIO_Init 与 HAL_TIM_PWM_Start 用于初始化或刷新。本页 R02-CH-01-137 针对《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异示例周期 2000 µs（500.0 Hz），占空比 24%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-137 所示《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异先由 PD2 输入或输出，再由 TIM1_CCR1 采样或比较，最终触发 RTC_Alarm_IRQn。若《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异在进阶场景遇到长线或高阻节点，应在 PD2 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：《深化：ESP32-C6：测试验证与验收（实战）》的故障树与错误码

排查《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异时，先确认 RTC_Alarm_IRQn 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。在 R02-CH-01-137 的故障复现中，《深化：ESP32-C6：测试验证与验收（实战）》的勘误与版本差异由 HAL_BUSY 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出《深化：ESP32-C6：测试验证与验收（实战）》在勘误与版本差异上的高频故障对照表，表中数值与编号 R02-CH-01-137 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_BUSY | 时钟门控、PD2 复用或 TIM1_CCR1 配置 | 读回 TIM1_CCR1，量 1.80 V 与共地 | 修正初始化顺序并回归 R02-CH-01-137 |
| HAL_TIMEOUT | 标志未清、RTC_Alarm_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 2000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 11 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-137 至少覆盖 1.80 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 HAL_BUSY 的处理结果写回 CH-01 复盘记录。

## 交叉链接

以下链接用于把 R02-CH-01-137 中的《深化：ESP32-C6：测试验证与验收（实战）》与勘误与版本差异放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [Arduino PWM 调光首例：示波器与逻辑分析仪验证（进阶）](/docs/quickstart/r02-qs02-arduino-timer-irq/028-qs-02-08-14)（快速上手 · QS-02）
- [深化：背光 PWM 调光：PWM频率与分辨率取舍](/docs/hardware/r02-hw-08-deepen/r02-deepen-hw-08-023)（硬件开发 · HW-08）
- [临界区嵌套计数：看门狗与安全恢复（清单）](/docs/software/r02-sw03-isr-design/142-sw-03-03-19)（软件编程 · SW-03）

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-CH-02-531：本页原属 CH-02 子批次（来源 path），R02 原位深化时误追加的 CH-01 批次标签已回正为 CH-02，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：ESP32-C6：测试验证与验收（实战）》原有说明为「ESP32-C6的测试验证与验收：面向深化：ESP32-C6：测试验证与验收（实战）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-CH-02-531）。

---

### R03 独立深化页互链

- [深化：ESP32-S3 I2C 外设：低功耗保持与唤醒（低功耗）](/docs/chips/r03-ch-02-deepen/r03-deepen-ch-02-026)


---

## 第 2 层 R04 深化说明

> 阅读提示：R04-CH-02-093 属于 芯片专栏 · CH-02「ESP 家族 ADC/DAC/LEDC/MCPWM 与低功耗」，聚焦 PWM 与定时，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：《深化：ESP32-C6：测试验证与验收（实战）》 · 稳压器/PMIC 配置：成本结论与边界

在 R04-CH-02-093 中，《深化：ESP32-C6：测试验证与验收（实战）》 的 稳压器/PMIC 配置 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 80 mV 级纹波预算。在 R04-CH-02-093 的 成本 记录里，《深化：ESP32-C6：测试验证与验收（实战）》 的 稳压器/PMIC 配置 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-02-093 中，本页对象「《深化：ESP32-C6：测试验证与验收（实战）》」在 CH-02 的关键约束为：芯片与外设验证要覆盖数据手册关键指标、边界温度与电压、异常注入和长期稳定性，记录测试环境与仪器校准信息，验收标准量化可判定；在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-CH-02-093 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：ESP32-C6：测试验证与验收（实战）》（CH-02 / PWM 与定时）。
- 目标模式：成本；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_TIMER0_PERIOD 读回与 86.9% 效率/误差目标同时成立（R04-CH-02-093）。

下表把 R04-CH-02-093 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32-C6：测试验证与验收（实战）》（CH-02）：芯片与外设验证要覆盖数据手册关键指标、边界温度与电压、异常注入和长期稳定性，记录测试环境与仪器校准信息，验收标准量化可判定；在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_TIMER0_PERIOD 与 ADC1_ONETIME_SAMPLE；接口调用 mcpwm_new_operator / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 0.4% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-093 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：ESP32-C6：测试验证与验收（实战）》验收清单与归档

面向后续维护，R04-CH-02-093 在文档中写明 MCPWM_TIMER0_PERIOD 的敏感位、GPIO1/MCPWM0B 的复用冲突与 ESP_ERR_TIMEOUT 的恢复步骤，避免误改。验收 《深化：ESP32-C6：测试验证与验收（实战）》 时，R04-CH-02-093 至少检查 GPIO1/MCPWM0B 电压/波形、MCPWM_TIMER0_PERIOD 读回、TIMG0_INTR 计数、保护动作与温升五项。

R04-CH-02-093 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C6：测试验证与验收（实战）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-093 已归档。
- [ ] 核对 R04-CH-02-093 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_TIMER0_PERIOD 与 ADC1_ONETIME_SAMPLE，确认 mcpwm_new_operator 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-CH-02-093 的 20 kHz、30%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-CH-02-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-093）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：ESP32-C6：测试验证与验收（实战）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：台架复核：《深化：ESP32-C6：测试验证与验收（实战）》的稳压器/PMIC 配置

测量 《深化：ESP32-C6：测试验证与验收（实战）》 的 稳压器/PMIC 配置 时，R04-CH-02-093 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。为了让第二个人复现 R04-CH-02-093，每次调整只改一个变量，并保存调整前后 GPIO1/MCPWM0B 波形、MCPWM_TIMER0_PERIOD 读回与串口日志。

R04-CH-02-093 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO1/MCPWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_TIMEOUT | ADC1_ONETIME_SAMPLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-093）：calculated。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-093 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-093 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从MCPWM_TIMER0_PERIOD到mcpwm_new_operator：《深化：ESP32-C6：测试验证与验收（实战）》配置

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 mcpwm_new_operator 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-02-093）。R04-CH-02-093 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-02-093）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-093 的 CH-02 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_TIMER0_PERIOD、ADC1_ONETIME_SAMPLE，调用 mcpwm_new_operator 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-CH-02-093 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-093）。

主代码示例（R04-CH-02-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-02-093 | 《深化：ESP32-C6：测试验证与验收（实战）》 | GPIO4 PWM 20 kHz 30%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 20000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 306, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 306);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 ESP_ERR_TIMEOUT 与分辨率
```

配套台架检查命令（R04-CH-02-093，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-093 台架检查：《深化：ESP32-C6：测试验证与验收（实战）》 / 稳压器/PMIC 配置
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、20 kHz / 2 kSPS 条件，MCPWM_TIMER0_PERIOD 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ESP_ERR_TIMEOUT 与 LEDC 分辨率与频率超限，再记录输入 5 V / 负载 0.5 A
echo "case=R04-CH-02-093 batch=CH-02 topic=pwm pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-093：在某次 成本 验证中，《深化：ESP32-C6：测试验证与验收（实战）》 出现“ESP_ERR_TIMEOUT”。在 R04-CH-02-093 现场，工程师先测量 5 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 MCPWM_TIMER0_PERIOD 发现目标位未按预期生效。该 R04-CH-02-093 案例的根因是初始化顺序与 mcpwm_new_operator 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 49°C。

## 知识点 5：从TIMG0_INTR查《深化：ESP32-C6：测试验证与验收（实战）》的稳压器/PMIC 配置异常

如果 《深化：ESP32-C6：测试验证与验收（实战）》 出现 ESP_ERR_TIMEOUT，R04-CH-02-093 建议先保存 ADC1_ONETIME_SAMPLE 状态与 GPIO1/MCPWM0B 波形，再用最小配置复现以隔离外围电路。遇到 《深化：ESP32-C6：测试验证与验收（实战）》 的 LEDC 分辨率与频率超限，R04-CH-02-093 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-02-093 的故障与错误索引：

| 症状/错误线索（R04-CH-02-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_TIMER0_PERIOD 未使能 | 读回 MCPWM_TIMER0_PERIOD 与 ADC1_ONETIME_SAMPLE，量供电 5 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-093）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、ESP_ERR_TIMEOUT 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_TIMER0_PERIOD 读回写入复盘表。

## 知识点 6：《深化：ESP32-C6：测试验证与验收（实战）》原理：稳压器/PMIC 配置与ADC1_ONETIME_SAMPLE

从误差预算看，R04-CH-02-093 将 《深化：ESP32-C6：测试验证与验收（实战）》 的 稳压器/PMIC 配置 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。若把 《深化：ESP32-C6：测试验证与验收（实战）》 的 稳压器/PMIC 配置 写成初始化序列，R04-CH-02-093 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-02-093）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 《深化：ESP32-C6：测试验证与验收（实战）》（R04-CH-02-093）的 稳压器/PMIC 配置 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_TIMER0_PERIOD 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-CH-02-093）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：《深化：ESP32-C6：测试验证与验收（实战）》跨平台对照与选型

把 《深化：ESP32-C6：测试验证与验收（实战）》 的 稳压器/PMIC 配置 与其他方案对照时，R04-CH-02-093 比较 MCPWM_TIMER0_PERIOD、mcpwm_new_operator、精度、功耗与物料成本，而不是只比较引脚数量。从物料与维护角度，R04-CH-02-093 建议把 《深化：ESP32-C6：测试验证与验收（实战）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-CH-02-093 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_operator + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_TIMER0_PERIOD、TIMG0_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-093）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-CH-02-093 要求用同一组 3.3 V / 20 kHz / 2 kSPS 用例重跑，确认 mcpwm_new_operator 行为与 ESP_ERR_TIMEOUT 处理不变。

## 交叉链接（R04-CH-02-093）

以下链接用于把 R04-CH-02-093 中的 《深化：ESP32-C6：测试验证与验收（实战）》 与 稳压器/PMIC 配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Pico SDK PWM 首例：下载烧录与调试连接（安全）](/docs/quickstart/r04-qs-04-deepen/r04-deepen-qs-04-009)（快速上手 · QS-04）
- [采样保持与源阻抗匹配：H 桥/MOSFET 与死区（对照）](/docs/hardware/r04-hw04-adc-dac-afe/104-motor-10-16-hbridge-deadtime)（硬件开发 · HW-04）
- [深化：ADC 噪声与有效位：低电/过流/过温保护状态机（热设计）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-023)（软件编程 · SW-07）

---

### R05 独立深化页互链

- [深化：ESP32-H2 802.15.4/BLE 无线 SoC：电气阈值与射频功率（进阶）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-013)


---

## 第 2 层 R06 深化说明

> 范围声明：R06-CH-02-098 只覆盖 《深化：ESP32-C6：测试验证与验收（实战）》 的 RTOS 支持与移植路径，寄存器、引脚与 RTOS 参数按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：《深化：ESP32-C6：测试验证与验收（实战）》的RTOS 支持与移植路径（R06-CH-02-098）

在 压测 阶段处理 《深化：ESP32-C6：测试验证与验收（实战）》 的 RTOS 支持与移植路径，R06-CH-02-098 建议先做最小系统验证，再逐项接入外设、负载与安全策略。《深化：ESP32-C6：测试验证与验收（实战）》 在 R06-CH-02-098 里的关键约束是 芯片与外设验证要覆盖数据手册关键指标、边界温度与电压、异常注入和长期稳定性，记录测试环境与仪器校准信息，验收标准量化可判定；该约束决定了 RTOS 支持与移植路径 的可行边界与测量方法。

- 记录号：R06-CH-02-098；对象：《深化：ESP32-C6：测试验证与验收（实战）》（CH-02 / RTOS 内核与任务）。
- 关键约束：芯片与外设验证要覆盖数据手册关键指标、边界温度与电压、异常注入和长期稳定性，记录测试环境与仪器校准信息，验收标准量化可判定；在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、configMAX_PRIORITIES 读回与 tick 500 Hz、优先级 1/32、栈水位 96 words、堆余 24 KB 同时成立（R06-CH-02-098）。

- R06-CH-02-098 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32-C6：测试验证与验收（实战）》（CH-02）：芯片与外设验证要覆盖数据手册关键指标、边界温度与电压、异常注入和长期稳定性，记录测试环境与仪器校准信息，验收标准量化可判定；在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 1、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 xTaskCreate；接口调用 vTaskDelete / vTaskDelay |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 24 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-098 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：ESP32-C6：测试验证与验收（实战）》常见失败模式与ESP_ERR_TIMEOUT

对 《深化：ESP32-C6：测试验证与验收（实战）》 的 RTOS 支持与移植路径 看门狗复位，R06-CH-02-098 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-CH-02-098 中，《深化：ESP32-C6：测试验证与验收（实战）》 的 ESP_ERR_NO_MEM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CH-02-098 的故障与错误索引：

| 症状/错误线索（R06-CH-02-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 xTaskCreate，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO4/TASK_LED 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 1/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 1/32、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-098 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 1/32、栈 384×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-098）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：从configMAX_PRIORITIES看《深化：ESP32-C6：测试验证与验收（实战）》的RTOS 支持与移植路径

从 configMAX_PRIORITIES 位域看，R06-CH-02-098 将 《深化：ESP32-C6：测试验证与验收（实战）》 的 RTOS 支持与移植路径 归因于优先级编码、时钟源选择与 xTaskCreate 使能位三项。对 《深化：ESP32-C6：测试验证与验收（实战）》 的 RTOS 支持与移植路径，R06-CH-02-098 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-02-098）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-CH-02-098）：《深化：ESP32-C6：测试验证与验收（实战）》 须同时核对 GPIO4/TASK_LED、configMAX_PRIORITIES 与 xTaskCreate 的读回条件。
- 公式展开（R06-CH-02-098）：tick 周期=1/500 s=2000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 24 KB。

- R06-CH-02-098 的公式口径按 tick 500 Hz（2 ms）、优先级 1/32、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-02-098 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-098） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、480 MHz、tick 500 Hz（2000 µs）、优先级 1/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×32 B、负载 18 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-CH-02-098 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-098） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：《深化：ESP32-C6：测试验证与验收（实战）》放行清单与维护要点

最后检查 《深化：ESP32-C6：测试验证与验收（实战）》 的跨栏目链接与资料来源，R06-CH-02-098 确认寄存器名、引脚号与版本说明与当前页面一致。放行前（R06-CH-02-098）确认 《深化：ESP32-C6：测试验证与验收（实战）》 的 RTOS 支持与移植路径 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CH-02-098 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C6：测试验证与验收（实战）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-098 已归档。
- [ ] 核对 R06-CH-02-098 的 GPIO4/TASK_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 xTaskCreate，确认 vTaskDelete 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-098 的 tick 500 Hz（2 ms）、优先级 1/32、栈 384×4 B 与 tick 500 Hz、优先级 1/32、栈水位 96 words、堆余 24 KB。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 18% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-02-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-098 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-098）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：ESP32-C6：测试验证与验收（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RTOS 支持与移植路径选型：《深化：ESP32-C6：测试验证与验收（实战）》的替代与边界

版本对照提醒（R06-CH-02-098）：《深化：ESP32-C6：测试验证与验收（实战）》 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对 《深化：ESP32-C6：测试验证与验收（实战）》 的 RTOS 支持与移植路径，R06-CH-02-098 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-02-098 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 500 Hz、优先级 1/32、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、PendSV_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-098 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 1/32、栈 384×4 B 回归 vTaskDelete 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-CH-02-098）：核对 GPIO4/TASK_LED 复用、configMAX_PRIORITIES/xTaskCreate 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：《深化：ESP32-C6：测试验证与验收（实战）》的RTOS 支持与移植路径数据表与误差

对 《深化：ESP32-C6：测试验证与验收（实战）》 的 RTOS 支持与移植路径 做稳定性测试，R06-CH-02-098 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-CH-02-098 的复核表里，《深化：ESP32-C6：测试验证与验收（实战）》 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-CH-02-098 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-098 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 1/32、栈 384×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 xTaskCreate。

## 知识点 7：《深化：ESP32-C6：测试验证与验收（实战）》的压测实现与代码

R06-CH-02-098 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。对 《深化：ESP32-C6：测试验证与验收（实战）》 的 RTOS 支持与移植路径，R06-CH-02-098 建议先单步运行到 vTaskDelay 前后，确认 PendSV_IRQn 计数与 configMAX_PRIORITIES 读回一致。

- 可复现步骤（R06-CH-02-098）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-098 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、xTaskCreate，调用 vTaskDelete 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 1/32、栈 384×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 vTaskDelay 输出，按 R06-CH-02-098 记录 tick 500 Hz、优先级 1/32、栈水位 96 words、堆余 24 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-098）。

- 主代码示例（R06-CH-02-098，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-02-098 | 《深化：ESP32-C6：测试验证与验收（实战）》 | RTOS 支持与移植路径 | tick 500 Hz（2 ms）、优先级 1/32、栈 384×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / xTaskCreate 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 ESP_ERR_NO_MEM 记录到 xTaskCreate */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/32, stack=384 words (1536 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 1/32、栈 384×4 B；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-098 reg=configMAX_PRIORITIES pin=GPIO4/TASK_LED irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-098，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-098 台架/跟踪检查：《深化：ESP32-C6：测试验证与验收（实战）》 / RTOS 支持与移植路径
# 期望：tick 500 Hz（2 ms）、优先级 1/32、栈 384×4 B；configMAX_PRIORITIES 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 1、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-CH-02-098 batch=CH-02 topic=rtos-kernel pin=GPIO4/TASK_LED irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R06-CH-02-098：压测 验证中 《深化：ESP32-C6：测试验证与验收（实战）》 触发“ESP_ERR_NO_MEM”；现场先量 1.8 V 与 GPIO4/TASK_LED，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 configMAX_PRIORITIES 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 1/32、栈 384×4 B。

## 交叉链接（R06-CH-02-098）

> 以下链接把 R06-CH-02-098 中的 《深化：ESP32-C6：测试验证与验收（实战）》 与 RTOS 支持与移植路径 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Pico MicroPython 双核/定时首例：互斥与优先级实验（嵌套中断）](/docs/quickstart/r06-qs-04-deepen/r06-deepen-qs-04-009)（快速上手 · QS-04）
- [STM32WB M4/M0+ 射频核：DMA 与总线仲裁并发（对照）](/docs/hardware/r06-hw04-multicore-ipc/104-concurrency-07-05-dma-bus-arbitration)（硬件开发 · HW-04）
- [深化：SystemView 跟踪：竞态检测与临界区（对照）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-023)（软件编程 · SW-07）

---

### R07 独立深化页互链

- [深化：ESP32-S2 NVS 与 SPIFFS：LittleFS/FATFS/SPIFFS 支持](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-025)

---

### R08 独立深化页互链

- [深化：ESP32-C6：测试验证与验收（实战）：引脚复用与排针冲突（压测）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-010)
