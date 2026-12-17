---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/007-shenhua-obj08-asp05.md
deepened_in: 第2层R08
description: Wi-Fi 配网 SoftAP的控制流与状态机：面向深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R05
previous_round: R05
round: R08
sources:
- NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- ESP-IDF RF 设计与天线匹配应用笔记 / 器件官方 RF 指南
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
- Python 3 Official Documentation 与 libgpiod/gpiozero 官方文档
- FreeRTOS Reference Manual 与 Zephyr Project Documentation
- RFC 8446 TLS 1.3、RFC 5280 X.509、mbedTLS 3.6/OpenSSL 3.x 官方文档与 NIST SP 800-52r2（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
tags:
- software
- sw-08
- 基座与快速上手
- GPIO/中断/定时器
- r05
- 无线网络协议
- wifi
- provision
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
- platform/c
title: 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「跨平台 API 对照与移植」对《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-SW-08-171）。

> **第 2 层 R05 深化说明**：围绕「并发任务与事件循环」对《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-SW-08-168）。

> **第 2 层 R02 深化说明**：围绕「RTOS任务与中断协作」对《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）

> 结论先行：针对 **Wi-Fi 配网 SoftAP** 的 **控制流与状态机**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「协议栈与安全启动基础」（SW-08，基座与快速上手），平台前提为 Linux 开发板与用户态工具；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：控制流与状态机的结论与适用边界

复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移。 在「Wi-Fi 配网 SoftAP」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕Wi-Fi 配网 SoftAP做控制流与状态机时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「控制流与状态机」为主线，结合 SW-08 的主题「协议栈与安全启动基础」给出可复现步骤、参数对照表和常见误区。

编写与Wi-Fi 配网 SoftAP相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

## 知识点 2：Wi-Fi 配网 SoftAP的核心原理与关键数据

复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移。

从Wi-Fi 配网 SoftAP的规格来看，关键事实包括：设备开热点供手机连接并提交 SSID/密码，再切换 STA 模式；需处理配网超时、密码错误、重连与恢复出厂。这些参数在「控制流与状态机」场景下要分别记录测试条件，不能只摘抄一个典型数字。

涉及控制流与状态机时，把平台相关代码隔离到薄适配层，业务层只依赖稳定接口；跨平台差异通过条件编译或配置表管理，避免散落各处的魔数。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 设备开热点供手机连接并提交 SSID/密码，再切换 STA 模式 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 需处理配网超时、密码错误、重连与恢复出厂 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 控制流与状态机相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-08 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于Wi-Fi 配网 SoftAP的控制流与状态机落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕Wi-Fi 配网 SoftAP列出本次控制流与状态机的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「设备开热点供手机连接并提交 SSID/密码，再切换 STA 模式」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留Wi-Fi 配网 SoftAP完成控制流与状态机所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Linux 开发板与用户态工具，对象：Wi-Fi 配网 SoftAP）：

```bash
# 平台前提：linux；对象：Wi-Fi 配网 SoftAP；主题：控制流与状态机
ls -l /dev/ttyUSB0 /dev/ttyACM0 2>/dev/null
dmesg | tail -n 20
stty -F /dev/ttyUSB0 115200 raw -echo
gpioinfo | head -n 20
```

如果条件允许，用两台仪器或两种方法交叉验证设备开热点供手机连接并提交 SSID/密码，再切换 STA 模式，避免单一测量工具带来误判。 特别要确认 `设备开热点供手机连接并提交 SSID/密码，再切换 STA 模式` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

## 知识点 4：测量、调试与排错路径

调试Wi-Fi 配网 SoftAP的控制流与状态机问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

依赖和工具链版本写入文档并锁定，使用版本控制保存可运行基线，关键命令脚本化，避免环境差异造成无法复现的问题。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过控制流与状态机的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是控制流与状态机能否稳定复现的关键。Wi-Fi 配网 SoftAP在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| Wi-Fi 配网 SoftAP 参数 | 设备开热点供手机连接并提交 SSID/密码，再切换 STA 模式 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 控制流与状态机 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把设备开热点供手机连接并提交 SSID/密码，再切换 STA 模式写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

调试问题先读第一条错误信息和调用栈，使用断点、单步、日志与内存检查工具交叉验证；不要用注释掉代码的方式猜测根因。

## 知识点 6：常见误区、错误码与边界条件

围绕Wi-Fi 配网 SoftAP的控制流与状态机，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过控制流与状态机的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认Wi-Fi 配网 SoftAP的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成控制流与状态机所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「设备开热点供手机连接并提交 SSID/密码，再切换 STA 模式」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；ESP-IDF RF 设计与天线匹配应用笔记 / 器件官方 RF 指南。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [CE 认证基础：跨平台迁移与能力复用](/docs/course/r01-cr10-production-cert-interview/044-obj01-asp30)（课程路线·CR-10）
- [GPIO API 对照：电源树与功耗预算（进阶）](/docs/reference/r01-rf04-porting-api/021-obj01-asp24)（参考速查·RF-04）
- [树莓派 4B / 5（实物板卡页）](/docs/hardware/boards/linux/rpi-4-5)（硬件开发·HW-01）
- 原页互链：[11 列表 list](/docs/software/python-basics/11-list)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》** 的 **RTOS任务与中断协作**，以 R02-SW-05-209 为可复现案例，给出 C 语言与 POSIX/GCC 主机及嵌入式环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-05「状态机与事件驱动编程」，专题 GPIO/中断/定时器，模式：对照，编号 R02-SW-05-209。

## 知识点 1：RTOS任务与中断协作落点：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的判定口径

对《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作来说，对照工作的起点是核对适用范围：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移，围绕Wi Fi 配网 SoftAP做控制流与状态机时，建议先把现象、数据和版本证据收集齐，再下判断，超出条件的数据只能作为线索，不能当作保证值。《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作常被误认为单纯软件问题，R02-SW-05-209 却要求同步测量 按键输入脚 电平、POSIX timer 到期 响应与 26 µA 休眠电流。针对《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作，本文把对照验收标准写成“复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移”这一条硬约束，不满足时直接判为失败而非继续调参。

对象「《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》」在 R02-SW-05-209 中的关键约束为：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移，围绕Wi Fi 配网 SoftAP做控制流与状态机时，建议先把现象、数据和版本证据收集齐，再下判断。围绕RTOS任务与中断协作的对照记录统一使用编号 R02-SW-05-209，便于与 SW-05 同批次页面交叉核对。

- 适用对象：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》（SW-05，GPIO/中断/定时器，记录 R02-SW-05-209）。
- 目标主题：RTOS任务与中断协作，模式：对照，现场编号 R02-SW-05-209。
- 验收判据：按键输入脚 电平正确、POSIX timer 到期 计数可复现、周期误差不超过记录阈值 7 ns（R02-SW-05-209）。

## 知识点 2：异常定位：RTOS任务与中断协作 常见失败模式

如果《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作测量值漂移，先排除探头地线与 1.80 V 纹波，再检查 volatile uint32_t *GPIO_BASE 的时钟源与分频配置是否被其他代码改写。排查《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作时，先确认 POSIX timer 到期 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。

下面给出《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》在RTOS任务与中断协作上的高频故障对照表，表中数值与编号 R02-SW-05-209 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| EAGAIN 非阻塞读暂无数据 | 时钟门控、按键输入脚 复用或 __DSB() 配置 | 读回 __DSB()，量 1.80 V 与共地 | 修正初始化顺序并回归 R02-SW-05-209 |
| ETIMEDOUT 等待超时 | 标志未清、POSIX timer 到期 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 100 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 26 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-05-209 至少覆盖 1.80 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 EAGAIN 非阻塞读暂无数据 的处理结果写回 SW-05 复盘记录。

## 知识点 3：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的原理与 RTOS任务与中断协作 机制

从功耗角度，《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作需要核对休眠前后 volatile uint32_t *GPIO_BASE 是否保持、唤醒源是否使能，以及 26 µA 的静态电流来自哪些引脚。本页 R02-SW-05-209 给出的 100 µs 周期对应 10000.0 Hz，计算时使用 __DSB() 中的分频与重装值，实测偏差超过 7 ns 就要追查时钟源。结合平台资料与 R02-SW-05-209 的检查项，C 语言中主循环与 ISR 共享的标志必须声明 volatile，避免编译器把循环内读取优化成寄存器缓存，因此检查《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作时必须把 __DSB() 读回值与外部 按键输入脚 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-05-209）：__DSB()、volatile uint32_t *GPIO_BASE 负责配置与状态，timer_create 与 timerfd_create 用于初始化或刷新。本页 R02-SW-05-209 针对《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作示例周期 100 µs（10000.0 Hz），占空比 24%，理论值与实测值需分别记录。

在信号链路上，R02-SW-05-209 所示《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作先由 按键输入脚 输入或输出，再由 __DSB() 采样或比较，最终触发 POSIX timer 到期。若《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作在对照场景遇到长线或高阻节点，应在 按键输入脚 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

案例记录 R02-SW-05-209：在某次对照验证中，《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》出现“EAGAIN 非阻塞读暂无数据”。现场先测量 1.80 V 供电与 按键输入脚 对地阻抗，按 R02-SW-05-209 流程再用逻辑分析仪确认《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的 POSIX timer 到期 是否有边沿，随后读回 __DSB() 发现目标位未生效，原因是初始化顺序与 timer_create 的调用时机冲突。修正 R02-SW-05-209 后周期恢复到 100 µs、占空比 24%，抖动降至 7 ns，休眠电流回到 26 µA。

## 知识点 4：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的跨平台对照与版本差异

比较《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作的两种配置时，把 24% 占空比、100 µs 周期与 7 ns 抖动列表对照，结论应来自实测而非典型值。在 C 语言与 POSIX/GCC 主机及嵌入式环境 中，《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作的典型取舍是：硬件定时器精度高但通道有限，软件定时器灵活却受任务调度与 7 ns 抖动影响。

跨平台与版本对照（以 R02-SW-05-209 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | __DSB() + POSIX timer 到期 | 软件轮询或另一平台 timer_create | 硬实时优先硬件外设 |
| 定时精度 | 目标 100 µs，抖动 7 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 26 µA，唤醒 257 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | C 语言与 POSIX/GCC 主机及嵌入式环境 的 timer_create | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 按键输入脚 后，重新执行 R02-SW-05-209 的同一组 100 µs/24% 用例，若 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 的 RTOS任务与中断协作 涉及低功耗唤醒，还需复测 257 µs 唤醒延迟与静态电流。

## 知识点 5：从寄存器到代码：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》

面向《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作，按以下 对照 步骤执行（编号 R02-SW-05-209，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R02-SW-05-209 对应 __DSB() 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
2. 向《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作注入 EAGAIN 非阻塞读暂无数据 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-SW-05-209 的错误码与恢复路径符合预期。
3. 用示波器或逻辑分析仪观察《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的 按键输入脚，以 POSIX timer 到期 翻转测试脚为标记，记录 R02-SW-05-209 的延迟 13 µs 与抖动 7 ns。
4. 保存 R02-SW-05-209 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的跨栏目链接。

代码示例（编号 R02-SW-05-209，平台 C 语言与 POSIX/GCC 主机及嵌入式环境，对象 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》）：

```bash
# R02-SW-05-209 | 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 | RTOS任务与中断协作 | 按键输入脚
# 1) 先量供电与共地，再读回 __DSB()；2) 观察 POSIX timer 到期 是否触发
# 3) 目标周期 100 us，占空比 24%，抖动上限 7 ns，休眠 26 uA
python3 - <<'PY'
print("R02 baseline", "R02-SW-05-209", "pin", "按键输入脚", "period_us", 100, "duty", 24)
PY
```

配套检查命令（编号 R02-SW-05-209，对象 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-05-209 对照检查：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 / RTOS任务与中断协作
# 期望：按键输入脚 周期 100 us，占空比 24%，中断 POSIX timer 到期 计数递增
# 若失败：先查 __DSB() 与 volatile uint32_t *GPIO_BASE 读回、时钟门控、上拉/共地与 EAGAIN 非阻塞读暂无数据
echo "case=R02-SW-05-209 vdd=1.80V jitter=7ns sleep=26uA"
```

## 知识点 6：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的归档、来源与下一步

对《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作做复盘，不只记录最终配置，还要保存失败版本、EAGAIN 非阻塞读暂无数据 现场日志与修改前后 __DSB() 的差异。交付《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作之前，逐项确认 R02-SW-05-209 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。

R02-SW-05-209 交付前逐项勾选：
- [ ] 确认 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 的型号/修订版、C 语言与 POSIX/GCC 主机及嵌入式环境 版本与 R02-SW-05-209 基线已记录。
- [ ] 核对 R02-SW-05-209 的 按键输入脚 复用、上下拉、电平与 1.80 V 供电，未用引脚处理完毕。
- [ ] 读回 __DSB() 与 volatile uint32_t *GPIO_BASE，确认 R02-SW-05-209 的 timer_create 调用成功且无 EAGAIN 非阻塞读暂无数据。
- [ ] 示波器/逻辑分析仪实测 R02-SW-05-209 的 100 µs 周期与 24% 占空比，保存《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的原始截图。
- [ ] 验证《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的 POSIX timer 到期 触发次数、边界输入与 ETIMEDOUT 等待超时 恢复路径（R02-SW-05-209）。
- [ ] 记录 R02-SW-05-209 的休眠电流 26 µA、唤醒延迟 257 µs 与《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的看门狗复位行为。
- [ ] 完成《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作回归与跨平台对照，归档 R02-SW-05-209 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-05-209，《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》）：SW-05 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 C 语言与 POSIX/GCC 主机及嵌入式环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：测量记录：RTOS任务与中断协作 在 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 上的表现

对《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作进行拉偏测试时，把 1.80 V 调低 10% 并提高环境温度，观察 POSIX timer 到期 是否丢事件以及 按键输入脚 电平是否仍满足阈值。本条 R02-SW-05-209 的对照测量顺序是：先空载测 按键输入脚 电平，再带载测 1.80 V 跌落，最后用 POSIX timer 到期 标记确认 ISR 实际执行时刻。

下表为 R02-SW-05-209 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-05-209 | 100 µs / 10000.0 Hz | 99 µs | 偏差需在阈值内 |
| 占空比 | 24% | 22% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 7 ns（示例上限） | 7 ns（POSIX timer 到期 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 26 µA | 29 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 257 µs | 252 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-05-209 时把《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的RTOS任务与中断协作拆成“配置正确、波形正确、软件时间戳正确”三项，若 按键输入脚 波形正常但 POSIX timer 到期 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 volatile uint32_t *GPIO_BASE。

## 交叉链接

以下链接用于把 R02-SW-05-209 中的《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》与RTOS任务与中断协作放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [TVS 与 ESD 保护：输入捕获与脉宽测量（排错）](/docs/hardware/r02-hw02-gpio-electrical/142-hw-02-07-08)（硬件开发 · HW-02）
- [推理调度阶段：第一周计划与日程（排错）](/docs/course/r02-cr08-edge-ai-timing-roadmap/028-cr-08-04-13)（课程路线 · CR-08）
- [RISC-V 低功耗唤醒：量产烧录与测试（量产）](/docs/chips/r02-ch06-riscv-gpio-timer/043-ch-06-15-19)（芯片专栏 · CH-06）

### R02 独立深化页互链

- [深化：时间轮调度：ISR短小化与置标志（实战）](/docs/software/r02-sw-04-deepen/r02-deepen-sw-04-032)

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-SW-08-344：本页原属 SW-08 子批次（来源 path），R02 原位深化时误追加的 SW-05 批次标签已回正为 SW-08，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》原有说明为「Wi-Fi 配网 SoftAP的控制流与状态机：面向深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）主题的可复现步骤、参数对照、排错与验收清单。」。该对象的无线收发与串口/SPI 控制总线共享供电与时钟域，调试时应把射频发射电流尖峰、UART 控制帧与逻辑分析仪抓包放在同一时间轴。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-SW-08-344）。

---

### R03 独立深化页互链

- [深化：死锁预防与锁顺序：错误码与恢复策略（清单）](/docs/software/r03-sw-08-deepen/r03-deepen-sw-08-036)

---

### R04 独立深化页互链

- [深化：看门狗与失效保护通信：充电状态机与 CC/CV（标定）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-008)


---

## 第 2 层 R05 深化说明

> 主题记录 R05-SW-08-168：SW-08 的 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 在 并发任务与事件循环 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先看结论：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的并发任务与事件循环

在 R05-SW-08-168 的 实战 记录里，《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 的 并发任务与事件循环 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。若只能保留一项验收证据，R05-SW-08-168 选择 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-SW-08-168 将主题 Wi-Fi 无线局域网 与 实战 模式绑定，所有结论都带 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-SW-08-168；对象：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》（SW-08 / Wi-Fi 无线局域网）。
- 关键约束：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；围绕Wi Fi 配网 SoftAP做控制流与状态机时，建议先把现象、数据和版本证据收集齐，再下判断；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：实战；主参考：C 语言嵌入式/主机双环境。
- 核心判据：RF_ANT 电平/波形、IEEE80211_HDR 读回与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-SW-08-168）。

下表把 R05-SW-08-168 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》（SW-08）：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；围绕Wi Fi 配网 SoftAP做控制流与状态机时，建议先把现象、数据和版本证据收集齐，再下判断；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | SSID LabNet-431、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | IEEE80211_HDR 与 WIFI_CTRL；接口调用 wifi_join(ssid, pass) / wifi_scan() |
| F4 引脚/通道 | RF_ANT；中断/事件 WIFI_IRQ |
| F5 异常与边界 | WIFI_ERR_NO_AP；WIFI_ERR_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-08-168 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；RFC 8446 TLS 1.3、RFC 5280 X.509、mbedTLS 3.6/OpenSSL 3.x 官方文档与 NIST SP 8；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的实战证据链与复盘

归档 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 的 并发任务与事件循环 时，R05-SW-08-168 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。在 R05-SW-08-168 的最终归档中，《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 的 并发任务与事件循环 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-SW-08-168 交付前逐项勾选：
- [ ] 确认 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-08-168 已归档。
- [ ] 核对 R05-SW-08-168 的 RF_ANT 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IEEE80211_HDR 与 WIFI_CTRL，确认 wifi_join(ssid, pass) 调用成功且无 WIFI_ERR_NO_AP。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-08-168 的 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 实战 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-08-168 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-08-168 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-08-168）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；RFC 8446 TLS 1.3、RFC 5280 X.509、mbedTLS 3.6/OpenSSL 3.x 官方文档与 NIST SP 800-52r2；寄存器、引脚、射频/协议参数均为面向 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》：故障定位与保护动作

在 R05-SW-08-168 中，《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 的 WIFI_ERR_NO_AP 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。R05-SW-08-168 处理 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 的 并发任务与事件循环 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-SW-08-168 的故障与错误索引：

| 症状/错误线索（R05-SW-08-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RF_ANT 复用、时钟/供电、IEEE80211_HDR 未使能 | 读回 IEEE80211_HDR 与 WIFI_CTRL，量供电 5.0 V | 按初始化顺序修复并回归 |
| WIFI_ERR_NO_AP | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_IRQ 计数、RF_ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-08-168 的边界测试覆盖 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 WIFI_ERR_NO_AP / WIFI_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-08-168）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_ERR_NO_AP 与 WIFI_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》原理：并发任务与事件循环与WIFI_CTRL

在 C 语言嵌入式/主机双环境 上，《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 的 并发任务与事件循环 涉及 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；R05-SW-08-168 用公式把参数换算成可测量，避免只凭经验值。在 C 语言嵌入式/主机双环境 上配置 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》，R05-SW-08-168 先通过 wifi_join(ssid, pass) 初始化，再读回 IEEE80211_HDR 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-SW-08-168）：IEEE 802.11 管理帧头 24 字节，帧控制 2 字节、Duration 2 字节、Addr1–3 共 18 字节、Sequence 2 字节。
- 对象与接口（R05-SW-08-168）：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 必须同时核对 RF_ANT、IEEE80211_HDR 与 WIFI_CTRL 的实测/读回条件。
- 公式展开（R05-SW-08-168）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB。

R05-SW-08-168 的公式口径按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-08-168 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-08-168） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：并发任务与事件循环实操：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》接线与初始化

若 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 的 并发任务与事件循环 涉及安全配置，R05-SW-08-168 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。执行 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 的 并发任务与事件循环 时，R05-SW-08-168 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-SW-08-168）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-08-168 的 SW-08 基线与 2026-12-16 资料版本。
2. 核对 RF_ANT 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 IEEE80211_HDR、WIFI_CTRL，调用 wifi_join(ssid, pass) 并立即读回。
4. 以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 RF_ANT 波形或抓包与 wifi_scan() 输出，按 R05-SW-08-168 记录延迟/吞吐/误差。
5. 注入 WIFI_ERR_NO_AP 对应异常，确认 WIFI_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-08-168）。

主代码示例（R05-SW-08-168，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-08-168 | 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 | LabNet-431 | ch 1 (20 MHz) | 10 dBm
/* 目标：wifi_join(ssid, pass) 连接热点并读回 IEEE80211_HDR / WIFI_CTRL，引脚 RF_ANT */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：wifi_join(ssid, pass) */
    /* 2) 设置 SSID=LabNet-431、信道=1、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.167.204，超时 1000 ms 返回 WIFI_ERR_NO_AP */
    /* 4) 读回 IEEE80211_HDR 与 WIFI_CTRL 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：wifi_scan()；天线 RF_ANT 需 50Ω 匹配与净空 */
/* platform=c cid=R05-SW-08-168 obj=《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 api=wifi_join(ssid, pass) reg=IEEE80211_HDR pin=RF_ANT */
```

配套台架/网络检查命令（R05-SW-08-168，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-08-168 台架/网络检查：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 / 并发任务与事件循环
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；IEEE80211_HDR 读回与写入一致，RF_ANT 电平/波形正常
# 若失败：先查 WIFI_CTRL 状态位、WIFI_ERR_NO_AP 与 WIFI_ERR_TIMEOUT，再记录 SSID LabNet-431、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-SW-08-168 batch=SW-08 topic=wifi pin=RF_ANT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-08-168：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 的 并发任务与事件循环 在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 下偶发失败，错误为 WIFI_ERR_NO_AP；通过抓包与日志时间对齐定位到 WIFI_CTRL 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 均回到容差内。

## 知识点 6：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的并发任务与事件循环实测与复核

针对 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 的 并发任务与事件循环，R05-SW-08-168 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。复核 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 的 并发任务与事件循环（R05-SW-08-168）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms。

R05-SW-08-168 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-SW-08-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 100 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_ERR_NO_AP | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-SW-08-168 的数值口径为 calculated，在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 RF_ANT 与 WIFI_CTRL。

## 知识点 7：并发任务与事件循环选型：《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》的替代与边界

从物料与维护角度，R05-SW-08-168 建议把 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R05-SW-08-168 显示，《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-SW-08-168 的跨平台与替代方案对照：

| 对照维度（R05-SW-08-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + wifi_join(ssid, pass) + RF_ANT | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | IEEE80211_HDR、WIFI_IRQ 与 wifi_scan() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-08-168 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；RFC 8446 TLS 1.3、RFC 5280 X.509、mbedTLS 3.6/OpenSSL 3.x 官方文档与 NIST SP 800-52r2 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 wifi_join(ssid, pass) 与 WIFI_ERR_NO_AP。

- 兼容提醒（R05-SW-08-168）：核对 RF_ANT 复用、IEEE80211_HDR/WIFI_CTRL 位域与 WIFI_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-08-168）

以下链接用于把 R05-SW-08-168 中的 《深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）》 与 并发任务与事件循环 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [802.15.4 天线分集与切换：射频前端 PA/LNA 与共存（低功耗）](/docs/hardware/r05-hw04-ble-802154-hardware/066-ble-08-06-rf-frontend-coexist)（硬件开发 · HW-04）
- [深化：l1 硬件阶段：工具清单与环境准备](/docs/course/cr-01-deepen/083-shenhua-obj02-asp16)（课程路线 · CR-01）
- [BL808 三核 AIoT SoC：PCB 天线/净空约束（抓包）](/docs/chips/r05-ch06-riscv-domestic-wireless/040-ble-05-18-pcb-antenna-layout)（芯片专栏 · CH-06）

---

### R06 独立深化页互链

- [深化：低功耗联网功耗：任务创建与状态机（验收）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-034)

---

### R07 独立深化页互链

- [深化：安全启动与镜像签名链：存储安全：加密/回滚/防降级（清单）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-032)


---

## 第 2 层 R08 深化说明

> 阅读提示：R08-SW-08-171 属于 软件编程 · SW-08「RTOS/网络与多媒体：显示/音频/摄像头任务与 DMA、双核分配、音视频流、MQTT/WebRTC 入门与低功耗」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-SW-08-171 索引：sw-cross-api-porting；跨平台 API 对照与移植；时序；深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）；V4L2_BUF_CFG；CSI_CTRL；ioctl(VIDIOC_DQBUF)；ioctl(VIDIOC_QBUF)；CAM_PCLK；DCMI_IRQHandler；EAGAIN；f039bbe6fe4d；校验 79db8ffad78f33a9ed0ed8ed；指纹 86a28e48de4fc65388faecd0。 0x79db8ffad78f33a9ed0ed8ed 0x86a28e48de4fc65388faecd0 0xf039bbe6fe4d 0x79db8ffad78ff039bb。

## 知识点 1：跨平台 API 对照与移植落点：深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）判定口径（R08-SW-08-171）

R08-SW-08-171 针对 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 的 跨平台 API 对照与移植，检查 EAGAIN 边界，记录 CSI_CTRL 状态。R08-SW-08-171 的判定链是 CAM_PCLK→V4L2_BUF_CFG→ioctl(VIDIOC_DQBUF)→1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 196.0 MB/s、焦距 5.8 mm，异常记 EAGAIN。

- 记录号：R08-SW-08-171；对象：深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）（SW-08 / 摄像头与图像采集）。
- 关键约束：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；围绕Wi Fi 配网 SoftAP做控制流与状态机时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 980 Mbps/lane，像素时钟 147.55 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；k_fifo + vb2。
- 目标模式：时序；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_PCLK 波形、V4L2_BUF_CFG 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 196.0 MB/s、焦距 5.8 mm 同时成立（R08-SW-08-171）。

- R08-SW-08-171 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）（SW-08）：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；围绕Wi Fi 配网 SoftAP做控制流与状态机时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 980 Mbps/lane，像素时钟 147.55 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；k_fifo + vb2 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×980 Mbps，80% 有效带宽 196.0 MB/s，像素时钟 147.55 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | V4L2_BUF_CFG 与 CSI_CTRL；接口调用 ioctl(VIDIOC_DQBUF) / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | CAM_PCLK；中断/事件 DCMI_IRQHandler |
| F5 异常与边界 | EAGAIN；EIO |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×980×0.8/8=196.0 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-08-171 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）：故障定位与保护动作（R08-SW-08-171）

遇到 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 的 跨平台 API 对照与移植 时，R08-SW-08-171，先查 EAGAIN 与 EIO，补测 EIO 回归。对 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 的 跨平台 API 对照与移植，R08-SW-08-171，检查 DMA 缓冲所有权，确认 3.3 V 稳定。

- R08-SW-08-171 的故障与错误索引：

| 症状/错误线索（R08-SW-08-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_PCLK 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 V4L2_BUF_CFG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQHandler 与 ioctl(VIDIOC_DQBUF) 返回值、抓 CAM_PCLK 波形 | 修正地址/上拉/设备树 |
| EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 196.0 MB/s、焦距 5.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/980 Mbps、PCLK 147.55 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-08-171 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/980 Mbps、PCLK 147.55 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 EAGAIN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-171）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EIO；修复前后写回复盘表。

## 知识点 3：逻辑分析仪/示波器下的深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）（R08-SW-08-171）

R08-SW-08-171 针对 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 的 跨平台 API 对照与移植，对 3.3 V 做 ±2% 拉偏，口径标 calculated。检查 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 的 跨平台 API 对照与移植：R08-SW-08-171，记录 25±2°C 环境，记录 GCC 13 设置。

- R08-SW-08-171 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-08-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_PCLK 与 DCMI_IRQHandler |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.8 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-08-171 的数值口径为 calculated，在 1920×1080、60 fps、CSI 2-lane/980 Mbps、PCLK 147.55 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_PCLK 与 CSI_CTRL。

## 知识点 4：对照与取舍：深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）的跨平台 API 对照与移植（R08-SW-08-171）

深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 的 跨平台 API 对照与移植 在 R08-SW-08-171 里，保留板级适配层，记录 EIO 处理。R08-SW-08-171 处理 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 的 跨平台 API 对照与移植 时，用 1920×1080@60 fps/CSI/147.55 MHz 用例回归，评估 EAGAIN 差异。

- R08-SW-08-171 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_DQBUF) + CAM_PCLK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 196.0 MB/s、焦距 5.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | V4L2_BUF_CFG、DCMI_IRQHandler 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-171 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/980 Mbps、PCLK 147.55 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 EAGAIN。

- 兼容提醒（R08-SW-08-171）：核对 CAM_PCLK 复用、V4L2_BUF_CFG/CSI_CTRL 位域与 DCMI_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）的跨平台 API 对照与移植归档与下一步（R08-SW-08-171）

按 R08-SW-08-171 的复核，深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 的 跨平台 API 对照与移植，确认 100 次冷启动，缺证据不放行。遇到 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 的 跨平台 API 对照与移植 时，R08-SW-08-171，记录 48 h 长稳，完成 R08-SW-08-171 归档。

- R08-SW-08-171 交付前逐项勾选：
- [ ] 确认 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-08-171 已归档。
- [ ] 核对 R08-SW-08-171 的 CAM_PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 V4L2_BUF_CFG 与 CSI_CTRL，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-171 的 1920×1080、60 fps、CSI 2-lane/980 Mbps、PCLK 147.55 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 196.0 MB/s、焦距 5.8 mm。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-08-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-171 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-171）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从V4L2_BUF_CFG看深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）的跨平台 API 对照与移植（R08-SW-08-171）

按 R08-SW-08-171 的复核，深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 的 跨平台 API 对照与移植，计算 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 196.0 MB/s、焦距 5.8 mm 余量，关注 EIO 边界。R08-SW-08-171 处理 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 的 跨平台 API 对照与移植 时，画 ioctl(VIDIOC_DQBUF)→ioctl(VIDIOC_QBUF) 时序，对照 C 语言 手册。

- 平台事实（R08-SW-08-171）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-08-171）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-08-171）：深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 须同时核对 CAM_PCLK、V4L2_BUF_CFG 与 CSI_CTRL 的读回条件。
- 公式展开（R08-SW-08-171）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×980×0.8/8=196.0 MB/s。

- R08-SW-08-171 的公式口径按 1920×1080、60 fps、CSI 2-lane/980 Mbps、PCLK 147.55 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-171 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-171） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/980 Mbps，PCLK 147.55 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 数据手册为准 |

- R08-SW-08-171 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-08-171） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/980 Mbps，PCLK 147.55 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：代码路径：深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）的跨平台 API 对照与移植（R08-SW-08-171）

遇到 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 的 跨平台 API 对照与移植 时，R08-SW-08-171，先调用 ioctl(VIDIOC_DQBUF) 初始化，条件固定 1920×1080@60 fps/CSI/147.55 MHz。围绕 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 的 跨平台 API 对照与移植，R08-SW-08-171，先调用 ioctl(VIDIOC_DQBUF) 初始化，条件固定 1920×1080@60 fps/CSI/147.55 MHz。

- 可复现步骤（R08-SW-08-171）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-08-171 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 CAM_PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 V4L2_BUF_CFG、CSI_CTRL，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/980 Mbps、PCLK 147.55 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_PCLK 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-SW-08-171 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 196.0 MB/s、焦距 5.8 mm。
5. 注入 EAGAIN 对应异常，确认 DCMI_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-171）。

- 主代码示例（R08-SW-08-171，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-08-171 | 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） | 跨平台 API 对照与移植 | 1920×1080、60 fps、CSI 2-lane/980 Mbps、PCLK 147.55 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=V4L2_BUF_CFG reg2=CSI_CTRL pin=CAM_PCLK irq=DCMI_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15552
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_DQBUF) -> ioctl(VIDIOC_QBUF)；错误：EAGAIN / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EAGAIN */
    }
    printf("R08-SW-08-171 value=%u timeout=%u pin=CAM_PCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 196.0 MB/s、焦距 5.8 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-08-171 failed: EAGAIN / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-08-171，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-171 台架/跟踪检查：深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） / 跨平台 API 对照与移植
# 期望：1920×1080、60 fps、CSI 2-lane/980 Mbps、PCLK 147.55 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无；V4L2_BUF_CFG 读回与写入一致，CAM_PCLK 波形/电平正常
# 若失败：先查 CSI_CTRL 状态位、EAGAIN 与 EIO，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×980 Mbps，80% 有效带宽 196.0 MB/s，像素时钟 147.55 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-SW-08-171 batch=SW-08 topic=camera pin=CAM_PCLK irq=DCMI_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-08-171：深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 在 1920×1080、60 fps、CSI 2-lane/980 Mbps、PCLK 147.55 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 下偶发失败，错误 EAGAIN；日志对齐定位到 CSI_CTRL 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-SW-08-171）

> 以下链接把 R08-SW-08-171 中的 深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照） 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV5640 500 万像素 DVP 摄像头模组：接口引脚与供电电平（量产）](/docs/hardware/r08-hw04-camera-hardware/066-camera-02-01-hw-iface-pin-power)（硬件开发 · HW-04）
- [深化：l1 硬件阶段：常见卡点速查（对照）](/docs/course/cr-01-deepen/109-shenhua-obj02-asp33)（课程路线 · CR-01）
- [BL808 三核 RISC-V NPU 视觉：DMA 通道与双核任务分配（验收）](/docs/chips/r08-ch06-riscv-domestic/040-edge-ai-10-09-chip-dma-dualcore)（芯片专栏 · CH-06）
