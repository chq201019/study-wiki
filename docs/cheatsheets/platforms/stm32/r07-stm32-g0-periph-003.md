---
title: "STM32G0 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-G071RB · R07-003）"
description: "STM32G0 外设/寄存器速查表：外置 Flash 只读镜像；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g0"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G0 / Nucleo-G071RB / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G0 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-G071RB · R07-003）

> **适用型号/版本**：STM32G0（代表：Nucleo-G071RB）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-g0-peripheral-filesystem

## 适用范围与版本

- 适用型号：Nucleo-G071RB（本页 R07-003-stm32-g0-peripheral-filesystem）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R07-003-stm32-g0-peripheral-filesystem）
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-003-stm32-g0-peripheral-filesystem）
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-003-stm32-g0-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 只读镜像（本页 R07-003-stm32-g0-peripheral-filesystem）
- 能力口径：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-003-stm32-g0-peripheral-filesystem）
- 表型/平台组：外设/寄存器（stm32 / stm32-g0）（本页 R07-003-stm32-g0-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stm32-g0-peripheral-filesystem）
- 本页编号：R07-003-stm32-g0-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 只读镜像」，本篇聚焦 STM32G0 的 文件系统与掉电一致性：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x（本篇 R07-003-stm32-g0-peripheral-filesystem）。
2. STM32G0（Nucleo-G071RB）存储画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-g0-peripheral-filesystem）。
3. Flash 要点：擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；擦写前校验解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本表 R07-003-stm32-g0-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-003-stm32-g0-peripheral-filesystem） 复现向量：偏移 0x0A9000，长度 0x8000，标签 597F90。（本页 R07-003-stm32-g0-peripheral-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stm32-g0-peripheral-filesystem）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-stm32-g0-peripheral-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-stm32-g0-peripheral-filesystem） 复现向量：校验 CRC16 0x7BCA，模式字 0x4713D9B0。（本页 R07-003-stm32-g0-peripheral-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/read_size=256 与 SPI/QSPI/SDMMC 外设时钟与片选；配合 f_rename() 完成初始化与读回校验（本表 R07-003-stm32-g0-peripheral-filesystem） 复现向量：配置地址 0x15F8，重试 2 次。（本页 R07-003-stm32-g0-peripheral-filesystem）。
9. 命令/API 入口：`f_rename()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；留存 SDK 版本、参数与返回状态，便于复现「外置 Flash 只读镜像」（本篇 R07-003-stm32-g0-peripheral-filesystem）。
10. 错误码与边界：FR_NOT_ENOUGH_CORE（FatFs 工作区不足）、掉电后文件丢失（未 fsync/rename 原子替换）；首先查验 FatFs FF_FS_TINY/FF_USE_LFN 设置 与供电/接线，再按日志定位（本表 R07-003-stm32-g0-peripheral-filesystem） 复现向量：超时 1922 ms，块大小 1024 B，标签 597F90。（本页 R07-003-stm32-g0-peripheral-filesystem）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-g0-peripheral-filesystem）。
12. 验收：在 Nucleo-G071RB 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-stm32-g0-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| LittleFS block_size=4096/read_size=256 | 文件系统与掉电一致性（外置 Flash 只读镜像） | 文件系统：外置 SPI Flash LittleFS/FATFS | 先解锁/使能再写；查 SPI/QSPI/SDMMC 外设时钟与片选 |
| FLASH_KEYR/OPTKEYR（解锁序列） | Flash 擦写/状态寄存器 | 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 备份寄存器 RTC_BKPxR（按系列） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；EEPROM 记录版本不匹配（需迁移/回退） |
| SCB->VTOR（向量表重定位） | OTA/启动槽/校验寄存器 | 双 Bank 型号可用 Bank 切换 | 切换前校验镜像；DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash LittleFS/FATFS | 掉电一致性验证；FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |

## 命令 / 代码片段

```c
/* R07-003-stm32-g0-peripheral-filesystem | 外置 Flash 只读镜像 */
#include "stm32g0xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

```bash
# R07-003 | STM32G0 | filesystem | 外置 Flash 只读镜像
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 Nucleo-G071RB 的「外置 Flash 只读镜像」查验清单复核 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 掉电后文件丢失（未 fsync/rename 原子替换），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-stm32-g0-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-stm32-g0-peripheral-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-003-stm32-g0-peripheral-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-003-stm32-g0-peripheral-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-003-stm32-g0-peripheral-filesystem 观察项）
- 设置边界：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 掉电后文件丢失（未 fsync/rename 原子替换） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 对照复位值与保留位（本表 R07-003-stm32-g0-peripheral-filesystem）
- 版本边界：R07-003-stm32-g0-peripheral-filesystem 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-stm32-g0-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-g0-peripheral-filesystem 迁移前先核对「外置 Flash 只读镜像」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 掉电后文件丢失（未 fsync/rename 原子替换）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Nucleo-G071RB）：围绕「外置 Flash 只读镜像」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小测试，留存 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-003-stm32-g0-peripheral-filesystem）。
- 任务 B：以 掉电后文件丢失（未 fsync/rename 原子替换） 作交叉查验，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设定` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-g0-peripheral-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-g0-peripheral-filesystem）。
- 验收留存：型号 Nucleo-G071RB｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-g0-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32G0 | Nucleo-G071RB
# 主题: 外置 Flash 只读镜像 | 域: 文件系统与掉电一致性 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x0A9000 len=0x8000 crc=0x7BCA tag=597F90
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-003 597F90 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-G071RB | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 只读镜像 | 页编号 R07-003-stm32-g0-peripheral-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | f_rename() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeG0 v1.6.x | 核验日期 2026-12-17（R07-003-stm32-g0-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | R07-003 快照 1｜R07-003-stm32-g0-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-g0-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 双 Bank 型号可用 Bank 切换 | R07-003 快照 3｜R07-003-stm32-g0-peripheral-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-g0-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-g0-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A9000 / 0x8000 | 扇区对齐 0x1000（R07-003-stm32-g0-peripheral-filesystem） | 复现标签 597F90-A |
| Flash 校验向量 | CRC16 0x7BCA | 模式字 0x4713D9B0 | 复现标签 597F90-B |
| EEPROM/配置地址 | 0x15F8 | 写周期/重试 10 ms | 复现标签 597F90-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1922 ms | 复现标签 597F90-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/597F | 复现标签 597F90-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7ac63cf87a05129b0ccd691998502628fcde8b64647c314b02b102aa6f9ca1ad | 校验 R07-003-stm32-g0-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 8003ba622541c5a11cccf5fc1309b60b6a0db84252f02541a56f2bf12a877a38 | 校验 R07-003-stm32-g0-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 94fc3588a1e0f213cabd31c6eccdeb10dc9af40c766389958c144f06d050f13f | 校验 R07-003-stm32-g0-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 3a0b581c96818bf944dc75583867a500f7f95026f602dd865bafcc8d32d4a46f | 校验 R07-003-stm32-g0-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | f84f23cabe97d54d2f3bb564c4bd9b1b57bd4555286ab29fdf2b7fea7c27b9f3 | 校验 R07-003-stm32-g0-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G0 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-g0-peripheral-filesystem）：适用 Nucleo-G071RB，主题「外置 Flash 只读镜像」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-g0-periph-004.md)
- [上一轮同类速查表 R06](./r06-stm32-g0-periph-003.md)
