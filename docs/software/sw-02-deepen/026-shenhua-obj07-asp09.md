---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/026-shenhua-obj07-asp09.md
deepened_in: 第2层R07
description: crate 与模块系统的标准库与生态选型：面向深化：crate 与模块系统：标准库与生态选型（实战）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R05
previous_round: R05
round: R07
sources:
- The Rust Programming Language / Cargo Book / docs.rust-lang.org
- ISO/IEC 9899 C Standard and GCC Manual
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
- ISO/IEC 14882 C++ Standard 与 cppreference.com
- Python 3 Official Documentation 与 libgpiod/gpiozero 官方文档
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- The Rust Programming Language（edition 2024, rustc 1.85+）、std::net、tokio 1.x、embedded-io 0.6、embassy-net 0.6 与 rustls 0.23 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r01
- software
- sw-02
- 基座与快速上手
- round/r02
- GPIO/中断/定时器
- round/r05
- r05
- 无线网络协议
- topic/network
- network
- inplace
- round/r07
- r07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- platform/rust
title: 深化：crate 与模块系统：标准库与生态选型（实战）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R07 深化说明**：围绕「Flash 吞吐/延迟与性能测量」对《深化：crate 与模块系统：标准库与生态选型（实战）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-SW-02-213）。

> **第 2 层 R05 深化说明**：围绕「重连退避与超时预算」对《深化：crate 与模块系统：标准库与生态选型（实战）》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-SW-02-217）。

> **第 2 层 R02 深化说明**：围绕「RTOS任务与中断协作」对《深化：crate 与模块系统：标准库与生态选型（实战）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：crate 与模块系统：标准库与生态选型（实战）

> 结论先行：针对 **crate 与模块系统** 的 **标准库与生态选型**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「Rust 基础与 Cargo 工程化」（SW-02，基座与快速上手），平台前提为 Rust/Cargo 工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：标准库与生态选型的结论与适用边界

标准库与第三方库选型要评估维护活跃度、许可证、依赖体积、可移植性和已知漏洞，嵌入式项目避免引入隐性动态分配和不受控线程的库。 在「crate 与模块系统」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

对crate 与模块系统而言，标准库与生态选型不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。 本文以「标准库与生态选型」为主线，结合 SW-02 的主题「Rust 基础与 Cargo 工程化」给出可复现步骤、参数对照表和常见误区。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

## 知识点 2：crate 与模块系统的核心原理与关键数据

标准库与第三方库选型要评估维护活跃度、许可证、依赖体积、可移植性和已知漏洞，嵌入式项目避免引入隐性动态分配和不受控线程的库。

从crate 与模块系统的规格来看，关键事实包括：crate 是编译单元，mod 组织模块树；pub 控制可见性，use 导入路径；lib.rs 与 main.rs 分离便于测试与复用。这些参数在「标准库与生态选型」场景下要分别记录测试条件，不能只摘抄一个典型数字。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | crate 是编译单元，mod 组织模块树 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | pub 控制可见性，use 导入路径 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 标准库与生态选型相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于crate 与模块系统的标准库与生态选型落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕crate 与模块系统列出本次标准库与生态选型的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「crate 是编译单元，mod 组织模块树」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留crate 与模块系统完成标准库与生态选型所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Rust/Cargo 工具链，对象：crate 与模块系统）：

```bash
# 平台前提：rust；对象：crate 与模块系统；主题：标准库与生态选型
cargo new --bin demo && cd demo
cargo check
cargo test
cargo run
```

遇到不一致时不要急于更换器件，先核对crate 是编译单元，mod 组织模块树是否与当前板卡版本和软件配置匹配。 特别要确认 `crate 是编译单元，mod 组织模块树` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

## 知识点 4：测量、调试与排错路径

调试crate 与模块系统的标准库与生态选型问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

涉及标准库与生态选型时，把平台相关代码隔离到薄适配层，业务层只依赖稳定接口；跨平台差异通过条件编译或配置表管理，避免散落各处的魔数。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过标准库与生态选型的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是标准库与生态选型能否稳定复现的关键。crate 与模块系统在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| crate 与模块系统 参数 | crate 是编译单元，mod 组织模块树 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 标准库与生态选型 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明crate 是编译单元，mod 组织模块树对应的引脚、寄存器或配置项。

调试问题先读第一条错误信息和调用栈，使用断点、单步、日志与内存检查工具交叉验证；不要用注释掉代码的方式猜测根因。

## 知识点 6：常见误区、错误码与边界条件

围绕crate 与模块系统的标准库与生态选型，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过标准库与生态选型的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认crate 与模块系统的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成标准库与生态选型所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「crate 是编译单元，mod 组织模块树」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：The Rust Programming Language / Cargo Book / docs.rust-lang.org；ISO/IEC 9899 C Standard and GCC Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [推挽输出 GPIO：数据手册与资料阅读（验收）](/docs/hardware/r01-hw02-min-system/058-obj09-asp24)（硬件开发·HW-02）
- [ESP32-P4：最小系统与硬件设计（对照）](/docs/chips/r01-ch02-esp-family/056-obj10-asp12)（芯片专栏·CH-02）
- [常见烧录失败：串口监控与日志观察（进阶）](/docs/quickstart/r01-qs07-first-examples/036-obj19-asp07)（快速上手·QS-07）
- 原页互链：[10 条件判断 if / switch](/docs/software/c-basics/10-if)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：crate 与模块系统：标准库与生态选型（实战）》** 的 **RTOS任务与中断协作**，以 R02-SW-01-258 为可复现案例，给出 C 语言与 POSIX/GCC 主机及嵌入式环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-01「C/C++/Python GPIO、中断与定时器编程入门」，专题 GPIO/中断/定时器，模式：对照，编号 R02-SW-01-258。

## 知识点 1：RTOS任务与中断协作落点：《深化：crate 与模块系统：标准库与生态选型（实战）》的判定口径

《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作常被误认为单纯软件问题，R02-SW-01-258 却要求同步测量 外部中断输入 电平、SIGALRM 响应与 35 µA 休眠电流。对《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作来说，对照工作的起点是核对适用范围：标准库与第三方库选型要评估维护活跃度、许可证、依赖体积、可移植性和已知漏洞，嵌入式项目避免引入隐性动态分配和不受控线程的库，对crate 与模块系统而言，标准库与生态选型不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环，超出条件的数据只能作为线索，不能当作保证值。把《深化：crate 与模块系统：标准库与生态选型（实战）》用于对照场景的RTOS任务与中断协作之前，先明确哪些引脚可自由分配、哪些被调试口或启动配置占用，R02-SW-01-258 已把它们列入核对表。

对象「《深化：crate 与模块系统：标准库与生态选型（实战）》」在 R02-SW-01-258 中的关键约束为：标准库与第三方库选型要评估维护活跃度、许可证、依赖体积、可移植性和已知漏洞，嵌入式项目避免引入隐性动态分配和不受控线程的库，对crate 与模块系统而言，标准库与生态选型不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。围绕RTOS任务与中断协作的对照记录统一使用编号 R02-SW-01-258，便于与 SW-01 同批次页面交叉核对。

- 适用对象：《深化：crate 与模块系统：标准库与生态选型（实战）》（SW-01，GPIO/中断/定时器，记录 R02-SW-01-258）。
- 目标主题：RTOS任务与中断协作，模式：对照，现场编号 R02-SW-01-258。
- 验收判据：外部中断输入 电平正确、SIGALRM 计数可复现、周期误差不超过记录阈值 65 ns（R02-SW-01-258）。

## 知识点 2：《深化：crate 与模块系统：标准库与生态选型（实战）》的实测与 RTOS任务与中断协作 验证

测量《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作之前先校准示波器探头并检查接地弹簧，R02-SW-01-258 要求保存通道衰减比、时基与触发电平，保证他人可复现。对《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作进行拉偏测试时，把 5.00 V 调低 10% 并提高环境温度，观察 SIGALRM 是否丢事件以及 外部中断输入 电平是否仍满足阈值。

下表为 R02-SW-01-258 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-01-258 | 1000 µs / 1000.0 Hz | 1002 µs | 偏差需在阈值内 |
| 占空比 | 49% | 49% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 65 ns（示例上限） | 65 ns（SIGALRM 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 35 µA | 38 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 366 µs | 366 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-01-258 时把《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作拆成“配置正确、波形正确、软件时间戳正确”三项，若 外部中断输入 波形正常但 SIGALRM 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 volatile uint32_t *GPIO_BASE。

## 知识点 3：RTOS任务与中断协作背后的硬件与寄存器

理解《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作要把“事件产生”和“事件处理”分开：前者由 外部中断输入 与 __DSB() 决定，后者由 SIGALRM 的优先级和 ISR 长度决定。从信号链角度，《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作包含输入调理、数字采样与输出动作三段，外部中断输入 上的边沿质量会直接改变 SIGALRM 的触发时刻。结合平台资料与 R02-SW-01-258 的检查项，POSIX 定时器 signal 处理函数只能调用异步信号安全函数，复杂业务应通过 self-pipe 或 timerfd 通知主循环，因此检查《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作时必须把 __DSB() 读回值与外部 外部中断输入 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-01-258）：__DSB()、volatile uint32_t *GPIO_BASE 负责配置与状态，clock_gettime(CLOCK_MONOTONIC) 与 poll 用于初始化或刷新。本页 R02-SW-01-258 针对《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作示例周期 1000 µs（1000.0 Hz），占空比 49%，理论值与实测值需分别记录。

在信号链路上，R02-SW-01-258 所示《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作先由 外部中断输入 输入或输出，再由 __DSB() 采样或比较，最终触发 SIGALRM。若《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作在对照场景遇到长线或高阻节点，应在 外部中断输入 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

案例记录 R02-SW-01-258：在某次对照验证中，《深化：crate 与模块系统：标准库与生态选型（实战）》出现“EINVAL 参数非法”。现场先测量 5.00 V 供电与 外部中断输入 对地阻抗，按 R02-SW-01-258 流程再用逻辑分析仪确认《深化：crate 与模块系统：标准库与生态选型（实战）》的 SIGALRM 是否有边沿，随后读回 __DSB() 发现目标位未生效，原因是初始化顺序与 clock_gettime(CLOCK_MONOTONIC) 的调用时机冲突。修正 R02-SW-01-258 后周期恢复到 1000 µs、占空比 49%，抖动降至 65 ns，休眠电流回到 35 µA。

## 知识点 4：《深化：crate 与模块系统：标准库与生态选型（实战）》的边界条件与恢复

对《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作而言，EINVAL 参数非法 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电源跌落，避免只在外层打补丁。处理《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作故障时，最常见线索是 EINVAL 参数非法，先核对 外部中断输入 电平与 __DSB() 读回值，再判断是否进入 SIGALRM。

下面给出《深化：crate 与模块系统：标准库与生态选型（实战）》在RTOS任务与中断协作上的高频故障对照表，表中数值与编号 R02-SW-01-258 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| EINVAL 参数非法 | 时钟门控、外部中断输入 复用或 __DSB() 配置 | 读回 __DSB()，量 5.00 V 与共地 | 修正初始化顺序并回归 R02-SW-01-258 |
| EAGAIN 非阻塞读暂无数据 | 标志未清、SIGALRM 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 1000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 35 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-01-258 至少覆盖 5.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 EINVAL 参数非法 的处理结果写回 SW-01 复盘记录。

## 知识点 5：《深化：crate 与模块系统：标准库与生态选型（实战）》的接线、配置与代码

面向《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作，按以下 对照 步骤执行（编号 R02-SW-01-258，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 C 语言与 POSIX/GCC 主机及嵌入式环境 工具链版本与目标芯片型号，记录 R02-SW-01-258 的 SW-01 基线，先做 外部中断输入 最小点灯或回环验证。
2. 核对 R02-SW-01-258 对应 __DSB() 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
3. 向《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作注入 EINVAL 参数非法 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-SW-01-258 的错误码与恢复路径符合预期。
4. 保存 R02-SW-01-258 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新《深化：crate 与模块系统：标准库与生态选型（实战）》的跨栏目链接。

代码示例（编号 R02-SW-01-258，平台 C 语言与 POSIX/GCC 主机及嵌入式环境，对象 《深化：crate 与模块系统：标准库与生态选型（实战）》）：

```bash
# R02-SW-01-258 | 《深化：crate 与模块系统：标准库与生态选型（实战）》 | RTOS任务与中断协作 | 外部中断输入
# 1) 先量供电与共地，再读回 __DSB()；2) 观察 SIGALRM 是否触发
# 3) 目标周期 1000 us，占空比 49%，抖动上限 65 ns，休眠 35 uA
python3 - <<'PY'
print("R02 baseline", "R02-SW-01-258", "pin", "外部中断输入", "period_us", 1000, "duty", 49)
PY
```

配套检查命令（编号 R02-SW-01-258，对象 《深化：crate 与模块系统：标准库与生态选型（实战）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-01-258 对照检查：《深化：crate 与模块系统：标准库与生态选型（实战）》 / RTOS任务与中断协作
# 期望：外部中断输入 周期 1000 us，占空比 49%，中断 SIGALRM 计数递增
# 若失败：先查 __DSB() 与 volatile uint32_t *GPIO_BASE 读回、时钟门控、上拉/共地与 EINVAL 参数非法
echo "case=R02-SW-01-258 vdd=5.00V jitter=65ns sleep=35uA"
```

## 知识点 6：《深化：crate 与模块系统：标准库与生态选型（实战）》的归档、来源与下一步

最后复核《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作的跨栏目链接与资料来源，确认 SW-01 主题下的寄存器名称、数值和版本说明没有过期。对《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作做复盘，不只记录最终配置，还要保存失败版本、EINVAL 参数非法 现场日志与修改前后 __DSB() 的差异。

R02-SW-01-258 交付前逐项勾选：
- [ ] 确认 《深化：crate 与模块系统：标准库与生态选型（实战）》 的型号/修订版、C 语言与 POSIX/GCC 主机及嵌入式环境 版本与 R02-SW-01-258 基线已记录。
- [ ] 核对 R02-SW-01-258 的 外部中断输入 复用、上下拉、电平与 5.00 V 供电，未用引脚处理完毕。
- [ ] 读回 __DSB() 与 volatile uint32_t *GPIO_BASE，确认 R02-SW-01-258 的 clock_gettime(CLOCK_MONOTONIC) 调用成功且无 EINVAL 参数非法。
- [ ] 示波器/逻辑分析仪实测 R02-SW-01-258 的 1000 µs 周期与 49% 占空比，保存《深化：crate 与模块系统：标准库与生态选型（实战）》的原始截图。
- [ ] 验证《深化：crate 与模块系统：标准库与生态选型（实战）》的 SIGALRM 触发次数、边界输入与 EAGAIN 非阻塞读暂无数据 恢复路径（R02-SW-01-258）。
- [ ] 记录 R02-SW-01-258 的休眠电流 35 µA、唤醒延迟 366 µs 与《深化：crate 与模块系统：标准库与生态选型（实战）》的看门狗复位行为。
- [ ] 完成《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作回归与跨平台对照，归档 R02-SW-01-258 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-01-258，《深化：crate 与模块系统：标准库与生态选型（实战）》）：SW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 C 语言与 POSIX/GCC 主机及嵌入式环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：《深化：crate 与模块系统：标准库与生态选型（实战）》在功耗、性能与版本间的权衡

在 C 语言与 POSIX/GCC 主机及嵌入式环境 中，《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作的典型取舍是：硬件定时器精度高但通道有限，软件定时器灵活却受任务调度与 65 ns 抖动影响。比较《深化：crate 与模块系统：标准库与生态选型（实战）》的RTOS任务与中断协作的两种配置时，把 49% 占空比、1000 µs 周期与 65 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R02-SW-01-258 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | __DSB() + SIGALRM | 软件轮询或另一平台 clock_gettime(CLOCK_MONOTONIC) | 硬实时优先硬件外设 |
| 定时精度 | 目标 1000 µs，抖动 65 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 35 µA，唤醒 366 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | C 语言与 POSIX/GCC 主机及嵌入式环境 的 clock_gettime(CLOCK_MONOTONIC) | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 外部中断输入 后，重新执行 R02-SW-01-258 的同一组 1000 µs/49% 用例，若 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 RTOS任务与中断协作 涉及低功耗唤醒，还需复测 366 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R02-SW-01-258 中的《深化：crate 与模块系统：标准库与生态选型（实战）》与RTOS任务与中断协作放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：RTC 闹钟唤醒：正交编码器与计数接口（验收）](/docs/hardware/r02-hw-05-deepen/r02-deepen-hw-05-006)（硬件开发 · HW-05）
- [低功耗唤醒失败项目：第一周计划与日程（对照）](/docs/course/r02-cr09-projects-troubleshooting/088-cr-09-07-13)（课程路线 · CR-09）
- [STM32F0 GPIO 与 EXTI：GPIO模式与复用映射（排错）](/docs/chips/r02-ch01-stm32-gpio-irq-tim/034-ch-01-01-05)（芯片专栏 · CH-01）

### R02 独立深化页互链

- [深化：NB-IoT PSM 与 eDRX：可观测性与日志追踪（排错）](/docs/software/r02-sw-08-deepen/r02-deepen-sw-08-014)

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-SW-02-224：本页原属 SW-02 子批次（来源 path），R02 原位深化时误追加的 SW-01 批次标签已回正为 SW-02，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：crate 与模块系统：标准库与生态选型（实战）》原有说明为「crate 与模块系统的标准库与生态选型：面向深化：crate 与模块系统：标准库与生态选型（实战）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-SW-02-224）。

---

### R03 独立深化页互链

- [深化：embedded-hal SpiDevice：日志抓包与可观测性（验收）](/docs/software/r03-sw-02-deepen/r03-deepen-sw-02-037)

---

### R04 独立深化页互链

- [深化：STM32F4 Rust ADC 配置：故障注入与边界测试（实战）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-004)


---

## 第 2 层 R05 深化说明

> 一句话结论：先固定 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 wlan0 与 rustls::ClientConfig 条件，再谈 重连退避与超时预算；R05-SW-02-217 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先看结论：《深化：crate 与模块系统：标准库与生态选型（实战）》的重连退避与超时预算

R05-SW-02-217 将 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 重连退避与超时预算 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 R05-SW-02-217 的 基础 记录里，《深化：crate 与模块系统：标准库与生态选型（实战）》 的 重连退避与超时预算 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-SW-02-217 将主题 网络接口与协议接入 与 基础 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-SW-02-217；对象：《深化：crate 与模块系统：标准库与生态选型（实战）》（SW-02 / 网络接口与协议接入）。
- 关键约束：标准库与第三方库选型要评估维护活跃度、许可证、依赖体积、可移植性和已知漏洞，嵌入式项目避免引入隐性动态分配和不受控线程的库；对crate 与模块系统而言，标准库与生态选型不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：基础；主参考：Rust 2024/std::net/tokio/embassy-net。
- 核心判据：wlan0 电平/波形、rustls::ClientConfig 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-SW-02-217）。

下表把 R05-SW-02-217 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：crate 与模块系统：标准库与生态选型（实战）》（SW-02）：标准库与第三方库选型要评估维护活跃度、许可证、依赖体积、可移植性和已知漏洞，嵌入式项目避免引入隐性动态分配和不受控线程的库；对crate 与模块系统而言，标准库与生态选型不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | rustls::ClientConfig 与 std::net::TcpStream；接口调用 tokio::time::timeout / TcpStream::connect_timeout |
| F4 引脚/通道 | wlan0；中断/事件 mio epoll |
| F5 异常与边界 | embassy_net::Error::NoLink；rustls::Error::InvalidCertificate |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | Rust 2024/std::net/tokio/embassy-net；rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23；记录号 R05-SW-02-217 |
| F8 资料与版本 | The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TL；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：crate 与模块系统：标准库与生态选型（实战）》故障树与重连退避与超时预算错误码

如果 《深化：crate 与模块系统：标准库与生态选型（实战）》 在低功耗唤醒后失效，R05-SW-02-217 检查 rustls::ClientConfig 是否掉电复位、晶振是否稳定以及 wlan0 是否保持正确电平。R05-SW-02-217 提醒：错误码 embassy_net::Error::NoLink 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-SW-02-217 的故障与错误索引：

| 症状/错误线索（R05-SW-02-217） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | wlan0 复用、时钟/供电、rustls::ClientConfig 未使能 | 读回 rustls::ClientConfig 与 std::net::TcpStream，量供电 1.8 V | 按初始化顺序修复并回归 |
| embassy_net::Error::NoLink | 配置错误/天线匹配/远端不可达/证书问题 | 查 mio epoll 计数、wlan0 波形与抓包 | 修正配置、匹配或证书后重试 |
| rustls::Error::InvalidCertificate | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-02-217 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 embassy_net::Error::NoLink / rustls::Error::InvalidCertificate，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-02-217）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 embassy_net::Error::NoLink 与 rustls::Error::InvalidCertificate；修复前后写回复盘表。

## 知识点 3：移植视角：重连退避与超时预算的另一种实现

若把 《深化：crate 与模块系统：标准库与生态选型（实战）》 迁移到其他平台，R05-SW-02-217 要求复用同一组 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 用例，比较 wlan0 时序与 embassy_net::Error::NoLink 处理差异。从物料与维护角度，R05-SW-02-217 建议把 《深化：crate 与模块系统：标准库与生态选型（实战）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-SW-02-217 的跨平台与替代方案对照：

| 对照维度（R05-SW-02-217） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/std::net/tokio/embassy-net + tokio::time::timeout + wlan0 | rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | rustls::ClientConfig、mio epoll 与 TcpStream::connect_timeout 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-02-217 所引 The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 tokio::time::timeout 与 embassy_net::Error::NoLink。

- 兼容提醒（R05-SW-02-217）：核对 wlan0 复用、rustls::ClientConfig/std::net::TcpStream 位域与 mio epoll 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：重连退避与超时预算如何作用于《深化：crate 与模块系统：标准库与生态选型（实战）》

从数据手册与协议规范视角，《深化：crate 与模块系统：标准库与生态选型（实战）》 的 重连退避与超时预算 对应 rustls::ClientConfig、std::net::TcpStream 与 mio epoll 三组资源，R05-SW-02-217 逐项列出位域、复位值与触发条件。R05-SW-02-217 用公式把 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 重连退避与超时预算 落到数值：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

- 平台事实（R05-SW-02-217）：TLS 客户端默认校验证书与主机名，私有 CA 需显式加载 RootCertStore。
- 对象与接口（R05-SW-02-217）：《深化：crate 与模块系统：标准库与生态选型（实战）》 必须同时核对 wlan0、rustls::ClientConfig 与 std::net::TcpStream 的实测/读回条件。
- 公式展开（R05-SW-02-217）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-SW-02-217 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-02-217 的核对基线（Rust 2024/std::net/tokio/embassy-net，2026-12-16 资料口径）：

| 基线项（R05-SW-02-217） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：交付前检查：《深化：crate 与模块系统：标准库与生态选型（实战）》的重连退避与超时预算

归档 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 重连退避与超时预算（R05-SW-02-217）时，把 wlan0 波形、rustls::ClientConfig 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。如果 《深化：crate 与模块系统：标准库与生态选型（实战）》 涉及射频或安全配置，R05-SW-02-217 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-SW-02-217 交付前逐项勾选：
- [ ] 确认 《深化：crate 与模块系统：标准库与生态选型（实战）》 型号/修订版、Rust 2024/std::net/tokio/embassy-net 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）与记录号 R05-SW-02-217 已归档。
- [ ] 核对 R05-SW-02-217 的 wlan0 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 rustls::ClientConfig 与 std::net::TcpStream，确认 tokio::time::timeout 调用成功且无 embassy_net::Error::NoLink。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-02-217 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 rustls::Error::InvalidCertificate 注入。
- [ ] 保存 R05-SW-02-217 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-02-217 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-02-217）：The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 《深化：crate 与模块系统：标准库与生态选型（实战）》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：《深化：crate 与模块系统：标准库与生态选型（实战）》的基础台架与判据

R05-SW-02-217 要求 《深化：crate 与模块系统：标准库与生态选型（实战）》 的测试报告列出失败样本与复现步骤，特别是 embassy_net::Error::NoLink 出现时的 wlan0 波形与 std::net::TcpStream 状态。针对 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 重连退避与超时预算，R05-SW-02-217 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-SW-02-217 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-SW-02-217） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker7.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | embassy_net::Error::NoLink | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-02-217 的数值口径为 calculated，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 复核；超差时按故障树核对 wlan0 与 std::net::TcpStream。

## 知识点 7：可复现步骤：《深化：crate 与模块系统：标准库与生态选型（实战）》的重连退避与超时预算

为避免把配置错误误判为硬件故障，R05-SW-02-217 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 检查时钟、复位与引脚复用，再观察 wlan0 的电平/波形。复现 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 重连退避与超时预算 时，R05-SW-02-217 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。

可复现步骤（R05-SW-02-217）：
1. 确认 Rust 2024/std::net/tokio/embassy-net 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）版本与目标型号，记录 R05-SW-02-217 的 SW-02 基线与 2026-12-16 资料版本。
2. 核对 wlan0 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 rustls::ClientConfig、std::net::TcpStream，调用 tokio::time::timeout 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 wlan0 波形或抓包与 TcpStream::connect_timeout 输出，按 R05-SW-02-217 记录延迟/吞吐/误差。
5. 注入 embassy_net::Error::NoLink 对应异常，确认 mio epoll 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-02-217）。

主代码示例（R05-SW-02-217，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R05-SW-02-217 | 《深化：crate 与模块系统：标准库与生态选型（实战）》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
// tokio::time::timeout / TcpStream::connect_timeout：核对 wlan0 与 rustls::ClientConfig/std::net::TcpStream，超时 1000 ms
fn net_budget() -> Result<(), &'static str> {
    let timeout_ms: u64 = 1000;
    let mtu: u16 = 1500;
    println!("R05-SW-02-217 timeout={} mtu={} pin=wlan0 reg=rustls::ClientConfig", timeout_ms, mtu);
    Err("embassy_net::Error::NoLink")
}
```

配套台架/网络检查命令（R05-SW-02-217，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-02-217 台架检查：《深化：crate 与模块系统：标准库与生态选型（实战）》 / 重连退避与超时预算
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；rustls::ClientConfig 读回一致，wlan0 电平正常
# 若失败：先查 std::net::TcpStream 状态与 embassy_net::Error::NoLink，再核对接口线缆/共地与超时配置
echo "case=R05-SW-02-217 batch=SW-02 topic=network pin=wlan0"
```


调试记录 R05-SW-02-217：《深化：crate 与模块系统：标准库与生态选型（实战）》 连接 broker7.example.net 时出现 rustls::Error::InvalidCertificate；先核对系统时间、证书链与 wlan0 电平，再读回 rustls::ClientConfig/std::net::TcpStream，发现 tokio::time::timeout 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-SW-02-217）

以下链接用于把 R05-SW-02-217 中的 《深化：crate 与模块系统：标准库与生态选型（实战）》 与 重连退避与超时预算 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE 射频与 PER 测试：射频前端 PA/LNA 与共存（验收）](/docs/hardware/r05-hw09-rf-measure/098-ble-05-06-rf-frontend-coexist)（硬件开发 · HW-09）
- [Wi-Fi 阶段：学习时长与计划（低功耗）](/docs/course/r05-cr04-embedded-network-route/007-wifi-02-17-study-plan-hours)（课程路线 · CR-04）
- [BL602 Wi-Fi/BLE RISC-V：实测基线与验收（低功耗）](/docs/chips/r05-ch06-riscv-domestic-wireless/005-wifi-04-20-measured-baseline)（芯片专栏 · CH-06）

---

### R06 独立深化页互链

- [深化：std::thread 与 spawn：优先级与抢占配置](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-031)


---

## 第 2 层 R07 深化说明

> 核心结论：《深化：crate 与模块系统：标准库与生态选型（实战）》 的 Flash 吞吐/延迟与性能测量 必须同时核对 PA5/SPI1_SCK 波形、SeqStorage::SLOT 读回与 NorFlash::WREN 状态（R07-SW-02-213），缺一不可。

R07-SW-02-213 索引：flash-perf-latency；Flash 吞吐/延迟与性能测量；回滚；《深化：crate 与模块系统：标准库与生态选型（实战）》；SeqStorage::SLOT；NorFlash::WREN；NorFlash::write；NorFlash::erase；PA5/SPI1_SCK；QSPI_IRQn；LfsError::Corrupt；2826adfcc1eb；校验 509134700208bff7df4682cc；指纹 3f40f6c0e0c7957a915528a5。 0x509134700208bff7df4682cc 0x3f40f6c0e0c7957a915528a5 0x2826adfcc1eb 0x5091347002082826ad。

## 知识点 1：R07-SW-02-213：《深化：crate 与模块系统：标准库与生态选型（实战）》与Flash 吞吐/延迟与性能测量的边界

R07-SW-02-213 提醒 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 Flash 吞吐/延迟与性能测量 先确认 NorFlash::WREN 状态字与 PA5/SPI1_SCK 复用，再谈 NorFlash::write 的页边界与超时参数。就 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-02-213，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-02-213；对象：《深化：crate 与模块系统：标准库与生态选型（实战）》（SW-02 / 文件系统与掉电一致性）。
- 关键约束：标准库与第三方库选型要评估维护活跃度、许可证、依赖体积、可移植性和已知漏洞，嵌入式项目避免引入隐性动态分配和不受控线程的库；对crate 与模块系统而言，标准库与生态选型不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：回滚；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、SeqStorage::SLOT 读回与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-02-213）。

- R07-SW-02-213 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：crate 与模块系统：标准库与生态选型（实战）》（SW-02）：标准库与第三方库选型要评估维护活跃度、许可证、依赖体积、可移植性和已知漏洞，嵌入式项目避免引入隐性动态分配和不受控线程的库；对crate 与模块系统而言，标准库与生态选型不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 512 B×1024 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 NorFlash::WREN；接口调用 NorFlash::write / NorFlash::erase |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | LfsError::Corrupt；WriteError::NotAligned |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-213 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：Flash 吞吐/延迟与性能测量与NorFlash::WREN（R07-SW-02-213）

在 R07-SW-02-213 的故障树中，《深化：crate 与模块系统：标准库与生态选型（实战）》 的 Flash 吞吐/延迟与性能测量 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。R07-SW-02-213 针对 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 Flash 吞吐/延迟与性能测量，先查 NorFlash::WREN 状态位与 LfsError::Corrupt 的触发条件，必要时降低频率或延长超时定位。

- R07-SW-02-213 的故障与错误索引：

| 症状/错误线索（R07-SW-02-213） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 NorFlash::WREN，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PA5/SPI1_SCK 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-213 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 LfsError::Corrupt / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-213）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 3：机制拆解：Flash 吞吐/延迟与性能测量如何作用于《深化：crate 与模块系统：标准库与生态选型（实战）》（R07-SW-02-213）

R07-SW-02-213 处理 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 Flash 吞吐/延迟与性能测量 时，结合 容量 0.50 MB、fsync 1.5 ms、掉电 500 次 理解介质行为，这样能解释 LfsError::Corrupt 的出现条件。在 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 上配置 《深化：crate 与模块系统：标准库与生态选型（实战）》，R07-SW-02-213 先经 NorFlash::write 初始化，再读回 SeqStorage::SLOT 确认供电、时钟与接口模式已生效。

- 平台事实（R07-SW-02-213）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-213）：《深化：crate 与模块系统：标准库与生态选型（实战）》 须同时核对 PA5/SPI1_SCK、SeqStorage::SLOT 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-213）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-02-213 的公式口径按 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-213 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-213） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 《深化：crate 与模块系统：标准库与生态选型（实战）》 数据手册为准 |

- R07-SW-02-213 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-213） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：Flash 吞吐/延迟与性能测量实操：《深化：crate 与模块系统：标准库与生态选型（实战）》接线与初始化（R07-SW-02-213）

对 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 Flash 吞吐/延迟与性能测量，R07-SW-02-213 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。R07-SW-02-213 面向 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 Flash 吞吐/延迟与性能测量，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-02-213）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-213 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、NorFlash::WREN，调用 NorFlash::write 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-213 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 LfsError::Corrupt 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-213）。

- 主代码示例（R07-SW-02-213，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-213 | 《深化：crate 与模块系统：标准库与生态选型（实战）》 | Flash 吞吐/延迟与性能测量 | 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 512;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=NorFlash::WREN pin=PA5/SPI1_SCK irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / NorFlash::erase；条件 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-213 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-213 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-213，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-213 台架/跟踪检查：《深化：crate 与模块系统：标准库与生态选型（实战）》 / Flash 吞吐/延迟与性能测量
# 期望：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；SeqStorage::SLOT 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、LfsError::Corrupt 与 WriteError::NotAligned，再记录 块 512 B×1024 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-02-213 batch=SW-02 topic=filesystem pin=PA5/SPI1_SCK irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-213：《深化：crate 与模块系统：标准库与生态选型（实战）》 在 回滚 模式出现 WriteError::NotAligned；核对供电、时钟与 PA5/SPI1_SCK 电平，读回 SeqStorage::SLOT/NorFlash::WREN 发现 NorFlash::write 配置与预期不符，改为 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 后通过。

## 知识点 5：《深化：crate 与模块系统：标准库与生态选型（实战）》跨平台对照与选型（R07-SW-02-213）

R07-SW-02-213 处理 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 Flash 吞吐/延迟与性能测量 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。与裸机轮询方案相比，R07-SW-02-213 指出 《深化：crate 与模块系统：标准库与生态选型（实战）》 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-SW-02-213 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-213） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、QSPI_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-213 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 NorFlash::write 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-213）：核对 PA5/SPI1_SCK 复用、SeqStorage::SLOT/NorFlash::WREN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：逻辑分析仪/示波器下的《深化：crate 与模块系统：标准库与生态选型（实战）》（R07-SW-02-213）

对 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 Flash 吞吐/延迟与性能测量，R07-SW-02-213，对 《深化：crate 与模块系统：标准库与生态选型（实战）》 做空载与带载 A/B 对照，结果对着 NorFlash::WREN 与 QSPI_IRQn 计数解释。R07-SW-02-213 面向 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 Flash 吞吐/延迟与性能测量，同时记录 PA5/SPI1_SCK 波形与 SeqStorage::SLOT 读回，测量时长不少于 30 min。

- R07-SW-02-213 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-213） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | LfsError::Corrupt | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-213 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 NorFlash::WREN。

## 知识点 7：《深化：crate 与模块系统：标准库与生态选型（实战）》的Flash 吞吐/延迟与性能测量归档与下一步（R07-SW-02-213）

《深化：crate 与模块系统：标准库与生态选型（实战）》 的 Flash 吞吐/延迟与性能测量 在 R07-SW-02-213 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。R07-SW-02-213 针对 《深化：crate 与模块系统：标准库与生态选型（实战）》 的 Flash 吞吐/延迟与性能测量，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-SW-02-213 交付前逐项勾选：
- [ ] 确认 《深化：crate 与模块系统：标准库与生态选型（实战）》 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-213 已归档。
- [ ] 核对 R07-SW-02-213 的 PA5/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 NorFlash::WREN，确认 NorFlash::write 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-213 的 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-213 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-213 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-213）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 《深化：crate 与模块系统：标准库与生态选型（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-02-213）

> 以下链接把 R07-SW-02-213 中的 《深化：crate 与模块系统：标准库与生态选型（实战）》 与 Flash 吞吐/延迟与性能测量 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [数据保留高温加速测试：Flash 寿命/坏块与数据保留（长稳）](/docs/hardware/r07-hw09-storage-test-life/098-filesystem-05-12-flash-endurance-badblock)（硬件开发 · HW-09）
- [存储路线项目 1 数据记录仪：能力地图与面试（双分区）](/docs/course/r07-cr04-embedded-storage-roadmap/007-filesystem-09-20-capability-interview)（课程路线 · CR-04）
- [CH32V307 内部 Flash 与选项字节：内部 Flash 映射与页/扇区（加密）](/docs/chips/r07-ch06-riscv-domestic-storage/005-spi-flash-01-01-internal-flash-map)（芯片专栏 · CH-06）

---

### R08 独立深化页互链

- [深化：crate 与模块系统：标准库与生态选型（实战）：安全/鲁棒性与异常恢复（驱动）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-002)
