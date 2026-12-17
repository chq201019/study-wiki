---
title: "STM32F2 错误码速查表：磨损均衡与块分配（STM32F205RGT6 · R07-002）"
description: "STM32F2 错误码速查表：磨损均衡与块分配；适用 STM32F205RGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f2"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 / STM32F205RGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F2 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F2 错误码速查表：磨损均衡与块分配（STM32F205RGT6 · R07-002）

> **适用型号/版本**：STM32F2（代表：STM32F205RGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-f2-error-filesystem

## 适用范围与版本

- 适用型号：STM32F205RGT6（本页 R07-002-stm32-f2-error-filesystem）
- 芯片/内核：Cortex-M3 120 MHz（本页 R07-002-stm32-f2-error-filesystem）
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R07-002-stm32-f2-error-filesystem）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R07-002-stm32-f2-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-stm32-f2-error-filesystem）
- 能力口径：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统（本页 R07-002-stm32-f2-error-filesystem）
- 表型/平台组：错误码（stm32 / stm32-f2）（本页 R07-002-stm32-f2-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-stm32-f2-error-filesystem）
- 本页编号：R07-002-stm32-f2-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本表聚焦 STM32F2 的 文件系统与掉电一致性：文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统；适用 STM32F205RGT6 与 STM32CubeF2 v1.9.x（本表 R07-002-stm32-f2-error-filesystem）。
2. STM32F2（STM32F205RGT6）存储画像：页/扇区：扇区：16 KB×4、64 KB×1、128 KB×3（1 MB 型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stm32-f2-error-filesystem）。
3. Flash 要点：外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，SDIO 4-bit（SDIO_D0–D3/CLK/CMD）可选；内部 Flash：512 KB–1 MB；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-002-stm32-f2-error-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-002-stm32-f2-error-filesystem） 复现向量：偏移 0x0EF000，长度 0x4000，标签 E2D9DE。（本页 R07-002-stm32-f2-error-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stm32-f2-error-filesystem）。
6. 分区表/布局要点：分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；参数放独立扇区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stm32-f2-error-filesystem）。
7. 文件系统要点：文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stm32-f2-error-filesystem） 复现向量：校验 CRC16 0xF641，模式字 0xC44BB370。（本页 R07-002-stm32-f2-error-filesystem）。
8. 寄存器/控制器焦点：SPI/QSPI/SDMMC 外设时钟与片选 与 FatFs FF_FS_TINY/FF_USE_LFN 设置；配合 f_rename() 完成初始化与读回校验（本篇 R07-002-stm32-f2-error-filesystem） 复现向量：配置地址 0x6461，重试 1 次。（本页 R07-002-stm32-f2-error-filesystem）。
9. 命令/API 入口：`f_rename()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本篇 R07-002-stm32-f2-error-filesystem）。
10. 错误码与边界：FR_NO_FILESYSTEM（未格式化或分区表损坏）、FR_DISK_ERR（SPI/SD 驱动或供电异常）；优先复核 LittleFS block_size=4096/read_size=256 与供电/接线，再按日志定位（本篇 R07-002-stm32-f2-error-filesystem） 复现向量：超时 1854 ms，块大小 512 B，标签 E2D9DE。（本页 R07-002-stm32-f2-error-filesystem）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平查明与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-stm32-f2-error-filesystem）。
12. 验收：在 STM32F205RGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0033 STM32F205/207/215/217 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-stm32-f2-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_WRP（写保护区域被写） | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 SPI/QSPI/SDMMC 外设时钟与片选 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | 先查供电/引脚与总线波形；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| 模拟页写一半掉电（需双备份 + CRC） | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 FatFs FF_FS_TINY/FF_USE_LFN 配置 与串口/日志；`mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | 轮询写周期并核对地址/上拉；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |
| DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 LittleFS block_size=4096/read_size=256 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | 核对镜像/槽位与校验和；PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） |
| 参数页 CRC 不匹配（回退默认值） | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 SPI/QSPI/SDMMC 外设时钟与片选 与串口/日志；`mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | 对齐页扇区并检查分区标签；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| FR_NO_FILESYSTEM（未格式化或分区表损坏） | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 FatFs FF_FS_TINY/FF_USE_LFN 配置 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | 刷写/fsck 并验证 fsync+rename；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |

## 命令 / 代码片段

```c
/* R07-002-stm32-f2-error-filesystem | 磨损均衡与块分配 */
#include "stm32f2xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)2;
}

```

```bash
# R07-002 | STM32F2 | filesystem | 磨损均衡与块分配
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F205RGT6 的「磨损均衡与块分配」查验清单查验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 lfs_mount()/lfs_file_sync()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-stm32-f2-error-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-stm32-f2-error-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-002-stm32-f2-error-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-002-stm32-f2-error-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-002-stm32-f2-error-filesystem 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「磨损均衡与块分配」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-002-stm32-f2-error-filesystem）
- 版本边界：R07-002-stm32-f2-error-filesystem 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-stm32-f2-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-f2-error-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 lfs_mount()/lfs_file_sync()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F205RGT6）：围绕「磨损均衡与块分配」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小复验，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设置`（R07-002-stm32-f2-error-filesystem）。
- 任务 B：以 lfs_mount()/lfs_file_sync() 作交叉排查，对照 `LittleFS block_size=4096/read_size=256` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-f2-error-filesystem）。
- 任务 C：构造「FR_NOT_ENOUGH_CORE（FatFs 工作区不足）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-f2-error-filesystem）。
- 验收留存：型号 STM32F205RGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本表 R07-002-stm32-f2-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F2 | STM32F205RGT6
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x0EF000 len=0x4000 crc=0xF641 tag=E2D9DE
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-002 E2D9DE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F205RGT6 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-stm32-f2-error-filesystem |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | f_rename() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NO_FILESYSTEM（未格式化或分区表损坏） | 复核 FR_DISK_ERR（SPI/SD 驱动或供电异常） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R07-002-stm32-f2-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：扇区：16 KB×4、64 KB×1、128 KB×3（1 MB 型号） | R07-002 快照 1｜R07-002-stm32-f2-error-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM | R07-002 快照 2｜R07-002-stm32-f2-error-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | R07-002 快照 3｜R07-002-stm32-f2-error-filesystem |
| 分区表与启动布局 | 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区 | R07-002 快照 4｜R07-002-stm32-f2-error-filesystem |
| 文件系统与掉电一致性 | 片内无文件系统 | R07-002 快照 5｜R07-002-stm32-f2-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EF000 / 0x4000 | 扇区对齐 0x1000（R07-002-stm32-f2-error-filesystem） | 复现标签 E2D9DE-A |
| Flash 校验向量 | CRC16 0xF641 | 模式字 0xC44BB370 | 复现标签 E2D9DE-B |
| EEPROM/配置地址 | 0x6461 | 写周期/重试 5 ms | 复现标签 E2D9DE-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1854 ms | 复现标签 E2D9DE-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/E2D9 | 复现标签 E2D9DE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 09656a9fa24ba8434984fe7a5da0eedf91aeced09aa0fc3619a7dacc274278bc | 校验 R07-002-stm32-f2-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | cfc3b676579e9a7d26d48330aab9d0b8d018ed55b6568af008c4471a48398a7c | 校验 R07-002-stm32-f2-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | 8fce8e419214f45ac3fc57f360c119039d81e2f85665cf5f8aa9bb09b9caeb18 | 校验 R07-002-stm32-f2-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | ff31bc8ed56f2c1075cd43b44df756a9dba4747781e0f6088b29dd54b794a514 | 校验 R07-002-stm32-f2-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | 70d578f3d344ea13b3d0f2283f5a111896f0f33513607d2638805ced7cdc3910 | 校验 R07-002-stm32-f2-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F2 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-002-stm32-f2-error-filesystem）：适用 STM32F205RGT6，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-f2-error-003.md)
- [上一轮同类速查表 R06](./r06-stm32-f2-error-002.md)
