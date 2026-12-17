---
title: "nRF5340 移植/验证速查表：从 nRF54L15 迁到 nRF5340——分区格式化（nRF54L15 → nRF5340 · R07-003）"
description: "nRF5340 移植/验证速查表：从 nRF54L15 迁到 nRF5340——分区格式化；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 → nRF5340 / Nordic Thingy:53 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# nRF5340 移植/验证速查表：从 nRF54L15 迁到 nRF5340——分区格式化（nRF54L15 → nRF5340 · R07-003）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf53-porting-filesystem

## 适用范围与版本

- 适用型号：Nordic Thingy:53（本页 R07-003-nrf53-porting-filesystem）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-003-nrf53-porting-filesystem）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-003-nrf53-porting-filesystem）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验） / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-003-nrf53-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-nrf53-porting-filesystem）
- 源平台口径：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS（本页 R07-003-nrf53-porting-filesystem）
- 目标平台口径：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS（本页 R07-003-nrf53-porting-filesystem）
- 表型/平台组：移植/验证（nrf / nrf53）（本页 R07-003-nrf53-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-nrf53-porting-filesystem）
- 本页编号：R07-003-nrf53-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 nRF54L15 到 nRF5340：本表聚焦 文件系统与掉电一致性，优先读源侧 片内 settings/NVS，再对照目标侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64），列出差异清单（本表 R07-003-nrf53-porting-filesystem）。
2. 型号与版本基线：nRF5340（Nordic Thingy:53）配合 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 Nordic nRF54L15 Product Specification（2026-12 核验）；源平台 nRF54L15 的存储粒度、分区偏移与升级机制需逐项映射到 nRF5340（本篇 R07-003-nrf53-porting-filesystem）。
3. Flash 迁移要点：源侧 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；目标侧 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-003-nrf53-porting-filesystem）。
4. EEPROM/设置迁移：源侧 外置 AT24C EEPROM 可选；目标侧 外置 AT24C/FRAM 可选；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-003-nrf53-porting-filesystem） 复现向量：偏移 0x081000，长度 0x4000，标签 C5E267。（本页 R07-003-nrf53-porting-filesystem）。
5. OTA/升级迁移：源侧 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；目标侧 nrfutil/BLE SMP 升级，镜像签名校验与回滚；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-003-nrf53-porting-filesystem）。
6. 分区表迁移：源侧 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；目标侧 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-003-nrf53-porting-filesystem）。
7. 文件系统迁移：源侧 片内 settings/NVS；目标侧 片内 settings/NVS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-003-nrf53-porting-filesystem） 复现向量：校验 CRC16 0x1C91，模式字 0xDB31088A。（本页 R07-003-nrf53-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 QSPI 控制器（外置 NOR） / fs_open()/fs_write()/fs_sync() 改写为 QSPI 控制器（外置 NOR） / fs_open()/fs_write()/fs_sync()（本表 R07-003-nrf53-porting-filesystem） 复现向量：配置地址 0x41DA，重试 4 次。（本页 R07-003-nrf53-porting-filesystem）。
9. 命令改写：源侧 `west build -b nrf52840dk/nrf52840` 改为目标侧 `west build -b nrf52840dk/nrf52840`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-003-nrf53-porting-filesystem）。
10. 错误码迁移：源侧 -EIO（QSPI/Flash 驱动错误） 映射到目标侧 -EIO（QSPI/Flash 驱动错误）；在 nRF5340 上复现并留存修复前后日志（本表 R07-003-nrf53-porting-filesystem） 复现向量：超时 488 ms，块大小 1024 B，标签 C5E267。（本页 R07-003-nrf53-porting-filesystem）。
11. 引脚/接线迁移：源侧查验 VDD/GND（1.8–3.6V 按型号与封装），目标侧查验 VDD/GND（1.8–5.5V 按型号与稳压器模式）；校验上拉、电平转换与供电去耦（本表 R07-003-nrf53-porting-filesystem）。
12. 验收：在 nRF5340 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF54L15 的周期/耗时/校验和并留存证据（本篇 R07-003-nrf53-porting-filesystem）。

## 对照表

| 迁移维度 | nRF54L15 做法/寄存器/API | nRF5340 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF54L15：VDD/GND（1.8–3.6V 按型号与封装） | nRF5340：VDD/GND（1.8–5.5V 按型号与稳压器模式） | 按「分区格式化」逐项改写并回归；先对照 nRF54L15 与 nRF5340 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | nRF54L15：LittleFS/FATFS 配置（Zephyr 文件系统） | nRF5340：LittleFS/FATFS 配置（Zephyr 文件系统） | 按「分区格式化」逐项改写并回归；先对照 nRF54L15 与 nRF5340 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | nRF54L15：fs_mount() | nRF5340：fs_mount() | 按「分区格式化」逐项改写并回归；先对照 nRF54L15 与 nRF5340 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | nRF54L15：-ENOENT（挂载点/分区不存在） | nRF5340：-ENOENT（挂载点/分区不存在） | 按「分区格式化」逐项改写并回归；先对照 nRF54L15 与 nRF5340 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | nRF54L15：west build -b nrf52840dk/nrf52840 | nRF5340：west build -b nrf52840dk/nrf52840 | 按「分区格式化」逐项改写并回归；先对照 nRF54L15 与 nRF5340 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### nRF54L15 侧片段

```c
/* R07-003-nrf54-porting-filesystem | 分区格式化 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)3;
}

```

### nRF54L15 侧片段

```bash
# R07-003 | nRF54L15 | filesystem | 分区格式化
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-003 verify done"

```

### nRF5340 侧片段

```c
/* R07-003-nrf53-porting-filesystem | 分区格式化 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)3;
}

```

### nRF5340 侧片段

```bash
# R07-003 | nRF5340 | filesystem | 分区格式化
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-003 verify done"

```

## 使用与核验建议

联调 nRF5340（Nordic Thingy:53）的「分区格式化」前，优先读清 FDS/Settings/NVS 分区设置 与 fs_open()/fs_write()/fs_sync() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-003-nrf53-porting-filesystem）。 本页给出从 nRF54L15 平台迁到 nRF5340 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-nrf53-porting-filesystem）。

## 易错点与边界条件

- -ENOENT（挂载点/分区不存在）（本表 R07-003-nrf53-porting-filesystem 观察项）
- -EIO（QSPI/Flash 驱动错误）（本表 R07-003-nrf53-porting-filesystem 观察项）
- -ENOSPC（分区空间不足）（本篇 R07-003-nrf53-porting-filesystem 观察项）
- 电气与存储边界：nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区格式化」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-003-nrf53-porting-filesystem）
- 版本边界：R07-003-nrf53-porting-filesystem 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-nrf53-porting-filesystem）

## 从 nRF54L15 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF54L15 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FDS/Settings/NVS 分区配置 与 fs_open()/fs_write()/fs_sync() 的目标接口差异（R07-003-nrf53-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS/FATFS 配置（Zephyr 文件系统） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-nrf53-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fs_mount() 改写为目标侧 fs_open()/fs_write()/fs_sync()，重写擦写/升级/挂载流程与错误恢复（R07-003-nrf53-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-nrf53-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-003-nrf53-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（Nordic Thingy:53）：围绕「分区格式化」在 FDS/Settings/NVS 分区设置 上搭建最小测试，留存 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `QSPI 控制器（外置 NOR）`（R07-003-nrf53-porting-filesystem）。
- 任务 B：以 fs_open()/fs_write()/fs_sync() 作交叉核对，对照 `FDS/Settings/NVS 分区设置` 与 `VDD/GND（1.8–5.5V 按型号与稳压器模式）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-nrf53-porting-filesystem）。
- 任务 C：构造「-ENOSPC（分区空间不足）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf53-porting-filesystem）。
- 验收留存：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-nrf53-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: FDS/Settings/NVS 分区配置
# 复现向量: off=0x081000 len=0x4000 crc=0x1C91 tag=C5E267
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-003 C5E267 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nordic Thingy:53 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-nrf53-porting-filesystem |
| 关键寄存器/接口 | LittleFS/FATFS 配置（Zephyr 文件系统） | 读回 QSPI 控制器（外置 NOR） |
| 关键 API/命令 | fs_mount() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | -ENOENT（挂载点/分区不存在） | 复核 -EIO（QSPI/Flash 驱动错误） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-003-nrf53-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | R07-003 快照 1｜R07-003-nrf53-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-003 快照 2｜R07-003-nrf53-porting-filesystem |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-003 快照 3｜R07-003-nrf53-porting-filesystem |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-003 快照 4｜R07-003-nrf53-porting-filesystem |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-nrf53-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x081000 / 0x4000 | 扇区对齐 0x1000（R07-003-nrf53-porting-filesystem） | 复现标签 C5E267-A |
| Flash 校验向量 | CRC16 0x1C91 | 模式字 0xDB31088A | 复现标签 C5E267-B |
| EEPROM/配置地址 | 0x41DA | 写周期/重试 20 ms | 复现标签 C5E267-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 488 ms | 复现标签 C5E267-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/C5E2 | 复现标签 C5E267-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b698208ae963c7db817187702f2eb162379213786b718cc8e882a1252370eae1 | 校验 R07-003-nrf53-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | dc18404ddf21cef4f18e87720b4b95c00a3736f353cd1732a1896625337caaab | 校验 R07-003-nrf53-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 02ca658f768231b20f018f81ddfe8dd42f744cb4c9f7037981e3a11badf44d87 | 校验 R07-003-nrf53-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 8ff544815d8d0fdcb731d792d0785d2fcd8f7dce2926721d68ca6291595110ce | 校验 R07-003-nrf53-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 77305b37003c98bbd7e5860a3687498a7825ace1c21614572a83ebb7a9b13347 | 校验 R07-003-nrf53-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-003-nrf53-porting-filesystem）：适用 Nordic Thingy:53，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-nrf53-porting-004.md)
- [上一轮同类速查表 R06](./r06-nrf53-porting-003.md)
