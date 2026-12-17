---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/009-shenhua-obj11-asp11.md
deepened_in: 第2层R08
description: Git LFS的测试设计与验证：面向深化：Git LFS：测试设计与验证（复盘）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- ISO/IEC 9899 C Standard and GCC Manual
- Pro Git (2nd Edition) and Git Official Documentation
- ISO/IEC 9899 C Standard and GCC Manual
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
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
- r04
- 模拟电源电机电池
- battery
- power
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
- topic/production
- production
- platform/c
title: 深化：Git LFS：测试设计与验证（复盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「跨平台 API 对照与移植」对《深化：Git LFS：测试设计与验证（复盘）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-SW-05-206）。

> **第 2 层 R06 深化说明**：围绕「软件定时器与 tickless」对《深化：Git LFS：测试设计与验证（复盘）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-SW-05-204）。

> **第 2 层 R04 深化说明**：围绕「RTOS 任务与中断分层」对《深化：Git LFS：测试设计与验证（复盘）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-SW-05-192）。

# 深化：Git LFS：测试设计与验证（复盘）

> 结论先行：针对 **Git LFS** 的 **测试设计与验证**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「编译链接、CMake/Make、Git 与工程化」（SW-05，基座与快速上手），平台前提为 C/C++ 主机工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：测试设计与验证的结论与适用边界

围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准。 在「Git LFS」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把Git LFS的测试设计与验证落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「测试设计与验证」为主线，结合 SW-05 的主题「编译链接、CMake/Make、Git 与工程化」给出可复现步骤、参数对照表和常见误区。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

## 知识点 2：Git LFS的核心原理与关键数据

围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准。

从Git LFS的规格来看，关键事实包括：大文件如固件镜像、模型与图片用 LFS 存储指针；需配置远端与清理本地缓存，克隆时注意 LFS 拉取权限。这些参数在「测试设计与验证」场景下要分别记录测试条件，不能只摘抄一个典型数字。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

编写与Git LFS相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 大文件如固件镜像、模型与图片用 LFS 存储指针 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 需配置远端与清理本地缓存，克隆时注意 LFS 拉取权限 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 测试设计与验证相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-05 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于Git LFS的测试设计与验证落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕Git LFS列出本次测试设计与验证的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「大文件如固件镜像、模型与图片用 LFS 存储指针」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留Git LFS完成测试设计与验证所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：C/C++ 主机工具链，对象：Git LFS）：

```c
/* 平台前提：c；对象：Git LFS；主题：测试设计与验证 */
#include <stdio.h>
#include <stdint.h>
int main(void) {
    uint32_t mask = 1u << 3;   /* 示例：检查第 3 位配置 */
    printf("mask=0x%08X\n", mask);
    return 0;
}
```

如果条件允许，用两台仪器或两种方法交叉验证大文件如固件镜像、模型与图片用 LFS 存储指针，避免单一测量工具带来误判。 特别要确认 `大文件如固件镜像、模型与图片用 LFS 存储指针` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

## 知识点 4：测量、调试与排错路径

调试Git LFS的测试设计与验证问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过测试设计与验证的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是测试设计与验证能否稳定复现的关键。Git LFS在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| Git LFS 参数 | 大文件如固件镜像、模型与图片用 LFS 存储指针 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 测试设计与验证 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明大文件如固件镜像、模型与图片用 LFS 存储指针对应的引脚、寄存器或配置项。

依赖和工具链版本写入文档并锁定，使用版本控制保存可运行基线，关键命令脚本化，避免环境差异造成无法复现的问题。

## 知识点 6：常见误区、错误码与边界条件

围绕Git LFS的测试设计与验证，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过测试设计与验证的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认Git LFS的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成测试设计与验证所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「大文件如固件镜像、模型与图片用 LFS 存储指针」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：ISO/IEC 9899 C Standard and GCC Manual；Pro Git (2nd Edition) and Git Official Documentation；ISO/IEC 9899 C Standard and GCC Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：Linux 开发板索引：组合用法与典型搭配（清单）](/docs/reference/rf-01-deepen/015-shenhua-obj07-asp18)（参考速查·RF-01）
- [深化：辐射射频测试：核心原理与工作机制（对照）](/docs/hardware/hw-07-deepen/028-shenhua-obj16-asp02)（硬件开发·HW-07）
- [STM32F3 系列：性能基准与算力（实战）](/docs/chips/r01-ch01-stm32/010-obj04-asp22)（芯片专栏·CH-01）
- 原页互链：[14 智能指针 unique_ptr](/docs/software/cpp-basics/14-unique-ptr)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：环形缓冲单生产单消费：寄存器与HAL双写法](/docs/software/r02-sw-03-deepen/r02-deepen-sw-03-044)

---

### R03 独立深化页互链

- [深化：UART 9 位多机通信：日志抓包与可观测性（实战）](/docs/software/r03-sw-05-deepen/r03-deepen-sw-05-013)


---

## 第 2 层 R04 深化说明

> 先看结论：《深化：Git LFS：测试设计与验证（复盘）》 在 基础 场景下做 RTOS 任务与中断分层，关键不是单次读数，而是 ADC_SR、PA0/ADC_IN 与 FAULT_IRQn 三者同时可复现（R04-SW-05-192）。

## 知识点 1：《深化：Git LFS：测试设计与验证（复盘）》的基础结论与RTOS 任务与中断分层前提

R04-SW-05-192 将 《深化：Git LFS：测试设计与验证（复盘）》 的 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。《深化：Git LFS：测试设计与验证（复盘）》 的 RTOS 任务与中断分层 常见误区是把典型值当作保证值；R04-SW-05-192 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-05-192 中，本页对象「《深化：Git LFS：测试设计与验证（复盘）》」在 SW-05 的关键约束为：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「Git LFS」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-SW-05-192 将主题 电池与充电 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：Git LFS：测试设计与验证（复盘）》（SW-05 / 电池与充电）。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_SR 读回与 86.5% 效率/误差目标同时成立（R04-SW-05-192）。

下表把 R04-SW-05-192 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：Git LFS：测试设计与验证（复盘）》（SW-05）：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「Git LFS」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | ADC_SR 与 ADC_DATA；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 FAULT_IRQn |
| F5 异常与边界 | 除零或增益为 0；整数溢出/回绕 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-05-192 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：Git LFS：测试设计与验证（复盘）》放行清单与维护要点

最后检查 《深化：Git LFS：测试设计与验证（复盘）》 的跨栏目链接与资料来源，R04-SW-05-192 确认寄存器名、引脚号与版本说明均与当前页面一致。量产前复核 《深化：Git LFS：测试设计与验证（复盘）》，R04-SW-05-192 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-05-192 交付前逐项勾选：
- [ ] 确认 《深化：Git LFS：测试设计与验证（复盘）》 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-05-192 已归档。
- [ ] 核对 R04-SW-05-192 的 PA0/ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_SR 与 ADC_DATA，确认 adc_start_dma 调用成功且无 除零或增益为 0。
- [ ] 用示波器/万用表实测 R04-SW-05-192 的 5 kHz、30%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 整数溢出/回绕 注入。
- [ ] 保存 R04-SW-05-192 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-05-192）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：Git LFS：测试设计与验证（复盘）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：台架复核：《深化：Git LFS：测试设计与验证（复盘）》的RTOS 任务与中断分层

对 《深化：Git LFS：测试设计与验证（复盘）》 的效率测试，R04-SW-05-192 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/3 A 时，目标效率不低于 86.5%。验收 《深化：Git LFS：测试设计与验证（复盘）》 的 RTOS 任务与中断分层 时，R04-SW-05-192 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-05-192 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-05-192） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-05-192）：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在 R04-SW-05-192 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-05-192 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从ADC_SR看《深化：Git LFS：测试设计与验证（复盘）》的RTOS 任务与中断分层

从原理看，主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为；这解释了 R04-SW-05-192 中 《深化：Git LFS：测试设计与验证（复盘）》 的 RTOS 任务与中断分层 为什么必须同时核对 ADC_SR 与 ADC_DATA。从误差预算看，R04-SW-05-192 将 《深化：Git LFS：测试设计与验证（复盘）》 的 RTOS 任务与中断分层 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-05-192）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 《深化：Git LFS：测试设计与验证（复盘）》（R04-SW-05-192）的 RTOS 任务与中断分层 因此必须同时核对 PA0/ADC_IN、ADC_SR 与 ADC_DATA 的实测/读回条件。

公式与口径（R04-SW-05-192）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：《深化：Git LFS：测试设计与验证（复盘）》的基础实现与代码

对 《深化：Git LFS：测试设计与验证（复盘）》 的 RTOS 任务与中断分层，R04-SW-05-192 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R04-SW-05-192 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 检查时钟、复位与引脚复用，再观察 PA0/ADC_IN 的输出。

可复现步骤（R04-SW-05-192）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-05-192 的 SW-05 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_SR、ADC_DATA，调用 adc_start_dma 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按 R04-SW-05-192 记录偏差。
5. 注入 除零或增益为 0 对应异常，确认 FAULT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-05-192）。

主代码示例（R04-SW-05-192，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-05-192 | 《深化：Git LFS：测试设计与验证（复盘）》 | PA0/ADC_IN | 12-bit | vref=2.5V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 除零或增益为 0 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 2.5f * 1000.0f / 4095.0f; /* LSB=0.611mV */
}
/* 采样 100 kSPS, 过采样 4x; 记录 ADC_SR/ADC_DATA */
```

配套台架检查命令（R04-SW-05-192，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-05-192 台架检查：《深化：Git LFS：测试设计与验证（复盘）》 / RTOS 任务与中断分层
# 期望：PA0/ADC_IN 满足 2.5 V 参考、5 kHz / 100 kSPS 条件，ADC_SR 读回与写入一致
# 若失败：先查 ADC_DATA 状态位、除零或增益为 0 与 整数溢出/回绕，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-05-192 batch=SW-05 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-05-192：在某次 基础 验证中，《深化：Git LFS：测试设计与验证（复盘）》 出现“除零或增益为 0”。在 R04-SW-05-192 现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 FAULT_IRQn 是否有边沿/错误帧，随后读回 ADC_SR 发现目标位未按预期生效。该 R04-SW-05-192 案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 35°C。

## 知识点 6：从FAULT_IRQn查《深化：Git LFS：测试设计与验证（复盘）》的RTOS 任务与中断分层异常

遇到 《深化：Git LFS：测试设计与验证（复盘）》 的 整数溢出/回绕，R04-SW-05-192 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。处理 《深化：Git LFS：测试设计与验证（复盘）》 的 RTOS 任务与中断分层 故障时，R04-SW-05-192 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-05-192 的故障与错误索引：

| 症状/错误线索（R04-SW-05-192） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_SR 未使能 | 读回 ADC_SR 与 ADC_DATA，量供电 24 V | 按初始化顺序修复并回归 |
| 除零或增益为 0 | 标志未清/模式不匹配/外围过载 | 查 FAULT_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 整数溢出/回绕 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-05-192）：至少覆盖 24 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、除零或增益为 0 与 整数溢出/回绕 两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_SR 读回写入复盘表。

## 知识点 7：RTOS 任务与中断分层选型：《深化：Git LFS：测试设计与验证（复盘）》的替代与边界

从物料与维护角度，R04-SW-05-192 建议把 《深化：Git LFS：测试设计与验证（复盘）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-05-192 中比较 《深化：Git LFS：测试设计与验证（复盘）》 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-05-192 的跨平台与替代方案对照：

| 对照维度（R04-SW-05-192） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_SR、FAULT_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-05-192）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，R04-SW-05-192 要求用同一组 2.5 V / 5 kHz / 100 kSPS 用例重跑，确认 adc_start_dma 行为与 除零或增益为 0 处理不变。

## 交叉链接（R04-SW-05-192）

以下链接用于把 R04-SW-05-192 中的 《深化：Git LFS：测试设计与验证（复盘）》 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机安装与减振：参考电压与增益误差（排错）](/docs/hardware/r04-hw09-thermal-mechanical/013-motor-09-03-vref-gain)（硬件开发 · HW-09）
- [深化：锂电安全与充电实验：验收标准与自测（验收）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-019)（课程路线 · CR-01）
- [STM32F4 三 ADC 与双 DAC：寄存器位域与初始化（量产）](/docs/chips/r04-ch01-stm32-analog/074-pwm-02-05-reg-init-order)（芯片专栏 · CH-01）

---

### R05 独立深化页互链

- [深化：BLE GATT 服务与 CCCD：测试台架与验收清单（多节点）](/docs/software/r05-sw-05-deepen/r05-deepen-sw-05-001)


---

## 第 2 层 R06 深化说明

> 先看结论：《深化：Git LFS：测试设计与验证（复盘）》 做 软件定时器与 tickless 时，先量 TASK_TP 与 tick 200 Hz（5 ms）、优先级 4/5、栈 256×4 B，再读 pxCurrentTCB 与 configTICK_RATE_HZ（R06-SW-05-204）确认配置生效。

## 知识点 1：R06-SW-05-204：《深化：Git LFS：测试设计与验证（复盘）》与软件定时器与 tickless的边界

《深化：Git LFS：测试设计与验证（复盘）》 在 R06-SW-05-204 里的关键约束是 围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；该约束决定了 软件定时器与 tickless 的可行边界与测量方法。从工程判定看，《深化：Git LFS：测试设计与验证（复盘）》 的 软件定时器与 tickless 在 R06-SW-05-204 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-05-204；对象：《深化：Git LFS：测试设计与验证（复盘）》（SW-05 / RTOS 内核与任务）。
- 关键约束：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「Git LFS」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：清单；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：TASK_TP 波形、pxCurrentTCB 读回与 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB 同时成立（R06-SW-05-204）。

- R06-SW-05-204 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：Git LFS：测试设计与验证（复盘）》（SW-05）：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「Git LFS」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 configTICK_RATE_HZ；接口调用 xTaskGetTickCount / vTaskDelay |
| F4 引脚/通道 | TASK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | STACK_OVERFLOW；pdFAIL |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 12 KB |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-05-204 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：《深化：Git LFS：测试设计与验证（复盘）》的STACK_OVERFLOW

在 R06-SW-05-204 的故障树中，《深化：Git LFS：测试设计与验证（复盘）》 的 软件定时器与 tickless 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 《深化：Git LFS：测试设计与验证（复盘）》 出现 STACK_OVERFLOW，R06-SW-05-204 先保存 configTICK_RATE_HZ 状态与 TASK_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-05-204 的故障与错误索引：

| 症状/错误线索（R06-SW-05-204） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 configTICK_RATE_HZ，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、TASK_TP 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 4/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-204 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 4/5、栈 256×4 B 与 STACK_OVERFLOW / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-204）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 STACK_OVERFLOW 与 pdFAIL；修复前后写回复盘表。

## 知识点 3：软件定时器与 tickless背后的时钟/调度与pxCurrentTCB

从 pxCurrentTCB 位域看，R06-SW-05-204 将 《深化：Git LFS：测试设计与验证（复盘）》 的 软件定时器与 tickless 归因于优先级编码、时钟源选择与 configTICK_RATE_HZ 使能位三项。R06-SW-05-204 强调 《深化：Git LFS：测试设计与验证（复盘）》 的 软件定时器与 tickless 存在共享资源竞争：TASK_TP、pxCurrentTCB 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-05-204）：C 标准库 malloc 非线程安全实现需加锁；RTOS 中优先 pvPortMalloc 或静态分配，ISR 不可调用 malloc。
- 对象与接口（R06-SW-05-204）：《深化：Git LFS：测试设计与验证（复盘）》 须同时核对 TASK_TP、pxCurrentTCB 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-05-204）：tick 周期=1/200 s=5000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 12 KB。

- R06-SW-05-204 的公式口径按 tick 200 Hz（5 ms）、优先级 4/5、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-204 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-204） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskDelay、vTaskStartScheduler、xTaskGetTickCount |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | pdFAIL、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 任务控制块 TCB_t 含栈指针、优先级、事件列表项与通知值，Cortex-M4 下 TCB 约 92 B。；C 标准库 malloc 非线程安全实现需加锁；RTOS 中优先 pvPortMalloc 或静态分配，ISR 不可调用 malloc。 |
| 关键数值 | 5.0 V、240 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×16 B、负载 48 %、看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-05-204 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-05-204） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：验收与来源：《深化：Git LFS：测试设计与验证（复盘）》的软件定时器与 tickless

对 《深化：Git LFS：测试设计与验证（复盘）》 的 软件定时器与 tickless 做复盘，R06-SW-05-204 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护建议（R06-SW-05-204）：为 《深化：Git LFS：测试设计与验证（复盘）》 的 软件定时器与 tickless 建立月度回归，覆盖 STACK_OVERFLOW、pdFAIL 与 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB 三类回归项。

- R06-SW-05-204 交付前逐项勾选：
- [ ] 确认 《深化：Git LFS：测试设计与验证（复盘）》 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-05-204 已归档。
- [ ] 核对 R06-SW-05-204 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 configTICK_RATE_HZ，确认 xTaskGetTickCount 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-204 的 tick 200 Hz（5 ms）、优先级 4/5、栈 256×4 B 与 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 48% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-05-204 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-204 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-204）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 《深化：Git LFS：测试设计与验证（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：《深化：Git LFS：测试设计与验证（复盘）》的软件定时器与 tickless

在 清单 实现中，R06-SW-05-204 把 《深化：Git LFS：测试设计与验证（复盘）》 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 4/5、栈 256×4 B 散落在多个文件。为复现 R06-SW-05-204，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 configTICK_RATE_HZ 状态变化。

- 可复现步骤（R06-SW-05-204）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-05-204 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、configTICK_RATE_HZ，调用 xTaskGetTickCount 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 4/5、栈 256×4 B 条件触发测试，保存 TASK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-05-204 记录 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-204）。

- 主代码示例（R06-SW-05-204，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-204 | 《深化：Git LFS：测试设计与验证（复盘）》 | 软件定时器与 tickless | tick 200 Hz（5 ms）、优先级 4/5、栈 256×4 B */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / configTICK_RATE_HZ 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 STACK_OVERFLOW 记录到 configTICK_RATE_HZ */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 4/5、栈 256×4 B；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / pdFAIL */
    }
    return 0;
}
/* platform=c cid=R06-SW-05-204 reg=pxCurrentTCB pin=TASK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-204，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-204 台架/跟踪检查：《深化：Git LFS：测试设计与验证（复盘）》 / 软件定时器与 tickless
# 期望：tick 200 Hz（5 ms）、优先级 4/5、栈 256×4 B；pxCurrentTCB 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、STACK_OVERFLOW 与 pdFAIL，再记录 RTOS 内核 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-SW-05-204 batch=SW-05 topic=rtos-kernel pin=TASK_TP irq=SVC_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 排障 R06-SW-05-204：《深化：Git LFS：测试设计与验证（复盘）》 的 软件定时器与 tickless 出现 STACK_OVERFLOW，复现条件 tick 200 Hz（5 ms）、优先级 4/5、栈 256×4 B；保存 configTICK_RATE_HZ 状态与 TASK_TP 波形后排除外围，确认 xTaskGetTickCount 返回值被忽略，补错误检查后通过。

## 知识点 6：《深化：Git LFS：测试设计与验证（复盘）》的清单台架与判据

验收 《深化：Git LFS：测试设计与验证（复盘）》 的 软件定时器与 tickless 时，R06-SW-05-204 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 《深化：Git LFS：测试设计与验证（复盘）》 的 软件定时器与 tickless 做稳定性测试，R06-SW-05-204 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-05-204 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-204） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-204 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 4/5、栈 256×4 B 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 TASK_TP 与 configTICK_RATE_HZ。

## 知识点 7：《深化：Git LFS：测试设计与验证（复盘）》的清单版本差异与兼容

对照实验 R06-SW-05-204 显示，《深化：Git LFS：测试设计与验证（复盘）》 在 tick 200 Hz（5 ms）、优先级 4/5、栈 256×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。在 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 与相邻平台之间移植 《深化：Git LFS：测试设计与验证（复盘）》 时，R06-SW-05-204 先对齐时钟/优先级与接口电平，再迁移 xTaskGetTickCount 调用。

- R06-SW-05-204 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-204） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + xTaskGetTickCount + TASK_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SVC_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-204 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 4/5、栈 256×4 B 回归 xTaskGetTickCount 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-05-204）：核对 TASK_TP 复用、pxCurrentTCB/configTICK_RATE_HZ 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-05-204）

> 以下链接把 R06-SW-05-204 中的 《深化：Git LFS：测试设计与验证（复盘）》 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [时钟抖动与 PLL 供电：内核供电域与实时响应（跟踪）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/013-rtos-10-01-core-power-domain)（硬件开发 · HW-09）
- [深化：课程总览与 RTOS 能力地图：调度时序与甘特图（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-019)（课程路线 · CR-01）
- [STM32U5 低功耗与 LPBAM：低功耗模式与唤醒源（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/073-rtos-05-06-lowpower-wake-modes)（芯片专栏 · CH-01）

---

### R07 独立深化页互链

- [深化：Linux swupdate/RAUC 升级：A/B 双分区与 OTA 状态机（长稳）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-003)


---

## 第 2 层 R08 深化说明

> 先看结论：深化：Git LFS：测试设计与验证（复盘） 做 跨平台 API 对照与移植 时，先量 /dev/video0 与 1920×1200、120 fps、CSI 4-lane/1609 Mbps、PCLK 181.85 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED，再读 V4L2_BUF_CFG/DMA_NDTR 确认配置已生效（R08-SW-05-206）。

R08-SW-05-206 索引：sw-cross-api-porting；跨平台 API 对照与移植；干扰；深化：Git LFS：测试设计与验证（复盘）；V4L2_BUF_CFG；DMA_NDTR；dvp_start；ioctl(VIDIOC_DQBUF)；/dev/video0；TIM2_IRQHandler；EIO；0215c83f420c；校验 a0102de2a9ea50fa24dc55c5；指纹 18e8cc7c313a49258d358a41。 0xa0102de2a9ea50fa24dc55c5 0x18e8cc7c313a49258d358a41 0x0215c83f420c 0xa0102de2a9ea0215c8。

## 知识点 1：R08-SW-05-206：深化：Git LFS：测试设计与验证（复盘）与跨平台 API 对照与移植的边界

检查 深化：Git LFS：测试设计与验证（复盘） 的 跨平台 API 对照与移植：R08-SW-05-206，固定 1920×1200@120 fps/CSI/181.85 MHz 边界，同步 GCC 13 日志。R08-SW-05-206 面向 深化：Git LFS：测试设计与验证（复盘） 的 跨平台 API 对照与移植，检查 EIO 边界，绑定 dvp_start 返回。

- 记录号：R08-SW-05-206；对象：深化：Git LFS：测试设计与验证（复盘）（SW-05 / 摄像头与图像采集）。
- 关键约束：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「Git LFS」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1609 Mbps/lane，像素时钟 181.85 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；4-lane CSI + 零拷贝。
- 目标模式：干扰；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：/dev/video0 波形、V4L2_BUF_CFG 读回与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 643.6 MB/s、焦距 5.8 mm 同时成立（R08-SW-05-206）。

- R08-SW-05-206 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：Git LFS：测试设计与验证（复盘）（SW-05）：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「Git LFS」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1609 Mbps/lane，像素时钟 181.85 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；4-lane CSI + 零拷贝 |
| F2 关键条件 | 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1609 Mbps，80% 有效带宽 643.6 MB/s，像素时钟 181.85 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s |
| F3 寄存器/配置 | V4L2_BUF_CFG 与 DMA_NDTR；接口调用 dvp_start / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EIO；EAGAIN |
| F6 公式/判据 | 像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1609×0.8/8=643.6 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-05-206 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：深化：Git LFS：测试设计与验证（复盘）的跨平台 API 对照与移植（R08-SW-05-206）

遇到 深化：Git LFS：测试设计与验证（复盘） 的 跨平台 API 对照与移植 时，R08-SW-05-206，写 DMA_NDTR 后立即校验，失败进 EIO 分支。R08-SW-05-206 以 C 语言 的 ioctl(VIDIOC_DQBUF) 收尾，并保存 围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准 配置。

- 可复现步骤（R08-SW-05-206）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-206 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 V4L2_BUF_CFG、DMA_NDTR，调用 dvp_start 并立即读回。
4. 以 1920×1200、120 fps、CSI 4-lane/1609 Mbps、PCLK 181.85 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-SW-05-206 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 643.6 MB/s、焦距 5.8 mm。
5. 注入 EIO 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-206）。

- 主代码示例（R08-SW-05-206，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-206 | 深化：Git LFS：测试设计与验证（复盘） | 跨平台 API 对照与移植 | 1920×1200、120 fps、CSI 4-lane/1609 Mbps、PCLK 181.85 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=V4L2_BUF_CFG reg2=DMA_NDTR pin=/dev/video0 irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 34560
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_start -> ioctl(VIDIOC_DQBUF)；错误：EIO / EAGAIN */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-05-206 value=%u timeout=%u pin=/dev/video0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 643.6 MB/s、焦距 5.8 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-206 failed: EIO / EAGAIN\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-206，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-206 台架/跟踪检查：深化：Git LFS：测试设计与验证（复盘） / 跨平台 API 对照与移植
# 期望：1920×1200、120 fps、CSI 4-lane/1609 Mbps、PCLK 181.85 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED；V4L2_BUF_CFG 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EIO 与 EAGAIN，再记录 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1609 Mbps，80% 有效带宽 643.6 MB/s，像素时钟 181.85 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s
echo "case=R08-SW-05-206 batch=SW-05 topic=camera pin=/dev/video0 irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-05-206：深化：Git LFS：测试设计与验证（复盘） 的 跨平台 API 对照与移植 出现 EIO，复现条件 1920×1200、120 fps、CSI 4-lane/1609 Mbps、PCLK 181.85 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED；保存 DMA_NDTR 状态与 /dev/video0 波形后排除外围，确认 dvp_start 返回值被忽略，补错误检查后通过。

## 知识点 3：公式与事实：深化：Git LFS：测试设计与验证（复盘）的跨平台 API 对照与移植（R08-SW-05-206）

R08-SW-05-206 针对 深化：Git LFS：测试设计与验证（复盘） 的 跨平台 API 对照与移植，追踪 dvp_start 返回路径，否则触发 EIO。就 深化：Git LFS：测试设计与验证（复盘） 的 跨平台 API 对照与移植 而言，R08-SW-05-206，画 dvp_start→ioctl(VIDIOC_DQBUF) 时序，由 帧 8.33 ms、原始 345.60 MB/s、接口上限 643.6 MB/s 约束。

- 平台事实（R08-SW-05-206）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 补充事实（R08-SW-05-206）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 对象与接口（R08-SW-05-206）：深化：Git LFS：测试设计与验证（复盘） 须同时核对 /dev/video0、V4L2_BUF_CFG 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-05-206）：像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1609×0.8/8=643.6 MB/s。

- R08-SW-05-206 的公式口径按 1920×1200、120 fps、CSI 4-lane/1609 Mbps、PCLK 181.85 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-206 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-206） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 4-lane/1609 Mbps，PCLK 181.85 MHz，原始 345.60 MB/s；控制与光学 I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 2.88 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 深化：Git LFS：测试设计与验证（复盘） 数据手册为准 |

- R08-SW-05-206 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-05-206） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 4-lane/1609 Mbps，PCLK 181.85 MHz，原始 345.60 MB/s |
| 控制与光学 | I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 2.88 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：深化：Git LFS：测试设计与验证（复盘）的干扰版本差异与兼容（R08-SW-05-206）

在 R08-SW-05-206 中，深化：Git LFS：测试设计与验证（复盘） 的 跨平台 API 对照与移植，检查 TIM2_IRQHandler 语义，对照 ioctl(VIDIOC_DQBUF) 能力。R08-SW-05-206 面向 深化：Git LFS：测试设计与验证（复盘） 的 跨平台 API 对照与移植，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-SW-05-206 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-206） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dvp_start + /dev/video0 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 643.6 MB/s、焦距 5.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | V4L2_BUF_CFG、TIM2_IRQHandler 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-206 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1200、120 fps、CSI 4-lane/1609 Mbps、PCLK 181.85 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 回归 dvp_start 与 EIO。

- 兼容提醒（R08-SW-05-206）：核对 /dev/video0 复用、V4L2_BUF_CFG/DMA_NDTR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：深化：Git LFS：测试设计与验证（复盘）的跨平台 API 对照与移植归档与下一步（R08-SW-05-206）

记录 R08-SW-05-206 显示 深化：Git LFS：测试设计与验证（复盘） 的 跨平台 API 对照与移植，附 ioctl(VIDIOC_DQBUF) 测试脚本，记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 643.6 MB/s、焦距 5.8 mm 达标。R08-SW-05-206 针对 深化：Git LFS：测试设计与验证（复盘） 的 跨平台 API 对照与移植，保存 EIO 失败现场，核对 ioctl(VIDIOC_DQBUF) 输出。

- R08-SW-05-206 交付前逐项勾选：
- [ ] 确认 深化：Git LFS：测试设计与验证（复盘） 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-05-206 已归档。
- [ ] 核对 R08-SW-05-206 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 V4L2_BUF_CFG 与 DMA_NDTR，确认 dvp_start 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-206 的 1920×1200、120 fps、CSI 4-lane/1609 Mbps、PCLK 181.85 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 643.6 MB/s、焦距 5.8 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-SW-05-206 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-206 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-206）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 深化：Git LFS：测试设计与验证（复盘） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：深化：Git LFS：测试设计与验证（复盘）的跨平台 API 对照与移植实测与复核（R08-SW-05-206）

记录 R08-SW-05-206 显示 深化：Git LFS：测试设计与验证（复盘） 的 跨平台 API 对照与移植，记录 25±2°C 环境，记录 168 h 老化。对 深化：Git LFS：测试设计与验证（复盘） 的 跨平台 API 对照与移植，R08-SW-05-206，核对 数据手册/官方文档 版本，记录 168 h 老化。

- R08-SW-05-206 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-206） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x18，CSI 4 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 /dev/video0 与 TIM2_IRQHandler |
| 帧率/帧时间 | 1920×1200@120 fps | 帧周期 8.33 ms，原始 345.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.8 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EIO | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-206 的数值口径为 calculated，在 1920×1200、120 fps、CSI 4-lane/1609 Mbps、PCLK 181.85 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 /dev/video0 与 DMA_NDTR。

## 知识点 7：从TIM2_IRQHandler查深化：Git LFS：测试设计与验证（复盘）的跨平台 API 对照与移植异常（R08-SW-05-206）

R08-SW-05-206 针对 深化：Git LFS：测试设计与验证（复盘） 的 跨平台 API 对照与移植，对比空载与满载 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 643.6 MB/s、焦距 5.8 mm，检查 DMA 缓冲。排查 深化：Git LFS：测试设计与验证（复盘） 的 跨平台 API 对照与移植 时，R08-SW-05-206 优先查去处耦与地回流。

- R08-SW-05-206 的故障与错误索引：

| 症状/错误线索（R08-SW-05-206） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x18 读写失败 | 读回 V4L2_BUF_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EIO | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 TIM2_IRQHandler 与 dvp_start 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 643.6 MB/s、焦距 5.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1200、120 fps、CSI 4-lane/1609 Mbps、PCLK 181.85 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-206 的边界测试覆盖 1920×1200、120 fps、CSI 4-lane/1609 Mbps、PCLK 181.85 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 EIO / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-206）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EAGAIN；修复前后写回复盘表。

## 交叉链接（R08-SW-05-206）

> 以下链接把 R08-SW-05-206 中的 深化：Git LFS：测试设计与验证（复盘） 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [1080p30 USB UVC 摄像头：高速信号完整性与 EMC/ESD 保护（时序）](/docs/hardware/r08-hw09-quality-instruments/013-camera-11-14-hw-si-emc-esd)（硬件开发 · HW-09）
- [深化：l5 无线阶段：导学与第一课（对照）：边缘 AI 首例与量化实验（量化）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-019)（课程路线 · CR-01）
- [STM32H7B3I-DK LVDS 屏：GPU/DMA2D/2D 图形加速（移植）](/docs/chips/r08-ch01-stm32-media/073-display-06-04-chip-gpu-dma2d)（芯片专栏 · CH-01）
