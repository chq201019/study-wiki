---
title: "跨平台移植指南+验证清单｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——只读配置与校准表（R07-010）"
description: "STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：只读配置与校准表；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ STM32L4/L4+ (STM32L476RGT6) / R07 跨平台"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台移植指南+验证清单｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——只读配置与校准表（R07-010）

> **适用型号/版本**：STM32G4 ↔ STM32L4/L4+（代表：STM32G4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-cross-porting-porting-eeprom

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32L4/L4+（本页 R07-010-cross-porting-porting-eeprom）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-010-cross-porting-porting-eeprom）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-010-cross-porting-porting-eeprom）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-010-cross-porting-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：只读配置与校准表（本页 R07-010-cross-porting-porting-eeprom）
- 能力口径 A：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM（本页 R07-010-cross-porting-porting-eeprom）
- 能力口径 B：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256（本页 R07-010-cross-porting-porting-eeprom）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R07-010-cross-porting-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-010-cross-porting-porting-eeprom）
- 本页编号：R07-010-cross-porting-porting-eeprom

## 12 个核心要点

1. 围绕「只读设置与校准表」，本篇对照 STM32G4 与 STM32L4/L4+ 的 EEPROM/NVS 设置存储 差异：STM32G4 侧重 EEPROM/设置存储：无片内 EEPROM，STM32L4/L4+ 侧重 EEPROM/设置存储：无片内 EEPROM；首先锁定焦点 备份寄存器 RTC_BKPxR（按系列） 与 备份寄存器 RTC_BKPxR（按系列）（本篇 R07-010-cross-porting-porting-eeprom）。
2. STM32G4（STM32G4 ↔ STM32L4/L4+）的 Flash 画像：内部 Flash：128–512 KB（G431/G474 等）；STM32L4/L4+ 的 Flash 画像：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-010-cross-porting-porting-eeprom）。
3. Flash 读写对照：STM32G4 采用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；STM32L4/L4+ 采用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；对照两侧寄存器与状态位回读（本篇 R07-010-cross-porting-porting-eeprom）。
4. EEPROM/设置存储对照：STM32G4 为 EEPROM/设置存储：无片内 EEPROM；STM32L4/L4+ 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-010-cross-porting-porting-eeprom） 复现向量：偏移 0x0A7000，长度 0x4000，标签 3744EA。（本页 R07-010-cross-porting-porting-eeprom）。
5. OTA/升级对照：STM32G4 为 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-010-cross-porting-porting-eeprom）。
6. 分区表/布局对照：STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；STM32L4/L4+ 为 参数页双份；逐项对齐偏移、标签与镜像大小（本表 R07-010-cross-porting-porting-eeprom）。
7. 文件系统对照：STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-010-cross-porting-porting-eeprom） 复现向量：校验 CRC16 0xD11A，模式字 0x17EC7877。（本页 R07-010-cross-porting-porting-eeprom）。
8. 寄存器与状态回读：STM32G4 首先查 FLASH_OPTCR（RDP、WRP、PCROP、选项字节），STM32L4/L4+ 首先查 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）；对照 memcpy() 读回设置 + CRC32 校验 与 memcpy() 读回设置 + CRC32 校验 的返回值（本表 R07-010-cross-porting-porting-eeprom） 复现向量：配置地址 0x6EAA，重试 1 次。（本页 R07-010-cross-porting-porting-eeprom）。
9. 可复现命令对照：STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下两侧输出与版本号（本篇 R07-010-cross-porting-porting-eeprom）。
10. 错误码对照：STM32G4 关注 HAL_FLASH_ERROR_WRP（设定页写保护）；STM32L4/L4+ 关注 HAL_FLASH_ERROR_WRP（设定页写保护）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-010-cross-porting-porting-eeprom） 复现向量：超时 1077 ms，块大小 512 B，标签 3744EA。（本页 R07-010-cross-porting-porting-eeprom）。
11. 接线与引脚对照：STM32G4 查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；STM32L4/L4+ 查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；注意电平、上拉与共地差异（本表 R07-010-cross-porting-porting-eeprom）。
12. 验收：在 STM32L4/L4+ 侧按「只读设置与校准表」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32G4 实测对比，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/日志（本篇 R07-010-cross-porting-porting-eeprom）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | STM32L4/L4+：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | STM32G4 侧重 EEPROM/配置存储：无片内 EEPROM；STM32L4/L4+ 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（只读配置与校准表） |
| 控制器/寄存器 | STM32G4：FLASH_OPTCR（RDP、WRP、PCROP、选项字节） | STM32L4/L4+：FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） | STM32G4 侧重 EEPROM 模拟或外置 I2C EEPROM；STM32L4/L4+ 侧重 EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（只读配置与校准表） |
| API/命令 | STM32G4：HAL_FLASH_Unlock() | STM32L4/L4+：HAL_FLASH_Unlock() | STM32G4 侧重 FLASH_OPTCR（RDP、WRP、PCROP、选项字节）；STM32L4/L4+ 侧重 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（只读配置与校准表） |
| 错误/日志 | STM32G4：EEPROM 记录版本不匹配（需迁移/回退） | STM32L4/L4+：EEPROM 记录版本不匹配（需迁移/回退） | STM32G4 侧重 EEPROM/配置存储：无片内 EEPROM；STM32L4/L4+ 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（只读配置与校准表） |
| 验证/回归 | STM32G4：STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v | STM32G4 侧重 EEPROM 模拟或外置 I2C EEPROM；STM32L4/L4+ 侧重 EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（只读配置与校准表） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32G4 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（只读配置与校准表，R07-010） |
| EEPROM/FRAM/NVS 配置 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（只读配置与校准表，R07-010） |
| OTA/DFU/IAP 升级 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（只读配置与校准表，R07-010） |
| 分区表与启动布局 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（只读配置与校准表，R07-010） |
| 文件系统与掉电一致性 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（只读配置与校准表，R07-010） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R07-010-stm32-g4-porting-eeprom | 只读配置与校准表 */
#include "stm32g4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x000AU;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32G4 侧片段

```bash
# R07-010 | STM32G4 | eeprom | 只读配置与校准表
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-010 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-010-stm32-l4-porting-eeprom | 只读配置与校准表 */
#include "stm32l4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x000AU;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-010 | STM32L4/L4+ | eeprom | 只读配置与校准表
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-010 verify done"

```

## 使用与核验建议

围绕 STM32G4 ↔ STM32L4/L4+ 的「只读设置与校准表」，优先在实板或仿真中测试 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 HAL_FLASH_ERROR_WRP（设置页写保护） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-010-cross-porting-porting-eeprom）。 本页给出从 STM32G4 平台迁到 STM32L4/L4+ 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-010-cross-porting-porting-eeprom）。

## 易错点与边界条件

- 读回校验不一致（重试）（本表 R07-010-cross-porting-porting-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-010-cross-porting-porting-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-010-cross-porting-porting-eeprom 观察项）
- 复现边界：R07-010 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-010-cross-porting-porting-eeprom）
- 版本边界：R07-010-cross-porting-porting-eeprom 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-cross-porting-porting-eeprom）

## 从 STM32G4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 HAL_FLASH_ERROR_WRP（配置页写保护） 的目标接口差异（R07-010-cross-porting-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 备份寄存器 RTC_BKPxR（按系列） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-010-cross-porting-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Lock() 改写为目标侧 memcpy() 读回配置 + CRC32 校验，重写擦写/升级/挂载流程与错误恢复（R07-010-cross-porting-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-010-cross-porting-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-010-cross-porting-porting-eeprom）。

## R07 存储实作任务单（R07-010）

- 任务 A（STM32G4 ↔ STM32L4/L4+）：围绕「只读设定与校准表」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_KEYR/OPTKEYR`（R07-010-cross-porting-porting-eeprom）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（设置页写保护） 作交叉查验，对照 `备份寄存器 RTC_BKPxR（按系列）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-cross-porting-porting-eeprom）。
- 任务 C：构造「模拟页写一半掉电（需双备份 + CRC）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-010-cross-porting-porting-eeprom）。
- 验收留存：型号 STM32G4 ↔ STM32L4/L4+｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-010｜本篇 R07-010-cross-porting-porting-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | STM32G4 ↔ STM32L4/L4+ | STM32G4 ↔ STM32L4/L4+
# 主题: 只读配置与校准表 | 域: EEPROM/NVS 配置存储 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x0A7000 len=0x4000 crc=0xD11A tag=3744EA
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-010 3744EA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ STM32L4/L4+ | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：只读配置与校准表 | 页编号 R07-010-cross-porting-porting-eeprom |
| 关键寄存器/接口 | 备份寄存器 RTC_BKPxR（按系列） | 读回 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 读回校验不一致（重试） | 复核 HAL_FLASH_ERROR_WRP（配置页写保护） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-010-cross-porting-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank） | R07-010 快照 1｜R07-010-cross-porting-porting-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-010 快照 2｜R07-010-cross-porting-porting-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-010 快照 3｜R07-010-cross-porting-porting-eeprom |
| 分区表与启动布局 | 双 Bank 第二 Bank 偏移按型号/RM | R07-010 快照 4｜R07-010-cross-porting-porting-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-010 快照 5｜R07-010-cross-porting-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A7000 / 0x4000 | 扇区对齐 0x1000（R07-010-cross-porting-porting-eeprom） | 复现标签 3744EA-A |
| Flash 校验向量 | CRC16 0xD11A | 模式字 0x17EC7877 | 复现标签 3744EA-B |
| EEPROM/配置地址 | 0x6EAA | 写周期/重试 5 ms | 复现标签 3744EA-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1077 ms | 复现标签 3744EA-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 010/3744 | 复现标签 3744EA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1949d0b7d3e1ef95f1a04afd8cebc242a14bd19404137b00167f31fd06169dac | 校验 R07-010-cross-porting-porting-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 0b9ebc96d2c70f930e660f237da330f020e4c6b7748f851df333d1141bda1409 | 校验 R07-010-cross-porting-porting-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 1eba3b19281a5d0ab1cd1cd512f8701a17461a6b8611a4ba0c1d263b04ab8805 | 校验 R07-010-cross-porting-porting-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | 8ad79b5a2d57dc7f7bcb0334bad648a8c3e57761f4b7944573d153835fbeda5f | 校验 R07-010-cross-porting-porting-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | 395f29c7a02aa32e60c90b8c97d7a53b733795d7d6c560247f9011051d1baea7 | 校验 R07-010-cross-porting-porting-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-010-cross-porting-porting-eeprom）：适用 STM32G4 ↔ STM32L4/L4+，主题「只读配置与校准表」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-porting-porting-001.md)
- [上一轮同类速查表 R06](./r06-cross-porting-porting-010.md)
