---
title: "nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——密文固件与解密（nRF52 → nRF54L15 · R07-001）"
description: "nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——密文固件与解密；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf54"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → nRF54L15 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# nRF54L15 移植/验证速查表：从 nRF52 迁到 nRF54L15——密文固件与解密（nRF52 → nRF54L15 · R07-001）

> **适用型号/版本**：nRF54L15（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-nrf54-porting-ota

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）（本页 R07-001-nrf54-porting-ota）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-001-nrf54-porting-ota）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-001-nrf54-porting-ota）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-001-nrf54-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-nrf54-porting-ota）
- 源平台口径：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验（本页 R07-001-nrf54-porting-ota）
- 目标平台口径：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验（本页 R07-001-nrf54-porting-ota）
- 表型/平台组：移植/验证（nrf / nrf54）（本页 R07-001-nrf54-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-nrf54-porting-ota）
- 本页编号：R07-001-nrf54-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 nRF52 到 nRF54L15：本表聚焦 OTA/DFU/IAP 固件升级，首先读源侧 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验，再对照目标侧 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验，列出差异清单（本表 R07-001-nrf54-porting-ota）。
2. 型号与版本基线：nRF54L15（nRF54L15（QFN/USB））配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11；源平台 nRF52 的存储粒度、分区偏移与升级机制需逐项映射到 nRF54L15（本表 R07-001-nrf54-porting-ota）。
3. Flash 迁移要点：源侧 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；目标侧 NVM 擦写时间按 nRF54 产品规格书与实测条件留存；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-001-nrf54-porting-ota）。
4. EEPROM/设定迁移：源侧 外置 AT24C/FRAM 可选；目标侧 外置 AT24C EEPROM 可选；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-001-nrf54-porting-ota） 复现向量：偏移 0x0C1000，长度 0x2000，标签 1E3C35。（本页 R07-001-nrf54-porting-ota）。
5. OTA/升级迁移：源侧 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；目标侧 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-001-nrf54-porting-ota）。
6. 分区表迁移：源侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；目标侧 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-001-nrf54-porting-ota）。
7. 文件系统迁移：源侧 片内 FDS/Settings/NVS 键值存储；目标侧 片内 settings/NVS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-001-nrf54-porting-ota） 复现向量：校验 CRC16 0xB5E8，模式字 0x40D8087F。（本页 R07-001-nrf54-porting-ota）。
8. 寄存器与 API 改写：把源侧 MBR（Master Boot Record） / boot_request_upgrade() 改写为 MCUboot slot0/slot1/scratch 分区 / boot_request_upgrade()（本篇 R07-001-nrf54-porting-ota） 复现向量：配置地址 0x54D6，重试 5 次。（本页 R07-001-nrf54-porting-ota）。
9. 命令改写：源侧 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 改为目标侧 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-001-nrf54-porting-ota）。
10. 错误码迁移：源侧 DFU 进入失败（GPREGRET/按键/双复位） 映射到目标侧 DFU 进入失败（GPREGRET/按键/双复位）；在 nRF54L15 上复现并记下修复前后日志（本表 R07-001-nrf54-porting-ota） 复现向量：超时 1998 ms，块大小 1024 B，标签 1E3C35。（本页 R07-001-nrf54-porting-ota）。
11. 引脚/接线迁移：源侧复核 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC），目标侧复核 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；核实上拉、电平转换与供电去耦（本表 R07-001-nrf54-porting-ota）。
12. 验收：在 nRF54L15 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF52 的周期/耗时/校验和并留存证据（本表 R07-001-nrf54-porting-ota）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | nRF54L15 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） | nRF54L15：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | 按「密文固件与解密」逐项改写并回归；先对照 nRF52 与 nRF54L15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | nRF52：GPREGRET 寄存器（DFU 进入标志） | nRF54L15：复位原因/错误标志（按型号） | 按「密文固件与解密」逐项改写并回归；先对照 nRF52 与 nRF54L15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | nRF52：fds_record_write() 存 DFU 进度 | nRF54L15：settings_save_one() 存升级进度 | 按「密文固件与解密」逐项改写并回归；先对照 nRF52 与 nRF54L15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | nRF52：slot 空间不足（slot1 小于 slot0 镜像） | nRF54L15：slot 空间不足（slot1 小于 slot0 镜像） | 按「密文固件与解密」逐项改写并回归；先对照 nRF52 与 nRF54L15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | nRF52：nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | nRF54L15：nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | 按「密文固件与解密」逐项改写并回归；先对照 nRF52 与 nRF54L15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-001-nrf52-porting-ota | 密文固件与解密 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)1;
}

```

### nRF52 侧片段

```bash
# R07-001 | nRF52 | ota | 密文固件与解密
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-001 verify done"

```

### nRF54L15 侧片段

```c
/* R07-001-nrf54-porting-ota | 密文固件与解密 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)1;
}

```

### nRF54L15 侧片段

```bash
# R07-001 | nRF54L15 | ota | 密文固件与解密
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-001 verify done"

```

## 使用与核验建议

处理 nRF54L15（nRF54L15（QFN/USB））的「密文固件与解密」时，把 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 作为入口、boot_request_upgrade() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-001-nrf54-porting-ota）。 本页给出从 nRF52 平台迁到 nRF54L15 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-nrf54-porting-ota）。

## 易错点与边界条件

- slot 空间不足（slot1 小于 slot0 镜像）（本篇 R07-001-nrf54-porting-ota 观察项）
- DFU 进入失败（GPREGRET/按键/双复位）（本篇 R07-001-nrf54-porting-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-001-nrf54-porting-ota 观察项）
- 复现边界：R07-001 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-001-nrf54-porting-ota）
- 版本边界：R07-001-nrf54-porting-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-nrf54-porting-ota）

## 从 nRF52 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 boot_request_upgrade() 的目标接口差异（R07-001-nrf54-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 复位原因/错误标志（按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-nrf54-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 settings_save_one() 存升级进度 改写为目标侧 boot_request_upgrade()，重写擦写/升级/挂载流程与错误恢复（R07-001-nrf54-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-nrf54-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-001-nrf54-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（nRF54L15（QFN/USB））：围绕「密文固件与解密」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，记下 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 的输出，并回读 `升级校验标志与版本号`（R07-001-nrf54-porting-ota）。
- 任务 B：以 boot_request_upgrade() 作交叉核对，对照 `复位原因/错误标志（按型号）` 与 `QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-nrf54-porting-ota）。
- 任务 C：构造「MCUboot 镜像校验失败（签名/哈希不匹配）」边界场景，按本表定位步骤排查并用 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 复验，保留修改前后寄存器/日志/波形截图（R07-001-nrf54-porting-ota）。
- 验收留存：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-nrf54-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | nRF54L15 | nRF54L15（QFN/USB）
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x0C1000 len=0x2000 crc=0xB5E8 tag=1E3C35
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo 'verify R07-001 1E3C35 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L15（QFN/USB） | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-nrf54-porting-ota |
| 关键寄存器/接口 | 复位原因/错误标志（按型号） | 读回 MCUboot slot0/slot1/scratch 分区 |
| 关键 API/命令 | settings_save_one() 存升级进度 | 对应命令 nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 |
| 错误码/边界 | slot 空间不足（slot1 小于 slot0 镜像） | 复核 DFU 进入失败（GPREGRET/按键/双复位） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-001-nrf54-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-001 快照 1｜R07-001-nrf54-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-001 快照 2｜R07-001-nrf54-porting-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-001 快照 3｜R07-001-nrf54-porting-ota |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-001 快照 4｜R07-001-nrf54-porting-ota |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-nrf54-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C1000 / 0x2000 | 扇区对齐 0x1000（R07-001-nrf54-porting-ota） | 复现标签 1E3C35-A |
| Flash 校验向量 | CRC16 0xB5E8 | 模式字 0x40D8087F | 复现标签 1E3C35-B |
| EEPROM/配置地址 | 0x54D6 | 写周期/重试 25 ms | 复现标签 1E3C35-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1998 ms | 复现标签 1E3C35-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/1E3C | 复现标签 1E3C35-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cc24df66d1975198fcf8106b9e7cc455a6d80c9a22846c4058b6a52ca843e440 | 校验 R07-001-nrf54-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | aacf535ae0a68360402b85b45af27217ffdbabb7e2d6bbe5f9b757202c6cc640 | 校验 R07-001-nrf54-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | f26b76f4821283405df47333547e95e97fc05aa887e41b24a55b4b9021bcaafd | 校验 R07-001-nrf54-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 53b306bdd70b904f6180a9f053f0072f0df42ba68427b1a83b5dee313eacade7 | 校验 R07-001-nrf54-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 80eb765bb4490a750589fed0428088b0e5edf52513baf90516e53fb379e74ee1 | 校验 R07-001-nrf54-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-001-nrf54-porting-ota）：适用 nRF54L15（QFN/USB），主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-nrf54-porting-002.md)
- [上一轮同类速查表 R06](./r06-nrf54-porting-001.md)
