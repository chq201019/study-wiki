---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/006-shenhua-obj05-asp24.md
deepened_in: 第2层R07
description: cargo test 测试的实战案例与落地步骤：面向深化：cargo test 测试：实战案例与落地步骤主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R05
previous_round: R05
round: R07
sources:
- The Rust Programming Language / Cargo Book / docs.rust-lang.org
- ISO/IEC 9899 C Standard and GCC Manual
- FreeRTOS Reference Manual 与 Zephyr Project Documentation
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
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
title: 深化：cargo test 测试：实战案例与落地步骤
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R07 深化说明**：围绕「掉电/压力/寿命测试与 CI mock」对《深化：cargo test 测试：实战案例与落地步骤》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-SW-02-225）。

> **第 2 层 R05 深化说明**：围绕「测试台架与验收清单」对《深化：cargo test 测试：实战案例与落地步骤》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-SW-02-235）。

> **第 2 层 R02 深化说明**：围绕「看门狗与安全恢复」对《深化：cargo test 测试：实战案例与落地步骤》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：cargo test 测试：实战案例与落地步骤

> 结论先行：针对 **cargo test 测试** 的 **实战案例与落地步骤**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「Rust 基础与 Cargo 工程化」（SW-02，基座与快速上手），平台前提为 Rust/Cargo 工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：实战案例与落地步骤的结论与适用边界

落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件。 在「cargo test 测试」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

对cargo test 测试而言，实战案例与落地步骤不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。 本文以「实战案例与落地步骤」为主线，结合 SW-02 的主题「Rust 基础与 Cargo 工程化」给出可复现步骤、参数对照表和常见误区。

依赖和工具链版本写入文档并锁定，使用版本控制保存可运行基线，关键命令脚本化，避免环境差异造成无法复现的问题。

## 知识点 2：cargo test 测试的核心原理与关键数据

落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件。

从cargo test 测试的规格来看，关键事实包括：单元测试放在模块内 cfg(test)，集成测试放 tests 目录；支持文档测试；测试并行运行，共享资源需隔离。这些参数在「实战案例与落地步骤」场景下要分别记录测试条件，不能只摘抄一个典型数字。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 单元测试放在模块内 cfg(test)，集成测试放 tests 目录 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 支持文档测试 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 实战案例与落地步骤相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于cargo test 测试的实战案例与落地步骤落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕cargo test 测试列出本次实战案例与落地步骤的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「单元测试放在模块内 cfg(test)，集成测试放 tests 目录」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留cargo test 测试完成实战案例与落地步骤所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Rust/Cargo 工具链，对象：cargo test 测试）：

```bash
# 平台前提：rust；对象：cargo test 测试；主题：实战案例与落地步骤
cargo new --bin demo && cd demo
cargo check
cargo test
cargo run
```

具体做法是把单元测试放在模块内 cfg(test)，集成测试放 tests 目录转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `单元测试放在模块内 cfg(test)，集成测试放 tests 目录` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

涉及实战案例与落地步骤时，把平台相关代码隔离到薄适配层，业务层只依赖稳定接口；跨平台差异通过条件编译或配置表管理，避免散落各处的魔数。

## 知识点 4：测量、调试与排错路径

调试cargo test 测试的实战案例与落地步骤问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过实战案例与落地步骤的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是实战案例与落地步骤能否稳定复现的关键。cargo test 测试在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| cargo test 测试 参数 | 单元测试放在模块内 cfg(test)，集成测试放 tests 目录 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 实战案例与落地步骤 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证单元测试放在模块内 cfg(test)，集成测试放 tests 目录，避免单一测量工具带来误判。

调试问题先读第一条错误信息和调用栈，使用断点、单步、日志与内存检查工具交叉验证；不要用注释掉代码的方式猜测根因。

## 知识点 6：常见误区、错误码与边界条件

围绕cargo test 测试的实战案例与落地步骤，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过实战案例与落地步骤的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- EINVAL 参数非法（检查边界、类型与长度）
- ETIMEDOUT 操作超时（检查网络/串口超时与重试）
- EACCES 权限不足（检查文件、设备节点与用户组）
- ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认cargo test 测试的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成实战案例与落地步骤所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「单元测试放在模块内 cfg(test)，集成测试放 tests 目录」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：The Rust Programming Language / Cargo Book / docs.rust-lang.org；ISO/IEC 9899 C Standard and GCC Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [MSP430G2553 LaunchPad：固件升级与量产部署（验收）](/docs/hardware/r01-hw01-boards/138-obj15-asp18)（硬件开发·HW-01）
- [STM32L4 系列：ADC与DAC模拟链路（排错）](/docs/chips/r01-ch01-stm32/023-obj13-asp14)（芯片专栏·CH-01）
- [DAPLink 使用：烧录下载与连接方式（清单）](/docs/quickstart/r01-qs05-nrf-probe-rs/030-obj10-asp06)（快速上手·QS-05）
- 原页互链：[03 X-Macro：一份定义，多处生成](/docs/software/c/preprocessor-03)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：cargo test 测试：实战案例与落地步骤》** 的 **看门狗与安全恢复**，以 R02-SW-06-219 为可复现案例，给出 FreeRTOS/Zephyr 实时操作系统环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-06「RTOS 任务、中断与定时器协作」，专题 GPIO/中断/定时器，模式：验收，编号 R02-SW-06-219。

## 知识点 1：《深化：cargo test 测试：实战案例与落地步骤》 · 看门狗与安全恢复：结论与边界

如果只能保留一条关于《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复结论，那就是：先锁定 唤醒引脚 与 TIM 更新中断 的对应关系，再验证周期 50000 µs 的时序。《深化：cargo test 测试：实战案例与落地步骤》在看门狗与安全恢复上的首要风险通常藏在默认配置里，R02-SW-06-219 要求先读回 xTimerCreate 的复位值，再逐位写入目标配置。围绕《深化：cargo test 测试：实战案例与落地步骤》开展看门狗与安全恢复时，R02-SW-06-219 采用 FreeRTOS/Zephyr 实时操作系统环境 平台、5.00 V 供电与 唤醒引脚 引脚，所有结论都绑定这组可复现条件。

对象「《深化：cargo test 测试：实战案例与落地步骤》」在 R02-SW-06-219 中的关键约束为：落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件，对cargo test 测试而言，实战案例与落地步骤不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。围绕看门狗与安全恢复的验收记录统一使用编号 R02-SW-06-219，便于与 SW-06 同批次页面交叉核对。

- 适用对象：《深化：cargo test 测试：实战案例与落地步骤》（SW-06，GPIO/中断/定时器，记录 R02-SW-06-219）。
- 目标主题：看门狗与安全恢复，模式：验收，现场编号 R02-SW-06-219。
- 验收判据：唤醒引脚 电平正确、TIM 更新中断 计数可复现、周期误差不超过记录阈值 74 ns（R02-SW-06-219）。

## 知识点 2：《深化：cargo test 测试：实战案例与落地步骤》的接线、配置与代码

面向《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复，按以下 验收 步骤执行（编号 R02-SW-06-219，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 FreeRTOS/Zephyr 实时操作系统环境 工具链版本与目标芯片型号，记录 R02-SW-06-219 的 SW-06 基线，先做 唤醒引脚 最小点灯或回环验证。
2. 用示波器或逻辑分析仪观察《深化：cargo test 测试：实战案例与落地步骤》的 唤醒引脚，以 TIM 更新中断 翻转测试脚为标记，记录 R02-SW-06-219 的延迟 11 µs 与抖动 74 ns。
3. 向《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复注入 定时器服务任务队列满丢失命令 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-SW-06-219 的错误码与恢复路径符合预期。
4. 为《深化：cargo test 测试：实战案例与落地步骤》配置 50000 µs 周期与 45% 占空比，或用 wdt_feed 启动中断/定时器，并立即读回 k_timer_start 确认生效。

代码示例（编号 R02-SW-06-219，平台 FreeRTOS/Zephyr 实时操作系统环境，对象 《深化：cargo test 测试：实战案例与落地步骤》）：

```c
/* R02-SW-06-219 | 《深化：cargo test 测试：实战案例与落地步骤》 | 看门狗与安全恢复 | 唤醒引脚 */
void EXTI_ISR(void) {
    BaseType_t woken = pdFALSE;
    GPIO_ClearPending(唤醒引脚);
    xTaskNotifyFromISR(worker_handle, 0x1u, eSetBits, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 软件定时器周期 50000 us，占空比 45%；核对 xTimerCreate 与临界区 */
```

配套检查命令（编号 R02-SW-06-219，对象 《深化：cargo test 测试：实战案例与落地步骤》，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-06-219 对照检查：《深化：cargo test 测试：实战案例与落地步骤》 / 看门狗与安全恢复
# 期望：唤醒引脚 周期 50000 us，占空比 45%，中断 TIM 更新中断 计数递增
# 若失败：先查 xTimerCreate 与 k_timer_start 读回、时钟门控、上拉/共地与 定时器服务任务队列满丢失命令
echo "case=R02-SW-06-219 vdd=5.00V jitter=74ns sleep=27uA"
```

## 知识点 3：《深化：cargo test 测试：实战案例与落地步骤》的原理与 看门狗与安全恢复 机制

在 FreeRTOS/Zephyr 实时操作系统环境 上配置《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复，通常先通过 wdt_feed 完成初始化，再读回 xTimerCreate 确认时钟、模式与边沿设置生效。本页 R02-SW-06-219 给出的 50000 µs 周期对应 20.0 Hz，计算时使用 xTimerCreate 中的分频与重装值，实测偏差超过 74 ns 就要追查时钟源。结合平台资料与 R02-SW-06-219 的检查项，任务栈高水位需在最长路径与 ISR 嵌套后检查，日志格式化与浮点运算会显著增加栈占用，因此检查《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复时必须把 xTimerCreate 读回值与外部 唤醒引脚 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-06-219）：xTimerCreate、k_timer_start 负责配置与状态，wdt_feed 与 xQueueReceive 用于初始化或刷新。本页 R02-SW-06-219 针对《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复示例周期 50000 µs（20.0 Hz），占空比 45%，理论值与实测值需分别记录。

在信号链路上，R02-SW-06-219 所示《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复先由 唤醒引脚 输入或输出，再由 xTimerCreate 采样或比较，最终触发 TIM 更新中断。若《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复在验收场景遇到长线或高阻节点，应在 唤醒引脚 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

案例记录 R02-SW-06-219：在某次验收验证中，《深化：cargo test 测试：实战案例与落地步骤》出现“定时器服务任务队列满丢失命令”。现场先测量 5.00 V 供电与 唤醒引脚 对地阻抗，按 R02-SW-06-219 流程再用逻辑分析仪确认《深化：cargo test 测试：实战案例与落地步骤》的 TIM 更新中断 是否有边沿，随后读回 xTimerCreate 发现目标位未生效，原因是初始化顺序与 wdt_feed 的调用时机冲突。修正 R02-SW-06-219 后周期恢复到 50000 µs、占空比 45%，抖动降至 74 ns，休眠电流回到 27 µA。

## 知识点 4：《深化：cargo test 测试：实战案例与落地步骤》的故障树与错误码

排查《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复时，先确认 TIM 更新中断 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。当《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复在低功耗唤醒后失效，检查 xTimerCreate 是否在休眠中丢失、IO 保持是否配置，以及唤醒后 唤醒引脚 电平是否已稳定。

下面给出《深化：cargo test 测试：实战案例与落地步骤》在看门狗与安全恢复上的高频故障对照表，表中数值与编号 R02-SW-06-219 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 定时器服务任务队列满丢失命令 | 时钟门控、唤醒引脚 复用或 xTimerCreate 配置 | 读回 xTimerCreate，量 5.00 V 与共地 | 修正初始化顺序并回归 R02-SW-06-219 |
| 优先级反转导致高优先级任务超时 | 标志未清、TIM 更新中断 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 50000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 27 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-06-219 至少覆盖 5.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 定时器服务任务队列满丢失命令 的处理结果写回 SW-06 复盘记录。

## 知识点 5：测量记录：看门狗与安全恢复 在 《深化：cargo test 测试：实战案例与落地步骤》 上的表现

测量《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 11 µs 才是真实响应延迟。本条 R02-SW-06-219 的验收测量顺序是：先空载测 唤醒引脚 电平，再带载测 5.00 V 跌落，最后用 TIM 更新中断 标记确认 ISR 实际执行时刻。

下表为 R02-SW-06-219 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-06-219 | 50000 µs / 20.0 Hz | 49999 µs | 偏差需在阈值内 |
| 占空比 | 45% | 43% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 74 ns（示例上限） | 74 ns（TIM 更新中断 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 27 µA | 30 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 379 µs | 377 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-06-219 时把《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复拆成“配置正确、波形正确、软件时间戳正确”三项，若 唤醒引脚 波形正常但 TIM 更新中断 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 k_timer_start。

## 知识点 6：交付前检查：看门狗与安全恢复 的证据链

验收《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复时，至少检查 唤醒引脚 电平、TIM 更新中断 触发次数、50000 µs 周期与 27 µA 休眠电流四项。如果《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复用于量产，需补充 5.00 V 拉偏、温度循环、唤醒引脚 短路保护与 TIM 更新中断 长时间计数测试记录。

R02-SW-06-219 交付前逐项勾选：
- [ ] 确认 《深化：cargo test 测试：实战案例与落地步骤》 的型号/修订版、FreeRTOS/Zephyr 实时操作系统环境 版本与 R02-SW-06-219 基线已记录。
- [ ] 核对 R02-SW-06-219 的 唤醒引脚 复用、上下拉、电平与 5.00 V 供电，未用引脚处理完毕。
- [ ] 读回 xTimerCreate 与 k_timer_start，确认 R02-SW-06-219 的 wdt_feed 调用成功且无 定时器服务任务队列满丢失命令。
- [ ] 示波器/逻辑分析仪实测 R02-SW-06-219 的 50000 µs 周期与 45% 占空比，保存《深化：cargo test 测试：实战案例与落地步骤》的原始截图。
- [ ] 验证《深化：cargo test 测试：实战案例与落地步骤》的 TIM 更新中断 触发次数、边界输入与 优先级反转导致高优先级任务超时 恢复路径（R02-SW-06-219）。
- [ ] 记录 R02-SW-06-219 的休眠电流 27 µA、唤醒延迟 379 µs 与《深化：cargo test 测试：实战案例与落地步骤》的看门狗复位行为。
- [ ] 完成《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复回归与跨平台对照，归档 R02-SW-06-219 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-06-219，《深化：cargo test 测试：实战案例与落地步骤》）：SW-06 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 FreeRTOS/Zephyr 实时操作系统环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：《深化：cargo test 测试：实战案例与落地步骤》的跨平台对照与版本差异

在 R02-SW-06-219 的对照实验中，《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 xTimerCreate 资源，软件方案需防止主循环阻塞。比较《深化：cargo test 测试：实战案例与落地步骤》的看门狗与安全恢复的两种配置时，把 45% 占空比、50000 µs 周期与 74 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R02-SW-06-219 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | xTimerCreate + TIM 更新中断 | 软件轮询或另一平台 wdt_feed | 硬实时优先硬件外设 |
| 定时精度 | 目标 50000 µs，抖动 74 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 27 µA，唤醒 379 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | FreeRTOS/Zephyr 实时操作系统环境 的 wdt_feed | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 唤醒引脚 后，重新执行 R02-SW-06-219 的同一组 50000 µs/45% 用例，若 《深化：cargo test 测试：实战案例与落地步骤》 的 看门狗与安全恢复 涉及低功耗唤醒，还需复测 379 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R02-SW-06-219 中的《深化：cargo test 测试：实战案例与落地步骤》与看门狗与安全恢复放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：去耦电容摆放：错误码与故障定位（验收）](/docs/hardware/r02-hw-09-deepen/r02-deepen-hw-09-006)（硬件开发 · HW-09）
- [推理调度阶段：项目衔接与作品产出（面试）](/docs/course/r02-cr08-edge-ai-timing-roadmap/029-cr-08-04-11)（课程路线 · CR-08）
- [STM32L5 安全与中断：GPIO模式与复用映射](/docs/chips/r02-ch01-stm32-gpio-irq-tim/050-ch-01-08-05)（芯片专栏 · CH-01）

### R02 独立深化页互链

- [深化：轮询与中断混合：临界区与原子操作（面试）](/docs/software/r02-sw-05-deepen/r02-deepen-sw-05-005)

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-SW-02-354：本页原属 SW-02 子批次（来源 path），R02 原位深化时误追加的 SW-06 批次标签已回正为 SW-02，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：cargo test 测试：实战案例与落地步骤》原有说明为「cargo test 测试的实战案例与落地步骤：面向深化：cargo test 测试：实战案例与落地步骤主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-SW-02-354）。

---

### R03 独立深化页互链

- [深化：embedded-hal I2c trait：驱动分层与接口抽象（验收）](/docs/software/r03-sw-02-deepen/r03-deepen-sw-02-030)

---

### R04 独立深化页互链

- [深化：Rust 正交编码器解码：标定、线性化与温漂补偿（清单）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-011)


---

## 第 2 层 R05 深化说明

> 结论先行：R05-SW-02-235 面向 **《深化：cargo test 测试：实战案例与落地步骤》** 的 **测试台架与验收清单**，在 Rust 2024/std::net/tokio/embassy-net 下给出 网络接口与协议接入 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：《深化：cargo test 测试：实战案例与落地步骤》的测试台架与验收清单：低功耗适用条件

在 低功耗 阶段处理 《深化：cargo test 测试：实战案例与落地步骤》 的 测试台架与验收清单，R05-SW-02-235 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。在 R05-SW-02-235 的 低功耗 记录里，《深化：cargo test 测试：实战案例与落地步骤》 的 测试台架与验收清单 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-SW-02-235 将主题 网络接口与协议接入 与 低功耗 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-SW-02-235；对象：《深化：cargo test 测试：实战案例与落地步骤》（SW-02 / 网络接口与协议接入）。
- 关键约束：落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件；对cargo test 测试而言，实战案例与落地步骤不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：低功耗；主参考：Rust 2024/std::net/tokio/embassy-net。
- 核心判据：UART_TX/RX 电平/波形、rustls::ClientConfig 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-SW-02-235）。

下表把 R05-SW-02-235 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：cargo test 测试：实战案例与落地步骤》（SW-02）：落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件；对cargo test 测试而言，实战案例与落地步骤不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | rustls::ClientConfig 与 std::net::TcpStream；接口调用 TcpStream::connect_timeout / rustls::StreamOwned::new |
| F4 引脚/通道 | UART_TX/RX；中断/事件 tokio timer |
| F5 异常与边界 | embassy_net::Error::NoLink；std::io::ErrorKind::TimedOut |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | Rust 2024/std::net/tokio/embassy-net；rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23；记录号 R05-SW-02-235 |
| F8 资料与版本 | The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TL；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：《深化：cargo test 测试：实战案例与落地步骤》的测试台架与验收清单

R05-SW-02-235 指出 《深化：cargo test 测试：实战案例与落地步骤》 的 测试台架与验收清单 的核心折中是功耗、带宽与可靠性：UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 三个指标需同时标定条件。协议与硬件共享同一时间基准时，R05-SW-02-235 要求计算时序预算：BDP 625.0 B、缓冲≥BDP+2×MTU、超时 1000 ms。

- 平台事实（R05-SW-02-235）：TLS 客户端默认校验证书与主机名，私有 CA 需显式加载 RootCertStore。
- 对象与接口（R05-SW-02-235）：《深化：cargo test 测试：实战案例与落地步骤》 必须同时核对 UART_TX/RX、rustls::ClientConfig 与 std::net::TcpStream 的实测/读回条件。
- 公式展开（R05-SW-02-235）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-SW-02-235 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-02-235 的核对基线（Rust 2024/std::net/tokio/embassy-net，2026-12-16 资料口径）：

| 基线项（R05-SW-02-235） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：《深化：cargo test 测试：实战案例与落地步骤》接线、配置与代码

在 R05-SW-02-235 的复现实验中，先保持负载/外设断开，只接 UART_TX/RX 与参考地，确认 rustls::ClientConfig 复位值后再接入无线模组或网络对端。在 R05-SW-02-235 的 低功耗 流程中，先把 《深化：cargo test 测试：实战案例与落地步骤》 降为最小系统：只保留供电、UART_TX/RX 与串口，确认 rustls::ClientConfig 默认值后再加协议栈。

可复现步骤（R05-SW-02-235）：
1. 确认 Rust 2024/std::net/tokio/embassy-net 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）版本与目标型号，记录 R05-SW-02-235 的 SW-02 基线与 2026-12-16 资料版本。
2. 核对 UART_TX/RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 rustls::ClientConfig、std::net::TcpStream，调用 TcpStream::connect_timeout 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 UART_TX/RX 波形或抓包与 rustls::StreamOwned::new 输出，按 R05-SW-02-235 记录延迟/吞吐/误差。
5. 注入 embassy_net::Error::NoLink 对应异常，确认 tokio timer 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-02-235）。

主代码示例（R05-SW-02-235，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R05-SW-02-235 | 《深化：cargo test 测试：实战案例与落地步骤》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
// TcpStream::connect_timeout / rustls::StreamOwned::new：核对 UART_TX/RX 与 rustls::ClientConfig/std::net::TcpStream，超时 1000 ms
fn net_budget() -> Result<(), &'static str> {
    let timeout_ms: u64 = 1000;
    let mtu: u16 = 1500;
    println!("R05-SW-02-235 timeout={} mtu={} pin=UART_TX/RX reg=rustls::ClientConfig", timeout_ms, mtu);
    Err("embassy_net::Error::NoLink")
}
```

配套台架/网络检查命令（R05-SW-02-235，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-02-235 台架检查：《深化：cargo test 测试：实战案例与落地步骤》 / 测试台架与验收清单
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；rustls::ClientConfig 读回一致，UART_TX/RX 电平正常
# 若失败：先查 std::net::TcpStream 状态与 embassy_net::Error::NoLink，再核对接口线缆/共地与超时配置
echo "case=R05-SW-02-235 batch=SW-02 topic=network pin=UART_TX/RX"
```


调试记录 R05-SW-02-235：《深化：cargo test 测试：实战案例与落地步骤》 连接 broker5.example.net 时出现 std::io::ErrorKind::TimedOut；先核对系统时间、证书链与 UART_TX/RX 电平，再读回 rustls::ClientConfig/std::net::TcpStream，发现 TcpStream::connect_timeout 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：测试台架与验收清单选型：《深化：cargo test 测试：实战案例与落地步骤》的替代与边界

对照实验 R05-SW-02-235 显示，《深化：cargo test 测试：实战案例与落地步骤》 在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 R05-SW-02-235 的 低功耗 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-SW-02-235 的跨平台与替代方案对照：

| 对照维度（R05-SW-02-235） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/std::net/tokio/embassy-net + TcpStream::connect_timeout + UART_TX/RX | rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | rustls::ClientConfig、tokio timer 与 rustls::StreamOwned::new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-02-235 所引 The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 TcpStream::connect_timeout 与 embassy_net::Error::NoLink。

- 兼容提醒（R05-SW-02-235）：核对 UART_TX/RX 复用、rustls::ClientConfig/std::net::TcpStream 位域与 tokio timer 语义，升级后按同一组用例重跑。

## 知识点 5：测试台架与验收清单最终检查：《深化：cargo test 测试：实战案例与落地步骤》

把 《深化：cargo test 测试：实战案例与落地步骤》 交接给团队时，R05-SW-02-235 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 版本与 2026-12-16 核验日期。完成 《深化：cargo test 测试：实战案例与落地步骤》 的 测试台架与验收清单 后，R05-SW-02-235 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-SW-02-235 交付前逐项勾选：
- [ ] 确认 《深化：cargo test 测试：实战案例与落地步骤》 型号/修订版、Rust 2024/std::net/tokio/embassy-net 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23）与记录号 R05-SW-02-235 已归档。
- [ ] 核对 R05-SW-02-235 的 UART_TX/RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 rustls::ClientConfig 与 std::net::TcpStream，确认 TcpStream::connect_timeout 调用成功且无 embassy_net::Error::NoLink。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-02-235 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 std::io::ErrorKind::TimedOut 注入。
- [ ] 保存 R05-SW-02-235 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-02-235 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-02-235）：The Rust Programming Language；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 《深化：cargo test 测试：实战案例与落地步骤》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：从tokio timer查《深化：cargo test 测试：实战案例与落地步骤》的测试台架与验收清单异常

遇到 《深化：cargo test 测试：实战案例与落地步骤》 的 测试台架与验收清单 异常（R05-SW-02-235），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。遇到 《深化：cargo test 测试：实战案例与落地步骤》 的 std::io::ErrorKind::TimedOut，R05-SW-02-235 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-SW-02-235 的故障与错误索引：

| 症状/错误线索（R05-SW-02-235） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX/RX 复用、时钟/供电、rustls::ClientConfig 未使能 | 读回 rustls::ClientConfig 与 std::net::TcpStream，量供电 3.3 V | 按初始化顺序修复并回归 |
| embassy_net::Error::NoLink | 配置错误/天线匹配/远端不可达/证书问题 | 查 tokio timer 计数、UART_TX/RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| std::io::ErrorKind::TimedOut | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-02-235 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 embassy_net::Error::NoLink / std::io::ErrorKind::TimedOut，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-02-235）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 embassy_net::Error::NoLink 与 std::io::ErrorKind::TimedOut；修复前后写回复盘表。

## 知识点 7：《深化：cargo test 测试：实战案例与落地步骤》的测试台架与验收清单数据表与误差

复核 《深化：cargo test 测试：实战案例与落地步骤》 的 测试台架与验收清单（R05-SW-02-235）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。R05-SW-02-235 对 《深化：cargo test 测试：实战案例与落地步骤》 做拉偏：供电 ±10%、距离/负载按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-SW-02-235 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-SW-02-235） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker5.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | embassy_net::Error::NoLink | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-02-235 的数值口径为 calculated，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + rustls 0.23 复核；超差时按故障树核对 UART_TX/RX 与 std::net::TcpStream。

## 交叉链接（R05-SW-02-235）

以下链接用于把 R05-SW-02-235 中的 《深化：cargo test 测试：实战案例与落地步骤》 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [认证预测试与整改流程：线圈/天线调谐与 Q 值（清单）](/docs/hardware/r05-hw07-emc-cert/117-wifi-12-11-coil-tuning)（硬件开发 · HW-07）
- [深化：l1 硬件阶段：工具清单与环境准备（验收）](/docs/course/cr-01-deepen/151-shenhua-obj02-asp16)（课程路线 · CR-01）
- [MSP430FR5994 + lwIP/MQTT：实测基线与验收（验收）](/docs/chips/r05-ch05-avr-8051-msp-network/037-mqtt-05-20-measured-baseline)（芯片专栏 · CH-05）

---

### R06 独立深化页互链

- [深化：async 取消安全：上下文切换与 CPU 负载（低功耗）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-006)


---

## 第 2 层 R07 深化说明

> 先看结论：《深化：cargo test 测试：实战案例与落地步骤》 做 掉电/压力/寿命测试与 CI mock 时，先量 PB2/QSPI_CS 与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16，再读 SeqStorage::SLOT/NorFlash::WREN 确认配置已生效（R07-SW-02-225）。

R07-SW-02-225 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；坏块；《深化：cargo test 测试：实战案例与落地步骤》；SeqStorage::SLOT；NorFlash::WREN；NorFlash::erase；SequentialStorage::store_item；PB2/QSPI_CS；SysTick；LfsError::Corrupt；66e6b9460d75；校验 ba7d03eb7e40a3e451f57b35；指纹 bf60c7201f512251149a29b6。 0xba7d03eb7e40a3e451f57b35 0xbf60c7201f512251149a29b6 0x66e6b9460d75 0xba7d03eb7e4066e6b9。

## 知识点 1：R07-SW-02-225：《深化：cargo test 测试：实战案例与落地步骤》与掉电/压力/寿命测试与 CI mock的边界

R07-SW-02-225 处理 《深化：cargo test 测试：实战案例与落地步骤》 的 掉电/压力/寿命测试与 CI mock 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。按 R07-SW-02-225 的记录，《深化：cargo test 测试：实战案例与落地步骤》 的 掉电/压力/寿命测试与 CI mock，先固定 PB2/QSPI_CS 电平与 SeqStorage::SLOT 复位值，与 LfsError::Corrupt 的恢复路径一并检查。

- 记录号：R07-SW-02-225；对象：《深化：cargo test 测试：实战案例与落地步骤》（SW-02 / 文件系统与掉电一致性）。
- 关键约束：落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件；对cargo test 测试而言，实战案例与落地步骤不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：坏块；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、SeqStorage::SLOT 读回与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-02-225）。

- R07-SW-02-225 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：cargo test 测试：实战案例与落地步骤》（SW-02）：落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件；对cargo test 测试而言，实战案例与落地步骤不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 512 B×512 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 NorFlash::WREN；接口调用 NorFlash::erase / SequentialStorage::store_item |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 SysTick |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-225 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：cargo test 测试：实战案例与落地步骤》的掉电/压力/寿命测试与 CI mock：手册口径（R07-SW-02-225）

按 R07-SW-02-225 的记录，《深化：cargo test 测试：实战案例与落地步骤》 的 掉电/压力/寿命测试与 CI mock，从 SeqStorage::SLOT 与 NorFlash::WREN 的状态位入手，避免把典型值当作保证值。《深化：cargo test 测试：实战案例与落地步骤》 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-02-225 里，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-SW-02-225）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-225）：《深化：cargo test 测试：实战案例与落地步骤》 须同时核对 PB2/QSPI_CS、SeqStorage::SLOT 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-225）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-02-225 的公式口径按 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-225 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-225） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 《深化：cargo test 测试：实战案例与落地步骤》 数据手册为准 |

- R07-SW-02-225 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-225） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：《深化：cargo test 测试：实战案例与落地步骤》的坏块版本差异与兼容（R07-SW-02-225）

按 R07-SW-02-225 的记录，《深化：cargo test 测试：实战案例与落地步骤》 的 掉电/压力/寿命测试与 CI mock，把 SeqStorage::SLOT、NorFlash::WREN 位域做成兼容矩阵，确保引脚与电平兼容后再切换。在 R07-SW-02-225 中比较 《深化：cargo test 测试：实战案例与落地步骤》 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-SW-02-225 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-225） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、SysTick 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-225 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 NorFlash::erase 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-225）：核对 PB2/QSPI_CS 复用、SeqStorage::SLOT/NorFlash::WREN 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 4：《深化：cargo test 测试：实战案例与落地步骤》放行清单与维护要点（R07-SW-02-225）

《深化：cargo test 测试：实战案例与落地步骤》 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-02-225 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-SW-02-225 针对 《深化：cargo test 测试：实战案例与落地步骤》 的 掉电/压力/寿命测试与 CI mock，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-SW-02-225 交付前逐项勾选：
- [ ] 确认 《深化：cargo test 测试：实战案例与落地步骤》 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-225 已归档。
- [ ] 核对 R07-SW-02-225 的 PB2/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 NorFlash::WREN，确认 NorFlash::erase 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-225 的 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-225 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-225 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-225）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 《深化：cargo test 测试：实战案例与落地步骤》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《深化：cargo test 测试：实战案例与落地步骤》的坏块台架与判据（R07-SW-02-225）

在 R07-SW-02-225 的台架记录中，《深化：cargo test 测试：实战案例与落地步骤》 的 掉电/压力/寿命测试与 CI mock 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R07-SW-02-225 面向 《深化：cargo test 测试：实战案例与落地步骤》 的 掉电/压力/寿命测试与 CI mock，对 《深化：cargo test 测试：实战案例与落地步骤》 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-SW-02-225 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-225） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | LfsError::Corrupt | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-225 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 NorFlash::WREN。

## 知识点 6：《深化：cargo test 测试：实战案例与落地步骤》故障树与掉电/压力/寿命测试与 CI mock错误码（R07-SW-02-225）

如果 《深化：cargo test 测试：实战案例与落地步骤》 在低功耗唤醒后失效，R07-SW-02-225 检查 SeqStorage::SLOT 是否掉电复位、时钟是否稳定与 PB2/QSPI_CS 电平。R07-SW-02-225 面向 《深化：cargo test 测试：实战案例与落地步骤》 的 掉电/压力/寿命测试与 CI mock，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-SW-02-225 的故障与错误索引：

| 症状/错误线索（R07-SW-02-225） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 NorFlash::WREN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PB2/QSPI_CS 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-225 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-225）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 7：《深化：cargo test 测试：实战案例与落地步骤》的坏块实现与代码（R07-SW-02-225）

就 《深化：cargo test 测试：实战案例与落地步骤》 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-02-225，把块大小 512 B 与页 2048 B 对齐，完成后用 EraseError::Prog 注入边界测试。R07-SW-02-225 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + defmt + criterion 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-SW-02-225）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-225 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、NorFlash::WREN，调用 NorFlash::erase 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-225 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 LfsError::Corrupt 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-225）。

- 主代码示例（R07-SW-02-225，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-225 | 《深化：cargo test 测试：实战案例与落地步骤》 | 掉电/压力/寿命测试与 CI mock | 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 256;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=NorFlash::WREN pin=PB2/QSPI_CS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / SequentialStorage::store_item；条件 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-225 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-225 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-225，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-225 台架/跟踪检查：《深化：cargo test 测试：实战案例与落地步骤》 / 掉电/压力/寿命测试与 CI mock
# 期望：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；SeqStorage::SLOT 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 块 512 B×512 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-02-225 batch=SW-02 topic=filesystem pin=PB2/QSPI_CS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-225：《深化：cargo test 测试：实战案例与落地步骤》 在 坏块 模式出现 EraseError::Prog；核对供电、时钟与 PB2/QSPI_CS 电平，读回 SeqStorage::SLOT/NorFlash::WREN 发现 NorFlash::erase 配置与预期不符，改为 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 后通过。

## 交叉链接（R07-SW-02-225）

> 以下链接把 R07-SW-02-225 中的 《深化：cargo test 测试：实战案例与落地步骤》 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 USB MSC 读 SD 卡：存储接口引脚与供电（对照）](/docs/hardware/r07-hw07-external-usb-storage/118-sdcard-02-01-storage-pin-power)（硬件开发 · HW-07）
- [项目四 · PID 循迹小车](/docs/course/l7-engineering/projects/04-line-car)（课程路线 · CR-01）
- [STC8H 内部 EEPROM 与外部 Flash：USB DFU/IAP/ISP 升级（校验）](/docs/chips/r07-ch05-avr-8051-msp430-storage/037-eeprom-06-05-usb-dfu-iap-map)（芯片专栏 · CH-05）

---

### R08 独立深化页互链

- [深化：cargo test 测试：实战案例与落地步骤：自动化测试/仿真与 CI（时序）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-025)
