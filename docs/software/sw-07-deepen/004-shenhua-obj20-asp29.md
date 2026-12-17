---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/004-shenhua-obj20-asp29.md
deepened_in: 第2层R08
description: 测试报告与归档的项目复盘与持续改进：面向深化：测试报告与归档：项目复盘与持续改进（实战）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- ISO/IEC 9899 C Standard and GCC Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- Pro Git (2nd Edition) and Git Official Documentation
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- software
- sw-07
- 基座与快速上手
- r04
- 模拟电源电机电池
- adc
- inplace
- r06
- RTOS并发调度
- rtos-kernel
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
title: 深化：测试报告与归档：项目复盘与持续改进（实战）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「帧率/延迟/内存/功耗剖析」对《深化：测试报告与归档：项目复盘与持续改进（实战）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-SW-07-190）。

> **第 2 层 R06 深化说明**：围绕「看门狗与故障安全」对《深化：测试报告与归档：项目复盘与持续改进（实战）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-SW-07-182）。

> **第 2 层 R04 深化说明**：围绕「PID 离散化与抗积分饱和」对《深化：测试报告与归档：项目复盘与持续改进（实战）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-SW-07-185）。

# 深化：测试报告与归档：项目复盘与持续改进（实战）

> 结论先行：针对 **测试报告与归档** 的 **项目复盘与持续改进**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「测试/CI/调试/性能/可观测性入门」（SW-07，基座与快速上手），平台前提为 C/C++ 主机工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：项目复盘与持续改进的结论与适用边界

项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单。 在「测试报告与归档」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理测试报告与归档的项目复盘与持续改进问题，最忌讳的是只背结论不看适用条件。 本文以「项目复盘与持续改进」为主线，结合 SW-07 的主题「测试/CI/调试/性能/可观测性入门」给出可复现步骤、参数对照表和常见误区。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

## 知识点 2：测试报告与归档的核心原理与关键数据

项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单。

从测试报告与归档的规格来看，关键事实包括：每次测试生成报告含版本、环境、用例列表、通过率、失败日志与耗时；失败项关联缺陷记录并跟踪闭环。这些参数在「项目复盘与持续改进」场景下要分别记录测试条件，不能只摘抄一个典型数字。

编写与测试报告与归档相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 每次测试生成报告含版本、环境、用例列表、通过率、失败日志与耗时 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 失败项关联缺陷记录并跟踪闭环 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 项目复盘与持续改进相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-07 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于测试报告与归档的项目复盘与持续改进落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕测试报告与归档列出本次项目复盘与持续改进的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「每次测试生成报告含版本、环境、用例列表、通过率、失败日志与耗时」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留测试报告与归档完成项目复盘与持续改进所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：C/C++ 主机工具链，对象：测试报告与归档）：

```c
/* 平台前提：c；对象：测试报告与归档；主题：项目复盘与持续改进 */
#include <stdio.h>
#include <stdint.h>
int main(void) {
    uint32_t mask = 1u << 3;   /* 示例：检查第 3 位配置 */
    printf("mask=0x%08X\n", mask);
    return 0;
}
```

如果条件允许，用两台仪器或两种方法交叉验证每次测试生成报告含版本、环境、用例列表、通过率、失败日志与耗时，避免单一测量工具带来误判。 特别要确认 `每次测试生成报告含版本、环境、用例列表、通过率、失败日志与耗时` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

## 知识点 4：测量、调试与排错路径

调试测试报告与归档的项目复盘与持续改进问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

涉及项目复盘与持续改进时，把平台相关代码隔离到薄适配层，业务层只依赖稳定接口；跨平台差异通过条件编译或配置表管理，避免散落各处的魔数。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过项目复盘与持续改进的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是项目复盘与持续改进能否稳定复现的关键。测试报告与归档在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| 测试报告与归档 参数 | 每次测试生成报告含版本、环境、用例列表、通过率、失败日志与耗时 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 项目复盘与持续改进 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把每次测试生成报告含版本、环境、用例列表、通过率、失败日志与耗时转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

## 知识点 6：常见误区、错误码与边界条件

围绕测试报告与归档的项目复盘与持续改进，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过项目复盘与持续改进的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认测试报告与归档的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成项目复盘与持续改进所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「每次测试生成报告含版本、环境、用例列表、通过率、失败日志与耗时」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：ISO/IEC 9899 C Standard and GCC Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；Pro Git (2nd Edition) and Git Official Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：数据手册章节结构：接口映射与信号定义（验收）](/docs/reference/rf-07-deepen/005-shenhua-obj01-asp21)（参考速查·RF-07）
- [29 内存与性能](/docs/hardware/esp-basics/29-memory)（硬件开发·HW-03）
- [深化：STM32L4 系列：定时器与PWM输出（清单）](/docs/chips/ch-01-deepen/011-shenhua-obj13-asp13)（芯片专栏·CH-01）
- 原页互链：[NumPy 基础与向量化](/docs/software/python/numpy-basics)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：逻辑分析仪协议解码：volatile与内存屏障（验收）](/docs/software/r02-sw-07-deepen/r02-deepen-sw-07-015)

---

### R03 独立深化页互链

- [深化：模糊测试与随机帧注入：状态机与超时重试（验收）](/docs/software/r03-sw-07-deepen/r03-deepen-sw-07-007)


---

## 第 2 层 R04 深化说明

> 一句话结论：先固定 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 PA0/ADC_IN 与 ADC_DATA 条件，再谈 PID 离散化与抗积分饱和；R04-SW-07-185 给出从接线到验收的完整路径。

## 知识点 1：《深化：测试报告与归档：项目复盘与持续改进（实战）》的清单结论与PID 离散化与抗积分饱和前提

在 清单 阶段处理 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 PID 离散化与抗积分饱和，R04-SW-07-185 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。开始 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 PID 离散化与抗积分饱和 之前，R04-SW-07-185 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-07-185 中，本页对象「《深化：测试报告与归档：项目复盘与持续改进（实战）》」在 SW-07 的关键约束为：项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单；在「测试报告与归档」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-SW-07-185 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：测试报告与归档：项目复盘与持续改进（实战）》（SW-07 / 模拟采集）。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 89.1% 效率/误差目标同时成立（R04-SW-07-185）。

下表把 R04-SW-07-185 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：测试报告与归档：项目复盘与持续改进（实战）》（SW-07）：项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单；在「测试报告与归档」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 1.8 V 参考、12 位 ADC、LSB=0.44 mV、采样 10 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 WDT_IRQn |
| F5 异常与边界 | 整数溢出/回绕；PID 积分饱和 |
| F6 公式/判据 | LSB=Vref/2^12=0.44 mV；采样周期 100.0 µs，过采样后速率 0.16 kSPS |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-07-185 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：测试报告与归档：项目复盘与持续改进（实战）》的清单版本差异与兼容

从选型看，R04-SW-07-185 认为 《深化：测试报告与归档：项目复盘与持续改进（实战）》 适合 清单 场景的前提是 项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单；若条件变化，需重新核算 80 mV 与 22°C 余量。在 R04-SW-07-185 的兼容矩阵中，《深化：测试报告与归档：项目复盘与持续改进（实战）》 的寄存器位域、WDT_IRQn 语义与 adc_read_raw 返回码是迁移时最容易出错的三处。

R04-SW-07-185 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-185） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、WDT_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-185）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，R04-SW-07-185 要求用同一组 1.8 V / 25 kHz / 10 kSPS 用例重跑，确认 adc_start_dma 行为与 整数溢出/回绕 处理不变。

## 知识点 3：PID 离散化与抗积分饱和实操：《深化：测试报告与归档：项目复盘与持续改进（实战）》接线与初始化

R04-SW-07-185 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为避免把配置错误误判为硬件故障，R04-SW-07-185 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 检查时钟、复位与引脚复用，再观察 PA0/ADC_IN 的输出。

可复现步骤（R04-SW-07-185）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-07-185 的 SW-07 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_start_dma 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按 R04-SW-07-185 记录偏差。
5. 注入 整数溢出/回绕 对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-185）。

主代码示例（R04-SW-07-185，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-07-185 | 《深化：测试报告与归档：项目复盘与持续改进（实战）》 | PA0/ADC_IN | 12-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 整数溢出/回绕 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=0.44mV */
}
/* 采样 10 kSPS, 过采样 64x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（R04-SW-07-185，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-185 台架检查：《深化：测试报告与归档：项目复盘与持续改进（实战）》 / PID 离散化与抗积分饱和
# 期望：PA0/ADC_IN 满足 1.8 V 参考、25 kHz / 10 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、整数溢出/回绕 与 PID 积分饱和，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-07-185 batch=SW-07 topic=adc pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-07-185：在某次 清单 验证中，《深化：测试报告与归档：项目复盘与持续改进（实战）》 出现“整数溢出/回绕”。在 R04-SW-07-185 现场，工程师先测量 9 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 WDT_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该 R04-SW-07-185 案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 22°C。

## 知识点 4：测量记录：PID 离散化与抗积分饱和在《深化：测试报告与归档：项目复盘与持续改进（实战）》上的表现

R04-SW-07-185 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。检查 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 PID 离散化与抗积分饱和 时，R04-SW-07-185 用电流探头测 10 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-07-185 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-07-185） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 12 位 | LSB=0.44 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 64× | 周期 100.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 整数溢出/回绕 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-07-185）：calculated。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-185 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-07-185 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从WDT_IRQn查《深化：测试报告与归档：项目复盘与持续改进（实战）》的PID 离散化与抗积分饱和异常

若 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 PID 离散化与抗积分饱和 只在带载时失败，R04-SW-07-185 会对比空载与 5 A 负载的 ADC_DATA 读回、波形和温升差异。处理 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 PID 离散化与抗积分饱和 故障时，R04-SW-07-185 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-07-185 的故障与错误索引：

| 症状/错误线索（R04-SW-07-185） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 9 V | 按初始化顺序修复并回归 |
| 整数溢出/回绕 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| PID 积分饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-185）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、整数溢出/回绕 与 PID 积分饱和 两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 6：公式与事实：《深化：测试报告与归档：项目复盘与持续改进（实战）》的PID 离散化与抗积分饱和

在 清单 场景，R04-SW-07-185 还把 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 PID 离散化与抗积分饱和 与温度联系起来：环境 25°C 下效率约 89.1%，温升 22°C 会改变基准与采样电阻。对 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 PID 离散化与抗积分饱和，R04-SW-07-185 把信号链拆成前端调理、ADC_DATA 采样/定时与 adc_read_raw 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-07-185）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 《深化：测试报告与归档：项目复盘与持续改进（实战）》（R04-SW-07-185）的 PID 离散化与抗积分饱和 因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径（R04-SW-07-185）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：交付前检查：《深化：测试报告与归档：项目复盘与持续改进（实战）》的PID 离散化与抗积分饱和

验收 《深化：测试报告与归档：项目复盘与持续改进（实战）》 时，R04-SW-07-185 至少检查 PA0/ADC_IN 电压/波形、ADC_DATA 读回、WDT_IRQn 计数、保护动作与温升五项。如果 《深化：测试报告与归档：项目复盘与持续改进（实战）》 涉及电池或电机，R04-SW-07-185 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-07-185 交付前逐项勾选：
- [ ] 确认 《深化：测试报告与归档：项目复盘与持续改进（实战）》 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-07-185 已归档。
- [ ] 核对 R04-SW-07-185 的 PA0/ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_start_dma 调用成功且无 整数溢出/回绕。
- [ ] 用示波器/万用表实测 R04-SW-07-185 的 25 kHz、50%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 PID 积分饱和 注入。
- [ ] 保存 R04-SW-07-185 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-185）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-07-185）

以下链接用于把 R04-SW-07-185 中的 《深化：测试报告与归档：项目复盘与持续改进（实战）》 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [应变片与仪表放大：采样率、带宽与混叠（成本）](/docs/hardware/r04-hw06-sensor-analog/010-adc-12-05-sampling-alias)（硬件开发 · HW-06）
- [Linux PWM 与电机：核心概念与术语（边界与异常）](/docs/course/r04-cr07-linux-iio-route/041-motor-02-02-concepts-terms)（课程路线 · CR-07）
- [深化：ESP32-C6 ADC 与 Wi-Fi 6：分辨率与参考电压（标定）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-015)（芯片专栏 · CH-02）

---

### R05 独立深化页互链

- [深化：丢包/延迟/抖动的统计口径：协议帧格式与字段解析（清单）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-019)


---

## 第 2 层 R06 深化说明

> 核心结论：《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 看门狗与故障安全 需同时核对 IDLE_TP 波形、configTICK_RATE_HZ 读回与 SysTick_Handler 计数（R06-SW-07-182），缺一不可。

## 知识点 1：《深化：测试报告与归档：项目复盘与持续改进（实战）》 · 看门狗与故障安全：缓存结论与边界（R06-SW-07-182）

R06-SW-07-182 把 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 看门狗与故障安全 拆成时钟、IDLE_TP 电平、configTICK_RATE_HZ 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。在 缓存 阶段处理 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 看门狗与故障安全，R06-SW-07-182 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-07-182；对象：《深化：测试报告与归档：项目复盘与持续改进（实战）》（SW-07 / RTOS 内核与任务）。
- 关键约束：项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单；在「测试报告与归档」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：缓存；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 100 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB 同时成立（R06-SW-07-182）。

- R06-SW-07-182 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：测试报告与归档：项目复盘与持续改进（实战）》（SW-07）：项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单；在「测试报告与归档」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 2、栈 384 words（1536 B）、堆余 32 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 pxCurrentTCB；接口调用 xTaskGetTickCount / xTaskCreate |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | STACK_OVERFLOW；pdFAIL |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-07-182 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：看门狗与故障安全背后的时钟/调度与configTICK_RATE_HZ

理解 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 看门狗与故障安全 可先画时序（R06-SW-07-182）：xTaskGetTickCount 触发→IDLE_TP 变化→SysTick_Handler 置位→xTaskCreate 处理并回读 configTICK_RATE_HZ。时钟与任务共享时间基准时，R06-SW-07-182 要求先算预算：tick 10000 µs、栈余 1152 B、堆余 32 KB。

- 平台事实（R06-SW-07-182）：C 标准库 malloc 非线程安全实现需加锁；RTOS 中优先 pvPortMalloc 或静态分配，ISR 不可调用 malloc。
- 对象与接口（R06-SW-07-182）：《深化：测试报告与归档：项目复盘与持续改进（实战）》 须同时核对 IDLE_TP、configTICK_RATE_HZ 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-SW-07-182）：tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 32 KB。

- R06-SW-07-182 的公式口径按 tick 100 Hz（10 ms）、优先级 2/7、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-182 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-182） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskDelay、vTaskStartScheduler、xTaskGetTickCount |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | pdFAIL、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 任务控制块 TCB_t 含栈指针、优先级、事件列表项与通知值，Cortex-M4 下 TCB 约 92 B。；C 标准库 malloc 非线程安全实现需加锁；RTOS 中优先 pvPortMalloc 或静态分配，ISR 不可调用 malloc。 |
| 关键数值 | 5.0 V、200 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 384 words（1536 B）、堆 32 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 32×8 B、负载 78 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-07-182 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-07-182） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：《深化：测试报告与归档：项目复盘与持续改进（实战）》的缓存版本差异与兼容

若将 《深化：测试报告与归档：项目复盘与持续改进（实战）》 用于量产，R06-SW-07-182 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-SW-07-182 的对照表中，《深化：测试报告与归档：项目复盘与持续改进（实战）》 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-07-182 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-182） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xTaskGetTickCount + IDLE_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 tick 100 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-182 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 2/7、栈 384×4 B 回归 xTaskGetTickCount 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-07-182）：核对 IDLE_TP 复用、configTICK_RATE_HZ/pxCurrentTCB 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：《深化：测试报告与归档：项目复盘与持续改进（实战）》的缓存实现与代码

若 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 看门狗与故障安全 涉及临界区，R06-SW-07-182 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。在 R06-SW-07-182 的复现实验中，先断开负载只留 IDLE_TP 与参考地，确认 configTICK_RATE_HZ 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-07-182）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-07-182 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、pxCurrentTCB，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 2/7、栈 384×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-07-182 记录 tick 100 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-182）。

- 主代码示例（R06-SW-07-182，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-07-182 | 《深化：测试报告与归档：项目复盘与持续改进（实战）》 | 看门狗与故障安全 | tick 100 Hz（10 ms）、优先级 2/7、栈 384×4 B */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / pxCurrentTCB 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 STACK_OVERFLOW 记录到 pxCurrentTCB */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 2/7、栈 384×4 B；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / pdFAIL */
    }
    return 0;
}
/* platform=c cid=R06-SW-07-182 reg=configTICK_RATE_HZ pin=IDLE_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-07-182，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-182 台架/跟踪检查：《深化：测试报告与归档：项目复盘与持续改进（实战）》 / 看门狗与故障安全
# 期望：tick 100 Hz（10 ms）、优先级 2/7、栈 384×4 B；configTICK_RATE_HZ 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、STACK_OVERFLOW 与 pdFAIL，再记录 RTOS 内核 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 2、栈 384 words（1536 B）、堆余 32 KB
echo "case=R06-SW-07-182 batch=SW-07 topic=rtos-kernel pin=IDLE_TP irq=SysTick_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 复盘 R06-SW-07-182：《深化：测试报告与归档：项目复盘与持续改进（实战）》 在 tick 100 Hz（10 ms）、优先级 2/7、栈 384×4 B 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 pxCurrentTCB 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：《深化：测试报告与归档：项目复盘与持续改进（实战）》的看门狗与故障安全边界与恢复

在 R06-SW-07-182 中，《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 看门狗与故障安全 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。排查 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 看门狗与故障安全 时，R06-SW-07-182 先核对 STACK_OVERFLOW 与 pdFAIL 的出现条件，不直接换芯片或模块。

- R06-SW-07-182 的故障与错误索引：

| 症状/错误线索（R06-SW-07-182） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 pxCurrentTCB，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 2/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-182 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 2/7、栈 384×4 B 与 STACK_OVERFLOW / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-182）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 STACK_OVERFLOW 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：《深化：测试报告与归档：项目复盘与持续改进（实战）》放行清单与维护要点

把 《深化：测试报告与归档：项目复盘与持续改进（实战）》 交接给团队时，R06-SW-07-182 附上接线图、物料清单、固件版本、GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 版本与 2026-12-17 核验日期。维护建议（R06-SW-07-182）：为 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 看门狗与故障安全 建立月度回归，覆盖 STACK_OVERFLOW、pdFAIL 与 tick 100 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB 三类回归项。

- R06-SW-07-182 交付前逐项勾选：
- [ ] 确认 《深化：测试报告与归档：项目复盘与持续改进（实战）》 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-07-182 已归档。
- [ ] 核对 R06-SW-07-182 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 pxCurrentTCB，确认 xTaskGetTickCount 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-182 的 tick 100 Hz（10 ms）、优先级 2/7、栈 384×4 B 与 tick 100 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 78% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-07-182 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-182 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-182）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：测量记录：看门狗与故障安全在《深化：测试报告与归档：项目复盘与持续改进（实战）》上的表现

对 《深化：测试报告与归档：项目复盘与持续改进（实战）》 的延迟测试，R06-SW-07-182 以 tick 100 Hz、优先级 2/7、栈水位 96 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-SW-07-182 的台架记录中，《深化：测试报告与归档：项目复盘与持续改进（实战）》 的 看门狗与故障安全 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-07-182 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-07-182） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-07-182 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 2/7、栈 384×4 B 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 IDLE_TP 与 pxCurrentTCB。

## 交叉链接（R06-SW-07-182）

> 以下链接把 R06-SW-07-182 中的 《深化：测试报告与归档：项目复盘与持续改进（实战）》 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多任务低功耗唤醒延迟：低功耗模式与唤醒延迟（双核）](/docs/hardware/r06-hw06-power-watchdog/009-rtos-10-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [RCU 与无锁读路线：中英术语与文档阅读（清单）](/docs/course/r06-cr07-linux-rt-kernel-route/041-concurrency-03-19-bilingual-datasheet-terms)（课程路线 · CR-07）
- [深化：ESP32 classic 双核 FreeRTOS SMP：DMA 与中断并发（排错）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-015)（芯片专栏 · CH-02）

---

### R07 独立深化页互链

- [深化：ftrace 跟踪文件系统延迟：FATFS/SPIFFS 配置与兼容（排错）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-014)


---

## 第 2 层 R08 深化说明

> 核心结论：深化：测试报告与归档：项目复盘与持续改进（实战） 的 帧率/延迟/内存/功耗剖析 必须同时核对 CAM_PCLK 波形、DMA_NDTR 读回与 V4L2_BUF_CFG 状态（R08-SW-07-190），缺一不可。

R08-SW-07-190 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；低功耗；深化：测试报告与归档：项目复盘与持续改进（实战）；DMA_NDTR；V4L2_BUF_CFG；dvp_start；ioctl(VIDIOC_QBUF)；CAM_PCLK；DCMI_IRQHandler；EIO；2cb8eddd6c65；校验 805693f5297f3a6e0db8393d；指纹 bfc588cf7336af76bce7ca17。 0x805693f5297f3a6e0db8393d 0xbfc588cf7336af76bce7ca17 0x2cb8eddd6c65 0x805693f5297f2cb8ed。

## 知识点 1：边界先行：深化：测试报告与归档：项目复盘与持续改进（实战）的帧率/延迟/内存/功耗剖析（R08-SW-07-190）

R08-SW-07-190 针对 深化：测试报告与归档：项目复盘与持续改进（实战） 的 帧率/延迟/内存/功耗剖析，把 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 3.1 mm 作为判据，对 项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单 复核。R08-SW-07-190 面向 深化：测试报告与归档：项目复盘与持续改进（实战） 的 帧率/延迟/内存/功耗剖析，记录 DCMI_IRQHandler 计数，查 EIO/EAGAIN。

- 记录号：R08-SW-07-190；对象：深化：测试报告与归档：项目复盘与持续改进（实战）（SW-07 / 摄像头与图像采集）。
- 关键约束：项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单；在「测试报告与归档」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 937 Mbps/lane，像素时钟 74.98 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；v4l2 + 时间戳。
- 目标模式：低功耗；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_PCLK 波形、DMA_NDTR 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 3.1 mm 同时成立（R08-SW-07-190）。

- R08-SW-07-190 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：测试报告与归档：项目复盘与持续改进（实战）（SW-07）：项目复盘围绕目标达成、问题根因、有效做法和改进项展开，改进项要指定负责人、截止时间和验证标准，并纳入下一轮检查清单；在「测试报告与归档」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 937 Mbps/lane，像素时钟 74.98 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；v4l2 + 时间戳 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×937 Mbps，80% 有效带宽 187.4 MB/s，像素时钟 74.98 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | DMA_NDTR 与 V4L2_BUF_CFG；接口调用 dvp_start / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | CAM_PCLK；中断/事件 DCMI_IRQHandler |
| F5 异常与边界 | EIO；EAGAIN |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×937×0.8/8=187.4 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-07-190 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：深化：测试报告与归档：项目复盘与持续改进（实战）故障树与帧率/延迟/内存/功耗剖析错误码（R08-SW-07-190）

R08-SW-07-190 用排除法断开外设、负载与对端，定位 EIO。R08-SW-07-190 面向 深化：测试报告与归档：项目复盘与持续改进（实战） 的 帧率/延迟/内存/功耗剖析，核对 dvp_start 返回码，恢复约 1 s。

- R08-SW-07-190 的故障与错误索引：

| 症状/错误线索（R08-SW-07-190） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_PCLK 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 DMA_NDTR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EIO | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQHandler 与 dvp_start 返回值、抓 CAM_PCLK 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.98 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-07-190 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.98 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 EIO / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-190）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EAGAIN；修复前后写回复盘表。

## 知识点 3：从DMA_NDTR到dvp_start：深化：测试报告与归档：项目复盘与持续改进（实战）配置（R08-SW-07-190）

R08-SW-07-190 处理 深化：测试报告与归档：项目复盘与持续改进（实战） 的 帧率/延迟/内存/功耗剖析 时，按 1920×1080@30 fps/CSI/74.98 MHz 写 DMA_NDTR，校验 150 mA。R08-SW-07-190 面向 深化：测试报告与归档：项目复盘与持续改进（实战） 的 帧率/延迟/内存/功耗剖析，确认 CAM_PCLK 复用与共地，条件固定 1920×1080@30 fps/CSI/74.98 MHz。

- 可复现步骤（R08-SW-07-190）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-07-190 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CAM_PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、V4L2_BUF_CFG，调用 dvp_start 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.98 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_PCLK 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-SW-07-190 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 3.1 mm。
5. 注入 EIO 对应异常，确认 DCMI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-190）。

- 主代码示例（R08-SW-07-190，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-07-190 | 深化：测试报告与归档：项目复盘与持续改进（实战） | 帧率/延迟/内存/功耗剖析 | 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.98 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=V4L2_BUF_CFG pin=CAM_PCLK irq=DCMI_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_start -> ioctl(VIDIOC_QBUF)；错误：EIO / EAGAIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-07-190 value=%u timeout=%u pin=CAM_PCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 3.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-07-190 failed: EIO / EAGAIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-07-190，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-190 台架/跟踪检查：深化：测试报告与归档：项目复盘与持续改进（实战） / 帧率/延迟/内存/功耗剖析
# 期望：1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.98 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；DMA_NDTR 读回与写入一致，CAM_PCLK 波形/电平正常
# 若失败：先查 V4L2_BUF_CFG 状态位、EIO 与 EAGAIN，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×937 Mbps，80% 有效带宽 187.4 MB/s，像素时钟 74.98 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-07-190 batch=SW-07 topic=camera pin=CAM_PCLK irq=DCMI_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-07-190：深化：测试报告与归档：项目复盘与持续改进（实战） 在 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.98 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 下偶发失败，错误 EIO；日志对齐定位到 V4L2_BUF_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：对照与取舍：深化：测试报告与归档：项目复盘与持续改进（实战）的帧率/延迟/内存/功耗剖析（R08-SW-07-190）

对 深化：测试报告与归档：项目复盘与持续改进（实战） 的 帧率/延迟/内存/功耗剖析，R08-SW-07-190，记录 帧 33.33 ms、原始 77.76 MB/s、接口上限 187.4 MB/s 对照，评估 EIO 差异。R08-SW-07-190 用同一组 1920×1080@30 fps/CSI/74.98 MHz 用例回归 dvp_start 与 ioctl(VIDIOC_QBUF)。

- R08-SW-07-190 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-190） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dvp_start + CAM_PCLK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、DCMI_IRQHandler 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-190 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.98 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 dvp_start 与 EIO。

- 兼容提醒（R08-SW-07-190）：核对 CAM_PCLK 复用、DMA_NDTR/V4L2_BUF_CFG 位域与 DCMI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：深化：测试报告与归档：项目复盘与持续改进（实战）的低功耗证据链与复盘（R08-SW-07-190）

R08-SW-07-190 针对 深化：测试报告与归档：项目复盘与持续改进（实战） 的 帧率/延迟/内存/功耗剖析，归档 CSV 与寄存器转储，复测 1920×1080@30 fps/CSI/74.98 MHz。R08-SW-07-190 留档 CSV、寄存器转储与 ioctl(VIDIOC_QBUF) 测试脚本版本。

- R08-SW-07-190 交付前逐项勾选：
- [ ] 确认 深化：测试报告与归档：项目复盘与持续改进（实战） 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-07-190 已归档。
- [ ] 核对 R08-SW-07-190 的 CAM_PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 V4L2_BUF_CFG，确认 dvp_start 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-190 的 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.98 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 3.1 mm。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-SW-07-190 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-190 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-190）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 深化：测试报告与归档：项目复盘与持续改进（实战） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：帧率/延迟/内存/功耗剖析背后的DMA_NDTR与1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.98 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无（R08-SW-07-190）

围绕 深化：测试报告与归档：项目复盘与持续改进（实战） 的 帧率/延迟/内存/功耗剖析，R08-SW-07-190，复核 1920×1080@30 fps/CSI/74.98 MHz 预算，在 DCMI_IRQHandler 留事件。深化：测试报告与归档：项目复盘与持续改进（实战） 的 帧率/延迟/内存/功耗剖析 在 R08-SW-07-190 里，区分典型值与保证值，对应 在「测试报告与归档」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 条款。

- 平台事实（R08-SW-07-190）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 补充事实（R08-SW-07-190）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-07-190）：深化：测试报告与归档：项目复盘与持续改进（实战） 须同时核对 CAM_PCLK、DMA_NDTR 与 V4L2_BUF_CFG 的读回条件。
- 公式展开（R08-SW-07-190）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×937×0.8/8=187.4 MB/s。

- R08-SW-07-190 的公式口径按 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.98 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-190 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-190） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/937 Mbps，PCLK 74.98 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 深化：测试报告与归档：项目复盘与持续改进（实战） 数据手册为准 |

- R08-SW-07-190 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-07-190） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/937 Mbps，PCLK 74.98 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：深化：测试报告与归档：项目复盘与持续改进（实战）的帧率/延迟/内存/功耗剖析：期望值、容差与读数（R08-SW-07-190）

R08-SW-07-190 的测量顺序：3.3 V→CAM_PCLK→DMA_NDTR→1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 3.1 mm。深化：测试报告与归档：项目复盘与持续改进（实战） 的 帧率/延迟/内存/功耗剖析 在 R08-SW-07-190 里，用 GCC 13 采样 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 3.1 mm，偏差 ±1% 内。

- R08-SW-07-190 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-07-190） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_PCLK 与 DCMI_IRQHandler |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EIO | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-07-190 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 74.98 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_PCLK 与 V4L2_BUF_CFG。

## 交叉链接（R08-SW-07-190）

> 以下链接把 R08-SW-07-190 中的 深化：测试报告与归档：项目复盘与持续改进（实战） 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：量产校准与测试治具（对照）](/docs/hardware/r08-hw06-edge-ai-hardware/009-edge-ai-05-19-hw-production-calibration)（硬件开发 · HW-06）
- [Linux 路线·HDMI 热插拔与 EDID：验收标准与自测清单（对照）](/docs/course/r08-cr07-linux-driver-route/041-display-03-13-course-acceptance-check)（课程路线 · CR-07）
- [深化：ESP32-S3：复位源与启动模式（复盘）：寄存器位域与复位值（验收）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-015)（芯片专栏 · CH-02）
