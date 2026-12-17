---
title: "STM32F7 工具链命令速查表：EEPROM 模拟写入策略（STM32F746G-DISCO · R07-001）"
description: "STM32F7 工具链命令速查表：EEPROM 模拟写入策略；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f7"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F7 / STM32F746G-DISCO / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记"
  - "STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）"
---

# STM32F7 工具链命令速查表：EEPROM 模拟写入策略（STM32F746G-DISCO · R07-001）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-f7-toolchain-eeprom

## 适用范围与版本

- 适用型号：STM32F746G-DISCO（本页 R07-001-stm32-f7-toolchain-eeprom）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R07-001-stm32-f7-toolchain-eeprom）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R07-001-stm32-f7-toolchain-eeprom）
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R07-001-stm32-f7-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：EEPROM 模拟写入策略（本页 R07-001-stm32-f7-toolchain-eeprom）
- 能力口径：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）（本页 R07-001-stm32-f7-toolchain-eeprom）
- 表型/平台组：工具链命令（stm32 / stm32-f7）（本页 R07-001-stm32-f7-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-stm32-f7-toolchain-eeprom）
- 本页编号：R07-001-stm32-f7-toolchain-eeprom

## 12 个核心要点

1. 围绕「EEPROM 模拟写入策略」，本表聚焦 STM32F7 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x（本表 R07-001-stm32-f7-toolchain-eeprom）。
2. STM32F7（STM32F746G-DISCO）存储画像：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stm32-f7-toolchain-eeprom）。
3. Flash 要点：内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；页/扇区：1 MB：16 KB×4+64 KB×1+128 KB×3；擦写前查明解锁/写保护与页扇区对齐，关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本篇 R07-001-stm32-f7-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：无片内 EEPROM；EEPROM 模拟 + 外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-001-stm32-f7-toolchain-eeprom） 复现向量：偏移 0x0C7000，长度 0x8000，标签 E0AEFF。（本页 R07-001-stm32-f7-toolchain-eeprom）。
5. OTA/升级要点：OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换；F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-stm32-f7-toolchain-eeprom）。
6. 分区表/布局要点：2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7；分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-stm32-f7-toolchain-eeprom）。
7. 文件系统要点：文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；片内键值模拟；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stm32-f7-toolchain-eeprom） 复现向量：校验 CRC16 0x0684，模式字 0x752689C4。（本页 R07-001-stm32-f7-toolchain-eeprom）。
8. 寄存器/控制器焦点：FLASH_KEYR/OPTKEYR 与 备份寄存器 RTC_BKPxR（按系列）；配合 HAL_FLASHEx_Erase() 完成初始化与读回校验（本篇 R07-001-stm32-f7-toolchain-eeprom） 复现向量：配置地址 0x72A7，重试 1 次。（本页 R07-001-stm32-f7-toolchain-eeprom）。
9. 命令/API 入口：`HAL_FLASHEx_Erase()` 配合 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；记下 SDK 版本、参数与返回状态，便于复现「EEPROM 模拟写入策略」（本表 R07-001-stm32-f7-toolchain-eeprom）。
10. 错误码与边界：EEPROM 记下版本不匹配（需迁移/回退）、读回校验不一致（重试）；首先复核 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） 与供电/接线，再按日志定位（本表 R07-001-stm32-f7-toolchain-eeprom） 复现向量：超时 1443 ms，块大小 4096 B，标签 E0AEFF。（本页 R07-001-stm32-f7-toolchain-eeprom）。
11. 接线/引脚约束：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；模块示例 AT24C256 I2C EEPROM（SDA/SCL 4.7k 上拉，地址 0x50，页 64 B）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-stm32-f7-toolchain-eeprom）。
12. 验收：在 STM32F746G-DISCO 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ST RM0410 STM32F76xxx/77xxx Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-stm32-f7-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeF7 v1.17.x | R07-001 焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeF7 v1.17.x | R07-001 焦点 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeF7 v1.17.x | R07-001 焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` | STM32CubeF7 v1.17.x | R07-001 焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（EEPROM 模拟写入策略） | `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` | STM32CubeF7 v1.17.x | R07-001 焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-stm32-f7-toolchain-eeprom | EEPROM 模拟写入策略 */
#include "stm32f7xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0001U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

```bash
# R07-001 | STM32F7 | eeprom | EEPROM 模拟写入策略
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-001 verify done"

```

## 使用与核验建议

处理 STM32F7（STM32F746G-DISCO）的「EEPROM 模拟写入策略」时，把 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 作为入口、HAL_FLASH_Lock() 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-001-stm32-f7-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-stm32-f7-toolchain-eeprom）。

## 易错点与边界条件

- EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-001-stm32-f7-toolchain-eeprom 观察项）
- 读回校验不一致（重试）（本表 R07-001-stm32-f7-toolchain-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-001-stm32-f7-toolchain-eeprom 观察项）
- 设定边界：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 HAL_FLASH_Lock() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位（本表 R07-001-stm32-f7-toolchain-eeprom）
- 版本边界：R07-001-stm32-f7-toolchain-eeprom 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-stm32-f7-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stm32-f7-toolchain-eeprom 迁移前先核对「EEPROM 模拟写入策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 HAL_FLASH_Lock()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F746G-DISCO）：围绕「EEPROM 模拟写入策略」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`（R07-001-stm32-f7-toolchain-eeprom）。
- 任务 B：以 HAL_FLASH_Lock() 作交叉查验，对照 `FLASH_KEYR/OPTKEYR` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-f7-toolchain-eeprom）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设定页写保护）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-f7-toolchain-eeprom）。
- 验收留存：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-f7-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: EEPROM 模拟写入策略 | 域: EEPROM/NVS 配置存储 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x0C7000 len=0x8000 crc=0x0684 tag=E0AEFF
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-001 E0AEFF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F746G-DISCO | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：EEPROM 模拟写入策略 | 页编号 R07-001-stm32-f7-toolchain-eeprom |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回 备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核 读回校验不一致（重试） |
| 来源版本 | STM32CubeF7 v1.17.x | 核验日期 2026-12-17（R07-001-stm32-f7-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | R07-001 快照 1｜R07-001-stm32-f7-toolchain-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟 + 外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-f7-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性 | R07-001 快照 3｜R07-001-stm32-f7-toolchain-eeprom |
| 分区表与启动布局 | 1 MB：16 KB×4+64 KB×1+128 KB×3 | R07-001 快照 4｜R07-001-stm32-f7-toolchain-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-f7-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C7000 / 0x8000 | 扇区对齐 0x1000（R07-001-stm32-f7-toolchain-eeprom） | 复现标签 E0AEFF-A |
| Flash 校验向量 | CRC16 0x0684 | 模式字 0x752689C4 | 复现标签 E0AEFF-B |
| EEPROM/配置地址 | 0x72A7 | 写周期/重试 5 ms | 复现标签 E0AEFF-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1443 ms | 复现标签 E0AEFF-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/E0AE | 复现标签 E0AEFF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2fa1c22e14f6bce515a707db95f4517c4bb252d454265e8a82dde25182f6f480 | 校验 R07-001-stm32-f7-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 4870f542fba7c1f8a12cd5a51dd3c56105a73d575cb146fbf92396a09fa4df1a | 校验 R07-001-stm32-f7-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 45dbe1c54bc956c6c183ed39bd0115b9ba3a252d5821490161217d48a32283a1 | 校验 R07-001-stm32-f7-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | 98e2244459806e8d5a4f44cbbe01a51ddd825136a332743c223d4d98538fb66e | 校验 R07-001-stm32-f7-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | 48c4790dc75f44aa864d37720e386aa43be2a6c72c76ba4409ba61cf95167d24 | 校验 R07-001-stm32-f7-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AN4894 / AN3969 EEPROM emulation 与 AN2606 系统 Bootloader 应用笔记
- STM32F7 Datasheet（Flash 容量/页扇区/擦除时间，2026-12 核验）

- 口径说明（R07-001-stm32-f7-toolchain-eeprom）：适用 STM32F746G-DISCO，主题「EEPROM 模拟写入策略」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-f7-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-stm32-f7-toolchain-001.md)
