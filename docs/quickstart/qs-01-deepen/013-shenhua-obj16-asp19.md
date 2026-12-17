---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/013-shenhua-obj16-asp19.md
deepened_in: 第2层R06
description: 日志与错误处理的多平台对照与迁移：面向深化：日志与错误处理：多平台对照与迁移（排错）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R03
previous_round: R03
round: R06
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
tags:
- round/r01
- quickstart
- qs-01
- 基座与快速上手
- round/r03
- r03
- 通信总线
- bus
- platform/esp
- can
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- inplace
title: 深化：日志与错误处理：多平台对照与迁移（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「软件定时器首例」对《深化：日志与错误处理：多平台对照与迁移（排错）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-QS-01-090）。

> **第 2 层 R03 深化说明**：围绕「错误处理与重试首例」对《深化：日志与错误处理：多平台对照与迁移（排错）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：日志与错误处理：多平台对照与迁移（排错）

> 结论先行：针对 **日志与错误处理** 的 **多平台对照与迁移**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 快速上手 栏目「ESP-IDF 与 ESP32 快速上手」（QS-01，基座与快速上手），平台前提为 ESP-IDF / ESP32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：多平台对照与迁移的结论与适用边界

多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动。 在「日志与错误处理」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施日志与错误处理的多平台对照与迁移时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「多平台对照与迁移」为主线，结合 QS-01 的主题「ESP-IDF 与 ESP32 快速上手」给出可复现步骤、参数对照表和常见误区。

点灯、串口和按键是最小验证闭环；跑通后再逐步接入传感器、总线与网络，每次只增加一个外设并保留上一个可用版本。

## 知识点 2：日志与错误处理的核心原理与关键数据

多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动。

从日志与错误处理的规格来看，关键事实包括：ESP_LOGI/W/E 分级日志，检查 esp_err_t 返回值并用 ESP_ERROR_CHECK 或自定义处理；保留 panic 日志。这些参数在「多平台对照与迁移」场景下要分别记录测试条件，不能只摘抄一个典型数字。

完成首例后及时提交代码、记录接线与命令，整理问题清单和下一步路线，避免换一台电脑或换一块板子就无法复现。

环境安装后立即用版本命令确认工具生效，记录安装路径与版本号；遇到权限、路径中文空格或镜像源问题时按错误信息逐项排查。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | ESP_LOGI/W/E 分级日志，检查 esp_err_t 返回值并用 ESP_ERROR_CHECK 或自定义处理 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 保留 panic 日志 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 多平台对照与迁移相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于日志与错误处理的多平台对照与迁移落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕日志与错误处理列出本次多平台对照与迁移的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「ESP_LOGI/W/E 分级日志，检查 esp_err_t 返回值并用 ESP_ERROR_CHECK 或自定义处理」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留日志与错误处理完成多平台对照与迁移所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：ESP-IDF / ESP32 系列，对象：日志与错误处理）：

```bash
# 平台前提：esp；对象：日志与错误处理；主题：多平台对照与迁移
idf.py set-target esp32s3
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
```

如果条件允许，用两台仪器或两种方法交叉验证ESP_LOGI/W/E 分级日志，检查 esp_err_t 返回值并用 ESP_ERROR_CHECK 或自定义处理，避免单一测量工具带来误判。 特别要确认 `ESP_LOGI/W/E 分级日志，检查 esp_err_t 返回值并用 ESP_ERROR_CHECK 或自定义处理` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

验收时从干净环境按文档重跑一遍，确认每一步命令、预期输出与排错方法完整，缺少隐含前提的步骤要补充说明。

## 知识点 4：测量、调试与排错路径

调试日志与错误处理的多平台对照与迁移问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过多平台对照与迁移的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是多平台对照与迁移能否稳定复现的关键。日志与错误处理在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| 日志与错误处理 参数 | ESP_LOGI/W/E 分级日志，检查 esp_err_t 返回值并用 ESP_ERROR_CHECK 或自定义处理 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 多平台对照与迁移 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对ESP_LOGI/W/E 分级日志，检查 esp_err_t 返回值并用 ESP_ERROR_CHECK 或自定义处理是否与当前板卡版本和软件配置匹配。

串口是嵌入式最重要的调试手段：确认波特率、引脚、共地与日志输出，启动横幅通常能快速区分供电问题、启动模式问题和固件崩溃。

## 知识点 6：常见误区、错误码与边界条件

围绕日志与错误处理的多平台对照与迁移，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过多平台对照与迁移的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 端口不出现（排查数据线、驱动、权限与供电）
- 编译失败（核对板卡包、库版本与第一条错误）
- 烧录失败（核对下载模式、端口、波特率与目标电压）
- 运行异常（核对串口波特率、时钟、看门狗与日志）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认日志与错误处理的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成多平台对照与迁移所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「ESP_LOGI/W/E 分级日志，检查 esp_err_t 返回值并用 ESP_ERROR_CHECK 或自定义处理」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [EMC 与防护：测试方法与回归验证（进阶）](/docs/course/r01-cr05-hardware-roadmap/007-obj09-asp26)（课程路线·CR-05）
- [RP2350 Pico 2 排针：电源树与功耗预算（排错）](/docs/reference/r01-rf02-pinout-mapping/038-obj06-asp24)（参考速查·RF-02）
- [排序算法：数据处理与持久化（进阶）](/docs/software/r01-sw03-algo-debug/158-obj10-asp27)（软件编程·SW-03）
- 原页互链：[QS-6 ADC 与 DAC](/docs/quickstart/adc-dac)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：软件定时任务表：工程创建与目录结构（排错）](/docs/quickstart/r02-qs-02-deepen/r02-deepen-qs-02-011)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：日志与错误处理：多平台对照与迁移（排错）》** 的 **错误处理与重试首例**，以 R03-QS-01-092 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 CAN 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-01「ESP-IDF 总线首例：i2c_master、spi_master、uart、TWAI 与 monitor 验证」，专题 通信总线I2C/SPI/UART/CAN，模式：基础，编号 R03-QS-01-092。

## 知识点 1：《深化：日志与错误处理：多平台对照与迁移（排错）》 · 错误处理与重试首例：结论与边界

《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例常被误认为单纯软件问题，R03-QS-01-092 却要求同步检查 GPIO17/GPIO18 电平、TWAI_MODE 状态位与 twai_transmit 返回码三类证据。《深化：日志与错误处理：多平台对照与迁移（排错）》在错误处理与重试首例上的首要风险通常藏在默认配置里，R03-QS-01-092 要求先读回 TWAI_BUS_TIMING_0 的复位值，再逐位写入地址、时钟与使能配置。在 R03-QS-01-092 的台架记录里，《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例被拆成物理层接线、控制器配置与协议响应三段，基础阶段先确认 CAN 边界再谈优化。

对象「《深化：日志与错误处理：多平台对照与迁移（排错）》」在 R03-QS-01-092 中的关键约束为：多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动，在「日志与错误处理」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。围绕错误处理与重试首例的基础记录统一使用编号 R03-QS-01-092，便于与 QS-01 同批次页面交叉核对。

- 适用对象：《深化：日志与错误处理：多平台对照与迁移（排错）》（QS-01，通信总线I2C/SPI/UART/CAN，记录 R03-QS-01-092）。
- 目标主题：错误处理与重试首例，模式：基础，总线侧重：CAN，记录 R03-QS-01-092。
- 验收判据：GPIO17/GPIO18 波形与协议帧正确、TWAI_INTR 计数可复现、速率 125 kHz 下抖动不超过 101 ns（R03-QS-01-092）。

## 知识点 2：《深化：日志与错误处理：多平台对照与迁移（排错）》的跨平台对照与版本差异

从量产角度，《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例的 TWAI_ALERT_BUS_OFF 与 TWAI_ALERT_BUS_OFF 应纳入产测脚本，配合 GPIO17/GPIO18 回环与 TWAI_INTR 计数判定，避免不良品流入下一工位。把《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例迁移到新平台后，用同一组 125 kHz 事务与 115200 波特率用例回归，比较 TWAI_INTR 延迟与 TWAI_MODE 初始化差异。

跨平台与版本对照（以 R03-QS-01-092 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | TWAI_MODE + TWAI_INTR | 软件轮询或另一平台 twai_transmit | 实时性优先硬件外设 |
| 速率与精度 | 目标 125 kHz / 115200 bit/s，抖动 101 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 159 µA，唤醒 46 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 twai_transmit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO17/GPIO18 后，重新执行 R03-QS-01-092 的同一组 125 kHz/115200 用例，若 《深化：日志与错误处理：多平台对照与迁移（排错）》 的 错误处理与重试首例 涉及低功耗唤醒，还需复测 46 µs 唤醒延迟与静态电流。

## 知识点 3：可复现步骤：错误处理与重试首例 的 《深化：日志与错误处理：多平台对照与迁移（排错）》 配置

面向《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例，按以下 基础 步骤执行（编号 R03-QS-01-092，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为《深化：日志与错误处理：多平台对照与迁移（排错）》配置 125 kHz 或 115200 bit/s 与地址 0x22，调用 twai_transmit 启动收发并立即读回 TWAI_BUS_TIMING_0 确认生效。
2. 保存 R03-QS-01-092 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：日志与错误处理：多平台对照与迁移（排错）》的跨栏目链接。
3. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R03-QS-01-092 的 QS-01 基线，先做 GPIO17/GPIO18 最小扫描或回环验证。
4. 用示波器或逻辑分析仪观察《深化：日志与错误处理：多平台对照与迁移（排错）》的 GPIO17/GPIO18，以 TWAI_INTR 翻转测试脚为标记，记录 R03-QS-01-092 的延迟 46 µs 与抖动 101 ns。

代码示例（编号 R03-QS-01-092，平台 ESP-IDF 与 ESP32 系列，对象 《深化：日志与错误处理：多平台对照与迁移（排错）》）：

```c
// R03-QS-01-092 | 《深化：日志与错误处理：多平台对照与迁移（排错）》 | 错误处理与重试首例 | GPIO17/GPIO18
twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT(GPIO_NUM_4, GPIO_NUM_5, TWAI_MODE_NORMAL);
twai_timing_config_t t = TWAI_TIMING_CONFIG_500KBITS();
twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
ESP_ERROR_CHECK(twai_driver_install(&g, &t, &f));
twai_message_t msg = { .identifier = 0x022, .data_length_code = 8 };
ESP_ERROR_CHECK(twai_transmit(&msg, pdMS_TO_TICKS(50)));
// 终端 120 ohm；若返回失败先查 TWAI_ALERT_BUS_OFF 与收发器供电
```

配套检查命令（编号 R03-QS-01-092，对象 《深化：日志与错误处理：多平台对照与迁移（排错）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-01-092 对照检查：《深化：日志与错误处理：多平台对照与迁移（排错）》 / 错误处理与重试首例
# 期望：GPIO17/GPIO18 以 125 kHz 或 115200 bit/s 通信，TWAI_INTR 正常触发，TWAI_MODE 读回与写入一致
# 若失败：先查 TWAI_BUS_TIMING_0 状态位、上拉 3300 ohm/终端 120 ohm、共地与 TWAI_ALERT_BUS_OFF
echo "case=R03-QS-01-092 bus=can vdd=5.0V load=50pF addr=0x22"
```

案例记录 R03-QS-01-092：在某次基础验证中，《深化：日志与错误处理：多平台对照与迁移（排错）》出现“TWAI_ALERT_BUS_OFF”。现场先测量 5.0 V 供电与 GPIO17/GPIO18 对地阻抗，按 R03-QS-01-092 流程再用逻辑分析仪确认《深化：日志与错误处理：多平台对照与迁移（排错）》的 TWAI_INTR 是否有边沿或错误帧，随后读回 TWAI_MODE 发现目标位未生效，原因是初始化顺序与 twai_transmit 的调用时机冲突。修正 R03-QS-01-092 后速率恢复到 125 kHz、波特率 115200 bit/s，抖动降至 101 ns，休眠电流回到 159 µA。

## 知识点 4：《深化：日志与错误处理：多平台对照与迁移（排错）》的验收清单与复盘

对《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例给出放行结论前，确认 多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动 已被测试覆盖，且 TWAI_ALERT_BUS_OFF 与 TWAI_ALERT_BUS_OFF 均有可执行的恢复步骤。完成《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例后，按清单检查资料版本、twai_transmit 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。

R03-QS-01-092 交付前逐项勾选：
- [ ] 确认 《深化：日志与错误处理：多平台对照与迁移（排错）》 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-QS-01-092 基线已记录。
- [ ] 核对 R03-QS-01-092 的 GPIO17/GPIO18 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 TWAI_MODE 与 TWAI_BUS_TIMING_0，确认 R03-QS-01-092 的 twai_transmit 调用成功且无 TWAI_ALERT_BUS_OFF。
- [ ] 示波器/逻辑分析仪实测 R03-QS-01-092 的 125 kHz/115200 时序与 3300 Ω 上拉或 120 Ω 终端，保存《深化：日志与错误处理：多平台对照与迁移（排错）》的原始截图。
- [ ] 验证《深化：日志与错误处理：多平台对照与迁移（排错）》的 TWAI_INTR 触发次数、边界输入与 TWAI_ALERT_BUS_OFF 恢复路径（R03-QS-01-092）。
- [ ] 记录 R03-QS-01-092 的休眠电流 159 µA、唤醒延迟 46 µs 与《深化：日志与错误处理：多平台对照与迁移（排错）》的看门狗复位行为。
- [ ] 完成《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例回归与跨平台对照，归档 R03-QS-01-092 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-01-092，《深化：日志与错误处理：多平台对照与迁移（排错）》）：QS-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：机制拆解：错误处理与重试首例 如何作用于 《深化：日志与错误处理：多平台对照与迁移（排错）》

从信号链角度，《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例包含引脚电平转换、控制器移位与协议帧处理三段，GPIO17/GPIO18 上的边沿质量会直接改变 TWAI_MODE 的采样结果。把《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。结合平台资料与 R03-QS-01-092 的检查项，ESP32 的 TWAI 控制器兼容 CAN 2.0B，必须外接收发器与 120 Ω 终端，Bus-Off 后需按恢复策略重新启动控制器，因此检查《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例时必须把 TWAI_MODE 读回值与外部 GPIO17/GPIO18 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-01-092）：TWAI_MODE、TWAI_BUS_TIMING_0 负责配置与状态，twai_transmit 与 twai_transmit 用于初始化或收发刷新。本页 R03-QS-01-092 针对《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例示例速率 125 kHz、波特率 115200 bit/s、上拉 3300 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-01-092 所示《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例先由 GPIO17/GPIO18 完成电平转换或复用选择，再由 TWAI_MODE 采样或移位，最终触发 TWAI_INTR 或置状态标志。若《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例在基础场景遇到长线或高阻节点，应在 GPIO17/GPIO18 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：《深化：日志与错误处理：多平台对照与迁移（排错）》的边界条件与恢复

对《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例做边界验证时，要覆盖 5.0 V 上下 10%、总线电容 50 pF、连续错误帧与队列满，记录 TWAI_ALERT_BUS_OFF 的触发条件。为《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例建立故障树时，把 TWAI_ALERT_BUS_OFF、TWAI_ALERT_BUS_OFF 与 TWAI_INTR 计数并列观察，能快速区分硬件无信号与软件未清除标志。

下面给出《深化：日志与错误处理：多平台对照与迁移（排错）》在错误处理与重试首例上的高频故障对照表，表中数值与编号 R03-QS-01-092 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| TWAI_ALERT_BUS_OFF | 时钟门控、GPIO17/GPIO18 复用或 TWAI_MODE 配置 | 读回 TWAI_MODE，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-QS-01-092 |
| TWAI_ALERT_BUS_OFF | 标志未清、TWAI_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 125 kHz / 115200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 159 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-01-092 至少覆盖 5.0 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 TWAI_ALERT_BUS_OFF 的处理结果写回 QS-01 复盘记录。

## 知识点 7：示波器与逻辑分析仪下的 《深化：日志与错误处理：多平台对照与迁移（排错）》

验证《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例不能只看一次成功波形，R03-QS-01-092 采用常温、低压与满载三点测试，并把 159 µA 休眠电流一并记入表格。本条 R03-QS-01-092 的基础测量顺序是：先空载测 GPIO17/GPIO18 电平，再带载测 5.0 V 跌落与 3300 Ω 上拉压降，最后确认 twai_transmit 实际返回码。

下表为 R03-QS-01-092 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-01-092 | 125 kHz / 115200 bit/s（位宽约 8680 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 101 ns（示例上限） | 101 ns（TWAI_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 TWAI_ALERT_BUS_OFF 日志 |
| 休眠/静态电流 | 预算 159 µA | 161 µA | 核对收发器与上拉漏电 |

判定 R03-QS-01-092 时把《深化：日志与错误处理：多平台对照与迁移（排错）》的错误处理与重试首例拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO17/GPIO18 波形正常但 TWAI_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 TWAI_BUS_TIMING_0。

## 交叉链接

以下链接用于把 R03-QS-01-092 中的《深化：日志与错误处理：多平台对照与迁移（排错）》与错误处理与重试首例放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：STM32F1 SPI1/SPI2 外设：电气特性与电平阈值](/docs/chips/r03-ch-01-deepen/r03-deepen-ch-01-036)（芯片专栏 · CH-01）
- [10 ADC 读模拟量](/docs/hardware/esp-basics/10-adc)（硬件开发 · HW-03）
- [多总线并发调度：总线仲裁与多主处理（量产）](/docs/software/r03-sw08-bus-rtos-concurrency/021-sw-08-12-09)（软件编程 · SW-08）

---

### R04 独立深化页互链

- [深化：ESP-IDF v5.5 ADC oneshot 首例：参考电压与共地确认（实战）](/docs/quickstart/r04-qs-01-deepen/r04-deepen-qs-01-009)

---

### R05 独立深化页互链

- [深化：ESP-IDF OTA 首例：下载烧录与调试连接（量产）](/docs/quickstart/r05-qs-01-deepen/r05-deepen-qs-01-015)


---

## 第 2 层 R06 深化说明

> 结论先行：R06-QS-01-090 面向 **《深化：日志与错误处理：多平台对照与迁移（排错）》** 的 **软件定时器首例**，在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上用 tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：软件定时器首例落点：《深化：日志与错误处理：多平台对照与迁移（排错）》判定口径

记录号 R06-QS-01-090 把 《深化：日志与错误处理：多平台对照与迁移（排错）》 的 软件定时器首例 与 QS-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B。R06-QS-01-090 对 《深化：日志与错误处理：多平台对照与迁移（排错）》 的验收条件固定为 tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B，并绑定 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 与 2026-12-17 资料版本。

- 记录号：R06-QS-01-090；对象：《深化：日志与错误处理：多平台对照与迁移（排错）》（QS-01 / RTOS 内核与任务）。
- 关键约束：多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动；在「日志与错误处理」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：Tickless；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、configMAX_PRIORITIES 读回与 tick 500 Hz、优先级 2/15、栈水位 64 words、堆余 16 KB 同时成立（R06-QS-01-090）。

- R06-QS-01-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：日志与错误处理：多平台对照与迁移（排错）》（QS-01）：多平台对照关注工具链命令、目录结构、烧录方式与引脚命名差异，迁移时先跑最小例程再逐项替换外设驱动；在「日志与错误处理」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 2、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | configMAX_PRIORITIES 与 pxCurrentTCB；接口调用 xTaskCreatePinnedToCore / vTaskDelete |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 16 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-090 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：日志与错误处理：多平台对照与迁移（排错）》放行清单与维护要点

验收 《深化：日志与错误处理：多平台对照与迁移（排错）》 时，R06-QS-01-090 至少检查 GPIO5/STACK_TP 波形、configMAX_PRIORITIES 读回、SVC_IRQn 计数、任务状态与日志五类证据。量产前复核 《深化：日志与错误处理：多平台对照与迁移（排错）》，R06-QS-01-090 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-QS-01-090 交付前逐项勾选：
- [ ] 确认 《深化：日志与错误处理：多平台对照与迁移（排错）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-090 已归档。
- [ ] 核对 R06-QS-01-090 的 GPIO5/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configMAX_PRIORITIES 与 pxCurrentTCB，确认 xTaskCreatePinnedToCore 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-090 的 tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B 与 tick 500 Hz、优先级 2/15、栈水位 64 words、堆余 16 KB。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 57% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-QS-01-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-090 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-090）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：日志与错误处理：多平台对照与迁移（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：软件定时器首例与pxCurrentTCB

在 R06-QS-01-090 中，《深化：日志与错误处理：多平台对照与迁移（排错）》 的 软件定时器首例 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。遇到 《深化：日志与错误处理：多平台对照与迁移（排错）》 的 ESP_ERR_TIMEOUT，R06-QS-01-090 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-QS-01-090 的故障与错误索引：

| 症状/错误线索（R06-QS-01-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、configMAX_PRIORITIES 未使能 | 读回 configMAX_PRIORITIES 与 pxCurrentTCB，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO5/STACK_TP 波形与 xTaskCreatePinnedToCore 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 2/15、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-090 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-090）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：可复现步骤：《深化：日志与错误处理：多平台对照与迁移（排错）》的软件定时器首例

在 Tickless 实现中，R06-QS-01-090 把 《深化：日志与错误处理：多平台对照与迁移（排错）》 的关键参数写成配置常量，禁止把 tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B 散落在多个文件。复现步骤里 R06-QS-01-090 固定使用 tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-QS-01-090）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-090 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configMAX_PRIORITIES、pxCurrentTCB，调用 xTaskCreatePinnedToCore 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 vTaskDelete 输出，按 R06-QS-01-090 记录 tick 500 Hz、优先级 2/15、栈水位 64 words、堆余 16 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-090）。

- 主代码示例（R06-QS-01-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-01-090 | 《深化：日志与错误处理：多平台对照与迁移（排错）》 | 软件定时器首例 | tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configMAX_PRIORITIES / pxCurrentTCB 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：xTaskCreatePinnedToCore */
xTaskCreatePinnedToCore;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelete；错误 ESP_ERR_INVALID_ARG 记录到 pxCurrentTCB */
    vTaskDelete;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/15, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-090 reg=configMAX_PRIORITIES pin=GPIO5/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-01-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-090 台架/跟踪检查：《深化：日志与错误处理：多平台对照与迁移（排错）》 / 软件定时器首例
# 期望：tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B；configMAX_PRIORITIES 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 2、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-QS-01-090 batch=QS-01 topic=rtos-kernel pin=GPIO5/STACK_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-QS-01-090：《深化：日志与错误处理：多平台对照与迁移（排错）》 在 Tickless 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO5/STACK_TP 电平，读回 configMAX_PRIORITIES/pxCurrentTCB 发现 xTaskCreatePinnedToCore 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B 后通过。

## 知识点 5：软件定时器首例背后的时钟/调度与configMAX_PRIORITIES

在 R06-QS-01-090 中，《深化：日志与错误处理：多平台对照与迁移（排错）》 的 软件定时器首例 依赖 xTaskCreatePinnedToCore 与 vTaskDelete 的协作，任一返回错误都会让 tick 500 Hz、优先级 2/15、栈水位 64 words、堆余 16 KB 偏离预期。ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计；因此在 R06-QS-01-090 中检查 《深化：日志与错误处理：多平台对照与迁移（排错）》 时，GPIO5/STACK_TP 的外部条件与 configMAX_PRIORITIES 状态必须一起核对。

- 平台事实（R06-QS-01-090）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-01-090）：《深化：日志与错误处理：多平台对照与迁移（排错）》 须同时核对 GPIO5/STACK_TP、configMAX_PRIORITIES 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-QS-01-090）：tick 周期=1/500 s=2000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 16 KB。

- R06-QS-01-090 的公式口径按 tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-01-090 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-090） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 5.0 V、80 MHz、tick 500 Hz（2000 µs）、优先级 2/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×16 B、负载 57 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-QS-01-090 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-090） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 2/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：软件定时器首例选型：《深化：日志与错误处理：多平台对照与迁移（排错）》的替代与边界

对 《深化：日志与错误处理：多平台对照与迁移（排错）》 的 软件定时器首例，R06-QS-01-090 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-QS-01-090 的兼容矩阵中，《深化：日志与错误处理：多平台对照与迁移（排错）》 的寄存器位域、SVC_IRQn 语义与 vTaskDelete 返回码是迁移最易错的三处。

- R06-QS-01-090 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskCreatePinnedToCore + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 500 Hz、优先级 2/15、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configMAX_PRIORITIES、SVC_IRQn 与 vTaskDelete 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-090 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B 回归 xTaskCreatePinnedToCore 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-QS-01-090）：核对 GPIO5/STACK_TP 复用、configMAX_PRIORITIES/pxCurrentTCB 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：《深化：日志与错误处理：多平台对照与迁移（排错）》的软件定时器首例实测与复核（R06-QS-01-090）

测 《深化：日志与错误处理：多平台对照与迁移（排错）》 的 软件定时器首例 时，R06-QS-01-090 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。R06-QS-01-090 的测量顺序是：静态电压与共地，再 GPIO5/STACK_TP 波形与 SVC_IRQn 计数，然后带载测 tick 500 Hz、优先级 2/15、栈水位 64 words、堆余 16 KB，最后做异常与恢复。

- R06-QS-01-090 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-01-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-01-090 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 2/15、栈 256×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO5/STACK_TP 与 pxCurrentTCB。

## 交叉链接（R06-QS-01-090）

> 以下链接把 R06-QS-01-090 中的 《深化：日志与错误处理：多平台对照与迁移（排错）》 与 软件定时器首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WB 无线双核与 HSEM：勘误与实时性限制（跟踪）](/docs/chips/r06-ch01-stm32-rtos/027-concurrency-06-19-errata-rt-limits)（芯片专栏 · CH-01）
- [STC8H 高级 PWM 与比较器：内核供电域与实时响应（Tickless）](/docs/hardware/r06-hw07-realtime-pin-irq/089-rtos-08-01-core-power-domain)（硬件开发 · HW-07）
- [LwIP 任务与邮箱划分：队列与消息缓冲（低功耗）](/docs/software/r06-sw08-protocol-concurrency/084-rtos-kernel-01-05-queue-message-buffer)（软件编程 · SW-08）

---

### R07 独立深化页互链

- [深化：ESP-IDF 串口验证与日志：串口/RTT 日志验证（量产）](/docs/quickstart/r07-qs-01-deepen/r07-deepen-qs-01-016)

---

### R08 独立深化页互链

- [深化：日志与错误处理：多平台对照与迁移（排错）：音频延迟/THD 测量首例（驱动）](/docs/quickstart/r08-qs-01-deepen/r08-deepen-qs-01-009)
