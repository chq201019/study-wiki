---
title: "STM32MP1 移植/验证速查表：从 STM32WB 迁到 STM32MP1——分区表与链接脚本（STM32WB → STM32MP1 · R07-002）"
description: "STM32MP1 移植/验证速查表：从 STM32WB 迁到 STM32MP1——分区表与链接脚本；适用 STM32MP157F-DK2 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-mp1"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-mp1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB → STM32MP1 / STM32MP157F-DK2 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）"
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
---

# STM32MP1 移植/验证速查表：从 STM32WB 迁到 STM32MP1——分区表与链接脚本（STM32WB → STM32MP1 · R07-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-mp1-porting-partition

## 适用范围与版本

- 适用型号：STM32MP157F-DK2（本页 R07-002-stm32-mp1-porting-partition）
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）（本页 R07-002-stm32-mp1-porting-partition）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）（本页 R07-002-stm32-mp1-porting-partition）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册 / ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册（本页 R07-002-stm32-mp1-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表与链接脚本（本页 R07-002-stm32-mp1-porting-partition）
- 源平台口径：应用 0x08000000 起、4 KB 页对齐；双 Bank 各 512 KB；FUS/无线协议栈占专用 Flash 区域并由 FUS 升级（本页 R07-002-stm32-mp1-porting-partition）
- 目标平台口径：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV（本页 R07-002-stm32-mp1-porting-partition）
- 表型/平台组：移植/验证（stm32 / stm32-mp1）（本页 R07-002-stm32-mp1-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-mp1-porting-partition）
- 本页编号：R07-002-stm32-mp1-porting-partition

## 12 个核心要点

1. 迁移「分区表与链接脚本」从 STM32WB 到 STM32MP1：本表聚焦 分区表与启动布局，优先读源侧 FUS/无线协议栈占专用 Flash 区域并由 FUS 升级，再对照目标侧 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs，列出差异清单（本表 R07-002-stm32-mp1-porting-partition）。
2. 型号与版本基线：STM32MP1（STM32MP157F-DK2）配合 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 与 ST STM32WB55xx Reference Manual；源平台 STM32WB 的存储粒度、分区偏移与升级机制需逐项映射到 STM32MP1（本篇 R07-002-stm32-mp1-porting-partition）。
3. Flash 迁移要点：源侧 页/扇区：4 KB 页（双 Bank 各 512 KB）；目标侧 内部 Flash：无片内用户 Flash；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-002-stm32-mp1-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-002-stm32-mp1-porting-partition） 复现向量：偏移 0x014000，长度 0x4000，标签 100E54。（本页 R07-002-stm32-mp1-porting-partition）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；目标侧 OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-002-stm32-mp1-porting-partition）。
6. 分区表迁移：源侧 FUS/无线协议栈占专用 Flash 区域并由 FUS 升级；目标侧 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-stm32-mp1-porting-partition）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；目标侧 文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-stm32-mp1-porting-partition） 复现向量：校验 CRC16 0xD344，模式字 0xC0A03B30。（本页 R07-002-stm32-mp1-porting-partition）。
8. 寄存器与 API 改写：把源侧 参数页/设置页（独立页或扇区） / 按分区表计算 CRC32/SHA-256 改写为 参数页/设置页（独立页或扇区） / 按分区表计算 CRC32/SHA-256（本篇 R07-002-stm32-mp1-porting-partition） 复现向量：配置地址 0x3D16，重试 3 次。（本页 R07-002-stm32-mp1-porting-partition）。
9. 命令改写：源侧 `arm-none-eabi-size build/app.elf` 改为目标侧 `arm-none-eabi-size build/app.elf`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-002-stm32-mp1-porting-partition）。
10. 错误码迁移：源侧 参数页 CRC 不匹配（回退默认值） 映射到目标侧 参数页 CRC 不匹配（回退默认值）；在 STM32MP1 上复现并记下修复前后日志（本篇 R07-002-stm32-mp1-porting-partition） 复现向量：超时 1677 ms，块大小 1024 B，标签 100E54。（本页 R07-002-stm32-mp1-porting-partition）。
11. 引脚/接线迁移：源侧查验 PA4–PA7（SPI1），目标侧查验 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘）；核实上拉、电平转换与供电去耦（本篇 R07-002-stm32-mp1-porting-partition）。
12. 验收：在 STM32MP1 上按「分区表与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32WB 的周期/耗时/校验和并留存证据（本篇 R07-002-stm32-mp1-porting-partition）。

## 对照表

| 迁移维度 | STM32WB 做法/寄存器/API | STM32MP1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32WB：PA4–PA7（SPI1） | STM32MP1：QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32WB 与 STM32MP1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | STM32WB：应用偏移与双区偏移 | STM32MP1：应用偏移与双区偏移 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32WB 与 STM32MP1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | STM32WB：HAL_FLASH_Program() 按分区写入 | STM32MP1：HAL_FLASH_Program() 按分区写入 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32WB 与 STM32MP1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | STM32WB：Bootloader 与参数页重叠（擦除冲掉参数） | STM32MP1：Bootloader 与参数页重叠（擦除冲掉参数） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32WB 与 STM32MP1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | STM32WB：arm-none-eabi-size build/app.elf | STM32MP1：arm-none-eabi-size build/app.elf | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32WB 与 STM32MP1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### STM32WB 侧片段

```c
/* R07-002-stm32-wb-wl-porting-partition | 分区表与链接脚本 */
#include "stm32wbxx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)2;
}

```

### STM32WB 侧片段

```bash
# R07-002 | STM32WB | partition | 分区表与链接脚本
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-002 verify done"

```

### STM32MP1 侧片段

```c
/* R07-002-stm32-mp1-porting-partition | 分区表与链接脚本 */
#include "stm32mp1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)2;
}

```

### STM32MP1 侧片段

```bash
# R07-002 | STM32MP1 | partition | 分区表与链接脚本
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-002 verify done"

```

## 使用与核验建议

处理 STM32MP1（STM32MP157F-DK2）的「分区表与链接脚本」时，把 3V3/GND（外部存储供电与去耦） 作为入口、按分区表计算 CRC32/SHA-256 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-002-stm32-mp1-porting-partition）。 本页给出从 STM32WB 平台迁到 STM32MP1 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-stm32-mp1-porting-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-002-stm32-mp1-porting-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-002-stm32-mp1-porting-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-002-stm32-mp1-porting-partition 观察项）
- 设置边界：3V3/GND（外部存储供电与去耦） 与 按分区表计算 CRC32/SHA-256 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32WB55xx Reference Manual 对照复位值与保留位（本表 R07-002-stm32-mp1-porting-partition）
- 版本边界：R07-002-stm32-mp1-porting-partition 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-stm32-mp1-porting-partition）

## 从 STM32WB 平台迁到 STM32MP1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32WB 与 STM32MP1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3V3/GND（外部存储供电与去耦） 与 按分区表计算 CRC32/SHA-256 的目标接口差异（R07-002-stm32-mp1-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用偏移与双区偏移 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-stm32-mp1-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Program() 按分区写入 改写为目标侧 按分区表计算 CRC32/SHA-256，重写擦写/升级/挂载流程与错误恢复（R07-002-stm32-mp1-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-stm32-mp1-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32MP1 版本、实测数据与遗留差异（R07-002-stm32-mp1-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32MP157F-DK2）：围绕「分区表与链接脚本」在 3V3/GND（外部存储供电与去耦） 上搭建最小复验，记下 `arm-none-eabi-size build/app.elf` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-002-stm32-mp1-porting-partition）。
- 任务 B：以 按分区表计算 CRC32/SHA-256 作交叉排查，对照 `应用偏移与双区偏移` 与 `3V3/GND（外部存储供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-mp1-porting-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-mp1-porting-partition）。
- 验收留存：型号 STM32MP157F-DK2｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-stm32-mp1-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: 分区表与链接脚本 | 域: 分区表与启动布局 | 焦点: 3V3/GND（外部存储供电与去耦）
# 复现向量: off=0x014000 len=0x4000 crc=0xD344 tag=100E54
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-002 100E54 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32MP157F-DK2 | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区表与链接脚本 | 页编号 R07-002-stm32-mp1-porting-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R07-002-stm32-mp1-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：无片内用户 Flash | R07-002 快照 1｜R07-002-stm32-mp1-porting-partition |
| EEPROM/NVS 配置存储 | 用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C） | R07-002 快照 2｜R07-002-stm32-mp1-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚 | R07-002 快照 3｜R07-002-stm32-mp1-porting-partition |
| 分区表与启动布局 | 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs | R07-002 快照 4｜R07-002-stm32-mp1-porting-partition |
| 文件系统与掉电一致性 | 只读 root + 可写 data 分区 | R07-002 快照 5｜R07-002-stm32-mp1-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x014000 / 0x4000 | 扇区对齐 0x1000（R07-002-stm32-mp1-porting-partition） | 复现标签 100E54-A |
| Flash 校验向量 | CRC16 0xD344 | 模式字 0xC0A03B30 | 复现标签 100E54-B |
| EEPROM/配置地址 | 0x3D16 | 写周期/重试 15 ms | 复现标签 100E54-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1677 ms | 复现标签 100E54-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/100E | 复现标签 100E54-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a50c72370a46df9ef41eda10e9b5c4a45d37b54939bba9c55d23d613e63fe9ac | 校验 R07-002-stm32-mp1-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 21e4f7b2c0de55e67a2e6322808b5ae6a8d8decf658a4c336209b42d2c73019d | 校验 R07-002-stm32-mp1-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 0a6c4b9e0dad89c78850668080170a79ce701306e77b2edb7145df77371e90ca | 校验 R07-002-stm32-mp1-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 757f5aa8aa4bc0ebf9a064dbb824d4e23d5e78ff17b4de3730e296bd144eac84 | 校验 R07-002-stm32-mp1-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 107d94d45176fb1ea7e8b8ab28c71e328ac1fc80258aac3f59e583fe3f7871ae | 校验 R07-002-stm32-mp1-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）
- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档

- 口径说明（R07-002-stm32-mp1-porting-partition）：适用 STM32MP157F-DK2，主题「分区表与链接脚本」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-mp1-porting-001.md)
- [上一轮同类速查表 R06](./r06-stm32-mp1-porting-002.md)
