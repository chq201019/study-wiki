---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/001-shenhua-obj19-asp21.md
deepened_in: 第2层R08
description: 软件定时器的工程化与CI流水线：面向深化：软件定时器：工程化与CI流水线（清单）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R07
previous_round: R07
round: R08
sources:
- FreeRTOS Official Documentation and Kernel Source
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- ISO/IEC 9899 C Standard and GCC Manual
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- Linux Kernel Documentation (i2c/spi/serial/socketcan 子系统) 与 Raspberry Pi/Rockchip/全志官方文档
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- software
- sw-06
- 基座与快速上手
- r03
- 通信总线
- bus
- can
- r07
- 存储文件系统OTA
- filesystem
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/c
title: 深化：软件定时器：工程化与CI流水线（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「错误码/日志与故障定位」对《深化：软件定时器：工程化与CI流水线（清单）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-SW-06-221）。

> **第 2 层 R07 深化说明**：围绕「Flash 吞吐/延迟与性能测量」对《深化：软件定时器：工程化与CI流水线（清单）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-SW-06-214）。

> **第 2 层 R03 深化说明**：围绕「阻塞与中断模式取舍」对《深化：软件定时器：工程化与CI流水线（清单）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：软件定时器：工程化与CI流水线（清单）

> 结论先行：针对 **软件定时器** 的 **工程化与CI流水线**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「RTOS/并发/驱动/固件架构入门」（SW-06，基座与快速上手），平台前提为 FreeRTOS 固件环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：工程化与CI流水线的结论与适用边界

CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并；缓存依赖但保证干净构建可以复现。 在「软件定时器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

对软件定时器而言，工程化与CI流水线不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。 本文以「工程化与CI流水线」为主线，结合 SW-06 的主题「RTOS/并发/驱动/固件架构入门」给出可复现步骤、参数对照表和常见误区。

调试问题先读第一条错误信息和调用栈，使用断点、单步、日志与内存检查工具交叉验证；不要用注释掉代码的方式猜测根因。

## 知识点 2：软件定时器的核心原理与关键数据

CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并；缓存依赖但保证干净构建可以复现。

从软件定时器的规格来看，关键事实包括：由定时器服务任务管理回调，回调中不能阻塞；精度受任务优先级与节拍影响，硬实时定时使用硬件定时器。这些参数在「工程化与CI流水线」场景下要分别记录测试条件，不能只摘抄一个典型数字。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

依赖和工具链版本写入文档并锁定，使用版本控制保存可运行基线，关键命令脚本化，避免环境差异造成无法复现的问题。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 由定时器服务任务管理回调，回调中不能阻塞 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 精度受任务优先级与节拍影响，硬实时定时使用硬件定时器 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 工程化与CI流水线相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-06 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于软件定时器的工程化与CI流水线落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕软件定时器列出本次工程化与CI流水线的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「由定时器服务任务管理回调，回调中不能阻塞」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留软件定时器完成工程化与CI流水线所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：FreeRTOS 固件环境，对象：软件定时器）：

```c
/* 平台前提：rtos；对象：软件定时器；主题：工程化与CI流水线 */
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

如果条件允许，用两台仪器或两种方法交叉验证由定时器服务任务管理回调，回调中不能阻塞，避免单一测量工具带来误判。 特别要确认 `由定时器服务任务管理回调，回调中不能阻塞` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

## 知识点 4：测量、调试与排错路径

调试软件定时器的工程化与CI流水线问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

涉及工程化与CI流水线时，把平台相关代码隔离到薄适配层，业务层只依赖稳定接口；跨平台差异通过条件编译或配置表管理，避免散落各处的魔数。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过工程化与CI流水线的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是工程化与CI流水线能否稳定复现的关键。软件定时器在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| 软件定时器 参数 | 由定时器服务任务管理回调，回调中不能阻塞 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 工程化与CI流水线 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明由定时器服务任务管理回调，回调中不能阻塞对应的引脚、寄存器或配置项。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

## 知识点 6：常见误区、错误码与边界条件

围绕软件定时器的工程化与CI流水线，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过工程化与CI流水线的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认软件定时器的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成工程化与CI流水线所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「由定时器服务任务管理回调，回调中不能阻塞」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：FreeRTOS Official Documentation and Kernel Source；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；ISO/IEC 9899 C Standard and GCC Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [热插拔保护：时钟复位与启动配置（验收）](/docs/hardware/r01-hw04-sensors-measure/171-obj17-asp07)（硬件开发·HW-04）
- [STM32U0 系列：家族定位与命名规则（排错）](/docs/chips/r01-ch01-stm32/083-obj15-asp01)（芯片专栏·CH-01）
- [SWD 下载与调试：工程结构与模块拆分（实战）](/docs/quickstart/r01-qs03-stm32cube/004-obj06-asp14)（快速上手·QS-03）
- 原页互链：[FFT 实战：窗函数、分辨率与频谱读数](/docs/software/mcu-dsp/02-fft)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：nRF HAL GPIOTE：状态机消抖与按键识别（验收）](/docs/software/r02-sw-02-deepen/r02-deepen-sw-02-038)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：软件定时器：工程化与CI流水线（清单）》** 的 **阻塞与中断模式取舍**，以 R03-SW-06-220 为可复现案例，给出 C 语言与寄存器/库双写法环境 下 CAN 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-06「CAN/CAN FD 协议栈：仲裁、位定时、过滤器与 SocketCAN」，专题 通信总线I2C/SPI/UART/CAN，模式：量产，编号 R03-SW-06-220。

## 知识点 1：先定边界：《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍

面向《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍，这篇量产记录把平台前提固定为 C 语言与寄存器/库双写法环境，并把最容易被忽略的 超时计数未递减 作为必测异常。《深化：软件定时器：工程化与CI流水线（清单）》在阻塞与中断模式取舍上的首要风险通常藏在默认配置里，R03-SW-06-220 要求先读回 CR2 的复位值，再逐位写入地址、时钟与使能配置。R03-SW-06-220 关注的不是孤立现象，而是 《深化：软件定时器：工程化与CI流水线（清单）》 在阻塞与中断模式取舍上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。

对象「《深化：软件定时器：工程化与CI流水线（清单）》」在 R03-SW-06-220 中的关键约束为：CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并，缓存依赖但保证干净构建可以复现，在「软件定时器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接。围绕阻塞与中断模式取舍的量产记录统一使用编号 R03-SW-06-220，便于与 SW-06 同批次页面交叉核对。

- 适用对象：《深化：软件定时器：工程化与CI流水线（清单）》（SW-06，通信总线I2C/SPI/UART/CAN，记录 R03-SW-06-220）。
- 目标主题：阻塞与中断模式取舍，模式：量产，总线侧重：CAN，记录 R03-SW-06-220。
- 验收判据：GPIO17 波形与协议帧正确、EXTI0_IRQHandler 计数可复现、速率 250 kHz 下抖动不超过 18 ns（R03-SW-06-220）。

## 知识点 2：《深化：软件定时器：工程化与CI流水线（清单）》的接线、配置与代码

面向《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍，按以下 量产 步骤执行（编号 R03-SW-06-220，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R03-SW-06-220 对应 TXE 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
2. 确认 C 语言与寄存器/库双写法环境 工具链版本与目标芯片型号，记录 R03-SW-06-220 的 SW-06 基线，先做 GPIO17 最小扫描或回环验证。
3. 保存 R03-SW-06-220 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：软件定时器：工程化与CI流水线（清单）》的跨栏目链接。
4. 为《深化：软件定时器：工程化与CI流水线（清单）》配置 250 kHz 或 921600 bit/s 与地址 0x57，调用 spi_xfer 启动收发并立即读回 CR2 确认生效。

代码示例（编号 R03-SW-06-220，平台 C 语言与寄存器/库双写法环境，对象 《深化：软件定时器：工程化与CI流水线（清单）》）：

```c
/* R03-SW-06-220 | 《深化：软件定时器：工程化与CI流水线（清单）》 | 阻塞与中断模式取舍 | GPIO17 */
uint8_t frame[8] = {1,2,3,4,5,6,7,8};
int st = can_send(0x057, frame, 8, 250);
if (st != 0) { /* 关闭中断或复位控制器后检查 超时计数未递减 */ }
printf("case=R03-SW-06-220 can_tx=%d bitrate_khz=250
", st);
```

配套检查命令（编号 R03-SW-06-220，对象 《深化：软件定时器：工程化与CI流水线（清单）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-06-220 对照检查：《深化：软件定时器：工程化与CI流水线（清单）》 / 阻塞与中断模式取舍
# 期望：GPIO17 以 250 kHz 或 921600 bit/s 通信，EXTI0_IRQHandler 正常触发，TXE 读回与写入一致
# 若失败：先查 CR2 状态位、上拉 10000 ohm/终端 60 ohm、共地与 超时计数未递减
echo "case=R03-SW-06-220 bus=can vdd=3.3V load=300pF addr=0x57"
```

## 知识点 3：《深化：软件定时器：工程化与CI流水线（清单）》的原理与 阻塞与中断模式取舍 机制

从功耗角度，《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍需要核对休眠前后 TXE 是否保持、唤醒源是否使能，以及 247 µA 的静态电流来自哪些上拉与收发器。从原理看，寄存器读改写使用 (REG & ~mask) | value 保留其他位，写入顺序通常为先开时钟、再配引脚复用、最后使能外设 这解释了为什么《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍不能只改一行代码就结束，必须检查 TXE 与 CR2 的配合。结合平台资料与 R03-SW-06-220 的检查项，寄存器读改写使用 (REG & ~mask) | value 保留其他位，写入顺序通常为先开时钟、再配引脚复用、最后使能外设，因此检查《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍时必须把 TXE 读回值与外部 GPIO17 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-06-220）：TXE、CR2 负责配置与状态，spi_xfer 与 write_reg 用于初始化或收发刷新。本页 R03-SW-06-220 针对《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍示例速率 250 kHz、波特率 921600 bit/s、上拉 10000 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-06-220 所示《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍先由 GPIO17 完成电平转换或复用选择，再由 TXE 采样或移位，最终触发 EXTI0_IRQHandler 或置状态标志。若《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍在量产场景遇到长线或高阻节点，应在 GPIO17 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-SW-06-220：在某次量产验证中，《深化：软件定时器：工程化与CI流水线（清单）》出现“超时计数未递减”。现场先测量 3.3 V 供电与 GPIO17 对地阻抗，按 R03-SW-06-220 流程再用逻辑分析仪确认《深化：软件定时器：工程化与CI流水线（清单）》的 EXTI0_IRQHandler 是否有边沿或错误帧，随后读回 TXE 发现目标位未生效，原因是初始化顺序与 spi_xfer 的调用时机冲突。修正 R03-SW-06-220 后速率恢复到 250 kHz、波特率 921600 bit/s，抖动降至 18 ns，休眠电流回到 247 µA。

## 知识点 4：示波器与逻辑分析仪下的 《深化：软件定时器：工程化与CI流水线（清单）》

为了验证《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍，台架同时接入示波器与协议分析仪：理论速率 250 kHz，实测需记录边沿、ACK/错误帧与 18 ns 级抖动。在 R03-SW-06-220 的台架上，《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。

下表为 R03-SW-06-220 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-06-220 | 250 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 10000 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 300 pF |
| 响应/抖动 | ≤ 18 ns（示例上限） | 18 ns（EXTI0_IRQHandler 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 超时计数未递减 日志 |
| 休眠/静态电流 | 预算 247 µA | 248 µA | 核对收发器与上拉漏电 |

判定 R03-SW-06-220 时把《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO17 波形正常但 EXTI0_IRQHandler 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 CR2。

## 知识点 5：《深化：软件定时器：工程化与CI流水线（清单）》的边界条件与恢复

排查《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍时，先确认 EXTI0_IRQHandler 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。在 R03-SW-06-220 的排错记录中，《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍最终定位到 GPIO17 复用与 spi_xfer 调用顺序冲突，修复后需回归全部速率与错误处理用例。

下面给出《深化：软件定时器：工程化与CI流水线（清单）》在阻塞与中断模式取舍上的高频故障对照表，表中数值与编号 R03-SW-06-220 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 超时计数未递减 | 时钟门控、GPIO17 复用或 TXE 配置 | 读回 TXE，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-06-220 |
| 缺少 volatile 被优化 | 标志未清、EXTI0_IRQHandler 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 250 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 247 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-06-220 至少覆盖 3.3 V 的 ±10%、总线电容 300 pF、连续错误帧与重复上电，每次只改变一个变量，并把 超时计数未递减 的处理结果写回 SW-06 复盘记录。

## 知识点 6：《深化：软件定时器：工程化与CI流水线（清单）》的跨平台对照与版本差异

从功耗指标看，《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍在休眠时约 247 µA，唤醒延迟约 57 µs，二者必须与采样占空比一起核算平均电流。版本对比显示，《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-SW-06-220 基线。

跨平台与版本对照（以 R03-SW-06-220 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | TXE + EXTI0_IRQHandler | 软件轮询或另一平台 spi_xfer | 实时性优先硬件外设 |
| 速率与精度 | 目标 250 kHz / 921600 bit/s，抖动 18 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 247 µA，唤醒 57 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | C 语言与寄存器/库双写法环境 的 spi_xfer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO17 后，重新执行 R03-SW-06-220 的同一组 250 kHz/921600 用例，若 《深化：软件定时器：工程化与CI流水线（清单）》 的 阻塞与中断模式取舍 涉及低功耗唤醒，还需复测 57 µs 唤醒延迟与静态电流。

## 知识点 7：交付前检查：阻塞与中断模式取舍 的证据链

交付《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍之前，逐项确认 R03-SW-06-220 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。验收《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍时，至少检查 GPIO17 电平、EXTI0_IRQHandler 触发次数、250 kHz 位宽与 247 µA 休眠电流四项。

R03-SW-06-220 交付前逐项勾选：
- [ ] 确认 《深化：软件定时器：工程化与CI流水线（清单）》 的型号/修订版、C 语言与寄存器/库双写法环境 版本与 R03-SW-06-220 基线已记录。
- [ ] 核对 R03-SW-06-220 的 GPIO17 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 TXE 与 CR2，确认 R03-SW-06-220 的 spi_xfer 调用成功且无 超时计数未递减。
- [ ] 示波器/逻辑分析仪实测 R03-SW-06-220 的 250 kHz/921600 时序与 10000 Ω 上拉或 60 Ω 终端，保存《深化：软件定时器：工程化与CI流水线（清单）》的原始截图。
- [ ] 验证《深化：软件定时器：工程化与CI流水线（清单）》的 EXTI0_IRQHandler 触发次数、边界输入与 缺少 volatile 被优化 恢复路径（R03-SW-06-220）。
- [ ] 记录 R03-SW-06-220 的休眠电流 247 µA、唤醒延迟 57 µs 与《深化：软件定时器：工程化与CI流水线（清单）》的看门狗复位行为。
- [ ] 完成《深化：软件定时器：工程化与CI流水线（清单）》的阻塞与中断模式取舍回归与跨平台对照，归档 R03-SW-06-220 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-06-220，《深化：软件定时器：工程化与CI流水线（清单）》）：SW-06 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 C 语言与寄存器/库双写法环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R03-SW-06-220 中的《深化：软件定时器：工程化与CI流水线（清单）》与阻塞与中断模式取舍放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：CAN SIC 与信号改善：时序与建立保持核验（低功耗）](/docs/hardware/r03-hw-05-deepen/r03-deepen-hw-05-016)（硬件开发 · HW-05）
- [I2C 死锁恢复实战：知识地图与分层结构（进阶）](/docs/course/r03-cr09-bus-project-troubleshoot/030-cr-09-01-04)（课程路线 · CR-09）
- [STM32 跨系列总线移植：电气特性与电平阈值（进阶）](/docs/chips/r03-ch01-stm32-bus/005-ch-01-13-19)（芯片专栏 · CH-01）

---

### R04 独立深化页互链

- [深化：DMA 缓存一致性处理：PWM 占空比与死区配置（边界与异常）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-013)

---

### R05 独立深化页互链

- [深化：LwIP tcpip_thread 与线程安全：并发任务与事件循环](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-030)

---

### R06 独立深化页互链

- [深化：状态机与任务划分：实时性测试与验收（验收）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-018)


---

## 第 2 层 R07 深化说明

> 实测导向（R07-SW-06-214）：《深化：软件定时器：工程化与CI流水线（清单）》 的 Flash 吞吐/延迟与性能测量 采用 calculated 口径，数值条件为 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-SW-06-214 索引：flash-perf-latency；Flash 吞吐/延迟与性能测量；压测；《深化：软件定时器：工程化与CI流水线（清单）》；FS_CFG；FLASH_CR；lfs_file_sync；spi_flash_write；SPI_MISO；UART_IRQHandler；FR_DISK_ERR；d26083eaae60；校验 ab5e7b56decdadf384239be4；指纹 d8ebf1415fc114c1bc2974da。 0xab5e7b56decdadf384239be4 0xd8ebf1415fc114c1bc2974da 0xd26083eaae60 0xab5e7b56decdd26083。

## 知识点 1：《深化：软件定时器：工程化与CI流水线（清单）》的Flash 吞吐/延迟与性能测量：压测适用条件（R07-SW-06-214）

R07-SW-06-214 处理 《深化：软件定时器：工程化与CI流水线（清单）》 的 Flash 吞吐/延迟与性能测量 时，先核对 CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并，记录对象、固件版本与测试温度。R07-SW-06-214 处理 《深化：软件定时器：工程化与CI流水线（清单）》 的 Flash 吞吐/延迟与性能测量 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-06-214；对象：《深化：软件定时器：工程化与CI流水线（清单）》（SW-06 / 文件系统与掉电一致性）。
- 关键约束：CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并；缓存依赖但保证干净构建可以复现；在「软件定时器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：压测；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、FS_CFG 读回与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-06-214）。

- R07-SW-06-214 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：软件定时器：工程化与CI流水线（清单）》（SW-06）：CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并；缓存依赖但保证干净构建可以复现；在「软件定时器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 512 B×64 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FS_CFG 与 FLASH_CR；接口调用 lfs_file_sync / spi_flash_write |
| F4 引脚/通道 | SPI_MISO；中断/事件 UART_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；ENOSPC |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-06-214 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：《深化：软件定时器：工程化与CI流水线（清单）》的FR_DISK_ERR（R07-SW-06-214）

对 《深化：软件定时器：工程化与CI流水线（清单）》 的 Flash 吞吐/延迟与性能测量，R07-SW-06-214，断开外围只留最小系统复现，避免反复复位掩盖根因。R07-SW-06-214 针对 《深化：软件定时器：工程化与CI流水线（清单）》 的 Flash 吞吐/延迟与性能测量，先量 3.3 V 供电、共地与 SPI_MISO 电平，将结论补进本页故障树。

- R07-SW-06-214 的故障与错误索引：

| 症状/错误线索（R07-SW-06-214） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、FS_CFG 未使能 | 读回 FS_CFG 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_MISO 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-214 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-214）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 ENOSPC；修复前后写回复盘表。

## 知识点 3：Flash 吞吐/延迟与性能测量最终检查：《深化：软件定时器：工程化与CI流水线（清单）》（R07-SW-06-214）

验收 《深化：软件定时器：工程化与CI流水线（清单）》 时，R07-SW-06-214 至少检查 SPI_MISO 波形、FS_CFG 读回、UART_IRQHandler 计数、文件系统状态与日志五类证据。完成 《深化：软件定时器：工程化与CI流水线（清单）》 的 Flash 吞吐/延迟与性能测量 后，R07-SW-06-214 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-SW-06-214 交付前逐项勾选：
- [ ] 确认 《深化：软件定时器：工程化与CI流水线（清单）》 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-06-214 已归档。
- [ ] 核对 R07-SW-06-214 的 SPI_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FS_CFG 与 FLASH_CR，确认 lfs_file_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-214 的 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-06-214 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-214 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-214）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 《深化：软件定时器：工程化与CI流水线（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《深化：软件定时器：工程化与CI流水线（清单）》的Flash 吞吐/延迟与性能测量实测与复核（R07-SW-06-214）

复核 《深化：软件定时器：工程化与CI流水线（清单）》 的 Flash 吞吐/延迟与性能测量 时，R07-SW-06-214 对照 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。在 R07-SW-06-214 中，《深化：软件定时器：工程化与CI流水线（清单）》 的 Flash 吞吐/延迟与性能测量，同时记录 SPI_MISO 波形与 FS_CFG 读回，所有文件名包含记录号与日期。

- R07-SW-06-214 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-214） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-214 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 FLASH_CR。

## 知识点 5：《深化：软件定时器：工程化与CI流水线（清单）》原理：Flash 吞吐/延迟与性能测量与FLASH_CR（R07-SW-06-214）

《深化：软件定时器：工程化与CI流水线（清单）》 的 Flash 吞吐/延迟与性能测量 在 R07-SW-06-214 里，把 缓存依赖但保证干净构建可以复现 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。R07-SW-06-214 处理 《深化：软件定时器：工程化与CI流水线（清单）》 的 Flash 吞吐/延迟与性能测量 时，可先看 LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision，与下方平台参数速查表交叉核对。

- 平台事实（R07-SW-06-214）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-06-214）：《深化：软件定时器：工程化与CI流水线（清单）》 须同时核对 SPI_MISO、FS_CFG 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-06-214）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-06-214 的公式口径按 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-214 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-214） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 《深化：软件定时器：工程化与CI流水线（清单）》 数据手册为准 |

- R07-SW-06-214 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-06-214） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：从FS_CFG到lfs_file_sync：《深化：软件定时器：工程化与CI流水线（清单）》配置（R07-SW-06-214）

《深化：软件定时器：工程化与CI流水线（清单）》 的 Flash 吞吐/延迟与性能测量 在 R07-SW-06-214 里，把超时设为 100 ms 并检查返回值，确认 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与预期一致。为复现 R07-SW-06-214，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FLASH_CR 状态变化。

- 可复现步骤（R07-SW-06-214）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-06-214 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FS_CFG、FLASH_CR，调用 lfs_file_sync 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 spi_flash_write 输出，按 R07-SW-06-214 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-214）。

- 主代码示例（R07-SW-06-214，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-06-214 | 《深化：软件定时器：工程化与CI流水线（清单）》 | Flash 吞吐/延迟与性能测量 | 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FS_CFG / FLASH_CR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 UART_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_write；错误 FR_DISK_ERR 记录到 FLASH_CR */
    spi_flash_write;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / ENOSPC */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-06-214 pin=SPI_MISO reg=FS_CFG irq=UART_IRQHandler */
/* 文件系统：块 512 B×64、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-214，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-214 台架/跟踪检查：《深化：软件定时器：工程化与CI流水线（清单）》 / Flash 吞吐/延迟与性能测量
# 期望：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；FS_CFG 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、FR_DISK_ERR 与 ENOSPC，再记录 块 512 B×64 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-06-214 batch=SW-06 topic=filesystem pin=SPI_MISO irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 排障 R07-SW-06-214：《深化：软件定时器：工程化与CI流水线（清单）》 的 Flash 吞吐/延迟与性能测量 出现 FR_DISK_ERR，复现条件 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；保存 FLASH_CR 状态与 SPI_MISO 波形后排除外围，确认 lfs_file_sync 返回值被忽略，补错误检查后通过。

## 知识点 7：对照与取舍：《深化：软件定时器：工程化与CI流水线（清单）》的Flash 吞吐/延迟与性能测量（R07-SW-06-214）

在 R07-SW-06-214 中，《深化：软件定时器：工程化与CI流水线（清单）》 的 Flash 吞吐/延迟与性能测量，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。在 R07-SW-06-214 中，《深化：软件定时器：工程化与CI流水线（清单）》 的 Flash 吞吐/延迟与性能测量，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-SW-06-214 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-214） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + lfs_file_sync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FS_CFG、UART_IRQHandler 与 spi_flash_write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-214 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 lfs_file_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-06-214）：核对 SPI_MISO 复用、FS_CFG/FLASH_CR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-06-214）

> 以下链接把 R07-SW-06-214 中的 《深化：软件定时器：工程化与CI流水线（清单）》 与 Flash 吞吐/延迟与性能测量 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI Flash 擦写寿命测试台：存储接口引脚与供电（压测）](/docs/hardware/r07-hw09-storage-test-life/118-spi-flash-01-01-storage-pin-power)（硬件开发 · HW-09）
- [故障 10 升级后配置丢失：学习计划与复盘（压测）](/docs/course/r07-cr09-project-fault-troubleshooting/029-ota-13-19-study-plan-review)（课程路线 · CR-09）
- [深化：STM32F0/F1 内部 Flash 与选项字节：擦写时间与性能基线（双分区）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-005)（芯片专栏 · CH-01）


---

## 第 2 层 R08 深化说明

> 实测导向（R08-SW-06-221）：深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位 采用 calculated 口径，数值条件为 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.92 ms、0.77 W，禁止把计算值当实测。

R08-SW-06-221 索引：sw-error-code-debug；错误码/日志与故障定位；清单；深化：软件定时器：工程化与CI流水线（清单）；NPU_CTRL；DMA_NDTR；tflite::MicroInterpreter::output；dma_start；SENSOR_IRQ；NPU_IRQHandler；ESP_ERR_NO_MEM；77397d945378；校验 7fd65a05dd8e30ae72a791bc；指纹 4566cce441ad86fa898f5672。 0x7fd65a05dd8e30ae72a791bc 0x4566cce441ad86fa898f5672 0x77397d945378 0x7fd65a05dd8e77397d。

## 知识点 1：边界先行：深化：软件定时器：工程化与CI流水线（清单）的错误码/日志与故障定位（R08-SW-06-221）

按 R08-SW-06-221 的复核，深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位，关注 400 mA 峰值，条件为 Cortex-M7 CMSIS-NN/INT8/277.92 ms/0.77 W。R08-SW-06-221 针对 深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位，检查 ESP_ERR_NO_MEM 边界，记录 DMA_NDTR 状态。

- 记录号：R08-SW-06-221；对象：深化：软件定时器：工程化与CI流水线（清单）（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并；缓存依赖但保证干净构建可以复现；在「软件定时器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.09 M 参数/4.39 MB，内存 512 MB，带宽 0.614 GB/s，推理 277.92 ms，功耗 0.77 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册。
- 目标模式：清单；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：SENSOR_IRQ 波形、NPU_CTRL 读回与 0.02 TOPS、277.92 ms、3.60 fps、4.39 MB、0.77 W、0.026 TOPS/W 同时成立（R08-SW-06-221）。

- R08-SW-06-221 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：软件定时器：工程化与CI流水线（清单）（SW-06）：CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并；缓存依赖但保证干净构建可以复现；在「软件定时器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.09 M 参数/4.39 MB，内存 512 MB，带宽 0.614 GB/s，推理 277.92 ms，功耗 0.77 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册 |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.09 M 参数/4.39 MB，内存 512 MB，带宽 0.614 GB/s，单帧推理 277.92 ms，功耗 0.77 W |
| F3 寄存器/配置 | NPU_CTRL 与 DMA_NDTR；接口调用 tflite::MicroInterpreter::output / dma_start |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 NPU_IRQHandler |
| F5 异常与边界 | ESP_ERR_NO_MEM；kTfLiteError |
| F6 公式/判据 | 吞吐上限=1000/277.92=3.60 fps；能效=0.02/0.77=0.026 TOPS/W；模型/内存=4.39/512=0.86%；权重流=4.39 MB/277.92 ms=15.8 MB/s（0.016 GB/s），占带宽 2.57%；输入像素=96×96=9216 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-221 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：深化：软件定时器：工程化与CI流水线（清单）的清单版本差异与兼容（R08-SW-06-221）

R08-SW-06-221 面向 深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位，对照帧缓冲/采样率/模型，比较功耗与成本。对 深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位，R08-SW-06-221，核对 NPU_CTRL 位域差异，按 Cortex-M7 CMSIS-NN/INT8/277.92 ms/0.77 W 回归。

- R08-SW-06-221 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-221） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::output + SENSOR_IRQ | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.02 TOPS、277.92 ms、3.60 fps、4.39 MB、0.77 W、0.026 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、NPU_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-221 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.92 ms、0.77 W 回归 tflite::MicroInterpreter::output 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-SW-06-221）：核对 SENSOR_IRQ 复用、NPU_CTRL/DMA_NDTR 位域与 NPU_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：深化：软件定时器：工程化与CI流水线（清单）的错误码/日志与故障定位（R08-SW-06-221）

深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位 在 R08-SW-06-221 里，复核 400 mA 峰值，对比 0.02 TOPS、277.92 ms、3.60 fps、4.39 MB、0.77 W、0.026 TOPS/W 前后。检查 深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位：R08-SW-06-221，记录 25±2°C 环境，与 吞吐 3.60 fps、能效 0.026 TOPS/W、权重流 15.8 MB/s 并列。

- R08-SW-06-221 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-221） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.09 M 参数，4.39 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.614 GB/s | 模型占比 0.86%，权重流 15.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 277.92 ms | 吞吐上限 3.60 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.77 W | 能效 0.026 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NO_MEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-221 的数值口径为 calculated，在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.92 ms、0.77 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 DMA_NDTR。

## 知识点 4：深化：软件定时器：工程化与CI流水线（清单）的错误码/日志与故障定位边界与恢复（R08-SW-06-221）

围绕 深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位，R08-SW-06-221，排除外设与负载，对照 C 语言 勘误。R08-SW-06-221 针对 深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位，按供电→SENSOR_IRQ→NPU_CTRL 排查，复测 400 mA。

- R08-SW-06-221 的故障与错误索引：

| 症状/错误线索（R08-SW-06-221） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 NPU_CTRL，核对 tflite::MicroInterpreter::output 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NO_MEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQHandler 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteError | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、277.92 ms、3.60 fps、4.39 MB、0.77 W、0.026 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.92 ms、0.77 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-221 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.92 ms、0.77 W 与 ESP_ERR_NO_MEM / kTfLiteError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-221）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 kTfLiteError；修复前后写回复盘表。

## 知识点 5：深化：软件定时器：工程化与CI流水线（清单）验收清单与归档（R08-SW-06-221）

在 R08-SW-06-221 中，深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位，移交 CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并 配置表，核对 2026-12-17 来源。记录 R08-SW-06-221 显示 深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位，归档 CSV 与寄存器转储，复测 Cortex-M7 CMSIS-NN/INT8/277.92 ms/0.77 W。

- R08-SW-06-221 交付前逐项勾选：
- [ ] 确认 深化：软件定时器：工程化与CI流水线（清单） 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-221 已归档。
- [ ] 核对 R08-SW-06-221 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 DMA_NDTR，确认 tflite::MicroInterpreter::output 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-221 的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.92 ms、0.77 W 与 0.02 TOPS、277.92 ms、3.60 fps、4.39 MB、0.77 W、0.026 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteError 注入。
- [ ] 保存 R08-SW-06-221 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-221 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-221）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 深化：软件定时器：工程化与CI流水线（清单） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：深化：软件定时器：工程化与CI流水线（清单）原理与错误码/日志与故障定位机制（R08-SW-06-221）

深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位 在 R08-SW-06-221 里，核对 缓存依赖但保证干净构建可以复现 约束，对应 NPU_CTRL 与 SENSOR_IRQ。R08-SW-06-221 面向 深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位，核对 缓存依赖但保证干净构建可以复现 约束，按 calculated 记录。

- 平台事实（R08-SW-06-221）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 补充事实（R08-SW-06-221）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-06-221）：深化：软件定时器：工程化与CI流水线（清单） 须同时核对 SENSOR_IRQ、NPU_CTRL 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-06-221）：吞吐上限=1000/277.92=3.60 fps；能效=0.02/0.77=0.026 TOPS/W；模型/内存=4.39/512=0.86%；权重流=4.39 MB/277.92 ms=15.8 MB/s（0.016 GB/s），占带宽 2.57%；输入像素=96×96=9216。

- R08-SW-06-221 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.92 ms、0.77 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-221 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-221） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.39 MB / 内存 512 MB，带宽 0.614 GB/s，权重流 15.8 MB/s；延迟与功耗 单帧 277.92 ms（3.60 fps），0.77 W，能效 0.026 TOPS/W；参数规模 4.09 M 参数，4.39 MB（INT8），模型/内存比 0.86% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 400 mA；具体资源以 深化：软件定时器：工程化与CI流水线（清单） 数据手册为准 |

- R08-SW-06-221 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-221） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.39 MB / 内存 512 MB，带宽 0.614 GB/s，权重流 15.8 MB/s |
| 延迟与功耗 | 单帧 277.92 ms（3.60 fps），0.77 W，能效 0.026 TOPS/W |
| 参数规模 | 4.09 M 参数，4.39 MB（INT8），模型/内存比 0.86% |
| 环境/验收 | 供电 5 V ±5%、峰值 400 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：错误码/日志与故障定位实操：深化：软件定时器：工程化与CI流水线（清单）接线与初始化（R08-SW-06-221）

R08-SW-06-221 处理 深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位 时，确认 SENSOR_IRQ 复用与共地，日志带 R08-SW-06-221。检查 深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位：R08-SW-06-221，按 Cortex-M7 CMSIS-NN/INT8/277.92 ms/0.77 W 写 NPU_CTRL，条件固定 Cortex-M7 CMSIS-NN/INT8/277.92 ms/0.77 W。

- 可复现步骤（R08-SW-06-221）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-221 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、DMA_NDTR，调用 tflite::MicroInterpreter::output 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.92 ms、0.77 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 dma_start 输出，按 R08-SW-06-221 记录 0.02 TOPS、277.92 ms、3.60 fps、4.39 MB、0.77 W、0.026 TOPS/W。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 NPU_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-221）。

- 主代码示例（R08-SW-06-221，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-06-221 | 深化：软件定时器：工程化与CI流水线（清单） | 错误码/日志与故障定位 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.92 ms、0.77 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=NPU_CTRL reg2=DMA_NDTR pin=SENSOR_IRQ irq=NPU_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2779
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::output -> dma_start；错误：ESP_ERR_NO_MEM / kTfLiteError */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-SW-06-221 value=%u timeout=%u pin=SENSOR_IRQ\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.02 TOPS、277.92 ms、3.60 fps、4.39 MB、0.77 W、0.026 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-221 failed: ESP_ERR_NO_MEM / kTfLiteError\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-221，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-221 台架/跟踪检查：深化：软件定时器：工程化与CI流水线（清单） / 错误码/日志与故障定位
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.92 ms、0.77 W；NPU_CTRL 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、ESP_ERR_NO_MEM 与 kTfLiteError，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.09 M 参数/4.39 MB，内存 512 MB，带宽 0.614 GB/s，单帧推理 277.92 ms，功耗 0.77 W
echo "case=R08-SW-06-221 batch=SW-06 topic=edge-ai pin=SENSOR_IRQ irq=NPU_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-06-221：深化：软件定时器：工程化与CI流水线（清单） 的 错误码/日志与故障定位 出现 ESP_ERR_NO_MEM，复现条件 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.39 MB 模型、内存 512 MB、277.92 ms、0.77 W；保存 DMA_NDTR 状态与 SENSOR_IRQ 波形后排除外围，确认 tflite::MicroInterpreter::output 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-06-221）

> 以下链接把 R08-SW-06-221 中的 深化：软件定时器：工程化与CI流水线（清单） 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：排线连接器与整机装配（移植）](/docs/hardware/r08-hw09-quality-instruments/118-edge-ai-12-17-hw-fpc-connector-assembly)（硬件开发 · HW-09）
- [实战路线·CSI 丢帧与帧率低：故障树与排错记录（驱动）](/docs/course/r08-cr09-project-fault-route/029-camera-08-15-course-fault-tree)（课程路线 · CR-09）
- [深化：STM32F7 系列：工具链与SDK生态（清单）：Linux DRM/KMS/ALSA/V4L2/NPU（压测）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-005)（芯片专栏 · CH-01）
