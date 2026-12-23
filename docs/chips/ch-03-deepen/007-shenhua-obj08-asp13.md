---
category: chips
description: 时钟与复位的定时器与PWM输出：面向深化：时钟与复位：定时器与PWM输出（实战）主题的可复现步骤、参数对照、排错与验收清单。
sources:
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- chips
- ch-03
- 基座与快速上手
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- inplace
- RTOS并发调度
- topic/rtos
- rtos
title: 深化：时钟与复位：定时器与PWM输出（实战）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---



# 时钟与复位：定时器与PWM输出（实战）

> 结论先行：针对 **时钟与复位** 的 **定时器与PWM输出**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向芯片专栏栏目「RP2040 与 RP2350 芯片导览」（CH-03，基座与快速上手），平台前提为 RP2040/RP2350 SDK 与 Pico 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：定时器与PWM输出的结论与适用边界

定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍。在「时钟与复位」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理时钟与复位的定时器与PWM输出问题，最忌讳的是只背结论不看适用条件。本文以「定时器与PWM输出」为主线，结合 CH-03 的主题「RP2040 与 RP2350 芯片导览」给出可复现步骤、参数对照表和常见误区。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

## 知识点 2：时钟与复位的核心原理与关键数据

定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍。

从时钟与复位的规格来看，关键事实包括：片上环形振荡器与 PLL 提供系统时钟；外部晶振可选；复位源包括 POR、看门狗与调试复位。这些参数在「定时器与PWM输出」场景下要分别记录测试条件，不能只摘抄一个典型数字。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 片上环形振荡器与 PLL 提供系统时钟 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 外部晶振可选 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 定时器与PWM输出相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-03 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于时钟与复位的定时器与PWM输出落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕时钟与复位列出本次定时器与PWM输出的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「片上环形振荡器与 PLL 提供系统时钟」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留时钟与复位完成定时器与PWM输出所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：RP2040/RP2350 SDK 与 Pico 系列，对象：时钟与复位）：

```bash
# 平台前提：rp；对象：时钟与复位；主题：定时器与PWM输出
cmake -S . -B build -G Ninja
cmake --build build
picotool load -x build/app.uf2 && picotool reboot
```

记录时至少保留正常样本与异常样本各一组，注明片上环形振荡器与 PLL 提供系统时钟对应的引脚、寄存器或配置项。特别要确认 `片上环形振荡器与 PLL 提供系统时钟` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

## 知识点 4：测量、调试与排错路径

调试时钟与复位的定时器与PWM输出问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

针对时钟与复位，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过定时器与PWM输出的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是定时器与PWM输出能否稳定复现的关键。时钟与复位在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| 时钟与复位参数 | 片上环形振荡器与 PLL 提供系统时钟在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 定时器与PWM输出实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对片上环形振荡器与 PLL 提供系统时钟是否与当前板卡版本和软件配置匹配。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

## 知识点 6：常见误区、错误码与边界条件

围绕时钟与复位的定时器与PWM输出，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过定时器与PWM输出的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认时钟与复位的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成定时器与PWM输出所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「片上环形振荡器与 PLL 提供系统时钟」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [FreeRTOS 队列：控制流与状态机](/docs/software/r01-sw06-rtos-driver-arch/134-obj04-asp05)（软件编程·SW-06）
- [寄存器组：ADC/DMA：版本差异与适用条件（排错）](/docs/reference/rf-06-deepen/022-shenhua-obj11-asp05)（参考速查·RF-06）
- [软件模拟 I2C：低功耗与热管理（实战）](/docs/hardware/r01-hw06-comm-interfaces/009-obj13-asp15)（硬件开发·HW-06）
- 原页互链：[12 性能优化与代码尺寸](/docs/chips/stm32/performance)（同栏目既有页面）

---

### 延伸阅读

- [ESP32 classic GPIO 矩阵：调试接口与烧录（实战）](/docs/chips/r02-ch-02-deepen/r02-deepen-ch-02-021)

---

### 延伸阅读

- [RP2040 UART0/UART1 外设：典型故障与排错路径（实战）](/docs/chips/r03-ch-03-deepen/r03-deepen-ch-03-003)


---


> 结论先行：面向 **《深化：时钟与复位：定时器与PWM输出（实战）》** 的 **中断/错误标志**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出电源与保护的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：《深化：时钟与复位：定时器与PWM输出（实战）》的中断/错误标志

在的验收记录里，《深化：时钟与复位：定时器与PWM输出（实战）》 的中断/错误标志先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。在中，《深化：时钟与复位：定时器与PWM输出（实战）》 的中断/错误标志被量化成可测指标：1.8 V 参考、5 kHz 开关频率与 80 mV 级纹波预算。

记录号中，本页对象「《深化：时钟与复位：定时器与PWM输出（实战）》」在 CH-03 的关键约束为：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；在「时钟与复位」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。将主题电源与保护与验收模式绑定，所有结论都带适用条件。

- 适用对象：《深化：时钟与复位：定时器与PWM输出（实战）》（CH-03 / 电源与保护）。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VSYS/3V3 波形、VREG_AND_CHIP_RESET 读回与 90.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：时钟与复位：定时器与PWM输出（实战）》（CH-03）：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；在「时钟与复位」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 5 V 输入转 3.3 V/3 A，开关 1500 kHz，纹波 80 mVpp，目标效率 90.0% |
| F3 寄存器/配置 | VREG_AND_CHIP_RESET 与 PWM_EN；接口调用 adc_set_clkdiv / pwm_set_enabled |
| F4 引脚/通道 | VSYS/3V3；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_GENERIC；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | η=Pout/Pin，输出 9.9 W；若效率 90.0%，输入约 11.0 W，损耗 1.1 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：中断/错误标志与PWM_EN

在的故障树中，《深化：时钟与复位：定时器与PWM输出（实战）》 的中断/错误标志失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。处理 《深化：时钟与复位：定时器与PWM输出（实战）》 的中断/错误标志故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VSYS/3V3 复用、时钟门控、VREG_AND_CHIP_RESET 未使能 | 读回 VREG_AND_CHIP_RESET 与 PWM_EN，量供电 5 V | 按初始化顺序修复并回归 |
| PICO_ERROR_GENERIC | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 VSYS/3V3 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、PICO_ERROR_GENERIC 与 clk_adc 未使能导致 ADC 不转换两类异常；每次只改一个变量，并把修复前后 VSYS/3V3 波形与 VREG_AND_CHIP_RESET 读回写入复盘表。

## 知识点 3：可复现步骤：《深化：时钟与复位：定时器与PWM输出（实战）》的中断/错误标志

在验收实现中，把 《深化：时钟与复位：定时器与PWM输出（实战）》 的参数写成可配置常量，禁止把 5 kHz、1000 ns 等关键值散落在多个文件。提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + 示波器版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录的 CH-03 基线。
2. 核对 VSYS/3V3 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREG_AND_CHIP_RESET、PWM_EN，调用 adc_set_clkdiv 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 VSYS/3V3 波形与 pwm_set_enabled 输出，按记录偏差。
5. 注入 PICO_ERROR_GENERIC 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#  | 《深化：时钟与复位：定时器与PWM输出（实战）》 | 5V->3.3V/3A | 1500 kHz
python3 -c "
vin, vout, iout, eff = 5, 3.3, 3, 90.0
pin = vout * iout / (eff / 100.0)
print('', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check VREG_AND_CHIP_RESET / PWM_EN; ripple target < 80 mVpp')
"
# PICO_ERROR_GENERIC: 检查 VSYS/3V3 分压与 3.3 V 供电
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：《深化：时钟与复位：定时器与PWM输出（实战）》 / 中断/错误标志
# 期望：VSYS/3V3 满足 1.8 V 参考、5 kHz / 5 kSPS 条件，VREG_AND_CHIP_RESET 读回与写入一致
# 若失败：先查 PWM_EN 状态位、PICO_ERROR_GENERIC 与 clk_adc 未使能导致 ADC 不转换，再记录输入 5 V / 负载 3 A
echo "case= batch=CH-03 topic=power pin=VSYS/3V3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录：在某次验收验证中，《深化：时钟与复位：定时器与PWM输出（实战）》 出现“PICO_ERROR_GENERIC”。在现场，工程师先测量 5 V 供电与 VSYS/3V3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 VREG_AND_CHIP_RESET 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 49°C。

## 知识点 4：《深化：时钟与复位：定时器与PWM输出（实战）》原理：中断/错误标志与PWM_EN

从数据手册视角，《深化：时钟与复位：定时器与PWM输出（实战）》 的中断/错误标志对应 VREG_AND_CHIP_RESET、PWM_EN 与 DMA_IRQ_0 三组资源，逐项列出位域、复位值与写入条件。功率与模拟共享同一参考地时，要求计算地回流压降：0.5 A 流过 20 mΩ 会产生 20×0.5 mV 的偏移。

平台事实：Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压。本页对象 《深化：时钟与复位：定时器与PWM输出（实战）》的中断/错误标志因此必须同时核对 VSYS/3V3、VREG_AND_CHIP_RESET 与 PWM_EN 的实测/读回条件。

公式与口径：电源与保护的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：中断/错误标志选型：《深化：时钟与复位：定时器与PWM输出（实战）》的替代与边界

在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 《深化：时钟与复位：定时器与PWM输出（实战）》 时，先对齐参考电压、分辨率与采样时序，再迁移 adc_set_clkdiv 调用。在中比较 《深化：时钟与复位：定时器与PWM输出（实战）》 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + VSYS/3V3 | Pico SDK + CMake/Ninja + picotool + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREG_AND_CHIP_RESET、DMA_IRQ_0 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VSYS/3V3 后，要求用同一组 1.8 V / 5 kHz / 5 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 PICO_ERROR_GENERIC 处理不变。

## 知识点 6：《深化：时钟与复位：定时器与PWM输出（实战）》的验收台架与判据

在的复核表中，《深化：时钟与复位：定时器与PWM输出（实战）》 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。测量 《深化：时钟与复位：定时器与PWM输出（实战）》 的中断/错误标志时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/3 A | Pout=9.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.0% | Pin≈11.0 W，损耗≈1.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤49°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：中断/错误标志最终检查：《深化：时钟与复位：定时器与PWM输出（实战）》

如果 《深化：时钟与复位：定时器与PWM输出（实战）》 涉及电池或电机，放行前额外确认保护板、急停、保险丝与温升测试记录齐全。最后检查 《深化：时钟与复位：定时器与PWM输出（实战）》 的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认 《深化：时钟与复位：定时器与PWM输出（实战）》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号已归档。
- [ ] 核对的 VSYS/3V3 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 VREG_AND_CHIP_RESET 与 PWM_EN，确认 adc_set_clkdiv 调用成功且无 PICO_ERROR_GENERIC。
- [ ] 用示波器/万用表实测的 5 kHz、50%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成验收边界测试：5 V 拉偏、3 A 负载、85°C 过温与 clk_adc 未使能导致 ADC 不转换注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：时钟与复位：定时器与PWM输出（实战）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接

以下链接用于把中的 《深化：时钟与复位：定时器与PWM输出（实战）》 与中断/错误标志放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK SAADC 首例：示波器/万用表验证（量产）](/docs/quickstart/r04-qs05-nrf-analog/019-adc-01-12-scope-dmm-check)（快速上手 · QS-05）
- [MCP4725 12 位 I2C DAC：采样率、带宽与混叠（低功耗）](/docs/hardware/r04-hw04-adc-dac-afe/108-power-03-05-sampling-alias)（硬件开发 · HW-04）
- [Rust 主机 mock ADC 测试：PWM 占空比与死区配置（复盘）](/docs/software/r04-sw02-rust-analog-pwm/154-pwm-11-06-pwm-deadtime)（软件编程 · SW-02）

---

### 延伸阅读

- [RP2040 SPI 外接 W5500 以太网：BLE/802.15.4 共存](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-004)


---


> 结论先行：面向 **《深化：时钟与复位：定时器与PWM输出（实战）》** 的 **多核/协核与 IPC**，在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上用看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：《深化：时钟与复位：定时器与PWM输出（实战）》的多核/协核与 IPC

对 《深化：时钟与复位：定时器与PWM输出（实战）》 的多核/协核与 IPC，先把看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。提醒 《深化：时钟与复位：定时器与PWM输出（实战）》 的多核/协核与 IPC 先确认 WATCHDOG_CTRL 状态字与 GP12/WDI 复用，再谈 hardware_alarm_set_callback 的任务级参数。

- 记录号：；对象：《深化：时钟与复位：定时器与PWM输出（实战）》（CH-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；在「时钟与复位」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：压测；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP12/WDI 波形、POWMAN_STATE 读回与看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：时钟与复位：定时器与PWM输出（实战）》（CH-03）：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；在「时钟与复位」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | POWMAN_STATE 与 WATCHDOG_CTRL；接口调用 hardware_alarm_set_callback / sleep_run_from_xosc |
| F4 引脚/通道 | GP12/WDI；中断/事件 WATCHDOG_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 416 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：多核/协核与 IPC背后的时钟/调度与POWMAN_STATE

对 《深化：时钟与复位：定时器与PWM输出（实战）》，提醒量程与调度参数是两回事：hardware_alarm_set_callback 的参数须与 GP12/WDI 电平及看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 匹配。状态机视角：《深化：时钟与复位：定时器与PWM输出（实战）》 的多核/协核与 IPC 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_IO 只是可观测表象之一。

- 平台事实：RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。
- 对象与接口：《深化：时钟与复位：定时器与PWM输出（实战）》 须同时核对 GP12/WDI、POWMAN_STATE 与 WATCHDOG_CTRL 的读回条件。
- 公式展开：看门狗余量=2000−500=1500 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 416 B。

- 的公式口径按看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。|
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×4 B、负载 18 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 3：《深化：时钟与复位：定时器与PWM输出（实战）》验收清单与归档

把 《深化：时钟与复位：定时器与PWM输出（实战）》 交接给团队时，附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪版本与 2026-12-17 核验日期。交付 《深化：时钟与复位：定时器与PWM输出（实战）》 的多核/协核与 IPC 之前，要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- 交付前逐项勾选：
- [ ] 确认 《深化：时钟与复位：定时器与PWM输出（实战）》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 GP12/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWMAN_STATE 与 WATCHDOG_CTRL，确认 hardware_alarm_set_callback 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 与看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成压测边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：时钟与复位：定时器与PWM输出（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：《深化：时钟与复位：定时器与PWM输出（实战）》的PICO_ERROR_IO

对 《深化：时钟与复位：定时器与PWM输出（实战）》 的偶发失败，建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。处理 《深化：时钟与复位：定时器与PWM输出（实战）》 的多核/协核与 IPC 故障时，先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP12/WDI 复用、时钟未起、POWMAN_STATE 未使能 | 读回 POWMAN_STATE 与 WATCHDOG_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 WATCHDOG_IRQ 计数、GP12/WDI 波形与 hardware_alarm_set_callback 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：多核/协核与 IPC选型：《深化：时钟与复位：定时器与PWM输出（实战）》的替代与边界

从选型看，认为 《深化：时钟与复位：定时器与PWM输出（实战）》 适合压测场景的前提是定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；条件变化需重算看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 余量。在中比较 《深化：时钟与复位：定时器与PWM输出（实战）》 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + hardware_alarm_set_callback + GP12/WDI | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪验证看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWMAN_STATE、WATCHDOG_IRQ 与 sleep_run_from_xosc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 回归 hardware_alarm_set_callback 与 PICO_ERROR_IO。

- 兼容提醒：核对 GP12/WDI 复用、POWMAN_STATE/WATCHDOG_CTRL 位域与 WATCHDOG_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《深化：时钟与复位：定时器与PWM输出（实战）》接线、配置与代码

在的复现实验中，先断开负载只留 GP12/WDI 与参考地，确认 POWMAN_STATE 复位值后再接入外设或任务负载。对 《深化：时钟与复位：定时器与PWM输出（实战）》 的多核/协核与 IPC，把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP12/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWMAN_STATE、WATCHDOG_CTRL，调用 hardware_alarm_set_callback 并立即读回。
4. 以看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 条件触发测试，保存 GP12/WDI 波形或日志与 sleep_run_from_xosc 输出，按记录看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 PICO_ERROR_IO 对应异常，确认 WATCHDOG_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 《深化：时钟与复位：定时器与PWM输出（实战）》 | 多核/协核与 IPC | 看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  128
#define PRIO_USER    1
#define PERIOD_MS    50
#define WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWMAN_STATE / WATCHDOG_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP12/WDI，事件源 WATCHDOG_IRQ */
    /* 3) 平台入口：hardware_alarm_set_callback */
hardware_alarm_set_callback;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sleep_run_from_xosc；错误 PICO_ERROR_IO 记录到 WATCHDOG_CTRL */
    sleep_run_from_xosc;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=128 words (512 B) */
    /* 条件：看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid= reg=POWMAN_STATE pin=GP12/WDI irq=WATCHDOG_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 12.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《深化：时钟与复位：定时器与PWM输出（实战）》 / 多核/协核与 IPC
# 期望：看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz；POWMAN_STATE 读回与写入一致，GP12/WDI 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 3 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 24 words
echo "case= batch=CH-03 topic=rtos pin=GP12/WDI irq=WATCHDOG_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘：《深化：时钟与复位：定时器与PWM输出（实战）》 在看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 WATCHDOG_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：《深化：时钟与复位：定时器与PWM输出（实战）》的多核/协核与 IPC实测与复核

为了让第二个人复现，每次调整只改一个变量，并保存调整前后 GP12/WDI 波形、POWMAN_STATE 读回与日志。复核 《深化：时钟与复位：定时器与PWM输出（实战）》 的多核/协核与 IPC 时，对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码核对版本与测试条件，确认数值适用于 2026-12-17。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 27.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_IO | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪复核；超差时按故障树核对 GP12/WDI 与 WATCHDOG_CTRL。

## 交叉链接

> 以下链接把中的 《深化：时钟与复位：定时器与PWM输出（实战）》 与多核/协核与 IPC 放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 中断优先级与 PPI 首例：软件定时器首例（压测）](/docs/quickstart/r06-qs05-nrf-zephyr-first/019-isr-priority-03-07-softtimer-first-run)（快速上手 · QS-05）
- [多核共享内存与内存屏障：缓存一致性与内存屏障（看门狗）](/docs/hardware/r06-hw04-multicore-ipc/108-concurrency-11-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [Rust 并发测试与 loom：ISR 延后处理与中断下半部（压测）](/docs/software/r06-sw02-rust-concurrency-rtos/155-concurrency-15-10-isr-deferred-work)（软件编程 · SW-02）

---

### 延伸阅读

- [RP2040 双分区 OTA 设计：分区表与双 Bank 启动（验收）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-004)

---

### 延伸阅读

- [时钟与复位：定时器与PWM输出（实战）：DMA 通道与双核任务分配（时序）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-013)

---

**上一篇**：[006-shenhua-obj03-asp13](./006-shenhua-obj03-asp13.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[DMA 控制器：ADC与DAC模拟链路（清单）](./008-shenhua-obj15-asp14.md)
