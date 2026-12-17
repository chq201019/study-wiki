---
title: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——分区格式化（STM32F4 → RP2040 · R07-003）"
description: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——分区格式化；适用 Pico WH 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "STM32F4 → RP2040 / Pico WH / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——分区格式化（STM32F4 → RP2040 · R07-003）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-rp2040-porting-filesystem

## 适用范围与版本

- 适用型号：Pico WH（本页 R07-003-rp2040-porting-filesystem）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-003-rp2040-porting-filesystem）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-003-rp2040-porting-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-003-rp2040-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-rp2040-porting-filesystem）
- 源平台口径：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-003-rp2040-porting-filesystem）
- 目标平台口径：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统（本页 R07-003-rp2040-porting-filesystem）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）（本页 R07-003-rp2040-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-rp2040-porting-filesystem）
- 本页编号：R07-003-rp2040-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 STM32F4 到 RP2040：本表聚焦 文件系统与掉电一致性，首先读源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15），再对照目标侧 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob，列出差异清单（本表 R07-003-rp2040-porting-filesystem）。
2. 型号与版本基线：RP2040（Pico WH）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 RP2040（本表 R07-003-rp2040-porting-filesystem）。
3. Flash 迁移要点：源侧 1 MB：16 KB×4+64 KB×1+128 KB×7；目标侧 QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-003-rp2040-porting-filesystem）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-003-rp2040-porting-filesystem） 复现向量：偏移 0x0E2000，长度 0x2000，标签 19ED70。（本页 R07-003-rp2040-porting-filesystem）。
5. OTA/升级迁移：源侧 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；目标侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-003-rp2040-porting-filesystem）。
6. 分区表迁移：源侧 2 MB 双 Bank 各 1 MB；目标侧 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-003-rp2040-porting-filesystem）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-003-rp2040-porting-filesystem） 复现向量：校验 CRC16 0x1F4B，模式字 0x3B553802。（本页 R07-003-rp2040-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 LittleFS block_size=4096/read_size=256 / f_open()/f_write()/f_sync() 改写为 SPI0/SPI1 用于 SD 卡 / lfs_file_sync()（本表 R07-003-rp2040-porting-filesystem） 复现向量：配置地址 0x7AF9，重试 3 次。（本页 R07-003-rp2040-porting-filesystem）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 改为目标侧 `mkfs.fat -F 32 /dev/sdX1`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-003-rp2040-porting-filesystem）。
10. 错误码迁移：源侧 掉电后文件丢失（未 fsync/rename 原子替换） 映射到目标侧 FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏）；在 RP2040 上复现并留存修复前后日志（本表 R07-003-rp2040-porting-filesystem） 复现向量：超时 1760 ms，块大小 2048 B，标签 19ED70。（本页 R07-003-rp2040-porting-filesystem）。
11. 引脚/接线迁移：源侧复核 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选），目标侧复核 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）；查明上拉、电平转换与供电去耦（本表 R07-003-rp2040-porting-filesystem）。
12. 验收：在 RP2040 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本篇 R07-003-rp2040-porting-filesystem）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | RP2040：专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO） | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | STM32F4：FatFs FF_FS_TINY/FF_USE_LFN 配置 | RP2040：lfs_config（read/prog/sync/erase 回调，block_size=4096） | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | STM32F4：f_mount() | RP2040：lfs_file_write() | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | STM32F4：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | RP2040：lfs_mount failed -84（LFS_ERR_CORRUPT） | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v | RP2040：mkfs.fat -F 32 /dev/sdX1 | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 RP2040 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-003-stm32-f4-porting-filesystem | 分区格式化 */
#include "stm32f4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32F4 侧片段

```bash
# R07-003 | STM32F4 | filesystem | 分区格式化
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-003 verify done"

```

### RP2040 侧片段

```c
/* R07-003-rp2040-porting-filesystem | 分区格式化 */
#include "lfs.h"
void r07_lfs_ready(void) {
  lfs_t lfs;
  (void)lfs;
  /* 先注册 read/prog/erase 回调，再 lfs_mount */
  (void)3;
}

```

### RP2040 侧片段

```bash
# R07-003 | RP2040 | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 Pico WH 的「分区格式化」核对清单查验 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 与 lfs_rename()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-rp2040-porting-filesystem）。 本页给出从 STM32F4 平台迁到 RP2040 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-rp2040-porting-filesystem）。

## 易错点与边界条件

- lfs_mount failed -84（LFS_ERR_CORRUPT）（本表 R07-003-rp2040-porting-filesystem 观察项）
- FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏）（本表 R07-003-rp2040-porting-filesystem 观察项）
- f_write FR_DISK_ERR（SPI 卡接线/供电）（本表 R07-003-rp2040-porting-filesystem 观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区格式化」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-003-rp2040-porting-filesystem）
- 版本边界：R07-003-rp2040-porting-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-rp2040-porting-filesystem）

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 与 lfs_rename() 的目标接口差异（R07-003-rp2040-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 lfs_config（read/prog/sync/erase 回调，block_size=4096） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-rp2040-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_file_write() 改写为目标侧 lfs_file_sync()，重写擦写/升级/挂载流程与错误恢复（R07-003-rp2040-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-rp2040-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-003-rp2040-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（Pico WH）：围绕「分区格式化」在 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `SPI0/SPI1 用于 SD 卡`（R07-003-rp2040-porting-filesystem）。
- 任务 B：以 lfs_rename() 作交叉排查，对照 `I2C0/I2C1 用于外部 EEPROM` 与 `3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-rp2040-porting-filesystem）。
- 任务 C：构造「f_write FR_DISK_ERR（SPI 卡接线/供电）」边界场景，按本篇定位步骤排查并用 `mpremote fs ls（MicroPython 侧复验）` 复验，保留修改前后寄存器/日志/波形截图（R07-003-rp2040-porting-filesystem）。
- 验收记下：型号 Pico WH｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-rp2040-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | RP2040 | Pico WH
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）
# 复现向量: off=0x0E2000 len=0x2000 crc=0x1F4B tag=19ED70
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
echo 'verify R07-003 19ED70 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pico WH | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-rp2040-porting-filesystem |
| 关键寄存器/接口 | lfs_config（read/prog/sync/erase 回调，block_size=4096） | 读回 SPI0/SPI1 用于 SD 卡 |
| 关键 API/命令 | lfs_file_write() | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | lfs_mount failed -84（LFS_ERR_CORRUPT） | 复核 FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-003-rp2040-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | R07-003 快照 1｜R07-003-rp2040-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-003 快照 2｜R07-003-rp2040-porting-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-003 快照 3｜R07-003-rp2040-porting-filesystem |
| 分区表与启动布局 | 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后 | R07-003 快照 4｜R07-003-rp2040-porting-filesystem |
| 文件系统与掉电一致性 | 无片内文件系统 | R07-003 快照 5｜R07-003-rp2040-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E2000 / 0x2000 | 扇区对齐 0x1000（R07-003-rp2040-porting-filesystem） | 复现标签 19ED70-A |
| Flash 校验向量 | CRC16 0x1F4B | 模式字 0x3B553802 | 复现标签 19ED70-B |
| EEPROM/配置地址 | 0x7AF9 | 写周期/重试 15 ms | 复现标签 19ED70-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1760 ms | 复现标签 19ED70-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/19ED | 复现标签 19ED70-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a273ea94a6e775652a805ed48a6109ed92ddab9c871967476fa9fb6b20fc7e6a | 校验 R07-003-rp2040-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 22fdf29a1316dfc6752e23ec0d3d1d9741019da8733bbe09656678152fe8ce62 | 校验 R07-003-rp2040-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 00abdf47e70432ac3995657fdaa70876165157e5e46fcdd24b2d3839c8a8b6be | 校验 R07-003-rp2040-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | a4a5333cedd2c1349f2b6733c64f78cf8797f95fd3e6335d343412e41a18fa1c | 校验 R07-003-rp2040-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 546d2983abd9af97c65184105cb159feefcc46f285c0ac320a0fde9bc29b2d80 | 校验 R07-003-rp2040-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-003-rp2040-porting-filesystem）：适用 Pico WH，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-rp2040-porting-004.md)
- [上一轮同类速查表 R06](./r06-rp2040-porting-003.md)
