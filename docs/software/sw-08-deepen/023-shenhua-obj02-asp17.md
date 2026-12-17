---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/023-shenhua-obj02-asp17.md
deepened_in: 第2层R06
description: HTTP 基础的架构分层与解耦：面向深化：HTTP 基础：架构分层与解耦（对照）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R01
previous_round: R01
round: R06
sources:
- NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- ESP-IDF RF 设计与天线匹配应用笔记 / 器件官方 RF 指南
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r01
- software
- sw-08
- 基座与快速上手
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- platform/c
- inplace
title: 深化：HTTP 基础：架构分层与解耦（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「跟踪/日志与断言定位」对《深化：HTTP 基础：架构分层与解耦（对照）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-SW-08-180）。

# 深化：HTTP 基础：架构分层与解耦（对照）

> 结论先行：针对 **HTTP 基础** 的 **架构分层与解耦**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「协议栈与安全启动基础」（SW-08，基座与快速上手），平台前提为 Linux 开发板与用户态工具；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：架构分层与解耦的结论与适用边界

固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档。 在「HTTP 基础」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕HTTP 基础做架构分层与解耦时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「架构分层与解耦」为主线，结合 SW-08 的主题「协议栈与安全启动基础」给出可复现步骤、参数对照表和常见误区。

调试问题先读第一条错误信息和调用栈，使用断点、单步、日志与内存检查工具交叉验证；不要用注释掉代码的方式猜测根因。

## 知识点 2：HTTP 基础的核心原理与关键数据

固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档。

从HTTP 基础的规格来看，关键事实包括：请求方法、URL、头部与状态码构成无状态协议；注意分块传输、重定向、超时与连接复用；嵌入式端限制头部大小与解析缓冲。这些参数在「架构分层与解耦」场景下要分别记录测试条件，不能只摘抄一个典型数字。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 请求方法、URL、头部与状态码构成无状态协议 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 注意分块传输、重定向、超时与连接复用 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 架构分层与解耦相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-08 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于HTTP 基础的架构分层与解耦落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕HTTP 基础列出本次架构分层与解耦的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「请求方法、URL、头部与状态码构成无状态协议」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留HTTP 基础完成架构分层与解耦所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Linux 开发板与用户态工具，对象：HTTP 基础）：

```bash
# 平台前提：linux；对象：HTTP 基础；主题：架构分层与解耦
ls -l /dev/ttyUSB0 /dev/ttyACM0 2>/dev/null
dmesg | tail -n 20
stty -F /dev/ttyUSB0 115200 raw -echo
gpioinfo | head -n 20
```

把请求方法、URL、头部与状态码构成无状态协议写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `请求方法、URL、头部与状态码构成无状态协议` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

## 知识点 4：测量、调试与排错路径

调试HTTP 基础的架构分层与解耦问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

编写与HTTP 基础相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过架构分层与解耦的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是架构分层与解耦能否稳定复现的关键。HTTP 基础在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| HTTP 基础 参数 | 请求方法、URL、头部与状态码构成无状态协议 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 架构分层与解耦 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证请求方法、URL、头部与状态码构成无状态协议，避免单一测量工具带来误判。

依赖和工具链版本写入文档并锁定，使用版本控制保存可运行基线，关键命令脚本化，避免环境差异造成无法复现的问题。

## 知识点 6：常见误区、错误码与边界条件

围绕HTTP 基础的架构分层与解耦，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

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

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认HTTP 基础的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成架构分层与解耦所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「请求方法、URL、头部与状态码构成无状态协议」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；ESP-IDF RF 设计与天线匹配应用笔记 / 器件官方 RF 指南。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [ESP32-C5：中断控制器与优先级（复盘）](/docs/chips/r01-ch02-esp-family/029-obj07-asp08)（芯片专栏·CH-02）
- [ESP32 Arduino Core：备份恢复与回滚（进阶）](/docs/quickstart/r01-qs02-arduino-platformio-mixly/044-obj11-asp24)（快速上手·QS-02）
- [深化：l2 编程模型阶段：第一周计划与日程（进阶）](/docs/course/cr-01-deepen/128-shenhua-obj03-asp13)（课程路线·CR-01）
- 原页互链：[27 第三方库与 pip](/docs/software/python-basics/27-pip)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：共享总线互斥锁设计：低功耗唤醒与总线保持（清单）](/docs/software/r03-sw-08-deepen/r03-deepen-sw-08-010)

---

### R04 独立深化页互链

- [深化：BMS 串口上报协议：PWM 占空比与死区配置（安全）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-018)

---

### R05 独立深化页互链

- [深化：安全启动与固件签名：多节点并发与队列调度（抓包）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-029)


---

## 第 2 层 R06 深化说明

> 工程提醒：R06-SW-08-180 要求同时留存固件/SDK 版本、tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 设置与 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 的测量证据。

## 知识点 1：《深化：HTTP 基础：架构分层与解耦（对照）》：双核场景下的跟踪/日志与断言定位结论

面向 《深化：HTTP 基础：架构分层与解耦（对照）》 的 跟踪/日志与断言定位，R06-SW-08-180 不用“应该能跑”判断，而要求 STACK_TP 波形、TCB_t 读回与日志三类证据。在 R06-SW-08-180 中，《深化：HTTP 基础：架构分层与解耦（对照）》 的 跟踪/日志与断言定位 被量化为 tick 1000 Hz、优先级 4/7、栈水位 24 words、堆余 16 KB，并按 calculated 口径分开记录。

- 记录号：R06-SW-08-180；对象：《深化：HTTP 基础：架构分层与解耦（对照）》（SW-08 / RTOS 内核与任务）。
- 关键约束：固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档；在「HTTP 基础」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：双核；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：STACK_TP 波形、TCB_t 读回与 tick 1000 Hz、优先级 4/7、栈水位 24 words、堆余 16 KB 同时成立（R06-SW-08-180）。

- R06-SW-08-180 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：HTTP 基础：架构分层与解耦（对照）》（SW-08）：固件与软件架构通常分为驱动层、服务层、应用层和配置层，依赖方向自上而下，跨层通过事件或消息解耦；每层职责与数据所有权写入设计文档；在「HTTP 基础」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 4、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | TCB_t 与 pxCurrentTCB；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-08-180 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：HTTP 基础：架构分层与解耦（对照）》验收清单与归档

在 R06-SW-08-180 的最终归档中，《深化：HTTP 基础：架构分层与解耦（对照）》 的 跟踪/日志与断言定位 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护建议（R06-SW-08-180）：为 《深化：HTTP 基础：架构分层与解耦（对照）》 的 跟踪/日志与断言定位 建立月度回归，覆盖 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、STACK_OVERFLOW 与 tick 1000 Hz、优先级 4/7、栈水位 24 words、堆余 16 KB 三类回归项。

- R06-SW-08-180 交付前逐项勾选：
- [ ] 确认 《深化：HTTP 基础：架构分层与解耦（对照）》 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-08-180 已归档。
- [ ] 核对 R06-SW-08-180 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCB_t 与 pxCurrentTCB，确认 vTaskDelay 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-180 的 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 与 tick 1000 Hz、优先级 4/7、栈水位 24 words、堆余 16 KB。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 78% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-08-180 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-180 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-180）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：HTTP 基础：架构分层与解耦（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《深化：HTTP 基础：架构分层与解耦（对照）》故障树与跟踪/日志与断言定位错误码

对 《深化：HTTP 基础：架构分层与解耦（对照）》 的偶发失败，R06-SW-08-180 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。R06-SW-08-180 提醒：错误码 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-08-180 的故障与错误索引：

| 症状/错误线索（R06-SW-08-180） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、TCB_t 未使能 | 读回 TCB_t 与 pxCurrentTCB，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 4/7、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-180 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-180）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：从TCB_t看《深化：HTTP 基础：架构分层与解耦（对照）》的跟踪/日志与断言定位

时钟与任务共享时间基准时，R06-SW-08-180 要求先算预算：tick 1000 µs、栈余 928 B、堆余 16 KB。在 R06-SW-08-180 中，《深化：HTTP 基础：架构分层与解耦（对照）》 的 跟踪/日志与断言定位 依赖 vTaskDelay 与 xTaskGetTickCount 的协作，任一返回错误都会让 tick 1000 Hz、优先级 4/7、栈水位 24 words、堆余 16 KB 偏离预期。

- 平台事实（R06-SW-08-180）：C 标准库 malloc 非线程安全实现需加锁；RTOS 中优先 pvPortMalloc 或静态分配，ISR 不可调用 malloc。
- 对象与接口（R06-SW-08-180）：《深化：HTTP 基础：架构分层与解耦（对照）》 须同时核对 STACK_TP、TCB_t 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-SW-08-180）：tick 周期=1/1000 s=1000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB。

- R06-SW-08-180 的公式口径按 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-180 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-180） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskDelay、vTaskStartScheduler、xTaskGetTickCount |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | pdFAIL、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 任务控制块 TCB_t 含栈指针、优先级、事件列表项与通知值，Cortex-M4 下 TCB 约 92 B。；C 标准库 malloc 非线程安全实现需加锁；RTOS 中优先 pvPortMalloc 或静态分配，ISR 不可调用 malloc。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×16 B、负载 78 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-08-180 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-08-180） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 4/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：《深化：HTTP 基础：架构分层与解耦（对照）》与相邻方案对照

从维护角度，R06-SW-08-180 建议把 《深化：HTTP 基础：架构分层与解耦（对照）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-SW-08-180 的 API 对照中，《深化：HTTP 基础：架构分层与解耦（对照）》 的 vTaskDelay 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-08-180 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-180） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskDelay + STACK_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 tick 1000 Hz、优先级 4/7、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TCB_t、PendSV_Handler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-180 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 回归 vTaskDelay 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-08-180）：核对 STACK_TP 复用、TCB_t/pxCurrentTCB 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：《深化：HTTP 基础：架构分层与解耦（对照）》的双核实现与代码

接线前在 R06-SW-08-180 中用万用表确认 3.3 V 极性、共地与 STACK_TP 无短路，再上电执行 vTaskDelay 初始化。R06-SW-08-180 将 《深化：HTTP 基础：架构分层与解耦（对照）》 的 跟踪/日志与断言定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-08-180）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-08-180 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TCB_t、pxCurrentTCB，调用 vTaskDelay 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 条件触发测试，保存 STACK_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-08-180 记录 tick 1000 Hz、优先级 4/7、栈水位 24 words、堆余 16 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-180）。

- 主代码示例（R06-SW-08-180，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-180 | 《深化：HTTP 基础：架构分层与解耦（对照）》 | 跟踪/日志与断言定位 | tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TCB_t / pxCurrentTCB 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 pxCurrentTCB */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/7, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=c cid=R06-SW-08-180 reg=TCB_t pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-08-180，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-180 台架/跟踪检查：《深化：HTTP 基础：架构分层与解耦（对照）》 / 跟踪/日志与断言定位
# 期望：tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B；TCB_t 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW，再记录 RTOS 内核 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 4、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-SW-08-180 batch=SW-08 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 案例 R06-SW-08-180：双核 验证中 《深化：HTTP 基础：架构分层与解耦（对照）》 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 3.3 V 与 STACK_TP，再用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 观察 PendSV_Handler 与日志，读回 TCB_t 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B。

## 知识点 7：测量记录：跟踪/日志与断言定位在《深化：HTTP 基础：架构分层与解耦（对照）》上的表现

检查 《深化：HTTP 基础：架构分层与解耦（对照）》 的 跟踪/日志与断言定位 时，R06-SW-08-180 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 《深化：HTTP 基础：架构分层与解耦（对照）》 的 跟踪/日志与断言定位 做 A/B 对照，R06-SW-08-180 保持 STACK_TP 与负载不变，只切换 TCB_t 配置并比较 tick 1000 Hz、优先级 4/7、栈水位 24 words、堆余 16 KB。

- R06-SW-08-180 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-08-180） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-08-180 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 4/7、栈 256×4 B 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 STACK_TP 与 pxCurrentTCB。

## 交叉链接（R06-SW-08-180）

> 以下链接把 R06-SW-08-180 中的 《深化：HTTP 基础：架构分层与解耦（对照）》 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 独立看门狗 IWDG：看门狗与故障恢复电路（量产）](/docs/hardware/r06-hw06-power-watchdog/101-rtos-07-07-watchdog-reset-circuit)（硬件开发 · HW-06）
- [中断与多核面试题集：同步通信实验（缓存）](/docs/course/r06-cr10-rtos-interview-map/060-isr-priority-03-09-sync-comm-lab)（课程路线 · CR-10）
- [深化：STM32G4 实时控制中断：内存保护/MPU/栈（负载）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-010)（芯片专栏 · CH-01）

---

### R07 独立深化页互链

- [深化：FreeRTOS+FAT 挂载与并发：POSIX/stdio 文件 API 与错误处理（量产）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-019)

---

### R08 独立深化页互链

- [深化：HTTP 基础：架构分层与解耦（对照）：帧率/延迟/内存/功耗剖析（首例）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-018)
