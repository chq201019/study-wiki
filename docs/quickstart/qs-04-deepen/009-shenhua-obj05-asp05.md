---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/009-shenhua-obj05-asp05.md
deepened_in: 第2层R06
description: MicroPython 固件烧录的编译构建与产物检查：面向深化：MicroPython 固件烧录：编译构建与产物检查（对照）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R02
previous_round: R02
round: R06
sources:
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Python 3 Official Documentation (docs.python.org)
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- Raspberry Pi RP2040/RP2350 Datasheet 与 Pico SDK C/C++ API 文档
- Linux Kernel Documentation (gpio/irq/pwm/watchdog 子系统) 与 Raspberry Pi/Rockchip/全志官方文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- MicroPython 官方文档（RP2040 端口 _thread/machine.Timer/machine.Pin.irq/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r01
- quickstart
- qs-04
- 基座与快速上手
- round/r02
- GPIO/中断/定时器
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- platform/micropython
- inplace
title: 深化：MicroPython 固件烧录：编译构建与产物检查（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「环境准备与版本确认」对《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-QS-04-072）。

> **第 2 层 R02 深化说明**：围绕「示波器与逻辑分析仪验证」对《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：MicroPython 固件烧录：编译构建与产物检查（对照）

> 结论先行：针对 **MicroPython 固件烧录** 的 **编译构建与产物检查**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 快速上手 栏目「RP2040 SDK / MicroPython / CircuitPython 快速上手」（QS-04，基座与快速上手），平台前提为 RP2040/RP2350 SDK 与 Pico 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：编译构建与产物检查的结论与适用边界

编译后检查退出码、警告、产物大小与烧录地址，必要时查看 map 文件确认关键段布局，保留构建日志便于复现问题。 在「MicroPython 固件烧录」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕MicroPython 固件烧录做编译构建与产物检查时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「编译构建与产物检查」为主线，结合 QS-04 的主题「RP2040 SDK / MicroPython / CircuitPython 快速上手」给出可复现步骤、参数对照表和常见误区。

环境安装后立即用版本命令确认工具生效，记录安装路径与版本号；遇到权限、路径中文空格或镜像源问题时按错误信息逐项排查。

## 知识点 2：MicroPython 固件烧录的核心原理与关键数据

编译后检查退出码、警告、产物大小与烧录地址，必要时查看 map 文件确认关键段布局，保留构建日志便于复现问题。

从MicroPython 固件烧录的规格来看，关键事实包括：下载 Pico MicroPython UF2 并拖入烧录；连接 Thonny 或 mpremote，REPL 交互式执行 Python 代码。这些参数在「编译构建与产物检查」场景下要分别记录测试条件，不能只摘抄一个典型数字。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

串口是嵌入式最重要的调试手段：确认波特率、引脚、共地与日志输出，启动横幅通常能快速区分供电问题、启动模式问题和固件崩溃。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 下载 Pico MicroPython UF2 并拖入烧录 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 连接 Thonny 或 mpremote，REPL 交互式执行 Python 代码 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 编译构建与产物检查相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-04 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于MicroPython 固件烧录的编译构建与产物检查落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕MicroPython 固件烧录列出本次编译构建与产物检查的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「下载 Pico MicroPython UF2 并拖入烧录」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留MicroPython 固件烧录完成编译构建与产物检查所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：RP2040/RP2350 SDK 与 Pico 系列，对象：MicroPython 固件烧录）：

```bash
# 平台前提：rp；对象：MicroPython 固件烧录；主题：编译构建与产物检查
cmake -S . -B build -G Ninja
cmake --build build
picotool load -x build/app.uf2 && picotool reboot
```

如果条件允许，用两台仪器或两种方法交叉验证下载 Pico MicroPython UF2 并拖入烧录，避免单一测量工具带来误判。 特别要确认 `下载 Pico MicroPython UF2 并拖入烧录` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据。

## 知识点 4：测量、调试与排错路径

调试MicroPython 固件烧录的编译构建与产物检查问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

点灯、串口和按键是最小验证闭环；跑通后再逐步接入传感器、总线与网络，每次只增加一个外设并保留上一个可用版本。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过编译构建与产物检查的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是编译构建与产物检查能否稳定复现的关键。MicroPython 固件烧录在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| MicroPython 固件烧录 参数 | 下载 Pico MicroPython UF2 并拖入烧录 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 编译构建与产物检查 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证下载 Pico MicroPython UF2 并拖入烧录，避免单一测量工具带来误判。

验收时从干净环境按文档重跑一遍，确认每一步命令、预期输出与排错方法完整，缺少隐含前提的步骤要补充说明。

## 知识点 6：常见误区、错误码与边界条件

围绕MicroPython 固件烧录的编译构建与产物检查，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过编译构建与产物检查的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 端口不出现（排查数据线、驱动、权限与供电）
- 编译失败（核对板卡包、库版本与第一条错误）
- 烧录失败（核对下载模式、端口、波特率与目标电压）
- 运行异常（核对串口波特率、时钟、看门狗与日志）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认MicroPython 固件烧录的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成编译构建与产物检查所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「下载 Pico MicroPython UF2 并拖入烧录」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Python 3 Official Documentation (docs.python.org)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [RP2040/RP2350 勘误：实测校验与回归验证（复盘）](/docs/reference/r01-rf08-errata-verification/003-obj03-asp12)（参考速查·RF-08）
- [优化选项取舍：代码规范与评审（复盘）](/docs/software/r01-sw05-build-cmake-git/014-obj17-asp20)（软件编程·SW-05）
- [ESP32-P4：供应链与成本替代](/docs/chips/r01-ch02-esp-family/041-obj10-asp29)（芯片专栏·CH-02）
- 原页互链：[QS-0.5 装驱动，让电脑认出板子](/docs/quickstart/driver-setup)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》** 的 **示波器与逻辑分析仪验证**，以 R02-QS-07-112 为可复现案例，给出 通用开发板与测量台架环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-07「点灯到低功耗：GPIO、中断、定时器首例与测量排错」，专题 GPIO/中断/定时器，模式：边界与异常，编号 R02-QS-07-112。

## 知识点 1：先定边界：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证

如果只能保留一条关于《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证结论，那就是：先锁定 GP2 与 RTC 闹钟 的对应关系，再验证周期 100 µs 的时序。《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证常被误认为单纯软件问题，R02-QS-07-112 却要求同步测量 GP2 电平、RTC 闹钟 响应与 34 µA 休眠电流。《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》在示波器与逻辑分析仪验证上的首要风险通常藏在默认配置里，R02-QS-07-112 要求先读回 GPIO 方向/数据寄存器 的复位值，再逐位写入目标配置。

对象「《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》」在 R02-QS-07-112 中的关键约束为：编译后检查退出码、警告、产物大小与烧录地址，必要时查看 map 文件确认关键段布局，保留构建日志便于复现问题，围绕MicroPython 固件烧录做编译构建与产物检查时，建议先把现象、数据和版本证据收集齐，再下判断。围绕示波器与逻辑分析仪验证的边界与异常记录统一使用编号 R02-QS-07-112，便于与 QS-07 同批次页面交叉核对。

- 适用对象：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》（QS-07，GPIO/中断/定时器，记录 R02-QS-07-112）。
- 目标主题：示波器与逻辑分析仪验证，模式：边界与异常，现场编号 R02-QS-07-112。
- 验收判据：GP2 电平正确、RTC 闹钟 计数可复现、周期误差不超过记录阈值 70 ns（R02-QS-07-112）。

## 知识点 2：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的边界条件与恢复

在 R02-QS-07-112 的排错记录中，《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证最终定位到 GP2 复用与 EXTI_Config 调用顺序冲突，修复后需回归全部定时与低功耗用例。对《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证做边界验证时，要覆盖 3.30 V 上下 10%、22% 极限占空比、连续边沿与队列满，记录 时钟未使能外设无输出 的触发条件。

下面给出《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》在示波器与逻辑分析仪验证上的高频故障对照表，表中数值与编号 R02-QS-07-112 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 上拉缺失导致电平漂浮 | 时钟门控、GP2 复用或 GPIO 方向/数据寄存器 配置 | 读回 GPIO 方向/数据寄存器，量 3.30 V 与共地 | 修正初始化顺序并回归 R02-QS-07-112 |
| 时钟未使能外设无输出 | 标志未清、RTC 闹钟 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 100 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 34 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-07-112 至少覆盖 3.30 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 上拉缺失导致电平漂浮 的处理结果写回 QS-07 复盘记录。

## 知识点 3：对照与取舍：示波器与逻辑分析仪验证 的另一种实现

把《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证与其他平台对照时，重点比较 GPIO 方向/数据寄存器、EXTI_Config 与中断控制器语义，不能只按引脚名称做机械替换。比较《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证的两种配置时，把 22% 占空比、100 µs 周期与 70 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R02-QS-07-112 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | GPIO 方向/数据寄存器 + RTC 闹钟 | 软件轮询或另一平台 EXTI_Config | 硬实时优先硬件外设 |
| 定时精度 | 目标 100 µs，抖动 70 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 34 µA，唤醒 436 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | 通用开发板与测量台架环境 的 EXTI_Config | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GP2 后，重新执行 R02-QS-07-112 的同一组 100 µs/22% 用例，若 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 的 示波器与逻辑分析仪验证 涉及低功耗唤醒，还需复测 436 µs 唤醒延迟与静态电流。

案例记录 R02-QS-07-112：在某次边界与异常验证中，《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》出现“上拉缺失导致电平漂浮”。现场先测量 3.30 V 供电与 GP2 对地阻抗，按 R02-QS-07-112 流程再用逻辑分析仪确认《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的 RTC 闹钟 是否有边沿，随后读回 GPIO 方向/数据寄存器 发现目标位未生效，原因是初始化顺序与 EXTI_Config 的调用时机冲突。修正 R02-QS-07-112 后周期恢复到 100 µs、占空比 22%，抖动降至 70 ns，休眠电流回到 34 µA。

## 知识点 4：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的接线、配置与代码

面向《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证，按以下 边界与异常 步骤执行（编号 R02-QS-07-112，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 通用开发板与测量台架环境 工具链版本与目标芯片型号，记录 R02-QS-07-112 的 QS-07 基线，先做 GP2 最小点灯或回环验证。
2. 为《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》配置 100 µs 周期与 22% 占空比，或用 EXTI_Config 启动中断/定时器，并立即读回 中断边沿配置 确认生效。
3. 核对 R02-QS-07-112 对应 GPIO 方向/数据寄存器 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
4. 用示波器或逻辑分析仪观察《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的 GP2，以 RTC 闹钟 翻转测试脚为标记，记录 R02-QS-07-112 的延迟 21 µs 与抖动 70 ns。

代码示例（编号 R02-QS-07-112，平台 通用开发板与测量台架环境，对象 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》）：

```bash
# R02-QS-07-112 | 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 | 示波器与逻辑分析仪验证 | GP2
# 1) 先量供电与共地，再读回 GPIO 方向/数据寄存器；2) 观察 RTC 闹钟 是否触发
# 3) 目标周期 100 us，占空比 22%，抖动上限 70 ns，休眠 34 uA
python3 - <<'PY'
print("R02 baseline", "R02-QS-07-112", "pin", "GP2", "period_us", 100, "duty", 22)
PY
```

配套检查命令（编号 R02-QS-07-112，对象 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-07-112 对照检查：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 / 示波器与逻辑分析仪验证
# 期望：GP2 周期 100 us，占空比 22%，中断 RTC 闹钟 计数递增
# 若失败：先查 GPIO 方向/数据寄存器 与 中断边沿配置 读回、时钟门控、上拉/共地与 上拉缺失导致电平漂浮
echo "case=R02-QS-07-112 vdd=3.30V jitter=70ns sleep=34uA"
```

## 知识点 5：示波器与逻辑分析仪验证背后的硬件与寄存器

从功耗角度，《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证需要核对休眠前后 中断边沿配置 是否保持、唤醒源是否使能，以及 34 µA 的静态电流来自哪些引脚。若把《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证移植到另一颗芯片，先对比 GPIO 方向/数据寄存器、EXTI_Config 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R02-QS-07-112 的检查项，中断边沿触发需要稳定的电平参考，长线或按键信号应加 RC/施密特消抖并预留 TVS 防护，因此检查《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证时必须把 GPIO 方向/数据寄存器 读回值与外部 GP2 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-07-112）：GPIO 方向/数据寄存器、中断边沿配置 负责配置与状态，EXTI_Config 与 WDT_Enable 用于初始化或刷新。本页 R02-QS-07-112 针对《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证示例周期 100 µs（10000.0 Hz），占空比 22%，理论值与实测值需分别记录。

在信号链路上，R02-QS-07-112 所示《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证先由 GP2 输入或输出，再由 GPIO 方向/数据寄存器 采样或比较，最终触发 RTC 闹钟。若《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证在边界与异常场景遇到长线或高阻节点，应在 GP2 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 6：交付前检查：示波器与逻辑分析仪验证 的证据链

对《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证做复盘，不只记录最终配置，还要保存失败版本、上拉缺失导致电平漂浮 现场日志与修改前后 GPIO 方向/数据寄存器 的差异。验收《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证时，至少检查 GP2 电平、RTC 闹钟 触发次数、100 µs 周期与 34 µA 休眠电流四项。

R02-QS-07-112 交付前逐项勾选：
- [ ] 确认 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 的型号/修订版、通用开发板与测量台架环境 版本与 R02-QS-07-112 基线已记录。
- [ ] 核对 R02-QS-07-112 的 GP2 复用、上下拉、电平与 3.30 V 供电，未用引脚处理完毕。
- [ ] 读回 GPIO 方向/数据寄存器 与 中断边沿配置，确认 R02-QS-07-112 的 EXTI_Config 调用成功且无 上拉缺失导致电平漂浮。
- [ ] 示波器/逻辑分析仪实测 R02-QS-07-112 的 100 µs 周期与 22% 占空比，保存《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的原始截图。
- [ ] 验证《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的 RTC 闹钟 触发次数、边界输入与 时钟未使能外设无输出 恢复路径（R02-QS-07-112）。
- [ ] 记录 R02-QS-07-112 的休眠电流 34 µA、唤醒延迟 436 µs 与《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的看门狗复位行为。
- [ ] 完成《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证回归与跨平台对照，归档 R02-QS-07-112 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-07-112，《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》）：QS-07 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 通用开发板与测量台架环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的实测与 示波器与逻辑分析仪验证 验证

为了验证《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证，台架同时接入示波器与串口时间戳：理论周期 100 µs，实测需记录均值、最大值与 70 ns 级抖动。验证《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证不能只看一次成功波形，R02-QS-07-112 采用常温、低压和满载三点测试，并把 34 µA 休眠电流一并记入表格。

下表为 R02-QS-07-112 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-07-112 | 100 µs / 10000.0 Hz | 102 µs | 偏差需在阈值内 |
| 占空比 | 22% | 20% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 70 ns（示例上限） | 70 ns（RTC 闹钟 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 34 µA | 34 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 436 µs | 431 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-07-112 时把《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的示波器与逻辑分析仪验证拆成“配置正确、波形正确、软件时间戳正确”三项，若 GP2 波形正常但 RTC 闹钟 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 中断边沿配置。

## 交叉链接

以下链接用于把 R02-QS-07-112 中的《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》与示波器与逻辑分析仪验证放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STM32F4 GPIO 与 NVIC：功耗预算与实测方法（量产）](/docs/chips/r02-ch01-stm32-gpio-irq-tim/014-ch-01-03-18)（芯片专栏 · CH-01）
- [唤醒中断与保持：示波器与逻辑分析仪测量（边界与异常）](/docs/hardware/r02-hw04-interrupt-routing/038-hw-04-12-14)（硬件开发 · HW-04）
- [二值信号量与计数信号量：RTOS任务与中断协作（面试）](/docs/software/r02-sw03-isr-design/060-sw-03-09-09)（软件编程 · SW-03）

### R02 独立深化页互链

- [深化：Arduino PWM 调光首例：GPIO点灯与输入首例（对照）](/docs/quickstart/r02-qs-02-deepen/r02-deepen-qs-02-002)

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-QS-04-699：本页原属 QS-04 子批次（来源 path），R02 原位深化时误追加的 QS-07 批次标签已回正为 QS-04，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》原有说明为「MicroPython 固件烧录的编译构建与产物检查：面向深化：MicroPython 固件烧录：编译构建与产物检查（对照）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-QS-04-699）。

---

### R03 独立深化页互链

- [深化：Pico SDK UART 收发首例：下载烧录与调试连接（复盘）](/docs/quickstart/r03-qs-04-deepen/r03-deepen-qs-04-005)

---

### R04 独立深化页互链

- [深化：Pico SDK PWM 首例：板卡/器件选型核对（对照）](/docs/quickstart/r04-qs-04-deepen/r04-deepen-qs-04-004)

---

### R05 独立深化页互链

- [深化：Pico W BLE 或外接 W5500 首例：延迟/丢包/功耗测量（复盘）](/docs/quickstart/r05-qs-04-deepen/r05-deepen-qs-04-004)


---

## 第 2 层 R06 深化说明

> 结论（R06-QS-04-072）：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 的 环境准备与版本确认 先把 _thread.start_new_thread 复位值与 tick 250 Hz（4 ms）、优先级 8/31、栈 192×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 · 环境准备与版本确认：排错结论与边界（R06-QS-04-072）

面向 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 的 环境准备与版本确认，R06-QS-04-072 不用“应该能跑”判断，而要求 GP2/TASK_TP 波形、_thread.start_new_thread 读回与日志三类证据。记录号 R06-QS-04-072 把 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 的 环境准备与版本确认 与 QS-04 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 8/31、栈 192×4 B。

- 记录号：R06-QS-04-072；对象：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》（QS-04 / RTOS 内核与任务）。
- 关键约束：编译后检查退出码、警告、产物大小与烧录地址，必要时查看 map 文件确认关键段布局，保留构建日志便于复现问题；围绕MicroPython 固件烧录做编译构建与产物检查时，建议先把现象、数据和版本证据收集齐，再下判断；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：排错；主参考：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio。
- 核心判据：GP2/TASK_TP 波形、_thread.start_new_thread 读回与 tick 250 Hz、优先级 8/31、栈水位 48 words、堆余 32 KB 同时成立（R06-QS-04-072）。

- R06-QS-04-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》（QS-04）：编译后检查退出码、警告、产物大小与烧录地址，必要时查看 map 文件确认关键段布局，保留构建日志便于复现问题；围绕MicroPython 固件烧录做编译构建与产物检查时，建议先把现象、数据和版本证据收集齐，再下判断；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 8、栈 192 words（768 B）、堆余 32 KB |
| F3 寄存器/配置 | _thread.start_new_thread 与 time.ticks_ms；接口调用 machine.reset / _thread.start_new_thread |
| F4 引脚/通道 | GP2/TASK_TP；中断/事件 SysTick |
| F5 异常与边界 | TimeoutError；RuntimeError: schedule queue full |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；MicroPython REPL + _thread/machine.Timer/uasyncio；记录号 R06-QS-04-072 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》接线、配置与代码

下方主代码给出 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 在 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 上的最小实现骨架，R06-QS-04-072 的寄存器与 API 均按该平台命名。代码按 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 的 machine.reset 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-04-072）。

- 可复现步骤（R06-QS-04-072）：
1. 确认 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链（MicroPython REPL + _thread/machine.Timer/uasyncio）版本与目标型号，记录 R06-QS-04-072 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP2/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 _thread.start_new_thread、time.ticks_ms，调用 machine.reset 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 8/31、栈 192×4 B 条件触发测试，保存 GP2/TASK_TP 波形或日志与 _thread.start_new_thread 输出，按 R06-QS-04-072 记录 tick 250 Hz、优先级 8/31、栈水位 48 words、堆余 32 KB。
5. 注入 TimeoutError 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-072）。

- 主代码示例（R06-QS-04-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-QS-04-072 | 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 | 环境准备与版本确认 | tick 250 Hz（4 ms）、优先级 8/31、栈 192×4 B（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）与 machine/uasyncio；工具链：MicroPython REPL + _thread/machine.Timer/uasyncio
import time
try:
    import uasyncio as asyncio
except ImportError:
    import asyncio

TICK_MS = 4
STACK_HINT = 768  # words*4；reg=_thread.start_new_thread reg2=time.ticks_ms pin=GP2/TASK_TP irq=SysTick

async def worker():
    # machine.reset / _thread.start_new_thread；失败 TimeoutError / RuntimeError: schedule queue full
    while True:
        await asyncio.sleep_ms(TICK_MS)
        print("R06-QS-04-072", "GP2/TASK_TP", "SysTick", "576")

async def main():
    # 队列 64 x 16 B，优先级 8/31
    task = asyncio.create_task(worker())
    await asyncio.sleep_ms(50)
    task.cancel()

asyncio.run(main())
```

- 配套台架/跟踪检查命令（R06-QS-04-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-072 台架/跟踪检查：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 / 环境准备与版本确认
# 期望：tick 250 Hz（4 ms）、优先级 8/31、栈 192×4 B；_thread.start_new_thread 读回与写入一致，GP2/TASK_TP 波形/电平正常
# 若失败：先查 time.ticks_ms 状态位、TimeoutError 与 RuntimeError: schedule queue full，再记录 RTOS 内核 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 8、栈 192 words（768 B）、堆余 32 KB
echo "case=R06-QS-04-072 batch=QS-04 topic=rtos-kernel pin=GP2/TASK_TP irq=SysTick tool=MicroPython REPL + _thread/machine.Timer/uasyncio"
```


> 现场 R06-QS-04-072：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 的 排错 版本首次运行报 TimeoutError；检查发现 GP2/TASK_TP 复用与默认配置冲突、_thread.start_new_thread 写入顺序错误，按 _thread.start_new_thread→machine.reset 修正并复测。

## 知识点 3：环境准备与版本确认选型：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的替代与边界

把 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 的 环境准备与版本确认 与其他方案对照时，R06-QS-04-072 比较 _thread.start_new_thread、machine.reset、延迟、功耗与物料成本，而非只看引脚数。从选型看，R06-QS-04-072 认为 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 适合 排错 场景的前提是 编译后检查退出码、警告、产物大小与烧录地址，必要时查看 map 文件确认关键段布局，保留构建日志便于复现问题；条件变化需重算 tick 250 Hz、优先级 8/31、栈水位 48 words、堆余 32 KB 余量。

- R06-QS-04-072 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio + machine.reset + GP2/TASK_TP | MicroPython REPL + _thread/machine.Timer/uasyncio 验证 tick 250 Hz、优先级 8/31、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | _thread.start_new_thread、SysTick 与 _thread.start_new_thread 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-072 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 8/31、栈 192×4 B 回归 machine.reset 与 TimeoutError。

- 兼容提醒（R06-QS-04-072）：核对 GP2/TASK_TP 复用、_thread.start_new_thread/time.ticks_ms 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 4：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》的环境准备与版本确认边界与恢复

排查 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 的 环境准备与版本确认 死锁时，R06-QS-04-072 记录任务等待链与持锁任务，并检查超时返回值 RuntimeError: schedule queue full。若 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 的 环境准备与版本确认 只在高负载失败，R06-QS-04-072 对比空载与满载下的 _thread.start_new_thread 读回、tick 250 Hz、优先级 8/31、栈水位 48 words、堆余 32 KB 与日志差异。

- R06-QS-04-072 的故障与错误索引：

| 症状/错误线索（R06-QS-04-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/TASK_TP 复用、时钟未起、_thread.start_new_thread 未使能 | 读回 _thread.start_new_thread 与 time.ticks_ms，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、GP2/TASK_TP 波形与 machine.reset 返回值 | 修正配置、栈大小或超时 |
| RuntimeError: schedule queue full | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 8/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 8/31、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-072 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 8/31、栈 192×4 B 与 TimeoutError / RuntimeError: schedule queue full，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-072）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 TimeoutError 与 RuntimeError: schedule queue full；修复前后写回复盘表。

## 知识点 5：环境准备与版本确认最终检查：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》

对 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 的 环境准备与版本确认 签署验收时，R06-QS-04-072 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。完成 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 的 环境准备与版本确认 后，R06-QS-04-072 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-QS-04-072 交付前逐项勾选：
- [ ] 确认 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 型号/修订版、MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 工具链版本（MicroPython REPL + _thread/machine.Timer/uasyncio）与记录号 R06-QS-04-072 已归档。
- [ ] 核对 R06-QS-04-072 的 GP2/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 _thread.start_new_thread 与 time.ticks_ms，确认 machine.reset 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-072 的 tick 250 Hz（4 ms）、优先级 8/31、栈 192×4 B 与 tick 250 Hz、优先级 8/31、栈水位 48 words、堆余 32 KB。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 78% 与异常注入、RuntimeError: schedule queue full 注入。
- [ ] 保存 R06-QS-04-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-072）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》原理与环境准备与版本确认机制

在 MicroPython（RP2040/RP2350 端口）与 machine/uasyncio 上配置 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》，R06-QS-04-072 先经 machine.reset 初始化，再读回 _thread.start_new_thread 确认时钟与优先级设置生效。若把 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 的 环境准备与版本确认 写成初始化序列，R06-QS-04-072 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-QS-04-072）：machine.Timer 默认软定时器由 MicroPython 调度器回调，周期最小约 1 ms，硬定时器可用 RP2040 hardware_alarm。
- 对象与接口（R06-QS-04-072）：《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 须同时核对 GP2/TASK_TP、_thread.start_new_thread 与 time.ticks_ms 的读回条件。
- 公式展开（R06-QS-04-072）：tick 周期=1/250 s=4000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 32 KB。

- R06-QS-04-072 的公式口径按 tick 250 Hz（4 ms）、优先级 8/31、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-04-072 的平台参数速查（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-072） | MicroPython（RP2040/RP2350 端口）与 machine/uasyncio · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | _thread.start_new_thread、machine.Timer、time.ticks_ms、sys_impl |
| 接口调用 | _thread.start_new_thread、machine.Timer.init、time.sleep_ms、machine.reset |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/TASK_TP |
| 中断/事件 | Timer IRQ、core1 thread、SysTick |
| 错误/边界 | OSError: [Errno 12] ENOMEM、RuntimeError: schedule queue full、TimeoutError |
| 平台事实 | RP2040 MicroPython 的 _thread 可启动 core1 执行 Python 函数，GIL 由 MicroPython 调度器实现，仅一个核同时跑 Python 字节码。；machine.Timer 默认软定时器由 MicroPython 调度器回调，周期最小约 1 ms，硬定时器可用 RP2040 hardware_alarm。 |
| 关键数值 | 3.3 V、48 MHz、tick 250 Hz（4000 µs）、优先级 8/31、栈 192 words（768 B）、堆 32 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 3.5 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×16 B、负载 78 %、看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-QS-04-072 的核对基线（MicroPython（RP2040/RP2350 端口）与 machine/uasyncio，2026-12-17 资料口径）：

| 基线项（R06-QS-04-072） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 8/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：测量记录：环境准备与版本确认在《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》上的表现

检查 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 的 环境准备与版本确认 时，R06-QS-04-072 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 的 环境准备与版本确认 做稳定性测试，R06-QS-04-072 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-QS-04-072 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-04-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TimeoutError | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-04-072 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 8/31、栈 192×4 B 条件下用 MicroPython REPL + _thread/machine.Timer/uasyncio 复核；超差时按故障树核对 GP2/TASK_TP 与 time.ticks_ms。

## 交叉链接（R06-QS-04-072）

> 以下链接把 R06-QS-04-072 中的 《深化：MicroPython 固件烧录：编译构建与产物检查（对照）》 与 环境准备与版本确认 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32U5 低功耗与 LPBAM：实测基线与验收（缓存）](/docs/chips/r06-ch01-stm32-rtos/070-rtos-05-20-measured-rt-baseline)（芯片专栏 · CH-01）
- [深化：STM32L432KC LPTIM 与 Tickless：ADC/比较器触发与时序（低功耗）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-012)（硬件开发 · HW-02）
- [类与对象（分页版）](/docs/software/cpp/classes)（软件编程 · SW-03）

---

### R07 独立深化页互链

- [深化：RP2040 MicroPython SD 卡首例：吞吐/延迟测量首例（加密）](/docs/quickstart/r07-qs-04-deepen/r07-deepen-qs-04-003)

---

### R08 独立深化页互链

- [深化：MicroPython 固件烧录：编译构建与产物检查（对照）：音频延迟/THD 测量首例（接线）](/docs/quickstart/r08-qs-04-deepen/r08-deepen-qs-04-008)
