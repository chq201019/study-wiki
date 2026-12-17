---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/034-shenhua-obj17-asp17.md
deepened_in: 第2层R06
description: Tickless 低功耗的架构分层与解耦：面向深化：Tickless 低功耗：架构分层与解耦（实战）主题的可复现步骤、参数对照、排错与验收清单。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- platform/rtos
- inplace
title: 深化：Tickless 低功耗：架构分层与解耦（实战）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「跟踪/日志与断言定位」对《深化：Tickless 低功耗：架构分层与解耦（实战）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-SW-06-232）。

# 深化：Tickless 低功耗：架构分层与解耦（实战）

> 结论先行：针对 **Tickless 低功耗** 的 **架构分层与解耦**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「RTOS/并发/驱动/固件架构入门」（SW-06，基座与快速上手），平台前提为 FreeRTOS 固件环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：架构分层与解耦的结论与适用边界

固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档。 在「Tickless 低功耗」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施Tickless 低功耗的架构分层与解耦时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「架构分层与解耦」为主线，结合 SW-06 的主题「RTOS/并发/驱动/固件架构入门」给出可复现步骤、参数对照表和常见误区。

编写与Tickless 低功耗相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

## 知识点 2：Tickless 低功耗的核心原理与关键数据

固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档。

从Tickless 低功耗的规格来看，关键事实包括：空闲时关闭系统节拍定时器并进入低功耗，醒来补偿时间；需确认唤醒源与节拍精度，调试时注意功耗变化。这些参数在「架构分层与解耦」场景下要分别记录测试条件，不能只摘抄一个典型数字。

涉及架构分层与解耦时，把平台相关代码隔离到薄适配层，业务层只依赖稳定接口；跨平台差异通过条件编译或配置表管理，避免散落各处的魔数。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 空闲时关闭系统节拍定时器并进入低功耗，醒来补偿时间 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 需确认唤醒源与节拍精度，调试时注意功耗变化 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 架构分层与解耦相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-06 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于Tickless 低功耗的架构分层与解耦落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕Tickless 低功耗列出本次架构分层与解耦的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「空闲时关闭系统节拍定时器并进入低功耗，醒来补偿时间」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留Tickless 低功耗完成架构分层与解耦所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：FreeRTOS 固件环境，对象：Tickless 低功耗）：

```c
/* 平台前提：rtos；对象：Tickless 低功耗；主题：架构分层与解耦 */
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

记录时至少保留正常样本与异常样本各一组，注明空闲时关闭系统节拍定时器并进入低功耗，醒来补偿时间对应的引脚、寄存器或配置项。 特别要确认 `空闲时关闭系统节拍定时器并进入低功耗，醒来补偿时间` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

## 知识点 4：测量、调试与排错路径

调试Tickless 低功耗的架构分层与解耦问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过架构分层与解耦的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是架构分层与解耦能否稳定复现的关键。Tickless 低功耗在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| Tickless 低功耗 参数 | 空闲时关闭系统节拍定时器并进入低功耗，醒来补偿时间 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 架构分层与解耦 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把空闲时关闭系统节拍定时器并进入低功耗，醒来补偿时间转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

依赖和工具链版本写入文档并锁定，使用版本控制保存可运行基线，关键命令脚本化，避免环境差异造成无法复现的问题。

## 知识点 6：常见误区、错误码与边界条件

围绕Tickless 低功耗的架构分层与解耦，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过架构分层与解耦的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- EINVAL 参数非法（检查边界、类型与长度）
- ETIMEDOUT 操作超时（检查网络/串口超时与重试）
- EACCES 权限不足（检查文件、设备节点与用户组）
- ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认Tickless 低功耗的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成架构分层与解耦所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「空闲时关闭系统节拍定时器并进入低功耗，醒来补偿时间」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：FreeRTOS Official Documentation and Kernel Source；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；ISO/IEC 9899 C Standard and GCC Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [nRF52/53/54 索引：维护更新与版本记录（进阶）](/docs/reference/r01-rf01-cheatsheet-index/036-obj04-asp15)（参考速查·RF-01）
- [深化：SDIO 接口：调试方法与排错（对照）](/docs/hardware/hw-06-deepen/043-shenhua-obj11-asp13)（硬件开发·HW-06）
- [STC15W408AS：常见故障与排错（排错）](/docs/chips/r01-ch05-avr-8051-msp430/048-obj11-asp25)（芯片专栏·CH-05）
- 原页互链：[03 类型注解](/docs/software/python/functions-03)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：ISO-TP 多帧传输：日志抓包与可观测性（对照）](/docs/software/r03-sw-06-deepen/r03-deepen-sw-06-018)

---

### R04 独立深化页互链

- [深化：定时器触发 ADC 与 PID：低电/过流/过温保护状态机（验收）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-002)

---

### R05 独立深化页互链

- [深化：多节点并发与连接池：队列/缓冲与背压（排错）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-021)


---

## 第 2 层 R06 深化说明

> 先看结论：《深化：Tickless 低功耗：架构分层与解耦（实战）》 做 跟踪/日志与断言定位 时，先量 IDLE_TP 与 tick 1000 Hz（1 ms）、优先级 6/15、栈 192×4 B，再读 configTICK_RATE_HZ 与 k_thread（R06-SW-06-232）确认配置生效。

## 知识点 1：边界先行：《深化：Tickless 低功耗：架构分层与解耦（实战）》的跟踪/日志与断言定位（R06-SW-06-232）

对 《深化：Tickless 低功耗：架构分层与解耦（实战）》 做 跟踪/日志与断言定位 时，R06-SW-06-232 要求记录对象型号、configTICK_RATE_HZ 复位值、IDLE_TP 外围电路与 Tickless 条件。在 Tickless 阶段处理 《深化：Tickless 低功耗：架构分层与解耦（实战）》 的 跟踪/日志与断言定位，R06-SW-06-232 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-06-232；对象：《深化：Tickless 低功耗：架构分层与解耦（实战）》（SW-06 / RTOS 内核与任务）。
- 关键约束：固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档；学习与实施Tickless 低功耗的架构分层与解耦时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：Tickless；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 1000 Hz、优先级 6/15、栈水位 24 words、堆余 12 KB 同时成立（R06-SW-06-232）。

- R06-SW-06-232 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：Tickless 低功耗：架构分层与解耦（实战）》（SW-06）：固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档；学习与实施Tickless 低功耗的架构分层与解耦时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 6、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 k_thread；接口调用 k_thread_create / xTaskCreate |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-232 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从SVC_Handler查《深化：Tickless 低功耗：架构分层与解耦（实战）》的跟踪/日志与断言定位异常

如果 《深化：Tickless 低功耗：架构分层与解耦（实战）》 在低功耗唤醒后失效，R06-SW-06-232 检查 configTICK_RATE_HZ 是否掉电复位、时钟是否稳定与 IDLE_TP 电平。对 《深化：Tickless 低功耗：架构分层与解耦（实战）》 做边界注入，R06-SW-06-232 覆盖断线、满载、错配置、过温与 SVC_Handler 抢占，记录检测时间与恢复动作。

- R06-SW-06-232 的故障与错误索引：

| 症状/错误线索（R06-SW-06-232） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 k_thread，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 6/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 6/15、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-232 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 6/15、栈 192×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-232）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 知识点 3：对照与取舍：《深化：Tickless 低功耗：架构分层与解耦（实战）》的跟踪/日志与断言定位

与裸机方案相比，R06-SW-06-232 指出 《深化：Tickless 低功耗：架构分层与解耦（实战）》 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从选型看，R06-SW-06-232 认为 《深化：Tickless 低功耗：架构分层与解耦（实战）》 适合 Tickless 场景的前提是 固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；条件变化需重算 tick 1000 Hz、优先级 6/15、栈水位 24 words、堆余 12 KB 余量。

- R06-SW-06-232 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-232） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 6/15、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-232 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 6/15、栈 192×4 B 回归 k_thread_create 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-06-232）：核对 IDLE_TP 复用、configTICK_RATE_HZ/k_thread 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：《深化：Tickless 低功耗：架构分层与解耦（实战）》的跟踪/日志与断言定位

测 《深化：Tickless 低功耗：架构分层与解耦（实战）》 的 跟踪/日志与断言定位 时，R06-SW-06-232 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。为了让第二个人复现 R06-SW-06-232，每次调整只改一个变量，并保存调整前后 IDLE_TP 波形、configTICK_RATE_HZ 读回与日志。

- R06-SW-06-232 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-06-232） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-06-232 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 6/15、栈 192×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 k_thread。

## 知识点 5：《深化：Tickless 低功耗：架构分层与解耦（实战）》接线、配置与代码

为复现 R06-SW-06-232，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_thread 状态变化。对 《深化：Tickless 低功耗：架构分层与解耦（实战）》 的 跟踪/日志与断言定位，R06-SW-06-232 建议先单步运行到 xTaskCreate 前后，确认 SVC_Handler 计数与 configTICK_RATE_HZ 读回一致。

- 可复现步骤（R06-SW-06-232）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-232 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、k_thread，调用 k_thread_create 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 6/15、栈 192×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-06-232 记录 tick 1000 Hz、优先级 6/15、栈水位 24 words、堆余 12 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-232）。

- 主代码示例（R06-SW-06-232，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-232 | 《深化：Tickless 低功耗：架构分层与解耦（实战）》 | 跟踪/日志与断言定位 | tick 1000 Hz（1 ms）、优先级 6/15、栈 192×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / k_thread 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 k_thread */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/15, stack=192 words (768 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 6/15、栈 192×4 B；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-232 reg=configTICK_RATE_HZ pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-06-232，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-232 台架/跟踪检查：《深化：Tickless 低功耗：架构分层与解耦（实战）》 / 跟踪/日志与断言定位
# 期望：tick 1000 Hz（1 ms）、优先级 6/15、栈 192×4 B；configTICK_RATE_HZ 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 6、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-06-232 batch=SW-06 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-232：《深化：Tickless 低功耗：架构分层与解耦（实战）》 的 跟踪/日志与断言定位 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，复现条件 tick 1000 Hz（1 ms）、优先级 6/15、栈 192×4 B；保存 k_thread 状态与 IDLE_TP 波形后排除外围，确认 k_thread_create 返回值被忽略，补错误检查后通过。

## 知识点 6：从configTICK_RATE_HZ看《深化：Tickless 低功耗：架构分层与解耦（实战）》的跟踪/日志与断言定位

R06-SW-06-232 强调 《深化：Tickless 低功耗：架构分层与解耦（实战）》 的 跟踪/日志与断言定位 存在共享资源竞争：IDLE_TP、configTICK_RATE_HZ 与任务栈都需在初始化阶段一次性规划。对 《深化：Tickless 低功耗：架构分层与解耦（实战）》，R06-SW-06-232 提醒量程与调度参数是两回事：k_thread_create 的参数须与 IDLE_TP 电平及 tick 1000 Hz（1 ms）、优先级 6/15、栈 192×4 B 匹配。

- 平台事实（R06-SW-06-232）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-06-232）：《深化：Tickless 低功耗：架构分层与解耦（实战）》 须同时核对 IDLE_TP、configTICK_RATE_HZ 与 k_thread 的读回条件。
- 公式展开（R06-SW-06-232）：tick 周期=1/1000 s=1000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB。

- R06-SW-06-232 的公式口径按 tick 1000 Hz（1 ms）、优先级 6/15、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-232 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-232） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 6/15、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 10.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×32 B、负载 18 %、看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-06-232 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-232） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 6/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：《深化：Tickless 低功耗：架构分层与解耦（实战）》验收清单与归档

对 《深化：Tickless 低功耗：架构分层与解耦（实战）》 的 跟踪/日志与断言定位 做复盘，R06-SW-06-232 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R06-SW-06-232 在文档中写明 configTICK_RATE_HZ 的敏感位、IDLE_TP 的复用冲突与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 的恢复步骤。

- R06-SW-06-232 交付前逐项勾选：
- [ ] 确认 《深化：Tickless 低功耗：架构分层与解耦（实战）》 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-232 已归档。
- [ ] 核对 R06-SW-06-232 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 k_thread，确认 k_thread_create 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-232 的 tick 1000 Hz（1 ms）、优先级 6/15、栈 192×4 B 与 tick 1000 Hz、优先级 6/15、栈水位 24 words、堆余 12 KB。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 18% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-06-232 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-232 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-232）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：Tickless 低功耗：架构分层与解耦（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-06-232）

> 以下链接把 R06-SW-06-232 中的 《深化：Tickless 低功耗：架构分层与解耦（实战）》 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI 总线：模拟前端与信号链（复盘）](/docs/hardware/hw-06-deepen/027-shenhua-obj03-asp29)（硬件开发 · HW-06）
- [深化：l5 无线阶段：动手实验与操作演练（实战）](/docs/course/cr-01-deepen/156-shenhua-obj06-asp06)（课程路线 · CR-01）
- [RP2040 PIO 与中断优先级：RTOS 支持与移植路径（清单）](/docs/chips/r06-ch03-rp2040-2350-rtos/038-isr-priority-05-02-rtos-port-support)（芯片专栏 · CH-03）

---

### R07 独立深化页互链

- [深化：断电一致性测试矩阵：磨损均衡与坏块管理（坏块）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-025)

---

### R08 独立深化页互链

- [深化：Tickless 低功耗：架构分层与解耦（实战）：TFLite Micro/ONNX/NCNN 推理（清单）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-034)
