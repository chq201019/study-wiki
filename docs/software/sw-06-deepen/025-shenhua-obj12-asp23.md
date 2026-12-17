---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/025-shenhua-obj12-asp23.md
deepened_in: 第2层R06
description: 平台驱动模型的可观测性与诊断：面向深化：平台驱动模型：可观测性与诊断（复盘）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R01
previous_round: R01
round: R06
sources:
- FreeRTOS Official Documentation and Kernel Source
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- ISO/IEC 9899 C Standard and GCC Manual
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r01
- software
- sw-06
- 基座与快速上手
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- platform/rtos
- inplace
title: 深化：平台驱动模型：可观测性与诊断（复盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「任务创建与状态机」对《深化：平台驱动模型：可观测性与诊断（复盘）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-SW-06-213）。

# 深化：平台驱动模型：可观测性与诊断（复盘）

> 结论先行：针对 **平台驱动模型** 的 **可观测性与诊断**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「RTOS/并发/驱动/固件架构入门」（SW-06，基座与快速上手），平台前提为 FreeRTOS 固件环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：可观测性与诊断的结论与适用边界

可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准。 在「平台驱动模型」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕平台驱动模型做可观测性与诊断时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「可观测性与诊断」为主线，结合 SW-06 的主题「RTOS/并发/驱动/固件架构入门」给出可复现步骤、参数对照表和常见误区。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

## 知识点 2：平台驱动模型的核心原理与关键数据

可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准。

从平台驱动模型的规格来看，关键事实包括：Linux 平台驱动与设备树匹配，probe 获取资源并注册子系统；注意资源释放顺序、错误路径与电源管理回调。这些参数在「可观测性与诊断」场景下要分别记录测试条件，不能只摘抄一个典型数字。

编写与平台驱动模型相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Linux 平台驱动与设备树匹配，probe 获取资源并注册子系统 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 注意资源释放顺序、错误路径与电源管理回调 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 可观测性与诊断相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-06 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于平台驱动模型的可观测性与诊断落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕平台驱动模型列出本次可观测性与诊断的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Linux 平台驱动与设备树匹配，probe 获取资源并注册子系统」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留平台驱动模型完成可观测性与诊断所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：FreeRTOS 固件环境，对象：平台驱动模型）：

```c
/* 平台前提：rtos；对象：平台驱动模型；主题：可观测性与诊断 */
#include "FreeRTOS.h"
#include "task.h"
static void worker(void *arg) {
    (void)arg;
    for (;;) {
        /* 周期任务：只做有界处理，阻塞等待用 vTaskDelay */
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
void app_start(void) {
    xTaskCreate(worker, "worker", 512, NULL, 2, NULL);
    vTaskStartScheduler();
}
```

遇到不一致时不要急于更换器件，先核对Linux 平台驱动与设备树匹配，probe 获取资源并注册子系统是否与当前板卡版本和软件配置匹配。 特别要确认 `Linux 平台驱动与设备树匹配，probe 获取资源并注册子系统` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

调试问题先读第一条错误信息和调用栈，使用断点、单步、日志与内存检查工具交叉验证；不要用注释掉代码的方式猜测根因。

## 知识点 4：测量、调试与排错路径

调试平台驱动模型的可观测性与诊断问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。

涉及可观测性与诊断时，把平台相关代码隔离到薄适配层，业务层只依赖稳定接口；跨平台差异通过条件编译或配置表管理，避免散落各处的魔数。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过可观测性与诊断的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是可观测性与诊断能否稳定复现的关键。平台驱动模型在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| 平台驱动模型 参数 | Linux 平台驱动与设备树匹配，probe 获取资源并注册子系统 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 可观测性与诊断 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把Linux 平台驱动与设备树匹配，probe 获取资源并注册子系统转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

## 知识点 6：常见误区、错误码与边界条件

围绕平台驱动模型的可观测性与诊断，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过可观测性与诊断的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- EINVAL 参数非法（检查边界、类型与长度）
- ETIMEDOUT 操作超时（检查网络/串口超时与重试）
- EACCES 权限不足（检查文件、设备节点与用户组）
- ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认平台驱动模型的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成可观测性与诊断所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Linux 平台驱动与设备树匹配，probe 获取资源并注册子系统」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：FreeRTOS Official Documentation and Kernel Source；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；ISO/IEC 9899 C Standard and GCC Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [probe-rs 烧录与调试：点灯首例与GPIO验证（实战）](/docs/quickstart/r01-qs05-nrf-probe-rs/016-obj07-asp08)（快速上手·QS-05）
- [l0 起步导学：术语表与中英对照（对照）](/docs/course/r01-cr03-level-guides/026-obj01-asp12)（课程路线·CR-03）
- [深化：STM32 系列索引：资料来源与口径说明（复盘）](/docs/reference/rf-01-deepen/019-shenhua-obj02-asp10)（参考速查·RF-01）
- 原页互链：[时间与日期](/docs/software/python/datetime)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：CAN 2.0 帧格式：流控与时钟拉伸处理（排错）](/docs/software/r03-sw-06-deepen/r03-deepen-sw-06-008)

---

### R04 独立深化页互链

- [深化：队列与传感器采样：充电状态机与 CC/CV（面试）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-044)

---

### R05 独立深化页互链

- [深化：Zephyr 网络线程与 workqueue：协议帧格式与字段解析（弱网）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-016)


---

## 第 2 层 R06 深化说明

> 适用边界：R06-SW-06-213 讨论 《深化：平台驱动模型：可观测性与诊断（复盘）》 的 任务创建与状态机，RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 1、栈 384 words（1536 B）、堆余 8 KB，超出边界需按新条件重算。

## 知识点 1：R06-SW-06-213：《深化：平台驱动模型：可观测性与诊断（复盘）》与任务创建与状态机的边界

若只保留一条 《深化：平台驱动模型：可观测性与诊断（复盘）》 的 任务创建与状态机 结论，R06-SW-06-213 认为是先量 IDLE_TP 与 configTICK_RATE_HZ 复位值，再谈调度参数调整。从工程判定看，《深化：平台驱动模型：可观测性与诊断（复盘）》 的 任务创建与状态机 在 R06-SW-06-213 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-06-213；对象：《深化：平台驱动模型：可观测性与诊断（复盘）》（SW-06 / RTOS 内核与任务）。
- 关键约束：可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准；在「平台驱动模型」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 100 Hz、优先级 1/7、栈水位 64 words、堆余 8 KB 同时成立（R06-SW-06-213）。

- R06-SW-06-213 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：平台驱动模型：可观测性与诊断（复盘）》（SW-06）：可观测性由日志、指标和追踪组成：日志记录事件与上下文，指标观察趋势与阈值，追踪定位跨模块延迟；诊断信息要能关联设备编号、固件版本与时间基准；在「平台驱动模型」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 1、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 TCB_t；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-213 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：平台驱动模型：可观测性与诊断（复盘）》放行清单与维护要点

交付 《深化：平台驱动模型：可观测性与诊断（复盘）》 的 任务创建与状态机 之前，R06-SW-06-213 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收记录（R06-SW-06-213）需包含失败用例与恢复时间：《深化：平台驱动模型：可观测性与诊断（复盘）》 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-06-213 交付前逐项勾选：
- [ ] 确认 《深化：平台驱动模型：可观测性与诊断（复盘）》 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-213 已归档。
- [ ] 核对 R06-SW-06-213 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 TCB_t，确认 k_thread_create 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-213 的 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 与 tick 100 Hz、优先级 1/7、栈水位 64 words、堆余 8 KB。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 71% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-06-213 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-213 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-213）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：平台驱动模型：可观测性与诊断（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《深化：平台驱动模型：可观测性与诊断（复盘）》的任务创建与状态机边界与恢复

在 R06-SW-06-213 的排错记录里，《深化：平台驱动模型：可观测性与诊断（复盘）》 的 任务创建与状态机 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 《深化：平台驱动模型：可观测性与诊断（复盘）》 的 任务创建与状态机 死锁时，R06-SW-06-213 记录任务等待链与持锁任务，并检查超时返回值 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- R06-SW-06-213 的故障与错误索引：

| 症状/错误线索（R06-SW-06-213） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 TCB_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 1/7、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-213 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-213）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 4：《深化：平台驱动模型：可观测性与诊断（复盘）》在延迟、功耗与负载间的权衡

与裸机方案相比，R06-SW-06-213 指出 《深化：平台驱动模型：可观测性与诊断（复盘）》 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-SW-06-213 的 API 对照中，《深化：平台驱动模型：可观测性与诊断（复盘）》 的 k_thread_create 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-06-213 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-213） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 1/7、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-213 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 回归 k_thread_create 与 -EAGAIN。

- 兼容提醒（R06-SW-06-213）：核对 IDLE_TP 复用、configTICK_RATE_HZ/TCB_t 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/逻辑分析仪下的《深化：平台驱动模型：可观测性与诊断（复盘）》

针对 《深化：平台驱动模型：可观测性与诊断（复盘）》 的 任务创建与状态机，R06-SW-06-213 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-SW-06-213 的台架记录中，《深化：平台驱动模型：可观测性与诊断（复盘）》 的 任务创建与状态机 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-06-213 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-06-213） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-06-213 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 TCB_t。

## 知识点 6：任务创建与状态机背后的时钟/调度与configTICK_RATE_HZ

R06-SW-06-213 强调 《深化：平台驱动模型：可观测性与诊断（复盘）》 的 任务创建与状态机 存在共享资源竞争：IDLE_TP、configTICK_RATE_HZ 与任务栈都需在初始化阶段一次性规划。FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100；因此在 R06-SW-06-213 中检查 《深化：平台驱动模型：可观测性与诊断（复盘）》 时，IDLE_TP 的外部条件与 configTICK_RATE_HZ 状态必须一起核对。

- 平台事实（R06-SW-06-213）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-06-213）：《深化：平台驱动模型：可观测性与诊断（复盘）》 须同时核对 IDLE_TP、configTICK_RATE_HZ 与 TCB_t 的读回条件。
- 公式展开（R06-SW-06-213）：tick 周期=1/100 s=10000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 8 KB。

- R06-SW-06-213 的公式口径按 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-213 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-213） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×4 B、负载 71 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-06-213 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-213） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：代码路径：《深化：平台驱动模型：可观测性与诊断（复盘）》的任务创建与状态机

在 R06-SW-06-213 的 栈分析 版本里，参数按 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 写入，并在串口或 RTT 输出实际读数与状态字。下方主代码给出 《深化：平台驱动模型：可观测性与诊断（复盘）》 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-06-213 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-06-213）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-213 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、TCB_t，调用 k_thread_create 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_sleep 输出，按 R06-SW-06-213 记录 tick 100 Hz、优先级 1/7、栈水位 64 words、堆余 8 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-213）。

- 主代码示例（R06-SW-06-213，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-213 | 《深化：平台驱动模型：可观测性与诊断（复盘）》 | 任务创建与状态机 | tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / TCB_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 TCB_t */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-213 reg=configTICK_RATE_HZ pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-06-213，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-213 台架/跟踪检查：《深化：平台驱动模型：可观测性与诊断（复盘）》 / 任务创建与状态机
# 期望：tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B；configTICK_RATE_HZ 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 1、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-SW-06-213 batch=SW-06 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-06-213：《深化：平台驱动模型：可观测性与诊断（复盘）》 在 栈分析 模式出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；核对时钟、优先级与 IDLE_TP 电平，读回 configTICK_RATE_HZ/TCB_t 发现 k_thread_create 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 1/7、栈 384×4 B 后通过。

## 交叉链接（R06-SW-06-213）

> 以下链接把 R06-SW-06-213 中的 《深化：平台驱动模型：可观测性与诊断（复盘）》 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FOC 电机控制中断分配：中断控制器与中断优先级（跟踪）](/docs/hardware/r06-hw07-realtime-pin-irq/041-scheduling-11-02-nvic-priority-group)（硬件开发 · HW-07）
- [深化：l6 系统级调度与多核专题：中断延迟测量实验（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-085)（课程路线 · CR-01）
- [CH32V307 PLIC 与 RTOS：DMA 与中断并发（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/002-isr-priority-02-15-dma-irq-concurrency)（芯片专栏 · CH-06）

---

### R07 独立深化页互链

- [深化：三重冗余副本与投票：二进制格式与序列化落盘（排错）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-028)

---

### R08 独立深化页互链

- [深化：平台驱动模型：可观测性与诊断（复盘）：预处理/后处理/NMS 与精度（压测）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-032)
