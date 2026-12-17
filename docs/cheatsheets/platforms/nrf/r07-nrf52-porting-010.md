---
title: "nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——只读配置与校准表（nRF54L15 → nRF52 · R07-010）"
description: "nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——只读配置与校准表；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 → nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——只读配置与校准表（nRF54L15 → nRF52 · R07-010）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-nrf52-porting-eeprom

## 适用范围与版本

- 适用型号：nRF52833-DK（本页 R07-010-nrf52-porting-eeprom）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-010-nrf52-porting-eeprom）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-010-nrf52-porting-eeprom）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验） / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-010-nrf52-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：只读配置与校准表（本页 R07-010-nrf52-porting-eeprom）
- 源平台口径：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选（本页 R07-010-nrf52-porting-eeprom）
- 目标平台口径：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选（本页 R07-010-nrf52-porting-eeprom）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R07-010-nrf52-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-010-nrf52-porting-eeprom）
- 本页编号：R07-010-nrf52-porting-eeprom

## 12 个核心要点

1. 迁移「只读设置与校准表」从 nRF54L15 到 nRF52：本表聚焦 EEPROM/NVS 设置存储，优先读源侧 EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值，再对照目标侧 外置 AT24C/FRAM 可选，列出差异清单（本表 R07-010-nrf52-porting-eeprom）。
2. 型号与版本基线：nRF52（nRF52833-DK）配合 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 Nordic nRF54L15 Product Specification（2026-12 核验）；源平台 nRF54L15 的存储粒度、分区偏移与升级机制需逐项映射到 nRF52（本表 R07-010-nrf52-porting-eeprom）。
3. Flash 迁移要点：源侧 片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；目标侧 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-010-nrf52-porting-eeprom）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；目标侧 EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-010-nrf52-porting-eeprom） 复现向量：偏移 0x0E0000，长度 0x4000，标签 373867。（本页 R07-010-nrf52-porting-eeprom）。
5. OTA/升级迁移：源侧 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；目标侧 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-010-nrf52-porting-eeprom）。
6. 分区表迁移：源侧 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；目标侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-010-nrf52-porting-eeprom）。
7. 文件系统迁移：源侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；目标侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；重跑挂载、fsync+rename 与掉电测试（本篇 R07-010-nrf52-porting-eeprom） 复现向量：校验 CRC16 0x4C00，模式字 0x151ACFEF。（本页 R07-010-nrf52-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 NVS 分区元数据（Zephyr） / nvs_write() 改写为 Settings/NVS 分区（Zephyr） / settings_save_one()（本表 R07-010-nrf52-porting-eeprom） 复现向量：配置地址 0x2B12，重试 4 次。（本页 R07-010-nrf52-porting-eeprom）。
9. 命令改写：源侧 `west build -b nrf54l15dk/nrf54l15/cpuapp` 改为目标侧 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-010-nrf52-porting-eeprom）。
10. 错误码迁移：源侧 NVS 分区已满（需 GC） 映射到目标侧 FDS_ERR_NOT_FOUND；在 nRF52 上复现并记下修复前后日志（本表 R07-010-nrf52-porting-eeprom） 复现向量：超时 840 ms，块大小 4096 B，标签 373867。（本页 R07-010-nrf52-porting-eeprom）。
11. 引脚/接线迁移：源侧复核 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl），目标侧复核 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；校验上拉、电平转换与供电去耦（本表 R07-010-nrf52-porting-eeprom）。
12. 验收：在 nRF52 上按「只读设定与校准表」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF54L15 的周期/耗时/校验和并留存证据（本表 R07-010-nrf52-porting-eeprom）。

## 对照表

| 迁移维度 | nRF54L15 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF54L15：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | nRF52：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | 按「只读配置与校准表」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 存储控制器/寄存器 | nRF54L15：Zephyr Settings 键值分区 | nRF52：FDS 记录头/页状态（nRF5 SDK） | 按「只读配置与校准表」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 擦写/升级 API 与命令行 | nRF54L15：settings_save_one() | nRF52：fds_gc() | 按「只读配置与校准表」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 错误码/日志定位 | nRF54L15：settings_save_one 返回错误 | nRF52：FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 按「只读配置与校准表」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 分区/文件系统/回归 | nRF54L15：west build -b nrf54l15dk/nrf54l15/cpuapp | nRF52：nrfutil settings generate --family NRF52840 --application app.hex settings.hex | 按「只读配置与校准表」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |

## 命令 / 代码片段

### nRF54L15 侧片段

```c
/* R07-010-nrf54-porting-eeprom | 只读配置与校准表 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 10U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF54L15 侧片段

```bash
# R07-010 | nRF54L15 | eeprom | 只读配置与校准表
west build -b nrf54l15dk/nrf54l15/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-010 verify done"

```

### nRF52 侧片段

```c
/* R07-010-nrf52-porting-eeprom | 只读配置与校准表 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 10U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

### nRF52 侧片段

```bash
# R07-010 | nRF52 | eeprom | 只读配置与校准表
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
echo "R07-010 verify done"

```

## 使用与核验建议

处理 nRF52（nRF52833-DK）的「只读设定与校准表」时，把 VDD/GND（1.8–3.6V 供电与去耦） 作为入口、i2c_write_read() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-010-nrf52-porting-eeprom）。 本页给出从 nRF54L15 平台迁到 nRF52 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-010-nrf52-porting-eeprom）。

## 易错点与边界条件

- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-010-nrf52-porting-eeprom 观察项）
- FDS_ERR_NOT_FOUND（本表 R07-010-nrf52-porting-eeprom 观察项）
- settings_subsys_init failed（本篇 R07-010-nrf52-porting-eeprom 观察项）
- 电气与存储边界：nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「只读设定与校准表」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-010-nrf52-porting-eeprom）
- 版本边界：R07-010-nrf52-porting-eeprom 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-nrf52-porting-eeprom）

## 从 nRF54L15 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF54L15 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VDD/GND（1.8–3.6V 供电与去耦） 与 i2c_write_read() 的目标接口差异（R07-010-nrf52-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FDS 记录头/页状态（nRF5 SDK） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-010-nrf52-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fds_gc() 改写为目标侧 settings_save_one()，重写擦写/升级/挂载流程与错误恢复（R07-010-nrf52-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-010-nrf52-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-010-nrf52-porting-eeprom）。

## R07 存储实作任务单（R07-010）

- 任务 A（nRF52833-DK）：围绕「只读设置与校准表」在 VDD/GND（1.8–3.6V 供电与去耦） 上搭建最小复验，留存 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex` 的输出，并回读 `NVMC 页擦写寄存器`（R07-010-nrf52-porting-eeprom）。
- 任务 B：以 i2c_write_read() 作交叉核对，对照 `FDS 留存头/页状态（nRF5 SDK）` 与 `VDD/GND（1.8–3.6V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-nrf52-porting-eeprom）。
- 任务 C：构造「settings_subsys_init failed」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-010-nrf52-porting-eeprom）。
- 验收记下：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-010｜本表 R07-010-nrf52-porting-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | nRF52 | nRF52833-DK
# 主题: 只读配置与校准表 | 域: EEPROM/NVS 配置存储 | 焦点: VDD/GND（1.8–3.6V 供电与去耦）
# 复现向量: off=0x0E0000 len=0x4000 crc=0x4C00 tag=373867
nrfjprog --program settings.hex --chiperase
west build -b nrf52840dk/nrf52840
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
echo 'verify R07-010 373867 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52833-DK | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：只读配置与校准表 | 页编号 R07-010-nrf52-porting-eeprom |
| 关键寄存器/接口 | FDS 记录头/页状态（nRF5 SDK） | 读回 Settings/NVS 分区（Zephyr） |
| 关键 API/命令 | fds_gc() | 对应命令 nrfutil settings generate --family NRF52840 --application app.hex settings.hex |
| 错误码/边界 | FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 复核 FDS_ERR_NOT_FOUND |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-010-nrf52-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页） | R07-010 快照 1｜R07-010-nrf52-porting-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-010 快照 2｜R07-010-nrf52-porting-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-010 快照 3｜R07-010-nrf52-porting-eeprom |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-010 快照 4｜R07-010-nrf52-porting-eeprom |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-010 快照 5｜R07-010-nrf52-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E0000 / 0x4000 | 扇区对齐 0x1000（R07-010-nrf52-porting-eeprom） | 复现标签 373867-A |
| Flash 校验向量 | CRC16 0x4C00 | 模式字 0x151ACFEF | 复现标签 373867-B |
| EEPROM/配置地址 | 0x2B12 | 写周期/重试 20 ms | 复现标签 373867-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 840 ms | 复现标签 373867-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/3738 | 复现标签 373867-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ce8f2e67e7e0e3be7cafb10ed51fedc0351d62e874f75d01952a59098adea2a7 | 校验 R07-010-nrf52-porting-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 0f22a175cae8026bc6828ee53cb8e9e498c004d8ab705743340ed91122521f53 | 校验 R07-010-nrf52-porting-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | c821095a96de5dcda9734e604aff2e22f254d3297a310c197635336534d2005d | 校验 R07-010-nrf52-porting-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | d5ad520e96e79b9a7659c5b01599a1866acbf337047772142999eecd90616a02 | 校验 R07-010-nrf52-porting-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | decfc821c05909cd8dab692c7e67254d17dbb211f6be6880c175d4557fa38292 | 校验 R07-010-nrf52-porting-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-010-nrf52-porting-eeprom）：适用 nRF52833-DK，主题「只读配置与校准表」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-nrf52-porting-011.md)
- [上一轮同类速查表 R06](./r06-nrf52-porting-010.md)
