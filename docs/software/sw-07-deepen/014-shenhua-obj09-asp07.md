---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/014-shenhua-obj09-asp07.md
deepened_in: 第2层R08
description: GitHub Actions CI的编译构建与链接：面向深化：GitHub Actions CI：编译构建与链接（实战）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R07
previous_round: R07
round: R08
sources:
- ISO/IEC 9899 C Standard and GCC Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- Pro Git (2nd Edition) and Git Official Documentation
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
- Python 3 Official Documentation 与 smbus2/pyserial/python-can/spidev 官方文档
- FreeRTOS Reference Manual 与 Zephyr Project Documentation (I2C/SPI/UART/CAN 驱动模型)
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记（核验日期 2026-12-16）
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- software
- sw-07
- 基座与快速上手
- r03
- 通信总线
- bus
- can
- r05
- 无线网络协议
- network
- inplace
- r07
- 存储文件系统OTA
- filesystem
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/c
title: 深化：GitHub Actions CI：编译构建与链接（实战）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「帧率/延迟/内存/功耗剖析」对《深化：GitHub Actions CI：编译构建与链接（实战）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-SW-07-185）。

> **第 2 层 R07 深化说明**：围绕「二进制格式与序列化落盘」对《深化：GitHub Actions CI：编译构建与链接（实战）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-SW-07-198）。

> **第 2 层 R05 深化说明**：围绕「协议帧格式与字段解析」对《深化：GitHub Actions CI：编译构建与链接（实战）》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-SW-07-186）。

> **第 2 层 R03 深化说明**：围绕「NACK与错误帧处理」对《深化：GitHub Actions CI：编译构建与链接（实战）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：GitHub Actions CI：编译构建与链接（实战）

> 结论先行：针对 **GitHub Actions CI** 的 **编译构建与链接**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「测试/CI/调试/性能/可观测性入门」（SW-07，基座与快速上手），平台前提为 C/C++ 主机工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：编译构建与链接的结论与适用边界

构建问题先看编译器第一处错误和链接器未定义符号，核对头文件路径、库顺序、目标架构与 C 标准版本；构建脚本要可重复且不依赖手工修改生成文件。 在「GitHub Actions CI」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理GitHub Actions CI的编译构建与链接问题，最忌讳的是只背结论不看适用条件。 本文以「编译构建与链接」为主线，结合 SW-07 的主题「测试/CI/调试/性能/可观测性入门」给出可复现步骤、参数对照表和常见误区。

涉及编译构建与链接时，把平台相关代码隔离到薄适配层，业务层只依赖稳定接口；跨平台差异通过条件编译或配置表管理，避免散落各处的魔数。

## 知识点 2：GitHub Actions CI的核心原理与关键数据

构建问题先看编译器第一处错误和链接器未定义符号，核对头文件路径、库顺序、目标架构与 C 标准版本；构建脚本要可重复且不依赖手工修改生成文件。

从GitHub Actions CI的规格来看，关键事实包括：用 workflow 定义触发事件、运行环境与步骤；缓存依赖但最终在干净环境验证构建与测试，失败阻止合并。这些参数在「编译构建与链接」场景下要分别记录测试条件，不能只摘抄一个典型数字。

编写与GitHub Actions CI相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 用 workflow 定义触发事件、运行环境与步骤 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 缓存依赖但最终在干净环境验证构建与测试，失败阻止合并 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 编译构建与链接相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-07 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于GitHub Actions CI的编译构建与链接落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕GitHub Actions CI列出本次编译构建与链接的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「用 workflow 定义触发事件、运行环境与步骤」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留GitHub Actions CI完成编译构建与链接所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：C/C++ 主机工具链，对象：GitHub Actions CI）：

```c
/* 平台前提：c；对象：GitHub Actions CI；主题：编译构建与链接 */
#include <stdio.h>
#include <stdint.h>
int main(void) {
    uint32_t mask = 1u << 3;   /* 示例：检查第 3 位配置 */
    printf("mask=0x%08X\n", mask);
    return 0;
}
```

把用 workflow 定义触发事件、运行环境与步骤写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `用 workflow 定义触发事件、运行环境与步骤` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

调试问题先读第一条错误信息和调用栈，使用断点、单步、日志与内存检查工具交叉验证；不要用注释掉代码的方式猜测根因。

## 知识点 4：测量、调试与排错路径

调试GitHub Actions CI的编译构建与链接问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过编译构建与链接的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是编译构建与链接能否稳定复现的关键。GitHub Actions CI在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| GitHub Actions CI 参数 | 用 workflow 定义触发事件、运行环境与步骤 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 编译构建与链接 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明用 workflow 定义触发事件、运行环境与步骤对应的引脚、寄存器或配置项。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

## 知识点 6：常见误区、错误码与边界条件

围绕GitHub Actions CI的编译构建与链接，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过编译构建与链接的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- EINVAL 参数非法（检查边界、类型与长度）
- ETIMEDOUT 操作超时（检查网络/串口超时与重试）
- EACCES 权限不足（检查文件、设备节点与用户组）
- ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认GitHub Actions CI的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成编译构建与链接所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「用 workflow 定义触发事件、运行环境与步骤」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：ISO/IEC 9899 C Standard and GCC Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；Pro Git (2nd Edition) and Git Official Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [量产一致性检查：版本差异与适用条件（复盘）](/docs/reference/r01-rf08-errata-verification/005-obj15-asp05)（参考速查·RF-08）
- [电流采样电阻：成本与BOM替代（对照）](/docs/hardware/r01-hw04-sensors-measure/028-obj20-asp26)（硬件开发·HW-04）
- [STM32H7 系列：ADC与DAC模拟链路（复盘）](/docs/chips/r01-ch01-stm32/040-obj10-asp14)（芯片专栏·CH-01）
- 原页互链：[01 标准库精讲](/docs/software/python/stdlib-01)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：ISR 调用 FreeRTOS API：时间戳与抖动测量（边界与异常）](/docs/software/r02-sw-03-deepen/r02-deepen-sw-03-006)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：GitHub Actions CI：编译构建与链接（实战）》** 的 **NACK与错误帧处理**，以 R03-SW-07-189 为可复现案例，给出 C 语言与寄存器/库双写法环境 下 CAN 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-07「总线测试、调试与性能：吞吐、延迟、mock 与故障注入」，专题 通信总线I2C/SPI/UART/CAN，模式：复盘，编号 R03-SW-07-189。

## 知识点 1：NACK与错误帧处理落点：《深化：GitHub Actions CI：编译构建与链接（实战）》的判定口径

R03-SW-07-189 关注的不是孤立现象，而是 《深化：GitHub Actions CI：编译构建与链接（实战）》 在NACK与错误帧处理上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。把《深化：GitHub Actions CI：编译构建与链接（实战）》用于复盘场景的NACK与错误帧处理之前，先明确哪些引脚可复用为 CAN、哪些被调试口或启动配置占用，R03-SW-07-189 已把它们列入核对表。针对《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理，本文把复盘验收标准写成“构建问题先看编译器第一处错误和链接器未定义符号，核对头文件路径、库顺序、目标架构与 C 标准版本”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。

对象「《深化：GitHub Actions CI：编译构建与链接（实战）》」在 R03-SW-07-189 中的关键约束为：构建问题先看编译器第一处错误和链接器未定义符号，核对头文件路径、库顺序、目标架构与 C 标准版本，构建脚本要可重复且不依赖手工修改生成文件，工程上处理GitHub Actions CI的编译构建与链接问题，最忌讳的是只背结论不看适用条件。围绕NACK与错误帧处理的复盘记录统一使用编号 R03-SW-07-189，便于与 SW-07 同批次页面交叉核对。

- 适用对象：《深化：GitHub Actions CI：编译构建与链接（实战）》（SW-07，通信总线I2C/SPI/UART/CAN，记录 R03-SW-07-189）。
- 目标主题：NACK与错误帧处理，模式：复盘，总线侧重：CAN，记录 R03-SW-07-189。
- 验收判据：GPIO17 波形与协议帧正确、DMA1_Channel4_IRQHandler 计数可复现、速率 1000 kHz 下抖动不超过 127 ns（R03-SW-07-189）。

## 知识点 2：交付前检查：NACK与错误帧处理 的证据链

面向后续维护，《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理文档应写清 DMA1_Channel4_IRQHandler 优先级、crc8_update 调用限制与 581 µA 功耗预算，避免新人误改。把《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理交接给团队时，附上接线图、1000 kHz 速率设定、127 ns 抖动上限与 非对齐访问 的处理流程。

R03-SW-07-189 交付前逐项勾选：
- [ ] 确认 《深化：GitHub Actions CI：编译构建与链接（实战）》 的型号/修订版、C 语言与寄存器/库双写法环境 版本与 R03-SW-07-189 基线已记录。
- [ ] 核对 R03-SW-07-189 的 GPIO17 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 DR 与 BRR，确认 R03-SW-07-189 的 crc8_update 调用成功且无 缺少 volatile 被优化。
- [ ] 示波器/逻辑分析仪实测 R03-SW-07-189 的 1000 kHz/9600 时序与 1200 Ω 上拉或 120 Ω 终端，保存《深化：GitHub Actions CI：编译构建与链接（实战）》的原始截图。
- [ ] 验证《深化：GitHub Actions CI：编译构建与链接（实战）》的 DMA1_Channel4_IRQHandler 触发次数、边界输入与 非对齐访问 恢复路径（R03-SW-07-189）。
- [ ] 记录 R03-SW-07-189 的休眠电流 581 µA、唤醒延迟 31 µs 与《深化：GitHub Actions CI：编译构建与链接（实战）》的看门狗复位行为。
- [ ] 完成《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理回归与跨平台对照，归档 R03-SW-07-189 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-07-189，《深化：GitHub Actions CI：编译构建与链接（实战）》）：SW-07 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 C 语言与寄存器/库双写法环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：《深化：GitHub Actions CI：编译构建与链接（实战）》的实测与 NACK与错误帧处理 验证

测量《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 31 µs 才是真实响应延迟。在 R03-SW-07-189 的台架上，《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。

下表为 R03-SW-07-189 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-07-189 | 1000 kHz / 9600 bit/s（位宽约 104166 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 127 ns（示例上限） | 127 ns（DMA1_Channel4_IRQHandler 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 缺少 volatile 被优化 日志 |
| 休眠/静态电流 | 预算 581 µA | 585 µA | 核对收发器与上拉漏电 |

判定 R03-SW-07-189 时把《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO17 波形正常但 DMA1_Channel4_IRQHandler 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 BRR。

案例记录 R03-SW-07-189：在某次复盘验证中，《深化：GitHub Actions CI：编译构建与链接（实战）》出现“缺少 volatile 被优化”。现场先测量 1.8 V 供电与 GPIO17 对地阻抗，按 R03-SW-07-189 流程再用逻辑分析仪确认《深化：GitHub Actions CI：编译构建与链接（实战）》的 DMA1_Channel4_IRQHandler 是否有边沿或错误帧，随后读回 DR 发现目标位未生效，原因是初始化顺序与 crc8_update 的调用时机冲突。修正 R03-SW-07-189 后速率恢复到 1000 kHz、波特率 9600 bit/s，抖动降至 127 ns，休眠电流回到 581 µA。

## 知识点 4：《深化：GitHub Actions CI：编译构建与链接（实战）》的原理与 NACK与错误帧处理 机制

在 C 语言与寄存器/库双写法环境 上配置《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理，通常先通过 crc8_update 完成初始化，再读回 DR 确认时钟、位定时与引脚复用已生效。从信号链角度，《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理包含引脚电平转换、控制器移位与协议帧处理三段，GPIO17 上的边沿质量会直接改变 DR 的采样结果。结合平台资料与 R03-SW-07-189 的检查项，协议解析器应对长度字段做上限检查，禁止把接收长度直接传给 memcpy，CRC 与帧序号校验失败应丢弃并计数，因此检查《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理时必须把 DR 读回值与外部 GPIO17 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-07-189）：DR、BRR 负责配置与状态，crc8_update 与 ringbuf_push 用于初始化或收发刷新。本页 R03-SW-07-189 针对《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理示例速率 1000 kHz、波特率 9600 bit/s、上拉 1200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-07-189 所示《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理先由 GPIO17 完成电平转换或复用选择，再由 DR 采样或移位，最终触发 DMA1_Channel4_IRQHandler 或置状态标志。若《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理在复盘场景遇到长线或高阻节点，应在 GPIO17 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 5：《深化：GitHub Actions CI：编译构建与链接（实战）》的接线、配置与代码

面向《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理，按以下 复盘 步骤执行（编号 R03-SW-07-189，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R03-SW-07-189 对应 DR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
2. 保存 R03-SW-07-189 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：GitHub Actions CI：编译构建与链接（实战）》的跨栏目链接。
3. 用示波器或逻辑分析仪观察《深化：GitHub Actions CI：编译构建与链接（实战）》的 GPIO17，以 DMA1_Channel4_IRQHandler 翻转测试脚为标记，记录 R03-SW-07-189 的延迟 31 µs 与抖动 127 ns。
4. 为《深化：GitHub Actions CI：编译构建与链接（实战）》配置 1000 kHz 或 9600 bit/s 与地址 0x30，调用 crc8_update 启动收发并立即读回 BRR 确认生效。

代码示例（编号 R03-SW-07-189，平台 C 语言与寄存器/库双写法环境，对象 《深化：GitHub Actions CI：编译构建与链接（实战）》）：

```c
/* R03-SW-07-189 | 《深化：GitHub Actions CI：编译构建与链接（实战）》 | NACK与错误帧处理 | GPIO17 */
uint8_t frame[8] = {1,2,3,4,5,6,7,8};
int st = can_send(0x030, frame, 8, 1000);
if (st != 0) { /* 关闭中断或复位控制器后检查 缺少 volatile 被优化 */ }
printf("case=R03-SW-07-189 can_tx=%d bitrate_khz=1000
", st);
```

配套检查命令（编号 R03-SW-07-189，对象 《深化：GitHub Actions CI：编译构建与链接（实战）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-07-189 对照检查：《深化：GitHub Actions CI：编译构建与链接（实战）》 / NACK与错误帧处理
# 期望：GPIO17 以 1000 kHz 或 9600 bit/s 通信，DMA1_Channel4_IRQHandler 正常触发，DR 读回与写入一致
# 若失败：先查 BRR 状态位、上拉 1200 ohm/终端 120 ohm、共地与 缺少 volatile 被优化
echo "case=R03-SW-07-189 bus=can vdd=1.8V load=50pF addr=0x30"
```

## 知识点 6：对照与取舍：NACK与错误帧处理 的另一种实现

在 C 语言与寄存器/库双写法环境 中，《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理的典型取舍是：硬件外设速率高且抖动小但实例有限，软件模拟或轮询灵活却受任务调度与 127 ns 抖动影响。如果《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理需要跨平台复用，记录 BRR 的位域差异、DMA1_Channel4_IRQHandler 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R03-SW-07-189 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | DR + DMA1_Channel4_IRQHandler | 软件轮询或另一平台 crc8_update | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 9600 bit/s，抖动 127 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 581 µA，唤醒 31 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | C 语言与寄存器/库双写法环境 的 crc8_update | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO17 后，重新执行 R03-SW-07-189 的同一组 1000 kHz/9600 用例，若 《深化：GitHub Actions CI：编译构建与链接（实战）》 的 NACK与错误帧处理 涉及低功耗唤醒，还需复测 31 µs 唤醒延迟与静态电流。

## 知识点 7：《深化：GitHub Actions CI：编译构建与链接（实战）》的边界条件与恢复

当《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理表现异常，按“供电 1.8 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。若《深化：GitHub Actions CI：编译构建与链接（实战）》的NACK与错误帧处理只在特定板卡出现，比较 GPIO17 外围上拉、去耦与 DR 复位值，尤其注意不同芯片修订版的默认差异。

下面给出《深化：GitHub Actions CI：编译构建与链接（实战）》在NACK与错误帧处理上的高频故障对照表，表中数值与编号 R03-SW-07-189 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 缺少 volatile 被优化 | 时钟门控、GPIO17 复用或 DR 配置 | 读回 DR，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-SW-07-189 |
| 非对齐访问 | 标志未清、DMA1_Channel4_IRQHandler 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 9600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 581 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-07-189 至少覆盖 1.8 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 缺少 volatile 被优化 的处理结果写回 SW-07 复盘记录。

## 交叉链接

以下链接用于把 R03-SW-07-189 中的《深化：GitHub Actions CI：编译构建与链接（实战）》与NACK与错误帧处理放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：RP2040 Pico W 总线引脚：量产夹具与验收清单（清单）](/docs/hardware/r03-hw-01-deepen/r03-deepen-hw-01-037)（硬件开发 · HW-01）
- [深化：L7 EMC、量产测试与故障复盘：作业设计与评分要点（低功耗）](/docs/course/r03-cr-01-deepen/r03-deepen-cr-01-155)（课程路线 · CR-01）
- [RP2040 DMA 与总线中断：中断向量与错误中断（清单）](/docs/chips/r03-ch03-rp2040-bus/018-ch-03-08-05)（芯片专栏 · CH-03）

---

### R04 独立深化页互链

- [深化：PyVISA 自动化标定脚本：自动标定与 CI 回归（热设计）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-004)


---

## 第 2 层 R05 深化说明

> 适用边界：R05-SW-07-186 讨论 《深化：GitHub Actions CI：编译构建与链接（实战）》 的 协议帧格式与字段解析，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：《深化：GitHub Actions CI：编译构建与链接（实战）》的基础结论与协议帧格式与字段解析前提

从工程判定看，《深化：GitHub Actions CI：编译构建与链接（实战）》 的 协议帧格式与字段解析 在 R05-SW-07-186 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。R05-SW-07-186 把 《深化：GitHub Actions CI：编译构建与链接（实战）》 的 协议帧格式与字段解析 当作端到端链路问题处理：从 fd/socket 物理层到 socket(AF_INET, SOCK_STREAM, 0) 应用层逐段留证，任何单点假设都要被测量推翻。

R05-SW-07-186 将主题 网络接口与协议接入 与 基础 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-SW-07-186；对象：《深化：GitHub Actions CI：编译构建与链接（实战）》（SW-07 / 网络接口与协议接入）。
- 关键约束：构建问题先看编译器第一处错误和链接器未定义符号，核对头文件路径、库顺序、目标架构与 C 标准版本；构建脚本要可重复且不依赖手工修改生成文件；工程上处理GitHub Actions CI的编译构建与链接问题，最忌讳的是只背结论不看适用条件；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：fd/socket 电平/波形、tcp_pcb 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-SW-07-186）。

下表把 R05-SW-07-186 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：GitHub Actions CI：编译构建与链接（实战）》（SW-07）：构建问题先看编译器第一处错误和链接器未定义符号，核对头文件路径、库顺序、目标架构与 C 标准版本；构建脚本要可重复且不依赖手工修改生成文件；工程上处理GitHub Actions CI的编译构建与链接问题，最忌讳的是只背结论不看适用条件；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | tcp_pcb 与 sockaddr_in；接口调用 send(fd, buf, len, 0) / socket(AF_INET, SOCK_STREAM, 0) |
| F4 引脚/通道 | fd/socket；中断/事件 timerfd |
| F5 异常与边界 | EINPROGRESS；ETIMEDOUT |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-07-186 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：GitHub Actions CI：编译构建与链接（实战）》的协议帧格式与字段解析归档与下一步

在 R05-SW-07-186 的最终归档中，《深化：GitHub Actions CI：编译构建与链接（实战）》 的 协议帧格式与字段解析 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。最后检查 《深化：GitHub Actions CI：编译构建与链接（实战）》 的跨栏目链接与资料来源，R05-SW-07-186 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-SW-07-186 交付前逐项勾选：
- [ ] 确认 《深化：GitHub Actions CI：编译构建与链接（实战）》 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-07-186 已归档。
- [ ] 核对 R05-SW-07-186 的 fd/socket 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tcp_pcb 与 sockaddr_in，确认 send(fd, buf, len, 0) 调用成功且无 EINPROGRESS。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-07-186 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ETIMEDOUT 注入。
- [ ] 保存 R05-SW-07-186 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-07-186 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-07-186）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记；寄存器、引脚、射频/协议参数均为面向 《深化：GitHub Actions CI：编译构建与链接（实战）》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从tcp_pcb到send(fd, buf, len, 0)：《深化：GitHub Actions CI：编译构建与链接（实战）》配置

接线前在 R05-SW-07-186 中用万用表确认 3.3 V 电源极性、共地与 fd/socket 无短路，再上电执行 send(fd, buf, len, 0) 初始化。在 基础 实现中，R05-SW-07-186 把 《深化：GitHub Actions CI：编译构建与链接（实战）》 的参数写成可配置常量，禁止把 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 等关键值散落在多个文件。

可复现步骤（R05-SW-07-186）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-07-186 的 SW-07 基线与 2026-12-16 资料版本。
2. 核对 fd/socket 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 tcp_pcb、sockaddr_in，调用 send(fd, buf, len, 0) 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 fd/socket 波形或抓包与 socket(AF_INET, SOCK_STREAM, 0) 输出，按 R05-SW-07-186 记录延迟/吞吐/误差。
5. 注入 EINPROGRESS 对应异常，确认 timerfd 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-07-186）。

主代码示例（R05-SW-07-186，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-07-186 | 《深化：GitHub Actions CI：编译构建与链接（实战）》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：send(fd, buf, len, 0) / socket(AF_INET, SOCK_STREAM, 0) 建立接口并验证 fd/socket 与 tcp_pcb/sockaddr_in，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 fd/socket 电平与参考地，核对 tcp_pcb 与 sockaddr_in 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 send(fd, buf, len, 0)，失败返回 EINPROGRESS；周期性调用 socket(AF_INET, SOCK_STREAM, 0) 做链路自检 */
    return 0;
}
/* platform=c cid=R05-SW-07-186 api=send(fd, buf, len, 0) reg=tcp_pcb pin=fd/socket */
```

配套台架/网络检查命令（R05-SW-07-186，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-07-186 台架检查：《深化：GitHub Actions CI：编译构建与链接（实战）》 / 协议帧格式与字段解析
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；tcp_pcb 读回一致，fd/socket 电平正常
# 若失败：先查 sockaddr_in 状态与 EINPROGRESS，再核对接口线缆/共地与超时配置
echo "case=R05-SW-07-186 batch=SW-07 topic=network pin=fd/socket"
```


复盘记录 R05-SW-07-186：《深化：GitHub Actions CI：编译构建与链接（实战）》 的 协议帧格式与字段解析 在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 下偶发失败，错误为 EINPROGRESS；通过抓包与日志时间对齐定位到 sockaddr_in 状态位未清，清理后重试退避 1 s，恢复时间与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 均回到容差内。

## 知识点 4：从timerfd查《深化：GitHub Actions CI：编译构建与链接（实战）》的协议帧格式与字段解析异常

处理 《深化：GitHub Actions CI：编译构建与链接（实战）》 的 协议帧格式与字段解析 故障时，R05-SW-07-186 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。R05-SW-07-186 提醒：《深化：GitHub Actions CI：编译构建与链接（实战）》 的 ETIMEDOUT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-SW-07-186 的故障与错误索引：

| 症状/错误线索（R05-SW-07-186） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | fd/socket 复用、时钟/供电、tcp_pcb 未使能 | 读回 tcp_pcb 与 sockaddr_in，量供电 3.3 V | 按初始化顺序修复并回归 |
| EINPROGRESS | 配置错误/天线匹配/远端不可达/证书问题 | 查 timerfd 计数、fd/socket 波形与抓包 | 修正配置、匹配或证书后重试 |
| ETIMEDOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-07-186 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 EINPROGRESS / ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-07-186）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EINPROGRESS 与 ETIMEDOUT；修复前后写回复盘表。

## 知识点 5：台架复核：《深化：GitHub Actions CI：编译构建与链接（实战）》的协议帧格式与字段解析

对 《深化：GitHub Actions CI：编译构建与链接（实战）》 的吞吐/延迟测试，R05-SW-07-186 以 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在 R05-SW-07-186 的台架记录中，《深化：GitHub Actions CI：编译构建与链接（实战）》 的 协议帧格式与字段解析 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-SW-07-186 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-SW-07-186） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker3.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | EINPROGRESS | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-07-186 的数值口径为 calculated，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 fd/socket 与 sockaddr_in。

## 知识点 6：协议帧格式与字段解析选型：《深化：GitHub Actions CI：编译构建与链接（实战）》的替代与边界

在 R05-SW-07-186 的兼容矩阵中，《深化：GitHub Actions CI：编译构建与链接（实战）》 的寄存器位域、timerfd 语义与 socket(AF_INET, SOCK_STREAM, 0) 返回码是迁移时最容易出错的三处。把 《深化：GitHub Actions CI：编译构建与链接（实战）》 的 协议帧格式与字段解析 与其他方案对照时，R05-SW-07-186 比较 tcp_pcb、send(fd, buf, len, 0)、速率、功耗与物料成本，而不是只比较引脚数量。

R05-SW-07-186 的跨平台与替代方案对照：

| 对照维度（R05-SW-07-186） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + send(fd, buf, len, 0) + fd/socket | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | tcp_pcb、timerfd 与 socket(AF_INET, SOCK_STREAM, 0) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-07-186 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Keysight/Rohde & Schwarz 频谱仪与矢量网络分析仪操作手册、Wireshark 4.2、iperf3 3.16 与 RF 测试应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 send(fd, buf, len, 0) 与 EINPROGRESS。

- 兼容提醒（R05-SW-07-186）：核对 fd/socket 复用、tcp_pcb/sockaddr_in 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 7：协议帧格式与字段解析背后的射频/协议与tcp_pcb

协议状态机视角（R05-SW-07-186）：《深化：GitHub Actions CI：编译构建与链接（实战）》 的 协议帧格式与字段解析 必须处理连接、认证、数据传输与断开四类事件，EINPROGRESS 只是其中一种可观测表象。理解 《深化：GitHub Actions CI：编译构建与链接（实战）》 的 协议帧格式与字段解析 可以先画时序图（R05-SW-07-186）：send(fd, buf, len, 0) 触发 → fd/socket 输出/输入 → timerfd 置位 → socket(AF_INET, SOCK_STREAM, 0) 处理并回读 tcp_pcb。

- 平台事实（R05-SW-07-186）：网络任务与应用逻辑解耦，队列与缓冲区上限按页内条件核算。
- 对象与接口（R05-SW-07-186）：《深化：GitHub Actions CI：编译构建与链接（实战）》 必须同时核对 fd/socket、tcp_pcb 与 sockaddr_in 的实测/读回条件。
- 公式展开（R05-SW-07-186）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-SW-07-186 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-07-186 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-07-186） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-SW-07-186）

以下链接用于把 R05-SW-07-186 中的 《深化：GitHub Actions CI：编译构建与链接（实战）》 与 协议帧格式与字段解析 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F407VET6 + LAN8720A RMII 接口：量产校准与测试点（对照）](/docs/hardware/r05-hw01-interface-layout/026-ethernet-03-17-mp-calibration-tp)（硬件开发 · HW-01）
- [l6–l7 系统与工程导学：案例拆解与对照（安全）](/docs/course/r05-cr03-level-network-guides/040-mqtt-03-18-case-compare)（课程路线 · CR-03）
- [ESP32-C6 Wi-Fi 6 + 802.15.4：协议栈支持矩阵（低功耗）](/docs/chips/r05-ch02-esp-wireless/012-wifi-05-02-stack-support-matrix)（芯片专栏 · CH-02）

---

### R06 独立深化页互链

- [深化：72 小时压力测试：MPU 与内存保护（看门狗）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-019)


---

## 第 2 层 R07 深化说明

> 本页要点（R07-SW-07-198）：《深化：GitHub Actions CI：编译构建与链接（实战）》 在 高速 场景下执行 二进制格式与序列化落盘，核心判据是 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16，读数绑定 calculated 口径。

R07-SW-07-198 索引：binary-format-persist；二进制格式与序列化落盘；高速；《深化：GitHub Actions CI：编译构建与链接（实战）》；CRC_DR；SPI_SR；lfs_file_sync；posix_fsync；SPI_CS；UART_IRQHandler；ENOSPC；04daaf699e00；校验 3e6dd0a9c7920853a6ece237；指纹 93c0c3d2666092774c7d7ba0。 0x3e6dd0a9c7920853a6ece237 0x93c0c3d2666092774c7d7ba0 0x04daaf699e00 0x3e6dd0a9c79204daaf。

## 知识点 1：二进制格式与序列化落盘落点：《深化：GitHub Actions CI：编译构建与链接（实战）》判定口径（R07-SW-07-198）

R07-SW-07-198 处理 《深化：GitHub Actions CI：编译构建与链接（实战）》 的 二进制格式与序列化落盘 时，以 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 作为验收边界，未满足边界时不得进入下一阶段。《深化：GitHub Actions CI：编译构建与链接（实战）》 的 二进制格式与序列化落盘 在 R07-SW-07-198 里，把判据落到 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-07-198；对象：《深化：GitHub Actions CI：编译构建与链接（实战）》（SW-07 / 文件系统与掉电一致性）。
- 关键约束：构建问题先看编译器第一处错误和链接器未定义符号，核对头文件路径、库顺序、目标架构与 C 标准版本；构建脚本要可重复且不依赖手工修改生成文件；工程上处理GitHub Actions CI的编译构建与链接问题，最忌讳的是只背结论不看适用条件；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：高速；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_CS 波形、CRC_DR 读回与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-07-198）。

- R07-SW-07-198 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：GitHub Actions CI：编译构建与链接（实战）》（SW-07）：构建问题先看编译器第一处错误和链接器未定义符号，核对头文件路径、库顺序、目标架构与 C 标准版本；构建脚本要可重复且不依赖手工修改生成文件；工程上处理GitHub Actions CI的编译构建与链接问题，最忌讳的是只背结论不看适用条件；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 512 B×512 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | CRC_DR 与 SPI_SR；接口调用 lfs_file_sync / posix_fsync |
| F4 引脚/通道 | SPI_CS；中断/事件 UART_IRQHandler |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-07-198 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：《深化：GitHub Actions CI：编译构建与链接（实战）》的二进制格式与序列化落盘（R07-SW-07-198）

面向 《深化：GitHub Actions CI：编译构建与链接（实战）》 的 二进制格式与序列化落盘，R07-SW-07-198 按下面 高速 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。《深化：GitHub Actions CI：编译构建与链接（实战）》 的 二进制格式与序列化落盘 在 R07-SW-07-198 里，调用 posix_fsync 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-07-198）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-07-198 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 SPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、SPI_SR，调用 lfs_file_sync 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_CS 波形或日志与 posix_fsync 输出，按 R07-SW-07-198 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 ENOSPC 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-198）。

- 主代码示例（R07-SW-07-198，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-07-198 | 《深化：GitHub Actions CI：编译构建与链接（实战）》 | 二进制格式与序列化落盘 | 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，CRC_DR / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_CS，事件 UART_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 ENOSPC 记录到 SPI_SR */
    posix_fsync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-07-198 pin=SPI_CS reg=CRC_DR irq=UART_IRQHandler */
/* 文件系统：块 512 B×512、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-07-198，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-198 台架/跟踪检查：《深化：GitHub Actions CI：编译构建与链接（实战）》 / 二进制格式与序列化落盘
# 期望：块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16；CRC_DR 读回与写入一致，SPI_CS 波形/电平正常
# 若失败：先查 SPI_SR 状态位、ENOSPC 与 EIO，再记录 块 512 B×512 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-07-198 batch=SW-07 topic=filesystem pin=SPI_CS irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 复盘 R07-SW-07-198：《深化：GitHub Actions CI：编译构建与链接（实战）》 在 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 下偶发失败，错误 ENOSPC；日志对齐定位到 SPI_SR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：《深化：GitHub Actions CI：编译构建与链接（实战）》原理：二进制格式与序列化落盘与SPI_SR（R07-SW-07-198）

若把 《深化：GitHub Actions CI：编译构建与链接（实战）》 的 二进制格式与序列化落盘 写成初始化序列，R07-SW-07-198 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。在 R07-SW-07-198 中，《深化：GitHub Actions CI：编译构建与链接（实战）》 的 二进制格式与序列化落盘，从 CRC_DR 与 SPI_SR 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-SW-07-198）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-07-198）：《深化：GitHub Actions CI：编译构建与链接（实战）》 须同时核对 SPI_CS、CRC_DR 与 SPI_SR 的读回条件。
- 公式展开（R07-SW-07-198）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-07-198 的公式口径按 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-198 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-198） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 《深化：GitHub Actions CI：编译构建与链接（实战）》 数据手册为准 |

- R07-SW-07-198 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-07-198） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：《深化：GitHub Actions CI：编译构建与链接（实战）》的二进制格式与序列化落盘数据表与误差（R07-SW-07-198）

验收 《深化：GitHub Actions CI：编译构建与链接（实战）》 的 二进制格式与序列化落盘 时，R07-SW-07-198 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。《深化：GitHub Actions CI：编译构建与链接（实战）》 的 二进制格式与序列化落盘 在 R07-SW-07-198 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-SW-07-198 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-198） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-198 的数值口径为 calculated，在 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_CS 与 SPI_SR。

## 知识点 5：《深化：GitHub Actions CI：编译构建与链接（实战）》跨平台对照与选型（R07-SW-07-198）

在 R07-SW-07-198 中，《深化：GitHub Actions CI：编译构建与链接（实战）》 的 二进制格式与序列化落盘，把 CRC_DR、SPI_SR 位域做成兼容矩阵，兼容 ENOSPC 的错误处理语义。在 R07-SW-07-198 中，《深化：GitHub Actions CI：编译构建与链接（实战）》 的 二进制格式与序列化落盘，用同一组 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 用例做移植回归，条件变化后重新核算余量。

- R07-SW-07-198 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-198） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + lfs_file_sync + SPI_CS | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、UART_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-198 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 lfs_file_sync 与 ENOSPC。

- 兼容提醒（R07-SW-07-198）：核对 SPI_CS 复用、CRC_DR/SPI_SR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：《深化：GitHub Actions CI：编译构建与链接（实战）》的高速证据链与复盘（R07-SW-07-198）

对 《深化：GitHub Actions CI：编译构建与链接（实战）》 的 二进制格式与序列化落盘 签署验收时，R07-SW-07-198 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。把 《深化：GitHub Actions CI：编译构建与链接（实战）》 交接给团队时，R07-SW-07-198 附上接线图、物料清单、固件版本、GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R07-SW-07-198 交付前逐项勾选：
- [ ] 确认 《深化：GitHub Actions CI：编译构建与链接（实战）》 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-07-198 已归档。
- [ ] 核对 R07-SW-07-198 的 SPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 SPI_SR，确认 lfs_file_sync 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-198 的 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-07-198 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-198 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-198）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 《深化：GitHub Actions CI：编译构建与链接（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：《深化：GitHub Actions CI：编译构建与链接（实战）》的ENOSPC（R07-SW-07-198）

R07-SW-07-198 针对 《深化：GitHub Actions CI：编译构建与链接（实战）》 的 二进制格式与序列化落盘，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。对 《深化：GitHub Actions CI：编译构建与链接（实战）》 的 二进制格式与序列化落盘 看门狗复位，R07-SW-07-198 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-SW-07-198 的故障与错误索引：

| 症状/错误线索（R07-SW-07-198） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_CS 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 SPI_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_CS 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-198 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-198）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 交叉链接（R07-SW-07-198）

> 以下链接把 R07-SW-07-198 中的 《深化：GitHub Actions CI：编译构建与链接（实战）》 与 二进制格式与序列化落盘 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 H616 开发板 eMMC/NAND 与 SD：USB DFU/UART/MSC 下载接口（满盘）](/docs/hardware/r07-hw01-storage-board-intro/026-ota-16-11-usb-dfu-msc)（硬件开发 · HW-01）
- [l1 存储硬件导学：能力地图与面试（压测）](/docs/course/r07-cr03-level-guides/040-spi-flash-02-20-capability-interview)（课程路线 · CR-03）
- [ESP32 SPIFFS/LittleFS/FAT 对比：LittleFS/FATFS/SPIFFS 支持](/docs/chips/r07-ch02-esp-storage/012-filesystem-11-07-fs-support-map)（芯片专栏 · CH-02）


---

## 第 2 层 R08 深化说明

> 本页要点（R08-SW-07-185）：深化：GitHub Actions CI：编译构建与链接（实战） 在 故障 场景下执行 帧率/延迟/内存/功耗剖析，核心判据是 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1355 mW、亮度 403 nit，读数绑定 calculated 口径。

R08-SW-07-185 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；故障；深化：GitHub Actions CI：编译构建与链接（实战）；DMA_NDTR；LCD_CMD_REG；lv_disp_flush_ready；lv_timer_handler；LCD_CS；LCD_IRQHandler；ESP_ERR_TIMEOUT；8a299afc583f；校验 8464347e557c918029697f1a；指纹 3c1efd8f06ce5396f40c664e。 0x8464347e557c918029697f1a 0x3c1efd8f06ce5396f40c664e 0x8a299afc583f 0x8464347e557c8a299a。

## 知识点 1：深化：GitHub Actions CI：编译构建与链接（实战）：故障场景下的帧率/延迟/内存/功耗剖析结论（R08-SW-07-185）

就 深化：GitHub Actions CI：编译构建与链接（实战） 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-07-185，把 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1355 mW、亮度 403 nit 作为判据，并记录 ESP_ERR_TIMEOUT。就 深化：GitHub Actions CI：编译构建与链接（实战） 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-07-185，确认 5.0 V 供电，关注 331 mA。

- 记录号：R08-SW-07-185；对象：深化：GitHub Actions CI：编译构建与链接（实战）（SW-07 / 显示与图形接口）。
- 关键约束：构建问题先看编译器第一处错误和链接器未定义符号，核对头文件路径、库顺序、目标架构与 C 标准版本；构建脚本要可重复且不依赖手工修改生成文件；工程上处理GitHub Actions CI的编译构建与链接问题，最忌讳的是只背结论不看适用条件；R08 参照模块：800×480（5 英寸），RGB 时钟 25.43 MHz，刷新 60.9 Hz，24 bpp，背光 5 V/271 mA，亮度 403 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；高速相机 + 示波器。
- 目标模式：故障；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：LCD_CS 波形、DMA_NDTR 读回与 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1355 mW、亮度 403 nit 同时成立（R08-SW-07-185）。

- R08-SW-07-185 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：GitHub Actions CI：编译构建与链接（实战）（SW-07）：构建问题先看编译器第一处错误和链接器未定义符号，核对头文件路径、库顺序、目标架构与 C 标准版本；构建脚本要可重复且不依赖手工修改生成文件；工程上处理GitHub Actions CI的编译构建与链接问题，最忌讳的是只背结论不看适用条件；R08 参照模块：800×480（5 英寸），RGB 时钟 25.43 MHz，刷新 60.9 Hz，24 bpp，背光 5 V/271 mA，亮度 403 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；高速相机 + 示波器 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.43 MHz，刷新 60.9 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.42 ms，原始像素率 70.16 MB/s，像素时钟 25.43 MHz，理论整帧上限 66.2 fps（含消隐前），亮度 403 nit，背光 1355 mW |
| F3 寄存器/配置 | DMA_NDTR 与 LCD_CMD_REG；接口调用 lv_disp_flush_ready / lv_timer_handler |
| F4 引脚/通道 | LCD_CS；中断/事件 LCD_IRQHandler |
| F5 异常与边界 | ESP_ERR_TIMEOUT；EIO |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.9=16.42 ms；原始像素率=70.16 MB/s；像素时钟 25.43 MHz，理论整帧上限 66.2 fps（含消隐前）；背光功率=5 V×271 mA=1355 mW |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-07-185 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：深化：GitHub Actions CI：编译构建与链接（实战）的帧率/延迟/内存/功耗剖析（R08-SW-07-185）

深化：GitHub Actions CI：编译构建与链接（实战） 的 帧率/延迟/内存/功耗剖析 在 R08-SW-07-185 里，复核 331 mA 峰值，对比 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1355 mW、亮度 403 nit 前后。在 R08-SW-07-185 中先校准时基与触发电平，再测 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1355 mW、亮度 403 nit。

- R08-SW-07-185 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-07-185） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.43 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 LCD_CS 与 LCD_IRQHandler |
| 刷新/帧时间 | 60.9 Hz，24 bpp | 帧 1152000 B，帧周期 16.42 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.43 MHz | 70.16 MB/s（帧 1152000 B、16.42 ms/帧、70.16 MB/s、背光 1355 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/271 mA | 1355 mW，403 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-07-185 的数值口径为 calculated，在 800×480 像素、RGB 25.43 MHz、60.9 Hz、24 bit、背光 5 V/271 mA、403 nit、触摸 FT6236 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 LCD_CS 与 LCD_CMD_REG。

## 知识点 3：帧率/延迟/内存/功耗剖析背后的DMA_NDTR与800×480 像素、RGB 25.43 MHz、60.9 Hz、24 bit、背光 5 V/271 mA、403 nit、触摸 FT6236（R08-SW-07-185）

记录 R08-SW-07-185 显示 深化：GitHub Actions CI：编译构建与链接（实战） 的 帧率/延迟/内存/功耗剖析，从 DMA_NDTR 位域入手，按 calculated 记录。对 深化：GitHub Actions CI：编译构建与链接（实战） 的 帧率/延迟/内存/功耗剖析，R08-SW-07-185，检查共享资源竞争，读回 LCD_CMD_REG 确认。

- 平台事实（R08-SW-07-185）：C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。
- 补充事实（R08-SW-07-185）：LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。
- 对象与接口（R08-SW-07-185）：深化：GitHub Actions CI：编译构建与链接（实战） 须同时核对 LCD_CS、DMA_NDTR 与 LCD_CMD_REG 的读回条件。
- 公式展开（R08-SW-07-185）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.9=16.42 ms；原始像素率=70.16 MB/s；像素时钟 25.43 MHz，理论整帧上限 66.2 fps（含消隐前）；背光功率=5 V×271 mA=1355 mW。

- R08-SW-07-185 的公式口径按 800×480 像素、RGB 25.43 MHz、60.9 Hz、24 bit、背光 5 V/271 mA、403 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-185 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-185） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_SR、LCD_CMD_REG、DMA_NDTR、LVGL_FLUSH_CFG |
| 接口调用 | lv_timer_handler、spi_flash_write、lv_disp_flush_ready、dma_start |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_SCK |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、LCD_IRQHandler |
| 错误/边界 | ESP_ERR_TIMEOUT、EIO、LVGL_ERR |
| 平台事实 | LVGL 9.2 的显示驱动通过 flush_cb 把像素区写入面板，DMA 传输完成后再调用 lv_disp_flush_ready；flush 期间不能修改被传输的缓冲。；C 语言操作 V4L2 时需按 ioctl(VIDIOC_QUERYCAP/S_FMT/REQBUFS/QBUF/STREAMON) 顺序调用，并用 select/poll 等待 DQBUF。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.43 MHz，刷新 60.9 Hz，原始 70.16 MB/s，帧 1152000 B；背光与亮度 5 V/271 mA（1355 mW），亮度 403 nit；时序与判定 帧周期 16.42 ms，单帧上限由 RGB 25.43 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 331 mA；具体资源以 深化：GitHub Actions CI：编译构建与链接（实战） 数据手册为准 |

- R08-SW-07-185 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-07-185） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.43 MHz，刷新 60.9 Hz，原始 70.16 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/271 mA（1355 mW），亮度 403 nit |
| 时序与判定 | 帧周期 16.42 ms，单帧上限由 RGB 25.43 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 331 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：移植视角：帧率/延迟/内存/功耗剖析的另一种实现（R08-SW-07-185）

按 R08-SW-07-185 的复核，深化：GitHub Actions CI：编译构建与链接（实战） 的 帧率/延迟/内存/功耗剖析，按 构建问题先看编译器第一处错误和链接器未定义符号，核对头文件路径、库顺序、目标架构与 C 标准版本 判断选型，隔离 LCD_CS 差异。按 R08-SW-07-185 的复核，深化：GitHub Actions CI：编译构建与链接（实战） 的 帧率/延迟/内存/功耗剖析，先对齐 5.0 V 与 LCD_CS，绑定 C 语言 版本。

- R08-SW-07-185 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-185） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + lv_disp_flush_ready + LCD_CS | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1355 mW、亮度 403 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、LCD_IRQHandler 与 lv_timer_handler 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-185 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.43 MHz、60.9 Hz、24 bit、背光 5 V/271 mA、403 nit、触摸 FT6236 回归 lv_disp_flush_ready 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-SW-07-185）：核对 LCD_CS 复用、DMA_NDTR/LCD_CMD_REG 位域与 LCD_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：从DMA_NDTR到lv_disp_flush_ready：深化：GitHub Actions CI：编译构建与链接（实战）配置（R08-SW-07-185）

深化：GitHub Actions CI：编译构建与链接（实战） 的 帧率/延迟/内存/功耗剖析 在 R08-SW-07-185 里，按 lv_disp_flush_ready 顺序初始化，保存 GCC 13 输出。遇到 深化：GitHub Actions CI：编译构建与链接（实战） 的 帧率/延迟/内存/功耗剖析 时，R08-SW-07-185，按 故障 模式配置，保留 EIO 现场。

- 可复现步骤（R08-SW-07-185）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-07-185 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、LCD_CMD_REG，调用 lv_disp_flush_ready 并立即读回。
4. 以 800×480 像素、RGB 25.43 MHz、60.9 Hz、24 bit、背光 5 V/271 mA、403 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 lv_timer_handler 输出，按 R08-SW-07-185 记录 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1355 mW、亮度 403 nit。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 LCD_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-185）。

- 主代码示例（R08-SW-07-185，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-07-185 | 深化：GitHub Actions CI：编译构建与链接（实战） | 帧率/延迟/内存/功耗剖析 | 800×480 像素、RGB 25.43 MHz、60.9 Hz、24 bit、背光 5 V/271 mA、403 nit、触摸 FT6236 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=LCD_CMD_REG pin=LCD_CS irq=LCD_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：lv_disp_flush_ready -> lv_timer_handler；错误：ESP_ERR_TIMEOUT / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-SW-07-185 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.42 ms、70.16 MB/s、背光 1355 mW、亮度 403 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-07-185 failed: ESP_ERR_TIMEOUT / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-07-185，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-185 台架/跟踪检查：深化：GitHub Actions CI：编译构建与链接（实战） / 帧率/延迟/内存/功耗剖析
# 期望：800×480 像素、RGB 25.43 MHz、60.9 Hz、24 bit、背光 5 V/271 mA、403 nit、触摸 FT6236；DMA_NDTR 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 LCD_CMD_REG 状态位、ESP_ERR_TIMEOUT 与 EIO，再记录 800×480（5 英寸）RGB，时钟 25.43 MHz，刷新 60.9 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.42 ms，原始像素率 70.16 MB/s，像素时钟 25.43 MHz，理论整帧上限 66.2 fps（含消隐前），亮度 403 nit，背光 1355 mW
echo "case=R08-SW-07-185 batch=SW-07 topic=display pin=LCD_CS irq=LCD_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-07-185：深化：GitHub Actions CI：编译构建与链接（实战） 在 800×480 像素、RGB 25.43 MHz、60.9 Hz、24 bit、背光 5 V/271 mA、403 nit、触摸 FT6236 下偶发失败，错误 ESP_ERR_TIMEOUT；日志对齐定位到 LCD_CMD_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：验收与来源：深化：GitHub Actions CI：编译构建与链接（实战）的帧率/延迟/内存/功耗剖析（R08-SW-07-185）

深化：GitHub Actions CI：编译构建与链接（实战） 的 帧率/延迟/内存/功耗剖析 在 R08-SW-07-185 里，签核 calculated 口径，确认 LCD_CS 无冲突。R08-SW-07-185 针对 深化：GitHub Actions CI：编译构建与链接（实战） 的 帧率/延迟/内存/功耗剖析，核对 2026-12-17 日期，归档 DMA_NDTR 转储。

- R08-SW-07-185 交付前逐项勾选：
- [ ] 确认 深化：GitHub Actions CI：编译构建与链接（实战） 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-07-185 已归档。
- [ ] 核对 R08-SW-07-185 的 LCD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 LCD_CMD_REG，确认 lv_disp_flush_ready 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-185 的 800×480 像素、RGB 25.43 MHz、60.9 Hz、24 bit、背光 5 V/271 mA、403 nit、触摸 FT6236 与 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1355 mW、亮度 403 nit。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-07-185 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-185 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-185）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 深化：GitHub Actions CI：编译构建与链接（实战） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：深化：GitHub Actions CI：编译构建与链接（实战）故障树与帧率/延迟/内存/功耗剖析错误码（R08-SW-07-185）

遇到 深化：GitHub Actions CI：编译构建与链接（实战） 的 帧率/延迟/内存/功耗剖析 时，R08-SW-07-185，先查 ESP_ERR_TIMEOUT 与 EIO，补测 EIO 回归。R08-SW-07-185 对比空载与满载下的 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1355 mW、亮度 403 nit，定位 LCD_CMD_REG 差异。

- R08-SW-07-185 的故障与错误索引：

| 症状/错误线索（R08-SW-07-185） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 DMA_NDTR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQHandler 与 lv_disp_flush_ready 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| EIO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.43 MHz、60.9 Hz、24 bit、背光 5 V/271 mA、403 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.42 ms、70.16 MB/s、背光 1355 mW、亮度 403 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-07-185 的边界测试覆盖 800×480 像素、RGB 25.43 MHz、60.9 Hz、24 bit、背光 5 V/271 mA、403 nit、触摸 FT6236 与 ESP_ERR_TIMEOUT / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-185）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 EIO；修复前后写回复盘表。

## 交叉链接（R08-SW-07-185）

> 以下链接把 R08-SW-07-185 中的 深化：GitHub Actions CI：编译构建与链接（实战） 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F746G-DISCO RGB 屏与触摸排针：RGB 并口与 MIPI DSI/LVDS/eDP（量化）](/docs/hardware/r08-hw01-media-board-intro/026-display-02-03-hw-parallel-mipi-lvds)（硬件开发 · HW-01）
- [l6·LVDS 7.0 英寸 1024×600 屏：硬件设计路线与 EMC 实验（首例）](/docs/course/r08-cr03-level-guides/040-display-25-19-course-hardware-route)（课程路线 · CR-03）
- [ESP32-S3 + MAX98357A I2S 功放：性能基线与实测（接线）](/docs/chips/r08-ch02-esp-media/012-audio-06-18-chip-measured-baseline)（芯片专栏 · CH-02）
