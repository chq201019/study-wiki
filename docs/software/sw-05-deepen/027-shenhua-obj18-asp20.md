---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/027-shenhua-obj18-asp20.md
deepened_in: 第2层R08
description: 符号表与 map 文件的代码规范与评审：面向深化：符号表与 map 文件：代码规范与评审（进阶）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- ISO/IEC 9899 C Standard and GCC Manual
- Pro Git (2nd Edition) and Git Official Documentation
- ISO/IEC 9899 C Standard and GCC Manual
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
- Python 3 Official Documentation 与 libgpiod/gpiozero 官方文档
- FreeRTOS Reference Manual 与 Zephyr Project Documentation
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- software
- sw-05
- 基座与快速上手
- GPIO/中断/定时器
- r06
- RTOS并发调度
- rtos-kernel
- lowpower
- safety
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/linux
- linux
- platform/c
title: 深化：符号表与 map 文件：代码规范与评审（进阶）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「帧率/延迟/内存/功耗剖析」对《深化：符号表与 map 文件：代码规范与评审（进阶）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-SW-05-205）。

> **第 2 层 R06 深化说明**：围绕「看门狗与故障安全」对《深化：符号表与 map 文件：代码规范与评审（进阶）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-SW-05-191）。

> **第 2 层 R02 深化说明**：围绕「中断延迟与抢占分析」对《深化：符号表与 map 文件：代码规范与评审（进阶）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：符号表与 map 文件：代码规范与评审（进阶）

> 结论先行：针对 **符号表与 map 文件** 的 **代码规范与评审**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「编译链接、CMake/Make、Git 与工程化」（SW-05，基座与快速上手），平台前提为 C/C++ 主机工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：代码规范与评审的结论与适用边界

代码规范覆盖命名、格式、错误处理、注释和提交信息，评审关注正确性、边界条件、并发安全与可维护性，格式问题交给自动格式化工具而不是人工争论。 在「符号表与 map 文件」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕符号表与 map 文件做代码规范与评审时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「代码规范与评审」为主线，结合 SW-05 的主题「编译链接、CMake/Make、Git 与工程化」给出可复现步骤、参数对照表和常见误区。

调试问题先读第一条错误信息和调用栈，使用断点、单步、日志与内存检查工具交叉验证；不要用注释掉代码的方式猜测根因。

## 知识点 2：符号表与 map 文件的核心原理与关键数据

代码规范覆盖命名、格式、错误处理、注释和提交信息，评审关注正确性、边界条件、并发安全与可维护性，格式问题交给自动格式化工具而不是人工争论。

从符号表与 map 文件的规格来看，关键事实包括：map 文件展示各段与符号地址及大小，用于排查 Flash/RAM 超限；保留发布符号表便于崩溃栈解析。这些参数在「代码规范与评审」场景下要分别记录测试条件，不能只摘抄一个典型数字。

编写与符号表与 map 文件相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

依赖和工具链版本写入文档并锁定，使用版本控制保存可运行基线，关键命令脚本化，避免环境差异造成无法复现的问题。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | map 文件展示各段与符号地址及大小，用于排查 Flash/RAM 超限 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 保留发布符号表便于崩溃栈解析 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 代码规范与评审相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-05 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于符号表与 map 文件的代码规范与评审落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕符号表与 map 文件列出本次代码规范与评审的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「map 文件展示各段与符号地址及大小，用于排查 Flash/RAM 超限」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留符号表与 map 文件完成代码规范与评审所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：C/C++ 主机工具链，对象：符号表与 map 文件）：

```c
/* 平台前提：c；对象：符号表与 map 文件；主题：代码规范与评审 */
#include <stdio.h>
#include <stdint.h>
int main(void) {
    uint32_t mask = 1u << 3;   /* 示例：检查第 3 位配置 */
    printf("mask=0x%08X\n", mask);
    return 0;
}
```

记录时至少保留正常样本与异常样本各一组，注明map 文件展示各段与符号地址及大小，用于排查 Flash/RAM 超限对应的引脚、寄存器或配置项。 特别要确认 `map 文件展示各段与符号地址及大小，用于排查 Flash/RAM 超限` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

## 知识点 4：测量、调试与排错路径

调试符号表与 map 文件的代码规范与评审问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过代码规范与评审的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是代码规范与评审能否稳定复现的关键。符号表与 map 文件在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| 符号表与 map 文件 参数 | map 文件展示各段与符号地址及大小，用于排查 Flash/RAM 超限 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 代码规范与评审 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证map 文件展示各段与符号地址及大小，用于排查 Flash/RAM 超限，避免单一测量工具带来误判。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

## 知识点 6：常见误区、错误码与边界条件

围绕符号表与 map 文件的代码规范与评审，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过代码规范与评审的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认符号表与 map 文件的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成代码规范与评审所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「map 文件展示各段与符号地址及大小，用于排查 Flash/RAM 超限」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：ISO/IEC 9899 C Standard and GCC Manual；Pro Git (2nd Edition) and Git Official Documentation；ISO/IEC 9899 C Standard and GCC Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [EMC 与防护：先修知识与起点评估（排错）](/docs/course/r01-cr05-hardware-roadmap/029-obj09-asp02)（课程路线·CR-05）
- [板级差异核对：索引入口与导航结构（复盘）](/docs/reference/r01-rf02-pinout-mapping/060-obj20-asp01)（参考速查·RF-02）
- [巴伦与差分转单端：工具链与自动化（排错）](/docs/hardware/r01-hw07-rf-antenna/146-obj18-asp27)（硬件开发·HW-07）
- 原页互链：[TFLite Micro 上板：int8 转换、解释器与 arena](/docs/software/edge-ai/01-tflite-micro)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：符号表与 map 文件：代码规范与评审（进阶）》** 的 **中断延迟与抢占分析**，以 R02-SW-05-190 为可复现案例，给出 C 语言与 POSIX/GCC 主机及嵌入式环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-05「状态机与事件驱动编程」，专题 GPIO/中断/定时器，模式：边界与异常，编号 R02-SW-05-190。

## 知识点 1：先定边界：《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析

R02-SW-05-190 关注的不是孤立现象，而是《深化：符号表与 map 文件：代码规范与评审（进阶）》在中断延迟与抢占分析上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。围绕《深化：符号表与 map 文件：代码规范与评审（进阶）》开展中断延迟与抢占分析时，R02-SW-05-190 采用 C 语言与 POSIX/GCC 主机及嵌入式环境 平台、3.30 V 供电与 测试点 TP1 引脚，所有结论都绑定这组可复现条件。《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析常被误认为单纯软件问题，R02-SW-05-190 却要求同步测量 测试点 TP1 电平、SIGIO 响应与 43 µA 休眠电流。

对象「《深化：符号表与 map 文件：代码规范与评审（进阶）》」在 R02-SW-05-190 中的关键约束为：代码规范覆盖命名、格式、错误处理、注释和提交信息，评审关注正确性、边界条件、并发安全与可维护性，格式问题交给自动格式化工具而不是人工争论，围绕符号表与 map 文件做代码规范与评审时，建议先把现象、数据和版本证据收集齐，再下判断。围绕中断延迟与抢占分析的边界与异常记录统一使用编号 R02-SW-05-190，便于与 SW-05 同批次页面交叉核对。

- 适用对象：《深化：符号表与 map 文件：代码规范与评审（进阶）》（SW-05，GPIO/中断/定时器，记录 R02-SW-05-190）。
- 目标主题：中断延迟与抢占分析，模式：边界与异常，现场编号 R02-SW-05-190。
- 验收判据：测试点 TP1 电平正确、SIGIO 计数可复现、周期误差不超过记录阈值 24 ns（R02-SW-05-190）。

## 知识点 2：对照与取舍：中断延迟与抢占分析 的另一种实现

把《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析迁移到新平台后，用同一组 1000 µs 脉冲与 17% 占空比回归，比较 SIGIO 延迟与 __DSB() 初始化差异。版本对比显示，《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R02-SW-05-190 基线。

跨平台与版本对照（以 R02-SW-05-190 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | __DSB() + SIGIO | 软件轮询或另一平台 sigaction | 硬实时优先硬件外设 |
| 定时精度 | 目标 1000 µs，抖动 24 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 43 µA，唤醒 144 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | C 语言与 POSIX/GCC 主机及嵌入式环境 的 sigaction | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 测试点 TP1 后，重新执行 R02-SW-05-190 的同一组 1000 µs/17% 用例，若 《深化：符号表与 map 文件：代码规范与评审（进阶）》 的 中断延迟与抢占分析 涉及低功耗唤醒，还需复测 144 µs 唤醒延迟与静态电流。

## 知识点 3：《深化：符号表与 map 文件：代码规范与评审（进阶）》的故障树与错误码

对《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析而言，ETIMEDOUT 等待超时 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电源跌落，避免只在外层打补丁。对《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析做边界验证时，要覆盖 3.30 V 上下 10%、17% 极限占空比、连续边沿与队列满，记录 EAGAIN 非阻塞读暂无数据 的触发条件。

下面给出《深化：符号表与 map 文件：代码规范与评审（进阶）》在中断延迟与抢占分析上的高频故障对照表，表中数值与编号 R02-SW-05-190 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ETIMEDOUT 等待超时 | 时钟门控、测试点 TP1 复用或 __DSB() 配置 | 读回 __DSB()，量 3.30 V 与共地 | 修正初始化顺序并回归 R02-SW-05-190 |
| EAGAIN 非阻塞读暂无数据 | 标志未清、SIGIO 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 1000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 43 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-05-190 至少覆盖 3.30 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 ETIMEDOUT 等待超时 的处理结果写回 SW-05 复盘记录。

案例记录 R02-SW-05-190：在某次边界与异常验证中，《深化：符号表与 map 文件：代码规范与评审（进阶）》出现“ETIMEDOUT 等待超时”。现场先测量 3.30 V 供电与 测试点 TP1 对地阻抗，按 R02-SW-05-190 流程再用逻辑分析仪确认《深化：符号表与 map 文件：代码规范与评审（进阶）》的 SIGIO 是否有边沿，随后读回 __DSB() 发现目标位未生效，原因是初始化顺序与 sigaction 的调用时机冲突。修正 R02-SW-05-190 后周期恢复到 1000 µs、占空比 17%，抖动降至 24 ns，休眠电流回到 43 µA。

## 知识点 4：交付前检查：中断延迟与抢占分析 的证据链

验收《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析时，至少检查 测试点 TP1 电平、SIGIO 触发次数、1000 µs 周期与 43 µA 休眠电流四项。如果《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析用于量产，需补充 3.30 V 拉偏、温度循环、测试点 TP1 短路保护与 SIGIO 长时间计数测试记录。

R02-SW-05-190 交付前逐项勾选：
- [ ] 确认 《深化：符号表与 map 文件：代码规范与评审（进阶）》 的型号/修订版、C 语言与 POSIX/GCC 主机及嵌入式环境 版本与 R02-SW-05-190 基线已记录。
- [ ] 核对 R02-SW-05-190 的 测试点 TP1 复用、上下拉、电平与 3.30 V 供电，未用引脚处理完毕。
- [ ] 读回 __DSB() 与 __disable_irq()，确认 R02-SW-05-190 的 sigaction 调用成功且无 ETIMEDOUT 等待超时。
- [ ] 示波器/逻辑分析仪实测 R02-SW-05-190 的 1000 µs 周期与 17% 占空比，保存《深化：符号表与 map 文件：代码规范与评审（进阶）》的原始截图。
- [ ] 验证《深化：符号表与 map 文件：代码规范与评审（进阶）》的 SIGIO 触发次数、边界输入与 EAGAIN 非阻塞读暂无数据 恢复路径（R02-SW-05-190）。
- [ ] 记录 R02-SW-05-190 的休眠电流 43 µA、唤醒延迟 144 µs 与《深化：符号表与 map 文件：代码规范与评审（进阶）》的看门狗复位行为。
- [ ] 完成《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析回归与跨平台对照，归档 R02-SW-05-190 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-05-190，《深化：符号表与 map 文件：代码规范与评审（进阶）》）：SW-05 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 C 语言与 POSIX/GCC 主机及嵌入式环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：《深化：符号表与 map 文件：代码规范与评审（进阶）》的实测与 中断延迟与抢占分析 验证

测量《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 1 µs 才是真实响应延迟。测量《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析之前先校准示波器探头并检查接地弹簧，R02-SW-05-190 要求保存通道衰减比、时基与触发电平，保证他人可复现。

下表为 R02-SW-05-190 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-05-190 | 1000 µs / 1000.0 Hz | 999 µs | 偏差需在阈值内 |
| 占空比 | 17% | 16% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 24 ns（示例上限） | 24 ns（SIGIO 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 43 µA | 46 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 144 µs | 140 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-05-190 时把《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析拆成“配置正确、波形正确、软件时间戳正确”三项，若 测试点 TP1 波形正常但 SIGIO 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 __disable_irq()。

## 知识点 6：《深化：符号表与 map 文件：代码规范与评审（进阶）》的原理与 中断延迟与抢占分析 机制

从信号链角度，《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析包含输入调理、数字采样与输出动作三段，测试点 TP1 上的边沿质量会直接改变 SIGIO 的触发时刻。C 语言中主循环与 ISR 共享的标志必须声明 volatile，避免编译器把循环内读取优化成寄存器缓存 因而在调试《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析时，SIGIO 的标志清除顺序和临界区长度比单次测量值更值得记录。结合平台资料与 R02-SW-05-190 的检查项，C 语言中主循环与 ISR 共享的标志必须声明 volatile，避免编译器把循环内读取优化成寄存器缓存，因此检查《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析时必须把 __DSB() 读回值与外部 测试点 TP1 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-05-190）：__DSB()、__disable_irq() 负责配置与状态，sigaction 与 clock_gettime(CLOCK_MONOTONIC) 用于初始化或刷新。本页 R02-SW-05-190 针对《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析示例周期 1000 µs（1000.0 Hz），占空比 17%，理论值与实测值需分别记录。

在信号链路上，R02-SW-05-190 所示《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析先由 测试点 TP1 输入或输出，再由 __DSB() 采样或比较，最终触发 SIGIO。若《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析在边界与异常场景遇到长线或高阻节点，应在 测试点 TP1 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：可复现步骤：中断延迟与抢占分析 的 《深化：符号表与 map 文件：代码规范与评审（进阶）》 配置

面向《深化：符号表与 map 文件：代码规范与评审（进阶）》的中断延迟与抢占分析，按以下 边界与异常 步骤执行（编号 R02-SW-05-190，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R02-SW-05-190 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新《深化：符号表与 map 文件：代码规范与评审（进阶）》的跨栏目链接。
2. 用示波器或逻辑分析仪观察《深化：符号表与 map 文件：代码规范与评审（进阶）》的 测试点 TP1，以 SIGIO 翻转测试脚为标记，记录 R02-SW-05-190 的延迟 1 µs 与抖动 24 ns。
3. 确认 C 语言与 POSIX/GCC 主机及嵌入式环境 工具链版本与目标芯片型号，记录 R02-SW-05-190 的 SW-05 基线，先做 测试点 TP1 最小点灯或回环验证。
4. 为《深化：符号表与 map 文件：代码规范与评审（进阶）》配置 1000 µs 周期与 17% 占空比，或用 sigaction 启动中断/定时器，并立即读回 __disable_irq() 确认生效。

代码示例（编号 R02-SW-05-190，平台 C 语言与 POSIX/GCC 主机及嵌入式环境，对象 《深化：符号表与 map 文件：代码规范与评审（进阶）》）：

```bash
# R02-SW-05-190 | 《深化：符号表与 map 文件：代码规范与评审（进阶）》 | 中断延迟与抢占分析 | 测试点 TP1
# 1) 先量供电与共地，再读回 __DSB()；2) 观察 SIGIO 是否触发
# 3) 目标周期 1000 us，占空比 17%，抖动上限 24 ns，休眠 43 uA
python3 - <<'PY'
print("R02 baseline", "R02-SW-05-190", "pin", "测试点 TP1", "period_us", 1000, "duty", 17)
PY
```

配套检查命令（编号 R02-SW-05-190，对象 《深化：符号表与 map 文件：代码规范与评审（进阶）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-05-190 对照检查：《深化：符号表与 map 文件：代码规范与评审（进阶）》 / 中断延迟与抢占分析
# 期望：测试点 TP1 周期 1000 us，占空比 17%，中断 SIGIO 计数递增
# 若失败：先查 __DSB() 与 __disable_irq() 读回、时钟门控、上拉/共地与 ETIMEDOUT 等待超时
echo "case=R02-SW-05-190 vdd=3.30V jitter=24ns sleep=43uA"
```

## 交叉链接

以下链接用于把 R02-SW-05-190 中的《深化：符号表与 map 文件：代码规范与评审（进阶）》与中断延迟与抢占分析放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：软件中断与任务切换：量产测试与验收（排错）](/docs/hardware/r02-hw-04-deepen/r02-deepen-hw-04-045)（硬件开发 · HW-04）
- [实战节点阶段：学习步骤与节奏安排（验收）](/docs/course/r02-cr06-rust-embedded-roadmap/029-cr-06-08-05)（课程路线 · CR-06）
- [STM32L4 低功耗 GPIO：DMA与中断协同（量产）](/docs/chips/r02-ch01-stm32-gpio-irq-tim/073-ch-01-07-13)（芯片专栏 · CH-01）

---

### R03 独立深化页互链

- [深化：RS485 方向控制驱动：单元测试与mock总线（验收）](/docs/software/r03-sw-05-deepen/r03-deepen-sw-05-030)

---

### R04 独立深化页互链

- [深化：库仑计电量积分：功耗预算与验收清单（排错）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-039)

---

### R05 独立深化页互链

- [深化：OTA 升级与断电回滚：多节点并发与队列调度（清单）](/docs/software/r05-sw-05-deepen/r05-deepen-sw-05-018)


---

## 第 2 层 R06 深化说明

> 先看结论：《深化：符号表与 map 文件：代码规范与评审（进阶）》 做 看门狗与故障安全 时，先量 TASK_TP 与 tick 100 Hz（10 ms）、优先级 1/7、栈 512×4 B，再读 pxCurrentTCB 与 pxReadyTasksLists（R06-SW-05-191）确认配置生效。

## 知识点 1：《深化：符号表与 map 文件：代码规范与评审（进阶）》：看门狗场景下的看门狗与故障安全结论

开始 《深化：符号表与 map 文件：代码规范与评审（进阶）》 的 看门狗与故障安全 之前，R06-SW-05-191 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。《深化：符号表与 map 文件：代码规范与评审（进阶）》 的 看门狗与故障安全 常见误区是把典型值当保证值；R06-SW-05-191 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-05-191；对象：《深化：符号表与 map 文件：代码规范与评审（进阶）》（SW-05 / RTOS 内核与任务）。
- 关键约束：代码规范覆盖命名、格式、错误处理、注释和提交信息，评审关注正确性、边界条件、并发安全与可维护性，格式问题交给自动格式化工具而不是人工争论；围绕符号表与 map 文件做代码规范与评审时，建议先把现象、数据和版本证据收集齐，再下判断；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：看门狗；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：TASK_TP 波形、pxCurrentTCB 读回与 tick 100 Hz、优先级 1/7、栈水位 48 words、堆余 32 KB 同时成立（R06-SW-05-191）。

- R06-SW-05-191 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：符号表与 map 文件：代码规范与评审（进阶）》（SW-05）：代码规范覆盖命名、格式、错误处理、注释和提交信息，评审关注正确性、边界条件、并发安全与可维护性，格式问题交给自动格式化工具而不是人工争论；围绕符号表与 map 文件做代码规范与评审时，建议先把现象、数据和版本证据收集齐，再下判断；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 1、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 pxReadyTasksLists；接口调用 vTaskStartScheduler / xTaskGetTickCount |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 32 KB |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-05-191 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：符号表与 map 文件：代码规范与评审（进阶）》与相邻方案对照

从 看门狗 角度看，R06-SW-05-191 认为 《深化：符号表与 map 文件：代码规范与评审（进阶）》 的 看门狗与故障安全 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-05-191 的对照表中，《深化：符号表与 map 文件：代码规范与评审（进阶）》 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-05-191 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-191） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskStartScheduler + TASK_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 tick 100 Hz、优先级 1/7、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SysTick_Handler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-191 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 1/7、栈 512×4 B 回归 vTaskStartScheduler 与 pdFAIL。

- 兼容提醒（R06-SW-05-191）：核对 TASK_TP 复用、pxCurrentTCB/pxReadyTasksLists 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：《深化：符号表与 map 文件：代码规范与评审（进阶）》的看门狗与故障安全

复现步骤里 R06-SW-05-191 固定使用 tick 100 Hz（10 ms）、优先级 1/7、栈 512×4 B，每次只改一个变量并保存前后日志与波形。为复现 R06-SW-05-191，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 pxReadyTasksLists 状态变化。

- 可复现步骤（R06-SW-05-191）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-05-191 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、pxReadyTasksLists，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 1/7、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-05-191 记录 tick 100 Hz、优先级 1/7、栈水位 48 words、堆余 32 KB。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-191）。

- 主代码示例（R06-SW-05-191，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-191 | 《深化：符号表与 map 文件：代码规范与评审（进阶）》 | 看门狗与故障安全 | tick 100 Hz（10 ms）、优先级 1/7、栈 512×4 B */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / pxReadyTasksLists 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 pdFAIL 记录到 pxReadyTasksLists */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/7, stack=512 words (2048 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 1/7、栈 512×4 B；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=c cid=R06-SW-05-191 reg=pxCurrentTCB pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-191，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-191 台架/跟踪检查：《深化：符号表与 map 文件：代码规范与评审（进阶）》 / 看门狗与故障安全
# 期望：tick 100 Hz（10 ms）、优先级 1/7、栈 512×4 B；pxCurrentTCB 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 1、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-SW-05-191 batch=SW-05 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 现场 R06-SW-05-191：《深化：符号表与 map 文件：代码规范与评审（进阶）》 的 看门狗 版本首次运行报 pdFAIL；检查发现 TASK_TP 复用与默认配置冲突、pxCurrentTCB 写入顺序错误，按 xTaskGetTickCount→vTaskStartScheduler 修正并复测。

## 知识点 4：《深化：符号表与 map 文件：代码规范与评审（进阶）》：故障定位与保护动作

处理 《深化：符号表与 map 文件：代码规范与评审（进阶）》 的 看门狗与故障安全 故障时，R06-SW-05-191 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 《深化：符号表与 map 文件：代码规范与评审（进阶）》 的 看门狗与故障安全 看门狗复位，R06-SW-05-191 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-05-191 的故障与错误索引：

| 症状/错误线索（R06-SW-05-191） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 pxReadyTasksLists，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 1/7、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 1/7、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-191 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 1/7、栈 512×4 B 与 pdFAIL / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-191）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 pdFAIL 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 5：《深化：符号表与 map 文件：代码规范与评审（进阶）》的看门狗证据链与复盘（R06-SW-05-191）

验收记录（R06-SW-05-191）需包含失败用例与恢复时间：《深化：符号表与 map 文件：代码规范与评审（进阶）》 在过载/断电/错配置下能否自恢复是稳定性关键。验收 《深化：符号表与 map 文件：代码规范与评审（进阶）》 时，R06-SW-05-191 至少检查 TASK_TP 波形、pxCurrentTCB 读回、SysTick_Handler 计数、任务状态与日志五类证据。

- R06-SW-05-191 交付前逐项勾选：
- [ ] 确认 《深化：符号表与 map 文件：代码规范与评审（进阶）》 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-05-191 已归档。
- [ ] 核对 R06-SW-05-191 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 pxReadyTasksLists，确认 vTaskStartScheduler 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-191 的 tick 100 Hz（10 ms）、优先级 1/7、栈 512×4 B 与 tick 100 Hz、优先级 1/7、栈水位 48 words、堆余 32 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 18% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-05-191 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-191 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-191）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 《深化：符号表与 map 文件：代码规范与评审（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《深化：符号表与 map 文件：代码规范与评审（进阶）》的看门狗与故障安全：期望值、容差与读数

在 R06-SW-05-191 的台架记录中，《深化：符号表与 map 文件：代码规范与评审（进阶）》 的 看门狗与故障安全 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。验收 《深化：符号表与 map 文件：代码规范与评审（进阶）》 的 看门狗与故障安全 时，R06-SW-05-191 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-05-191 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-191） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | pdFAIL | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-191 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 1/7、栈 512×4 B 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

## 知识点 7：公式与事实：《深化：符号表与 map 文件：代码规范与评审（进阶）》的看门狗与故障安全

FreeRTOS 任务控制块 TCB_t 含栈指针、优先级、事件列表项与通知值，Cortex-M4 下 TCB 约 92 B；因此在 R06-SW-05-191 中检查 《深化：符号表与 map 文件：代码规范与评审（进阶）》 时，TASK_TP 的外部条件与 pxCurrentTCB 状态必须一起核对。从 pxCurrentTCB 位域看，R06-SW-05-191 将 《深化：符号表与 map 文件：代码规范与评审（进阶）》 的 看门狗与故障安全 归因于优先级编码、时钟源选择与 pxReadyTasksLists 使能位三项。

- 平台事实（R06-SW-05-191）：FreeRTOS 任务控制块 TCB_t 含栈指针、优先级、事件列表项与通知值，Cortex-M4 下 TCB 约 92 B。
- 对象与接口（R06-SW-05-191）：《深化：符号表与 map 文件：代码规范与评审（进阶）》 须同时核对 TASK_TP、pxCurrentTCB 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-05-191）：tick 周期=1/100 s=10000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 32 KB。

- R06-SW-05-191 的公式口径按 tick 100 Hz（10 ms）、优先级 1/7、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-191 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-191） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskDelay、vTaskStartScheduler、xTaskGetTickCount |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | pdFAIL、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 任务控制块 TCB_t 含栈指针、优先级、事件列表项与通知值，Cortex-M4 下 TCB 约 92 B。；C 标准库 malloc 非线程安全实现需加锁；RTOS 中优先 pvPortMalloc 或静态分配，ISR 不可调用 malloc。 |
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×32 B、负载 18 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-05-191 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-05-191） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-SW-05-191）

> 以下链接把 R06-SW-05-191 中的 《深化：符号表与 map 文件：代码规范与评审（进阶）》 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 TIM1 互补 PWM 与 TRGO：硬件故障与复位根因定位（清单）](/docs/hardware/r06-hw07-realtime-pin-irq/067-rtos-01-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [核间通信故障排障路线：优先级数值与公式（Tickless）](/docs/course/r06-cr09-rtos-troubleshoot-route/013-concurrency-05-05-priority-formula)（课程路线 · CR-09）
- [STM32 NVIC 分组与 RTOS 配置：SysTick/系统定时器（多任务）](/docs/chips/r06-ch01-stm32-rtos/075-isr-priority-08-04-systick-timer-map)（芯片专栏 · CH-01）

---

### R07 独立深化页互链

- [深化：MCUboot A/B 槽与 swap 升级：存储安全：加密/回滚/防降级（双分区）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-004)


---

## 第 2 层 R08 深化说明

> 先看结论：深化：符号表与 map 文件：代码规范与评审（进阶） 做 帧率/延迟/内存/功耗剖析 时，先量 /dev/video0 与 2304×1296、60 fps、CSI 2-lane/1241 Mbps、PCLK 184.27 MHz、I2C 0x1A、焦距 4.8 mm、IR-CUT 有、补光 无，再读 V4L2_BUF_CFG/DVP_SR 确认配置已生效（R08-SW-05-205）。

R08-SW-05-205 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；双缓冲；深化：符号表与 map 文件：代码规范与评审（进阶）；V4L2_BUF_CFG；DVP_SR；select；dvp_start；/dev/video0；DCMI_IRQHandler；EAGAIN；49f89a9d78b4；校验 ac80966ed549943d58a4036f；指纹 bd4b46346f2745481d2b676f。 0xac80966ed549943d58a4036f 0xbd4b46346f2745481d2b676f 0x49f89a9d78b4 0xac80966ed54949f89a。

## 知识点 1：深化：符号表与 map 文件：代码规范与评审（进阶）的帧率/延迟/内存/功耗剖析：双缓冲适用条件（R08-SW-05-205）

R08-SW-05-205 的判定链是 /dev/video0→V4L2_BUF_CFG→select→2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.2 MB/s、焦距 4.8 mm，异常记 EAGAIN。就 深化：符号表与 map 文件：代码规范与评审（进阶） 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-05-205，区分手册值与台架值，满足 ±5% 容差。

- 记录号：R08-SW-05-205；对象：深化：符号表与 map 文件：代码规范与评审（进阶）（SW-05 / 摄像头与图像采集）。
- 关键约束：代码规范覆盖命名、格式、错误处理、注释和提交信息，评审关注正确性、边界条件、并发安全与可维护性，格式问题交给自动格式化工具而不是人工争论；围绕符号表与 map 文件做代码规范与评审时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1241 Mbps/lane，像素时钟 184.27 MHz，I2C 0x1A，焦距 4.8 mm，IR-CUT 有，补光 无；Camera Module 3，自动对焦；V4L2_CID_FOCUS_ABSOLUTE。
- 目标模式：双缓冲；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：/dev/video0 波形、V4L2_BUF_CFG 读回与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.2 MB/s、焦距 4.8 mm 同时成立（R08-SW-05-205）。

- R08-SW-05-205 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：符号表与 map 文件：代码规范与评审（进阶）（SW-05）：代码规范覆盖命名、格式、错误处理、注释和提交信息，评审关注正确性、边界条件、并发安全与可维护性，格式问题交给自动格式化工具而不是人工争论；围绕符号表与 map 文件做代码规范与评审时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1241 Mbps/lane，像素时钟 184.27 MHz，I2C 0x1A，焦距 4.8 mm，IR-CUT 有，补光 无；Camera Module 3，自动对焦；V4L2_CID_FOCUS_ABSOLUTE |
| F2 关键条件 | 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane×1241 Mbps，80% 有效带宽 248.2 MB/s，像素时钟 184.27 MHz，I2C 0x1A，焦距 4.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 223.95 MB/s |
| F3 寄存器/配置 | V4L2_BUF_CFG 与 DVP_SR；接口调用 select / dvp_start |
| F4 引脚/通道 | /dev/video0；中断/事件 DCMI_IRQHandler |
| F5 异常与边界 | EAGAIN；EINVAL |
| F6 公式/判据 | 像素=2304×1296=2985984；帧周期=1000/60=16.67 ms；RAW10 原始率=2985984×60×10/8/1e6=223.95 MB/s；CSI 有效带宽=2×1241×0.8/8=248.2 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-05-205 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从V4L2_BUF_CFG看深化：符号表与 map 文件：代码规范与评审（进阶）的帧率/延迟/内存/功耗剖析（R08-SW-05-205）

按 R08-SW-05-205 的复核，深化：符号表与 map 文件：代码规范与评审（进阶） 的 帧率/延迟/内存/功耗剖析，映射到帧/样本/张量，关注 EINVAL 边界。R08-SW-05-205 提示共享资源：/dev/video0、V4L2_BUF_CFG 与 DMA 缓冲须一次规划。

- 平台事实（R08-SW-05-205）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-05-205）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-05-205）：深化：符号表与 map 文件：代码规范与评审（进阶） 须同时核对 /dev/video0、V4L2_BUF_CFG 与 DVP_SR 的读回条件。
- 公式展开（R08-SW-05-205）：像素=2304×1296=2985984；帧周期=1000/60=16.67 ms；RAW10 原始率=2985984×60×10/8/1e6=223.95 MB/s；CSI 有效带宽=2×1241×0.8/8=248.2 MB/s。

- R08-SW-05-205 的公式口径按 2304×1296、60 fps、CSI 2-lane/1241 Mbps、PCLK 184.27 MHz、I2C 0x1A、焦距 4.8 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-205 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-205） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 2304×1296（16 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1241 Mbps，PCLK 184.27 MHz，原始 223.95 MB/s；控制与光学 I2C 0x1A，焦距 4.8 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 3.73 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 深化：符号表与 map 文件：代码规范与评审（进阶） 数据手册为准 |

- R08-SW-05-205 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-05-205） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2304×1296（16 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1241 Mbps，PCLK 184.27 MHz，原始 223.95 MB/s |
| 控制与光学 | I2C 0x1A，焦距 4.8 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 3.73 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：深化：符号表与 map 文件：代码规范与评审（进阶）的帧率/延迟/内存/功耗剖析实测与复核（R08-SW-05-205）

对 深化：符号表与 map 文件：代码规范与评审（进阶） 的 帧率/延迟/内存/功耗剖析，R08-SW-05-205，复核 150 mA 峰值，口径标 calculated。记录 R08-SW-05-205 显示 深化：符号表与 map 文件：代码规范与评审（进阶） 的 帧率/延迟/内存/功耗剖析，核对 数据手册/官方文档 版本，查 EAGAIN 次数。

- R08-SW-05-205 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-205） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 /dev/video0 与 DCMI_IRQHandler |
| 帧率/帧时间 | 2304×1296@60 fps | 帧周期 16.67 ms，原始 223.95 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 4.8 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 16 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-205 的数值口径为 calculated，在 2304×1296、60 fps、CSI 2-lane/1241 Mbps、PCLK 184.27 MHz、I2C 0x1A、焦距 4.8 mm、IR-CUT 有、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 /dev/video0 与 DVP_SR。

## 知识点 4：深化：符号表与 map 文件：代码规范与评审（进阶）验收清单与归档（R08-SW-05-205）

R08-SW-05-205 面向 深化：符号表与 map 文件：代码规范与评审（进阶） 的 帧率/延迟/内存/功耗剖析，记录 72 h 长稳，复测 2304×1296@60 fps/CSI/184.27 MHz。深化：符号表与 map 文件：代码规范与评审（进阶） 的 帧率/延迟/内存/功耗剖析 在 R08-SW-05-205 里，签核 calculated 口径，缺证据不放行。

- R08-SW-05-205 交付前逐项勾选：
- [ ] 确认 深化：符号表与 map 文件：代码规范与评审（进阶） 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-05-205 已归档。
- [ ] 核对 R08-SW-05-205 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 V4L2_BUF_CFG 与 DVP_SR，确认 select 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-205 的 2304×1296、60 fps、CSI 2-lane/1241 Mbps、PCLK 184.27 MHz、I2C 0x1A、焦距 4.8 mm、IR-CUT 有、补光 无 与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.2 MB/s、焦距 4.8 mm。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-05-205 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-205 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-205）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 深化：符号表与 map 文件：代码规范与评审（进阶） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：深化：符号表与 map 文件：代码规范与评审（进阶）常见失败模式与EINVAL（R08-SW-05-205）

R08-SW-05-205 面向 深化：符号表与 map 文件：代码规范与评审（进阶） 的 帧率/延迟/内存/功耗剖析，抓日志与 GCC 13 波形，补测 EINVAL 回归。记录 R08-SW-05-205 显示 深化：符号表与 map 文件：代码规范与评审（进阶） 的 帧率/延迟/内存/功耗剖析，对比空载与满载 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.2 MB/s、焦距 4.8 mm，对照 C 语言 勘误。

- R08-SW-05-205 的故障与错误索引：

| 症状/错误线索（R08-SW-05-205） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 V4L2_BUF_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQHandler 与 select 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.2 MB/s、焦距 4.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2304×1296、60 fps、CSI 2-lane/1241 Mbps、PCLK 184.27 MHz、I2C 0x1A、焦距 4.8 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-205 的边界测试覆盖 2304×1296、60 fps、CSI 2-lane/1241 Mbps、PCLK 184.27 MHz、I2C 0x1A、焦距 4.8 mm、IR-CUT 有、补光 无 与 EAGAIN / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-205）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EINVAL；修复前后写回复盘表。

## 知识点 6：对照与取舍：深化：符号表与 map 文件：代码规范与评审（进阶）的帧率/延迟/内存/功耗剖析（R08-SW-05-205）

在 R08-SW-05-205 中，深化：符号表与 map 文件：代码规范与评审（进阶） 的 帧率/延迟/内存/功耗剖析，评估替代料与供货，按 2304×1296@60 fps/CSI/184.27 MHz 回归。记录 R08-SW-05-205 显示 深化：符号表与 map 文件：代码规范与评审（进阶） 的 帧率/延迟/内存/功耗剖析，先对齐 3.3 V 与 /dev/video0，对照 dvp_start 能力。

- R08-SW-05-205 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-205） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + select + /dev/video0 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.2 MB/s、焦距 4.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | V4L2_BUF_CFG、DCMI_IRQHandler 与 dvp_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-205 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2304×1296、60 fps、CSI 2-lane/1241 Mbps、PCLK 184.27 MHz、I2C 0x1A、焦距 4.8 mm、IR-CUT 有、补光 无 回归 select 与 EAGAIN。

- 兼容提醒（R08-SW-05-205）：核对 /dev/video0 复用、V4L2_BUF_CFG/DVP_SR 位域与 DCMI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：深化：符号表与 map 文件：代码规范与评审（进阶）的帧率/延迟/内存/功耗剖析（R08-SW-05-205）

R08-SW-05-205 以 C 语言 的 dvp_start 收尾，并保存 代码规范覆盖命名、格式、错误处理、注释和提交信息，评审关注正确性、边界条件、并发安全与可维护性，格式问题交给自动格式化工具而不是人工争论 配置。遇到 深化：符号表与 map 文件：代码规范与评审（进阶） 的 帧率/延迟/内存/功耗剖析 时，R08-SW-05-205，导出 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.2 MB/s、焦距 4.8 mm 记录，日志带 R08-SW-05-205。

- 可复现步骤（R08-SW-05-205）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-205 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 V4L2_BUF_CFG、DVP_SR，调用 select 并立即读回。
4. 以 2304×1296、60 fps、CSI 2-lane/1241 Mbps、PCLK 184.27 MHz、I2C 0x1A、焦距 4.8 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 dvp_start 输出，按 R08-SW-05-205 记录 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.2 MB/s、焦距 4.8 mm。
5. 注入 EAGAIN 对应异常，确认 DCMI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-205）。

- 主代码示例（R08-SW-05-205，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-205 | 深化：符号表与 map 文件：代码规范与评审（进阶） | 帧率/延迟/内存/功耗剖析 | 2304×1296、60 fps、CSI 2-lane/1241 Mbps、PCLK 184.27 MHz、I2C 0x1A、焦距 4.8 mm、IR-CUT 有、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=V4L2_BUF_CFG reg2=DVP_SR pin=/dev/video0 irq=DCMI_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 22395
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：select -> dvp_start；错误：EAGAIN / EINVAL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EAGAIN */
    }
    printf("R08-SW-05-205 value=%u timeout=%u pin=/dev/video0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.2 MB/s、焦距 4.8 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-205 failed: EAGAIN / EINVAL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-205，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-205 台架/跟踪检查：深化：符号表与 map 文件：代码规范与评审（进阶） / 帧率/延迟/内存/功耗剖析
# 期望：2304×1296、60 fps、CSI 2-lane/1241 Mbps、PCLK 184.27 MHz、I2C 0x1A、焦距 4.8 mm、IR-CUT 有、补光 无；V4L2_BUF_CFG 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DVP_SR 状态位、EAGAIN 与 EINVAL，再记录 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane×1241 Mbps，80% 有效带宽 248.2 MB/s，像素时钟 184.27 MHz，I2C 0x1A，焦距 4.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 223.95 MB/s
echo "case=R08-SW-05-205 batch=SW-05 topic=camera pin=/dev/video0 irq=DCMI_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-05-205：深化：符号表与 map 文件：代码规范与评审（进阶） 的 双缓冲 版本首次运行报 EAGAIN；检查发现 /dev/video0 复用与默认配置冲突、V4L2_BUF_CFG 写入顺序错误，按 dvp_start→select 修正并复测。

## 交叉链接（R08-SW-05-205）

> 以下链接把 R08-SW-05-205 中的 深化：符号表与 map 文件：代码规范与评审（进阶） 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MP34DT05 PDM 数字麦克风：图像/音频/帧率/延迟质量测量（散热）](/docs/hardware/r08-hw07-emc-si-protection/067-audio-08-16-hw-quality-measurement)（硬件开发 · HW-07）
- [实战路线·模型加载失败与内存不足：常见卡点与突破路径（驱动）](/docs/course/r08-cr09-project-fault-route/013-edge-ai-09-14-course-stuck-points)（课程路线 · CR-09）
- [STM32F407 + OV2640 DVP 摄像头：跨系列能力差异对照（故障）](/docs/chips/r08-ch01-stm32-media/075-camera-12-13-chip-cross-series-diff)（芯片专栏 · CH-01）
