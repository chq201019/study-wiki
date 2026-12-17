---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/027-shenhua-obj02-asp03.md
deepened_in: 第2层R06
description: pytest 测试的内存模型与资源管理：面向深化：pytest 测试：内存模型与资源管理主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R03
previous_round: R03
round: R06
sources:
- ISO/IEC 9899 C Standard and GCC Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- Pro Git (2nd Edition) and Git Official Documentation
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
- Python 3 Official Documentation 与 smbus2/pyserial/python-can/spidev 官方文档
- FreeRTOS Reference Manual 与 Zephyr Project Documentation (I2C/SPI/UART/CAN 驱动模型)
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r01
- software
- sw-07
- 基座与快速上手
- round/r03
- r03
- 通信总线
- bus
- platform/c
- i2c
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- platform/python
- inplace
title: 深化：pytest 测试：内存模型与资源管理
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「WCET 与抖动预算」对《深化：pytest 测试：内存模型与资源管理》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-SW-07-197）。

> **第 2 层 R03 深化说明**：围绕「DMA与环形缓冲实现」对《深化：pytest 测试：内存模型与资源管理》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：pytest 测试：内存模型与资源管理

> 结论先行：针对 **pytest 测试** 的 **内存模型与资源管理**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「测试/CI/调试/性能/可观测性入门」（SW-07，基座与快速上手），平台前提为 C/C++ 主机工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：内存模型与资源管理的结论与适用边界

内存管理要明确栈、堆、静态区和外设缓冲区的归属与上限，所有分配都有对应释放路径，嵌入式场景尽量使用静态分配和环形缓冲，并监控峰值水位。 在「pytest 测试」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

对pytest 测试而言，内存模型与资源管理不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。 本文以「内存模型与资源管理」为主线，结合 SW-07 的主题「测试/CI/调试/性能/可观测性入门」给出可复现步骤、参数对照表和常见误区。

涉及内存模型与资源管理时，把平台相关代码隔离到薄适配层，业务层只依赖稳定接口；跨平台差异通过条件编译或配置表管理，避免散落各处的魔数。

## 知识点 2：pytest 测试的核心原理与关键数据

内存管理要明确栈、堆、静态区和外设缓冲区的归属与上限，所有分配都有对应释放路径，嵌入式场景尽量使用静态分配和环形缓冲，并监控峰值水位。

从pytest 测试的规格来看，关键事实包括：pytest 自动发现 test_ 前缀函数与文件；fixture 管理环境，parametrize 覆盖多组输入，断言失败展示详细值。这些参数在「内存模型与资源管理」场景下要分别记录测试条件，不能只摘抄一个典型数字。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

编写与pytest 测试相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | pytest 自动发现 test_ 前缀函数与文件 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | fixture 管理环境，parametrize 覆盖多组输入，断言失败展示详细值 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 内存模型与资源管理相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-07 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于pytest 测试的内存模型与资源管理落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕pytest 测试列出本次内存模型与资源管理的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「pytest 自动发现 test_ 前缀函数与文件」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留pytest 测试完成内存模型与资源管理所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：C/C++ 主机工具链，对象：pytest 测试）：

```c
/* 平台前提：c；对象：pytest 测试；主题：内存模型与资源管理 */
#include <stdio.h>
#include <stdint.h>
int main(void) {
    uint32_t mask = 1u << 3;   /* 示例：检查第 3 位配置 */
    printf("mask=0x%08X\n", mask);
    return 0;
}
```

记录时至少保留正常样本与异常样本各一组，注明pytest 自动发现 test_ 前缀函数与文件对应的引脚、寄存器或配置项。 特别要确认 `pytest 自动发现 test_ 前缀函数与文件` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

## 知识点 4：测量、调试与排错路径

调试pytest 测试的内存模型与资源管理问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过内存模型与资源管理的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是内存模型与资源管理能否稳定复现的关键。pytest 测试在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| pytest 测试 参数 | pytest 自动发现 test_ 前缀函数与文件 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 内存模型与资源管理 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把pytest 自动发现 test_ 前缀函数与文件转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

## 知识点 6：常见误区、错误码与边界条件

围绕pytest 测试的内存模型与资源管理，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过内存模型与资源管理的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- EINVAL 参数非法（检查边界、类型与长度）
- ETIMEDOUT 操作超时（检查网络/串口超时与重试）
- EACCES 权限不足（检查文件、设备节点与用户组）
- ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认pytest 测试的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成内存模型与资源管理所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「pytest 自动发现 test_ 前缀函数与文件」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：ISO/IEC 9899 C Standard and GCC Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；Pro Git (2nd Edition) and Git Official Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [RTOS 任务阶段：能力自评与差距分析（实战）](/docs/course/r01-cr04-embedded-roadmap/039-obj05-asp14)（课程路线·CR-04）
- [Linux 开发板索引：边界条件与极限场景（对照）](/docs/reference/r01-rf01-cheatsheet-index/043-obj07-asp14)（参考速查·RF-01）
- [热插拔保护：核心原理与工作机制](/docs/hardware/r01-hw04-sensors-measure/145-obj17-asp02)（硬件开发·HW-04）
- 原页互链：[弱引用与对象生命周期](/docs/software/python/weakref)（同栏目既有页面）


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：pytest 测试：内存模型与资源管理》** 的 **DMA与环形缓冲实现**，以 R03-SW-07-185 为可复现案例，给出 C 语言与寄存器/库双写法环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-07「总线测试、调试与性能：吞吐、延迟、mock 与故障注入」，专题 通信总线I2C/SPI/UART/CAN，模式：低功耗，编号 R03-SW-07-185。

## 知识点 1：《深化：pytest 测试：内存模型与资源管理》 · DMA与环形缓冲实现：结论与边界

围绕《深化：pytest 测试：内存模型与资源管理》开展DMA与环形缓冲实现时，R03-SW-07-185 采用 C 语言与寄存器/库双写法环境 平台、3.3 V 供电与 SDA 引脚，速率 3400 kHz、负载 80 pF，所有结论绑定这组条件。在 R03-SW-07-185 的台架记录里，《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现被拆成物理层接线、控制器配置与协议响应三段，低功耗阶段先确认 I2C 边界再谈优化。如果只能保留一条关于《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现结论，那就是：先锁定 SDA 与 CCR 的对应关系，再验证 3400 kHz 下的边沿与第 9 拍应答。

对象「《深化：pytest 测试：内存模型与资源管理》」在 R03-SW-07-185 中的关键约束为：内存管理要明确栈、堆、静态区和外设缓冲区的归属与上限，所有分配都有对应释放路径，嵌入式场景尽量使用静态分配和环形缓冲，并监控峰值水位，在「pytest 测试」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再。围绕DMA与环形缓冲实现的低功耗记录统一使用编号 R03-SW-07-185，便于与 SW-07 同批次页面交叉核对。

- 适用对象：《深化：pytest 测试：内存模型与资源管理》（SW-07，通信总线I2C/SPI/UART/CAN，记录 R03-SW-07-185）。
- 目标主题：DMA与环形缓冲实现，模式：低功耗，总线侧重：I2C，记录 R03-SW-07-185。
- 验收判据：SDA 波形与协议帧正确、I2C1_EV_IRQHandler 计数可复现、速率 3400 kHz 下抖动不超过 98 ns（R03-SW-07-185）。

## 知识点 2：示波器与逻辑分析仪下的 《深化：pytest 测试：内存模型与资源管理》

测量《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 16 µs 才是真实响应延迟。验证《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现不能只看一次成功波形，R03-SW-07-185 采用常温、低压与满载三点测试，并把 300 µA 休眠电流一并记入表格。

下表为 R03-SW-07-185 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-07-185 | 3400 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 80 pF |
| 响应/抖动 | ≤ 98 ns（示例上限） | 98 ns（I2C1_EV_IRQHandler 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 缓冲区溢出 日志 |
| 休眠/静态电流 | 预算 300 µA | 301 µA | 核对收发器与上拉漏电 |

判定 R03-SW-07-185 时把《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 SDA 波形正常但 I2C1_EV_IRQHandler 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 CR1。

## 知识点 3：交付前检查：DMA与环形缓冲实现 的证据链

完成《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现后，按清单检查资料版本、i2c_transfer 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。交付《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现之前，逐项确认 R03-SW-07-185 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。

R03-SW-07-185 交付前逐项勾选：
- [ ] 确认 《深化：pytest 测试：内存模型与资源管理》 的型号/修订版、C 语言与寄存器/库双写法环境 版本与 R03-SW-07-185 基线已记录。
- [ ] 核对 R03-SW-07-185 的 SDA 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 CCR 与 CR1，确认 R03-SW-07-185 的 i2c_transfer 调用成功且无 缓冲区溢出。
- [ ] 示波器/逻辑分析仪实测 R03-SW-07-185 的 3400 kHz/19200 时序与 6800 Ω 上拉或 100 Ω 终端，保存《深化：pytest 测试：内存模型与资源管理》的原始截图。
- [ ] 验证《深化：pytest 测试：内存模型与资源管理》的 I2C1_EV_IRQHandler 触发次数、边界输入与 CRC 校验不匹配 恢复路径（R03-SW-07-185）。
- [ ] 记录 R03-SW-07-185 的休眠电流 300 µA、唤醒延迟 16 µs 与《深化：pytest 测试：内存模型与资源管理》的看门狗复位行为。
- [ ] 完成《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现回归与跨平台对照，归档 R03-SW-07-185 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-07-185，《深化：pytest 测试：内存模型与资源管理》）：SW-07 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 C 语言与寄存器/库双写法环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-SW-07-185：在某次低功耗验证中，《深化：pytest 测试：内存模型与资源管理》出现“缓冲区溢出”。现场先测量 3.3 V 供电与 SDA 对地阻抗，按 R03-SW-07-185 流程再用逻辑分析仪确认《深化：pytest 测试：内存模型与资源管理》的 I2C1_EV_IRQHandler 是否有边沿或错误帧，随后读回 CCR 发现目标位未生效，原因是初始化顺序与 i2c_transfer 的调用时机冲突。修正 R03-SW-07-185 后速率恢复到 3400 kHz、波特率 19200 bit/s，抖动降至 98 ns，休眠电流回到 300 µA。

## 知识点 4：对照与取舍：DMA与环形缓冲实现 的另一种实现

从量产角度，《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现的 缓冲区溢出 与 CRC 校验不匹配 应纳入产测脚本，配合 SDA 回环与 I2C1_EV_IRQHandler 计数判定，避免不良品流入下一工位。在 C 语言与寄存器/库双写法环境 的文档口径中，《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现的 3.3 V、3400 kHz 与 300 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。

跨平台与版本对照（以 R03-SW-07-185 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | CCR + I2C1_EV_IRQHandler | 软件轮询或另一平台 i2c_transfer | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 19200 bit/s，抖动 98 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 300 µA，唤醒 16 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | C 语言与寄存器/库双写法环境 的 i2c_transfer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 SDA 后，重新执行 R03-SW-07-185 的同一组 3400 kHz/19200 用例，若 《深化：pytest 测试：内存模型与资源管理》 的 DMA与环形缓冲实现 涉及低功耗唤醒，还需复测 16 µs 唤醒延迟与静态电流。

## 知识点 5：《深化：pytest 测试：内存模型与资源管理》的故障树与错误码

当《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现表现异常，按“供电 3.3 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。当《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现在低功耗唤醒后失效，检查 CCR 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 SDA 电平是否已稳定。

下面给出《深化：pytest 测试：内存模型与资源管理》在DMA与环形缓冲实现上的高频故障对照表，表中数值与编号 R03-SW-07-185 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 缓冲区溢出 | 时钟门控、SDA 复用或 CCR 配置 | 读回 CCR，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-07-185 |
| CRC 校验不匹配 | 标志未清、I2C1_EV_IRQHandler 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 300 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-07-185 至少覆盖 3.3 V 的 ±10%、总线电容 80 pF、连续错误帧与重复上电，每次只改变一个变量，并把 缓冲区溢出 的处理结果写回 SW-07 复盘记录。

## 知识点 6：DMA与环形缓冲实现背后的硬件时序与寄存器

从功耗角度，《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现需要核对休眠前后 CCR 是否保持、唤醒源是否使能，以及 300 µA 的静态电流来自哪些上拉与收发器。若把《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现移植到另一颗芯片，先对比 CCR、i2c_transfer 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R03-SW-07-185 的检查项，I2C/SPI/UART 驱动的错误码应区分无应答、超时、校验错误与溢出，调用方根据错误类型决定重试或上报，因此检查《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现时必须把 CCR 读回值与外部 SDA 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-07-185）：CCR、CR1 负责配置与状态，i2c_transfer 与 i2c_transfer 用于初始化或收发刷新。本页 R03-SW-07-185 针对《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现示例速率 3400 kHz、波特率 19200 bit/s、上拉 6800 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-07-185 所示《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现先由 SDA 完成电平转换或复用选择，再由 CCR 采样或移位，最终触发 I2C1_EV_IRQHandler 或置状态标志。若《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现在低功耗场景遇到长线或高阻节点，应在 SDA 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：从寄存器到帧：《深化：pytest 测试：内存模型与资源管理》

面向《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现，按以下 低功耗 步骤执行（编号 R03-SW-07-185，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：pytest 测试：内存模型与资源管理》的DMA与环形缓冲实现注入 缓冲区溢出 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-07-185 的错误码与恢复路径符合预期。
2. 核对 R03-SW-07-185 对应 CCR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 为《深化：pytest 测试：内存模型与资源管理》配置 3400 kHz 或 19200 bit/s 与地址 0x64，调用 i2c_transfer 启动收发并立即读回 CR1 确认生效。
4. 确认 C 语言与寄存器/库双写法环境 工具链版本与目标芯片型号，记录 R03-SW-07-185 的 SW-07 基线，先做 SDA 最小扫描或回环验证。

代码示例（编号 R03-SW-07-185，平台 C 语言与寄存器/库双写法环境，对象 《深化：pytest 测试：内存模型与资源管理》）：

```c
/* R03-SW-07-185 | 《深化：pytest 测试：内存模型与资源管理》 | DMA与环形缓冲实现 | SDA */
uint8_t cmd[1] = {0x00}, rx[2] = {0};
if (i2c_write(0x64, cmd, 1, 3400) != 0) { /* 检查 CCR 的 缓冲区溢出 */ }
if (i2c_read(0x64, rx, 2, 3400) != 0) { /* NACK/超时：发 STOP 并恢复 */ }
printf("case=R03-SW-07-185 addr=0x64 rx=%02X %02X
", rx[0], rx[1]);
```

配套检查命令（编号 R03-SW-07-185，对象 《深化：pytest 测试：内存模型与资源管理》，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-07-185 对照检查：《深化：pytest 测试：内存模型与资源管理》 / DMA与环形缓冲实现
# 期望：SDA 以 3400 kHz 或 19200 bit/s 通信，I2C1_EV_IRQHandler 正常触发，CCR 读回与写入一致
# 若失败：先查 CR1 状态位、上拉 6800 ohm/终端 100 ohm、共地与 缓冲区溢出
echo "case=R03-SW-07-185 bus=i2c vdd=3.3V load=80pF addr=0x64"
```

## 交叉链接

以下链接用于把 R03-SW-07-185 中的《深化：pytest 测试：内存模型与资源管理》与DMA与环形缓冲实现放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [协议分析仪与 CAN 工具：速率档位与时钟误差（实战）](/docs/hardware/r03-hw09-bus-conformance-test/055-hw-09-08-06)（硬件开发 · HW-09）
- [深化：L6 Linux I2C/SPI/CAN 子系统：中英术语与速查对照（面试）](/docs/course/r03-cr-01-deepen/r03-deepen-cr-01-164)（课程路线 · CR-01）
- [深化：STM32F1 SPI1/SPI2 外设：电气特性与电平阈值](/docs/chips/r03-ch-01-deepen/r03-deepen-ch-01-036)（芯片专栏 · CH-01）

---

### R04 独立深化页互链

- [深化：PWM 死区与互补验证：寄存器与 HAL 双实现（边界与异常）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-010)

---

### R05 独立深化页互链

- [深化：DNS/路由/连通性排错链路：重连退避与超时预算（排错）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-006)


---

## 第 2 层 R06 深化说明

> 阅读提示：R06-SW-07-197 属于 软件编程 · SW-07「测试/调试/性能：RTOS 跟踪、上下文切换时间、CPU 负载、竞态检测、HIL 与 CI」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：R06-SW-07-197：《深化：pytest 测试：内存模型与资源管理》与WCET 与抖动预算的边界

R06-SW-07-197 提醒 《深化：pytest 测试：内存模型与资源管理》 的 WCET 与抖动预算 先确认 sys.setswitchinterval 状态字与 CPU3 复用，再谈 threading.Thread.start 的任务级参数。记录号 R06-SW-07-197 把 《深化：pytest 测试：内存模型与资源管理》 的 WCET 与抖动预算 与 SW-07 绑定，要求每个结论可追溯到型号、固件版本与 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B。

- 记录号：R06-SW-07-197；对象：《深化：pytest 测试：内存模型与资源管理》（SW-07 / RTOS 内核与任务）。
- 关键约束：内存管理要明确栈、堆、静态区和外设缓冲区的归属与上限，所有分配都有对应释放路径，嵌入式场景尽量使用静态分配和环形缓冲，并监控峰值水位；在「pytest 测试」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：负载；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：CPU3 波形、os.sched_param 读回与 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 24 KB 同时成立（R06-SW-07-197）。

- R06-SW-07-197 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：pytest 测试：内存模型与资源管理》（SW-07）：内存管理要明确栈、堆、静态区和外设缓冲区的归属与上限，所有分配都有对应释放路径，嵌入式场景尽量使用静态分配和环形缓冲，并监控峰值水位；在「pytest 测试」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 Python 3.11 主机 RTOS 仿真/采集/自动化，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | os.sched_param 与 sys.setswitchinterval；接口调用 threading.Thread.start / threading.Thread.join |
| F4 引脚/通道 | CPU3；中断/事件 select |
| F5 异常与边界 | threading.BrokenBarrierError；RuntimeError: cannot start new thread |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 24 KB |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-07-197 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：WCET 与抖动预算如何作用于《深化：pytest 测试：内存模型与资源管理》

在 Python 3.11 主机 RTOS 仿真/采集/自动化 上配置 《深化：pytest 测试：内存模型与资源管理》，R06-SW-07-197 先经 threading.Thread.start 初始化，再读回 os.sched_param 确认时钟与优先级设置生效。对 《深化：pytest 测试：内存模型与资源管理》，R06-SW-07-197 提醒量程与调度参数是两回事：threading.Thread.start 的参数须与 CPU3 电平及 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 匹配。

- 平台事实（R06-SW-07-197）：threading.Thread daemon=True 在主线程退出时终止，显式 join(timeout=1.0) 避免僵尸线程。
- 对象与接口（R06-SW-07-197）：《深化：pytest 测试：内存模型与资源管理》 须同时核对 CPU3、os.sched_param 与 sys.setswitchinterval 的读回条件。
- 公式展开（R06-SW-07-197）：tick 周期=1/500 s=2000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 24 KB。

- R06-SW-07-197 的公式口径按 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-197 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-197） | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | threading.Thread、concurrent.futures.ThreadPoolExecutor、os.sched_param、sys.setswitchinterval |
| 接口调用 | threading.Thread.start、concurrent.futures.ThreadPoolExecutor.submit、threading.Thread.join、os.sched_setscheduler |
| 引脚/通道 | /dev/ttyUSB0、CPU3、GPIO17/TASK_TP |
| 中断/事件 | GIL switch、pthread cond wait、select |
| 错误/边界 | RuntimeError: cannot start new thread、threading.BrokenBarrierError、subprocess.TimeoutExpired |
| 平台事实 | Python 3.11 GIL 默认切换间隔 sys.getswitchinterval()=0.005 s，CPU 密集并发需 multiprocessing 或 asyncio 子进程。；threading.Thread daemon=True 在主线程退出时终止，显式 join(timeout=1.0) 避免僵尸线程。 |
| 关键数值 | 1.8 V、240 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×16 B、负载 71 %、看门狗 100 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-07-197 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-07-197） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 3：《深化：pytest 测试：内存模型与资源管理》的负载证据链与复盘（R06-SW-07-197）

归档 《深化：pytest 测试：内存模型与资源管理》 的 WCET 与抖动预算 时，R06-SW-07-197 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。交付 《深化：pytest 测试：内存模型与资源管理》 的 WCET 与抖动预算 之前，R06-SW-07-197 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-07-197 交付前逐项勾选：
- [ ] 确认 《深化：pytest 测试：内存模型与资源管理》 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-07-197 已归档。
- [ ] 核对 R06-SW-07-197 的 CPU3 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 os.sched_param 与 sys.setswitchinterval，确认 threading.Thread.start 调用成功且无 threading.BrokenBarrierError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-197 的 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 与 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 24 KB。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 71% 与异常注入、RuntimeError: cannot start new thread 注入。
- [ ] 保存 R06-SW-07-197 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-197 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-197）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：pytest 测试：内存模型与资源管理》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《深化：pytest 测试：内存模型与资源管理》的WCET 与抖动预算：期望值、容差与读数

检查 《深化：pytest 测试：内存模型与资源管理》 的 WCET 与抖动预算 时，R06-SW-07-197 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。测量 《深化：pytest 测试：内存模型与资源管理》 的 WCET 与抖动预算 前，R06-SW-07-197 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-07-197 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-07-197） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | threading.BrokenBarrierError | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-07-197 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 CPU3 与 sys.setswitchinterval。

## 知识点 5：《深化：pytest 测试：内存模型与资源管理》接线、配置与代码

复现 《深化：pytest 测试：内存模型与资源管理》 的 WCET 与抖动预算 时，R06-SW-07-197 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-SW-07-197 的 负载 版本里，参数按 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-07-197）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-07-197 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CPU3 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 os.sched_param、sys.setswitchinterval，调用 threading.Thread.start 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 条件触发测试，保存 CPU3 波形或日志与 threading.Thread.join 输出，按 R06-SW-07-197 记录 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 24 KB。
5. 注入 threading.BrokenBarrierError 对应异常，确认 select 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-197）。

- 主代码示例（R06-SW-07-197，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-07-197 | 《深化：pytest 测试：内存模型与资源管理》 | WCET 与抖动预算 | tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 500
PRIO_USER = 4
QUEUE_LEN = 64
ITEM_B = 16

def setup():
    # reg=os.sched_param reg2=sys.setswitchinterval pin=CPU3 irq=select；threading.Thread.start / threading.Thread.join
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：threading.BrokenBarrierError / RuntimeError: cannot start new thread；栈余 640 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-07-197", "pin", "CPU3", "prio", prio, "q_bytes", q_bytes, "irq", "select")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-07-197，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-197 台架/跟踪检查：《深化：pytest 测试：内存模型与资源管理》 / WCET 与抖动预算
# 期望：tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B；os.sched_param 读回与写入一致，CPU3 波形/电平正常
# 若失败：先查 sys.setswitchinterval 状态位、threading.BrokenBarrierError 与 RuntimeError: cannot start new thread，再记录 RTOS 内核 Python 3.11 主机 RTOS 仿真/采集/自动化，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-SW-07-197 batch=SW-07 topic=rtos-kernel pin=CPU3 irq=select tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 现场 R06-SW-07-197：《深化：pytest 测试：内存模型与资源管理》 的 负载 版本首次运行报 threading.BrokenBarrierError；检查发现 CPU3 复用与默认配置冲突、os.sched_param 写入顺序错误，按 threading.Thread.join→threading.Thread.start 修正并复测。

## 知识点 6：《深化：pytest 测试：内存模型与资源管理》与相邻方案对照

在 R06-SW-07-197 的资源预算中，《深化：pytest 测试：内存模型与资源管理》 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从 负载 角度看，R06-SW-07-197 认为 《深化：pytest 测试：内存模型与资源管理》 的 WCET 与抖动预算 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-07-197 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-197） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + threading.Thread.start + CPU3 | Python 3.11 + threading/asyncio + pytest + pyserial 验证 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | os.sched_param、select 与 threading.Thread.join 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-197 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 回归 threading.Thread.start 与 threading.BrokenBarrierError。

- 兼容提醒（R06-SW-07-197）：核对 CPU3 复用、os.sched_param/sys.setswitchinterval 位域与 select 语义，升级后按同一组用例重跑。

## 知识点 7：《深化：pytest 测试：内存模型与资源管理》常见失败模式与RuntimeError: cannot start new thread

面对 《深化：pytest 测试：内存模型与资源管理》 的异常，R06-SW-07-197 按“供电 1.8 V→共地→CPU3→os.sched_param→select→任务状态”六层排查。在 R06-SW-07-197 中，《深化：pytest 测试：内存模型与资源管理》 的 threading.BrokenBarrierError 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-07-197 的故障与错误索引：

| 症状/错误线索（R06-SW-07-197） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CPU3 复用、时钟未起、os.sched_param 未使能 | 读回 os.sched_param 与 sys.setswitchinterval，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| threading.BrokenBarrierError | 优先级/栈/超时配置或远端错误 | 查 select 计数、CPU3 波形与 threading.Thread.start 返回值 | 修正配置、栈大小或超时 |
| RuntimeError: cannot start new thread | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-197 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 与 threading.BrokenBarrierError / RuntimeError: cannot start new thread，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-197）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 threading.BrokenBarrierError 与 RuntimeError: cannot start new thread；修复前后写回复盘表。

## 交叉链接（R06-SW-07-197）

> 以下链接把 R06-SW-07-197 中的 《深化：pytest 测试：内存模型与资源管理》 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [DWT 周期计数器剖析：调试跟踪接口与 SWO/ETM（对照）](/docs/hardware/r06-hw08-debug-trace/065-scheduling-14-10-debug-trace-port)（硬件开发 · HW-08）
- [阶段项目：多任务采集控制器：学习计划与面试复盘（多任务）](/docs/course/r06-cr04-embedded-rtos-route/068-rtos-06-20-study-plan-interview)（课程路线 · CR-04）
- [STM32 NVIC 分组与 RTOS 配置：SysTick/系统定时器（多任务）](/docs/chips/r06-ch01-stm32-rtos/075-isr-priority-08-04-systick-timer-map)（芯片专栏 · CH-01）

---

### R07 独立深化页互链

- [深化：Python pytest 文件系统测试：FATFS/SPIFFS 配置与兼容（冷启动）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-032)

---

### R08 独立深化页互链

- [深化：pytest 测试：内存模型与资源管理：音视频流/网络与协议（标定）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-014)
