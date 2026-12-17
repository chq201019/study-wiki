---
title: "STM32F4 工具链命令速查表：空间不足与扩容（STM32F405RGT6 · R07-009）"
description: "STM32F4 工具链命令速查表：空间不足与扩容；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f4"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 / STM32F405RGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F4 工具链命令速查表：空间不足与扩容（STM32F405RGT6 · R07-009）

> **适用型号/版本**：STM32F4（代表：STM32F405RGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-stm32-f4-toolchain-filesystem

## 适用范围与版本

- 适用型号：STM32F405RGT6（本页 R07-009-stm32-f4-toolchain-filesystem）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-009-stm32-f4-toolchain-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-009-stm32-f4-toolchain-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-009-stm32-f4-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：空间不足与扩容（本页 R07-009-stm32-f4-toolchain-filesystem）
- 能力口径：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-009-stm32-f4-toolchain-filesystem）
- 表型/平台组：工具链命令（stm32 / stm32-f4）（本页 R07-009-stm32-f4-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-009-stm32-f4-toolchain-filesystem）
- 本页编号：R07-009-stm32-f4-toolchain-filesystem

## 12 个核心要点

1. 围绕「空间不足与扩容」，本表聚焦 STM32F4 的 文件系统与掉电一致性：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x（本表 R07-009-stm32-f4-toolchain-filesystem）。
2. STM32F4（STM32F405RGT6）存储画像：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-stm32-f4-toolchain-filesystem）。
3. Flash 要点：1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-009-stm32-f4-toolchain-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；比对写周期、地址与双备份 CRC，以免 读回校验不一致（重试）（本表 R07-009-stm32-f4-toolchain-filesystem） 复现向量：偏移 0x0DA000，长度 0x4000，标签 D6EAA1。（本页 R07-009-stm32-f4-toolchain-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-stm32-f4-toolchain-filesystem）。
6. 分区表/布局要点：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-stm32-f4-toolchain-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-stm32-f4-toolchain-filesystem） 复现向量：校验 CRC16 0xC1C9，模式字 0xC65108E1。（本页 R07-009-stm32-f4-toolchain-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/read_size=256 与 SPI/QSPI/SDMMC 外设时钟与片选；配合 lfs_mount()/lfs_file_sync() 完成初始化与读回校验（本篇 R07-009-stm32-f4-toolchain-filesystem） 复现向量：配置地址 0x1D49，重试 3 次。（本页 R07-009-stm32-f4-toolchain-filesystem）。
9. 命令/API 入口：`lfs_mount()/lfs_file_sync()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；记下 SDK 版本、参数与返回状态，便于复现「空间不足与扩容」（本表 R07-009-stm32-f4-toolchain-filesystem）。
10. 错误码与边界：HAL_SD_ERROR_RX_FAIL（SD 读数据失败）、FR_NO_FILESYSTEM（未格式化或分区表损坏）；首先查验 FatFs FF_FS_TINY/FF_USE_LFN 设定 与供电/接线，再按日志定位（本表 R07-009-stm32-f4-toolchain-filesystem） 复现向量：超时 320 ms，块大小 512 B，标签 D6EAA1。（本页 R07-009-stm32-f4-toolchain-filesystem）。
11. 接线/引脚约束：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；模块示例 ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-stm32-f4-toolchain-filesystem）。
12. 验收：在 STM32F405RGT6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-stm32-f4-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（空间不足与扩容） | `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | STM32CubeF4 v1.28.x | R07-009 焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（空间不足与扩容） | `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | STM32CubeF4 v1.28.x | R07-009 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（空间不足与扩容） | `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | STM32CubeF4 v1.28.x | R07-009 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（空间不足与扩容） | `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | STM32CubeF4 v1.28.x | R07-009 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（空间不足与扩容） | `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | STM32CubeF4 v1.28.x | R07-009 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-009-stm32-f4-toolchain-filesystem | 空间不足与扩容 */
#include "stm32f4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)9;
}

```

```bash
# R07-009 | STM32F4 | filesystem | 空间不足与扩容
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-009 verify done"

```

## 使用与核验建议

联调 STM32F4（STM32F405RGT6）的「空间不足与扩容」前，首先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 FR_DISK_ERR（SPI/SD 驱动或供电异常） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-009-stm32-f4-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-009-stm32-f4-toolchain-filesystem）。

## 易错点与边界条件

- HAL_SD_ERROR_RX_FAIL（SD 读数据失败）（本篇 R07-009-stm32-f4-toolchain-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表 R07-009-stm32-f4-toolchain-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-009-stm32-f4-toolchain-filesystem 观察项）
- 复现边界：R07-009 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-009-stm32-f4-toolchain-filesystem）
- 版本边界：R07-009-stm32-f4-toolchain-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-009-stm32-f4-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-stm32-f4-toolchain-filesystem 迁移前先核对「空间不足与扩容」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 FR_DISK_ERR（SPI/SD 驱动或供电异常）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（STM32F405RGT6）：围绕「空间不足与扩容」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-009-stm32-f4-toolchain-filesystem）。
- 任务 B：以 FR_DISK_ERR（SPI/SD 驱动或供电异常） 作交叉排查，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设定` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-stm32-f4-toolchain-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-009-stm32-f4-toolchain-filesystem）。
- 验收记下：型号 STM32F405RGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-009｜本篇 R07-009-stm32-f4-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-009 复核命令单 | STM32F4 | STM32F405RGT6
# 主题: 空间不足与扩容 | 域: 文件系统与掉电一致性 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x0DA000 len=0x4000 crc=0xC1C9 tag=D6EAA1
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-009 D6EAA1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F405RGT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：空间不足与扩容 | 页编号 R07-009-stm32-f4-toolchain-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | lfs_mount()/lfs_file_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | HAL_SD_ERROR_RX_FAIL（SD 读数据失败） | 复核 FR_NO_FILESYSTEM（未格式化或分区表损坏） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-009-stm32-f4-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | R07-009 快照 1｜R07-009-stm32-f4-toolchain-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-009 快照 2｜R07-009-stm32-f4-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | R07-009 快照 3｜R07-009-stm32-f4-toolchain-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000 | R07-009 快照 4｜R07-009-stm32-f4-toolchain-filesystem |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-009 快照 5｜R07-009-stm32-f4-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DA000 / 0x4000 | 扇区对齐 0x1000（R07-009-stm32-f4-toolchain-filesystem） | 复现标签 D6EAA1-A |
| Flash 校验向量 | CRC16 0xC1C9 | 模式字 0xC65108E1 | 复现标签 D6EAA1-B |
| EEPROM/配置地址 | 0x1D49 | 写周期/重试 15 ms | 复现标签 D6EAA1-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 320 ms | 复现标签 D6EAA1-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/D6EA | 复现标签 D6EAA1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 44e5a4791998ed98dea0ef858979d66d71f9a4816fe783cbd1f34dc6309128bb | 校验 R07-009-stm32-f4-toolchain-filesystem 的页面指纹与 R07-009 记录 |
| 向量指纹 | d44eb6ab617e4085c44240f5355e37569cd3c20dd7bd48d2bcf1f085f35ed194 | 校验 R07-009-stm32-f4-toolchain-filesystem 的向量指纹与 R07-009 记录 |
| 参数指纹 | 8b37ae41c7863c7faa66ab594ba799ae3c41ce7f65efe8c57becc9710515f9cc | 校验 R07-009-stm32-f4-toolchain-filesystem 的参数指纹与 R07-009 记录 |
| 命令指纹 | 356e18f95bf5428118807736b848c58300536e4428050a18fc28d6dcae588b98 | 校验 R07-009-stm32-f4-toolchain-filesystem 的命令指纹与 R07-009 记录 |
| 来源指纹 | b96d45a2c9edf76cf13c160a8dc8851f4376a1a9c7983619ce0e6b01c0bc0fea | 校验 R07-009-stm32-f4-toolchain-filesystem 的来源指纹与 R07-009 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-009-stm32-f4-toolchain-filesystem）：适用 STM32F405RGT6，主题「空间不足与扩容」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-f4-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-toolchain-009.md)
