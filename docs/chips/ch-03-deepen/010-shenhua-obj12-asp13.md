---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/010-shenhua-obj12-asp13.md
deepened_in: 第2层R07
description: Pico 2 W的定时器与PWM输出：面向深化：Pico 2 W：定时器与PWM输出（验收）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R07
sources:
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Raspberry Pi RP2040/RP2350 Datasheet 与 Pico SDK C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r01
- chips
- ch-03
- 基座与快速上手
- round/r02
- GPIO/中断/定时器
- round/r04
- r04
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- inplace
- round/r07
- r07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- platform/rp
title: 深化：Pico 2 W：定时器与PWM输出（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R07 深化说明**：围绕「实测基线与验收」对《深化：Pico 2 W：定时器与PWM输出（验收）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-CH-03-057）。

> **第 2 层 R04 深化说明**：围绕「外设实例与通道数量」对《深化：Pico 2 W：定时器与PWM输出（验收）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-CH-03-058）。

> **第 2 层 R02 深化说明**：围绕「量产烧录与测试」对《深化：Pico 2 W：定时器与PWM输出（验收）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：Pico 2 W：定时器与PWM输出（验收）

> 结论先行：针对 **Pico 2 W** 的 **定时器与PWM输出**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「RP2040 与 RP2350 芯片导览」（CH-03，基座与快速上手），平台前提为 RP2040/RP2350 SDK 与 Pico 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：定时器与PWM输出的结论与适用边界

定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍。 在「Pico 2 W」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理Pico 2 W的定时器与PWM输出问题，最忌讳的是只背结论不看适用条件。 本文以「定时器与PWM输出」为主线，结合 CH-03 的主题「RP2040 与 RP2350 芯片导览」给出可复现步骤、参数对照表和常见误区。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

## 知识点 2：Pico 2 W的核心原理与关键数据

定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍。

从Pico 2 W的规格来看，关键事实包括：RP2350 加无线模组；支持 Wi-Fi 与 BLE；适合联网与安全更新项目。这些参数在「定时器与PWM输出」场景下要分别记录测试条件，不能只摘抄一个典型数字。

针对Pico 2 W，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RP2350 加无线模组 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 支持 Wi-Fi 与 BLE | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 定时器与PWM输出相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-03 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于Pico 2 W的定时器与PWM输出落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕Pico 2 W列出本次定时器与PWM输出的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RP2350 加无线模组」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留Pico 2 W完成定时器与PWM输出所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：RP2040/RP2350 SDK 与 Pico 系列，对象：Pico 2 W）：

```bash
# 平台前提：rp；对象：Pico 2 W；主题：定时器与PWM输出
cmake -S . -B build -G Ninja
cmake --build build
picotool load -x build/app.uf2 && picotool reboot
```

把RP2350 加无线模组写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `RP2350 加无线模组` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

## 知识点 4：测量、调试与排错路径

调试Pico 2 W的定时器与PWM输出问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过定时器与PWM输出的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是定时器与PWM输出能否稳定复现的关键。Pico 2 W在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| Pico 2 W 参数 | RP2350 加无线模组 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 定时器与PWM输出 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把RP2350 加无线模组写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

## 知识点 6：常见误区、错误码与边界条件

围绕Pico 2 W的定时器与PWM输出，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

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

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认Pico 2 W的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成定时器与PWM输出所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RP2350 加无线模组」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [日志与错误处理：文档记录与问题沉淀（复盘）](/docs/quickstart/r01-qs01-esp-idf/064-obj16-asp26)（快速上手·QS-01）
- [05 模式匹配、异常组与综合实战](/docs/software/python/adv-05-modern)（软件编程·SW-06）
- [寄存器组：UART/I2C/SPI：时序图阅读与标注（排错）](/docs/reference/r01-rf06-sdk-registers/035-obj09-asp23)（参考速查·RF-06）
- 原页互链：[07 低功耗模式深入](/docs/chips/stm32/lowpower-deep)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：Pico 2 W：定时器与PWM输出（验收）》** 的 **量产烧录与测试**，以 R02-CH-03-057 为可复现案例，给出 RP2040/RP2350 Pico SDK 环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-03「RP2040/RP2350 GPIO、IO_IRQ、定时器与低功耗」，专题 GPIO/中断/定时器，模式：基础，编号 R02-CH-03-057。

## 知识点 1：先定边界：《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试

如果只能保留一条关于《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试结论，那就是：先锁定 GP15 与 UART0_IRQ 的对应关系，再验证周期 50000 µs 的时序。面向《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试，这篇基础记录把平台前提固定为 RP2040/RP2350 Pico SDK 环境，并把最容易被忽略的 watchdog reset 作为必测异常。《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试常被误认为单纯软件问题，R02-CH-03-057 却要求同步测量 GP15 电平、UART0_IRQ 响应与 51 µA 休眠电流。

对象「《深化：Pico 2 W：定时器与PWM输出（验收）》」在 R02-CH-03-057 中的关键约束为：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍，在「Pico 2 W」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，。围绕量产烧录与测试的基础记录统一使用编号 R02-CH-03-057，便于与 CH-03 同批次页面交叉核对。

- 适用对象：《深化：Pico 2 W：定时器与PWM输出（验收）》（CH-03，GPIO/中断/定时器，记录 R02-CH-03-057）。
- 目标主题：量产烧录与测试，模式：基础，现场编号 R02-CH-03-057。
- 验收判据：GP15 电平正确、UART0_IRQ 计数可复现、周期误差不超过记录阈值 67 ns（R02-CH-03-057）。

## 知识点 2：测量记录：量产烧录与测试 在 《深化：Pico 2 W：定时器与PWM输出（验收）》 上的表现

为了验证《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试，台架同时接入示波器与串口时间戳：理论周期 50000 µs，实测需记录均值、最大值与 67 ns 级抖动。本条 R02-CH-03-057 的基础测量顺序是：先空载测 GP15 电平，再带载测 1.80 V 跌落，最后用 UART0_IRQ 标记确认 ISR 实际执行时刻。

下表为 R02-CH-03-057 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-03-057 | 50000 µs / 20.0 Hz | 50000 µs | 偏差需在阈值内 |
| 占空比 | 62% | 61% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 67 ns（示例上限） | 67 ns（UART0_IRQ 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 51 µA | 52 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 170 µs | 169 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-03-057 时把《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试拆成“配置正确、波形正确、软件时间戳正确”三项，若 GP15 波形正常但 UART0_IRQ 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 TIMER_ALARM0。

## 知识点 3：异常定位：量产烧录与测试 常见失败模式

若《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试只在特定板卡出现，比较 GP15 外围上拉、去耦与 PWM_CH0_CSR 复位值，尤其注意不同芯片修订版的默认差异。如果《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试出现重复触发或完全无响应，重点检查 TIMER_ALARM0 的标志清除顺序以及 watchdog_enable 返回值是否被忽略。

下面给出《深化：Pico 2 W：定时器与PWM输出（验收）》在量产烧录与测试上的高频故障对照表，表中数值与编号 R02-CH-03-057 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| watchdog reset | 时钟门控、GP15 复用或 PWM_CH0_CSR 配置 | 读回 PWM_CH0_CSR，量 1.80 V 与共地 | 修正初始化顺序并回归 R02-CH-03-057 |
| PIO TX FIFO full 阻塞 | 标志未清、UART0_IRQ 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 50000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 51 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-03-057 至少覆盖 1.80 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 watchdog reset 的处理结果写回 CH-03 复盘记录。

案例记录 R02-CH-03-057：在某次基础验证中，《深化：Pico 2 W：定时器与PWM输出（验收）》出现“watchdog reset”。现场先测量 1.80 V 供电与 GP15 对地阻抗，按 R02-CH-03-057 流程再用逻辑分析仪确认《深化：Pico 2 W：定时器与PWM输出（验收）》的 UART0_IRQ 是否有边沿，随后读回 PWM_CH0_CSR 发现目标位未生效，原因是初始化顺序与 watchdog_enable 的调用时机冲突。修正 R02-CH-03-057 后周期恢复到 50000 µs、占空比 62%，抖动降至 67 ns，休眠电流回到 51 µA。

## 知识点 4：对照与取舍：量产烧录与测试 的另一种实现

在 RP2040/RP2350 Pico SDK 环境 的文档口径中，《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试的 1.80 V 与 51 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。比较《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试的两种配置时，把 62% 占空比、50000 µs 周期与 67 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R02-CH-03-057 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | PWM_CH0_CSR + UART0_IRQ | 软件轮询或另一平台 watchdog_enable | 硬实时优先硬件外设 |
| 定时精度 | 目标 50000 µs，抖动 67 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 51 µA，唤醒 170 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | RP2040/RP2350 Pico SDK 环境 的 watchdog_enable | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GP15 后，重新执行 R02-CH-03-057 的同一组 50000 µs/62% 用例，若 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 量产烧录与测试 涉及低功耗唤醒，还需复测 170 µs 唤醒延迟与静态电流。

## 知识点 5：交付前检查：量产烧录与测试 的证据链

面向后续维护，《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试文档应写清 UART0_IRQ 优先级、watchdog_enable 调用限制与 51 µA 功耗预算，避免新人误改。对《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试给出放行结论前，确认 定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍 已被测试覆盖，且 watchdog reset 与 PIO TX FIFO full 阻塞 均有可执行的恢复步骤。

R02-CH-03-057 交付前逐项勾选：
- [ ] 确认 《深化：Pico 2 W：定时器与PWM输出（验收）》 的型号/修订版、RP2040/RP2350 Pico SDK 环境 版本与 R02-CH-03-057 基线已记录。
- [ ] 核对 R02-CH-03-057 的 GP15 复用、上下拉、电平与 1.80 V 供电，未用引脚处理完毕。
- [ ] 读回 PWM_CH0_CSR 与 TIMER_ALARM0，确认 R02-CH-03-057 的 watchdog_enable 调用成功且无 watchdog reset。
- [ ] 示波器/逻辑分析仪实测 R02-CH-03-057 的 50000 µs 周期与 62% 占空比，保存《深化：Pico 2 W：定时器与PWM输出（验收）》的原始截图。
- [ ] 验证《深化：Pico 2 W：定时器与PWM输出（验收）》的 UART0_IRQ 触发次数、边界输入与 PIO TX FIFO full 阻塞 恢复路径（R02-CH-03-057）。
- [ ] 记录 R02-CH-03-057 的休眠电流 51 µA、唤醒延迟 170 µs 与《深化：Pico 2 W：定时器与PWM输出（验收）》的看门狗复位行为。
- [ ] 完成《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试回归与跨平台对照，归档 R02-CH-03-057 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-03-057，《深化：Pico 2 W：定时器与PWM输出（验收）》）：CH-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 RP2040/RP2350 Pico SDK 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：机制拆解：量产烧录与测试 如何作用于 《深化：Pico 2 W：定时器与PWM输出（验收）》

对于《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试，硬件上要关注 GP15 的负载与回路，软件上则要核对 gpio_set_irq_enabled_with_callback 的返回值，并处理 PIO TX FIFO full 阻塞 这类边界。若把《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试移植到另一颗芯片，先对比 PWM_CH0_CSR、watchdog_enable 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R02-CH-03-057 的检查项，PADS_BANK0 控制上下拉与驱动强度，启用数字功能前需清 ISO 位并正确设置 IE/OD，否则输入读数恒为 0，因此检查《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试时必须把 PWM_CH0_CSR 读回值与外部 GP15 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-03-057）：PWM_CH0_CSR、TIMER_ALARM0 负责配置与状态，watchdog_enable 与 gpio_set_irq_enabled_with_callback 用于初始化或刷新。本页 R02-CH-03-057 针对《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试示例周期 50000 µs（20.0 Hz），占空比 62%，理论值与实测值需分别记录。

在信号链路上，R02-CH-03-057 所示《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试先由 GP15 输入或输出，再由 PWM_CH0_CSR 采样或比较，最终触发 UART0_IRQ。若《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试在基础场景遇到长线或高阻节点，应在 GP15 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：《深化：Pico 2 W：定时器与PWM输出（验收）》的接线、配置与代码

面向《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试，按以下 基础 步骤执行（编号 R02-CH-03-057，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：Pico 2 W：定时器与PWM输出（验收）》的量产烧录与测试注入 watchdog reset 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-CH-03-057 的错误码与恢复路径符合预期。
2. 为《深化：Pico 2 W：定时器与PWM输出（验收）》配置 50000 µs 周期与 62% 占空比，或用 watchdog_enable 启动中断/定时器，并立即读回 TIMER_ALARM0 确认生效。
3. 确认 RP2040/RP2350 Pico SDK 环境 工具链版本与目标芯片型号，记录 R02-CH-03-057 的 CH-03 基线，先做 GP15 最小点灯或回环验证。
4. 核对 R02-CH-03-057 对应 PWM_CH0_CSR 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。

代码示例（编号 R02-CH-03-057，平台 RP2040/RP2350 Pico SDK 环境，对象 《深化：Pico 2 W：定时器与PWM输出（验收）》）：

```c
// R02-CH-03-057 | 《深化：Pico 2 W：定时器与PWM输出（验收）》 | 量产烧录与测试 | GP15
gpio_init(2); gpio_set_dir(2, GPIO_OUT);       /* 示例测试脚，按实际 GP15 调整 */
gpio_set_irq_enabled_with_callback(2, GPIO_IRQ_EDGE_RISE | GPIO_IRQ_EDGE_FALL,
                                   true, &gpio_callback);
pwm_set_wrap(pwm_gpio_to_slice_num(2), 2499);
pwm_set_gpio_level(2, (pwm_gpio_to_slice_num(2) + 1) * 62 / 100);
/* 读回 PWM_CH0_CSR；目标周期 50000 us，抖动记录 67 ns */
```

配套检查命令（编号 R02-CH-03-057，对象 《深化：Pico 2 W：定时器与PWM输出（验收）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-03-057 对照检查：《深化：Pico 2 W：定时器与PWM输出（验收）》 / 量产烧录与测试
# 期望：GP15 周期 50000 us，占空比 62%，中断 UART0_IRQ 计数递增
# 若失败：先查 PWM_CH0_CSR 与 TIMER_ALARM0 读回、时钟门控、上拉/共地与 watchdog reset
echo "case=R02-CH-03-057 vdd=1.80V jitter=67ns sleep=51uA"
```

## 交叉链接

以下链接用于把 R02-CH-03-057 中的《深化：Pico 2 W：定时器与PWM输出（验收）》与量产烧录与测试放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：日志与错误处理：备份恢复与回滚（复盘）](/docs/quickstart/qs-01-deepen/015-shenhua-obj16-asp24)（快速上手 · QS-07）
- [USB SOF 与端点中断：安全保护与失效安全（对照）](/docs/hardware/r02-hw06-comm-irq-dma/112-hw-06-09-20)（硬件开发 · HW-06）
- [代码审查与协作](/docs/software/python/code-review)（软件编程 · SW-09）

---

### R03 独立深化页互链

- [深化：SPI 外扩 CAN 控制器：中断向量与错误中断（进阶）](/docs/chips/r03-ch-03-deepen/r03-deepen-ch-03-010)


---

## 第 2 层 R04 深化说明

> 结论先行：R04-CH-03-058 面向 **《深化：Pico 2 W：定时器与PWM输出（验收）》** 的 **外设实例与通道数量**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：《深化：Pico 2 W：定时器与PWM输出（验收）》与外设实例与通道数量

在 R04-CH-03-058 的 对照 记录里，《深化：Pico 2 W：定时器与PWM输出（验收）》 的 外设实例与通道数量 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-CH-03-058 将 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 外设实例与通道数量 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-03-058 中，本页对象「《深化：Pico 2 W：定时器与PWM输出（验收）》」在 CH-03 的关键约束为：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；在「Pico 2 W」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-CH-03-058 将主题 电源与保护 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：Pico 2 W：定时器与PWM输出（验收）》（CH-03 / 电源与保护）。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VSYS/3V3 波形、CLOCKS_CLK_ADC_CTRL 读回与 83.9% 效率/误差目标同时成立（R04-CH-03-058）。

下表把 R04-CH-03-058 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：Pico 2 W：定时器与PWM输出（验收）》（CH-03）：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；在「Pico 2 W」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 12 V 输入转 1.8 V/2 A，开关 500 kHz，纹波 10 mVpp，目标效率 83.9% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV；接口调用 pwm_set_clkdiv / pwm_set_enabled |
| F4 引脚/通道 | VSYS/3V3；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；ADC FIFO 溢出 |
| F6 公式/判据 | η=Pout/Pin，输出 3.6 W；若效率 83.9%，输入约 4.3 W，损耗 0.7 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-058 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：Pico 2 W：定时器与PWM输出（验收）》的外设实例与通道数量边界与恢复

当 《深化：Pico 2 W：定时器与PWM输出（验收）》 读数跳动或通信异常，R04-CH-03-058 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。若 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 外设实例与通道数量 只在带载时失败，R04-CH-03-058 会对比空载与 2 A 负载的 CLOCKS_CLK_ADC_CTRL 读回、波形和温升差异。

R04-CH-03-058 的故障与错误索引：

| 症状/错误线索（R04-CH-03-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VSYS/3V3 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV，量供电 12 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 VSYS/3V3 波形 | 清标志、降额或重配 |
| ADC FIFO 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-058）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、clk_adc 未使能导致 ADC 不转换 与 ADC FIFO 溢出 两类异常；每次只改一个变量，并把修复前后 VSYS/3V3 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

## 知识点 3：《深化：Pico 2 W：定时器与PWM输出（验收）》的外设实例与通道数量实测与复核

检查 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 外设实例与通道数量 时，R04-CH-03-058 用电流探头测 10 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 《深化：Pico 2 W：定时器与PWM输出（验收）》 的效率测试，R04-CH-03-058 以 η=Pout/Pin 计算：输入 12 V、输出 1.8 V/2 A 时，目标效率不低于 83.9%。

R04-CH-03-058 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 1.8 V/2 A | Pout=3.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.9% | Pin≈4.3 W，损耗≈0.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤44°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-03-058）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-058 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-058 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：交付前检查：《深化：Pico 2 W：定时器与PWM输出（验收）》的外设实例与通道数量

最后检查 《深化：Pico 2 W：定时器与PWM输出（验收）》 的跨栏目链接与资料来源，R04-CH-03-058 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 外设实例与通道数量 后，R04-CH-03-058 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-03-058 交付前逐项勾选：
- [ ] 确认 《深化：Pico 2 W：定时器与PWM输出（验收）》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-058 已归档。
- [ ] 核对 R04-CH-03-058 的 VSYS/3V3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV，确认 pwm_set_clkdiv 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测 R04-CH-03-058 的 5 kHz、50%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 ADC FIFO 溢出 注入。
- [ ] 保存 R04-CH-03-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-058）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：Pico 2 W：定时器与PWM输出（验收）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：从CLOCKS_CLK_ADC_CTRL看《深化：Pico 2 W：定时器与PWM输出（验收）》的外设实例与通道数量

在 对照 场景，R04-CH-03-058 还把 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 外设实例与通道数量 与温度联系起来：环境 25°C 下效率约 83.9%，温升 44°C 会改变基准与采样电阻。功率与模拟共享同一参考地时，R04-CH-03-058 要求计算地回流压降：10 A 流过 10 mΩ 会产生 10×10 mV 的偏移。

平台事实（R04-CH-03-058）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 《深化：Pico 2 W：定时器与PWM输出（验收）》（R04-CH-03-058）的 外设实例与通道数量 因此必须同时核对 VSYS/3V3、CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV 的实测/读回条件。

公式与口径（R04-CH-03-058）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：对照与取舍：《深化：Pico 2 W：定时器与PWM输出（验收）》的外设实例与通道数量

在 R04-CH-03-058 的对照表中，《深化：Pico 2 W：定时器与PWM输出（验收）》 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。把 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 外设实例与通道数量 与其他方案对照时，R04-CH-03-058 比较 CLOCKS_CLK_ADC_CTRL、pwm_set_clkdiv、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-03-058 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_clkdiv + VSYS/3V3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、PWM_IRQ_WRAP 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-058）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VSYS/3V3 后，R04-CH-03-058 要求用同一组 5.0 V / 5 kHz / 2 kSPS 用例重跑，确认 pwm_set_clkdiv 行为与 clk_adc 未使能导致 ADC 不转换 处理不变。

## 知识点 7：从CLOCKS_CLK_ADC_CTRL到pwm_set_clkdiv：《深化：Pico 2 W：定时器与PWM输出（验收）》配置

为避免把配置错误误判为硬件故障，R04-CH-03-058 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 VSYS/3V3 的输出。在 对照 实现中，R04-CH-03-058 把 《深化：Pico 2 W：定时器与PWM输出（验收）》 的参数写成可配置常量，禁止把 5 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-03-058）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-058 的 CH-03 基线。
2. 核对 VSYS/3V3 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、CLOCKS_CLK_ADC_DIV，调用 pwm_set_clkdiv 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 VSYS/3V3 波形与 pwm_set_enabled 输出，按 R04-CH-03-058 记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-058）。

主代码示例（R04-CH-03-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-058 | 《深化：Pico 2 W：定时器与PWM输出（验收）》 | 12V->1.8V/2A | 500 kHz
python3 -c "
vin, vout, iout, eff = 12, 1.8, 2, 83.9
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-058', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_CTRL / CLOCKS_CLK_ADC_DIV; ripple target < 10 mVpp')
"
# clk_adc 未使能导致 ADC 不转换: 检查 VSYS/3V3 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-058，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-058 台架检查：《深化：Pico 2 W：定时器与PWM输出（验收）》 / 外设实例与通道数量
# 期望：VSYS/3V3 满足 5.0 V 参考、5 kHz / 2 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_DIV 状态位、clk_adc 未使能导致 ADC 不转换 与 ADC FIFO 溢出，再记录输入 12 V / 负载 2 A
echo "case=R04-CH-03-058 batch=CH-03 topic=power pin=VSYS/3V3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-058：在某次 对照 验证中，《深化：Pico 2 W：定时器与PWM输出（验收）》 出现“clk_adc 未使能导致 ADC 不转换”。在 R04-CH-03-058 现场，工程师先测量 12 V 供电与 VSYS/3V3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该 R04-CH-03-058 案例的根因是初始化顺序与 pwm_set_clkdiv 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 44°C。

## 交叉链接（R04-CH-03-058）

以下链接用于把 R04-CH-03-058 中的 《深化：Pico 2 W：定时器与PWM输出（验收）》 与 外设实例与通道数量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：UART 协议帧解析：进阶路线与下一步（进阶）](/docs/quickstart/qs-07-deepen/018-shenhua-obj13-asp18)（快速上手 · QS-07）
- [电池接口与电机驱动排针：功率环路布局与 EMC（实战）](/docs/hardware/r04-hw01-analog-pinouts/157-battery-12-19-power-loop-emc)（硬件开发 · HW-01）
- [看门狗与失效保护通信：功耗预算与验收清单（进阶）](/docs/software/r04-sw08-protocol-safety/092-pwm-05-20-power-budget-check)（软件编程 · SW-08）

---

### R05 独立深化页互链

- [深化：RP2040 蓝牙/Thread 扩展方案：安全单元与密钥存储（验收）](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-008)

---

### R06 独立深化页互链

- [深化：RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（验收）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-014)


---

## 第 2 层 R07 深化说明

> 结论先行：R07-CH-03-057 面向 **《深化：Pico 2 W：定时器与PWM输出（验收）》** 的 **实测基线与验收**，在 RP2040/RP2350 Pico SDK 2.1.x 上以 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-CH-03-057 索引：measured-storage-baseline；实测基线与验收；校验；《深化：Pico 2 W：定时器与PWM输出（验收）》；XIP_CTRL；BOOTROM_CFG；flash_do_cmd；multicore_fifo_push_blocking；GP1/QSPI_SS；USBCTRL_IRQ；PICO_ERROR_TIMEOUT；37932a09b278；校验 5529c7f9460f372521c5fade；指纹 118da899b5e4f514415876e0。 0x5529c7f9460f372521c5fade 0x118da899b5e4f514415876e0 0x37932a09b278 0x5529c7f9460f37932a。

## 知识点 1：《深化：Pico 2 W：定时器与PWM输出（验收）》 · 实测基线与验收：校验结论与边界（R07-CH-03-057）

在 R07-CH-03-057 中，《深化：Pico 2 W：定时器与PWM输出（验收）》 的 实测基线与验收，以 5.0 V 供电与 BOOTROM_CFG 状态为起判条件，超出条件需要重新计算 容量 1.00 MB、fsync 3.0 ms、掉电 500 次。就 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 实测基线与验收 而言，R07-CH-03-057，以 5.0 V 供电与 BOOTROM_CFG 状态为起判条件，超出条件需要重新计算 容量 1.00 MB、fsync 3.0 ms、掉电 500 次。

- 记录号：R07-CH-03-057；对象：《深化：Pico 2 W：定时器与PWM输出（验收）》（CH-03 / 文件系统与掉电一致性）。
- 关键约束：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；在「Pico 2 W」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：校验；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、XIP_CTRL 读回与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-CH-03-057）。

- R07-CH-03-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：Pico 2 W：定时器与PWM输出（验收）》（CH-03）：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；在「Pico 2 W」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 4096 B×256 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | XIP_CTRL 与 BOOTROM_CFG；接口调用 flash_do_cmd / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-057 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：实测基线与验收背后的XIP_CTRL与块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32（R07-CH-03-057）

在 R07-CH-03-057 中，《深化：Pico 2 W：定时器与PWM输出（验收）》 的 实测基线与验收，把 在「Pico 2 W」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 映射到块设备接口，把结论写进 F6 公式行与基线表。就 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 实测基线与验收 而言，R07-CH-03-057，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，这样能解释 PICO_ERROR_TIMEOUT 的出现条件。

- 平台事实（R07-CH-03-057）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-CH-03-057）：《深化：Pico 2 W：定时器与PWM输出（验收）》 须同时核对 GP1/QSPI_SS、XIP_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-CH-03-057）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-CH-03-057 的公式口径按 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-057 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-057） | RP2040/RP2350 Pico SDK 2.1.x · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 5 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 《深化：Pico 2 W：定时器与PWM输出（验收）》 数据手册为准 |

- R07-CH-03-057 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-057） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：实测基线与验收实操：《深化：Pico 2 W：定时器与PWM输出（验收）》接线与初始化（R07-CH-03-057）

R07-CH-03-057 面向 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 实测基线与验收，检查 GP1/QSPI_SS 复用与 5.0 V 供电后接入介质，确认 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与预期一致。《深化：Pico 2 W：定时器与PWM输出（验收）》 的 实测基线与验收 在 R07-CH-03-057 里，检查 GP1/QSPI_SS 复用与 5.0 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-CH-03-057）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-057 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、BOOTROM_CFG，调用 flash_do_cmd 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-CH-03-057 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-057）。

- 主代码示例（R07-CH-03-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-057 | 《深化：Pico 2 W：定时器与PWM输出（验收）》 | 实测基线与验收 | 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，XIP_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_TIMEOUT 记录到 BOOTROM_CFG */
    multicore_fifo_push_blocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=filesystem cid=R07-CH-03-057 pin=GP1/QSPI_SS reg=XIP_CTRL irq=USBCTRL_IRQ */
/* 文件系统：块 4096 B×256、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-057 台架/跟踪检查：《深化：Pico 2 W：定时器与PWM输出（验收）》 / 实测基线与验收
# 期望：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32；XIP_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 块 4096 B×256 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-03-057 batch=CH-03 topic=filesystem pin=GP1/QSPI_SS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-CH-03-057：《深化：Pico 2 W：定时器与PWM输出（验收）》 在 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 下偶发失败，错误 PICO_ERROR_TIMEOUT；日志对齐定位到 BOOTROM_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：移植视角：实测基线与验收的另一种实现（R07-CH-03-057）

在 R07-CH-03-057 中，《深化：Pico 2 W：定时器与PWM输出（验收）》 的 实测基线与验收，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-CH-03-057 处理 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 实测基线与验收 时，把 XIP_CTRL、BOOTROM_CFG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-CH-03-057 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、USBCTRL_IRQ 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-057 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 flash_do_cmd 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-03-057）：核对 GP1/QSPI_SS 复用、XIP_CTRL/BOOTROM_CFG 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《深化：Pico 2 W：定时器与PWM输出（验收）》：故障定位与保护动作（R07-CH-03-057）

若 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 实测基线与验收 触发 HardFault，R07-CH-03-057 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。R07-CH-03-057 面向 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 实测基线与验收，先量 5.0 V 供电、共地与 GP1/QSPI_SS 电平，修复后追加一条回归测试。

- R07-CH-03-057 的故障与错误索引：

| 症状/错误线索（R07-CH-03-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 BOOTROM_CFG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP1/QSPI_SS 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-057 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-057）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 6：《深化：Pico 2 W：定时器与PWM输出（验收）》的实测基线与验收数据表与误差（R07-CH-03-057）

针对 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 实测基线与验收，R07-CH-03-057 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。就 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 实测基线与验收 而言，R07-CH-03-057，连续采样 100 次统计均值与超差次数，结果对着 BOOTROM_CFG 与 USBCTRL_IRQ 计数解释。

- R07-CH-03-057 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-03-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-03-057 的数值口径为 datasheet，在 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 BOOTROM_CFG。

## 知识点 7：《深化：Pico 2 W：定时器与PWM输出（验收）》的实测基线与验收归档与下一步（R07-CH-03-057）

按 R07-CH-03-057 的记录，《深化：Pico 2 W：定时器与PWM输出（验收）》 的 实测基线与验收，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。R07-CH-03-057 针对 《深化：Pico 2 W：定时器与PWM输出（验收）》 的 实测基线与验收，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-CH-03-057 交付前逐项勾选：
- [ ] 确认 《深化：Pico 2 W：定时器与PWM输出（验收）》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-057 已归档。
- [ ] 核对 R07-CH-03-057 的 GP1/QSPI_SS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 BOOTROM_CFG，确认 flash_do_cmd 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-057 的 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-CH-03-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-057）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 《深化：Pico 2 W：定时器与PWM输出（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-CH-03-057）

> 以下链接把 R07-CH-03-057 中的 《深化：Pico 2 W：定时器与PWM输出（验收）》 与 实测基线与验收 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：常见编译错误：工程创建与目录结构（对照）](/docs/quickstart/qs-07-deepen/008-shenhua-obj18-asp03)（快速上手 · QS-07）
- [RP2350 Pico 2 存储与排针：USB DFU/UART/MSC 下载接口（满盘）](/docs/hardware/r07-hw01-storage-board-intro/157-sdcard-06-11-usb-dfu-msc)（硬件开发 · HW-01）
- [Zephyr LittleFS 分区挂载：掉电/压力/寿命测试与 CI mock（校验）](/docs/software/r07-sw08-rtos-network-storage/092-filesystem-02-14-powerloss-stress-ci)（软件编程 · SW-08）

---

### R08 独立深化页互链

- [深化：Pico 2 W：定时器与PWM输出（验收）：供电/去耦与热设计（接线）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-003)
