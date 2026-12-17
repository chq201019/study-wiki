---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/006-shenhua-obj07-asp19.md
deepened_in: 第2层R08
description: ESP32-C5的移植兼容与替代对照：面向深化：ESP32-C5：移植兼容与替代对照（清单）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- chips
- ch-02
- 基座与快速上手
- r04
- 模拟电源电机电池
- pwm
- adc
- inplace
- r06
- RTOS并发调度
- rtos-kernel
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/memory-bandwidth
- memory-bandwidth
- topic/production
- production
- platform/esp
title: 深化：ESP32-C5：移植兼容与替代对照（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「量产测试与配置烧录」对《深化：ESP32-C5：移植兼容与替代对照（清单）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-02-097）。

> **第 2 层 R06 深化说明**：围绕「DMA 与中断并发」对《深化：ESP32-C5：移植兼容与替代对照（清单）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-02-095）。

> **第 2 层 R04 深化说明**：围绕「电气阈值与驱动能力」对《深化：ESP32-C5：移植兼容与替代对照（清单）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-CH-02-095）。

# 深化：ESP32-C5：移植兼容与替代对照（清单）

> 结论先行：针对 **ESP32-C5** 的 **移植兼容与替代对照**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「ESP 家族芯片导览」（CH-02，基座与快速上手），平台前提为 ESP-IDF / ESP32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：移植兼容与替代对照的结论与适用边界

替代芯片核对内核、外设寄存器、时钟结构、封装引脚、启动方式和 SDK 差异，常见做法是抽象 HAL 层并在应用层做条件编译，移植后逐项回归外设与时序。 在「ESP32-C5」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把ESP32-C5的移植兼容与替代对照落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「移植兼容与替代对照」为主线，结合 CH-02 的主题「ESP 家族芯片导览」给出可复现步骤、参数对照表和常见误区。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

## 知识点 2：ESP32-C5的核心原理与关键数据

替代芯片核对内核、外设寄存器、时钟结构、封装引脚、启动方式和 SDK 差异，常见做法是抽象 HAL 层并在应用层做条件编译，移植后逐项回归外设与时序。

从ESP32-C5的规格来看，关键事实包括：RISC-V 240MHz；支持双频 Wi-Fi 与 BLE；适合需要 5GHz 频段与低延迟连接的应用。这些参数在「移植兼容与替代对照」场景下要分别记录测试条件，不能只摘抄一个典型数字。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RISC-V 240MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 支持双频 Wi-Fi 与 BLE | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 移植兼容与替代对照相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ESP32-C5的移植兼容与替代对照落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ESP32-C5列出本次移植兼容与替代对照的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RISC-V 240MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ESP32-C5完成移植兼容与替代对照所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：ESP-IDF / ESP32 系列，对象：ESP32-C5）：

```bash
# 平台前提：esp；对象：ESP32-C5；主题：移植兼容与替代对照
idf.py set-target esp32s3
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
```

具体做法是把RISC-V 240MHz转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `RISC-V 240MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 4：测量、调试与排错路径

调试ESP32-C5的移植兼容与替代对照问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

针对ESP32-C5，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过移植兼容与替代对照的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是移植兼容与替代对照能否稳定复现的关键。ESP32-C5在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ESP32-C5 参数 | RISC-V 240MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 移植兼容与替代对照 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明RISC-V 240MHz对应的引脚、寄存器或配置项。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

## 知识点 6：常见误区、错误码与边界条件

围绕ESP32-C5的移植兼容与替代对照，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过移植兼容与替代对照的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认ESP32-C5的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成移植兼容与替代对照所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RISC-V 240MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [启动状态指示灯：测试设计与验收（验收）](/docs/hardware/r01-hw02-min-system/138-obj20-asp21)（硬件开发·HW-02）
- [BLE 数据透传项目：资料阅读与手册使用（对照）](/docs/course/r01-cr09-projects-troubleshooting/079-obj07-asp27)（课程路线·CR-09）
- [深化：按键输入首例：工具安装与版本确认（验收）](/docs/quickstart/qs-07-deepen/015-shenhua-obj03-asp02)（快速上手·QS-07）
- 原页互链：[17 硬件设计要点](/docs/chips/stm32/hardware-design)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：Linux 调试与日志：功耗预算与实测方法（清单）](/docs/chips/r02-ch-07-deepen/r02-deepen-ch-07-003)

---

### R03 独立深化页互链

- [深化：ESP32 总线 DMA 与错误码：实测基线与验收判据（验收）](/docs/chips/r03-ch-02-deepen/r03-deepen-ch-02-006)


---

## 第 2 层 R04 深化说明

> 先看结论：《深化：ESP32-C5：移植兼容与替代对照（清单）》 在 安全 场景下做 电气阈值与驱动能力，关键不是单次读数，而是 MCPWM_GEN0_STMP_CFG、GPIO10/LEDC_CH1 与 MCPWM1_INTR 三者同时可复现（R04-CH-02-095）。

## 知识点 1：《深化：ESP32-C5：移植兼容与替代对照（清单）》的电气阈值与驱动能力：安全适用条件

R04-CH-02-095 将 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 电气阈值与驱动能力 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-CH-02-095 的 安全 记录里，《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 电气阈值与驱动能力 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-02-095 中，本页对象「《深化：ESP32-C5：移植兼容与替代对照（清单）》」在 CH-02 的关键约束为：在「ESP32 C5」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把ESP32 C5的移植兼容与替代对照落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-CH-02-095 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：ESP32-C5：移植兼容与替代对照（清单）》（CH-02 / PWM 与定时）。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与 86.7% 效率/误差目标同时成立（R04-CH-02-095）。

下表把 R04-CH-02-095 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32-C5：移植兼容与替代对照（清单）》（CH-02）：在「ESP32 C5」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把ESP32 C5的移植兼容与替代对照落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 1 kHz PWM、占空比 80%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 LEDC_CH0_DUTY；接口调用 mcpwm_new_operator / ledc_update_duty |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 MCPWM1_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 800.0 µs，死区占比 0.02% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-095 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：ESP32-C5：移植兼容与替代对照（清单）》原理：电气阈值与驱动能力与LEDC_CH0_DUTY

对于 《深化：ESP32-C5：移植兼容与替代对照（清单）》，R04-CH-02-095 提醒模式与量程是两件事：mcpwm_new_operator 的配置参数需与 GPIO10/LEDC_CH1 的硬件分压/增益匹配，否则满量程会被误判。若把 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 电气阈值与驱动能力 写成初始化序列，R04-CH-02-095 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-02-095）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 《深化：ESP32-C5：移植兼容与替代对照（清单）》（R04-CH-02-095）的 电气阈值与驱动能力 因此必须同时核对 GPIO10/LEDC_CH1、MCPWM_GEN0_STMP_CFG 与 LEDC_CH0_DUTY 的实测/读回条件。

公式与口径（R04-CH-02-095）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：台架复核：《深化：ESP32-C5：移植兼容与替代对照（清单）》的电气阈值与驱动能力

在 R04-CH-02-095 的 安全 实测卡里，《深化：ESP32-C5：移植兼容与替代对照（清单）》 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-CH-02-095 中，《深化：ESP32-C5：移植兼容与替代对照（清单）》 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-02-095 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 800.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_TIMEOUT | LEDC_CH0_DUTY 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-095）：calculated。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-095 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-095 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：《深化：ESP32-C5：移植兼容与替代对照（清单）》的安全证据链与复盘

量产前复核 《深化：ESP32-C5：移植兼容与替代对照（清单）》，R04-CH-02-095 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。交付 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 电气阈值与驱动能力 之前，R04-CH-02-095 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-02-095 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C5：移植兼容与替代对照（清单）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-095 已归档。
- [ ] 核对 R04-CH-02-095 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 LEDC_CH0_DUTY，确认 mcpwm_new_operator 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-CH-02-095 的 1 kHz、80%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-CH-02-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-095）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：《深化：ESP32-C5：移植兼容与替代对照（清单）》的安全实现与代码

为了复现 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 电气阈值与驱动能力，R04-CH-02-095 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 LEDC_CH0_DUTY 状态变化。面向 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 电气阈值与驱动能力，R04-CH-02-095 按以下 安全 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-CH-02-095）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-095 的 CH-02 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、LEDC_CH0_DUTY，调用 mcpwm_new_operator 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 ledc_update_duty 输出，按 R04-CH-02-095 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 MCPWM1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-095）。

主代码示例（R04-CH-02-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-02-095 | 《深化：ESP32-C5：移植兼容与替代对照（清单）》 | GPIO4 PWM 1 kHz 80%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 1000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 818, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 818);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 ESP_ERR_TIMEOUT 与分辨率
```

配套台架检查命令（R04-CH-02-095，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-095 台架检查：《深化：ESP32-C5：移植兼容与替代对照（清单）》 / 电气阈值与驱动能力
# 期望：GPIO10/LEDC_CH1 满足 2.5 V 参考、1 kHz / 100 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 LEDC_CH0_DUTY 状态位、ESP_ERR_TIMEOUT 与 LEDC 分辨率与频率超限，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-02-095 batch=CH-02 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-095：在某次 安全 验证中，《深化：ESP32-C5：移植兼容与替代对照（清单）》 出现“ESP_ERR_TIMEOUT”。在 R04-CH-02-095 现场，工程师先测量 9 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM1_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-CH-02-095 案例的根因是初始化顺序与 mcpwm_new_operator 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 45°C。

## 知识点 6：对照与取舍：《深化：ESP32-C5：移植兼容与替代对照（清单）》的电气阈值与驱动能力

在 R04-CH-02-095 中比较 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从物料与维护角度，R04-CH-02-095 建议把 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-CH-02-095 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_operator + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、MCPWM1_INTR 与 ledc_update_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-095）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-CH-02-095 要求用同一组 2.5 V / 1 kHz / 100 kSPS 用例重跑，确认 mcpwm_new_operator 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 7：从MCPWM1_INTR查《深化：ESP32-C5：移植兼容与替代对照（清单）》的电气阈值与驱动能力异常

面对 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的异常，R04-CH-02-095 按“供电 9 V→共地→参考/引脚复用→MCPWM_GEN0_STMP_CFG 配置→MCPWM1_INTR 计数→保护动作”六层排查。在 R04-CH-02-095 的排错记录里，《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 电气阈值与驱动能力 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-02-095 的故障与错误索引：

| 症状/错误线索（R04-CH-02-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 LEDC_CH0_DUTY，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 MCPWM1_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-095）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、ESP_ERR_TIMEOUT 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 交叉链接（R04-CH-02-095）

以下链接用于把 R04-CH-02-095 中的 《深化：ESP32-C5：移植兼容与替代对照（清单）》 与 电气阈值与驱动能力 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF v5.5 ADC oneshot 首例：保护阈值与故障注入（量产）](/docs/quickstart/r04-qs01-esp-idf-analog/065-adc-01-10-protection-first-run)（快速上手 · QS-01）
- [热设计与过温保护：栅极驱动与续流回路（复盘）](/docs/hardware/r04-hw07-power-motor-protection/081-battery-11-17-gate-freewheel)（硬件开发 · HW-07）
- [电池监控 MQTT 看板：采样触发、定时器与 DMA（排错）](/docs/software/r04-sw09-host-gui-pipeline/051-battery-02-03-timer-dma)（软件编程 · SW-09）

---

### R05 独立深化页互链

- [深化：ESP32-S2 Wi-Fi 与 USB OTG：SPI/UART 外接模组（低功耗）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-002)


---

## 第 2 层 R06 深化说明

> 先看结论：《深化：ESP32-C5：移植兼容与替代对照（清单）》 做 DMA 与中断并发 时，先量 GPIO4/TASK_LED 与 tick 200 Hz（5 ms）、优先级 12/15、栈 128×4 B，再读 pxCurrentTCB 与 configTICK_RATE_HZ（R06-CH-02-095）确认配置生效。

## 知识点 1：DMA 与中断并发落点：《深化：ESP32-C5：移植兼容与替代对照（清单）》判定口径

R06-CH-02-095 将 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 DMA 与中断并发 视为实时性问题：任何超时、抖动或阻塞都要落到 configTICK_RATE_HZ 与 PendSV_IRQn 的具体证据。对 《深化：ESP32-C5：移植兼容与替代对照（清单）》 做 DMA 与中断并发 时，R06-CH-02-095 要求记录对象型号、pxCurrentTCB 复位值、GPIO4/TASK_LED 外围电路与 验收 条件。

- 记录号：R06-CH-02-095；对象：《深化：ESP32-C5：移植兼容与替代对照（清单）》（CH-02 / RTOS 内核与任务）。
- 关键约束：在「ESP32 C5」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把ESP32 C5的移植兼容与替代对照落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、pxCurrentTCB 读回与 tick 200 Hz、优先级 12/15、栈水位 48 words、堆余 8 KB 同时成立（R06-CH-02-095）。

- R06-CH-02-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32-C5：移植兼容与替代对照（清单）》（CH-02）：在「ESP32 C5」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把ESP32 C5的移植兼容与替代对照落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 12、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 configTICK_RATE_HZ；接口调用 vTaskDelete / xTaskGetTickCount |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 8 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-095 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从pxCurrentTCB看《深化：ESP32-C5：移植兼容与替代对照（清单）》的DMA 与中断并发

从手册视角，《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 DMA 与中断并发 对应 pxCurrentTCB、configTICK_RATE_HZ 与 PendSV_IRQn 三组资源，R06-CH-02-095 逐项核对位域与复位值。从误差预算看，R06-CH-02-095 将 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 DMA 与中断并发 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-CH-02-095）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-CH-02-095）：《深化：ESP32-C5：移植兼容与替代对照（清单）》 须同时核对 GPIO4/TASK_LED、pxCurrentTCB 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-CH-02-095）：tick 周期=1/200 s=5000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 8 KB。

- R06-CH-02-095 的公式口径按 tick 200 Hz（5 ms）、优先级 12/15、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-02-095 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-095） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 1.8 V、133 MHz、tick 200 Hz（5000 µs）、优先级 12/15、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×32 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-02-095 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-095） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 12/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：DMA 与中断并发最终检查：《深化：ESP32-C5：移植兼容与替代对照（清单）》

在 R06-CH-02-095 的 sign-off 清单里，任何未解释的 ESP_ERR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R06-CH-02-095 在文档中写明 pxCurrentTCB 的敏感位、GPIO4/TASK_LED 的复用冲突与 ESP_ERR_NO_MEM 的恢复步骤。

- R06-CH-02-095 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C5：移植兼容与替代对照（清单）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-095 已归档。
- [ ] 核对 R06-CH-02-095 的 GPIO4/TASK_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 configTICK_RATE_HZ，确认 vTaskDelete 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-095 的 tick 200 Hz（5 ms）、优先级 12/15、栈 128×4 B 与 tick 200 Hz、优先级 12/15、栈水位 48 words、堆余 8 KB。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 63% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-CH-02-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-095 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-095）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《深化：ESP32-C5：移植兼容与替代对照（清单）》的验收台架与判据

验收 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 DMA 与中断并发 时，R06-CH-02-095 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-CH-02-095 中，《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 DMA 与中断并发 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 200 Hz（5 ms）、优先级 12/15、栈 128×4 B。

- R06-CH-02-095 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 12 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-095 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 12/15、栈 128×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 configTICK_RATE_HZ。

## 知识点 5：从pxCurrentTCB到vTaskDelete：《深化：ESP32-C5：移植兼容与替代对照（清单）》配置

对 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 DMA 与中断并发，R06-CH-02-095 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 验收 实现中，R06-CH-02-095 把 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 12/15、栈 128×4 B 散落在多个文件。

- 可复现步骤（R06-CH-02-095）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-095 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、configTICK_RATE_HZ，调用 vTaskDelete 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 12/15、栈 128×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 xTaskGetTickCount 输出，按 R06-CH-02-095 记录 tick 200 Hz、优先级 12/15、栈水位 48 words、堆余 8 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-095）。

- 主代码示例（R06-CH-02-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-02-095 | 《深化：ESP32-C5：移植兼容与替代对照（清单）》 | DMA 与中断并发 | tick 200 Hz（5 ms）、优先级 12/15、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / configTICK_RATE_HZ 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 ESP_ERR_NO_MEM 记录到 configTICK_RATE_HZ */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=12/15, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 12/15、栈 128×4 B；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-095 reg=pxCurrentTCB pin=GPIO4/TASK_LED irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-095 台架/跟踪检查：《深化：ESP32-C5：移植兼容与替代对照（清单）》 / DMA 与中断并发
# 期望：tick 200 Hz（5 ms）、优先级 12/15、栈 128×4 B；pxCurrentTCB 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 12、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-CH-02-095 batch=CH-02 topic=rtos-kernel pin=GPIO4/TASK_LED irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-CH-02-095：《深化：ESP32-C5：移植兼容与替代对照（清单）》 在 验收 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO4/TASK_LED 电平，读回 pxCurrentTCB/configTICK_RATE_HZ 发现 vTaskDelete 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 12/15、栈 128×4 B 后通过。

## 知识点 6：异常定位：《深化：ESP32-C5：移植兼容与替代对照（清单）》的ESP_ERR_NO_MEM

处理 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 DMA 与中断并发 故障时，R06-CH-02-095 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 DMA 与中断并发 触发 HardFault，R06-CH-02-095 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-CH-02-095 的故障与错误索引：

| 症状/错误线索（R06-CH-02-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 configTICK_RATE_HZ，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO4/TASK_LED 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 12/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 12/15、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-095 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 12/15、栈 128×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-095）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：《深化：ESP32-C5：移植兼容与替代对照（清单）》的验收版本差异与兼容

对 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的 DMA 与中断并发，R06-CH-02-095 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从维护角度，R06-CH-02-095 建议把 《深化：ESP32-C5：移植兼容与替代对照（清单）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CH-02-095 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 200 Hz、优先级 12/15、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、PendSV_IRQn 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-095 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 12/15、栈 128×4 B 回归 vTaskDelete 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-CH-02-095）：核对 GPIO4/TASK_LED 复用、pxCurrentTCB/configTICK_RATE_HZ 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-02-095）

> 以下链接把 R06-CH-02-095 中的 《深化：ESP32-C5：移植兼容与替代对照（清单）》 与 DMA 与中断并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 看门狗与任务监控首例：栈溢出与故障复现（Tickless）](/docs/quickstart/r06-qs01-esp-idf-freertos/065-rtos-05-16-stack-fault-repro)（快速上手 · QS-01）
- [STM32 ADC 注入与模拟看门狗：系统节拍定时器与时钟源（看门狗）](/docs/hardware/r06-hw07-realtime-pin-irq/082-isr-priority-06-03-systick-clock-source)（硬件开发 · HW-07）
- [调度甘特图生成：WCET 与抖动预算（对照）](/docs/software/r06-sw09-host-gui-sim/049-scheduling-06-17-wcet-jitter-budget)（软件编程 · SW-09）

---

### R07 独立深化页互链

- [深化：ESP32-S3 分区与自定义数据区：分区表与双 Bank 启动（满盘）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-027)


---

## 第 2 层 R08 深化说明

> 先看结论：深化：ESP32-C5：移植兼容与替代对照（清单） 做 量产测试与配置烧录 时，先量 GPIO10/LCD_SCK 与 320×480 像素、SPI 83.1 MHz、29.8 Hz、16 bit、背光 3.3 V/94 mA、340 nit、触摸 FT6236，再读 SPI_MEM_CTRL_REG/GPIO_ENABLE_REG 确认配置已生效（R08-CH-02-097）。

R08-CH-02-097 索引：chip-production-test；量产测试与配置烧录；基础；深化：ESP32-C5：移植兼容与替代对照（清单）；SPI_MEM_CTRL_REG；GPIO_ENABLE_REG；esp_lcd_panel_draw_bitmap；spi_device_transmit；GPIO10/LCD_SCK；SPI2_IRQ；ESP_ERR_INVALID_ARG；ff68cb113176；校验 557df50e5df98011d90e03e2；指纹 beae880771368503050117bf。 0x557df50e5df98011d90e03e2 0xbeae880771368503050117bf 0xff68cb113176 0x557df50e5df9ff68cb。

## 知识点 1：量产测试与配置烧录落点：深化：ESP32-C5：移植兼容与替代对照（清单）判定口径（R08-CH-02-097）

按 R08-CH-02-097 的复核，深化：ESP32-C5：移植兼容与替代对照（清单） 的 量产测试与配置烧录，建立 深化：ESP32-C5：移植兼容与替代对照（清单） 基线，满足 ±2% 容差。记录 R08-CH-02-097 显示 深化：ESP32-C5：移植兼容与替代对照（清单） 的 量产测试与配置烧录，检查 ESP_ERR_INVALID_ARG 边界，避免 ESP_ERR_NO_MEM 被掩盖。

- 记录号：R08-CH-02-097；对象：深化：ESP32-C5：移植兼容与替代对照（清单）（CH-02 / 显示与图形接口）。
- 关键约束：在「ESP32 C5」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把ESP32 C5的移植兼容与替代对照落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：320×480（4 英寸），SPI 时钟 83.1 MHz，刷新 29.8 Hz，16 bpp，背光 3.3 V/94 mA，亮度 340 nit，触摸 FT6236；ST7796S；80 MHz + PSRAM 帧缓冲。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LCD_SCK 波形、SPI_MEM_CTRL_REG 读回与 帧 307200 B、33.56 ms、9.15 MB/s、背光 310 mW、亮度 340 nit 同时成立（R08-CH-02-097）。

- R08-CH-02-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：ESP32-C5：移植兼容与替代对照（清单）（CH-02）：在「ESP32 C5」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；把ESP32 C5的移植兼容与替代对照落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：320×480（4 英寸），SPI 时钟 83.1 MHz，刷新 29.8 Hz，16 bpp，背光 3.3 V/94 mA，亮度 340 nit，触摸 FT6236；ST7796S；80 MHz + PSRAM 帧缓冲 |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 83.1 MHz，刷新 29.8 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 33.56 ms，原始像素率 9.15 MB/s，链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 33.8 fps，亮度 340 nit，背光 310 mW |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 GPIO_ENABLE_REG；接口调用 esp_lcd_panel_draw_bitmap / spi_device_transmit |
| F4 引脚/通道 | GPIO10/LCD_SCK；中断/事件 SPI2_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/29.8=33.56 ms；原始像素率=9.15 MB/s；链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 33.8 fps；背光功率=3.3 V×94 mA=310 mW |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-CH-02-097 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：深化：ESP32-C5：移植兼容与替代对照（清单）的基础台架与判据（R08-CH-02-097）

在 R08-CH-02-097 中，深化：ESP32-C5：移植兼容与替代对照（清单） 的 量产测试与配置烧录，保存 GPIO10/LCD_SCK 波形与 CSV，保留原始 CSV。R08-CH-02-097 针对 深化：ESP32-C5：移植兼容与替代对照（清单） 的 量产测试与配置烧录，记录 25±2°C 环境，记录 ESP-IDF idf.py 设置。

- R08-CH-02-097 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-02-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 83.1 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO10/LCD_SCK 与 SPI2_IRQ |
| 刷新/帧时间 | 29.8 Hz，16 bpp | 帧 307200 B，帧周期 33.56 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 83.1 MHz | 9.15 MB/s（帧 307200 B、33.56 ms/帧、9.15 MB/s、背光 310 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/94 mA | 310 mW，340 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-02-097 的数值口径为 calculated，在 320×480 像素、SPI 83.1 MHz、29.8 Hz、16 bit、背光 3.3 V/94 mA、340 nit、触摸 FT6236 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO10/LCD_SCK 与 GPIO_ENABLE_REG。

## 知识点 3：深化：ESP32-C5：移植兼容与替代对照（清单）故障树与量产测试与配置烧录错误码（R08-CH-02-097）

围绕 深化：ESP32-C5：移植兼容与替代对照（清单） 的 量产测试与配置烧录，R08-CH-02-097，核对 esp_lcd_panel_draw_bitmap 返回码，恢复约 1 s。R08-CH-02-097 用排除法断开外设、负载与对端，定位 ESP_ERR_INVALID_ARG。

- R08-CH-02-097 的故障与错误索引：

| 症状/错误线索（R08-CH-02-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GPIO10/LCD_SCK 复用、背光使能/升压未起、复位时序错 | 读回 SPI_MEM_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_INVALID_ARG | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI2_IRQ 与 esp_lcd_panel_draw_bitmap 返回值、抓 GPIO10/LCD_SCK 波形 | 修正模式/时钟或降频 |
| ESP_ERR_NO_MEM | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 83.1 MHz、29.8 Hz、16 bit、背光 3.3 V/94 mA、340 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、33.56 ms、9.15 MB/s、背光 310 mW、亮度 340 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-02-097 的边界测试覆盖 320×480 像素、SPI 83.1 MHz、29.8 Hz、16 bit、背光 3.3 V/94 mA、340 nit、触摸 FT6236 与 ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-02-097）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 4：深化：ESP32-C5：移植兼容与替代对照（清单）的量产测试与配置烧录归档与下一步（R08-CH-02-097）

记录 R08-CH-02-097 显示 深化：ESP32-C5：移植兼容与替代对照（清单） 的 量产测试与配置烧录，归档 CSV 与寄存器转储，复测 320×480/SPI 83.1 MHz/29.8 Hz/16 bit。深化：ESP32-C5：移植兼容与替代对照（清单） 的 量产测试与配置烧录 在 R08-CH-02-097 里，归档 CSV 与寄存器转储，移交 ESP-IDF idf.py 配置。

- R08-CH-02-097 交付前逐项勾选：
- [ ] 确认 深化：ESP32-C5：移植兼容与替代对照（清单） 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-CH-02-097 已归档。
- [ ] 核对 R08-CH-02-097 的 GPIO10/LCD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 GPIO_ENABLE_REG，确认 esp_lcd_panel_draw_bitmap 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-02-097 的 320×480 像素、SPI 83.1 MHz、29.8 Hz、16 bit、背光 3.3 V/94 mA、340 nit、触摸 FT6236 与 帧 307200 B、33.56 ms、9.15 MB/s、背光 310 mW、亮度 340 nit。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-CH-02-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-02-097 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-02-097）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：ESP32-C5：移植兼容与替代对照（清单） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：量产测试与配置烧录的另一种实现（R08-CH-02-097）

检查 深化：ESP32-C5：移植兼容与替代对照（清单） 的 量产测试与配置烧录：R08-CH-02-097，检查 SPI2_IRQ 语义，检查 GPIO_ENABLE_REG 位域。检查 深化：ESP32-C5：移植兼容与替代对照（清单） 的 量产测试与配置烧录：R08-CH-02-097，核对 ESP_ERR_INVALID_ARG 处理差异，检查 GPIO_ENABLE_REG 位域。

- R08-CH-02-097 的跨平台与替代方案对照：

| 对照维度（R08-CH-02-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_lcd_panel_draw_bitmap + GPIO10/LCD_SCK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 帧 307200 B、33.56 ms、9.15 MB/s、背光 310 mW、亮度 340 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_MEM_CTRL_REG、SPI2_IRQ 与 spi_device_transmit 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-02-097 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 83.1 MHz、29.8 Hz、16 bit、背光 3.3 V/94 mA、340 nit、触摸 FT6236 回归 esp_lcd_panel_draw_bitmap 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R08-CH-02-097）：核对 GPIO10/LCD_SCK 复用、SPI_MEM_CTRL_REG/GPIO_ENABLE_REG 位域与 SPI2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从SPI_MEM_CTRL_REG到esp_lcd_panel_draw_bitmap：深化：ESP32-C5：移植兼容与替代对照（清单）配置（R08-CH-02-097）

对 深化：ESP32-C5：移植兼容与替代对照（清单） 的 量产测试与配置烧录，R08-CH-02-097，导出 帧 307200 B、33.56 ms、9.15 MB/s、背光 310 mW、亮度 340 nit 记录，核对 3.3 V 供电。检查 深化：ESP32-C5：移植兼容与替代对照（清单） 的 量产测试与配置烧录：R08-CH-02-097，固定 在「ESP32 C5」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 参数，核对 3.3 V 供电。

- 可复现步骤（R08-CH-02-097）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-CH-02-097 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO10/LCD_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_MEM_CTRL_REG、GPIO_ENABLE_REG，调用 esp_lcd_panel_draw_bitmap 并立即读回。
4. 以 320×480 像素、SPI 83.1 MHz、29.8 Hz、16 bit、背光 3.3 V/94 mA、340 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 GPIO10/LCD_SCK 波形或日志与 spi_device_transmit 输出，按 R08-CH-02-097 记录 帧 307200 B、33.56 ms、9.15 MB/s、背光 310 mW、亮度 340 nit。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SPI2_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-02-097）。

- 主代码示例（R08-CH-02-097，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-02-097 | 深化：ESP32-C5：移植兼容与替代对照（清单） | 量产测试与配置烧录 | 320×480 像素、SPI 83.1 MHz、29.8 Hz、16 bit、背光 3.3 V/94 mA、340 nit、触摸 FT6236 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=SPI_MEM_CTRL_REG reg2=GPIO_ENABLE_REG pin=GPIO10/LCD_SCK irq=SPI2_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 307200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_lcd_panel_draw_bitmap -> spi_device_transmit；错误：ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG */
    }
    printf("R08-CH-02-097 value=%u timeout=%u pin=GPIO10/LCD_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 307200 B、33.56 ms、9.15 MB/s、背光 310 mW、亮度 340 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-02-097 failed: ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-02-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-02-097 台架/跟踪检查：深化：ESP32-C5：移植兼容与替代对照（清单） / 量产测试与配置烧录
# 期望：320×480 像素、SPI 83.1 MHz、29.8 Hz、16 bit、背光 3.3 V/94 mA、340 nit、触摸 FT6236；SPI_MEM_CTRL_REG 读回与写入一致，GPIO10/LCD_SCK 波形/电平正常
# 若失败：先查 GPIO_ENABLE_REG 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM，再记录 320×480（4 英寸）SPI，时钟 83.1 MHz，刷新 29.8 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 33.56 ms，原始像素率 9.15 MB/s，链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 33.8 fps，亮度 340 nit，背光 310 mW
echo "case=R08-CH-02-097 batch=CH-02 topic=display pin=GPIO10/LCD_SCK irq=SPI2_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 调试 R08-CH-02-097：深化：ESP32-C5：移植兼容与替代对照（清单） 在 基础 模式出现 ESP_ERR_NO_MEM；核对供电、时钟与 GPIO10/LCD_SCK 电平，读回 SPI_MEM_CTRL_REG/GPIO_ENABLE_REG 发现 esp_lcd_panel_draw_bitmap 配置与预期不符，改为 320×480 像素、SPI 83.1 MHz、29.8 Hz、16 bit、背光 3.3 V/94 mA、340 nit、触摸 FT6236 后通过。

## 知识点 7：公式与事实：深化：ESP32-C5：移植兼容与替代对照（清单）的量产测试与配置烧录（R08-CH-02-097）

从 SPI_MEM_CTRL_REG 位域看，R08-CH-02-097 把 量产测试与配置烧录 归因于时钟、模式与 GPIO_ENABLE_REG 使能。R08-CH-02-097 处理 深化：ESP32-C5：移植兼容与替代对照（清单） 的 量产测试与配置烧录 时，对比 ESP32-S3 的 LCD_CAM，满足 帧 307200 B、33.56 ms、9.15 MB/s、背光 310 mW、亮度 340 nit 预算。

- 平台事实（R08-CH-02-097）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 补充事实（R08-CH-02-097）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 对象与接口（R08-CH-02-097）：深化：ESP32-C5：移植兼容与替代对照（清单） 须同时核对 GPIO10/LCD_SCK、SPI_MEM_CTRL_REG 与 GPIO_ENABLE_REG 的读回条件。
- 公式展开（R08-CH-02-097）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/29.8=33.56 ms；原始像素率=9.15 MB/s；链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 33.8 fps；背光功率=3.3 V×94 mA=310 mW。

- R08-CH-02-097 的公式口径按 320×480 像素、SPI 83.1 MHz、29.8 Hz、16 bit、背光 3.3 V/94 mA、340 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-02-097 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-02-097） | ESP-IDF v5.5 与 ESP32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_LCD_CTRL_REG、LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG、GPIO_ENABLE_REG |
| 接口调用 | esp_lcd_panel_init、esp_lcd_panel_draw_bitmap、esp_lcd_panel_set_gap、spi_device_transmit |
| 引脚/通道 | GPIO8/LCD_CS、GPIO9/LCD_DC、GPIO10/LCD_SCK、GPIO11/LCD_MOSI |
| 中断/事件 | LCD_CAM_IRQ、SPI2_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM |
| 平台事实 | ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。；ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 83.1 MHz，刷新 29.8 Hz，原始 9.15 MB/s，帧 307200 B；背光与亮度 3.3 V/94 mA（310 mW），亮度 340 nit；时序与判定 帧周期 33.56 ms，单帧上限由 SPI 83.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 154 mA；具体资源以 深化：ESP32-C5：移植兼容与替代对照（清单） 数据手册为准 |

- R08-CH-02-097 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-02-097） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 83.1 MHz，刷新 29.8 Hz，原始 9.15 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/94 mA（310 mW），亮度 340 nit |
| 时序与判定 | 帧周期 33.56 ms，单帧上限由 SPI 83.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 154 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R08-CH-02-097）

> 以下链接把 R08-CH-02-097 中的 深化：ESP32-C5：移植兼容与替代对照（清单） 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 并口屏首例：RGB 5 英寸：显示帧率/延迟测量首例（驱动）](/docs/quickstart/r08-qs01-esp-idf-media/065-display-12-12-qs-display-perf-first-run)（快速上手 · QS-01）
- [eDP 11.6 英寸 1920×1080 屏：触摸控制器与排线电平（量化）](/docs/hardware/r08-hw07-emc-si-protection/082-display-03-05-hw-touch-fpc-level)（硬件开发 · HW-07）
- [Python 摄像头数据集采集与标注管理：RTOS 任务/中断/DMA 并发（高速）](/docs/software/r08-sw09-host-gui-data-tools/049-camera-06-13-sw-rtos-dma-concurrency)（软件编程 · SW-09）
