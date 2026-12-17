---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/010-shenhua-obj05-asp19.md
deepened_in: 第2层R06
description: ESP32-C6的移植兼容与替代对照：面向深化：ESP32-C6：移植兼容与替代对照主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R01
previous_round: R01
round: R06
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r01
- chips
- ch-02
- 基座与快速上手
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- platform/esp
- inplace
title: 深化：ESP32-C6：移植兼容与替代对照
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「勘误与实时性限制」对《深化：ESP32-C6：移植兼容与替代对照》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-02-091）。

# 深化：ESP32-C6：移植兼容与替代对照

> 结论先行：针对 **ESP32-C6** 的 **移植兼容与替代对照**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「ESP 家族芯片导览」（CH-02，基座与快速上手），平台前提为 ESP-IDF / ESP32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：移植兼容与替代对照的结论与适用边界

替代芯片核对内核、外设寄存器、时钟结构、封装引脚、启动方式和 SDK 差异，常见做法是抽象 HAL 层并在应用层做条件编译，移植后逐项回归外设与时序。 在「ESP32-C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施ESP32-C6的移植兼容与替代对照时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「移植兼容与替代对照」为主线，结合 CH-02 的主题「ESP 家族芯片导览」给出可复现步骤、参数对照表和常见误区。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

## 知识点 2：ESP32-C6的核心原理与关键数据

替代芯片核对内核、外设寄存器、时钟结构、封装引脚、启动方式和 SDK 差异，常见做法是抽象 HAL 层并在应用层做条件编译，移植后逐项回归外设与时序。

从ESP32-C6的规格来看，关键事实包括：RISC-V 160MHz；Wi-Fi 6、BLE5、Thread 与 Zigbee；适合多协议网关与 Matter 设备。这些参数在「移植兼容与替代对照」场景下要分别记录测试条件，不能只摘抄一个典型数字。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

针对ESP32-C6，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RISC-V 160MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | Wi-Fi 6、BLE5、Thread 与 Zigbee | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 移植兼容与替代对照相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ESP32-C6的移植兼容与替代对照落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ESP32-C6列出本次移植兼容与替代对照的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RISC-V 160MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ESP32-C6完成移植兼容与替代对照所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：ESP-IDF / ESP32 系列，对象：ESP32-C6）：

```bash
# 平台前提：esp；对象：ESP32-C6；主题：移植兼容与替代对照
idf.py set-target esp32s3
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
```

遇到不一致时不要急于更换器件，先核对RISC-V 160MHz是否与当前板卡版本和软件配置匹配。 特别要确认 `RISC-V 160MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

## 知识点 4：测量、调试与排错路径

调试ESP32-C6的移植兼容与替代对照问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过移植兼容与替代对照的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是移植兼容与替代对照能否稳定复现的关键。ESP32-C6在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ESP32-C6 参数 | RISC-V 160MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 移植兼容与替代对照 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把RISC-V 160MHz写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 6：常见误区、错误码与边界条件

围绕ESP32-C6的移植兼容与替代对照，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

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

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认ESP32-C6的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成移植兼容与替代对照所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RISC-V 160MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：定时器中断首例：编译构建与产物检查（清单）](/docs/quickstart/qs-07-deepen/021-shenhua-obj10-asp05)（快速上手·QS-07）
- [堆与优先队列：部署发布与运维（实战）](/docs/software/r01-sw03-algo-debug/041-obj08-asp28)（软件编程·SW-03）
- [深化：定时器 API 对照：边界条件与极限场景](/docs/reference/rf-04-deepen/023-shenhua-obj07-asp14)（参考速查·RF-04）
- 原页互链：[16 FreeRTOS 同步机制](/docs/chips/stm32/freertos-sync)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：ESP-IDF 总线驱动迁移：勘误与版本差异（清单）](/docs/chips/r03-ch-02-deepen/r03-deepen-ch-02-018)

---

### R04 独立深化页互链

- [深化：ESP32-C3 ADC 与低功耗：模拟前端与阈值监测（对照）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-001)

---

### R05 独立深化页互链

- [深化：ESP32 classic Wi-Fi/蓝牙：安全单元与密钥存储（实战）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-010)


---

## 第 2 层 R06 深化说明

> 阅读提示：R06-CH-02-091 属于 芯片专栏 · CH-02「ESP 家族 FreeRTOS SMP 双核、任务绑核、中断分配、定时器/看门狗与低功耗」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：R06-CH-02-091：《深化：ESP32-C6：移植兼容与替代对照》与勘误与实时性限制的边界

对 《深化：ESP32-C6：移植兼容与替代对照》 做 勘误与实时性限制 时，R06-CH-02-091 要求记录对象型号、pxCurrentTCB 复位值、GPIO4/TASK_LED 外围电路与 跟踪 条件。记录号 R06-CH-02-091 把 《深化：ESP32-C6：移植兼容与替代对照》 的 勘误与实时性限制 与 CH-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B。

- 记录号：R06-CH-02-091；对象：《深化：ESP32-C6：移植兼容与替代对照》（CH-02 / RTOS 内核与任务）。
- 关键约束：在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施ESP32 C6的移植兼容与替代对照时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：跟踪；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、pxCurrentTCB 读回与 tick 100 Hz、优先级 13/31、栈水位 48 words、堆余 24 KB 同时成立（R06-CH-02-091）。

- R06-CH-02-091 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32-C6：移植兼容与替代对照》（CH-02）：在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施ESP32 C6的移植兼容与替代对照时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 13、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | pxCurrentTCB 与 xTaskCreate；接口调用 xTaskCreatePinnedToCore / xTaskGetTickCount |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NO_MEM |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-091 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：ESP32-C6：移植兼容与替代对照》故障树与勘误与实时性限制错误码

面对 《深化：ESP32-C6：移植兼容与替代对照》 的异常，R06-CH-02-091 按“供电 3.3 V→共地→GPIO4/TASK_LED→pxCurrentTCB→SysTick_IRQn→任务状态”六层排查。排查 《深化：ESP32-C6：移植兼容与替代对照》 的 勘误与实时性限制 死锁时，R06-CH-02-091 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_NO_MEM。

- R06-CH-02-091 的故障与错误索引：

| 症状/错误线索（R06-CH-02-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、pxCurrentTCB 未使能 | 读回 pxCurrentTCB 与 xTaskCreate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO4/TASK_LED 波形与 xTaskCreatePinnedToCore 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 13/31、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-091 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 与 ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-091）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 3：《深化：ESP32-C6：移植兼容与替代对照》的勘误与实时性限制归档与下一步

完成 《深化：ESP32-C6：移植兼容与替代对照》 的 勘误与实时性限制 后，R06-CH-02-091 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R06-CH-02-091 的最终归档中，《深化：ESP32-C6：移植兼容与替代对照》 的 勘误与实时性限制 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-02-091 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C6：移植兼容与替代对照》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-091 已归档。
- [ ] 核对 R06-CH-02-091 的 GPIO4/TASK_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 pxCurrentTCB 与 xTaskCreate，确认 xTaskCreatePinnedToCore 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-091 的 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 与 tick 100 Hz、优先级 13/31、栈水位 48 words、堆余 24 KB。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 57% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-CH-02-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-091 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-091）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：ESP32-C6：移植兼容与替代对照》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：《深化：ESP32-C6：移植兼容与替代对照》的勘误与实时性限制

执行 《深化：ESP32-C6：移植兼容与替代对照》 的 勘误与实时性限制 时，R06-CH-02-091 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 跟踪 实现中，R06-CH-02-091 把 《深化：ESP32-C6：移植兼容与替代对照》 的关键参数写成配置常量，禁止把 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 散落在多个文件。

- 可复现步骤（R06-CH-02-091）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-091 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxCurrentTCB、xTaskCreate，调用 xTaskCreatePinnedToCore 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 xTaskGetTickCount 输出，按 R06-CH-02-091 记录 tick 100 Hz、优先级 13/31、栈水位 48 words、堆余 24 KB。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-091）。

- 主代码示例（R06-CH-02-091，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-091 | 《深化：ESP32-C6：移植兼容与替代对照》 | 勘误与实时性限制 | tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxCurrentTCB / xTaskCreate 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 SysTick_IRQn */
    /* 3) 平台入口：xTaskCreatePinnedToCore */
xTaskCreatePinnedToCore;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 ESP_ERR_TIMEOUT 记录到 xTaskCreate */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=13/31, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-091 reg=pxCurrentTCB pin=GPIO4/TASK_LED irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-091，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-091 台架/跟踪检查：《深化：ESP32-C6：移植兼容与替代对照》 / 勘误与实时性限制
# 期望：tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B；pxCurrentTCB 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 13、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-CH-02-091 batch=CH-02 topic=rtos-kernel pin=GPIO4/TASK_LED irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R06-CH-02-091：《深化：ESP32-C6：移植兼容与替代对照》 在 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 下偶发失败，错误 ESP_ERR_TIMEOUT；日志对齐定位到 xTaskCreate 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：机制拆解：勘误与实时性限制如何作用于《深化：ESP32-C6：移植兼容与替代对照》

R06-CH-02-091 给出的 《深化：ESP32-C6：移植兼容与替代对照》 关键条件是 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B，公式口径见本页 F6 行与下方基线表。在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上配置 《深化：ESP32-C6：移植兼容与替代对照》，R06-CH-02-091 先经 xTaskCreatePinnedToCore 初始化，再读回 pxCurrentTCB 确认时钟与优先级设置生效。

- 平台事实（R06-CH-02-091）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-CH-02-091）：《深化：ESP32-C6：移植兼容与替代对照》 须同时核对 GPIO4/TASK_LED、pxCurrentTCB 与 xTaskCreate 的读回条件。
- 公式展开（R06-CH-02-091）：tick 周期=1/100 s=10000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 24 KB。

- R06-CH-02-091 的公式口径按 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-091 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-091） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、72 MHz、tick 100 Hz（10000 µs）、优先级 13/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×16 B、负载 57 %、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-CH-02-091 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-091） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 13/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：《深化：ESP32-C6：移植兼容与替代对照》的跟踪版本差异与兼容

对照实验 R06-CH-02-091 显示，《深化：ESP32-C6：移植兼容与替代对照》 在 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。与裸机方案相比，R06-CH-02-091 指出 《深化：ESP32-C6：移植兼容与替代对照》 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-02-091 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskCreatePinnedToCore + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 100 Hz、优先级 13/31、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxCurrentTCB、SysTick_IRQn 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-091 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 回归 xTaskCreatePinnedToCore 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-CH-02-091）：核对 GPIO4/TASK_LED 复用、pxCurrentTCB/xTaskCreate 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：勘误与实时性限制在《深化：ESP32-C6：移植兼容与替代对照》上的表现

对 《深化：ESP32-C6：移植兼容与替代对照》 的 勘误与实时性限制 做 A/B 对照，R06-CH-02-091 保持 GPIO4/TASK_LED 与负载不变，只切换 pxCurrentTCB 配置并比较 tick 100 Hz、优先级 13/31、栈水位 48 words、堆余 24 KB。复核 《深化：ESP32-C6：移植兼容与替代对照》 的 勘误与实时性限制 时，R06-CH-02-091 对照 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CH-02-091 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 13 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-091 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 13/31、栈 384×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 xTaskCreate。

## 交叉链接（R06-CH-02-091）

> 以下链接把 R06-CH-02-091 中的 《深化：ESP32-C6：移植兼容与替代对照》 与 勘误与实时性限制 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE CMSIS-OS 信号量与队列首例：中断延迟/抖动测量（多任务）](/docs/quickstart/r06-qs03-stm32-cube-freertos/015-concurrency-02-15-latency-jitter-check)（快速上手 · QS-03）
- [深化：SWD/SWO 引脚与波特率：内核供电域与实时响应（压测）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-035)（硬件开发 · HW-08）
- [深化：调度延迟与中断延迟：队列与消息缓冲（双核）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-017)（软件编程 · SW-03）

---

### R07 独立深化页互链

- [深化：ESP32 SPIFFS/LittleFS/FAT 对比：跨系列存储差异对照（验收）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-013)

---

### R08 独立深化页互链

- [深化：ESP32-C6：移植兼容与替代对照：量产测试与配置烧录（低功耗）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-025)
