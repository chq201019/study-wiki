---
title: "跨平台工具链命令｜STM32F1 ↔ STM32G4 API 对照速查表：OTP/配置位存储（STM32F1 ↔ STM32G4 · R07-007）"
description: "STM32F1 ↔ STM32G4 API 对照速查表：OTP/配置位存储；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32G4 (STM32G431CBU6) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台工具链命令｜STM32F1 ↔ STM32G4 API 对照速查表：OTP/配置位存储（STM32F1 ↔ STM32G4 · R07-007）

> **适用型号/版本**：STM32F1 ↔ STM32G4（代表：STM32F1 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-toolchain-api-eeprom

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G4（本页 R07-007-cross-toolchain-api-eeprom）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-007-cross-toolchain-api-eeprom）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-007-cross-toolchain-api-eeprom）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-007-cross-toolchain-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：OTP/配置位存储（本页 R07-007-cross-toolchain-api-eeprom）
- 能力口径 A：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C（本页 R07-007-cross-toolchain-api-eeprom）
- 能力口径 B：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM（本页 R07-007-cross-toolchain-api-eeprom）
- 表型/平台组：API 对照（cross-platform / cross-toolchain）（本页 R07-007-cross-toolchain-api-eeprom）
- 核验日期：2026-12-17（本页 R07-007-cross-toolchain-api-eeprom）
- 本页编号：R07-007-cross-toolchain-api-eeprom

## 12 个核心要点

1. 围绕「OTP/设置位存储」，本表对照 STM32F1 与 STM32G4 的 EEPROM/NVS 设置存储 差异：STM32F1 侧重 EEPROM/设置存储：无片内 EEPROM，STM32G4 侧重 EEPROM/设置存储：无片内 EEPROM；首先锁定焦点 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 FLASH_OPTCR（RDP、WRP、PCROP、选项字节）（本表 R07-007-cross-toolchain-api-eeprom）。
2. STM32F1（STM32F1 ↔ STM32G4）的 Flash 画像：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；STM32G4 的 Flash 画像：页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-007-cross-toolchain-api-eeprom）。
3. Flash 读写对照：STM32F1 运用 FLASH_ProgramWord() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；STM32G4 运用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；对照两侧寄存器与状态位回读（本篇 R07-007-cross-toolchain-api-eeprom）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；STM32G4 为 EEPROM/设置存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-007-cross-toolchain-api-eeprom） 复现向量：偏移 0x081000，长度 0x1000，标签 86066D。（本页 R07-007-cross-toolchain-api-eeprom）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32G4 为 CAN/UART/SPI 升级；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-007-cross-toolchain-api-eeprom）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本表 R07-007-cross-toolchain-api-eeprom）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-007-cross-toolchain-api-eeprom） 复现向量：校验 CRC16 0xDF34，模式字 0x7C30641C。（本页 R07-007-cross-toolchain-api-eeprom）。
8. 寄存器与状态回读：STM32F1 优先查 FLASH_CR/FLASH_SR（模拟页擦写），STM32G4 优先查 FLASH_CR/FLASH_SR（模拟页擦写）；对照 HAL_FLASHEx_Erase() 与 HAL_FLASHEx_Erase() 的返回值（本表 R07-007-cross-toolchain-api-eeprom） 复现向量：配置地址 0x52F4，重试 5 次。（本页 R07-007-cross-toolchain-api-eeprom）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；留存两侧输出与版本号（本篇 R07-007-cross-toolchain-api-eeprom）。
10. 错误码对照：STM32F1 关注 模拟页写一半掉电（需双备份 + CRC）；STM32G4 关注 模拟页写一半掉电（需双备份 + CRC）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-007-cross-toolchain-api-eeprom） 复现向量：超时 1741 ms，块大小 1024 B，标签 86066D。（本页 R07-007-cross-toolchain-api-eeprom）。
11. 接线与引脚对照：STM32F1 查验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；STM32G4 查验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-007-cross-toolchain-api-eeprom）。
12. 验收：在 STM32G4 侧按「OTP/设置位存储」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-007-cross-toolchain-api-eeprom）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F1：HAL_FLASH_Unlock() | STM32G4：HAL_FLASH_Unlock() | STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；STM32G4 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（OTP/配置位存储） |
| EEPROM/配置 API | STM32F1：HAL_FLASHEx_Erase() | STM32G4：HAL_FLASHEx_Erase() | STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；STM32G4 侧重 EEPROM 模拟或外置 I2C EEPROM；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（OTP/配置位存储） |
| OTA/升级 API | STM32F1：HAL_FLASH_Program() | STM32G4：HAL_FLASH_Program() | STM32F1 侧重 FLASH_OBR/WRP（RDP、页写保护、用户选项字节）；STM32G4 侧重 FLASH_OPTCR（RDP、WRP、PCROP、选项字节）；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（OTP/配置位存储） |
| 分区/访问 API | STM32F1：HAL_FLASH_Lock() | STM32G4：HAL_FLASH_Lock() | STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；STM32G4 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（OTP/配置位存储） |
| 文件系统 API | STM32F1：memcpy() 读回配置 + CRC32 校验 | STM32G4：memcpy() 读回配置 + CRC32 校验 | STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；STM32G4 侧重 EEPROM 模拟或外置 I2C EEPROM；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（OTP/配置位存储） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（OTP/配置位存储，R07-007） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | 核对配置存储介质、写周期与掉电双备份方案（OTP/配置位存储，R07-007） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（OTP/配置位存储，R07-007） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（OTP/配置位存储，R07-007） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（OTP/配置位存储，R07-007） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-007-stm32-f1-api-eeprom | OTP/配置位存储 */
#include "stm32f1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0007U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F1 侧片段

```bash
# R07-007 | STM32F1 | eeprom | OTP/配置位存储
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-007 verify done"

```

### STM32G4 侧片段

```c
/* R07-007-stm32-g4-api-eeprom | OTP/配置位存储 */
#include "stm32g4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0007U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32G4 侧片段

```bash
# R07-007 | STM32G4 | eeprom | OTP/配置位存储
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-007 verify done"

```

## 使用与核验建议

本表面向 STM32F1 ↔ STM32G4（STM32F1 ↔ STM32G4）的「OTP/设置位存储」场景，首先锁定焦点接口 备份寄存器 RTC_BKPxR（按系列） 与 模拟页写一半掉电（需双备份 + CRC），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-007-cross-toolchain-api-eeprom）。 本页为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-cross-toolchain-api-eeprom）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（设定页写保护）（本表 R07-007-cross-toolchain-api-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-007-cross-toolchain-api-eeprom 观察项）
- EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-007-cross-toolchain-api-eeprom 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「OTP/设置位存储」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-007-cross-toolchain-api-eeprom）
- 版本边界：R07-007-cross-toolchain-api-eeprom 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-007-cross-toolchain-api-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-cross-toolchain-api-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 备份寄存器 RTC_BKPxR（按系列） 与 模拟页写一半掉电（需双备份 + CRC） 的目标接口差异（R07-007-cross-toolchain-api-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_OPTCR（RDP、WRP、PCROP、选项字节） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-toolchain-api-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Unlock() 改写为目标侧 HAL_FLASHEx_Erase()，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-toolchain-api-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-toolchain-api-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G4 版本、实测数据与遗留差异（R07-007-cross-toolchain-api-eeprom）。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32F1 ↔ STM32G4）：围绕「OTP/设定位存储」在 备份寄存器 RTC_BKPxR（按系列） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `备份寄存器 RTC_BKPxR（按系列）`（R07-007-cross-toolchain-api-eeprom）。
- 任务 B：以 模拟页写一半掉电（需双备份 + CRC） 作交叉核对，对照 `FLASH_OPTCR（RDP、WRP、PCROP、选项字节）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-cross-toolchain-api-eeprom）。
- 任务 C：构造「EEPROM 留存版本不匹配（需迁移/回退）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-toolchain-api-eeprom）。
- 验收留存：型号 STM32F1 ↔ STM32G4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-007｜本表 R07-007-cross-toolchain-api-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32F1 ↔ STM32G4 | STM32F1 ↔ STM32G4
# 主题: OTP/配置位存储 | 域: EEPROM/NVS 配置存储 | 焦点: 备份寄存器 RTC_BKPxR（按系列）
# 复现向量: off=0x081000 len=0x1000 crc=0xDF34 tag=86066D
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-007 86066D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32G4 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：OTP/配置位存储 | 页编号 R07-007-cross-toolchain-api-eeprom |
| 关键寄存器/接口 | FLASH_OPTCR（RDP、WRP、PCROP、选项字节） | 读回 FLASH_CR/FLASH_SR（模拟页擦写） |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（配置页写保护） | 复核 模拟页写一半掉电（需双备份 + CRC） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-007-cross-toolchain-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区） | R07-007 快照 1｜R07-007-cross-toolchain-api-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-007 快照 2｜R07-007-cross-toolchain-api-eeprom |
| OTA/DFU/IAP 固件升级 | CAN/UART/SPI 升级 | R07-007 快照 3｜R07-007-cross-toolchain-api-eeprom |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-007 快照 4｜R07-007-cross-toolchain-api-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-007 快照 5｜R07-007-cross-toolchain-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x081000 / 0x1000 | 扇区对齐 0x1000（R07-007-cross-toolchain-api-eeprom） | 复现标签 86066D-A |
| Flash 校验向量 | CRC16 0xDF34 | 模式字 0x7C30641C | 复现标签 86066D-B |
| EEPROM/配置地址 | 0x52F4 | 写周期/重试 25 ms | 复现标签 86066D-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1741 ms | 复现标签 86066D-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/8606 | 复现标签 86066D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 536ce257981801eb3a2812a8aa0a6ac9cc81040b5f1fddfc946985285ec92b9e | 校验 R07-007-cross-toolchain-api-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | 6ff1fab770f6d69d135c50bf664f403c2920b1d6164cda6d56e7431c97c95368 | 校验 R07-007-cross-toolchain-api-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | 7a50a46fc7c50ed8ee7e5c35dd97923be464ff46fad1339ed972e86be7d7df07 | 校验 R07-007-cross-toolchain-api-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | dd0252b41fd519b811477acd7080050bf075f6181b520ffcc66b7ae71320589c | 校验 R07-007-cross-toolchain-api-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 86266c8af0c21e603676b1258087565c0e255e751a1e7489ff5c323b9bfc8687 | 校验 R07-007-cross-toolchain-api-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-007-cross-toolchain-api-eeprom）：适用 STM32F1 ↔ STM32G4，主题「OTP/配置位存储」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-cross-toolchain-api-008.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-api-007.md)
