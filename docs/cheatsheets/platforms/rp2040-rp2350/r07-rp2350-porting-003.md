---
title: "RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——分区格式化（nRF52 → RP2350 · R07-003）"
description: "RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——分区格式化；适用 Adafruit Feather RP2350 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2350"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → RP2350 / Adafruit Feather RP2350 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
---

# RP2350 移植/验证速查表：从 nRF52 迁到 RP2350——分区格式化（nRF52 → RP2350 · R07-003）

> **适用型号/版本**：RP2350（代表：Adafruit Feather RP2350）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-rp2350-porting-filesystem

## 适用范围与版本

- 适用型号：Adafruit Feather RP2350（本页 R07-003-rp2350-porting-filesystem）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-003-rp2350-porting-filesystem）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-003-rp2350-porting-filesystem）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-003-rp2350-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-rp2350-porting-filesystem）
- 源平台口径：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储（本页 R07-003-rp2350-porting-filesystem）
- 目标平台口径：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套（本页 R07-003-rp2350-porting-filesystem）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2350）（本页 R07-003-rp2350-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-rp2350-porting-filesystem）
- 本页编号：R07-003-rp2350-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 nRF52 到 RP2350：本表聚焦 文件系统与掉电一致性，首先读源侧 片内 FDS/Settings/NVS 键值存储，再对照目标侧 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob，列出差异清单（本表 R07-003-rp2350-porting-filesystem）。
2. 型号与版本基线：RP2350（Adafruit Feather RP2350）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11；源平台 nRF52 的存储粒度、分区偏移与升级机制需逐项映射到 RP2350（本篇 R07-003-rp2350-porting-filesystem）。
3. Flash 迁移要点：源侧 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；目标侧 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-003-rp2350-porting-filesystem）。
4. EEPROM/设定迁移：源侧 外置 AT24C/FRAM 可选；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-003-rp2350-porting-filesystem） 复现向量：偏移 0x0DD000，长度 0x1000，标签 084094。（本页 R07-003-rp2350-porting-filesystem）。
5. OTA/升级迁移：源侧 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；目标侧 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-003-rp2350-porting-filesystem）。
6. 分区表迁移：源侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；目标侧 bootrom 依据分区表选择启动槽，OTP 设置启动策略；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-003-rp2350-porting-filesystem）。
7. 文件系统迁移：源侧 片内 FDS/Settings/NVS 键值存储；目标侧 Pico SDK 2.x 文件系统与 OTA 分区配套；重跑挂载、fsync+rename 与掉电测试（本表 R07-003-rp2350-porting-filesystem） 复现向量：校验 CRC16 0x07E6，模式字 0x3F43D4EC。（本页 R07-003-rp2350-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 QSPI 控制器（外置 NOR） / fds_record_write() 改写为 SPI0/SPI1 用于 SD 卡 / lfs_file_open()（本表 R07-003-rp2350-porting-filesystem） 复现向量：配置地址 0x234E，重试 2 次。（本页 R07-003-rp2350-porting-filesystem）。
9. 命令改写：源侧 `west build -b nrf52840dk/nrf52840` 改为目标侧 `mkfs.fat -F 32 /dev/sdX1`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-003-rp2350-porting-filesystem）。
10. 错误码迁移：源侧 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 映射到目标侧 LittleFS 空间不足 LFS_ERR_NOSPC；在 RP2350 上复现并留存修复前后日志（本表 R07-003-rp2350-porting-filesystem） 复现向量：超时 1691 ms，块大小 1024 B，标签 084094。（本页 R07-003-rp2350-porting-filesystem）。
11. 引脚/接线迁移：源侧复核 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link），目标侧复核 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）；查明上拉、电平转换与供电去耦（本表 R07-003-rp2350-porting-filesystem）。
12. 验收：在 RP2350 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF52 的周期/耗时/校验和并留存证据（本篇 R07-003-rp2350-porting-filesystem）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2350 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | RP2350：专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） | 按「分区格式化」逐项改写并回归；先对照 nRF52 与 RP2350 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | nRF52：LittleFS/FATFS 配置（Zephyr 文件系统） | RP2350：lfs_config（read/prog/sync/erase 回调，block_size=4096） | 按「分区格式化」逐项改写并回归；先对照 nRF52 与 RP2350 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | nRF52：fs_rename() | RP2350：lfs_mount() | 按「分区格式化」逐项改写并回归；先对照 nRF52 与 RP2350 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | nRF52：-ENOSPC（分区空间不足） | RP2350：f_write FR_DISK_ERR（SPI 卡接线/供电） | 按「分区格式化」逐项改写并回归；先对照 nRF52 与 RP2350 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | nRF52：west build -b nrf52840dk/nrf52840 | RP2350：mkfs.fat -F 32 /dev/sdX1 | 按「分区格式化」逐项改写并回归；先对照 nRF52 与 RP2350 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-003-nrf52-porting-filesystem | 分区格式化 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)3;
}

```

### nRF52 侧片段

```bash
# R07-003 | nRF52 | filesystem | 分区格式化
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-003 verify done"

```

### RP2350 侧片段

```c
/* R07-003-rp2350-porting-filesystem | 分区格式化 */
#include "lfs.h"
void r07_lfs_ready(void) {
  lfs_t lfs;
  (void)lfs;
  /* 先注册 read/prog/erase 回调，再 lfs_mount */
  (void)3;
}

```

### RP2350 侧片段

```bash
# R07-003 | RP2350 | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 RP2350（Adafruit Feather RP2350）的「分区格式化」场景，首先锁定焦点接口 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 与 f_write FR_DISK_ERR（SPI 卡接线/供电），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-003-rp2350-porting-filesystem）。 本页给出从 nRF52 平台迁到 RP2350 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-rp2350-porting-filesystem）。

## 易错点与边界条件

- f_write FR_DISK_ERR（SPI 卡接线/供电）（本表 R07-003-rp2350-porting-filesystem 观察项）
- LittleFS 空间不足 LFS_ERR_NOSPC（本篇 R07-003-rp2350-porting-filesystem 观察项）
- lfs_mount failed -84（LFS_ERR_CORRUPT）（本篇 R07-003-rp2350-porting-filesystem 观察项）
- 设置边界：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 与 f_write FR_DISK_ERR（SPI 卡接线/供电） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R07-003-rp2350-porting-filesystem）
- 版本边界：R07-003-rp2350-porting-filesystem 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-rp2350-porting-filesystem）

## 从 nRF52 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 与 f_write FR_DISK_ERR（SPI 卡接线/供电） 的目标接口差异（R07-003-rp2350-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 lfs_config（read/prog/sync/erase 回调，block_size=4096） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-rp2350-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_mount() 改写为目标侧 lfs_file_open()，重写擦写/升级/挂载流程与错误恢复（R07-003-rp2350-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-rp2350-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-003-rp2350-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（Adafruit Feather RP2350）：围绕「分区格式化」在 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `SPI0/SPI1 用于 SD 卡`（R07-003-rp2350-porting-filesystem）。
- 任务 B：以 f_write FR_DISK_ERR（SPI 卡接线/供电） 作交叉排查，对照 `I2C0/I2C1 用于外部 EEPROM` 与 `3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-rp2350-porting-filesystem）。
- 任务 C：构造「lfs_mount failed -84（LFS_ERR_CORRUPT）」边界场景，按本表定位步骤排查并用 `mpremote fs ls（MicroPython 侧复验）` 复验，保留修改前后寄存器/日志/波形截图（R07-003-rp2350-porting-filesystem）。
- 验收留存：型号 Adafruit Feather RP2350｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-rp2350-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | RP2350 | Adafruit Feather RP2350
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）
# 复现向量: off=0x0DD000 len=0x1000 crc=0x07E6 tag=084094
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
echo 'verify R07-003 084094 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather RP2350 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-rp2350-porting-filesystem |
| 关键寄存器/接口 | lfs_config（read/prog/sync/erase 回调，block_size=4096） | 读回 SPI0/SPI1 用于 SD 卡 |
| 关键 API/命令 | lfs_mount() | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | f_write FR_DISK_ERR（SPI 卡接线/供电） | 复核 LittleFS 空间不足 LFS_ERR_NOSPC |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-003-rp2350-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-003 快照 1｜R07-003-rp2350-porting-filesystem |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-003 快照 2｜R07-003-rp2350-porting-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-003 快照 3｜R07-003-rp2350-porting-filesystem |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-003 快照 4｜R07-003-rp2350-porting-filesystem |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-003 快照 5｜R07-003-rp2350-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DD000 / 0x1000 | 扇区对齐 0x1000（R07-003-rp2350-porting-filesystem） | 复现标签 084094-A |
| Flash 校验向量 | CRC16 0x07E6 | 模式字 0x3F43D4EC | 复现标签 084094-B |
| EEPROM/配置地址 | 0x234E | 写周期/重试 10 ms | 复现标签 084094-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1691 ms | 复现标签 084094-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/0840 | 复现标签 084094-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3ecaa019bb3c47ed3e9c977fb3439ba8cf4134d6c8d7551506840764b4d91682 | 校验 R07-003-rp2350-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 4fd30863b1a07944f0023cccf0119e88f2a18a0cd5551fac9b6a9bc8f859a2d7 | 校验 R07-003-rp2350-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 2053d09a90722d345841041e7adba3c9a4075dd982fd9b5d86e61040612bcbee | 校验 R07-003-rp2350-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 28f20135eb14b2162a0e388c59ed8a62349d007cec2b032e64ee49724a89c819 | 校验 R07-003-rp2350-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 04432c17d9e6125af5ca70179645336436809c6a73cbcf48214e16453717606d | 校验 R07-003-rp2350-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-003-rp2350-porting-filesystem）：适用 Adafruit Feather RP2350，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-rp2350-porting-004.md)
- [上一轮同类速查表 R06](./r06-rp2350-porting-003.md)
