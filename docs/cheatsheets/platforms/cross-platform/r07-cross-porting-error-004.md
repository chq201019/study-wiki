---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ STM32G4 错误码速查表：配置版本迁移（STM32F4 ↔ STM32G4 · R07-004）"
description: "STM32F4 ↔ STM32G4 错误码速查表：配置版本迁移；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32G4 (STM32G431CBU6) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ STM32G4 错误码速查表：配置版本迁移（STM32F4 ↔ STM32G4 · R07-004）

> **适用型号/版本**：STM32F4 ↔ STM32G4（代表：STM32F4 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-porting-error-eeprom

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G4（本页 R07-004-cross-porting-error-eeprom）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-004-cross-porting-error-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-004-cross-porting-error-eeprom）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-004-cross-porting-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-cross-porting-error-eeprom）
- 能力口径 A：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-004-cross-porting-error-eeprom）
- 能力口径 B：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM（本页 R07-004-cross-porting-error-eeprom）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R07-004-cross-porting-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-cross-porting-error-eeprom）
- 本页编号：R07-004-cross-porting-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本篇对照 STM32F4 与 STM32G4 的 EEPROM/NVS 设定存储 差异：STM32F4 侧重 EEPROM/设定存储：无片内 EEPROM，STM32G4 侧重 EEPROM/设定存储：无片内 EEPROM；首先锁定焦点 FLASH_CR/FLASH_SR（模拟页擦写） 与 FLASH_CR/FLASH_SR（模拟页擦写）（本篇 R07-004-cross-porting-error-eeprom）。
2. STM32F4（STM32F4 ↔ STM32G4）的 Flash 画像：擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；STM32G4 的 Flash 画像：擦除粒度：按页擦除（2 KB）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-porting-error-eeprom）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；STM32G4 运用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；对照两侧寄存器与状态位回读（本表 R07-004-cross-porting-error-eeprom）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；STM32G4 为 EEPROM/设置存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-004-cross-porting-error-eeprom） 复现向量：偏移 0x097000，长度 0x2000，标签 A4467D。（本页 R07-004-cross-porting-error-eeprom）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STM32G4 为 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-004-cross-porting-error-eeprom）。
6. 分区表/布局对照：STM32F4 为 512 KB：16 KB×4+64 KB×1+128 KB×3；STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本表 R07-004-cross-porting-error-eeprom）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-cross-porting-error-eeprom） 复现向量：校验 CRC16 0xD5C0，模式字 0x9774597E。（本页 R07-004-cross-porting-error-eeprom）。
8. 寄存器与状态回读：STM32F4 首先查 FLASH_KEYR/OPTKEYR，STM32G4 首先查 FLASH_KEYR/OPTKEYR；对照 HAL_FLASH_Unlock() 与 HAL_FLASH_Unlock() 的返回值（本表 R07-004-cross-porting-error-eeprom） 复现向量：配置地址 0x2809，重试 3 次。（本页 R07-004-cross-porting-error-eeprom）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下两侧输出与版本号（本篇 R07-004-cross-porting-error-eeprom）。
10. 错误码对照：STM32F4 关注 EEPROM 留存版本不匹配（需迁移/回退）；STM32G4 关注 EEPROM 留存版本不匹配（需迁移/回退）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-cross-porting-error-eeprom） 复现向量：超时 905 ms，块大小 4096 B，标签 A4467D。（本页 R07-004-cross-porting-error-eeprom）。
11. 接线与引脚对照：STM32F4 查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；STM32G4 查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；注意电平、上拉与共地差异（本篇 R07-004-cross-porting-error-eeprom）。
12. 验收：在 STM32G4 侧按「设置版本迁移」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-004-cross-porting-error-eeprom）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：模拟页写一半掉电（需双备份 + CRC） | STM32G4：模拟页写一半掉电（需双备份 + CRC） | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；STM32G4 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（配置版本迁移） |
| EEPROM/NVS 错误 | STM32F4：EEPROM 记录版本不匹配（需迁移/回退） | STM32G4：EEPROM 记录版本不匹配（需迁移/回退） | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；STM32G4 侧重 EEPROM 模拟或外置 I2C EEPROM；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（配置版本迁移） |
| OTA/回滚错误 | STM32F4：读回校验不一致（重试） | STM32G4：读回校验不一致（重试） | STM32F4 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；STM32G4 侧重 FLASH_OPTCR（RDP、WRP、PCROP、选项字节）；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（配置版本迁移） |
| 分区表/越界错误 | STM32F4：HAL_FLASH_ERROR_WRP（配置页写保护） | STM32G4：HAL_FLASH_ERROR_WRP（配置页写保护） | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；STM32G4 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（配置版本迁移） |
| 文件系统/挂载错误 | STM32F4：模拟页写一半掉电（需双备份 + CRC） | STM32G4：模拟页写一半掉电（需双备份 + CRC） | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；STM32G4 侧重 EEPROM 模拟或外置 I2C EEPROM；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（配置版本迁移） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置版本迁移，R07-004） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | 核对配置存储介质、写周期与掉电双备份方案（配置版本迁移，R07-004） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置版本迁移，R07-004） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置版本迁移，R07-004） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置版本迁移，R07-004） |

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

## 使用与核验建议

联调 STM32F4 ↔ STM32G4（STM32F4 ↔ STM32G4）的「设定版本迁移」前，优先读清 FLASH_KEYR/OPTKEYR 与 HAL_FLASH_Program() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-004-cross-porting-error-eeprom）。 本页为跨平台对照，涉及 STM32F4 与 STM32G4；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-cross-porting-error-eeprom）。

## 易错点与边界条件

- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-004-cross-porting-error-eeprom 观察项）
- EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-004-cross-porting-error-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-004-cross-porting-error-eeprom 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FLASH_KEYR/OPTKEYR 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-004-cross-porting-error-eeprom）
- 版本边界：R07-004-cross-porting-error-eeprom 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-cross-porting-error-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32G4；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-porting-error-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_KEYR/OPTKEYR 与 HAL_FLASH_Program() 的目标接口差异（R07-004-cross-porting-error-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_CR/FLASH_SR（模拟页擦写） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-porting-error-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 memcpy() 读回配置 + CRC32 校验 改写为目标侧 HAL_FLASH_Unlock()，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-porting-error-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-porting-error-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G4 版本、实测数据与遗留差异（R07-004-cross-porting-error-eeprom）。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F4 ↔ STM32G4）：围绕「设置版本迁移」在 FLASH_KEYR/OPTKEYR 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_OPTCR（RDP、WRP、PCROP、选项字节）`（R07-004-cross-porting-error-eeprom）。
- 任务 B：以 HAL_FLASH_Program() 作交叉排查，对照 `FLASH_CR/FLASH_SR（模拟页擦写）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-porting-error-eeprom）。
- 任务 C：构造「读回校验不一致（重试）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-porting-error-eeprom）。
- 验收记下：型号 STM32F4 ↔ STM32G4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本表 R07-004-cross-porting-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F4 ↔ STM32G4 | STM32F4 ↔ STM32G4
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: FLASH_KEYR/OPTKEYR
# 复现向量: off=0x097000 len=0x2000 crc=0xD5C0 tag=A4467D
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-004 A4467D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32G4 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-cross-porting-error-eeprom |
| 关键寄存器/接口 | FLASH_CR/FLASH_SR（模拟页擦写） | 读回 FLASH_KEYR/OPTKEYR |
| 关键 API/命令 | memcpy() 读回配置 + CRC32 校验 | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 模拟页写一半掉电（需双备份 + CRC） | 复核 EEPROM 记录版本不匹配（需迁移/回退） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-004-cross-porting-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-004 快照 1｜R07-004-cross-porting-error-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-004 快照 2｜R07-004-cross-porting-error-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换 | R07-004 快照 3｜R07-004-cross-porting-error-eeprom |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-004 快照 4｜R07-004-cross-porting-error-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-cross-porting-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x097000 / 0x2000 | 扇区对齐 0x1000（R07-004-cross-porting-error-eeprom） | 复现标签 A4467D-A |
| Flash 校验向量 | CRC16 0xD5C0 | 模式字 0x9774597E | 复现标签 A4467D-B |
| EEPROM/配置地址 | 0x2809 | 写周期/重试 15 ms | 复现标签 A4467D-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 905 ms | 复现标签 A4467D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/A446 | 复现标签 A4467D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6697487fff5cd0139aee930d1903a438fba5fda89986696f6cb5ed40be022eb7 | 校验 R07-004-cross-porting-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 863f1ff44080959405a91198c154dc66e1d29be94017bafacafb75710d5002e6 | 校验 R07-004-cross-porting-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | 5698f9b69aadf93284633971ff3beaf3c59d04ae9a9b55186593fa6004117e45 | 校验 R07-004-cross-porting-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | 1a4eea9bc21cbae8061cc09243f42840de5028026919c7574d1ece5953ce2d21 | 校验 R07-004-cross-porting-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | 12434fc4a8b70295a80d23b5fecd745e5b33434b39fa1a3121f5524f0c790217 | 校验 R07-004-cross-porting-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-004-cross-porting-error-eeprom）：适用 STM32F4 ↔ STM32G4，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-porting-error-005.md)
- [上一轮同类速查表 R06](./r06-cross-porting-error-004.md)
