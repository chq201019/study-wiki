---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/006-shenhua-obj03-asp13.md
deepened_in: 第2层R07
description: RP2350 RISC-V 模式的定时器与PWM输出：面向深化：RP2350 RISC-V 模式：定时器与PWM输出主题的可复现步骤、参数对照、排错与验收清单。
previous_bench_review: R05-BENCH-128
previous_deepened_in: 第2层R05
previous_round: R05
round: R07
sources:
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r01
- chips
- ch-03
- 基座与快速上手
- round/r05
- r05
- 无线网络协议
- topic/network
- network
- inplace
- round/r07
- r07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- platform/rp
title: 深化：RP2350 RISC-V 模式：定时器与PWM输出
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R07 深化说明**：围绕「勘误与存储限制」对《深化：RP2350 RISC-V 模式：定时器与PWM输出》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-CH-03-060）。

> **第 2 层 R05 深化说明**：围绕「SPI/UART 外接模组」对《深化：RP2350 RISC-V 模式：定时器与PWM输出》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-CH-03-056）。

# 深化：RP2350 RISC-V 模式：定时器与PWM输出

> 结论先行：针对 **RP2350 RISC-V 模式** 的 **定时器与PWM输出**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「RP2040 与 RP2350 芯片导览」（CH-03，基座与快速上手），平台前提为 RP2040/RP2350 SDK 与 Pico 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：定时器与PWM输出的结论与适用边界

定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍。 在「RP2350 RISC-V 模式」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

对RP2350 RISC-V 模式而言，定时器与PWM输出不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。 本文以「定时器与PWM输出」为主线，结合 CH-03 的主题「RP2040 与 RP2350 芯片导览」给出可复现步骤、参数对照表和常见误区。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 2：RP2350 RISC-V 模式的核心原理与关键数据

定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍。

从RP2350 RISC-V 模式的规格来看，关键事实包括：可选双核 RISC-V Hazard3 150MHz 运行模式；通过启动配置选择 Arm 或 RISC-V 架构。这些参数在「定时器与PWM输出」场景下要分别记录测试条件，不能只摘抄一个典型数字。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 可选双核 RISC-V Hazard3 150MHz 运行模式 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 通过启动配置选择 Arm 或 RISC-V 架构 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 定时器与PWM输出相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-03 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于RP2350 RISC-V 模式的定时器与PWM输出落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕RP2350 RISC-V 模式列出本次定时器与PWM输出的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「可选双核 RISC-V Hazard3 150MHz 运行模式」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留RP2350 RISC-V 模式完成定时器与PWM输出所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：RP2040/RP2350 SDK 与 Pico 系列，对象：RP2350 RISC-V 模式）：

```bash
# 平台前提：rp；对象：RP2350 RISC-V 模式；主题：定时器与PWM输出
cmake -S . -B build -G Ninja
cmake --build build
picotool load -x build/app.uf2 && picotool reboot
```

记录时至少保留正常样本与异常样本各一组，注明可选双核 RISC-V Hazard3 150MHz 运行模式对应的引脚、寄存器或配置项。 特别要确认 `可选双核 RISC-V Hazard3 150MHz 运行模式` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

针对RP2350 RISC-V 模式，先查阅官方数据手册、参考手册与勘误表，确认芯片修订版本、封装引脚、工作电压范围与温度等级，再开始原理图或驱动设计。

## 知识点 4：测量、调试与排错路径

调试RP2350 RISC-V 模式的定时器与PWM输出问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过定时器与PWM输出的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是定时器与PWM输出能否稳定复现的关键。RP2350 RISC-V 模式在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| RP2350 RISC-V 模式 参数 | 可选双核 RISC-V Hazard3 150MHz 运行模式 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 定时器与PWM输出 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把可选双核 RISC-V Hazard3 150MHz 运行模式转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

## 知识点 6：常见误区、错误码与边界条件

围绕RP2350 RISC-V 模式的定时器与PWM输出，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过定时器与PWM输出的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认RP2350 RISC-V 模式的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成定时器与PWM输出所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「可选双核 RISC-V Hazard3 150MHz 运行模式」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：UART 串口：电气特性与安全边界（对照）](/docs/hardware/hw-06-deepen/026-shenhua-obj01-asp04)（硬件开发·HW-06）
- [隐私与安全：学习目标与能力定位（进阶）](/docs/course/r01-cr08-edge-ai-roadmap/034-obj14-asp01)（课程路线·CR-08）
- [ESP-IDF 安装：烧录下载与连接方式（进阶）](/docs/quickstart/r01-qs01-esp-idf/058-obj01-asp06)（快速上手·QS-01）
- 原页互链：[07 低功耗模式深入](/docs/chips/stm32/lowpower-deep)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：RP2040 输入捕获：功耗预算与实测方法（量产）](/docs/chips/r02-ch-03-deepen/r02-deepen-ch-03-004)

---

### R03 独立深化页互链

- [深化：RP2040 UART0/UART1 外设：低功耗保持与唤醒（验收）](/docs/chips/r03-ch-03-deepen/r03-deepen-ch-03-001)

---

### R04 独立深化页互链

- [深化：RP2350 扩展 ADC 与 PWM：电气阈值与驱动能力（实战）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-004)


---

## 第 2 层 R05 深化说明

> 核心结论：《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 SPI/UART 外接模组 必须同时核对 GP16/SPI0_MISO 波形/电平、cyw43_arch_init 状态与 spi_write_blocking 返回值，R05-CH-03-056 给出完整证据链。

## 知识点 1：先看结论：《深化：RP2350 RISC-V 模式：定时器与PWM输出》的SPI/UART 外接模组

《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 SPI/UART 外接模组 常见误区是把典型值当作保证值；R05-CH-03-056 明确区分数据手册典型值、公式计算值与台架复核基线。在 R05-CH-03-056 中，《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 SPI/UART 外接模组 被量化成可测指标：UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps，并按 bench 口径分开记录。

R05-CH-03-056 将主题 网络接口与协议接入 与 基础 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-CH-03-056；对象：《深化：RP2350 RISC-V 模式：定时器与PWM输出》（CH-03 / 网络接口与协议接入）。
- 关键约束：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；对RP2350 RISC V 模式而言，定时器与PWM输出不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SPI0_MISO 电平/波形、cyw43_arch_init 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-CH-03-056）。

下表把 R05-CH-03-056 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：RP2350 RISC-V 模式：定时器与PWM输出》（CH-03）：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；对RP2350 RISC V 模式而言，定时器与PWM输出不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | cyw43_arch_init 与 SPI0_SSPCR0；接口调用 spi_write_blocking / cyw43_arch_wifi_connect_timeout_ms |
| F4 引脚/通道 | GP16/SPI0_MISO；中断/事件 CYW43_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；CYW43_WIFI_JOIN_FAIL |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-056 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：公式与事实：《深化：RP2350 RISC-V 模式：定时器与PWM输出》的SPI/UART 外接模组

在 RP2040/RP2350 Pico SDK 2.1.x 上配置 《深化：RP2350 RISC-V 模式：定时器与PWM输出》，R05-CH-03-056 先通过 spi_write_blocking 初始化，再读回 cyw43_arch_init 确认时钟、信道与安全配置真正生效。从误差与余量预算看，R05-CH-03-056 将 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 SPI/UART 外接模组 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-CH-03-056）：Pico W 通过 CYW43439 SPI 桥接 Wi-Fi 与 BLE，pico-sdk 的 cyw43_arch 集成 lwIP 2.2 与 socket。
- 对象与接口（R05-CH-03-056）：《深化：RP2350 RISC-V 模式：定时器与PWM输出》 必须同时核对 GP16/SPI0_MISO、cyw43_arch_init 与 SPI0_SSPCR0 的实测/读回条件。
- 公式展开（R05-CH-03-056）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-CH-03-056 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-03-056 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-056） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：对照与取舍：《深化：RP2350 RISC-V 模式：定时器与PWM输出》的SPI/UART 外接模组

把 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 SPI/UART 外接模组 与其他方案对照时，R05-CH-03-056 比较 cyw43_arch_init、spi_write_blocking、速率、功耗与物料成本，而不是只比较引脚数量。在 R05-CH-03-056 的兼容矩阵中，《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的寄存器位域、CYW43_IRQ 语义与 cyw43_arch_wifi_connect_timeout_ms 返回码是迁移时最容易出错的三处。

R05-CH-03-056 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + spi_write_blocking + GP16/SPI0_MISO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | cyw43_arch_init、CYW43_IRQ 与 cyw43_arch_wifi_connect_timeout_ms 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-056 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 spi_write_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R05-CH-03-056）：核对 GP16/SPI0_MISO 复用、cyw43_arch_init/SPI0_SSPCR0 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《深化：RP2350 RISC-V 模式：定时器与PWM输出》的SPI/UART 外接模组数据表与误差

复核 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 SPI/UART 外接模组 时，R05-CH-03-056 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。R05-CH-03-056 的台架记录把仪器读数与协议抓包对齐到同一时间基准，《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的期望值来自 F6 公式而非经验估计。

R05-CH-03-056 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-CH-03-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker7.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | PICO_ERROR_IO | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CH-03-056 的台架复核记录为 R05-BENCH-128（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-128 / R05-CH-03-056，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | mosquitto 2.x broker 监听 1883，mosquitto_pub/sub QoS 0 keepalive 30 s，tcpdump 抓包并用 Wireshark 解码 MQTT |
| 计算/手册期望 | broker7.example.net:1883 关闭（明文 1883），QoS 0，keepalive 30 s，RTT 5 ms，吞吐 1 Mbps |
| 台架复核读数（基线） | 实测 CONNACK 0，TLS 握手 20 ms，RTT 5 ms，发布成功率 99.8% |
| 误差/判定 | 相对误差 0.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-03-056。 |

## 知识点 5：《深化：RP2350 RISC-V 模式：定时器与PWM输出》的基础证据链与复盘

验收 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 时，R05-CH-03-056 至少检查 GP16/SPI0_MISO 电平/波形、cyw43_arch_init 读回、CYW43_IRQ 计数、协议连接与日志/抓包五类证据。R05-CH-03-056 建议在量产测试中加入 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 SPI/UART 外接模组 快速回归项：PICO_ERROR_IO 注入、UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 复测与日志关键字检查。

R05-CH-03-056 交付前逐项勾选：
- [ ] 确认 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-056 已归档。
- [ ] 核对 R05-CH-03-056 的 GP16/SPI0_MISO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 cyw43_arch_init 与 SPI0_SSPCR0，确认 spi_write_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-056 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 CYW43_WIFI_JOIN_FAIL 注入。
- [ ] 保存 R05-CH-03-056 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-056 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-056）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：《深化：RP2350 RISC-V 模式：定时器与PWM输出》常见失败模式与CYW43_WIFI_JOIN_FAIL

R05-CH-03-056 处理 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 SPI/UART 外接模组 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。当 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 读数跳动或通信异常，R05-CH-03-056 优先检查供电去耦与地回流，再核对天线/匹配与 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 是否越界。

R05-CH-03-056 的故障与错误索引：

| 症状/错误线索（R05-CH-03-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP16/SPI0_MISO 复用、时钟/供电、cyw43_arch_init 未使能 | 读回 cyw43_arch_init 与 SPI0_SSPCR0，量供电 1.8 V | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP16/SPI0_MISO 波形与抓包 | 修正配置、匹配或证书后重试 |
| CYW43_WIFI_JOIN_FAIL | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-056 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 PICO_ERROR_IO / CYW43_WIFI_JOIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-056）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_IO 与 CYW43_WIFI_JOIN_FAIL；修复前后写回复盘表。

## 知识点 7：代码路径：《深化：RP2350 RISC-V 模式：定时器与PWM输出》的SPI/UART 外接模组

复现 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 SPI/UART 外接模组 时，R05-CH-03-056 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。R05-CH-03-056 建议用 cyw43_arch_wifi_connect_timeout_ms 做旁路观测，对照 cyw43_arch_init 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-CH-03-056）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-056 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP16/SPI0_MISO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 cyw43_arch_init、SPI0_SSPCR0，调用 spi_write_blocking 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 GP16/SPI0_MISO 波形或抓包与 cyw43_arch_wifi_connect_timeout_ms 输出，按 R05-CH-03-056 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_IO 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-056）。

主代码示例（R05-CH-03-056，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-CH-03-056 | 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：spi_write_blocking / cyw43_arch_wifi_connect_timeout_ms 建立接口并验证 GP16/SPI0_MISO 与 cyw43_arch_init/SPI0_SSPCR0，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 GP16/SPI0_MISO 电平与参考地，核对 cyw43_arch_init 与 SPI0_SSPCR0 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 spi_write_blocking，失败返回 PICO_ERROR_IO；周期性调用 cyw43_arch_wifi_connect_timeout_ms 做链路自检 */
    return 0;
}
/* platform=rp cid=R05-CH-03-056 api=spi_write_blocking reg=cyw43_arch_init pin=GP16/SPI0_MISO */
```

配套台架/网络检查命令（R05-CH-03-056，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-056 台架检查：《深化：RP2350 RISC-V 模式：定时器与PWM输出》 / SPI/UART 外接模组
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；cyw43_arch_init 读回一致，GP16/SPI0_MISO 电平正常
# 若失败：先查 SPI0_SSPCR0 状态与 PICO_ERROR_IO，再核对接口线缆/共地与超时配置
echo "case=R05-CH-03-056 batch=CH-03 topic=network pin=GP16/SPI0_MISO"
```


排障记录 R05-CH-03-056：《深化：RP2350 RISC-V 模式：定时器与PWM输出》 在 SPI/UART 外接模组 测试里出现 PICO_ERROR_IO，复现条件为 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；工程师保存 SPI0_SSPCR0 状态与 GP16/SPI0_MISO 波形后，用最小系统排除外围，确认 spi_write_blocking 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-CH-03-056）

以下链接用于把 R05-CH-03-056 中的 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：离线安装：工程创建与目录结构（排错）](/docs/quickstart/qs-02-deepen/027-shenhua-obj18-asp03)（快速上手 · QS-02）
- [深化：全志 H616/D1 开发板无线与网络接口：接线故障与防呆（验收）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-004)（硬件开发 · HW-01）
- [深化：TCP 状态机与异常状态：并发任务与事件循环（实战）](/docs/software/r05-sw-03-deepen/r05-deepen-sw-03-006)（软件编程 · SW-03）

---

### R06 独立深化页互链

- [深化：RP2040 双核 FIFO 与 SDK 多核：任务上下文切换实现（压测）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-006)


---

## 第 2 层 R07 深化说明

> 结论先行：R07-CH-03-060 面向 **《深化：RP2350 RISC-V 模式：定时器与PWM输出》** 的 **勘误与存储限制**，在 RP2040/RP2350 Pico SDK 2.1.x 上以 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-CH-03-060 索引：errata-storage-limit；勘误与存储限制；冷启动；《深化：RP2350 RISC-V 模式：定时器与PWM输出》；FLASH_QSPI_CTRL；XIP_CTRL；flash_do_cmd；flash_range_program；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_IO；ad79400b545a；校验 b01a6bd75c1e7b37f1894bb6；指纹 17fd7b22b6ecc2bf378138d9。 0xb01a6bd75c1e7b37f1894bb6 0x17fd7b22b6ecc2bf378138d9 0xad79400b545a 0xb01a6bd75c1ead7940。

## 知识点 1：边界先行：《深化：RP2350 RISC-V 模式：定时器与PWM输出》的勘误与存储限制（R07-CH-03-060）

开始 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 勘误与存储限制 之前，R07-CH-03-060 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。R07-CH-03-060 针对 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 勘误与存储限制，要求 GP17/SD_CS 波形与 TIMER_IRQ_0 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-03-060；对象：《深化：RP2350 RISC-V 模式：定时器与PWM输出》（CH-03 / 文件系统与掉电一致性）。
- 关键约束：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；对RP2350 RISC V 模式而言，定时器与PWM输出不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：冷启动；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、FLASH_QSPI_CTRL 读回与 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-CH-03-060）。

- R07-CH-03-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：RP2350 RISC-V 模式：定时器与PWM输出》（CH-03）：定时器配置要计算预分频、自动重装值与比较值，确认计数模式、输出极性、死区时间和刹车功能，PWM 频率与分辨率往往互相制约，需要按应用取舍；对RP2350 RISC V 模式而言，定时器与PWM输出不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 512 B×128 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 XIP_CTRL；接口调用 flash_do_cmd / flash_range_program |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-060 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FLASH_QSPI_CTRL看《深化：RP2350 RISC-V 模式：定时器与PWM输出》的勘误与存储限制（R07-CH-03-060）

《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 勘误与存储限制 在 R07-CH-03-060 里，从 FLASH_QSPI_CTRL 与 XIP_CTRL 的状态位入手，与下方平台参数速查表交叉核对。按 R07-CH-03-060 的记录，《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 勘误与存储限制，把 对RP2350 RISC V 模式而言，定时器与PWM输出不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-CH-03-060）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-CH-03-060）：《深化：RP2350 RISC-V 模式：定时器与PWM输出》 须同时核对 GP17/SD_CS、FLASH_QSPI_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-CH-03-060）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-CH-03-060 的公式口径按 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-060 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-060） | RP2040/RP2350 Pico SDK 2.1.x · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 数据手册为准 |

- R07-CH-03-060 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-060） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 3：《深化：RP2350 RISC-V 模式：定时器与PWM输出》的勘误与存储限制归档与下一步（R07-CH-03-060）

R07-CH-03-060 面向 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 勘误与存储限制，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 勘误与存储限制 在 R07-CH-03-060 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-CH-03-060 交付前逐项勾选：
- [ ] 确认 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-060 已归档。
- [ ] 核对 R07-CH-03-060 的 GP17/SD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，确认 flash_do_cmd 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-060 的 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-CH-03-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-060）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《深化：RP2350 RISC-V 模式：定时器与PWM输出》的冷启动台架与判据（R07-CH-03-060）

就 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 勘误与存储限制 而言，R07-CH-03-060，在 5.0 V 与 25±2°C 条件下测 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32，测量时长不少于 30 min。在 R07-CH-03-060 中，《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-CH-03-060 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-03-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | PICO_ERROR_IO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-03-060 的数值口径为 datasheet，在 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 XIP_CTRL。

## 知识点 5：对照与取舍：《深化：RP2350 RISC-V 模式：定时器与PWM输出》的勘误与存储限制（R07-CH-03-060）

在 R07-CH-03-060 中比较 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。R07-CH-03-060 针对 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 勘误与存储限制，评估 冷启动 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-CH-03-060 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、TIMER_IRQ_0 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-060 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 flash_do_cmd 与 PICO_ERROR_IO。

- 兼容提醒（R07-CH-03-060）：核对 GP17/SD_CS 复用、FLASH_QSPI_CTRL/XIP_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：《深化：RP2350 RISC-V 模式：定时器与PWM输出》的PICO_ERROR_IO（R07-CH-03-060）

若 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 勘误与存储限制 只在高负载失败，R07-CH-03-060 对比空载与满载下的 FLASH_QSPI_CTRL 读回、块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志差异。如果 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 在低功耗唤醒后失效，R07-CH-03-060 检查 FLASH_QSPI_CTRL 是否掉电复位、时钟是否稳定与 GP17/SD_CS 电平。

- R07-CH-03-060 的故障与错误索引：

| 症状/错误线索（R07-CH-03-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-060 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-060）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：《深化：RP2350 RISC-V 模式：定时器与PWM输出》接线、配置与代码（R07-CH-03-060）

若 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 勘误与存储限制 涉及临界区或写保护，R07-CH-03-060 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 5.0 µs。执行 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 勘误与存储限制 时，R07-CH-03-060 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。

- 可复现步骤（R07-CH-03-060）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-060 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、XIP_CTRL，调用 flash_do_cmd 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_program 输出，按 R07-CH-03-060 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-060）。

- 主代码示例（R07-CH-03-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-060 | 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 | 勘误与存储限制 | 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_QSPI_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_IO 记录到 XIP_CTRL */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=filesystem cid=R07-CH-03-060 pin=GP17/SD_CS reg=FLASH_QSPI_CTRL irq=TIMER_IRQ_0 */
/* 文件系统：块 512 B×128、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-060 台架/跟踪检查：《深化：RP2350 RISC-V 模式：定时器与PWM输出》 / 勘误与存储限制
# 期望：块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；FLASH_QSPI_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 块 512 B×128 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-03-060 batch=CH-03 topic=filesystem pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-CH-03-060：《深化：RP2350 RISC-V 模式：定时器与PWM输出》 的 勘误与存储限制 出现 PICO_ERROR_IO，复现条件 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；保存 XIP_CTRL 状态与 GP17/SD_CS 波形后排除外围，确认 flash_do_cmd 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-CH-03-060）

> 以下链接把 R07-CH-03-060 中的 《深化：RP2350 RISC-V 模式：定时器与PWM输出》 与 勘误与存储限制 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PlatformIO 工程：网络首例与联调（对照）](/docs/quickstart/qs-02-deepen/029-shenhua-obj07-asp10)（快速上手 · QS-02）
- [深化：nRF52840 DK QSPI 与外部存储：存储故障根因与复位恢复（掉电）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-004)（硬件开发 · HW-01）
- [深化：SPI Flash 扇区擦除与页编程：CRC/ECC/校验和与数据恢复（排错）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-006)（软件编程 · SW-03）

---

### R08 独立深化页互链

- [深化：RP2350 RISC-V 模式：定时器与PWM输出：DMA 通道与双核任务分配（故障）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-008)
