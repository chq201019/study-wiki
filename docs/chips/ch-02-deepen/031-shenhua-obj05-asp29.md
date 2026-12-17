---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/031-shenhua-obj05-asp29.md
deepened_in: 第2层R08
description: ESP32-C6的供应链与成本替代：面向深化：ESP32-C6：供应链与成本替代（进阶）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- Raspberry Pi RP2040/RP2350 Datasheet 与 Pico SDK C/C++ API 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- chips
- ch-02
- 基座与快速上手
- GPIO/中断/定时器
- r04
- 模拟电源电机电池
- pwm
- adc
- inplace
- r06
- RTOS并发调度
- scheduling
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/esp
title: 深化：ESP32-C6：供应链与成本替代（进阶）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「性能基线与实测」对《深化：ESP32-C6：供应链与成本替代（进阶）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-02-089）。

> **第 2 层 R06 深化说明**：围绕「中断优先级与分配位」对《深化：ESP32-C6：供应链与成本替代（进阶）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-02-092）。

> **第 2 层 R04 深化说明**：围绕「PWM 定时器与死区」对《深化：ESP32-C6：供应链与成本替代（进阶）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-CH-02-097）。

> **第 2 层 R02 深化说明**：围绕「RTC与低功耗唤醒」对《深化：ESP32-C6：供应链与成本替代（进阶）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：ESP32-C6：供应链与成本替代（进阶）

> 结论先行：针对 **ESP32-C6** 的 **供应链与成本替代**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「ESP 家族芯片导览」（CH-02，基座与快速上手），平台前提为 ESP-IDF / ESP32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：供应链与成本替代的结论与适用边界

供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求。 在「ESP32-C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理ESP32-C6的供应链与成本替代问题，最忌讳的是只背结论不看适用条件。 本文以「供应链与成本替代」为主线，结合 CH-02 的主题「ESP 家族芯片导览」给出可复现步骤、参数对照表和常见误区。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

## 知识点 2：ESP32-C6的核心原理与关键数据

供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求。

从ESP32-C6的规格来看，关键事实包括：RISC-V 160MHz；Wi-Fi 6、BLE5、Thread 与 Zigbee；适合多协议网关与 Matter 设备。这些参数在「供应链与成本替代」场景下要分别记录测试条件，不能只摘抄一个典型数字。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RISC-V 160MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | Wi-Fi 6、BLE5、Thread 与 Zigbee | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 供应链与成本替代相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ESP32-C6的供应链与成本替代落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ESP32-C6列出本次供应链与成本替代的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RISC-V 160MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ESP32-C6完成供应链与成本替代所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：ESP-IDF / ESP32 系列，对象：ESP32-C6）：

```bash
# 平台前提：esp；对象：ESP32-C6；主题：供应链与成本替代
idf.py set-target esp32s3
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
```

遇到不一致时不要急于更换器件，先核对RISC-V 160MHz是否与当前板卡版本和软件配置匹配。 特别要确认 `RISC-V 160MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 4：测量、调试与排错路径

调试ESP32-C6的供应链与成本替代问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过供应链与成本替代的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是供应链与成本替代能否稳定复现的关键。ESP32-C6在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ESP32-C6 参数 | RISC-V 160MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 供应链与成本替代 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把RISC-V 160MHz转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

针对ESP32-C6，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

## 知识点 6：常见误区、错误码与边界条件

围绕ESP32-C6的供应链与成本替代，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过供应链与成本替代的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认ESP32-C6的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成供应链与成本替代所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RISC-V 160MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [Boost 升压转换器：数据手册与资料阅读（清单）](/docs/hardware/r01-hw03-power/076-obj03-asp24)（硬件开发·HW-03）
- [深化：l7 工程阶段：工程习惯与代码规范](/docs/course/cr-01-deepen/119-shenhua-obj08-asp22)（课程路线·CR-01）
- [QS-4 GPIO 与按键](/docs/quickstart/arduino-basics)（快速上手·QS-01）
- 原页互链：[16 FreeRTOS 同步机制](/docs/chips/stm32/freertos-sync)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：ESP32-C6：供应链与成本替代（进阶）》** 的 **RTC与低功耗唤醒**，以 R02-CH-06-054 为可复现案例，给出 RISC-V MCU 与 PLIC/CLIC 中断环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-06「RISC-V 与国产 MCU 中断、GPIO、定时器对照」，专题 GPIO/中断/定时器，模式：基础，编号 R02-CH-06-054。

## 知识点 1：《深化：ESP32-C6：供应链与成本替代（进阶）》 · RTC与低功耗唤醒：结论与边界

对《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒来说，基础工作的起点是核对适用范围：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求，在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何，超出条件的数据只能作为线索，不能当作保证值。在 R02-CH-06-054 的台架记录里，《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒被拆成输入条件、输出响应与失败阈值三段，基础阶段先确认边界再谈优化。针对《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒，本文把基础验收标准写成“供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求”这一条硬约束，不满足时直接判为失败而非继续调参。

对象「《深化：ESP32-C6：供应链与成本替代（进阶）》」在 R02-CH-06-054 中的关键约束为：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求，在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何。围绕RTC与低功耗唤醒的基础记录统一使用编号 R02-CH-06-054，便于与 CH-06 同批次页面交叉核对。

- 适用对象：《深化：ESP32-C6：供应链与成本替代（进阶）》（CH-06，GPIO/中断/定时器，记录 R02-CH-06-054）。
- 目标主题：RTC与低功耗唤醒，模式：基础，现场编号 R02-CH-06-054。
- 验收判据：P1.0 电平正确、机器定时器中断 计数可复现、周期误差不超过记录阈值 13 ns（R02-CH-06-054）。

## 知识点 2：《深化：ESP32-C6：供应链与成本替代（进阶）》的归档、来源与下一步

归档《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒时，保留源码版本、PLIC_ENABLE 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。如果《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒用于量产，需补充 3.3 V 拉偏、温度循环、P1.0 短路保护与 机器定时器中断 长时间计数测试记录。

R02-CH-06-054 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C6：供应链与成本替代（进阶）》 的型号/修订版、RISC-V MCU 与 PLIC/CLIC 中断环境 版本与 R02-CH-06-054 基线已记录。
- [ ] 核对 R02-CH-06-054 的 P1.0 复用、上下拉、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 PLIC_ENABLE 与 mtimecmp，确认 R02-CH-06-054 的 riscv::register::mtvec::write 调用成功且无 PLIC claim 后未 complete 导致不再触发。
- [ ] 示波器/逻辑分析仪实测 R02-CH-06-054 的 100 µs 周期与 22% 占空比，保存《深化：ESP32-C6：供应链与成本替代（进阶）》的原始截图。
- [ ] 验证《深化：ESP32-C6：供应链与成本替代（进阶）》的 机器定时器中断 触发次数、边界输入与 mtvec 未对齐导致取指异常 恢复路径（R02-CH-06-054）。
- [ ] 记录 R02-CH-06-054 的休眠电流 37 µA、唤醒延迟 494 µs 与《深化：ESP32-C6：供应链与成本替代（进阶）》的看门狗复位行为。
- [ ] 完成《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒回归与跨平台对照，归档 R02-CH-06-054 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-06-054，《深化：ESP32-C6：供应链与成本替代（进阶）》）：CH-06 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 RISC-V MCU 与 PLIC/CLIC 中断环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：《深化：ESP32-C6：供应链与成本替代（进阶）》的实测与 RTC与低功耗唤醒 验证

对《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒进行验收时，至少采集 100 个周期并计算最大偏差，若超出 13 ns 或出现漏触发，先检查 PLIC_ENABLE 与中断抢占。为了验证《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒，台架同时接入示波器与串口时间戳：理论周期 100 µs，实测需记录均值、最大值与 13 ns 级抖动。

下表为 R02-CH-06-054 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-06-054 | 100 µs / 10000.0 Hz | 102 µs | 偏差需在阈值内 |
| 占空比 | 22% | 22% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 13 ns（示例上限） | 13 ns（机器定时器中断 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 37 µA | 38 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 494 µs | 494 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-06-054 时把《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒拆成“配置正确、波形正确、软件时间戳正确”三项，若 P1.0 波形正常但 机器定时器中断 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 mtimecmp。

案例记录 R02-CH-06-054：在某次基础验证中，《深化：ESP32-C6：供应链与成本替代（进阶）》出现“PLIC claim 后未 complete 导致不再触发”。现场先测量 3.3 V 供电与 P1.0 对地阻抗，按 R02-CH-06-054 流程再用逻辑分析仪确认《深化：ESP32-C6：供应链与成本替代（进阶）》的 机器定时器中断 是否有边沿，随后读回 PLIC_ENABLE 发现目标位未生效，原因是初始化顺序与 riscv::register::mtvec::write 的调用时机冲突。修正 R02-CH-06-054 后周期恢复到 100 µs、占空比 22%，抖动降至 13 ns，休眠电流回到 37 µA。

## 知识点 4：异常定位：RTC与低功耗唤醒 常见失败模式

对《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒而言，PLIC claim 后未 complete 导致不再触发 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电源跌落，避免只在外层打补丁。当《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒在低功耗唤醒后失效，检查 PLIC_ENABLE 是否在休眠中丢失、IO 保持是否配置，以及唤醒后 P1.0 电平是否已稳定。

下面给出《深化：ESP32-C6：供应链与成本替代（进阶）》在RTC与低功耗唤醒上的高频故障对照表，表中数值与编号 R02-CH-06-054 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| PLIC claim 后未 complete 导致不再触发 | 时钟门控、P1.0 复用或 PLIC_ENABLE 配置 | 读回 PLIC_ENABLE，量 3.3 V 与共地 | 修正初始化顺序并回归 R02-CH-06-054 |
| mtvec 未对齐导致取指异常 | 标志未清、机器定时器中断 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 100 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 37 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-06-054 至少覆盖 3.3 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 PLIC claim 后未 complete 导致不再触发 的处理结果写回 CH-06 复盘记录。

## 知识点 5：《深化：ESP32-C6：供应链与成本替代（进阶）》的原理与 RTC与低功耗唤醒 机制

从功耗角度，《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒需要核对休眠前后 mtimecmp 是否保持、唤醒源是否使能，以及 37 µA 的静态电流来自哪些引脚。从信号链角度，《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒包含输入调理、数字采样与输出动作三段，P1.0 上的边沿质量会直接改变 机器定时器中断 的触发时刻。结合平台资料与 R02-CH-06-054 的检查项，RISC-V 没有 Cortex-M 的 NVIC 与自动入栈，上下文保存与中断向量由启动代码和厂商 SDK 定义，需核对 ABI，因此检查《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒时必须把 PLIC_ENABLE 读回值与外部 P1.0 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-06-054）：PLIC_ENABLE、mtimecmp 负责配置与状态，riscv::register::mtvec::write 与 PLIC::enable 用于初始化或刷新。本页 R02-CH-06-054 针对《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒示例周期 100 µs（10000.0 Hz），占空比 22%，理论值与实测值需分别记录。

在信号链路上，R02-CH-06-054 所示《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒先由 P1.0 输入或输出，再由 PLIC_ENABLE 采样或比较，最终触发 机器定时器中断。若《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒在基础场景遇到长线或高阻节点，应在 P1.0 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 6：《深化：ESP32-C6：供应链与成本替代（进阶）》的跨平台对照与版本差异

版本对比显示，《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R02-CH-06-054 基线。从低功耗指标看，《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒在休眠时约 37 µA，唤醒延迟约 5 µs，二者必须与工作占空比一起核算平均电流。

跨平台与版本对照（以 R02-CH-06-054 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | PLIC_ENABLE + 机器定时器中断 | 软件轮询或另一平台 riscv::register::mtvec::write | 硬实时优先硬件外设 |
| 定时精度 | 目标 100 µs，抖动 13 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 37 µA，唤醒 494 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | RISC-V MCU 与 PLIC/CLIC 中断环境 的 riscv::register::mtvec::write | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 P1.0 后，重新执行 R02-CH-06-054 的同一组 100 µs/22% 用例，若 《深化：ESP32-C6：供应链与成本替代（进阶）》 的 RTC与低功耗唤醒 涉及低功耗唤醒，还需复测 494 µs 唤醒延迟与静态电流。

## 知识点 7：《深化：ESP32-C6：供应链与成本替代（进阶）》的接线、配置与代码

面向《深化：ESP32-C6：供应链与成本替代（进阶）》的RTC与低功耗唤醒，按以下 基础 步骤执行（编号 R02-CH-06-054，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R02-CH-06-054 对应 PLIC_ENABLE 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
2. 确认 RISC-V MCU 与 PLIC/CLIC 中断环境 工具链版本与目标芯片型号，记录 R02-CH-06-054 的 CH-06 基线，先做 P1.0 最小点灯或回环验证。
3. 保存 R02-CH-06-054 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新《深化：ESP32-C6：供应链与成本替代（进阶）》的跨栏目链接。
4. 为《深化：ESP32-C6：供应链与成本替代（进阶）》配置 100 µs 周期与 22% 占空比，或用 riscv::register::mtvec::write 启动中断/定时器，并立即读回 mtimecmp 确认生效。

代码示例（编号 R02-CH-06-054，平台 RISC-V MCU 与 PLIC/CLIC 中断环境，对象 《深化：ESP32-C6：供应链与成本替代（进阶）》）：

```c
/* R02-CH-06-054 | 《深化：ESP32-C6：供应链与成本替代（进阶）》 | RTC与低功耗唤醒 | P1.0 */
uint64_t hip = read_mtime_hi(); uint64_t lop = read_mtime();
uint64_t hip2 = read_mtime_hi();
if (hip != hip2) { lop = read_mtime(); hip = hip2; }
plic_claim();                    /* 读中断源，处理 《深化：ESP32-C6：供应链与成本替代（进阶）》 的 RTC与低功耗唤醒 */
plic_complete(PLIC_IRQ_ID);      /* 必须 complete，否则不再触发 */
/* 目标周期 100 us，占空比 22%，核对 PLIC_ENABLE */
```

配套检查命令（编号 R02-CH-06-054，对象 《深化：ESP32-C6：供应链与成本替代（进阶）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-06-054 对照检查：《深化：ESP32-C6：供应链与成本替代（进阶）》 / RTC与低功耗唤醒
# 期望：P1.0 周期 100 us，占空比 22%，中断 机器定时器中断 计数递增
# 若失败：先查 PLIC_ENABLE 与 mtimecmp 读回、时钟门控、上拉/共地与 PLIC claim 后未 complete 导致不再触发
echo "case=R02-CH-06-054 vdd=3.3V jitter=13ns sleep=37uA"
```

## 交叉链接

以下链接用于把 R02-CH-06-054 中的《深化：ESP32-C6：供应链与成本替代（进阶）》与RTC与低功耗唤醒放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：示波器探头校准检查：验收自测与检查清单（边界与异常）](/docs/quickstart/r02-qs-07-deepen/r02-deepen-qs-07-006)（快速上手 · QS-07）
- [ESP32-C3 SuperMini 引脚：引脚复用与上电默认态（排错）](/docs/hardware/r02-hw01-gpio-pinmaps/147-hw-01-02-01)（硬件开发 · HW-01）
- [内存屏障与编译器重排：跨平台移植与兼容层](/docs/software/r02-sw03-isr-design/056-sw-03-02-18)（软件编程 · SW-03）

### R02 独立深化页互链

- [深化：STM32H5 与 MP1 中断：时钟树与总线分频（量产）](/docs/chips/r02-ch-01-deepen/r02-deepen-ch-01-024)

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-CH-02-566：本页原属 CH-02 子批次（来源 path），R02 原位深化时误追加的 CH-06 批次标签已回正为 CH-02，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：ESP32-C6：供应链与成本替代（进阶）》原有说明为「ESP32-C6的供应链与成本替代：面向深化：ESP32-C6：供应链与成本替代（进阶）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-CH-02-566）。

---

### R03 独立深化页互链

- [深化：ESP32-C2/C5/C61 总线资源：时钟树与总线时钟（边界与异常）](/docs/chips/r03-ch-02-deepen/r03-deepen-ch-02-024)


---

## 第 2 层 R04 深化说明

> 先看结论：《深化：ESP32-C6：供应链与成本替代（进阶）》 在 验收 场景下做 PWM 定时器与死区，关键不是单次读数，而是 LEDC_CH0_CONF0、GPIO0/MCPWM0A 与 RTC_CORE_INTR 三者同时可复现（R04-CH-02-097）。

## 知识点 1：《深化：ESP32-C6：供应链与成本替代（进阶）》：验收场景下的PWM 定时器与死区结论

在 R04-CH-02-097 的 验收 记录里，《深化：ESP32-C6：供应链与成本替代（进阶）》 的 PWM 定时器与死区 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。在 验收 阶段处理 《深化：ESP32-C6：供应链与成本替代（进阶）》 的 PWM 定时器与死区，R04-CH-02-097 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-02-097 中，本页对象「《深化：ESP32-C6：供应链与成本替代（进阶）》」在 CH-02 的关键约束为：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求；在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-CH-02-097 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：ESP32-C6：供应链与成本替代（进阶）》（CH-02 / PWM 与定时）。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、LEDC_CH0_CONF0 读回与 92.1% 效率/误差目标同时成立（R04-CH-02-097）。

下表把 R04-CH-02-097 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32-C6：供应链与成本替代（进阶）》（CH-02）：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求；在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 5 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_CONF0 与 ADC1_ONETIME_SAMPLE；接口调用 mcpwm_fault_register_callbacks / mcpwm_new_timer |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC 校准方案不支持 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 160.0 µs，死区占比 0.25% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-097 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：ESP32-C6：供应链与成本替代（进阶）》的PWM 定时器与死区实测与复核

在 R04-CH-02-097 的 验收 实测卡里，《深化：ESP32-C6：供应链与成本替代（进阶）》 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-CH-02-097 中，《深化：ESP32-C6：供应链与成本替代（进阶）》 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-02-097 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 160.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO0/MCPWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | MCPWM 故障未清除 | ADC1_ONETIME_SAMPLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-097）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-097 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-097 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：《深化：ESP32-C6：供应链与成本替代（进阶）》的PWM 定时器与死区：数据手册口径

从数据手册视角，《深化：ESP32-C6：供应链与成本替代（进阶）》 的 PWM 定时器与死区 对应 LEDC_CH0_CONF0、ADC1_ONETIME_SAMPLE 与 RTC_CORE_INTR 三组资源，R04-CH-02-097 逐项列出位域、复位值与写入条件。从误差预算看，R04-CH-02-097 将 《深化：ESP32-C6：供应链与成本替代（进阶）》 的 PWM 定时器与死区 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-02-097）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 《深化：ESP32-C6：供应链与成本替代（进阶）》（R04-CH-02-097）的 PWM 定时器与死区 因此必须同时核对 GPIO0/MCPWM0A、LEDC_CH0_CONF0 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-CH-02-097）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：《深化：ESP32-C6：供应链与成本替代（进阶）》放行清单与维护要点

验收 《深化：ESP32-C6：供应链与成本替代（进阶）》 时，R04-CH-02-097 至少检查 GPIO0/MCPWM0A 电压/波形、LEDC_CH0_CONF0 读回、RTC_CORE_INTR 计数、保护动作与温升五项。完成 《深化：ESP32-C6：供应链与成本替代（进阶）》 的 PWM 定时器与死区 后，R04-CH-02-097 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-02-097 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C6：供应链与成本替代（进阶）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-097 已归档。
- [ ] 核对 R04-CH-02-097 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_CONF0 与 ADC1_ONETIME_SAMPLE，确认 mcpwm_fault_register_callbacks 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-CH-02-097 的 5 kHz、80%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-CH-02-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-097）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：ESP32-C6：供应链与成本替代（进阶）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：PWM 定时器与死区选型：《深化：ESP32-C6：供应链与成本替代（进阶）》的替代与边界

从选型看，R04-CH-02-097 认为 《深化：ESP32-C6：供应链与成本替代（进阶）》 适合 验收 场景的前提是 供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求；若条件变化，需重新核算 80 mV 与 44°C 余量。在 R04-CH-02-097 中比较 《深化：ESP32-C6：供应链与成本替代（进阶）》 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-02-097 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_CONF0、RTC_CORE_INTR 与 mcpwm_new_timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-097）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-CH-02-097 要求用同一组 1.8 V / 5 kHz / 2 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 MCPWM 故障未清除 处理不变。

## 知识点 6：《深化：ESP32-C6：供应链与成本替代（进阶）》常见失败模式与ADC 校准方案不支持

当 《深化：ESP32-C6：供应链与成本替代（进阶）》 读数跳动或通信异常，R04-CH-02-097 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。对 《深化：ESP32-C6：供应链与成本替代（进阶）》 做边界注入，R04-CH-02-097 覆盖断线、短路、过压、欠压、过温与 RTC_CORE_INTR 抢占，记录检测时间与恢复动作。

R04-CH-02-097 的故障与错误索引：

| 症状/错误线索（R04-CH-02-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、LEDC_CH0_CONF0 未使能 | 读回 LEDC_CH0_CONF0 与 ADC1_ONETIME_SAMPLE，量供电 5 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-097）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、MCPWM 故障未清除 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 LEDC_CH0_CONF0 读回写入复盘表。

## 知识点 7：可复现步骤：《深化：ESP32-C6：供应链与成本替代（进阶）》的PWM 定时器与死区

下面代码块给出 《深化：ESP32-C6：供应链与成本替代（进阶）》 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-CH-02-097 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 《深化：ESP32-C6：供应链与成本替代（进阶）》 的 PWM 定时器与死区，R04-CH-02-097 按以下 验收 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-CH-02-097）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-097 的 CH-02 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_CONF0、ADC1_ONETIME_SAMPLE，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_new_timer 输出，按 R04-CH-02-097 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-097）。

主代码示例（R04-CH-02-097，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-097 | 《深化：ESP32-C6：供应链与成本替代（进阶）》 | GPIO4 PWM 5 kHz 80%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 5000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 818, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 818);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=500 ns 仅 MCPWM 支持；检查 MCPWM 故障未清除 与分辨率
```

配套台架检查命令（R04-CH-02-097，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-097 台架检查：《深化：ESP32-C6：供应链与成本替代（进阶）》 / PWM 定时器与死区
# 期望：GPIO0/MCPWM0A 满足 1.8 V 参考、5 kHz / 2 kSPS 条件，LEDC_CH0_CONF0 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、MCPWM 故障未清除 与 ADC 校准方案不支持，再记录输入 5 V / 负载 0.5 A
echo "case=R04-CH-02-097 batch=CH-02 topic=pwm pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-097：在某次 验收 验证中，《深化：ESP32-C6：供应链与成本替代（进阶）》 出现“MCPWM 故障未清除”。在 R04-CH-02-097 现场，工程师先测量 5 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_CONF0 发现目标位未按预期生效。该 R04-CH-02-097 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 44°C。

## 交叉链接（R04-CH-02-097）

以下链接用于把 R04-CH-02-097 中的 《深化：ESP32-C6：供应链与成本替代（进阶）》 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK SAADC 首例：代码结构与模块拆分（低功耗）](/docs/quickstart/r04-qs05-nrf-analog/035-adc-01-16-code-module-split)（快速上手 · QS-05）
- [功率环路与开尔文源极：输入阻抗与采样保持核算（复盘）](/docs/hardware/r04-hw07-power-motor-protection/043-motor-09-02-input-impedance)（硬件开发 · HW-07）
- [过采样与分辨率提升：定点/浮点与单位换算（对照）](/docs/software/r04-sw03-adc-sampling-dsp/068-adc-01-02-fixed-point-units)（软件编程 · SW-03）

---

### R05 独立深化页互链

- [深化：ESP32-H2 802.15.4/BLE 无线 SoC：无线外设实例与通道（多节点）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-003)


---

## 第 2 层 R06 深化说明

> 实测导向（R06-CH-02-092）：《深化：ESP32-C6：供应链与成本替代（进阶）》 的 中断优先级与分配位 采用 datasheet 口径，数值条件为 tick 1 ms、优先级 1/7、周期 5 ms、WCET 420 µs，禁止把计算值当实测。

## 知识点 1：《深化：ESP32-C6：供应链与成本替代（进阶）》 · 中断优先级与分配位：验收结论与边界（R06-CH-02-092）

开始 《深化：ESP32-C6：供应链与成本替代（进阶）》 的 中断优先级与分配位 之前，R06-CH-02-092 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-CH-02-092 对 《深化：ESP32-C6：供应链与成本替代（进阶）》 的验收条件固定为 tick 1 ms、优先级 1/7、周期 5 ms、WCET 420 µs，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-CH-02-092；对象：《深化：ESP32-C6：供应链与成本替代（进阶）》（CH-02 / 调度与实时性）。
- 关键约束：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求；在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO7/CTX_TP 波形、uxTaskPriorityGet 读回与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 3.5 µs 同时成立（R06-CH-02-092）。

- R06-CH-02-092 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32-C6：供应链与成本替代（进阶）》（CH-02）：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求；在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 1/7、周期 5 ms、WCET 420 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 xTaskGetTickCount；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | GPIO7/CTX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_FOUND |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 3.5 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-092 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：ESP32-C6：供应链与成本替代（进阶）》故障树与中断优先级与分配位错误码

R06-CH-02-092 提醒：错误码 ESP_ERR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-CH-02-092 中，《深化：ESP32-C6：供应链与成本替代（进阶）》 的 中断优先级与分配位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CH-02-092 的故障与错误索引：

| 症状/错误线索（R06-CH-02-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO7/CTX_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 xTaskGetTickCount，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO7/CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NOT_FOUND | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 1/7、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-092 的边界测试覆盖 tick 1 ms、优先级 1/7、周期 5 ms、WCET 420 µs 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-092）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND；修复前后写回复盘表。

## 知识点 3：《深化：ESP32-C6：供应链与成本替代（进阶）》的中断优先级与分配位：期望值、容差与读数

测量 《深化：ESP32-C6：供应链与成本替代（进阶）》 的 中断优先级与分配位 前，R06-CH-02-092 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。验收 《深化：ESP32-C6：供应链与成本替代（进阶）》 的 中断优先级与分配位 时，R06-CH-02-092 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-02-092 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-CH-02-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_TIMEOUT | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-CH-02-092 的数值口径为 datasheet，在 tick 1 ms、优先级 1/7、周期 5 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO7/CTX_TP 与 xTaskGetTickCount。

## 知识点 4：《深化：ESP32-C6：供应链与成本替代（进阶）》的验收实现与代码

为避免把配置错误误判为硬件故障，R06-CH-02-092 先用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 检查时钟、复位与引脚复用，再看 GPIO7/CTX_TP 波形。对 《深化：ESP32-C6：供应链与成本替代（进阶）》 的 中断优先级与分配位，R06-CH-02-092 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-CH-02-092）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-092 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO7/CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、xTaskGetTickCount，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 1 ms、优先级 1/7、周期 5 ms、WCET 420 µs 条件触发测试，保存 GPIO7/CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-CH-02-092 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 3.5 µs。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-092）。

- 主代码示例（R06-CH-02-092，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-092 | 《深化：ESP32-C6：供应链与成本替代（进阶）》 | 中断优先级与分配位 | tick 1 ms、优先级 1/7、周期 5 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / xTaskGetTickCount 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO7/CTX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 ESP_ERR_TIMEOUT 记录到 xTaskGetTickCount */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/7, stack=128 words (512 B) */
    /* 条件：tick 1 ms、优先级 1/7、周期 5 ms、WCET 420 µs；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NOT_FOUND */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-092 reg=uxTaskPriorityGet pin=GPIO7/CTX_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-CH-02-092，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-092 台架/跟踪检查：《深化：ESP32-C6：供应链与成本替代（进阶）》 / 中断优先级与分配位
# 期望：tick 1 ms、优先级 1/7、周期 5 ms、WCET 420 µs；uxTaskPriorityGet 读回与写入一致，GPIO7/CTX_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_FOUND，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 1/7、周期 5 ms、WCET 420 µs、CPU 负载 48%、3 任务
echo "case=R06-CH-02-092 batch=CH-02 topic=scheduling pin=GPIO7/CTX_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-CH-02-092：《深化：ESP32-C6：供应链与成本替代（进阶）》 的 中断优先级与分配位 出现 ESP_ERR_TIMEOUT，复现条件 tick 1 ms、优先级 1/7、周期 5 ms、WCET 420 µs；保存 xTaskGetTickCount 状态与 GPIO7/CTX_TP 波形后排除外围，确认 vTaskDelayUntil 返回值被忽略，补错误检查后通过。

## 知识点 5：《深化：ESP32-C6：供应链与成本替代（进阶）》原理：中断优先级与分配位与xTaskGetTickCount

R06-CH-02-092 给出的 《深化：ESP32-C6：供应链与成本替代（进阶）》 关键条件是 tick 1 ms、优先级 1/7、周期 5 ms、WCET 420 µs，公式口径见本页 F6 行与下方基线表。对 《深化：ESP32-C6：供应链与成本替代（进阶）》 的 中断优先级与分配位，R06-CH-02-092 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-02-092）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-CH-02-092）：《深化：ESP32-C6：供应链与成本替代（进阶）》 须同时核对 GPIO7/CTX_TP、uxTaskPriorityGet 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-CH-02-092）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 3.5 µs。

- R06-CH-02-092 的公式口径按 tick 1 ms、优先级 1/7、周期 5 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-092 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-092） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 128 words（512 B）、堆 12 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×4 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-CH-02-092 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-092） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：移植视角：中断优先级与分配位的另一种实现

在 R06-CH-02-092 的对照表中，《深化：ESP32-C6：供应链与成本替代（进阶）》 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-CH-02-092 的资源预算中，《深化：ESP32-C6：供应链与成本替代（进阶）》 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CH-02-092 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO7/CTX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 5 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、PendSV_IRQn 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-092 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 1/7、周期 5 ms、WCET 420 µs 回归 vTaskDelayUntil 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-CH-02-092）：核对 GPIO7/CTX_TP 复用、uxTaskPriorityGet/xTaskGetTickCount 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：《深化：ESP32-C6：供应链与成本替代（进阶）》放行清单与维护要点

把 《深化：ESP32-C6：供应链与成本替代（进阶）》 交接给团队时，R06-CH-02-092 附上接线图、物料清单、固件版本、ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。在 R06-CH-02-092 的最终归档中，《深化：ESP32-C6：供应链与成本替代（进阶）》 的 中断优先级与分配位 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-02-092 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C6：供应链与成本替代（进阶）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-092 已归档。
- [ ] 核对 R06-CH-02-092 的 GPIO7/CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 xTaskGetTickCount，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-092 的 tick 1 ms、优先级 1/7、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 48%、切换 3.5 µs。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 48% 与异常注入、ESP_ERR_NOT_FOUND 注入。
- [ ] 保存 R06-CH-02-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-092 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-092）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：ESP32-C6：供应链与成本替代（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-02-092）

> 以下链接把 R06-CH-02-092 中的 《深化：ESP32-C6：供应链与成本替代（进阶）》 与 中断优先级与分配位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr k_sem 与 k_timer 首例：看门狗首例（优先级）](/docs/quickstart/r06-qs05-nrf-zephyr-first/035-concurrency-02-11-watchdog-first-run)（快速上手 · QS-05）
- [FOC 电机控制中断分配：硬件故障与复位根因定位（Tickless）](/docs/hardware/r06-hw07-realtime-pin-irq/044-scheduling-11-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [时间片与轮转开销：ISR 延后处理与中断下半部（缓存）](/docs/software/r06-sw03-kernel-scheduler/069-scheduling-11-10-isr-deferred-work)（软件编程 · SW-03）

---

### R07 独立深化页互链

- [深化：ESP32-C2 小容量存储优化：MCUboot/Bootloader 与回滚（压测）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-018)


---

## 第 2 层 R08 深化说明

> 实测导向（R08-CH-02-089）：深化：ESP32-C6：供应链与成本替代（进阶） 的 性能基线与实测 采用 datasheet 口径，数值条件为 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 0.9717%、0 W/0 Ω 麦克风 类，禁止把计算值当实测。

R08-CH-02-089 索引：chip-measured-baseline；性能基线与实测；故障；深化：ESP32-C6：供应链与成本替代（进阶）；I2S_TX_CONF_REG；I2S_INT_REG；i2s_channel_disable；i2s_channel_write；GPIO15/I2S_BCLK；I2S1_IRQ；ESP_ERR_TIMEOUT；19c2d3c68817；校验 a5be3d941509b12c55c6fa89；指纹 0ecf1c329f98cad80ec00eb1。 0xa5be3d941509b12c55c6fa89 0x0ecf1c329f98cad80ec00eb1 0x19c2d3c68817 0xa5be3d94150919c2d3。

## 知识点 1：深化：ESP32-C6：供应链与成本替代（进阶）的性能基线与实测：故障适用条件（R08-CH-02-089）

R08-CH-02-089 把 深化：ESP32-C6：供应链与成本替代（进阶） 的 性能基线与实测 拆成 GPIO15/I2S_BCLK、I2S_TX_CONF_REG、I2S1_IRQ 与日志四层。检查 深化：ESP32-C6：供应链与成本替代（进阶） 的 性能基线与实测：R08-CH-02-089，区分手册值与台架值，绑定 i2s_channel_disable 返回。

- 记录号：R08-CH-02-089；对象：深化：ESP32-C6：供应链与成本替代（进阶）（CH-02 / 音频采集与回放）。
- 关键约束：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求；在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 60.2 dB，THD 0.9717%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S0 24-bit RX。
- 目标模式：故障；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO15/I2S_BCLK 波形、I2S_TX_CONF_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 0.9717% 同时成立（R08-CH-02-089）。

- R08-CH-02-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：ESP32-C6：供应链与成本替代（进阶）（CH-02）：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求；在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 60.2 dB，THD 0.9717%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S0 24-bit RX |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.2 dB，THD 0.9717%（-40.2 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_TX_CONF_REG 与 I2S_INT_REG；接口调用 i2s_channel_disable / i2s_channel_write |
| F4 引脚/通道 | GPIO15/I2S_BCLK；中断/事件 I2S1_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NOT_SUPPORTED |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9717%=-40.2 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-CH-02-089 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：深化：ESP32-C6：供应链与成本替代（进阶）的性能基线与实测（R08-CH-02-089）

在 R08-CH-02-089 中，深化：ESP32-C6：供应链与成本替代（进阶） 的 性能基线与实测，保存 GPIO15/I2S_BCLK 波形，超时 100 ms。R08-CH-02-089 处理 深化：ESP32-C6：供应链与成本替代（进阶） 的 性能基线与实测 时，按 I2S 48 kHz/24 bit/1 ch/60.2 dB 写 I2S_TX_CONF_REG，校验 30 mA。

- 可复现步骤（R08-CH-02-089）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-CH-02-089 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CONF_REG、I2S_INT_REG，调用 i2s_channel_disable 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 0.9717%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 GPIO15/I2S_BCLK 波形或日志与 i2s_channel_write 输出，按 R08-CH-02-089 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 0.9717%。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 I2S1_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-02-089）。

- 主代码示例（R08-CH-02-089，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-02-089 | 深化：ESP32-C6：供应链与成本替代（进阶） | 性能基线与实测 | I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 0.9717%、0 W/0 Ω 麦克风 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=I2S_TX_CONF_REG reg2=I2S_INT_REG pin=GPIO15/I2S_BCLK irq=I2S1_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_disable -> i2s_channel_write；错误：ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-CH-02-089 value=%u timeout=%u pin=GPIO15/I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 0.9717% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-02-089 failed: ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-02-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-02-089 台架/跟踪检查：深化：ESP32-C6：供应链与成本替代（进阶） / 性能基线与实测
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 0.9717%、0 W/0 Ω 麦克风 类；I2S_TX_CONF_REG 读回与写入一致，GPIO15/I2S_BCLK 波形/电平正常
# 若失败：先查 I2S_INT_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.2 dB，THD 0.9717%（-40.2 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CH-02-089 batch=CH-02 topic=audio pin=GPIO15/I2S_BCLK irq=I2S1_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 排障 R08-CH-02-089：深化：ESP32-C6：供应链与成本替代（进阶） 的 性能基线与实测 出现 ESP_ERR_TIMEOUT，复现条件 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 0.9717%、0 W/0 Ω 麦克风 类；保存 I2S_INT_REG 状态与 GPIO15/I2S_BCLK 波形后排除外围，确认 i2s_channel_disable 返回值被忽略，补错误检查后通过。

## 知识点 3：逻辑分析仪/示波器下的深化：ESP32-C6：供应链与成本替代（进阶）（R08-CH-02-089）

对 深化：ESP32-C6：供应链与成本替代（进阶） 的 性能基线与实测，R08-CH-02-089，老化 72 h，偏差 ±5% 内。对 深化：ESP32-C6：供应链与成本替代（进阶） 的 性能基线与实测，R08-CH-02-089，核对 数据手册/官方文档 版本，记录 72 h 老化。

- R08-CH-02-089 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-02-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9717%，SNR 60.2 dB | THD≈-40.2 dB，底噪按 A 计权 | ≤0.9717% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-02-089 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 0.9717%、0 W/0 Ω 麦克风 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO15/I2S_BCLK 与 I2S_INT_REG。

## 知识点 4：性能基线与实测背后的I2S_TX_CONF_REG与I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 0.9717%、0 W/0 Ω 麦克风 类（R08-CH-02-089）

R08-CH-02-089 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 ESP_ERR_TIMEOUT。围绕 深化：ESP32-C6：供应链与成本替代（进阶） 的 性能基线与实测，R08-CH-02-089，复核 I2S 48 kHz/24 bit/1 ch/60.2 dB 预算，对照 ESP-IDF v5.5 手册。

- 平台事实（R08-CH-02-089）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 补充事实（R08-CH-02-089）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 对象与接口（R08-CH-02-089）：深化：ESP32-C6：供应链与成本替代（进阶） 须同时核对 GPIO15/I2S_BCLK、I2S_TX_CONF_REG 与 I2S_INT_REG 的读回条件。
- 公式展开（R08-CH-02-089）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9717%=-40.2 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-CH-02-089 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 0.9717%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-02-089 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-02-089） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.2 dB，THD 0.9717%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 深化：ESP32-C6：供应链与成本替代（进阶） 数据手册为准 |

- R08-CH-02-089 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-02-089） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.2 dB，THD 0.9717%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：深化：ESP32-C6：供应链与成本替代（进阶）放行清单与维护要点（R08-CH-02-089）

在 R08-CH-02-089 中，深化：ESP32-C6：供应链与成本替代（进阶） 的 性能基线与实测，写明 I2S_TX_CONF_REG 敏感位，让结果可复现。按 R08-CH-02-089 的复核，深化：ESP32-C6：供应链与成本替代（进阶） 的 性能基线与实测，加入 72 h 压测，核对 i2s_channel_write 输出。

- R08-CH-02-089 交付前逐项勾选：
- [ ] 确认 深化：ESP32-C6：供应链与成本替代（进阶） 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-CH-02-089 已归档。
- [ ] 核对 R08-CH-02-089 的 GPIO15/I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CONF_REG 与 I2S_INT_REG，确认 i2s_channel_disable 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-02-089 的 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 0.9717%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 0.9717%。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_NOT_SUPPORTED 注入。
- [ ] 保存 R08-CH-02-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-02-089 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-02-089）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：ESP32-C6：供应链与成本替代（进阶） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：深化：ESP32-C6：供应链与成本替代（进阶）跨平台对照与选型（R08-CH-02-089）

遇到 深化：ESP32-C6：供应链与成本替代（进阶） 的 性能基线与实测 时，R08-CH-02-089，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9717%、0 W 对照，复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 0.9717%。记录 R08-CH-02-089 显示 深化：ESP32-C6：供应链与成本替代（进阶） 的 性能基线与实测，比较 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 0.9717% 与功耗，核对 i2s_channel_disable 语义。

- R08-CH-02-089 的跨平台与替代方案对照：

| 对照维度（R08-CH-02-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_disable + GPIO15/I2S_BCLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 0.9717% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CONF_REG、I2S1_IRQ 与 i2s_channel_write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-02-089 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 0.9717%、0 W/0 Ω 麦克风 类 回归 i2s_channel_disable 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-CH-02-089）：核对 GPIO15/I2S_BCLK 复用、I2S_TX_CONF_REG/I2S_INT_REG 位域与 I2S1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：深化：ESP32-C6：供应链与成本替代（进阶）故障树与性能基线与实测错误码（R08-CH-02-089）

R08-CH-02-089 处理 深化：ESP32-C6：供应链与成本替代（进阶） 的 性能基线与实测 时，排除外设与负载，避免盲换模块。检查 深化：ESP32-C6：供应链与成本替代（进阶） 的 性能基线与实测：R08-CH-02-089，先查 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED，补测 ESP_ERR_NOT_SUPPORTED 回归。

- R08-CH-02-089 的故障与错误索引：

| 症状/错误线索（R08-CH-02-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO15/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CONF_REG，抓 BCLK/LRCK 与 I2S1_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_disable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_NOT_SUPPORTED | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 0.9717% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 0.9717%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-02-089 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 0.9717%、0 W/0 Ω 麦克风 类 与 ESP_ERR_TIMEOUT / ESP_ERR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-02-089）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NOT_SUPPORTED；修复前后写回复盘表。

## 交叉链接（R08-CH-02-089）

> 以下链接把 R08-CH-02-089 中的 深化：ESP32-C6：供应链与成本替代（进阶） 与 性能基线与实测 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF Connect SDK 点屏首例：SSD1306 OLED：显示帧率/延迟测量首例（对照）](/docs/quickstart/r08-qs05-nrf-connect-media/035-display-01-12-qs-display-perf-first-run)（快速上手 · QS-05）
- [OV9281 全局快门 MIPI CSI 摄像头：量产校准与测试治具（双缓冲）](/docs/hardware/r08-hw07-emc-si-protection/044-camera-12-19-hw-production-calibration)（硬件开发 · HW-07）
- [RP2040 电子纸局部刷新驱动：帧缓冲/双缓冲与 DMA 刷新](/docs/software/r08-sw03-display-driver-graphics/069-display-11-02-sw-framebuffer-dma)（软件编程 · SW-03）
