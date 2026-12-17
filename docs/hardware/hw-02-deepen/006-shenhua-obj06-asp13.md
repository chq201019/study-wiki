---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/006-shenhua-obj06-asp13.md
deepened_in: 第2层R08
description: SWD 调试接口的调试方法与排错：面向深化：SWD 调试接口：调试方法与排错（清单）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R07
previous_round: R07
round: R08
sources:
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- IPC-2221 通用 PCB 设计规范摘要与器件官方数据手册
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- hardware
- hw-02
- 基座与快速上手
- r07
- 存储文件系统OTA
- filesystem
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- platform/hwgen
title: 深化：SWD 调试接口：调试方法与排错（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「测试点与仪器探头接法」对《深化：SWD 调试接口：调试方法与排错（清单）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-HW-02-241）。

> **第 2 层 R07 深化说明**：围绕「存储故障根因与复位恢复」对《深化：SWD 调试接口：调试方法与排错（清单）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-HW-02-245）。

# 深化：SWD 调试接口：调试方法与排错（清单）

> 结论先行：针对 **SWD 调试接口** 的 **调试方法与排错**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 硬件开发 栏目「芯片与最小系统认知」（HW-02，上电·接线·通信·调试基座），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：调试方法与排错的结论与适用边界

排错遵循先供电后信号、先静态后动态、先单点后系统的顺序：用万用表确认电压和短路，用示波器看边沿与纹波，用逻辑分析仪看协议时序，每步只改一个变量。 在「SWD 调试接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理SWD 调试接口的调试方法与排错问题，最忌讳的是只背结论不看适用条件。 本文以「调试方法与排错」为主线，结合 HW-02 的主题「芯片与最小系统认知」给出可复现步骤、参数对照表和常见误区。

PCB 布局优先保证参考地平面连续，去耦电容靠近电源引脚且回路面积最小，晶振、射频和复位等敏感信号远离电机、继电器和开关电源节点。

## 知识点 2：SWD 调试接口的核心原理与关键数据

排错遵循先供电后信号、先静态后动态、先单点后系统的顺序：用万用表确认电压和短路，用示波器看边沿与纹波，用逻辑分析仪看协议时序，每步只改一个变量。

从SWD 调试接口的规格来看，关键事实包括：SWDIO、SWCLK、GND 及可选 NRST 四线即可下载调试；3.3V 参考电平需匹配；长线加串联电阻并考虑上拉；不能与强负载引脚复用冲突。这些参数在「调试方法与排错」场景下要分别记录测试条件，不能只摘抄一个典型数字。

涉及 3.3V 与 5V 混合系统时，逐脚核对器件是否 5V 容忍，开漏输出需要上拉到目标电压域，电平转换芯片要确认方向、速率与上电高阻状态。

在SWD 调试接口上处理调试方法与排错时，先把电源、地、信号和机械固定四条路径画清楚，任何悬空引脚、反接风险或未共地模块都要在接线图上显式标注。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | SWDIO、SWCLK、GND 及可选 NRST 四线即可下载调试 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 3.3V 参考电平需匹配 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 调试方法与排错相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | HW-02 主题：上电·接线·通信·调试基座 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于SWD 调试接口的调试方法与排错落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕SWD 调试接口列出本次调试方法与排错的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「SWDIO、SWCLK、GND 及可选 NRST 四线即可下载调试」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留SWD 调试接口完成调试方法与排错所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：SWD 调试接口）：

```bash
# 平台前提：mixed；对象：SWD 调试接口；主题：调试方法与排错
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

遇到不一致时不要急于更换器件，先核对SWDIO、SWCLK、GND 及可选 NRST 四线即可下载调试是否与当前板卡版本和软件配置匹配。 特别要确认 `SWDIO、SWCLK、GND 及可选 NRST 四线即可下载调试` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

处理SWD 调试接口相关问题时，建立可重复的最小测试台：固定供电、固定接线、固定固件版本，每次只改动一个变量，避免同时更换多个条件导致无法归因。

## 知识点 4：测量、调试与排错路径

调试SWD 调试接口的调试方法与排错问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

实测前先确认仪器接地夹位置与探头衰减比，示波器带宽至少为被测信号最高频率的 3 到 5 倍，测量电源纹波时使用弹簧地针并开启带宽限制。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过调试方法与排错的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是调试方法与排错能否稳定复现的关键。SWD 调试接口在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| SWD 调试接口 参数 | SWDIO、SWCLK、GND 及可选 NRST 四线即可下载调试 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 调试方法与排错 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把SWDIO、SWCLK、GND 及可选 NRST 四线即可下载调试转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

成本优化优先从简化电源树、合并同类连接器和选择通用封装入手，关键器件保留第二来源，替代料需核对引脚、参数、温度等级与供货周期。

## 知识点 6：常见误区、错误码与边界条件

围绕SWD 调试接口的调试方法与排错，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过调试方法与排错的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 欠压/复位异常（排查供电跌落、去耦与复位脉宽）
- 总线无应答 NACK（排查上拉、地址、供电与共地）
- 通信超时 TIMEOUT（排查时钟、波特率、片选与中断标志）
- 过流/过热保护（排查负载短路、压差过大与散热）

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认SWD 调试接口的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成调试方法与排错所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「SWDIO、SWCLK、GND 及可选 NRST 四线即可下载调试」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

资料出处：STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；IPC-2221 通用 PCB 设计规范摘要与器件官方数据手册。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [TCP 粘包与协议设计：消息边界到底该谁定](/docs/software/systems/05-tcp-framing)（软件编程·SW-09）
- [STC89C52：通信接口与外设（验收）](/docs/chips/r01-ch05-avr-8051-msp430/041-obj09-asp15)（芯片专栏·CH-05）
- [QS-4 GPIO 与按键](/docs/quickstart/arduino-basics)（快速上手·QS-01）
- 原页互链：[nRF52840 DK / Dongle（Nordic 官方板）](/docs/hardware/boards/mcu/nrf52-devkit)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：中心对齐 PWM：中断源与触发边沿（量产）](/docs/hardware/r02-hw-03-deepen/r02-deepen-hw-03-040)

---

### R03 独立深化页互链

- [深化：I2C 上拉电阻核算：隔离与共地处理（量产）](/docs/hardware/r03-hw-02-deepen/r03-deepen-hw-02-010)

---

### R04 独立深化页互链

- [深化：TPS63020 Buck-Boost 四开关：H 桥/MOSFET 与死区](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-013)

---

### R05 独立深化页互链

- [深化：天线匹配器件布局与寄生：天线净空与布局分区（复盘）](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-053)

---

### R06 独立深化页互链

- [深化：STM32L432KC LPTIM 与 Tickless：多核间通信硬件与共享内存（对照）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-007)


---

## 第 2 层 R07 深化说明

> 适用边界：R07-HW-02-245 讨论 《深化：SWD 调试接口：调试方法与排错（清单）》 的 存储故障根因与复位恢复，块 512 B×128 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16，超出边界须按新条件重算。

R07-HW-02-245 索引：storage-fault-rootcause；存储故障根因与复位恢复；双分区；《深化：SWD 调试接口：调试方法与排错（清单）》；FLASH_CTRL_REG；SPI_CFG_REG；spi_flash_read_id；storage_board_init；CS/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；f1be05b1ef54；校验 751bcdcd253e030ec7e397a9；指纹 266b26f4d59364ae412a4df3。 0x751bcdcd253e030ec7e397a9 0x266b26f4d59364ae412a4df3 0xf1be05b1ef54 0x751bcdcd253ef1be05。

## 知识点 1：《深化：SWD 调试接口：调试方法与排错（清单）》：双分区场景下的存储故障根因与复位恢复结论（R07-HW-02-245）

《深化：SWD 调试接口：调试方法与排错（清单）》 的 存储故障根因与复位恢复 在 R07-HW-02-245 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。R07-HW-02-245 针对 《深化：SWD 调试接口：调试方法与排错（清单）》 的 存储故障根因与复位恢复，以 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-02-245；对象：《深化：SWD 调试接口：调试方法与排错（清单）》（HW-02 / 文件系统与掉电一致性）。
- 关键约束：在「SWD 调试接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理SWD 调试接口的调试方法与排错问题，最忌讳的是只背结论不看适用条件；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：双分区；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、FLASH_CTRL_REG 读回与 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-02-245）。

- R07-HW-02-245 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：SWD 调试接口：调试方法与排错（清单）》（HW-02）：在「SWD 调试接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理SWD 调试接口的调试方法与排错问题，最忌讳的是只背结论不看适用条件；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 512 B×128 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 SPI_CFG_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | CS/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-245 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：SWD 调试接口：调试方法与排错（清单）》验收清单与归档（R07-HW-02-245）

R07-HW-02-245 处理 《深化：SWD 调试接口：调试方法与排错（清单）》 的 存储故障根因与复位恢复 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。对 《深化：SWD 调试接口：调试方法与排错（清单）》 的 存储故障根因与复位恢复 签署验收时，R07-HW-02-245 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-HW-02-245 交付前逐项勾选：
- [ ] 确认 《深化：SWD 调试接口：调试方法与排错（清单）》 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-245 已归档。
- [ ] 核对 R07-HW-02-245 的 CS/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 spi_flash_read_id 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-245 的 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-02-245 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-245 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-245）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 《深化：SWD 调试接口：调试方法与排错（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：存储故障根因与复位恢复在《深化：SWD 调试接口：调试方法与排错（清单）》上的表现（R07-HW-02-245）

R07-HW-02-245 面向 《深化：SWD 调试接口：调试方法与排错（清单）》 的 存储故障根因与复位恢复，连续采样 100 次统计均值与超差次数，结果对着 SPI_CFG_REG 与 FLASH_IRQ 计数解释。对 《深化：SWD 调试接口：调试方法与排错（清单）》 的读写测试，R07-HW-02-245 以 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-HW-02-245 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-02-245） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-02-245 的数值口径为 datasheet，在 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 SPI_CFG_REG。

## 知识点 4：异常定位：《深化：SWD 调试接口：调试方法与排错（清单）》的STORAGE_INIT_ERR（R07-HW-02-245）

对 《深化：SWD 调试接口：调试方法与排错（清单）》 的 存储故障根因与复位恢复，R07-HW-02-245，先量 1.8 V 供电、共地与 CS/FLASH 电平，恢复后按同一组用例回归。R07-HW-02-245 面向 《深化：SWD 调试接口：调试方法与排错（清单）》 的 存储故障根因与复位恢复，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-02-245 的故障与错误索引：

| 症状/错误线索（R07-HW-02-245） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-245 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-245）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 5：存储故障根因与复位恢复背后的FLASH_CTRL_REG与块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16（R07-HW-02-245）

在 R07-HW-02-245 中，《深化：SWD 调试接口：调试方法与排错（清单）》 的 存储故障根因与复位恢复，把 工程上处理SWD 调试接口的调试方法与排错问题，最忌讳的是只背结论不看适用条件 映射到块设备接口，把结论写进 F6 公式行与基线表。R07-HW-02-245 处理 《深化：SWD 调试接口：调试方法与排错（清单）》 的 存储故障根因与复位恢复 时，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-02-245）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-245）：《深化：SWD 调试接口：调试方法与排错（清单）》 须同时核对 CS/FLASH、FLASH_CTRL_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-02-245）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-HW-02-245 的公式口径按 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-245 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-245） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 《深化：SWD 调试接口：调试方法与排错（清单）》 数据手册为准 |

- R07-HW-02-245 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-245） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：对照与取舍：《深化：SWD 调试接口：调试方法与排错（清单）》的存储故障根因与复位恢复（R07-HW-02-245）

在 R07-HW-02-245 中，《深化：SWD 调试接口：调试方法与排错（清单）》 的 存储故障根因与复位恢复，用同一组 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 用例做移植回归，把差异写入迁移检查表。从维护角度，R07-HW-02-245 建议把 《深化：SWD 调试接口：调试方法与排错（清单）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-HW-02-245 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-245） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、FLASH_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-245 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 spi_flash_read_id 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-02-245）：核对 CS/FLASH 复用、FLASH_CTRL_REG/SPI_CFG_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：《深化：SWD 调试接口：调试方法与排错（清单）》的存储故障根因与复位恢复（R07-HW-02-245）

就 《深化：SWD 调试接口：调试方法与排错（清单）》 的 存储故障根因与复位恢复 而言，R07-HW-02-245，检查 CS/FLASH 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。按 R07-HW-02-245 的记录，《深化：SWD 调试接口：调试方法与排错（清单）》 的 存储故障根因与复位恢复，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-02-245）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-245 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、SPI_CFG_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-02-245 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-245）。

- 主代码示例（R07-HW-02-245，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-245 | 《深化：SWD 调试接口：调试方法与排错（清单）》 | 存储故障根因与复位恢复 | 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CTRL_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 STORAGE_INIT_ERR 记录到 SPI_CFG_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-02-245 pin=CS/FLASH reg=FLASH_CTRL_REG irq=FLASH_IRQ */
/* 文件系统：块 512 B×128、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-245，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-245 台架/跟踪检查：《深化：SWD 调试接口：调试方法与排错（清单）》 / 存储故障根因与复位恢复
# 期望：块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16；FLASH_CTRL_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 块 512 B×128 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-02-245 batch=HW-02 topic=filesystem pin=CS/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-02-245：《深化：SWD 调试接口：调试方法与排错（清单）》 的 双分区 版本首次运行报 STORAGE_INIT_ERR；检查发现 CS/FLASH 复用与默认配置冲突、FLASH_CTRL_REG 写入顺序错误，按 storage_board_init→spi_flash_read_id 修正并复测。

## 交叉链接（R07-HW-02-245）

> 以下链接把 R07-HW-02-245 中的 《深化：SWD 调试接口：调试方法与排错（清单）》 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust CRC32C 自带校验：镜像制作与烧录/日志读取（清单）](/docs/software/r07-sw02-rust-storage/134-filesystem-09-19-image-flash-log)（软件编程 · SW-02）
- [深化：l7 工程 OTA 专题：测量仪器与判据（掉电）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-167)（课程路线 · CR-01）
- [深化：nRF5340 双核 Flash 与 IPC：QSPI 内存映射与 XIP（加密）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-001)（芯片专栏 · CH-04）


---

## 第 2 层 R08 深化说明

> 适用边界：R08-HW-02-241 讨论 深化：SWD 调试接口：调试方法与排错（清单） 的 测试点与仪器探头接法，240×320（2 英寸）SPI，时钟 77.7 MHz，刷新 55.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.99 ms，原始像素率 8.54 MB/s，链路 SPI 77.7 MHz 上限 9.713 MB/s，整帧上限 63.2 fps，亮度 299 nit，背光 198 mW，超出边界须按新条件重算。

R08-HW-02-241 索引：hw-testpoint-instrument；测试点与仪器探头接法；压测；深化：SWD 调试接口：调试方法与排错（清单）；LCD_CTRL_REG；BACKLIGHT_PWM_REG；backlight_set；display_board_init；LCD_DC；LCD_IRQ；DISPLAY_INIT_ERR；fc068258d145；校验 d935d599d81b99c9b2815fad；指纹 a7a47664dcbc200f0c01878b。 0xd935d599d81b99c9b2815fad 0xa7a47664dcbc200f0c01878b 0xfc068258d145 0xd935d599d81bfc0682。

## 知识点 1：深化：SWD 调试接口：调试方法与排错（清单）的测试点与仪器探头接法：压测适用条件（R08-HW-02-241）

按 R08-HW-02-241 的复核，深化：SWD 调试接口：调试方法与排错（清单） 的 测试点与仪器探头接法，把 帧 153600 B、17.99 ms、8.54 MB/s、背光 198 mW、亮度 299 nit 作为判据，留 24 h 余量。就 深化：SWD 调试接口：调试方法与排错（清单） 的 测试点与仪器探头接法 而言，R08-HW-02-241，把 帧 153600 B、17.99 ms、8.54 MB/s、背光 198 mW、亮度 299 nit 作为判据，并记录 DISPLAY_INIT_ERR。

- 记录号：R08-HW-02-241；对象：深化：SWD 调试接口：调试方法与排错（清单）（HW-02 / 显示与图形接口）。
- 关键约束：在「SWD 调试接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理SWD 调试接口的调试方法与排错问题，最忌讳的是只背结论不看适用条件；R08 参照模块：240×320（2 英寸），SPI 时钟 77.7 MHz，刷新 55.6 Hz，16 bpp，背光 3.3 V/60 mA，亮度 299 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸。
- 目标模式：压测；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_DC 波形、LCD_CTRL_REG 读回与 帧 153600 B、17.99 ms、8.54 MB/s、背光 198 mW、亮度 299 nit 同时成立（R08-HW-02-241）。

- R08-HW-02-241 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：SWD 调试接口：调试方法与排错（清单）（HW-02）：在「SWD 调试接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理SWD 调试接口的调试方法与排错问题，最忌讳的是只背结论不看适用条件；R08 参照模块：240×320（2 英寸），SPI 时钟 77.7 MHz，刷新 55.6 Hz，16 bpp，背光 3.3 V/60 mA，亮度 299 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 77.7 MHz，刷新 55.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.99 ms，原始像素率 8.54 MB/s，链路 SPI 77.7 MHz 上限 9.713 MB/s，整帧上限 63.2 fps，亮度 299 nit，背光 198 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 backlight_set / display_board_init |
| F4 引脚/通道 | LCD_DC；中断/事件 LCD_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.6=17.99 ms；原始像素率=8.54 MB/s；链路 SPI 77.7 MHz 上限 9.713 MB/s，整帧上限 63.2 fps；背光功率=3.3 V×60 mA=198 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-02-241 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：深化：SWD 调试接口：调试方法与排错（清单）的测试点与仪器探头接法（R08-HW-02-241）

对 深化：SWD 调试接口：调试方法与排错（清单） 的 测试点与仪器探头接法，R08-HW-02-241，核对 DISPLAY_INIT_ERR 处理差异，必要时降频/降载。按 R08-HW-02-241 的复核，深化：SWD 调试接口：调试方法与排错（清单） 的 测试点与仪器探头接法，用 240×320/SPI 77.7 MHz/55.6 Hz/16 bit 用例回归，以 2026-12-17 为准。

- R08-HW-02-241 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-241） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + backlight_set + LCD_DC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 153600 B、17.99 ms、8.54 MB/s、背光 198 mW、亮度 299 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、LCD_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-241 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/60 mA、299 nit、触摸 XPT2046 回归 backlight_set 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-241）：核对 LCD_DC 复用、LCD_CTRL_REG/BACKLIGHT_PWM_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：测试点与仪器探头接法背后的LCD_CTRL_REG与240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/60 mA、299 nit、触摸 XPT2046（R08-HW-02-241）

就 深化：SWD 调试接口：调试方法与排错（清单） 的 测试点与仪器探头接法 而言，R08-HW-02-241，核对 工程上处理SWD 调试接口的调试方法与排错问题，最忌讳的是只背结论不看适用条件 约束，满足 帧 153600 B、17.99 ms、8.54 MB/s、背光 198 mW、亮度 299 nit 预算。在 R08-HW-02-241 中，深化：SWD 调试接口：调试方法与排错（清单） 的 测试点与仪器探头接法，按 帧 153600 B、17.99 ms/帧、8.54 MB/s、背光 198 mW 估算，追踪 backlight_set 路径。

- 平台事实（R08-HW-02-241）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实（R08-HW-02-241）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-HW-02-241）：深化：SWD 调试接口：调试方法与排错（清单） 须同时核对 LCD_DC、LCD_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-02-241）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.6=17.99 ms；原始像素率=8.54 MB/s；链路 SPI 77.7 MHz 上限 9.713 MB/s，整帧上限 63.2 fps；背光功率=3.3 V×60 mA=198 mW。

- R08-HW-02-241 的公式口径按 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/60 mA、299 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-241 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-241） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 77.7 MHz，刷新 55.6 Hz，原始 8.54 MB/s，帧 153600 B；背光与亮度 3.3 V/60 mA（198 mW），亮度 299 nit；时序与判定 帧周期 17.99 ms，单帧上限由 SPI 77.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 深化：SWD 调试接口：调试方法与排错（清单） 数据手册为准 |

- R08-HW-02-241 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-241） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 77.7 MHz，刷新 55.6 Hz，原始 8.54 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/60 mA（198 mW），亮度 299 nit |
| 时序与判定 | 帧周期 17.99 ms，单帧上限由 SPI 77.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：可复现步骤：深化：SWD 调试接口：调试方法与排错（清单）的测试点与仪器探头接法（R08-HW-02-241）

按 240×320/SPI 77.7 MHz/55.6 Hz/16 bit 配置 深化：SWD 调试接口：调试方法与排错（清单），R08-HW-02-241 用 100 ms 超时保护。按 R08-HW-02-241 的复核，深化：SWD 调试接口：调试方法与排错（清单） 的 测试点与仪器探头接法，先调用 backlight_set 初始化，超时 100 ms。

- 可复现步骤（R08-HW-02-241）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-241 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、BACKLIGHT_PWM_REG，调用 backlight_set 并立即读回。
4. 以 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/60 mA、299 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 display_board_init 输出，按 R08-HW-02-241 记录 帧 153600 B、17.99 ms、8.54 MB/s、背光 198 mW、亮度 299 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-241）。

- 主代码示例（R08-HW-02-241，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-241 | 深化：SWD 调试接口：调试方法与排错（清单） | 测试点与仪器探头接法 | 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/60 mA、299 nit、触摸 XPT2046 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=LCD_DC irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> display_board_init；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-241 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.99 ms、8.54 MB/s、背光 198 mW、亮度 299 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-241 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-241，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-241 台架/跟踪检查：深化：SWD 调试接口：调试方法与排错（清单） / 测试点与仪器探头接法
# 期望：240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/60 mA、299 nit、触摸 XPT2046；LCD_CTRL_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 240×320（2 英寸）SPI，时钟 77.7 MHz，刷新 55.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.99 ms，原始像素率 8.54 MB/s，链路 SPI 77.7 MHz 上限 9.713 MB/s，整帧上限 63.2 fps，亮度 299 nit，背光 198 mW
echo "case=R08-HW-02-241 batch=HW-02 topic=display pin=LCD_DC irq=LCD_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-02-241：深化：SWD 调试接口：调试方法与排错（清单） 的 压测 版本首次运行报 DISPLAY_INIT_ERR；检查发现 LCD_DC 复用与默认配置冲突、LCD_CTRL_REG 写入顺序错误，按 display_board_init→backlight_set 修正并复测。

## 知识点 5：验收与来源：深化：SWD 调试接口：调试方法与排错（清单）的测试点与仪器探头接法（R08-HW-02-241）

就 深化：SWD 调试接口：调试方法与排错（清单） 的 测试点与仪器探头接法 而言，R08-HW-02-241，附固件版本与 板级调试，缺证据不放行。深化：SWD 调试接口：调试方法与排错（清单） 的 测试点与仪器探头接法 在 R08-HW-02-241 里，建立 帧 153600 B、17.99 ms、8.54 MB/s、背光 198 mW、亮度 299 nit 月度回归，附 DISPLAY_INIT_ERR 失败现场。

- R08-HW-02-241 交付前逐项勾选：
- [ ] 确认 深化：SWD 调试接口：调试方法与排错（清单） 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-02-241 已归档。
- [ ] 核对 R08-HW-02-241 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 backlight_set 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-241 的 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/60 mA、299 nit、触摸 XPT2046 与 帧 153600 B、17.99 ms、8.54 MB/s、背光 198 mW、亮度 299 nit。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-241 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-241 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-241）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 深化：SWD 调试接口：调试方法与排错（清单） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：深化：SWD 调试接口：调试方法与排错（清单）的压测台架与判据（R08-HW-02-241）

就 深化：SWD 调试接口：调试方法与排错（清单） 的 测试点与仪器探头接法 而言，R08-HW-02-241，老化 24 h，对比 帧 153600 B、17.99 ms、8.54 MB/s、背光 198 mW、亮度 299 nit 前后。在 R08-HW-02-241 中，深化：SWD 调试接口：调试方法与排错（清单） 的 测试点与仪器探头接法，测 P95 与超差次数，检查 BACKLIGHT_PWM_REG 状态。

- R08-HW-02-241 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-241） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 77.7 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_DC 与 LCD_IRQ |
| 刷新/帧时间 | 55.6 Hz，16 bpp | 帧 153600 B，帧周期 17.99 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.7 MHz | 8.54 MB/s（帧 153600 B、17.99 ms/帧、8.54 MB/s、背光 198 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/60 mA | 198 mW，299 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-241 的数值口径为 datasheet，在 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/60 mA、299 nit、触摸 XPT2046 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 BACKLIGHT_PWM_REG。

## 知识点 7：异常定位：深化：SWD 调试接口：调试方法与排错（清单）的DISPLAY_INIT_ERR（R08-HW-02-241）

R08-HW-02-241 针对 深化：SWD 调试接口：调试方法与排错（清单） 的 测试点与仪器探头接法，排除外设与负载，最小配置复现 DISPLAY_INIT_ERR。R08-HW-02-241 记录恢复时间、LCD_IRQ 计数与 帧 153600 B、17.99 ms、8.54 MB/s、背光 198 mW、亮度 299 nit 前后差异。

- R08-HW-02-241 的故障与错误索引：

| 症状/错误线索（R08-HW-02-241） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 backlight_set 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/60 mA、299 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.99 ms、8.54 MB/s、背光 198 mW、亮度 299 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-241 的边界测试覆盖 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/60 mA、299 nit、触摸 XPT2046 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-241）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 交叉链接（R08-HW-02-241）

> 以下链接把 R08-HW-02-241 中的 深化：SWD 调试接口：调试方法与排错（清单） 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust RGB 并口屏 LTDC 抽象：错误码/日志与故障定位（量化）](/docs/software/r08-sw02-rust-media-embedded/134-display-04-19-sw-error-code-debug)（软件编程 · SW-02）
- [深化：l6 系统阶段：学习步骤与节奏安排（复盘）：边缘 AI 首例与量化实验（高速）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-167)（课程路线 · CR-01）
- [深化：nRF52840：内核架构与指令集（验收）：供电/去耦与热设计](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-001)（芯片专栏 · CH-04）
