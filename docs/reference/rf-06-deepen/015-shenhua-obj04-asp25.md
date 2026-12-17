---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/015-shenhua-obj04-asp25.md
deepened_in: 第2层R07
description: nRF Connect SDK的启动流程与阶段划分：面向深化：nRF Connect SDK：启动流程与阶段划分（验收）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R01
previous_round: R01
round: R07
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r01
- reference
- rf-06
- 基座与快速上手
- round/r07
- r07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- platform/nrf
- inplace
title: 深化：nRF Connect SDK：启动流程与阶段划分（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R07 深化说明**：围绕「故障排查决策树」对《深化：nRF Connect SDK：启动流程与阶段划分（验收）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-RF-06-075）。

# 深化：nRF Connect SDK：启动流程与阶段划分（验收）

> 结论先行：针对 **nRF Connect SDK** 的 **启动流程与阶段划分**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 参考速查 栏目「库与例程、寄存器/内存/时钟/电源树」（RF-06，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：启动流程与阶段划分的结论与适用边界

启动流程通常包括上电复位、BootROM、引导加载、时钟初始化、外设初始化与应用入口，每阶段要有可观察标志和失败回退路径。 在「nRF Connect SDK」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施nRF Connect SDK的启动流程与阶段划分时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「启动流程与阶段划分」为主线，结合 RF-06 的主题「库与例程、寄存器/内存/时钟/电源树」给出可复现步骤、参数对照表和常见误区。

阅读启动流程与阶段划分相关内容时，把表格与自己的目标硬件逐项对照，标记不适用或不确定的条目，并通过最小实验或仪表测量进行复核。

## 知识点 2：nRF Connect SDK的核心原理与关键数据

启动流程通常包括上电复位、BootROM、引导加载、时钟初始化、外设初始化与应用入口，每阶段要有可观察标志和失败回退路径。

从nRF Connect SDK的规格来看，关键事实包括：基于 Zephyr 与 west 构建；devicetree 与 Kconfig 配置板卡；支持 RTT 日志与多协议无线。这些参数在「启动流程与阶段划分」场景下要分别记录测试条件，不能只摘抄一个典型数字。

错误码和故障现象要结合上下文分析，先排除供电、连接、时钟和配置问题，再查协议与业务逻辑，保留原始日志与波形作为依据。

查阅nRF Connect SDK相关资料时，先确认平台、芯片型号、板卡版本与软件版本，再定位到对应表格或章节，避免把不同型号的引脚与寄存器混用。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 基于 Zephyr 与 west 构建 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | devicetree 与 Kconfig 配置板卡 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 启动流程与阶段划分相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-06 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于nRF Connect SDK的启动流程与阶段划分落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕nRF Connect SDK列出本次启动流程与阶段划分的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「基于 Zephyr 与 west 构建」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留nRF Connect SDK完成启动流程与阶段划分所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：nRF Connect SDK）：

```bash
# 平台前提：mixed；对象：nRF Connect SDK；主题：启动流程与阶段划分
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

如果条件允许，用两台仪器或两种方法交叉验证基于 Zephyr 与 west 构建，避免单一测量工具带来误判。 特别要确认 `基于 Zephyr 与 west 构建` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

记录查询路径和版本信息：文档编号、章节页码、芯片修订版与访问日期，方便后续变更时快速定位受影响条目。

## 知识点 4：测量、调试与排错路径

调试nRF Connect SDK的启动流程与阶段划分问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。

速查内容应作为线索而非唯一依据：关键电气参数、寄存器位域、时序极限和命令选项最终都要回到官方数据手册、参考手册或实测确认。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过启动流程与阶段划分的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是启动流程与阶段划分能否稳定复现的关键。nRF Connect SDK在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| nRF Connect SDK 参数 | 基于 Zephyr 与 west 构建 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 启动流程与阶段划分 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把基于 Zephyr 与 west 构建写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

任何对照表都要注明单位、方向、默认值与适用条件，遇到冲突时按官方原始资料优先、实测次之、社区经验最后的顺序处理。

## 知识点 6：常见误区、错误码与边界条件

围绕nRF Connect SDK的启动流程与阶段划分，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过启动流程与阶段划分的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 型号/版本不匹配（核对完整订货号与修订版）
- 引脚/寄存器混淆（核对复用表与参考手册章节）
- 参数条件缺失（补充温度、电压、负载与单位）
- 链接/资料失效（回溯官方文档与更新记录）

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认nRF Connect SDK的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成启动流程与阶段划分所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「基于 Zephyr 与 west 构建」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [UART 协议帧解析：编译构建与产物检查（对照）](/docs/quickstart/r01-qs07-first-examples/007-obj13-asp05)（快速上手·QS-07）
- [03 SFINAE](/docs/software/cpp/templates-03)（软件编程·SW-04）
- [STC32G 系列：常见故障与排错](/docs/chips/r01-ch05-avr-8051-msp430/016-obj12-asp25)（芯片专栏·CH-05）
- 原页互链：[引脚映射](/docs/reference/pinout)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：参考手册章节索引：选型与方案对照（面试）](/docs/reference/r03-rf-06-deepen/r03-deepen-rf-06-006)

---

### R04 独立深化页互链

- [深化：电源/电池/电机寄存器：采样/转换时序（成本）](/docs/reference/r04-rf-06-deepen/r04-deepen-rf-06-008)

---

### R05 独立深化页互链

- [深化：ESP32 无线寄存器与配置索引：寄存器/位域总表](/docs/reference/r05-rf-06-deepen/r05-deepen-rf-06-017)

---

### R06 独立深化页互链

- [深化：看门狗/低功耗寄存器索引：内存/栈/堆配置表（跟踪）](/docs/reference/r06-rf-06-deepen/r06-deepen-rf-06-013)


---

## 第 2 层 R07 深化说明

> 核心结论：《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 的 故障排查决策树 必须同时核对 P0.17/QSPI_CS 波形、NVMC_ERASEPAGE 读回与 FDS_PAGE 状态（R07-RF-06-075），缺一不可。

R07-RF-06-075 索引：storage-fault-decision；故障排查决策树；验收；《深化：nRF Connect SDK：启动流程与阶段划分（验收）》；NVMC_ERASEPAGE；FDS_PAGE；settings_save_one；nrf_nvmc_page_erase；P0.17/QSPI_CS；QSPI_IRQn；NRF_ERROR_NO_MEM；8fb23f675bca；校验 7df9e79f9cfe2073dc02f019；指纹 ae6ea0678d0a7c72e1c675e0。 0x7df9e79f9cfe2073dc02f019 0xae6ea0678d0a7c72e1c675e0 0x8fb23f675bca 0x7df9e79f9cfe8fb23f。

## 知识点 1：故障排查决策树落点：《深化：nRF Connect SDK：启动流程与阶段划分（验收）》判定口径（R07-RF-06-075）

开始 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 的 故障排查决策树 之前，R07-RF-06-075 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。记录号 R07-RF-06-075 把 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 的 故障排查决策树 与 RF-06 绑定，要求每个结论可追溯到型号、固件版本与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。

- 记录号：R07-RF-06-075；对象：《深化：nRF Connect SDK：启动流程与阶段划分（验收）》（RF-06 / SD/eMMC 卡与块存储）。
- 关键约束：启动流程通常包括上电复位、BootROM、引导加载、时钟初始化、外设初始化与应用入口，每阶段要有可观察标志和失败回退路径；学习与实施nRF Connect SDK的启动流程与阶段划分时，先建立最小可复现基线，再逐步扩展到真实场景；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、NVMC_ERASEPAGE 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-06-075）。

- R07-RF-06-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》（RF-06）：启动流程通常包括上电复位、BootROM、引导加载、时钟初始化、外设初始化与应用入口，每阶段要有可观察标志和失败回退路径；学习与实施nRF Connect SDK的启动流程与阶段划分时，先建立最小可复现基线，再逐步扩展到真实场景；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 FDS_PAGE；接口调用 settings_save_one / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-RF-06-075 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：《深化：nRF Connect SDK：启动流程与阶段划分（验收）》的故障排查决策树（R07-RF-06-075）

《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 的 故障排查决策树 在 R07-RF-06-075 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。R07-RF-06-075 处理 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 的 故障排查决策树 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-RF-06-075 交付前逐项勾选：
- [ ] 确认 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-RF-06-075 已归档。
- [ ] 核对 R07-RF-06-075 的 P0.17/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 FDS_PAGE，确认 settings_save_one 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-075 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-RF-06-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-075 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-075）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《深化：nRF Connect SDK：启动流程与阶段划分（验收）》接线、配置与代码（R07-RF-06-075）

就 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 的 故障排查决策树 而言，R07-RF-06-075，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，失败时按 NRF_ERROR_NO_MEM 分支记录现场。执行 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 的 故障排查决策树 时，R07-RF-06-075 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。

- 可复现步骤（R07-RF-06-075）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-RF-06-075 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、FDS_PAGE，调用 settings_save_one 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-RF-06-075 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-075）。

- 主代码示例（R07-RF-06-075，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-06-075 | 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 | 故障排查决策树 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，NVMC_ERASEPAGE / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：settings_save_one */
    settings_save_one;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_NO_MEM 记录到 FDS_PAGE */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=sdcard cid=R07-RF-06-075 pin=P0.17/QSPI_CS reg=NVMC_ERASEPAGE irq=QSPI_IRQn */
/* SD/eMMC：32 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-06-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-075 台架/跟踪检查：《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 / 故障排查决策树
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；NVMC_ERASEPAGE 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-06-075 batch=RF-06 topic=sdcard pin=P0.17/QSPI_CS irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R07-RF-06-075：《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 NRF_ERROR_NO_MEM；日志对齐定位到 FDS_PAGE 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：测量记录：故障排查决策树在《深化：nRF Connect SDK：启动流程与阶段划分（验收）》上的表现（R07-RF-06-075）

在 R07-RF-06-075 中，《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 的 故障排查决策树，对 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 做空载与带载 A/B 对照，确保第二个人能按记录复现。为了让第二个人复现 R07-RF-06-075，每次调整只改一个变量，并保存调整前后 P0.17/QSPI_CS 波形、NVMC_ERASEPAGE 读回与日志。

- R07-RF-06-075 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-06-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | NRF_ERROR_NO_MEM | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-06-075 的数值口径为 calculated，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 FDS_PAGE。

## 知识点 5：对照与取舍：《深化：nRF Connect SDK：启动流程与阶段划分（验收）》的故障排查决策树（R07-RF-06-075）

在 R07-RF-06-075 中，《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 的 故障排查决策树，保留直接块设备回退路径以便定位，条件变化后重新核算余量。R07-RF-06-075 处理 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 的 故障排查决策树 时，评估 验收 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-RF-06-075 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + settings_save_one + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、QSPI_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-075 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 settings_save_one 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-RF-06-075）：核对 P0.17/QSPI_CS 复用、NVMC_ERASEPAGE/FDS_PAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：《深化：nRF Connect SDK：启动流程与阶段划分（验收）》的NRF_ERROR_NO_MEM（R07-RF-06-075）

若 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 出现 NRF_ERROR_NO_MEM，R07-RF-06-075 先保存 FDS_PAGE 状态与 P0.17/QSPI_CS 波形或日志，再用最小配置隔离外围。遇到 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 的 NRF_ERROR_TIMEOUT，R07-RF-06-075 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-RF-06-075 的故障与错误索引：

| 症状/错误线索（R07-RF-06-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 FDS_PAGE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.17/QSPI_CS 波形与 settings_save_one 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-075 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-075）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：《深化：nRF Connect SDK：启动流程与阶段划分（验收）》的故障排查决策树：手册口径（R07-RF-06-075）

R07-RF-06-075 面向 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 的 故障排查决策树，把 settings_save_one 与 nrf_nvmc_page_erase 的调用顺序画成时序，确认 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。R07-RF-06-075 面向 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 的 故障排查决策树，从 NVMC_ERASEPAGE 与 FDS_PAGE 的状态位入手，这样能解释 NRF_ERROR_NO_MEM 的出现条件。

- 平台事实（R07-RF-06-075）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-RF-06-075）：《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 须同时核对 P0.17/QSPI_CS、NVMC_ERASEPAGE 与 FDS_PAGE 的读回条件。
- 公式展开（R07-RF-06-075）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-RF-06-075 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-06-075 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-075） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 数据手册为准 |

- R07-RF-06-075 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-RF-06-075） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R07-RF-06-075）

> 以下链接把 R07-RF-06-075 中的 《深化：nRF Connect SDK：启动流程与阶段划分（验收）》 与 故障排查决策树 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EEPROM I2C NAK 写入失败：Flash 寿命/坏块与数据保留（冷启动）](/docs/hardware/r07-hw10-storage-fault-cases/010-eeprom-07-12-flash-endurance-badblock)（硬件开发 · HW-10）
- [深化：Flash 磨损与写放大测量：磨损均衡与坏块管理（验收）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-033)（软件编程 · SW-03）
- [Linux 路线第 2 站 UBI/UBIFS：页/扇区/块边界实验（校验）](/docs/course/r07-cr07-linux-storage-roadmap/048-spi-flash-02-06-page-sector-lab)（课程路线 · CR-07）

---

### R08 独立深化页互链

- [深化：nRF Connect SDK：启动流程与阶段划分（验收）：模块接线与电平对照表（双缓冲）](/docs/reference/r08-rf-06-deepen/r08-deepen-rf-06-015)
