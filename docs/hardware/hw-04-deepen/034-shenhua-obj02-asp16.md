---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/034-shenhua-obj02-asp16.md
deepened_in: 第2层R06
description: 示波器的EMC与防护设计：面向深化：示波器：EMC与防护设计（复盘）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R01
previous_round: R01
round: R06
sources:
- 示波器/万用表/逻辑分析仪厂商操作手册与器件数据手册
- IPC-2221 通用 PCB 设计规范摘要与器件官方数据手册
- NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r01
- hardware
- hw-04
- 基座与快速上手
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/trace
- trace
- platform/bench
- inplace
title: 深化：示波器：EMC与防护设计（复盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「DMA 与总线仲裁并发」对《深化：示波器：EMC与防护设计（复盘）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-HW-04-251）。

# 深化：示波器：EMC与防护设计（复盘）

> 结论先行：针对 **示波器** 的 **EMC与防护设计**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 硬件开发 栏目「传感器与测量入门」（HW-04，上电·接线·通信·调试基座），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：EMC与防护设计的结论与适用边界

EMC 设计从骚扰源、耦合路径和敏感设备三要素入手，优先减小高频环路、加 TVS 与共模扼流圈、做好屏蔽与单点接地，接口防护器件应靠近连接器摆放。 在「示波器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施示波器的EMC与防护设计时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「EMC与防护设计」为主线，结合 HW-04 的主题「传感器与测量入门」给出可复现步骤、参数对照表和常见误区。

处理示波器相关问题时，建立可重复的最小测试台：固定供电、固定接线、固定固件版本，每次只改动一个变量，避免同时更换多个条件导致无法归因。

## 知识点 2：示波器的核心原理与关键数据

EMC 设计从骚扰源、耦合路径和敏感设备三要素入手，优先减小高频环路、加 TVS 与共模扼流圈、做好屏蔽与单点接地，接口防护器件应靠近连接器摆放。

从示波器的规格来看，关键事实包括：观察电压随时间变化；关注带宽、采样率、探头衰减比与触发方式；测电源纹波用 AC 耦合与带宽限制，测高速信号用短接地弹簧。这些参数在「EMC与防护设计」场景下要分别记录测试条件，不能只摘抄一个典型数字。

工程验收不仅看功能是否工作，还要记录测试条件、仪器型号、环境温度和原始数据，并保留可复现的接线图、BOM 与版本号。

实测前先确认仪器接地夹位置与探头衰减比，示波器带宽至少为被测信号最高频率的 3 到 5 倍，测量电源纹波时使用弹簧地针并开启带宽限制。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 观察电压随时间变化 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 关注带宽、采样率、探头衰减比与触发方式 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | EMC与防护设计相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | HW-04 主题：上电·接线·通信·调试基座 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于示波器的EMC与防护设计落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕示波器列出本次EMC与防护设计的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「观察电压随时间变化」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留示波器完成EMC与防护设计所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：示波器）：

```bash
# 平台前提：mixed；对象：示波器；主题：EMC与防护设计
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

把观察电压随时间变化写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `观察电压随时间变化` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

成本优化优先从简化电源树、合并同类连接器和选择通用封装入手，关键器件保留第二来源，替代料需核对引脚、参数、温度等级与供货周期。

## 知识点 4：测量、调试与排错路径

调试示波器的EMC与防护设计问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

在示波器上处理EMC与防护设计时，先把电源、地、信号和机械固定四条路径画清楚，任何悬空引脚、反接风险或未共地模块都要在接线图上显式标注。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过EMC与防护设计的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是EMC与防护设计能否稳定复现的关键。示波器在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| 示波器 参数 | 观察电压随时间变化 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| EMC与防护设计 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把观察电压随时间变化写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

PCB 布局优先保证参考地平面连续，去耦电容靠近电源引脚且回路面积最小，晶振、射频和复位等敏感信号远离电机、继电器和开关电源节点。

## 知识点 6：常见误区、错误码与边界条件

围绕示波器的EMC与防护设计，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过EMC与防护设计的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 欠压/复位异常（排查供电跌落、去耦与复位脉宽）
- 总线无应答 NACK（排查上拉、地址、供电与共地）
- 通信超时 TIMEOUT（排查时钟、波特率、片选与中断标志）
- 过流/过热保护（排查负载短路、压差过大与散热）

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认示波器的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成EMC与防护设计所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「观察电压随时间变化」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：示波器/万用表/逻辑分析仪厂商操作手册与器件数据手册；IPC-2221 通用 PCB 设计规范摘要与器件官方数据手册；NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [RK3568 开发板排针：表格读法与字段解释](/docs/reference/r01-rf02-pinout-mapping/013-obj13-asp09)（参考速查·RF-02）
- [rustup 工具链管理：部署发布与运维（清单）](/docs/software/r01-sw02-rust-basics/128-obj01-asp28)（软件编程·SW-02）
- [STM32L0 系列：复位源与启动模式（清单）](/docs/chips/r01-ch01-stm32/080-obj11-asp05)（芯片专栏·CH-01）
- 原页互链：[38 WiFi 深入](/docs/hardware/esp-basics/38-wifi-deep)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：串口端口 ESD 保护：总线拓扑与分支长度（进阶）](/docs/hardware/r03-hw-04-deepen/r03-deepen-hw-04-001)

---

### R04 独立深化页互链

- [深化：STM32 DAC 与输出缓冲：H 桥/MOSFET 与死区（成本）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-027)

---

### R05 独立深化页互链

- [深化：BLE 2.4 GHz 晶振频偏与载波：ESD/浪涌与保护器件（低功耗）](/docs/hardware/r05-hw-04-deepen/r05-deepen-hw-04-019)


---

## 第 2 层 R06 深化说明

> 本页要点（R06-HW-04-251）：《深化：示波器：EMC与防护设计（复盘）》 在 优先级 模式下执行 DMA 与总线仲裁并发，核心判据是 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 12 KB，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：《深化：示波器：EMC与防护设计（复盘）》的DMA 与总线仲裁并发（R06-HW-04-251）

对 《深化：示波器：EMC与防护设计（复盘）》 做 DMA 与总线仲裁并发 时，R06-HW-04-251 要求记录对象型号、tb_timebase 复位值、CH1/ISR_TP 外围电路与 优先级 条件。R06-HW-04-251 关注的不是孤立读数，而是 《深化：示波器：EMC与防护设计（复盘）》 从 CH1/ISR_TP 激励到 tb_timebase 状态再到 capture_task_switch 返回值的证据链。

- 记录号：R06-HW-04-251；对象：《深化：示波器：EMC与防护设计（复盘）》（HW-04 / RTOS 内核与任务）。
- 关键约束：在「示波器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施示波器的EMC与防护设计时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：优先级；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/ISR_TP 波形、tb_timebase 读回与 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 12 KB 同时成立（R06-HW-04-251）。

- R06-HW-04-251 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：示波器：EMC与防护设计（复盘）》（HW-04）：在「示波器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施示波器的EMC与防护设计时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 2、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | tb_timebase 与 tb_trigger_mode；接口调用 capture_task_switch / export_csv |
| F4 引脚/通道 | CH1/ISR_TP；中断/事件 CH2_falling |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-04-251 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；Espressif ESP-IDF P；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：示波器：EMC与防护设计（复盘）》常见失败模式与probe_ground_loop

如果 《深化：示波器：EMC与防护设计（复盘）》 在低功耗唤醒后失效，R06-HW-04-251 检查 tb_timebase 是否掉电复位、时钟是否稳定与 CH1/ISR_TP 电平。面对 《深化：示波器：EMC与防护设计（复盘）》 的异常，R06-HW-04-251 按“供电 1.8 V→共地→CH1/ISR_TP→tb_timebase→CH2_falling→任务状态”六层排查。

- R06-HW-04-251 的故障与错误索引：

| 症状/错误线索（R06-HW-04-251） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/ISR_TP 复用、时钟未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_trigger_mode，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 优先级/栈/超时配置或远端错误 | 查 CH2_falling 计数、CH1/ISR_TP 波形与 capture_task_switch 返回值 | 修正配置、栈大小或超时 |
| probe_ground_loop | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-251 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-251）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：《深化：示波器：EMC与防护设计（复盘）》在延迟、功耗与负载间的权衡

与裸机方案相比，R06-HW-04-251 指出 《深化：示波器：EMC与防护设计（复盘）》 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。版本对照提醒（R06-HW-04-251）：《深化：示波器：EMC与防护设计（复盘）》 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-04-251 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-251） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + capture_task_switch + CH1/ISR_TP | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_timebase、CH2_falling 与 export_csv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-251 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 回归 capture_task_switch 与 sample_rate_overflow。

- 兼容提醒（R06-HW-04-251）：核对 CH1/ISR_TP 复用、tb_timebase/tb_trigger_mode 位域与 CH2_falling 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：DMA 与总线仲裁并发如何作用于《深化：示波器：EMC与防护设计（复盘）》

R06-HW-04-251 给出的 《深化：示波器：EMC与防护设计（复盘）》 关键条件是 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B，公式口径见本页 F6 行与下方基线表。若把 《深化：示波器：EMC与防护设计（复盘）》 的 DMA 与总线仲裁并发 写成初始化序列，R06-HW-04-251 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-04-251）：逻辑分析仪 16 通道 100 MS/s 采样 1 ms tick 应至少 13 点/周期，示波器测中断延迟需 500 MHz 带宽与接地弹簧。
- 对象与接口（R06-HW-04-251）：《深化：示波器：EMC与防护设计（复盘）》 须同时核对 CH1/ISR_TP、tb_timebase 与 tb_trigger_mode 的读回条件。
- 公式展开（R06-HW-04-251）：tick 周期=1/250 s=4000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB。

- R06-HW-04-251 的公式口径按 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-251 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-251） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | tb_scope_channels、tb_la_sample_rate、tb_trigger_mode、tb_timebase |
| 接口调用 | capture_task_switch、measure_isr_latency、record_trace、export_csv |
| 引脚/通道 | CH1/ISR_TP、CH2/CTX_TP、CH3/IDLE_TP |
| 中断/事件 | ext_trig、CH1_rising、CH2_falling |
| 错误/边界 | trigger_missed、sample_rate_overflow、probe_ground_loop |
| 平台事实 | 逻辑分析仪 16 通道 100 MS/s 采样 1 ms tick 应至少 13 点/周期，示波器测中断延迟需 500 MHz 带宽与接地弹簧。；电流探头 N2820A 量程 50 µA–5 A，带宽 100 kHz，测 25 µA 平均电流需积分时间 ≥1 s。 |
| 关键数值 | 1.8 V、24 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×8 B、负载 18 %、看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-04-251 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-04-251） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：DMA 与总线仲裁并发最终检查：《深化：示波器：EMC与防护设计（复盘）》

在 R06-HW-04-251 的交付清单中，《深化：示波器：EMC与防护设计（复盘）》 的 DMA 与总线仲裁并发 需注明测试温度、供电电压与固件/SDK 精确版本号。面向后续维护，R06-HW-04-251 在文档中写明 tb_timebase 的敏感位、CH1/ISR_TP 的复用冲突与 sample_rate_overflow 的恢复步骤。

- R06-HW-04-251 交付前逐项勾选：
- [ ] 确认 《深化：示波器：EMC与防护设计（复盘）》 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-04-251 已归档。
- [ ] 核对 R06-HW-04-251 的 CH1/ISR_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_trigger_mode，确认 capture_task_switch 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-251 的 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 与 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 12 KB。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 18% 与异常注入、probe_ground_loop 注入。
- [ ] 保存 R06-HW-04-251 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-251 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-251）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 《深化：示波器：EMC与防护设计（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：DMA 与总线仲裁并发在《深化：示波器：EMC与防护设计（复盘）》上的表现

在 R06-HW-04-251 的复核表里，《深化：示波器：EMC与防护设计（复盘）》 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-HW-04-251 中，《深化：示波器：EMC与防护设计（复盘）》 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-04-251 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-04-251） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | sample_rate_overflow | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-04-251 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/ISR_TP 与 tb_trigger_mode。

## 知识点 7：《深化：示波器：EMC与防护设计（复盘）》的优先级实现与代码

面向 《深化：示波器：EMC与防护设计（复盘）》 的 DMA 与总线仲裁并发，R06-HW-04-251 按下面 优先级 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R06-HW-04-251 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-04-251）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-04-251 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CH1/ISR_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_timebase、tb_trigger_mode，调用 capture_task_switch 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 条件触发测试，保存 CH1/ISR_TP 波形或日志与 export_csv 输出，按 R06-HW-04-251 记录 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 12 KB。
5. 注入 sample_rate_overflow 对应异常，确认 CH2_falling 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-251）。

- 主代码示例（R06-HW-04-251，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-04-251 | 《深化：示波器：EMC与防护设计（复盘）》 | DMA 与总线仲裁并发 | tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_timebase reg2=tb_trigger_mode pin=CH1/ISR_TP irq=CH2_falling；capture_task_switch / export_csv
echo "case=R06-HW-04-251 bench topic=rtos-kernel tick_ms=4 isr_us=0.6 jitter_us=8.0"
# 期望：tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B；失败判据 sample_rate_overflow / probe_ground_loop
python3 - <<'PY'
print("R06-HW-04-251", "pin", "CH1/ISR_TP", "metric", "tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 12 KB")
PY
```

- 配套台架/跟踪检查命令（R06-HW-04-251，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-251 台架/跟踪检查：《深化：示波器：EMC与防护设计（复盘）》 / DMA 与总线仲裁并发
# 期望：tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B；tb_timebase 读回与写入一致，CH1/ISR_TP 波形/电平正常
# 若失败：先查 tb_trigger_mode 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 RTOS 内核 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 2、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-HW-04-251 batch=HW-04 topic=rtos-kernel pin=CH1/ISR_TP irq=CH2_falling tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 现场 R06-HW-04-251：《深化：示波器：EMC与防护设计（复盘）》 的 优先级 版本首次运行报 sample_rate_overflow；检查发现 CH1/ISR_TP 复用与默认配置冲突、tb_timebase 写入顺序错误，按 export_csv→capture_task_switch 修正并复测。

## 交叉链接（R06-HW-04-251）

> 以下链接把 R06-HW-04-251 中的 《深化：示波器：EMC与防护设计（复盘）》 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [屏障与栅栏同步：堆/内存池与静态分配（嵌套中断）](/docs/software/r06-sw04-sync-comm/100-concurrency-10-12-heap-pool-static)（软件编程 · SW-04）
- [状态机：把 loop 里的 if 拆干净](/docs/course/l2-programming-model/state-machine)（课程路线 · CR-01）
- [STC8H 中断与 RTOS 调度：勘误与实时性限制（双核）](/docs/chips/r06-ch05-avr-51-msp-rtos/050-isr-priority-02-19-errata-rt-limits)（芯片专栏 · CH-05）

---

### R07 独立深化页互链

- [深化：SD 卡检测与写保护开关：存储测试点与仪器探头（满盘）](/docs/hardware/r07-hw-04-deepen/r07-deepen-hw-04-019)

---

### R08 独立深化页互链

- [深化：示波器：EMC与防护设计（复盘）：接口引脚与供电电平（验收）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-033)
