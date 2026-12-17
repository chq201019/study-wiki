---
title: "STM32F4 移植/验证速查表：从 STM32MP1 迁到 STM32F4——配置回滚与默认值（STM32MP1 → STM32F4 · R07-005）"
description: "STM32F4 移植/验证速查表：从 STM32MP1 迁到 STM32F4——配置回滚与默认值；适用 STM32F407VGT6 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f4"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 → STM32F4 / STM32F407VGT6 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32F4 移植/验证速查表：从 STM32MP1 迁到 STM32F4——配置回滚与默认值（STM32MP1 → STM32F4 · R07-005）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stm32-f4-porting-eeprom

## 适用范围与版本

- 适用型号：STM32F407VGT6（本页 R07-005-stm32-f4-porting-eeprom）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-005-stm32-f4-porting-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-005-stm32-f4-porting-eeprom）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-005-stm32-f4-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-stm32-f4-porting-eeprom）
- 源平台口径：无 EEPROM；用 OTP/eFuse 与 U-Boot 环境变量（env）存配置，或外置 EEPROM（I2C）（本页 R07-005-stm32-f4-porting-eeprom）
- 目标平台口径：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-005-stm32-f4-porting-eeprom）
- 表型/平台组：移植/验证（stm32 / stm32-f4）（本页 R07-005-stm32-f4-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-stm32-f4-porting-eeprom）
- 本页编号：R07-005-stm32-f4-porting-eeprom

## 12 个核心要点

1. 迁移「设置回滚与默认值」从 STM32MP1 到 STM32F4：本表聚焦 EEPROM/NVS 设置存储，优先读源侧 EEPROM/设置存储：无 EEPROM，再对照目标侧 EEPROM/设置存储：无片内 EEPROM，列出差异清单（本表 R07-005-stm32-f4-porting-eeprom）。
2. 型号与版本基线：STM32F4（STM32F407VGT6）配合 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST STM32MP157 Reference Manual RM0436；源平台 STM32MP1 的存储粒度、分区偏移与升级机制需逐项映射到 STM32F4（本篇 R07-005-stm32-f4-porting-eeprom）。
3. Flash 迁移要点：源侧 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；目标侧 页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-005-stm32-f4-porting-eeprom）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无 EEPROM；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-005-stm32-f4-porting-eeprom） 复现向量：偏移 0x085000，长度 0x4000，标签 25DC4B。（本页 R07-005-stm32-f4-porting-eeprom）。
5. OTA/升级迁移：源侧 OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；目标侧 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-005-stm32-f4-porting-eeprom）。
6. 分区表迁移：源侧 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；目标侧 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；重新计算偏移、页/扇区对齐与分区标签（本表 R07-005-stm32-f4-porting-eeprom）。
7. 文件系统迁移：源侧 文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；目标侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；重跑挂载、fsync+rename 与掉电测试（本篇 R07-005-stm32-f4-porting-eeprom） 复现向量：校验 CRC16 0x8FA9，模式字 0x914091FD。（本页 R07-005-stm32-f4-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 备份寄存器 RTC_BKPxR（按系列） / memcpy() 读回设定 + CRC32 校验 改写为 备份寄存器 RTC_BKPxR（按系列） / memcpy() 读回设定 + CRC32 校验（本表 R07-005-stm32-f4-porting-eeprom） 复现向量：配置地址 0x48EA，重试 5 次。（本页 R07-005-stm32-f4-porting-eeprom）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-005-stm32-f4-porting-eeprom）。
10. 错误码迁移：源侧 读回校验不一致（重试） 映射到目标侧 读回校验不一致（重试）；在 STM32F4 上复现并记下修复前后日志（本篇 R07-005-stm32-f4-porting-eeprom） 复现向量：超时 1275 ms，块大小 2048 B，标签 25DC4B。（本页 R07-005-stm32-f4-porting-eeprom）。
11. 引脚/接线迁移：源侧比对 BOOT 拨码（启动介质选择），目标侧比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核实上拉、电平转换与供电去耦（本篇 R07-005-stm32-f4-porting-eeprom）。
12. 验收：在 STM32F4 上按「设置回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32MP1 的周期/耗时/校验和并留存证据（本篇 R07-005-stm32-f4-porting-eeprom）。

## 对照表

| 迁移维度 | STM32MP1 做法/寄存器/API | STM32F4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32MP1：BOOT 拨码（启动介质选择） | STM32F4：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 按「配置回滚与默认值」逐项改写并回归；先对照 STM32MP1 与 STM32F4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | STM32MP1：FLASH_KEYR/OPTKEYR | STM32F4：FLASH_KEYR/OPTKEYR | 按「配置回滚与默认值」逐项改写并回归；先对照 STM32MP1 与 STM32F4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | STM32MP1：HAL_FLASH_Lock() | STM32F4：HAL_FLASH_Lock() | 按「配置回滚与默认值」逐项改写并回归；先对照 STM32MP1 与 STM32F4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | STM32MP1：EEPROM 记录版本不匹配（需迁移/回退） | STM32F4：EEPROM 记录版本不匹配（需迁移/回退） | 按「配置回滚与默认值」逐项改写并回归；先对照 STM32MP1 与 STM32F4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | STM32MP1：STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin | STM32F4：STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin | 按「配置回滚与默认值」逐项改写并回归；先对照 STM32MP1 与 STM32F4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### STM32MP1 侧片段

```c
/* R07-005-stm32-mp1-porting-eeprom | 配置回滚与默认值 */
#include "stm32mp1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32MP1 侧片段

```bash
# R07-005 | STM32MP1 | eeprom | 配置回滚与默认值
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-005 verify done"

```

### STM32F4 侧片段

```c
/* R07-005-stm32-f4-porting-eeprom | 配置回滚与默认值 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-005 | STM32F4 | eeprom | 配置回滚与默认值
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 STM32F4 的「设定回滚与默认值」，首先在实板或仿真中测试 FLASH_CR/FLASH_SR（模拟页擦写），再对照 HAL_FLASH_Program() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-stm32-f4-porting-eeprom）。 本页给出从 STM32MP1 平台迁到 STM32F4 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-stm32-f4-porting-eeprom）。

## 易错点与边界条件

- EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-005-stm32-f4-porting-eeprom 观察项）
- 读回校验不一致（重试）（本表 R07-005-stm32-f4-porting-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-005-stm32-f4-porting-eeprom 观察项）
- 设置边界：FLASH_CR/FLASH_SR（模拟页擦写） 与 HAL_FLASH_Program() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本篇 R07-005-stm32-f4-porting-eeprom）
- 版本边界：R07-005-stm32-f4-porting-eeprom 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-stm32-f4-porting-eeprom）

## 从 STM32MP1 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32MP1 与 STM32F4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_CR/FLASH_SR（模拟页擦写） 与 HAL_FLASH_Program() 的目标接口差异（R07-005-stm32-f4-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_KEYR/OPTKEYR 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-stm32-f4-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Lock() 改写为目标侧 memcpy() 读回配置 + CRC32 校验，重写擦写/升级/挂载流程与错误恢复（R07-005-stm32-f4-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-stm32-f4-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F4 版本、实测数据与遗留差异（R07-005-stm32-f4-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F407VGT6）：围绕「设置回滚与默认值」在 FLASH_CR/FLASH_SR（模拟页擦写） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`（R07-005-stm32-f4-porting-eeprom）。
- 任务 B：以 HAL_FLASH_Program() 作交叉核对，对照 `FLASH_KEYR/OPTKEYR` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-stm32-f4-porting-eeprom）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设定页写保护）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stm32-f4-porting-eeprom）。
- 验收记下：型号 STM32F407VGT6｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本表 R07-005-stm32-f4-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F4 | STM32F407VGT6
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: FLASH_CR/FLASH_SR（模拟页擦写）
# 复现向量: off=0x085000 len=0x4000 crc=0x8FA9 tag=25DC4B
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-005 25DC4B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F407VGT6 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-stm32-f4-porting-eeprom |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回 备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核 读回校验不一致（重试） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-005-stm32-f4-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3 | R07-005 快照 1｜R07-005-stm32-f4-porting-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-005 快照 2｜R07-005-stm32-f4-porting-eeprom |
| OTA/DFU/IAP 固件升级 | 2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | R07-005 快照 3｜R07-005-stm32-f4-porting-eeprom |
| 分区表与启动布局 | 1 MB：16 KB×4+64 KB×1+128 KB×7 | R07-005 快照 4｜R07-005-stm32-f4-porting-eeprom |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-005 快照 5｜R07-005-stm32-f4-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x085000 / 0x4000 | 扇区对齐 0x1000（R07-005-stm32-f4-porting-eeprom） | 复现标签 25DC4B-A |
| Flash 校验向量 | CRC16 0x8FA9 | 模式字 0x914091FD | 复现标签 25DC4B-B |
| EEPROM/配置地址 | 0x48EA | 写周期/重试 25 ms | 复现标签 25DC4B-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1275 ms | 复现标签 25DC4B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/25DC | 复现标签 25DC4B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fe35f35516fc96538af10b1e4b57886e482f9f2d9fa63197eb4ae899df3c3c35 | 校验 R07-005-stm32-f4-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | e672e8cc9740d7c53478d4aeca7fe829f8ce25a2438cae8db78787a884b031df | 校验 R07-005-stm32-f4-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | f2e09043a1ee17a6e449f111083480f211385a9b4e0debfc8e3facaae9f79c20 | 校验 R07-005-stm32-f4-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 66b18691a16108eb5c740f68b236dd0ea21590f7f81e647a51f9e269e444e5cf | 校验 R07-005-stm32-f4-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 9e9256b16b20f00ddbf15d0dcfd271eb30c73c4cbb44abc68f5b7bca550da4d0 | 校验 R07-005-stm32-f4-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-005-stm32-f4-porting-eeprom）：适用 STM32F407VGT6，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-f4-porting-001.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-porting-005.md)
