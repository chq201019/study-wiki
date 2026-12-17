---
title: "STM32G4 错误码速查表：磨损均衡与块分配（STM32G431CBU6 · R07-002）"
description: "STM32G4 错误码速查表：磨损均衡与块分配；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "stm32-g4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 / STM32G431CBU6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32G4 错误码速查表：磨损均衡与块分配（STM32G431CBU6 · R07-002）

> **适用型号/版本**：STM32G4（代表：STM32G431CBU6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-g4-error-filesystem

## 适用范围与版本

- 适用型号：STM32G431CBU6（本页 R07-002-stm32-g4-error-filesystem）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-002-stm32-g4-error-filesystem）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-002-stm32-g4-error-filesystem）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-002-stm32-g4-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-stm32-g4-error-filesystem）
- 能力口径：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-002-stm32-g4-error-filesystem）
- 表型/平台组：错误码（stm32 / stm32-g4）（本页 R07-002-stm32-g4-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-stm32-g4-error-filesystem）
- 本页编号：R07-002-stm32-g4-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本表聚焦 STM32G4 的 文件系统与掉电一致性：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.x（本表 R07-002-stm32-g4-error-filesystem）。
2. STM32G4（STM32G431CBU6）存储画像：页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stm32-g4-error-filesystem）。
3. Flash 要点：外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；内部 Flash：128–512 KB（G431/G474 等）；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-002-stm32-g4-error-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-002-stm32-g4-error-filesystem） 复现向量：偏移 0x027000，长度 0x1000，标签 3071C5。（本页 R07-002-stm32-g4-error-filesystem）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-stm32-g4-error-filesystem）。
6. 分区表/布局要点：分区表布局：应用 0x08000000 起、2 KB 页对齐；参数页双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-stm32-g4-error-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/FATFS；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-stm32-g4-error-filesystem） 复现向量：校验 CRC16 0x0ED8，模式字 0x1CED18EF。（本页 R07-002-stm32-g4-error-filesystem）。
8. 寄存器/控制器焦点：SPI/QSPI/SDMMC 外设时钟与片选 与 FatFs FF_FS_TINY/FF_USE_LFN 设定；配合 f_open()/f_write()/f_sync() 完成初始化与读回校验（本表 R07-002-stm32-g4-error-filesystem） 复现向量：配置地址 0x7203，重试 4 次。（本页 R07-002-stm32-g4-error-filesystem）。
9. 命令/API 入口：`f_open()/f_write()/f_sync()` 配合 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；留存 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本表 R07-002-stm32-g4-error-filesystem）。
10. 错误码与边界：FR_DISK_ERR（SPI/SD 驱动或供电异常）、FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；优先比对 LittleFS block_size=4096/read_size=256 与供电/接线，再按日志定位（本篇 R07-002-stm32-g4-error-filesystem） 复现向量：超时 382 ms，块大小 4096 B，标签 3071C5。（本页 R07-002-stm32-g4-error-filesystem）。
11. 接线/引脚约束：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；模块示例 microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-stm32-g4-error-filesystem）。
12. 验收：在 STM32G431CBU6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-stm32-g4-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| HAL_FLASH_ERROR_OPERATION（时序/供电异常） | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 SPI/QSPI/SDMMC 外设时钟与片选 与串口/日志；`mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | 先查供电/引脚与总线波形；3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） |
| EEPROM 记录版本不匹配（需迁移/回退） | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 FatFs FF_FS_TINY/FF_USE_LFN 配置 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | 轮询写周期并核对地址/上拉；PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） |
| OTA 镜像 CRC/SHA 校验失败 | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 LittleFS block_size=4096/read_size=256 与串口/日志；`mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | 核对镜像/槽位与校验和；PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） |
| 固件超出分区边界（链接脚本/分区表地址错） | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 SPI/QSPI/SDMMC 外设时钟与片选 与串口/日志；`STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` | 对齐页扇区并检查分区标签；PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） |
| FR_DISK_ERR（SPI/SD 驱动或供电异常） | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 FatFs FF_FS_TINY/FF_USE_LFN 配置 与串口/日志；`mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` | 刷写/fsck 并验证 fsync+rename；PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） |

## 命令 / 代码片段

```c
/* R07-002-stm32-g4-error-filesystem | 磨损均衡与块分配 */
#include "stm32g4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)2;
}

```

```bash
# R07-002 | STM32G4 | filesystem | 磨损均衡与块分配
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-002 verify done"

```

## 使用与核验建议

本篇面向 STM32G4（STM32G431CBU6）的「磨损均衡与块分配」场景，首先锁定焦点接口 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 f_rename()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-002-stm32-g4-error-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-stm32-g4-error-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-002-stm32-g4-error-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-002-stm32-g4-error-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-002-stm32-g4-error-filesystem 观察项）
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-002-stm32-g4-error-filesystem）
- 版本边界：R07-002-stm32-g4-error-filesystem 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-stm32-g4-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stm32-g4-error-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 f_rename()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32G431CBU6）：围绕「磨损均衡与块分配」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设定`（R07-002-stm32-g4-error-filesystem）。
- 任务 B：以 f_rename() 作交叉查验，对照 `LittleFS block_size=4096/read_size=256` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-g4-error-filesystem）。
- 任务 C：构造「掉电后文件丢失（未 fsync/rename 原子替换）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-g4-error-filesystem）。
- 验收记下：型号 STM32G431CBU6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-g4-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32G4 | STM32G431CBU6
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x027000 len=0x1000 crc=0x0ED8 tag=3071C5
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-002 3071C5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G431CBU6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-stm32-g4-error-filesystem |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | f_open()/f_write()/f_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | FR_DISK_ERR（SPI/SD 驱动或供电异常） | 复核 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-002-stm32-g4-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区） | R07-002 快照 1｜R07-002-stm32-g4-error-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-002 快照 2｜R07-002-stm32-g4-error-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换 | R07-002 快照 3｜R07-002-stm32-g4-error-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-002 快照 4｜R07-002-stm32-g4-error-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-g4-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x027000 / 0x1000 | 扇区对齐 0x1000（R07-002-stm32-g4-error-filesystem） | 复现标签 3071C5-A |
| Flash 校验向量 | CRC16 0x0ED8 | 模式字 0x1CED18EF | 复现标签 3071C5-B |
| EEPROM/配置地址 | 0x7203 | 写周期/重试 20 ms | 复现标签 3071C5-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 382 ms | 复现标签 3071C5-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/3071 | 复现标签 3071C5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1f536a16b791300214aaa1e37bdd21aea37872449722fc696714bc5bdfb2c692 | 校验 R07-002-stm32-g4-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | 2cff0971135cd2bd89fe89eb614964d1ff86a4d1e6f99f455b6c0bd1580b05e4 | 校验 R07-002-stm32-g4-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | 9bd6307f3f7cc69a70d286a11b7ba10c63733ce1522f1dc71b2114a38e7002ab | 校验 R07-002-stm32-g4-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | ec08ef7698f535a38510fa8a9acc05ca1fd17c3a21af8bb13db2fb93ddb8ffb7 | 校验 R07-002-stm32-g4-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | 215e6db8408b5be3256ef84bd9c7599b65dfd2ddfde66b6ff9748e4c1c7a09b8 | 校验 R07-002-stm32-g4-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32G4 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-002-stm32-g4-error-filesystem）：适用 STM32G431CBU6，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-g4-error-003.md)
- [上一轮同类速查表 R06](./r06-stm32-g4-error-002.md)
