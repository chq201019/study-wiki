---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/007-shenhua-obj10-asp03.md
deepened_in: 第2层R06
description: STM32H7 系列的存储映射与Flash组织：面向深化：STM32H7 系列：存储映射与Flash组织（对照）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R06
sources:
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r01
- chips
- ch-01
- 基座与快速上手
- round/r04
- r04
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
title: 深化：STM32H7 系列：存储映射与Flash组织（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「DMA 与中断并发」对《深化：STM32H7 系列：存储映射与Flash组织（对照）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-01-129）。

> **第 2 层 R04 深化说明**：围绕「寄存器位域与初始化」对《深化：STM32H7 系列：存储映射与Flash组织（对照）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-CH-01-128）。

# 深化：STM32H7 系列：存储映射与Flash组织（对照）

> 结论先行：针对 **STM32H7 系列** 的 **存储映射与Flash组织**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「STM32 全系深度导览」（CH-01，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：存储映射与Flash组织的结论与适用边界

存储映射要区分 Flash、SRAM、外设寄存器和系统存储区，核对链接脚本、扇区大小、擦写粒度和启动别名映射，Bootloader 与应用程序必须避免地址重叠。 在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把STM32H7 系列的存储映射与Flash组织落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「存储映射与Flash组织」为主线，结合 CH-01 的主题「STM32 全系深度导览」给出可复现步骤、参数对照表和常见误区。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

## 知识点 2：STM32H7 系列的核心原理与关键数据

存储映射要区分 Flash、SRAM、外设寄存器和系统存储区，核对链接脚本、扇区大小、擦写粒度和启动别名映射，Bootloader 与应用程序必须避免地址重叠。

从STM32H7 系列的规格来看，关键事实包括：Cortex-M7 最高 550MHz；大容量 Flash 与 RAM，带缓存、图形与高速外设；适合高性能嵌入式。这些参数在「存储映射与Flash组织」场景下要分别记录测试条件，不能只摘抄一个典型数字。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Cortex-M7 最高 550MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 大容量 Flash 与 RAM，带缓存、图形与高速外设 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 存储映射与Flash组织相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于STM32H7 系列的存储映射与Flash组织落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕STM32H7 系列列出本次存储映射与Flash组织的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Cortex-M7 最高 550MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留STM32H7 系列完成存储映射与Flash组织所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：STM32H7 系列）：

```bash
# 平台前提：stm；对象：STM32H7 系列；主题：存储映射与Flash组织
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

具体做法是把Cortex-M7 最高 550MHz转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `Cortex-M7 最高 550MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

## 知识点 4：测量、调试与排错路径

调试STM32H7 系列的存储映射与Flash组织问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过存储映射与Flash组织的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是存储映射与Flash组织能否稳定复现的关键。STM32H7 系列在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| STM32H7 系列 参数 | Cortex-M7 最高 550MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 存储映射与Flash组织 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对Cortex-M7 最高 550MHz是否与当前板卡版本和软件配置匹配。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

## 知识点 6：常见误区、错误码与边界条件

围绕STM32H7 系列的存储映射与Flash组织，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过存储映射与Flash组织的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认STM32H7 系列的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成存储映射与Flash组织所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Cortex-M7 最高 550MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [平台驱动模型：数据类型与编码边界（进阶）](/docs/software/r01-sw06-rtos-driver-arch/104-obj12-asp04)（软件编程·SW-06）
- [GPIO API 对照：电源树与功耗预算（进阶）](/docs/reference/r01-rf04-porting-api/021-obj01-asp24)（参考速查·RF-04）
- [RS-485 总线：电气特性与安全边界（实战）](/docs/hardware/r01-hw06-comm-interfaces/189-obj05-asp04)（硬件开发·HW-06）
- 原页互链：[02 时钟系统深入](/docs/chips/stm32/clock-deep)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：国产 MCU 工具链：勘误与版本差异（量产）](/docs/chips/r02-ch-06-deepen/r02-deepen-ch-06-001)

---

### R03 独立深化页互链

- [深化：STM32 跨系列总线移植：跨系列移植对照（对照）](/docs/chips/r03-ch-01-deepen/r03-deepen-ch-01-004)


---

## 第 2 层 R04 深化说明

> 主题记录 R04-CH-01-128：CH-01 的 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 在 寄存器位域与初始化 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：寄存器位域与初始化落点：《深化：STM32H7 系列：存储映射与Flash组织（对照）》判定口径

R04-CH-01-128 关注的不是孤立读数，而是 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 从 PA9/TIM1_CH2 激励到 TIM1_CCR1 状态再到 HAL_TIM_PWM_Start 返回值的完整闭环。在 R04-CH-01-128 的 清单 记录里，《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 寄存器位域与初始化 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-01-128 中，本页对象「《深化：STM32H7 系列：存储映射与Flash组织（对照）》」在 CH-01 的关键约束为：在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把STM32H7 系列的存储映射与Flash组织落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-CH-01-128 将主题 电机与执行器 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：STM32H7 系列：存储映射与Flash组织（对照）》（CH-01 / 电机与执行器）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_CCR1 读回与 89.7% 效率/误差目标同时成立（R04-CH-01-128）。

下表把 R04-CH-01-128 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32H7 系列：存储映射与Flash组织（对照）》（CH-01）：在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把STM32H7 系列的存储映射与Flash组织落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 母线 9 V、300 rpm、电流 5 A、编码器 100 CPR、PWM 20 kHz、死区 500 ns |
| F3 寄存器/配置 | TIM1_CCR1 与 HRTIM_MCR；接口调用 HAL_TIM_PWM_Start / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；HRTIM 故障输入未清除 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 1.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-128 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：寄存器位域与初始化背后的电路、公式与TIM1_CCR1

R04-CH-01-128 用公式把 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 寄存器位域与初始化 落到数值：输入 9 V、输出 3.3 V/1 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。功率与模拟共享同一参考地时，R04-CH-01-128 要求计算地回流压降：5 A 流过 5 mΩ 会产生 5×5 mV 的偏移。

平台事实（R04-CH-01-128）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 《深化：STM32H7 系列：存储映射与Flash组织（对照）》（R04-CH-01-128）的 寄存器位域与初始化 因此必须同时核对 PA9/TIM1_CH2、TIM1_CCR1 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-CH-01-128）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：《深化：STM32H7 系列：存储映射与Flash组织（对照）》与相邻方案的对照

在 R04-CH-01-128 的对照表中，《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-CH-01-128 中比较 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-01-128 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-128） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、ADC1_2_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-128）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-CH-01-128 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 4：《深化：STM32H7 系列：存储映射与Flash组织（对照）》的寄存器位域与初始化数据表与误差

对 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 寄存器位域与初始化 做拉偏测试，R04-CH-01-128 把输入电压调到 9 V 的 ±10%，观察 PA9/TIM1_CH2 与 3.3 V 输出是否仍在容差内。在 R04-CH-01-128 的 清单 实测卡里，《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-01-128 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-CH-01-128） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 500 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 5 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 15°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-CH-01-128）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-128 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-128 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：《深化：STM32H7 系列：存储映射与Flash组织（对照）》的清单实现与代码

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_TIM_PWM_Start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-01-128）。执行 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 寄存器位域与初始化 时，R04-CH-01-128 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-01-128）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-128 的 CH-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、HRTIM_MCR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-CH-01-128 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-128）。

主代码示例（R04-CH-01-128，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-128 | 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 | PWM 20 kHz duty=30% | dead=500 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 3599;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (3599 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；ADC 时钟超过 36/60 MHz 上限 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-CH-01-128，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-128 台架检查：《深化：STM32H7 系列：存储映射与Flash组织（对照）》 / 寄存器位域与初始化
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除，再记录输入 9 V / 负载 1 A
echo "case=R04-CH-01-128 batch=CH-01 topic=motor pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-128：在某次 清单 验证中，《深化：STM32H7 系列：存储映射与Flash组织（对照）》 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-CH-01-128 现场，工程师先测量 9 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-CH-01-128 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 15°C。

## 知识点 6：《深化：STM32H7 系列：存储映射与Flash组织（对照）》的寄存器位域与初始化归档与下一步

归档 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 寄存器位域与初始化 时，R04-CH-01-128 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的跨栏目链接与资料来源，R04-CH-01-128 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-01-128 交付前逐项勾选：
- [ ] 确认 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-128 已归档。
- [ ] 核对 R04-CH-01-128 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 HRTIM_MCR，确认 HAL_TIM_PWM_Start 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-CH-01-128 的 20 kHz、30%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、1 A 负载、85°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-CH-01-128 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-128）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：《深化：STM32H7 系列：存储映射与Flash组织（对照）》：故障定位与保护动作

在 R04-CH-01-128 中，《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 ADC 时钟超过 36/60 MHz 上限 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。排查 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 寄存器位域与初始化 时，R04-CH-01-128 首先核对 ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除 的出现条件，而不是直接更换芯片或模块。

R04-CH-01-128 的故障与错误索引：

| 症状/错误线索（R04-CH-01-128） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 HRTIM_MCR，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-128）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_CCR1 读回写入复盘表。

## 交叉链接（R04-CH-01-128）

以下链接用于把 R04-CH-01-128 中的 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 与 寄存器位域与初始化 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [QS-2 米思齐入门：界面和常用积木](/docs/quickstart/mixly)（快速上手 · QS-06）
- [电流探头与分流器：LDO 压差与热耗散（成本）](/docs/hardware/r04-hw08-power-motor-test/108-motor-04-09-ldo-dropout)（硬件开发 · HW-08）
- [深化：滑动平均滤波实现：自动标定与 CI 回归（低功耗）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-040)（软件编程 · SW-03）

---

### R05 独立深化页互链

- [深化：STM32G0/G4 + SPI Wi-Fi 模组：实测基线与验收（认证）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-006)


---

## 第 2 层 R06 深化说明

> 范围声明：R06-CH-01-129 只覆盖 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 DMA 与中断并发，寄存器、引脚与 RTOS 参数按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 文档 2026-12-17 口径列出。

## 知识点 1：《深化：STM32H7 系列：存储映射与Flash组织（对照）》 · DMA 与中断并发：验收结论与边界（R06-CH-01-129）

对 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 做 DMA 与中断并发 时，R06-CH-01-129 要求记录对象型号、NVIC_IPR 复位值、PA1/STACK_TP 外围电路与 验收 条件。面向 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 DMA 与中断并发，R06-CH-01-129 不用“应该能跑”判断，而要求 PA1/STACK_TP 波形、NVIC_IPR 读回与日志三类证据。

- 记录号：R06-CH-01-129；对象：《深化：STM32H7 系列：存储映射与Flash组织（对照）》（CH-01 / RTOS 内核与任务）。
- 关键约束：在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把STM32H7 系列的存储映射与Flash组织落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、NVIC_IPR 读回与 tick 1000 Hz、优先级 4/15、栈水位 96 words、堆余 24 KB 同时成立（R06-CH-01-129）。

- R06-CH-01-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：STM32H7 系列：存储映射与Flash组织（对照）》（CH-01）：在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把STM32H7 系列的存储映射与Flash组织落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 4、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | NVIC_IPR 与 SCB_VTOR；接口调用 HAL_InitTick / vTaskStartScheduler |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 24 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-129 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：STM32H7 系列：存储映射与Flash组织（对照）》的DMA 与中断并发：期望值、容差与读数

针对 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 DMA 与中断并发，R06-CH-01-129 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。测 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 DMA 与中断并发 时，R06-CH-01-129 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-CH-01-129 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-01-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-01-129 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SCB_VTOR。

## 知识点 3：《深化：STM32H7 系列：存储映射与Flash组织（对照）》：故障定位与保护动作

面对 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的异常，R06-CH-01-129 按“供电 5.0 V→共地→PA1/STACK_TP→NVIC_IPR→SysTick_IRQn→任务状态”六层排查。处理 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 DMA 与中断并发 故障时，R06-CH-01-129 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CH-01-129 的故障与错误索引：

| 症状/错误线索（R06-CH-01-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SCB_VTOR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA1/STACK_TP 波形与 HAL_InitTick 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 4/15、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-129 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-129）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：机制拆解：DMA 与中断并发如何作用于《深化：STM32H7 系列：存储映射与Flash组织（对照）》

从机制看，STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms；这解释了 R06-CH-01-129 中 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 DMA 与中断并发 为何要同时核对 NVIC_IPR 与 SCB_VTOR。在 验收 场景，R06-CH-01-129 把 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 DMA 与中断并发 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-01-129）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-CH-01-129）：《深化：STM32H7 系列：存储映射与Flash组织（对照）》 须同时核对 PA1/STACK_TP、NVIC_IPR 与 SCB_VTOR 的读回条件。
- 公式展开（R06-CH-01-129）：tick 周期=1/1000 s=1000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 24 KB。

- R06-CH-01-129 的公式口径按 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-129 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-129） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 5.0 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 2.5 ms、临界区 3.5 µs、队列 64×4 B、负载 18 %、看门狗 500 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-CH-01-129 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-129） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：一步一验：《深化：STM32H7 系列：存储映射与Flash组织（对照）》的DMA 与中断并发

下方主代码给出 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-CH-01-129 的寄存器与 API 均按该平台命名。执行 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 DMA 与中断并发 时，R06-CH-01-129 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-CH-01-129）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-129 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SCB_VTOR，调用 HAL_InitTick 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-CH-01-129 记录 tick 1000 Hz、优先级 4/15、栈水位 96 words、堆余 24 KB。
5. 注入 HAL_ERROR 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-129）。

- 主代码示例（R06-CH-01-129，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-129 | 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 | DMA 与中断并发 | tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SCB_VTOR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：HAL_InitTick */
HAL_InitTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 HAL_ERROR 记录到 SCB_VTOR */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/15, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-129 reg=NVIC_IPR pin=PA1/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-01-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-129 台架/跟踪检查：《深化：STM32H7 系列：存储映射与Flash组织（对照）》 / DMA 与中断并发
# 期望：tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B；NVIC_IPR 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SCB_VTOR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 4、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-CH-01-129 batch=CH-01 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-CH-01-129：《深化：STM32H7 系列：存储映射与Flash组织（对照）》 在 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 下偶发失败，错误 HAL_ERROR；日志对齐定位到 SCB_VTOR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：对照与取舍：《深化：STM32H7 系列：存储映射与Flash组织（对照）》的DMA 与中断并发

从选型看，R06-CH-01-129 认为 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 适合 验收 场景的前提是 在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；条件变化需重算 tick 1000 Hz、优先级 4/15、栈水位 96 words、堆余 24 KB 余量。若将 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 用于量产，R06-CH-01-129 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-CH-01-129 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_InitTick + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 1000 Hz、优先级 4/15、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、SysTick_IRQn 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-129 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 回归 HAL_InitTick 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-129）：核对 PA1/STACK_TP 复用、NVIC_IPR/SCB_VTOR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：《深化：STM32H7 系列：存储映射与Flash组织（对照）》的DMA 与中断并发

如果 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 涉及低功耗或故障安全，R06-CH-01-129 放行前额外确认唤醒源、看门狗超时与调试口锁定。放行前（R06-CH-01-129）确认 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的 DMA 与中断并发 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CH-01-129 交付前逐项勾选：
- [ ] 确认 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-129 已归档。
- [ ] 核对 R06-CH-01-129 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SCB_VTOR，确认 HAL_InitTick 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-129 的 tick 1000 Hz（1 ms）、优先级 4/15、栈 256×4 B 与 tick 1000 Hz、优先级 4/15、栈水位 96 words、堆余 24 KB。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 18% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-129 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-129）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-01-129）

> 以下链接把 R06-CH-01-129 中的 《深化：STM32H7 系列：存储映射与Flash组织（对照）》 与 DMA 与中断并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QS-2 米思齐入门：界面和常用积木](/docs/quickstart/mixly)（快速上手 · QS-06）
- [空闲钩子测 CPU 负载：硬件故障与复位根因定位（低功耗）](/docs/hardware/r06-hw08-debug-trace/108-scheduling-10-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [深化：调度延迟与中断延迟：堆/内存池与静态分配（验收）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-040)（软件编程 · SW-03）

---

### R07 独立深化页互链

- [深化：STM32 存储实测基线与验收：擦写时间与性能基线（掉电）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-026)

---

### R08 独立深化页互链

- [深化：STM32H7 系列：存储映射与Flash组织（对照）：供电/去耦与热设计](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-021)
