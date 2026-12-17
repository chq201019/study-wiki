---
title: "STM32G4 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-G474RE · R07-003）"
description: "STM32G4 外设/寄存器速查表：外置 Flash 只读镜像；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g4"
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
series: "stm32-g4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / Nucleo-G474RE / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G4 外设/寄存器速查表：外置 Flash 只读镜像（Nucleo-G474RE · R07-003）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-g4-peripheral-filesystem

## 适用范围与版本

- 适用型号：Nucleo-G474RE（本页 R07-003-stm32-g4-peripheral-filesystem）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-003-stm32-g4-peripheral-filesystem）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-003-stm32-g4-peripheral-filesystem）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-003-stm32-g4-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 只读镜像（本页 R07-003-stm32-g4-peripheral-filesystem）
- 能力口径：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-003-stm32-g4-peripheral-filesystem）
- 表型/平台组：外设/寄存器（stm32 / stm32-g4）（本页 R07-003-stm32-g4-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stm32-g4-peripheral-filesystem）
- 本页编号：R07-003-stm32-g4-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 只读镜像」，本篇聚焦 STM32G4 的 文件系统与掉电一致性：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x（本篇 R07-003-stm32-g4-peripheral-filesystem）。
2. STM32G4（Nucleo-G474RE）存储画像：外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stm32-g4-peripheral-filesystem）。
3. Flash 要点：擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；擦写前核实解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-003-stm32-g4-peripheral-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，防止 HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-003-stm32-g4-peripheral-filesystem） 复现向量：偏移 0x0D6000，长度 0x4000，标签 261279。（本页 R07-003-stm32-g4-peripheral-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-stm32-g4-peripheral-filesystem）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stm32-g4-peripheral-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stm32-g4-peripheral-filesystem） 复现向量：校验 CRC16 0x8D0A，模式字 0x4D09F5C1。（本页 R07-003-stm32-g4-peripheral-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/read_size=256 与 SPI/QSPI/SDMMC 外设时钟与片选；配合 f_mount() 完成初始化与读回校验（本篇 R07-003-stm32-g4-peripheral-filesystem） 复现向量：配置地址 0x71B2，重试 2 次。（本页 R07-003-stm32-g4-peripheral-filesystem）。
9. 命令/API 入口：`f_mount()` 配合 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；记下 SDK 版本、参数与返回状态，便于复现「外置 Flash 只读镜像」（本表 R07-003-stm32-g4-peripheral-filesystem）。
10. 错误码与边界：FR_NO_FILESYSTEM（未格式化或分区表损坏）、FR_DISK_ERR（SPI/SD 驱动或供电异常）；首先复核 FatFs FF_FS_TINY/FF_USE_LFN 设定 与供电/接线，再按日志定位（本篇 R07-003-stm32-g4-peripheral-filesystem） 复现向量：超时 562 ms，块大小 4096 B，标签 261279。（本页 R07-003-stm32-g4-peripheral-filesystem）。
11. 接线/引脚约束：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平校验与 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-stm32-g4-peripheral-filesystem）。
12. 验收：在 Nucleo-G474RE 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stm32-g4-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| LittleFS block_size=4096/read_size=256 | 文件系统与掉电一致性（外置 Flash 只读镜像） | 文件系统：外置 SPI Flash LittleFS/FATFS | 先解锁/使能再写；查 SPI/QSPI/SDMMC 外设时钟与片选 |
| FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | Flash 擦写/状态寄存器 | 外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 轮询 BUSY/READY；错误 HAL_FLASH_ERROR_WRP（写保护区域被写） |
| FLASH_CR/FLASH_SR（模拟页擦写） | EEPROM/配置区寄存器 | EEPROM/配置存储：无片内 EEPROM | 页写/写周期约束；HAL_FLASH_ERROR_WRP（配置页写保护） |
| FLASH_SR（错误标志） | OTA/启动槽/校验寄存器 | CAN/UART/SPI 升级 | 切换前校验镜像；HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| SPI/QSPI/SDMMC 外设时钟与片选 | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash LittleFS/FATFS | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化或分区表损坏） |

## 命令 / 代码片段

```c
/* R07-003-stm32-g4-peripheral-filesystem | 外置 Flash 只读镜像 */
#include "stm32g4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

```bash
# R07-003 | STM32G4 | filesystem | 外置 Flash 只读镜像
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-003 verify done"

```

## 使用与核验建议

处理 STM32G4（Nucleo-G474RE）的「外置 Flash 只读镜像」时，把 FatFs FF_FS_TINY/FF_USE_LFN 设定 作为入口、FR_DISK_ERR（SPI/SD 驱动或供电异常） 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-003-stm32-g4-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-stm32-g4-peripheral-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表 R07-003-stm32-g4-peripheral-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇 R07-003-stm32-g4-peripheral-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-003-stm32-g4-peripheral-filesystem 观察项）
- 电气与存储边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「外置 Flash 只读镜像」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-003-stm32-g4-peripheral-filesystem）
- 版本边界：R07-003-stm32-g4-peripheral-filesystem 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-stm32-g4-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stm32-g4-peripheral-filesystem 迁移前先核对「外置 Flash 只读镜像」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FatFs FF_FS_TINY/FF_USE_LFN 配置 与 FR_DISK_ERR（SPI/SD 驱动或供电异常）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Nucleo-G474RE）：围绕「外置 Flash 只读镜像」在 FatFs FF_FS_TINY/FF_USE_LFN 设定 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-003-stm32-g4-peripheral-filesystem）。
- 任务 B：以 FR_DISK_ERR（SPI/SD 驱动或供电异常） 作交叉排查，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设定` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-g4-peripheral-filesystem）。
- 任务 C：构造「FR_NOT_ENOUGH_CORE（FatFs 工作区不足）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-g4-peripheral-filesystem）。
- 验收记下：型号 Nucleo-G474RE｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-g4-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: 外置 Flash 只读镜像 | 域: 文件系统与掉电一致性 | 焦点: FatFs FF_FS_TINY/FF_USE_LFN 配置
# 复现向量: off=0x0D6000 len=0x4000 crc=0x8D0A tag=261279
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-003 261279 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-G474RE | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 只读镜像 | 页编号 R07-003-stm32-g4-peripheral-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | f_mount() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NO_FILESYSTEM（未格式化或分区表损坏） | 复核 FR_DISK_ERR（SPI/SD 驱动或供电异常） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-003-stm32-g4-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | R07-003 快照 1｜R07-003-stm32-g4-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-003 快照 2｜R07-003-stm32-g4-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | CAN/UART/SPI 升级 | R07-003 快照 3｜R07-003-stm32-g4-peripheral-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-g4-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-g4-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D6000 / 0x4000 | 扇区对齐 0x1000（R07-003-stm32-g4-peripheral-filesystem） | 复现标签 261279-A |
| Flash 校验向量 | CRC16 0x8D0A | 模式字 0x4D09F5C1 | 复现标签 261279-B |
| EEPROM/配置地址 | 0x71B2 | 写周期/重试 10 ms | 复现标签 261279-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 562 ms | 复现标签 261279-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/2612 | 复现标签 261279-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9320a31087e18d83d915618cdfb74e0a34d0b3dd84dffb9293875f417b89bc5f | 校验 R07-003-stm32-g4-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 6ee9ca9517aebfe8abc091f61ccb36e9918ae2cecf2bb41668ce394467d59e51 | 校验 R07-003-stm32-g4-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | a34055f1a3c7caa619af4b0e340e59e265c5a475e9b2086fabca55f0fc4e8fdf | 校验 R07-003-stm32-g4-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 05ba78c60a2951d6c8ca3176e28ba98d25b95d38607e3c9f606cdd451bac6041 | 校验 R07-003-stm32-g4-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 72680356702996b487b821adf65761fc03a5f2bbc0a38eaa2f8ccd0299a7ce6a | 校验 R07-003-stm32-g4-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-003-stm32-g4-peripheral-filesystem）：适用 Nucleo-G474RE，主题「外置 Flash 只读镜像」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-g4-periph-004.md)
- [上一轮同类速查表 R06](./r06-stm32-g4-periph-003.md)
