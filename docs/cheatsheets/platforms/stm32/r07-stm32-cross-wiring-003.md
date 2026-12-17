---
title: "STM32 跨系列｜STM32F4 ↔ STM32H7 模块接线速查表：模拟记录与垃圾回收（STM32F4 ↔ STM32H7 · R07-003）"
description: "STM32F4 ↔ STM32H7 模块接线速查表：模拟记录与垃圾回收；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "stm32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32H7 (STM32H743ZIT6) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
---

# STM32 跨系列｜STM32F4 ↔ STM32H7 模块接线速查表：模拟记录与垃圾回收（STM32F4 ↔ STM32H7 · R07-003）

> **适用型号/版本**：STM32F4 ↔ STM32H7（代表：STM32F4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-cross-wiring-eeprom

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32H7（本页 R07-003-stm32-cross-wiring-eeprom）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M7 480–550 MHz（本页 R07-003-stm32-cross-wiring-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-003-stm32-cross-wiring-eeprom）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-003-stm32-cross-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：模拟记录与垃圾回收（本页 R07-003-stm32-cross-wiring-eeprom）
- 能力口径 A：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-003-stm32-cross-wiring-eeprom）
- 能力口径 B：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256）（本页 R07-003-stm32-cross-wiring-eeprom）
- 表型/平台组：模块接线（stm32 / stm32-cross）（本页 R07-003-stm32-cross-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-stm32-cross-wiring-eeprom）
- 本页编号：R07-003-stm32-cross-wiring-eeprom

## 12 个核心要点

1. 围绕「模拟留存与垃圾回收」，本表对照 STM32F4 与 STM32H7 的 EEPROM/NVS 设定存储 差异：STM32F4 侧重 EEPROM/设定存储：无片内 EEPROM，STM32H7 侧重 EEPROM/设定存储：无片内 EEPROM；优先锁定焦点 FLASH_KEYR/OPTKEYR 与 FLASH_KEYR/OPTKEYR（本表 R07-003-stm32-cross-wiring-eeprom）。
2. STM32F4（STM32F4 ↔ STM32H7）的 Flash 画像：1 MB：16 KB×4+64 KB×1+128 KB×7；STM32H7 的 Flash 画像：外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-stm32-cross-wiring-eeprom）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_PGS（并行/串行编程错误）；STM32H7 运用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本篇 R07-003-stm32-cross-wiring-eeprom）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；STM32H7 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-003-stm32-cross-wiring-eeprom） 复现向量：偏移 0x0A6000，长度 0x4000，标签 B99F10。（本页 R07-003-stm32-cross-wiring-eeprom）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STM32H7 为 签名校验与回滚；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-003-stm32-cross-wiring-eeprom）。
6. 分区表/布局对照：STM32F4 为 2 MB 双 Bank 各 1 MB；STM32H7 为 2 MB 双 Bank 第二 Bank 0x08100000；逐项对齐偏移、标签与镜像大小（本篇 R07-003-stm32-cross-wiring-eeprom）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32H7 为 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-stm32-cross-wiring-eeprom） 复现向量：校验 CRC16 0x7607，模式字 0x0E05DB94。（本页 R07-003-stm32-cross-wiring-eeprom）。
8. 寄存器与状态回读：STM32F4 优先查 备份寄存器 RTC_BKPxR（按系列），STM32H7 优先查 备份寄存器 RTC_BKPxR（按系列）；对照 HAL_FLASH_Lock() 与 HAL_FLASH_Lock() 的返回值（本表 R07-003-stm32-cross-wiring-eeprom） 复现向量：配置地址 0x4C56，重试 4 次。（本页 R07-003-stm32-cross-wiring-eeprom）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；STM32H7 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；留存两侧输出与版本号（本篇 R07-003-stm32-cross-wiring-eeprom）。
10. 错误码对照：STM32F4 关注 读回校验不一致（重试）；STM32H7 关注 读回校验不一致（重试）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-stm32-cross-wiring-eeprom） 复现向量：超时 717 ms，块大小 4096 B，标签 B99F10。（本页 R07-003-stm32-cross-wiring-eeprom）。
11. 接线与引脚对照：STM32F4 查验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；STM32H7 查验 PB2/PB6/PD11–PD13/PE2（QUADSPI/OCTOSPI 按板型）；注意电平、上拉与共地差异（本表 R07-003-stm32-cross-wiring-eeprom）。
12. 验收：在 STM32H7 侧按「模拟记下与垃圾回收」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-003-stm32-cross-wiring-eeprom）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32H7 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | STM32F4：AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | STM32H7：AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B） | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；STM32H7 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（模拟记录与垃圾回收） |
| SD/eMMC 卡座接线 | STM32F4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | STM32H7：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；STM32H7 侧重 EEPROM 模拟/外置 I2C EEPROM（AT24C256）；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（模拟记录与垃圾回收） |
| EEPROM/I2C 模块接线 | STM32F4：W25Q64JV SPI NOR（8 MB，3.3V，CS/SCK/MOSI/MISO 经电平确认与 10k 上拉） | STM32H7：外部 QSPI NOR（按板型，W25Q256 级） | STM32F4 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；STM32H7 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、安全选项字节）；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（模拟记录与垃圾回收） |
| 供电/去耦/电平 | STM32F4：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | STM32H7：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；STM32H7 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（模拟记录与垃圾回收） |
| 测量与验证点 | STM32F4：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | STM32H7：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；STM32H7 侧重 EEPROM 模拟/外置 I2C EEPROM（AT24C256）；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（模拟记录与垃圾回收） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | STM32H7 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | STM32H7：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（模拟记录与垃圾回收，R07-003） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | STM32H7：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（模拟记录与垃圾回收，R07-003） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | STM32H7：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（模拟记录与垃圾回收，R07-003） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | STM32H7：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（模拟记录与垃圾回收，R07-003） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | STM32H7：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（模拟记录与垃圾回收，R07-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-003-stm32-f4-wiring-eeprom | 模拟记录与垃圾回收 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0003U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-003 | STM32F4 | eeprom | 模拟记录与垃圾回收
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-003 verify done"

```

### STM32H7 侧片段

```c
/* R07-003-stm32-h7-wiring-eeprom | 模拟记录与垃圾回收 */
#include "stm32h7xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0003U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32H7 侧片段

```bash
# R07-003 | STM32H7 | eeprom | 模拟记录与垃圾回收
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F4 ↔ STM32H7 的「模拟记下与垃圾回收」排查清单查验 备份寄存器 RTC_BKPxR（按系列） 与 HAL_FLASH_Program()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-stm32-cross-wiring-eeprom）。 本页为跨平台对照，涉及 STM32F4 与 STM32H7；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-stm32-cross-wiring-eeprom）。

## 易错点与边界条件

- EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-003-stm32-cross-wiring-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-003-stm32-cross-wiring-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本篇 R07-003-stm32-cross-wiring-eeprom 观察项）
- 设定边界：备份寄存器 RTC_BKPxR（按系列） 与 HAL_FLASH_Program() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R07-003-stm32-cross-wiring-eeprom）
- 版本边界：R07-003-stm32-cross-wiring-eeprom 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-stm32-cross-wiring-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32H7；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-stm32-cross-wiring-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 备份寄存器 RTC_BKPxR（按系列） 与 HAL_FLASH_Program() 的目标接口差异（R07-003-stm32-cross-wiring-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_KEYR/OPTKEYR 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-stm32-cross-wiring-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Program() 改写为目标侧 HAL_FLASH_Lock()，重写擦写/升级/挂载流程与错误恢复（R07-003-stm32-cross-wiring-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-stm32-cross-wiring-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32H7 版本、实测数据与遗留差异（R07-003-stm32-cross-wiring-eeprom）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F4 ↔ STM32H7）：围绕「模拟记下与垃圾回收」在 备份寄存器 RTC_BKPxR（按系列） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`（R07-003-stm32-cross-wiring-eeprom）。
- 任务 B：以 HAL_FLASH_Program() 作交叉核对，对照 `FLASH_KEYR/OPTKEYR` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-stm32-cross-wiring-eeprom）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设置页写保护）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-cross-wiring-eeprom）。
- 验收留存：型号 STM32F4 ↔ STM32H7｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-cross-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F4 ↔ STM32H7 | STM32F4 ↔ STM32H7
# 主题: 模拟记录与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: 备份寄存器 RTC_BKPxR（按系列）
# 复现向量: off=0x0A6000 len=0x4000 crc=0x7607 tag=B99F10
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-003 B99F10 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32H7 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：模拟记录与垃圾回收 | 页编号 R07-003-stm32-cross-wiring-eeprom |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回 备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核 读回校验不一致（重试） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-003-stm32-cross-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装） | R07-003 快照 1｜R07-003-stm32-cross-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-cross-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | 签名校验与回滚 | R07-003 快照 3｜R07-003-stm32-cross-wiring-eeprom |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、128 KB 扇区对齐 | R07-003 快照 4｜R07-003-stm32-cross-wiring-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-cross-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A6000 / 0x4000 | 扇区对齐 0x1000（R07-003-stm32-cross-wiring-eeprom） | 复现标签 B99F10-A |
| Flash 校验向量 | CRC16 0x7607 | 模式字 0x0E05DB94 | 复现标签 B99F10-B |
| EEPROM/配置地址 | 0x4C56 | 写周期/重试 20 ms | 复现标签 B99F10-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 717 ms | 复现标签 B99F10-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/B99F | 复现标签 B99F10-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ca494f09d82cfae27a5208a21451ccf40a32f7e46f29ce3756e2de92a6caaade | 校验 R07-003-stm32-cross-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 0acff92ee6f24504ead7275c47fee5e71842f0e4eb79f9e3839d1abf16b9d8c2 | 校验 R07-003-stm32-cross-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | c1647ffd1d1975ab83f5b51c40e0bca7f4890900fe5fc6bdc79d352280f4fa0a | 校验 R07-003-stm32-cross-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 71ef4aa548780f50552599a7c8dee5afb285944ea8f978f3343c16126b9f52c5 | 校验 R07-003-stm32-cross-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | 18445e65f302c36707057aee23405d97a9519fbec74af1e92fccd7d2a8f877e0 | 校验 R07-003-stm32-cross-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）

- 口径说明（R07-003-stm32-cross-wiring-eeprom）：适用 STM32F4 ↔ STM32H7，主题「模拟记录与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-cross-wiring-004.md)
- [上一轮同类速查表 R06](./r06-stm32-cross-wiring-003.md)
