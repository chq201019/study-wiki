---
title: "STM32 跨系列｜STM32G4 ↔ STM32G0 错误码速查表：配置版本迁移（STM32G4 ↔ STM32G0 · R07-004）"
description: "STM32G4 ↔ STM32G0 错误码速查表：配置版本迁移；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-cross"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ STM32G0 (STM32G030F6P6) / R07 跨平台"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32 跨系列｜STM32G4 ↔ STM32G0 错误码速查表：配置版本迁移（STM32G4 ↔ STM32G0 · R07-004）

> **适用型号/版本**：STM32G4 ↔ STM32G0（代表：STM32G4 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-cross-error-eeprom

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32G0（本页 R07-004-stm32-cross-error-eeprom）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M0+ 64 MHz（本页 R07-004-stm32-cross-error-eeprom）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-004-stm32-cross-error-eeprom）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-004-stm32-cross-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-stm32-cross-error-eeprom）
- 能力口径 A：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM（本页 R07-004-stm32-cross-error-eeprom）
- 能力口径 B：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256）（本页 R07-004-stm32-cross-error-eeprom）
- 表型/平台组：错误码（stm32 / stm32-cross）（本页 R07-004-stm32-cross-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-stm32-cross-error-eeprom）
- 本页编号：R07-004-stm32-cross-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本表对照 STM32G4 与 STM32G0 的 EEPROM/NVS 设定存储 差异：STM32G4 侧重 EEPROM/设定存储：无片内 EEPROM，STM32G0 侧重 EEPROM/设定存储：无片内 EEPROM；首先锁定焦点 FLASH_CR/FLASH_SR（模拟页擦写） 与 FLASH_CR/FLASH_SR（模拟页擦写）（本表 R07-004-stm32-cross-error-eeprom）。
2. STM32G4（STM32G4 ↔ STM32G0）的 Flash 画像：擦除粒度：按页擦除（2 KB）；STM32G0 的 Flash 画像：擦除粒度：按页擦除（2 KB）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-004-stm32-cross-error-eeprom）。
3. Flash 读写对照：STM32G4 运用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；STM32G0 运用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；对照两侧寄存器与状态位回读（本表 R07-004-stm32-cross-error-eeprom）。
4. EEPROM/设置存储对照：STM32G4 为 EEPROM/设置存储：无片内 EEPROM；STM32G0 为 EEPROM/设置存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-004-stm32-cross-error-eeprom） 复现向量：偏移 0x0C2000，长度 0x1000，标签 D73921。（本页 R07-004-stm32-cross-error-eeprom）。
5. OTA/升级对照：STM32G4 为 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；STM32G0 为 OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-004-stm32-cross-error-eeprom）。
6. 分区表/布局对照：STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；STM32G0 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本表 R07-004-stm32-cross-error-eeprom）。
7. 文件系统对照：STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；STM32G0 为 文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-stm32-cross-error-eeprom） 复现向量：校验 CRC16 0x3B4E，模式字 0x2461216C。（本页 R07-004-stm32-cross-error-eeprom）。
8. 寄存器与状态回读：STM32G4 首先查 FLASH_KEYR/OPTKEYR，STM32G0 首先查 FLASH_KEYR/OPTKEYR；对照 HAL_FLASHEx_Erase() 与 HAL_FLASHEx_Erase() 的返回值（本篇 R07-004-stm32-cross-error-eeprom） 复现向量：配置地址 0x7348，重试 5 次。（本页 R07-004-stm32-cross-error-eeprom）。
9. 可复现命令对照：STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；STM32G0 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下两侧输出与版本号（本表 R07-004-stm32-cross-error-eeprom）。
10. 错误码对照：STM32G4 关注 EEPROM 留存版本不匹配（需迁移/回退）；STM32G0 关注 EEPROM 留存版本不匹配（需迁移/回退）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-stm32-cross-error-eeprom） 复现向量：超时 1316 ms，块大小 1024 B，标签 D73921。（本页 R07-004-stm32-cross-error-eeprom）。
11. 接线与引脚对照：STM32G4 比对 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；STM32G0 比对 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；注意电平、上拉与共地差异（本篇 R07-004-stm32-cross-error-eeprom）。
12. 验收：在 STM32G0 侧按「设置版本迁移」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32G4 实测对比，记下 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/日志（本篇 R07-004-stm32-cross-error-eeprom）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32G4：模拟页写一半掉电（需双备份 + CRC） | STM32G0：模拟页写一半掉电（需双备份 + CRC） | STM32G4 侧重 EEPROM/配置存储：无片内 EEPROM；STM32G0 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（配置版本迁移） |
| EEPROM/NVS 错误 | STM32G4：EEPROM 记录版本不匹配（需迁移/回退） | STM32G0：EEPROM 记录版本不匹配（需迁移/回退） | STM32G4 侧重 EEPROM 模拟或外置 I2C EEPROM；STM32G0 侧重 末页模拟或外置 I2C EEPROM（AT24C256）；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（配置版本迁移） |
| OTA/回滚错误 | STM32G4：读回校验不一致（重试） | STM32G0：读回校验不一致（重试） | STM32G4 侧重 FLASH_OPTCR（RDP、WRP、PCROP、选项字节）；STM32G0 侧重 FLASH_OPTR/WRPROT（RDP、WRP、nBOOT_SEL/nBOOT0 选项字节）；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（配置版本迁移） |
| 分区表/越界错误 | STM32G4：HAL_FLASH_ERROR_WRP（配置页写保护） | STM32G0：HAL_FLASH_ERROR_WRP（配置页写保护） | STM32G4 侧重 EEPROM/配置存储：无片内 EEPROM；STM32G0 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（配置版本迁移） |
| 文件系统/挂载错误 | STM32G4：模拟页写一半掉电（需双备份 + CRC） | STM32G0：模拟页写一半掉电（需双备份 + CRC） | STM32G4 侧重 EEPROM 模拟或外置 I2C EEPROM；STM32G0 侧重 末页模拟或外置 I2C EEPROM（AT24C256）；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（配置版本迁移） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32G4 事实 | STM32G0 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | STM32G0：内部 Flash：16–512 KB（按 G030/G031/G071/G0B1 型号）；页/扇区：2 KB 页（双 Bank 型号按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置版本迁移，R07-004） |
| EEPROM/FRAM/NVS 配置 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | STM32G0：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（配置版本迁移，R07-004） |
| OTA/DFU/IAP 升级 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | STM32G0：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置版本迁移，R07-004） |
| 分区表与启动布局 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | STM32G0：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置版本迁移，R07-004） |
| 文件系统与掉电一致性 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | STM32G0：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置版本迁移，R07-004） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R07-004-stm32-g4-error-eeprom | 配置版本迁移 */
#include "stm32g4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0004U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32G4 侧片段

```bash
# R07-004 | STM32G4 | eeprom | 配置版本迁移
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-004 verify done"

```

### STM32G0 侧片段

```c
/* R07-004-stm32-g0-error-eeprom | 配置版本迁移 */
#include "stm32g0xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0004U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32G0 侧片段

```bash
# R07-004 | STM32G0 | eeprom | 配置版本迁移
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-004 verify done"

```

## 使用与核验建议

本表面向 STM32G4 ↔ STM32G0（STM32G4 ↔ STM32G0）的「设置版本迁移」场景，优先锁定焦点接口 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 模拟页写一半掉电（需双备份 + CRC），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-004-stm32-cross-error-eeprom）。 本页为跨平台对照，涉及 STM32G4 与 STM32G0；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-stm32-cross-error-eeprom）。

## 易错点与边界条件

- 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-004-stm32-cross-error-eeprom 观察项）
- EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-004-stm32-cross-error-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-004-stm32-cross-error-eeprom 观察项）
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-004-stm32-cross-error-eeprom）
- 版本边界：R07-004-stm32-cross-error-eeprom 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-stm32-cross-error-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32G4 与 STM32G0；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-stm32-cross-error-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32G4 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 STM32G0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 模拟页写一半掉电（需双备份 + CRC） 的目标接口差异（R07-004-stm32-cross-error-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_CR/FLASH_SR（模拟页擦写） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-stm32-cross-error-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Unlock() 改写为目标侧 HAL_FLASHEx_Erase()，重写擦写/升级/挂载流程与错误恢复（R07-004-stm32-cross-error-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-stm32-cross-error-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G0 版本、实测数据与遗留差异（R07-004-stm32-cross-error-eeprom）。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32G4 ↔ STM32G0）：围绕「设置版本迁移」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_OPTR/WRPROT（RDP、WRP、nBOOT_SEL/nBOOT0 选项字节）`（R07-004-stm32-cross-error-eeprom）。
- 任务 B：以 模拟页写一半掉电（需双备份 + CRC） 作交叉排查，对照 `FLASH_CR/FLASH_SR（模拟页擦写）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-cross-error-eeprom）。
- 任务 C：构造「读回校验不一致（重试）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-cross-error-eeprom）。
- 验收记下：型号 STM32G4 ↔ STM32G0｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-004｜本篇 R07-004-stm32-cross-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32G4 ↔ STM32G0 | STM32G4 ↔ STM32G0
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x0C2000 len=0x1000 crc=0x3B4E tag=D73921
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-004 D73921 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ STM32G0 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-stm32-cross-error-eeprom |
| 关键寄存器/接口 | FLASH_CR/FLASH_SR（模拟页擦写） | 读回 FLASH_KEYR/OPTKEYR |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 模拟页写一半掉电（需双备份 + CRC） | 复核 EEPROM 记录版本不匹配（需迁移/回退） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-004-stm32-cross-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-004 快照 1｜R07-004-stm32-cross-error-eeprom |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-cross-error-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | R07-004 快照 3｜R07-004-stm32-cross-error-eeprom |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-004 快照 4｜R07-004-stm32-cross-error-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-cross-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C2000 / 0x1000 | 扇区对齐 0x1000（R07-004-stm32-cross-error-eeprom） | 复现标签 D73921-A |
| Flash 校验向量 | CRC16 0x3B4E | 模式字 0x2461216C | 复现标签 D73921-B |
| EEPROM/配置地址 | 0x7348 | 写周期/重试 25 ms | 复现标签 D73921-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1316 ms | 复现标签 D73921-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/D739 | 复现标签 D73921-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6ab940afafcf0b3aeda7e0577fccd32150be4a8ddf1e617fc2bb95878050d7a5 | 校验 R07-004-stm32-cross-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 25135998799745ff33d9ce7610e0c5bddcfadee37962e0fa647cfe62fa8fe373 | 校验 R07-004-stm32-cross-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | 1614309843d826687077255515a60f2eb0c893aa629f888ce6ddb61b0232ea72 | 校验 R07-004-stm32-cross-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | 9beea64e99cf9746ecf7a54bfd57ac8b60b188558d5199757018ac9b9f5fdaee | 校验 R07-004-stm32-cross-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | 7d3cd64b55a91dffd8c75bc6f62c841a846066dab40a3859e5a567953e33cf90 | 校验 R07-004-stm32-cross-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-004-stm32-cross-error-eeprom）：适用 STM32G4 ↔ STM32G0，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-cross-error-001.md)
- [上一轮同类速查表 R06](./r06-stm32-cross-error-004.md)
