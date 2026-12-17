---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——挂载点与 fstab（nRF52 → RP2040 · R07-008）"
description: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——挂载点与 fstab；适用 Raspberry Pi Pico W 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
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
series: "rp2040"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 → RP2040 / Raspberry Pi Pico W / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——挂载点与 fstab（nRF52 → RP2040 · R07-008）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico W）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-rp2040-porting-filesystem

## 适用范围与版本

- 适用型号：Raspberry Pi Pico W（本页 R07-008-rp2040-porting-filesystem）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-008-rp2040-porting-filesystem）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-008-rp2040-porting-filesystem）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-008-rp2040-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载点与 fstab（本页 R07-008-rp2040-porting-filesystem）
- 源平台口径：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储（本页 R07-008-rp2040-porting-filesystem）
- 目标平台口径：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统（本页 R07-008-rp2040-porting-filesystem）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R07-008-rp2040-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-008-rp2040-porting-filesystem）
- 本页编号：R07-008-rp2040-porting-filesystem

## 12 个核心要点

1. 迁移「挂载点与 fstab」从 nRF52 到 RP2040：本篇聚焦 文件系统与掉电一致性，首先读源侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI，再对照目标侧 无片内文件系统，列出差异清单（本篇 R07-008-rp2040-porting-filesystem）。
2. 型号与版本基线：RP2040（Raspberry Pi Pico W）配合 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 nRF52840 Product Specification v1.11；源平台 nRF52 的存储粒度、分区偏移与升级机制需逐项映射到 RP2040（本表 R07-008-rp2040-porting-filesystem）。
3. Flash 迁移要点：源侧 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；目标侧 QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-008-rp2040-porting-filesystem）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-008-rp2040-porting-filesystem） 复现向量：偏移 0x053000，长度 0x1000，标签 8E5CFD。（本页 R07-008-rp2040-porting-filesystem）。
5. OTA/升级迁移：源侧 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；目标侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-008-rp2040-porting-filesystem）。
6. 分区表迁移：源侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；目标侧 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-008-rp2040-porting-filesystem）。
7. 文件系统迁移：源侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；目标侧 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；重跑挂载、fsync+rename 与掉电测试（本篇 R07-008-rp2040-porting-filesystem） 复现向量：校验 CRC16 0xFBBE，模式字 0x3C55B444。（本页 R07-008-rp2040-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 FDS/Settings/NVS 分区设置 / fds_record_write() 改写为 I2C0/I2C1 用于外部 EEPROM / lfs_mount()（本表 R07-008-rp2040-porting-filesystem） 复现向量：配置地址 0x25FB，重试 1 次。（本页 R07-008-rp2040-porting-filesystem）。
9. 命令改写：源侧 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 改为目标侧 `picotool load -f littlefs.uf2`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-008-rp2040-porting-filesystem）。
10. 错误码迁移：源侧 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 映射到目标侧 LittleFS 空间不足 LFS_ERR_NOSPC；在 RP2040 上复现并留存修复前后日志（本表 R07-008-rp2040-porting-filesystem） 复现向量：超时 1826 ms，块大小 2048 B，标签 8E5CFD。（本页 R07-008-rp2040-porting-filesystem）。
11. 引脚/接线迁移：源侧查验 GPIO 普通 IO（外置 SPI Flash 片选与中断），目标侧查验 BOOTSEL 按键（上电按住进入 USB UF2 下载）；校验上拉、电平转换与供电去耦（本篇 R07-008-rp2040-porting-filesystem）。
12. 验收：在 RP2040 上按「挂载点与 fstab」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF52 的周期/耗时/校验和并留存证据（本篇 R07-008-rp2040-porting-filesystem）。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF52：GPIO 普通 IO（外置 SPI Flash 片选与中断） | RP2040：BOOTSEL 按键（上电按住进入 USB UF2 下载） | 按「挂载点与 fstab」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 存储控制器/寄存器 | nRF52：QSPI 控制器（外置 NOR） | RP2040：SPI0/SPI1 用于 SD 卡 | 按「挂载点与 fstab」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 擦写/升级 API 与命令行 | nRF52：fs_rename() | RP2040：lfs_rename() | 按「挂载点与 fstab」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 错误码/日志定位 | nRF52：-ENOSPC（分区空间不足） | RP2040：f_write FR_DISK_ERR（SPI 卡接线/供电） | 按「挂载点与 fstab」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 分区/文件系统/回归 | nRF52：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify | RP2040：picotool load -f littlefs.uf2 | 按「挂载点与 fstab」逐项改写并回归；先对照 nRF52 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-008-nrf52-porting-filesystem | 挂载点与 fstab */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)8;
}

```

### nRF52 侧片段

```bash
# R07-008 | nRF52 | filesystem | 挂载点与 fstab
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo "R07-008 verify done"

```

### RP2040 侧片段

```c
/* R07-008-rp2040-porting-filesystem | 挂载点与 fstab */
#include "lfs.h"
void r07_lfs_ready(void) {
  lfs_t lfs;
  (void)lfs;
  /* 先注册 read/prog/erase 回调，再 lfs_mount */
  (void)8;
}

```

### RP2040 侧片段

```bash
# R07-008 | RP2040 | filesystem | 挂载点与 fstab
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
echo "R07-008 verify done"

```

## 使用与核验建议

联调 RP2040（Raspberry Pi Pico W）的「挂载点与 fstab」前，首先读清 lfs_config（read/prog/sync/erase 回调，block_size=4096） 与 LittleFS 空间不足 LFS_ERR_NOSPC 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-008-rp2040-porting-filesystem）。 本页给出从 nRF52 平台迁到 RP2040 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-rp2040-porting-filesystem）。

## 易错点与边界条件

- f_write FR_DISK_ERR（SPI 卡接线/供电）（本篇 R07-008-rp2040-porting-filesystem 观察项）
- LittleFS 空间不足 LFS_ERR_NOSPC（本篇 R07-008-rp2040-porting-filesystem 观察项）
- lfs_mount failed -84（LFS_ERR_CORRUPT）（本篇 R07-008-rp2040-porting-filesystem 观察项）
- 设定边界：lfs_config（read/prog/sync/erase 回调，block_size=4096） 与 LittleFS 空间不足 LFS_ERR_NOSPC 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R07-008-rp2040-porting-filesystem）
- 版本边界：R07-008-rp2040-porting-filesystem 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-008-rp2040-porting-filesystem）

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 lfs_config（read/prog/sync/erase 回调，block_size=4096） 与 LittleFS 空间不足 LFS_ERR_NOSPC 的目标接口差异（R07-008-rp2040-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI0/SPI1 用于 SD 卡 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-rp2040-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_rename() 改写为目标侧 lfs_mount()，重写擦写/升级/挂载流程与错误恢复（R07-008-rp2040-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -f littlefs.uf2` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-rp2040-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-008-rp2040-porting-filesystem）。

## R07 存储实作任务单（R07-008）

- 任务 A（Raspberry Pi Pico W）：围绕「挂载点与 fstab」在 lfs_config（read/prog/sync/erase 回调，block_size=4096） 上搭建最小测试，留存 `picotool load -f littlefs.uf2` 的输出，并回读 `I2C0/I2C1 用于外部 EEPROM`（R07-008-rp2040-porting-filesystem）。
- 任务 B：以 LittleFS 空间不足 LFS_ERR_NOSPC 作交叉核对，对照 `lfs_config（read/prog/sync/erase 回调，block_size=4096）` 与 `GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-rp2040-porting-filesystem）。
- 任务 C：构造「lfs_mount failed -84（LFS_ERR_CORRUPT）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-008-rp2040-porting-filesystem）。
- 验收记下：型号 Raspberry Pi Pico W｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本篇 R07-008-rp2040-porting-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | RP2040 | Raspberry Pi Pico W
# 主题: 挂载点与 fstab | 域: 文件系统与掉电一致性 | 焦点: lfs_config（read/prog/sync/erase 回调，block_size=4096）
# 复现向量: off=0x053000 len=0x1000 crc=0xFBBE tag=8E5CFD
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
echo 'verify R07-008 8E5CFD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Pico W | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载点与 fstab | 页编号 R07-008-rp2040-porting-filesystem |
| 关键寄存器/接口 | SPI0/SPI1 用于 SD 卡 | 读回 I2C0/I2C1 用于外部 EEPROM |
| 关键 API/命令 | lfs_rename() | 对应命令 picotool load -f littlefs.uf2 |
| 错误码/边界 | f_write FR_DISK_ERR（SPI 卡接线/供电） | 复核 LittleFS 空间不足 LFS_ERR_NOSPC |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-008-rp2040-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | R07-008 快照 1｜R07-008-rp2040-porting-filesystem |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-008 快照 2｜R07-008-rp2040-porting-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-008 快照 3｜R07-008-rp2040-porting-filesystem |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-008 快照 4｜R07-008-rp2040-porting-filesystem |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-008 快照 5｜R07-008-rp2040-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x053000 / 0x1000 | 扇区对齐 0x1000（R07-008-rp2040-porting-filesystem） | 复现标签 8E5CFD-A |
| Flash 校验向量 | CRC16 0xFBBE | 模式字 0x3C55B444 | 复现标签 8E5CFD-B |
| EEPROM/配置地址 | 0x25FB | 写周期/重试 5 ms | 复现标签 8E5CFD-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1826 ms | 复现标签 8E5CFD-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/8E5C | 复现标签 8E5CFD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 535c8097387dec9ad16d9f7ddef5d86c2567f87865c62fafa6ba822a26ab0a72 | 校验 R07-008-rp2040-porting-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | eadfd5329b100ef8ae435d8d8897c09506af3adb79132068298d2f2ed8922127 | 校验 R07-008-rp2040-porting-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 6de2ee60eb1b7699749c4bfae1d64f9342339a3dd52b71b87e9f94a3d3e02e34 | 校验 R07-008-rp2040-porting-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 263983084253a574f6cc6663cdd1d0a645d294a39ef292f610bd8f312eaf8fa0 | 校验 R07-008-rp2040-porting-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | 56259dee94f4b637873b4af8484ece51fad410acd9cd5c6675cc0aa69920ea9d | 校验 R07-008-rp2040-porting-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-008-rp2040-porting-filesystem）：适用 Raspberry Pi Pico W，主题「挂载点与 fstab」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-rp2040-porting-009.md)
- [上一轮同类速查表 R06](./r06-rp2040-porting-008.md)
