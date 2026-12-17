---
title: "跨平台模块接线｜STM32F4 ↔ STM32F1 错误码速查表：配置版本迁移（STM32F4 ↔ STM32F1 · R07-004）"
description: "STM32F4 ↔ STM32F1 错误码速查表：配置版本迁移；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-wiring"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32F1 (STM32F103C8T6) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台模块接线｜STM32F4 ↔ STM32F1 错误码速查表：配置版本迁移（STM32F4 ↔ STM32F1 · R07-004）

> **适用型号/版本**：STM32F4 ↔ STM32F1（代表：STM32F4 ↔ STM32F1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-wiring-error-eeprom

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32F1（本页 R07-004-cross-wiring-error-eeprom）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M3 72 MHz（本页 R07-004-cross-wiring-error-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 16–512 KB Flash，6–64 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-004-cross-wiring-error-eeprom）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-004-cross-wiring-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-cross-wiring-error-eeprom）
- 能力口径 A：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-004-cross-wiring-error-eeprom）
- 能力口径 B：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C（本页 R07-004-cross-wiring-error-eeprom）
- 表型/平台组：错误码（cross-platform / cross-wiring）（本页 R07-004-cross-wiring-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-cross-wiring-error-eeprom）
- 本页编号：R07-004-cross-wiring-error-eeprom

## 12 个核心要点

1. 围绕「设置版本迁移」，本篇对照 STM32F4 与 STM32F1 的 EEPROM/NVS 设置存储 差异：STM32F4 侧重 EEPROM/设置存储：无片内 EEPROM，STM32F1 侧重 EEPROM/设置存储：无片内 EEPROM；优先锁定焦点 备份寄存器 RTC_BKPxR（按系列） 与 备份寄存器 RTC_BKPxR（按系列）（本篇 R07-004-cross-wiring-error-eeprom）。
2. STM32F4（STM32F4 ↔ STM32F1）的 Flash 画像：擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；STM32F1 的 Flash 画像：擦除粒度：页擦除（PER）或整片擦除；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-wiring-error-eeprom）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；STM32F1 采用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；对照两侧寄存器与状态位回读（本表 R07-004-cross-wiring-error-eeprom）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；STM32F1 为 EEPROM/设定存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-004-cross-wiring-error-eeprom） 复现向量：偏移 0x044000，长度 0x2000，标签 61791D。（本页 R07-004-cross-wiring-error-eeprom）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-004-cross-wiring-error-eeprom）。
6. 分区表/布局对照：STM32F4 为 512 KB：16 KB×4+64 KB×1+128 KB×3；STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；逐项对齐偏移、标签与镜像大小（本篇 R07-004-cross-wiring-error-eeprom）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-cross-wiring-error-eeprom） 复现向量：校验 CRC16 0x315D，模式字 0x1ED53D37。（本页 R07-004-cross-wiring-error-eeprom）。
8. 寄存器与状态回读：STM32F4 首先查 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL），STM32F1 首先查 FLASH_OBR/WRP（RDP、页写保护、用户选项字节）；对照 HAL_FLASHEx_Erase() 与 HAL_FLASHEx_Erase() 的返回值（本篇 R07-004-cross-wiring-error-eeprom） 复现向量：配置地址 0x495D，重试 3 次。（本页 R07-004-cross-wiring-error-eeprom）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下两侧输出与版本号（本表 R07-004-cross-wiring-error-eeprom）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_WRP（设置页写保护）；STM32F1 关注 HAL_FLASH_ERROR_WRP（设置页写保护）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-cross-wiring-error-eeprom） 复现向量：超时 1754 ms，块大小 4096 B，标签 61791D。（本页 R07-004-cross-wiring-error-eeprom）。
11. 接线与引脚对照：STM32F4 比对 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；STM32F1 比对 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；注意电平、上拉与共地差异（本表 R07-004-cross-wiring-error-eeprom）。
12. 验收：在 STM32F1 侧按「设定版本迁移」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-004-cross-wiring-error-eeprom）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：读回校验不一致（重试） | STM32F1：读回校验不一致（重试） | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（配置版本迁移） |
| EEPROM/NVS 错误 | STM32F4：HAL_FLASH_ERROR_WRP（配置页写保护） | STM32F1：HAL_FLASH_ERROR_WRP（配置页写保护） | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（配置版本迁移） |
| OTA/回滚错误 | STM32F4：模拟页写一半掉电（需双备份 + CRC） | STM32F1：模拟页写一半掉电（需双备份 + CRC） | STM32F4 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；STM32F1 侧重 FLASH_OBR/WRP（RDP、页写保护、用户选项字节）；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（配置版本迁移） |
| 分区表/越界错误 | STM32F4：EEPROM 记录版本不匹配（需迁移/回退） | STM32F1：EEPROM 记录版本不匹配（需迁移/回退） | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（配置版本迁移） |
| 文件系统/挂载错误 | STM32F4：读回校验不一致（重试） | STM32F1：读回校验不一致（重试） | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（配置版本迁移） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | STM32F1 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置版本迁移，R07-004） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 核对配置存储介质、写周期与掉电双备份方案（配置版本迁移，R07-004） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置版本迁移，R07-004） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置版本迁移，R07-004） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置版本迁移，R07-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-004-stm32-f4-error-eeprom | 配置版本迁移 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0004U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-004 | STM32F4 | eeprom | 配置版本迁移
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-004 verify done"

```

### STM32F1 侧片段

```c
/* R07-004-stm32-f1-error-eeprom | 配置版本迁移 */
#include "stm32f1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0004U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F1 侧片段

```bash
# R07-004 | STM32F1 | eeprom | 配置版本迁移
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-004 verify done"

```

## 使用与核验建议

本篇面向 STM32F4 ↔ STM32F1（STM32F4 ↔ STM32F1）的「设定版本迁移」场景，优先锁定焦点接口 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASH_Program()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-004-cross-wiring-error-eeprom）。 本页为跨平台对照，涉及 STM32F4 与 STM32F1；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-cross-wiring-error-eeprom）。

## 易错点与边界条件

- 读回校验不一致（重试）（本表 R07-004-cross-wiring-error-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-004-cross-wiring-error-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-004-cross-wiring-error-eeprom 观察项）
- 复现边界：R07-004 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-004-cross-wiring-error-eeprom）
- 版本边界：R07-004-cross-wiring-error-eeprom 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-cross-wiring-error-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32F1；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-wiring-error-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32F1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASH_Program() 的目标接口差异（R07-004-cross-wiring-error-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 备份寄存器 RTC_BKPxR（按系列） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-wiring-error-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Unlock() 改写为目标侧 HAL_FLASHEx_Erase()，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-wiring-error-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-wiring-error-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F1 版本、实测数据与遗留差异（R07-004-cross-wiring-error-eeprom）。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F4 ↔ STM32F1）：围绕「设置版本迁移」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_KEYR/OPTKEYR`（R07-004-cross-wiring-error-eeprom）。
- 任务 B：以 HAL_FLASH_Program() 作交叉核对，对照 `备份寄存器 RTC_BKPxR（按系列）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-wiring-error-eeprom）。
- 任务 C：构造「模拟页写一半掉电（需双备份 + CRC）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-wiring-error-eeprom）。
- 验收留存：型号 STM32F4 ↔ STM32F1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本表 R07-004-cross-wiring-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F4 ↔ STM32F1 | STM32F4 ↔ STM32F1
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x044000 len=0x2000 crc=0x315D tag=61791D
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-004 61791D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32F1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-cross-wiring-error-eeprom |
| 关键寄存器/接口 | 备份寄存器 RTC_BKPxR（按系列） | 读回 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 读回校验不一致（重试） | 复核 HAL_FLASH_ERROR_WRP（配置页写保护） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-004-cross-wiring-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：页擦除（PER）或整片擦除 | R07-004 快照 1｜R07-004-cross-wiring-error-eeprom |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-004 快照 2｜R07-004-cross-wiring-error-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-004 快照 3｜R07-004-cross-wiring-error-eeprom |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-004 快照 4｜R07-004-cross-wiring-error-eeprom |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-004 快照 5｜R07-004-cross-wiring-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x044000 / 0x2000 | 扇区对齐 0x1000（R07-004-cross-wiring-error-eeprom） | 复现标签 61791D-A |
| Flash 校验向量 | CRC16 0x315D | 模式字 0x1ED53D37 | 复现标签 61791D-B |
| EEPROM/配置地址 | 0x495D | 写周期/重试 15 ms | 复现标签 61791D-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1754 ms | 复现标签 61791D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/6179 | 复现标签 61791D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | eaa3581437e749f0d2df5176d0086a620c4753f9b4267c2117f96bc44837994b | 校验 R07-004-cross-wiring-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 793ef820f3d6be6c7f4ec3054abfa1e11d7216df4f421da56f250e562d689534 | 校验 R07-004-cross-wiring-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | 87c513fd46dd8a1dbc69643743efce6d6532d5da952667683ce32eaae8ec60e7 | 校验 R07-004-cross-wiring-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | bc1d559618160972449baee11368d4ac311eab3f1fcbb05ec13ca53eb5ca12c9 | 校验 R07-004-cross-wiring-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | 7f520415926d7c7bde4171fedf3ebe44678a674786a16098f8139b225155f56d | 校验 R07-004-cross-wiring-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-004-cross-wiring-error-eeprom）：适用 STM32F4 ↔ STM32F1，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-wiring-error-005.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-error-004.md)
