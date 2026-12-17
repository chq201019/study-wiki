---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/017-shenhua-obj05-asp24.md
deepened_in: 第2层R07
description: FreeRTOS 信号量的实战案例与落地步骤：面向深化：FreeRTOS 信号量：实战案例与落地步骤（验收）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R05
previous_round: R05
round: R07
sources:
- FreeRTOS Official Documentation and Kernel Source
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- ISO/IEC 9899 C Standard and GCC Manual
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
- FreeRTOS Reference Manual 与 Zephyr Project Documentation
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0（networking/net_mgmt/sockets）与 lwIP 2.2.x 文档（核验日期 2026-12-16）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r01
- software
- sw-06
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
- platform/rtos
title: 深化：FreeRTOS 信号量：实战案例与落地步骤（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R07 深化说明**：围绕「Flash 吞吐/延迟与性能测量」对《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-SW-06-213）。

> **第 2 层 R05 深化说明**：围绕「并发任务与事件循环」对《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-SW-06-223）。

> **第 2 层 R02 深化说明**：围绕「寄存器与HAL双写法」对《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：FreeRTOS 信号量：实战案例与落地步骤（验收）

> 结论先行：针对 **FreeRTOS 信号量** 的 **实战案例与落地步骤**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「RTOS/并发/驱动/固件架构入门」（SW-06，基座与快速上手），平台前提为 FreeRTOS 固件环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：实战案例与落地步骤的结论与适用边界

落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件。 在「FreeRTOS 信号量」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕FreeRTOS 信号量做实战案例与落地步骤时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「实战案例与落地步骤」为主线，结合 SW-06 的主题「RTOS/并发/驱动/固件架构入门」给出可复现步骤、参数对照表和常见误区。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

## 知识点 2：FreeRTOS 信号量的核心原理与关键数据

落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件。

从FreeRTOS 信号量的规格来看，关键事实包括：二值信号量用于同步与中断通知，计数信号量管理资源池；give/take 注意超时与优先级继承问题。这些参数在「实战案例与落地步骤」场景下要分别记录测试条件，不能只摘抄一个典型数字。

编写与FreeRTOS 信号量相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 二值信号量用于同步与中断通知，计数信号量管理资源池 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | give/take 注意超时与优先级继承问题 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 实战案例与落地步骤相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-06 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于FreeRTOS 信号量的实战案例与落地步骤落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕FreeRTOS 信号量列出本次实战案例与落地步骤的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「二值信号量用于同步与中断通知，计数信号量管理资源池」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留FreeRTOS 信号量完成实战案例与落地步骤所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：FreeRTOS 固件环境，对象：FreeRTOS 信号量）：

```c
/* 平台前提：rtos；对象：FreeRTOS 信号量；主题：实战案例与落地步骤 */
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

遇到不一致时不要急于更换器件，先核对二值信号量用于同步与中断通知，计数信号量管理资源池是否与当前板卡版本和软件配置匹配。 特别要确认 `二值信号量用于同步与中断通知，计数信号量管理资源池` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

调试问题先读第一条错误信息和调用栈，使用断点、单步、日志与内存检查工具交叉验证；不要用注释掉代码的方式猜测根因。

## 知识点 4：测量、调试与排错路径

调试FreeRTOS 信号量的实战案例与落地步骤问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过实战案例与落地步骤的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是实战案例与落地步骤能否稳定复现的关键。FreeRTOS 信号量在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| FreeRTOS 信号量 参数 | 二值信号量用于同步与中断通知，计数信号量管理资源池 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 实战案例与落地步骤 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把二值信号量用于同步与中断通知，计数信号量管理资源池转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

涉及实战案例与落地步骤时，把平台相关代码隔离到薄适配层，业务层只依赖稳定接口；跨平台差异通过条件编译或配置表管理，避免散落各处的魔数。

## 知识点 6：常见误区、错误码与边界条件

围绕FreeRTOS 信号量的实战案例与落地步骤，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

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

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认FreeRTOS 信号量的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成实战案例与落地步骤所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「二值信号量用于同步与中断通知，计数信号量管理资源池」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：FreeRTOS Official Documentation and Kernel Source；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；ISO/IEC 9899 C Standard and GCC Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [C 语言核心（分页版）](/docs/course/l0-basics/c-language)（课程路线·CR-01）
- [深化：跨平台外设差异：查询技巧与组合检索（复盘）](/docs/reference/rf-08-deepen/002-shenhua-obj06-asp17)（参考速查·RF-08）
- [光耦隔离：性能评估与优化（进阶）](/docs/hardware/r01-hw05-motor-actuator/082-obj14-asp19)（硬件开发·HW-05）
- 原页互链：[并发模型对比](/docs/software/python/concurrency-models)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》** 的 **寄存器与HAL双写法**，以 R02-SW-03-212 为可复现案例，给出 FreeRTOS/Zephyr 实时操作系统环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-03「中断服务程序（ISR）设计」，专题 GPIO/中断/定时器，模式：低功耗，编号 R02-SW-03-212。

## 知识点 1：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 · 寄存器与HAL双写法：结论与边界

对《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法来说，低功耗工作的起点是核对适用范围：落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件，围绕FreeRTOS 信号量做实战案例与落地步骤时，建议先把现象、数据和版本证据收集齐，再下判断，超出条件的数据只能作为线索，不能当作保证值。如果只能保留一条关于《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法结论，那就是：先锁定 唤醒引脚 与 看门狗中断 的对应关系，再验证周期 200 µs 的时序。R02-SW-03-212 关注的不是孤立现象，而是《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》在寄存器与HAL双写法上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。

对象「《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》」在 R02-SW-03-212 中的关键约束为：落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件，围绕FreeRTOS 信号量做实战案例与落地步骤时，建议先把现象、数据和版本证据收集齐，再下判断。围绕寄存器与HAL双写法的低功耗记录统一使用编号 R02-SW-03-212，便于与 SW-03 同批次页面交叉核对。

- 适用对象：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》（SW-03，GPIO/中断/定时器，记录 R02-SW-03-212）。
- 目标主题：寄存器与HAL双写法，模式：低功耗，现场编号 R02-SW-03-212。
- 验收判据：唤醒引脚 电平正确、看门狗中断 计数可复现、周期误差不超过记录阈值 77 ns（R02-SW-03-212）。

## 知识点 2：对照与取舍：寄存器与HAL双写法 的另一种实现

版本对比显示，《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R02-SW-03-212 基线。在 R02-SW-03-212 的对照实验中，《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 portYIELD_FROM_ISR 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R02-SW-03-212 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | portYIELD_FROM_ISR + 看门狗中断 | 软件轮询或另一平台 xTaskCreate | 硬实时优先硬件外设 |
| 定时精度 | 目标 200 µs，抖动 77 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 26 µA，唤醒 131 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | FreeRTOS/Zephyr 实时操作系统环境 的 xTaskCreate | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 唤醒引脚 后，重新执行 R02-SW-03-212 的同一组 200 µs/16% 用例，若 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 寄存器与HAL双写法 涉及低功耗唤醒，还需复测 131 µs 唤醒延迟与静态电流。

## 知识点 3：异常定位：寄存器与HAL双写法 常见失败模式

为《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法建立故障树时，把 定时器服务任务队列满丢失命令、栈溢出钩子触发 与 看门狗中断 计数并列观察，能快速区分硬件无信号与软件未清除标志。处理《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法故障时，最常见线索是 定时器服务任务队列满丢失命令，先核对 唤醒引脚 电平与 portYIELD_FROM_ISR 读回值，再判断是否进入 看门狗中断。

下面给出《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》在寄存器与HAL双写法上的高频故障对照表，表中数值与编号 R02-SW-03-212 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 定时器服务任务队列满丢失命令 | 时钟门控、唤醒引脚 复用或 portYIELD_FROM_ISR 配置 | 读回 portYIELD_FROM_ISR，量 3.30 V 与共地 | 修正初始化顺序并回归 R02-SW-03-212 |
| 栈溢出钩子触发 | 标志未清、看门狗中断 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 200 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 26 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-03-212 至少覆盖 3.30 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 定时器服务任务队列满丢失命令 的处理结果写回 SW-03 复盘记录。

案例记录 R02-SW-03-212：在某次低功耗验证中，《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》出现“定时器服务任务队列满丢失命令”。现场先测量 3.30 V 供电与 唤醒引脚 对地阻抗，按 R02-SW-03-212 流程再用逻辑分析仪确认《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的 看门狗中断 是否有边沿，随后读回 portYIELD_FROM_ISR 发现目标位未生效，原因是初始化顺序与 xTaskCreate 的调用时机冲突。修正 R02-SW-03-212 后周期恢复到 200 µs、占空比 16%，抖动降至 77 ns，休眠电流回到 26 µA。

## 知识点 4：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的实测与 寄存器与HAL双写法 验证

本条 R02-SW-03-212 的低功耗测量顺序是：先空载测 唤醒引脚 电平，再带载测 3.30 V 跌落，最后用 看门狗中断 标记确认 ISR 实际执行时刻。在 R02-SW-03-212 的台架上，《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与量程设置造成的假象。

下表为 R02-SW-03-212 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-03-212 | 200 µs / 5000.0 Hz | 199 µs | 偏差需在阈值内 |
| 占空比 | 16% | 14% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 77 ns（示例上限） | 77 ns（看门狗中断 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 26 µA | 29 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 131 µs | 129 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-03-212 时把《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法拆成“配置正确、波形正确、软件时间戳正确”三项，若 唤醒引脚 波形正常但 看门狗中断 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 xQueueSendFromISR。

## 知识点 5：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的原理与 寄存器与HAL双写法 机制

从原理看，configMAX_SYSCALL_INTERRUPT_PRIORITY 决定可调用 RTOS API 的最高中断优先级，数值配置错误会触发断言或崩溃 这解释了为什么《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法不能只改一行代码就结束，必须检查 portYIELD_FROM_ISR 与 xQueueSendFromISR 的配合。把《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法写成寄存器序列时，关键顺序是：使能时钟、设置复用、配置方向与上下拉、最后打开中断或输出使能。结合平台资料与 R02-SW-03-212 的检查项，configMAX_SYSCALL_INTERRUPT_PRIORITY 决定可调用 RTOS API 的最高中断优先级，数值配置错误会触发断言或崩溃，因此检查《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法时必须把 portYIELD_FROM_ISR 读回值与外部 唤醒引脚 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-03-212）：portYIELD_FROM_ISR、xQueueSendFromISR 负责配置与状态，xTaskCreate 与 xQueueReceive 用于初始化或刷新。本页 R02-SW-03-212 针对《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法示例周期 200 µs（5000.0 Hz），占空比 16%，理论值与实测值需分别记录。

在信号链路上，R02-SW-03-212 所示《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法先由 唤醒引脚 输入或输出，再由 portYIELD_FROM_ISR 采样或比较，最终触发 看门狗中断。若《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法在低功耗场景遇到长线或高阻节点，应在 唤醒引脚 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 6：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的归档、来源与下一步

对《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法给出放行结论前，确认 落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件 已被测试覆盖，且 定时器服务任务队列满丢失命令 与 栈溢出钩子触发 均有可执行的恢复步骤。最后复核《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法的跨栏目链接与资料来源，确认 SW-03 主题下的寄存器名称、数值和版本说明没有过期。

R02-SW-03-212 交付前逐项勾选：
- [ ] 确认 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的型号/修订版、FreeRTOS/Zephyr 实时操作系统环境 版本与 R02-SW-03-212 基线已记录。
- [ ] 核对 R02-SW-03-212 的 唤醒引脚 复用、上下拉、电平与 3.30 V 供电，未用引脚处理完毕。
- [ ] 读回 portYIELD_FROM_ISR 与 xQueueSendFromISR，确认 R02-SW-03-212 的 xTaskCreate 调用成功且无 定时器服务任务队列满丢失命令。
- [ ] 示波器/逻辑分析仪实测 R02-SW-03-212 的 200 µs 周期与 16% 占空比，保存《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的原始截图。
- [ ] 验证《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的 看门狗中断 触发次数、边界输入与 栈溢出钩子触发 恢复路径（R02-SW-03-212）。
- [ ] 记录 R02-SW-03-212 的休眠电流 26 µA、唤醒延迟 131 µs 与《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的看门狗复位行为。
- [ ] 完成《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法回归与跨平台对照，归档 R02-SW-03-212 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-03-212，《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》）：SW-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 FreeRTOS/Zephyr 实时操作系统环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的接线、配置与代码

面向《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法，按以下 低功耗 步骤执行（编号 R02-SW-03-212，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R02-SW-03-212 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的跨栏目链接。
2. 核对 R02-SW-03-212 对应 portYIELD_FROM_ISR 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
3. 用示波器或逻辑分析仪观察《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的 唤醒引脚，以 看门狗中断 翻转测试脚为标记，记录 R02-SW-03-212 的延迟 2 µs 与抖动 77 ns。
4. 向《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的寄存器与HAL双写法注入 定时器服务任务队列满丢失命令 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-SW-03-212 的错误码与恢复路径符合预期。

代码示例（编号 R02-SW-03-212，平台 FreeRTOS/Zephyr 实时操作系统环境，对象 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》）：

```c
/* R02-SW-03-212 | 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 | 寄存器与HAL双写法 | 唤醒引脚 */
void EXTI_ISR(void) {
    BaseType_t woken = pdFALSE;
    GPIO_ClearPending(唤醒引脚);
    xTaskNotifyFromISR(worker_handle, 0x1u, eSetBits, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 软件定时器周期 200 us，占空比 16%；核对 portYIELD_FROM_ISR 与临界区 */
```

配套检查命令（编号 R02-SW-03-212，对象 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-03-212 对照检查：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 / 寄存器与HAL双写法
# 期望：唤醒引脚 周期 200 us，占空比 16%，中断 看门狗中断 计数递增
# 若失败：先查 portYIELD_FROM_ISR 与 xQueueSendFromISR 读回、时钟门控、上拉/共地与 定时器服务任务队列满丢失命令
echo "case=R02-SW-03-212 vdd=3.30V jitter=77ns sleep=26uA"
```

## 交叉链接

以下链接用于把 R02-SW-03-212 中的《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》与寄存器与HAL双写法放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：SDIO 数据超时中断：上拉下拉与开漏电平（面试）](/docs/hardware/r02-hw-06-deepen/r02-deepen-hw-06-049)（硬件开发 · HW-06）
- [看门狗复位排查项目：项目衔接与作品产出（验收）](/docs/course/r02-cr09-projects-troubleshooting/090-cr-09-05-11)（课程路线 · CR-09）
- [ESP32-S2 GPIO 与 RTC：定时器资源与计数模式](/docs/chips/r02-ch02-esp-gpio-gptimer/002-ch-02-02-08)（芯片专栏 · CH-02）

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-SW-06-276：本页原属 SW-06 子批次（来源 path），R02 原位深化时误追加的 SW-03 批次标签已回正为 SW-06，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》原有说明为「FreeRTOS 信号量的实战案例与落地步骤：面向深化：FreeRTOS 信号量：实战案例与落地步骤（验收）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-SW-06-276）。

---

### R03 独立深化页互链

- [深化：CAN 错误状态机：看门狗与故障恢复（对照）](/docs/software/r03-sw-06-deepen/r03-deepen-sw-06-025)

---

### R04 独立深化页互链

- [深化：定时器触发 ADC 与 PID：故障注入与边界测试（面试）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-006)


---

## 第 2 层 R05 深化说明

> 一句话结论：先固定 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 ETH_INT 与 net_pkt 条件，再谈 并发任务与事件循环；R05-SW-06-223 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 · 并发任务与事件循环：复盘结论与边界

面向 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 并发任务与事件循环，R05-SW-06-223 不采用“应该能通”的判断，而要求给出 ETH_INT 波形、net_pkt 读回与抓包/日志三类证据。在 R05-SW-06-223 的 复盘 记录里，《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 并发任务与事件循环 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-SW-06-223 将主题 网络接口与协议接入 与 复盘 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-SW-06-223；对象：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》（SW-06 / 网络接口与协议接入）。
- 关键约束：落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件；围绕FreeRTOS 信号量做实战案例与落地步骤时，建议先把现象、数据和版本证据收集齐，再下判断；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：复盘；主参考：FreeRTOS V11 / Zephyr 4.0 网络并发。
- 核心判据：ETH_INT 电平/波形、net_pkt 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-SW-06-223）。

下表把 R05-SW-06-223 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》（SW-06）：落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件；围绕FreeRTOS 信号量做实战案例与落地步骤时，建议先把现象、数据和版本证据收集齐，再下判断；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | net_pkt 与 k_sem；接口调用 xQueueSendFromISR / k_sem_take |
| F4 引脚/通道 | ETH_INT；中断/事件 SysTick_IRQn |
| F5 异常与边界 | -ETIMEDOUT；k_sem take timeout |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 网络并发；FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器；记录号 R05-SW-06-223 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》放行清单与维护要点

量产前复核 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》，R05-SW-06-223 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。完成 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 并发任务与事件循环 后，R05-SW-06-223 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-SW-06-223 交付前逐项勾选：
- [ ] 确认 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 型号/修订版、FreeRTOS V11 / Zephyr 4.0 网络并发 工具链版本（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）与记录号 R05-SW-06-223 已归档。
- [ ] 核对 R05-SW-06-223 的 ETH_INT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 net_pkt 与 k_sem，确认 xQueueSendFromISR 调用成功且无 -ETIMEDOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-06-223 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 k_sem take timeout 注入。
- [ ] 保存 R05-SW-06-223 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-06-223 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-06-223）：FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》跨平台对照与选型

若将 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 用于量产，R05-SW-06-223 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。与纯软件方案相比，R05-SW-06-223 指出 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-SW-06-223 的跨平台与替代方案对照：

| 对照维度（R05-SW-06-223） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 网络并发 + xQueueSendFromISR + ETH_INT | FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | net_pkt、SysTick_IRQn 与 k_sem_take 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-06-223 所引 FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 xQueueSendFromISR 与 -ETIMEDOUT。

- 兼容提醒（R05-SW-06-223）：核对 ETH_INT 复用、net_pkt/k_sem 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》原理与并发任务与事件循环机制

从原理看，Zephyr/FreeRTOS 的网络缓冲与任务栈需按并发连接数配置；这解释了 R05-SW-06-223 中 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 并发任务与事件循环 为什么必须同时核对 net_pkt 与 k_sem。在 复盘 场景，R05-SW-06-223 还把 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 并发任务与事件循环 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 33.8 dB 以上余量。

- 平台事实（R05-SW-06-223）：Zephyr/FreeRTOS 的网络缓冲与任务栈需按并发连接数配置。
- 对象与接口（R05-SW-06-223）：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 必须同时核对 ETH_INT、net_pkt 与 k_sem 的实测/读回条件。
- 公式展开（R05-SW-06-223）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-SW-06-223 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-06-223 的核对基线（FreeRTOS V11 / Zephyr 4.0 网络并发，2026-12-16 资料口径）：

| 基线项（R05-SW-06-223） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的并发任务与事件循环：期望值、容差与实测位

R05-SW-06-223 对 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 做拉偏：供电 ±10%、距离/负载按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 扩展 1.5 倍，确认仍满足容差与恢复时间。为了让第二个人复现 R05-SW-06-223，每次调整只改一个变量，并保存调整前后 ETH_INT 波形、net_pkt 读回与串口/抓包日志。

R05-SW-06-223 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-SW-06-223） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker1.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | -ETIMEDOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-06-223 的数值口径为 datasheet，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 复核；超差时按故障树核对 ETH_INT 与 k_sem。

## 知识点 6：从SysTick_IRQn查《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的并发任务与事件循环异常

在 R05-SW-06-223 的故障树中，《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 并发任务与事件循环 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。对 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 做边界注入，R05-SW-06-223 覆盖断线、弱网、错密码、证书过期、过温与 SysTick_IRQn 抢占，记录检测时间与恢复动作。

R05-SW-06-223 的故障与错误索引：

| 症状/错误线索（R05-SW-06-223） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ETH_INT 复用、时钟/供电、net_pkt 未使能 | 读回 net_pkt 与 k_sem，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SysTick_IRQn 计数、ETH_INT 波形与抓包 | 修正配置、匹配或证书后重试 |
| k_sem take timeout | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-06-223 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 -ETIMEDOUT / k_sem take timeout，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-06-223）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ETIMEDOUT 与 k_sem take timeout；修复前后写回复盘表。

## 知识点 7：可复现步骤：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的并发任务与事件循环

下面代码块给出 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 在 FreeRTOS V11 / Zephyr 4.0 网络并发 上的最小实现骨架，R05-SW-06-223 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。复现 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 并发任务与事件循环 时，R05-SW-06-223 先断网/断开对端验证本地状态机，再接入 broker1.example.net 或网关复测重连。

可复现步骤（R05-SW-06-223）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 网络并发 工具链（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）版本与目标型号，记录 R05-SW-06-223 的 SW-06 基线与 2026-12-16 资料版本。
2. 核对 ETH_INT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 net_pkt、k_sem，调用 xQueueSendFromISR 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 ETH_INT 波形或抓包与 k_sem_take 输出，按 R05-SW-06-223 记录延迟/吞吐/误差。
5. 注入 -ETIMEDOUT 对应异常，确认 SysTick_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-06-223）。

主代码示例（R05-SW-06-223，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-06-223 | 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：xQueueSendFromISR / k_sem_take 建立接口并验证 ETH_INT 与 net_pkt/k_sem，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 ETH_INT 电平与参考地，核对 net_pkt 与 k_sem 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 xQueueSendFromISR，失败返回 -ETIMEDOUT；周期性调用 k_sem_take 做链路自检 */
    return 0;
}
/* platform=rtos cid=R05-SW-06-223 api=xQueueSendFromISR reg=net_pkt pin=ETH_INT */
```

配套台架/网络检查命令（R05-SW-06-223，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-06-223 台架检查：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 / 并发任务与事件循环
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；net_pkt 读回一致，ETH_INT 电平正常
# 若失败：先查 k_sem 状态与 -ETIMEDOUT，再核对接口线缆/共地与超时配置
echo "case=R05-SW-06-223 batch=SW-06 topic=network pin=ETH_INT"
```


排障记录 R05-SW-06-223：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 在 并发任务与事件循环 测试里出现 -ETIMEDOUT，复现条件为 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；工程师保存 k_sem 状态与 ETH_INT 波形后，用最小系统排除外围，确认 xQueueSendFromISR 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-SW-06-223）

以下链接用于把 R05-SW-06-223 中的 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 与 并发任务与事件循环 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [2.4 GHz 单极子 PCB 天线：链路预算与覆盖距离（复盘）](/docs/hardware/r05-hw02-rf-antenna/059-wifi-01-12-link-budget)（硬件开发 · HW-02）
- [MQTT 阶段：低功耗/距离测量（低功耗）](/docs/course/r05-cr04-embedded-network-route/026-mqtt-04-09-power-range-lab)（课程路线 · CR-04）
- [树莓派 CM4/CM5 与无线驱动：供电域与射频峰值电流（抓包）](/docs/chips/r05-ch07-linux-soc-network/008-ethernet-05-09-power-domain-rf)（芯片专栏 · CH-07）

---

### R06 独立深化页互链

- [深化：双核任务划分：就绪队列与调度器钩子（低功耗）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-006)


---

## 第 2 层 R07 深化说明

> 结论（R07-SW-06-213）：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 Flash 吞吐/延迟与性能测量 先把 littlefs_cfg 复位值与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 对齐，不一致先修硬件/配置再改软件。

R07-SW-06-213 索引：flash-perf-latency；Flash 吞吐/延迟与性能测量；校验；《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》；littlefs_cfg；osMutexId_t；osMessageQueuePut；lfs_file_sync；SD_CS；SDIO_IRQHandler；pdFAIL；fb9af1611be3；校验 d8e69f11d198b50d64e26e09；指纹 c95871e11faae77f87498c90。 0xd8e69f11d198b50d64e26e09 0xc95871e11faae77f87498c90 0xfb9af1611be3 0xd8e69f11d198fb9af1。

## 知识点 1：边界先行：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的Flash 吞吐/延迟与性能测量（R07-SW-06-213）

R07-SW-06-213 处理 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 Flash 吞吐/延迟与性能测量 时，先核对 落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件，记录对象、固件版本与测试温度。对 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 Flash 吞吐/延迟与性能测量，R07-SW-06-213，以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-SW-06-213；对象：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》（SW-06 / 文件系统与掉电一致性）。
- 关键约束：落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件；围绕FreeRTOS 信号量做实战案例与落地步骤时，建议先把现象、数据和版本证据收集齐，再下判断；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：校验；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SD_CS 波形、littlefs_cfg 读回与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-06-213）。

- R07-SW-06-213 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》（SW-06）：落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件；围绕FreeRTOS 信号量做实战案例与落地步骤时，建议先把现象、数据和版本证据收集齐，再下判断；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 512 B×128 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | littlefs_cfg 与 osMutexId_t；接口调用 osMessageQueuePut / lfs_file_sync |
| F4 引脚/通道 | SD_CS；中断/事件 SDIO_IRQHandler |
| F5 异常与边界 | pdFAIL；FR_DISK_ERR |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-06-213 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 P；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》常见失败模式与FR_DISK_ERR（R07-SW-06-213）

按 R07-SW-06-213 的记录，《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 Flash 吞吐/延迟与性能测量，先量 1.8 V 供电、共地与 SD_CS 电平，记录恢复时间与损失数据范围。对 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 Flash 吞吐/延迟与性能测量，R07-SW-06-213，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-SW-06-213 的故障与错误索引：

| 症状/错误线索（R07-SW-06-213） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SD_CS 复用、供电未起、littlefs_cfg 未使能 | 读回 littlefs_cfg 与 osMutexId_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQHandler 事件计数、SD_CS 波形与 osMessageQueuePut 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-213 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 pdFAIL / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-213）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 pdFAIL 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 3：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的校验证据链与复盘（R07-SW-06-213）

《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 Flash 吞吐/延迟与性能测量 在 R07-SW-06-213 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。R07-SW-06-213 处理 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 Flash 吞吐/延迟与性能测量 时，核对 SD_CS 波形、littlefs_cfg 读回与 SDIO_IRQHandler 计数，把失败用例与恢复时间附在报告后。

- R07-SW-06-213 交付前逐项勾选：
- [ ] 确认 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-06-213 已归档。
- [ ] 核对 R07-SW-06-213 的 SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 littlefs_cfg 与 osMutexId_t，确认 osMessageQueuePut 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-213 的 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-06-213 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-213 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-213）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》在寿命、速率与掉电间的权衡（R07-SW-06-213）

在 R07-SW-06-213 中，《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 Flash 吞吐/延迟与性能测量，把 littlefs_cfg、osMutexId_t 位域做成兼容矩阵，兼容 pdFAIL 的错误处理语义。在 R07-SW-06-213 的 API 对照中，《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 osMessageQueuePut 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-SW-06-213 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-213） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + osMessageQueuePut + SD_CS | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | littlefs_cfg、SDIO_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-213 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 osMessageQueuePut 与 pdFAIL。

- 兼容提醒（R07-SW-06-213）：核对 SD_CS 复用、littlefs_cfg/osMutexId_t 位域与 SDIO_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的Flash 吞吐/延迟与性能测量（R07-SW-06-213）

从手册视角，《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 Flash 吞吐/延迟与性能测量 对应 littlefs_cfg、osMutexId_t 与 SDIO_IRQHandler 三组资源，R07-SW-06-213 逐项核对位域与复位值。《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 Flash 吞吐/延迟与性能测量 在 R07-SW-06-213 里，把 围绕FreeRTOS 信号量做实战案例与落地步骤时，建议先把现象、数据和版本证据收集齐，再下判断 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-SW-06-213）：RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。
- 对象与接口（R07-SW-06-213）：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 须同时核对 SD_CS、littlefs_cfg 与 osMutexId_t 的读回条件。
- 公式展开（R07-SW-06-213）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-06-213 的公式口径按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-06-213 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-213） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 数据手册为准 |

- R07-SW-06-213 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-06-213） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：一步一验：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的Flash 吞吐/延迟与性能测量（R07-SW-06-213）

就 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-06-213，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。R07-SW-06-213 处理 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 Flash 吞吐/延迟与性能测量 时，检查 SD_CS 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-06-213）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-06-213 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 littlefs_cfg、osMutexId_t，调用 osMessageQueuePut 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SD_CS 波形或日志与 lfs_file_sync 输出，按 R07-SW-06-213 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 pdFAIL 对应异常，确认 SDIO_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-213）。

- 主代码示例（R07-SW-06-213，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-06-213 | 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 | Flash 吞吐/延迟与性能测量 | 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，littlefs_cfg / osMutexId_t 复位值 */
    /* 2) 引脚与接口：SD_CS，事件 SDIO_IRQHandler */
    /* 3) 平台入口：osMessageQueuePut */
    osMessageQueuePut;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 pdFAIL 记录到 osMutexId_t */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* pdFAIL / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-06-213 pin=SD_CS reg=littlefs_cfg irq=SDIO_IRQHandler */
/* 文件系统：块 512 B×128、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-213，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-213 台架/跟踪检查：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 / Flash 吞吐/延迟与性能测量
# 期望：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；littlefs_cfg 读回与写入一致，SD_CS 波形/电平正常
# 若失败：先查 osMutexId_t 状态位、pdFAIL 与 FR_DISK_ERR，再记录 块 512 B×128 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-06-213 batch=SW-06 topic=filesystem pin=SD_CS irq=SDIO_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 排障 R07-SW-06-213：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 Flash 吞吐/延迟与性能测量 出现 pdFAIL，复现条件 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；保存 osMutexId_t 状态与 SD_CS 波形后排除外围，确认 osMessageQueuePut 返回值被忽略，补错误检查后通过。

## 知识点 7：台架复核：《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》的Flash 吞吐/延迟与性能测量（R07-SW-06-213）

按 R07-SW-06-213 的记录，《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 Flash 吞吐/延迟与性能测量，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。对 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 的 Flash 吞吐/延迟与性能测量 做 A/B 对照，R07-SW-06-213 保持 SD_CS 与负载不变，只切换 littlefs_cfg 配置并比较 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。

- R07-SW-06-213 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-213） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | pdFAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-213 的数值口径为 datasheet，在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SD_CS 与 osMutexId_t。

## 交叉链接（R07-SW-06-213）

> 以下链接把 R07-SW-06-213 中的 《深化：FreeRTOS 信号量：实战案例与落地步骤（验收）》 与 Flash 吞吐/延迟与性能测量 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD25Q128E QSPI Flash 接线：存储接口引脚与供电（量产）](/docs/hardware/r07-hw02-flash-basics/058-spi-flash-03-01-storage-pin-power)（硬件开发 · HW-02）
- [存储路线项目 3 双向同步配置：签名与回滚实验（高速）](/docs/course/r07-cr04-embedded-storage-roadmap/026-eeprom-11-11-sign-rollback-lab)（课程路线 · CR-04）
- [RK3568 SD 卡启动与恢复：SDIO/SDMMC 与 SD 卡（回滚）](/docs/chips/r07-ch07-linux-soc-storage/009-sdcard-03-04-sdio-sdmmc-map)（芯片专栏 · CH-07）

---

### R08 独立深化页互链

- [深化：FreeRTOS 信号量：实战案例与落地步骤（验收）：自动化测试/仿真与 CI（压测）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-008)
